

# ============================================================
# COMPLETE CONTINUOUS SCAN CONTROLLER V3
# PART 1 OF 3
# CONFIGURATION / CONTRACT SPECIFICATIONS
# ZERO INDENTATION
# ============================================================

import os
import json
import sqlite3

import os as _scan_os
import time as _scan_time
import threading as _scan_thread
import traceback as _scan_traceback

import urllib.request as _scan_http
import urllib.parse as _scan_url

from datetime import datetime as _SCAN_DT
from zoneinfo import ZoneInfo as _SCAN_Zone

from decimal import (
    Decimal,
    InvalidOperation,
    ROUND_CEILING,
    ROUND_DOWN,
    ROUND_UP,
)


# ============================================================
# SCAN CONFIGURATION
# ============================================================

SCAN_INTERVAL_SECONDS = int(
    _scan_os.getenv(
        "SCAN_INTERVAL_SECONDS",
        "30",
    )
)

if not 30 <= SCAN_INTERVAL_SECONDS <= 60:

    raise RuntimeError(
        "SCAN INTERVAL MUST BE 30-60 SECONDS"
    )


SCAN_TZ = _SCAN_Zone("Africa/Lagos")

SCAN_LOCK = _scan_thread.Lock()

SCAN_NUMBER = 0

SCAN_LAST_MARKET_SUCCESS = None

SCAN_LAST_MANAGEMENT_SUCCESS = None

SCAN_LAST_STATUS = "NOT_STARTED"

SCAN_LAST_ATR_SYMBOL = None

SCAN_LAST_ATR_TIME = None


# ============================================================
# COMMON DECIMAL HELPERS
# ============================================================

def scan_decimal(value):

    number = Decimal(str(value))

    if not number.is_finite():

        raise ValueError(
            "NONFINITE_DECIMAL"
        )

    return number


def scan_positive_decimal(
    value,
    name,
):

    number = scan_decimal(value)

    if number <= 0:

        raise ValueError(
            "INVALID_" + name
        )

    return number


def scan_floor(
    value,
    step,
):

    value = scan_decimal(value)

    step = scan_positive_decimal(
        step,
        "STEP",
    )

    return (
        value / step
    ).to_integral_value(
        rounding=ROUND_DOWN
    ) * step


def scan_ceil(
    value,
    step,
):

    value = scan_decimal(value)

    step = scan_positive_decimal(
        step,
        "STEP",
    )

    return (
        value / step
    ).to_integral_value(
        rounding=ROUND_CEILING
    ) * step


# ============================================================
# IDLE UNIT 12 HANDOVER
# POSITION MANAGEMENT REMAINS AVAILABLE
# ============================================================

def scan_idle_unit12_result(reason):

    return {
        "unit": 12,

        "status": "IDLE",

        "skip_reason": str(reason),

        "active_mode": "NONE",

        "direction": "NONE",

        "signal_qualified": False,

        "execution_intent": False,

        "execution_authorized": False,

        "position_exists": False,

        "demo_submission_attempted": False,

        "demo_submission_completed": False,

        "real_submission_attempted": False,

        "exchange_write": False,

        "management_path_permitted": True,
    }


# ============================================================
# ERROR HANDOVER
# DISTINCT FROM NORMAL IDLE
# ============================================================

def scan_error_unit12_result(reason):

    result = scan_idle_unit12_result(
        reason
    )

    result["status"] = "ERROR"

    result["execution_error"] = str(
        reason
    )

    return result


# ============================================================
# PRECISION INDEX CONVERSION
# SUPPORT POSITIVE, ZERO AND NEGATIVE INDEX
# ============================================================

def scan_precision_step(
    value,
    name,
):

    if value is None or isinstance(
        value,
        bool,
    ):

        raise ValueError(
            "INVALID_" + name
        )

    number = scan_decimal(value)

    if (
        number != number.to_integral_value()
        or number < -18
        or number > 18
    ):

        raise ValueError(
            "INVALID_" + name
        )

    return Decimal("1").scaleb(
        -int(number)
    )


# ============================================================
# PUBLIC WEEX CONTRACT INFORMATION
# ============================================================

def scan_public_contract_information(
    config,
    symbol,
):

    symbol = str(
        symbol
    ).strip().upper()

    if (
        not symbol
        or not symbol.endswith("USDT")
    ):

        raise ValueError(
            "INVALID_MARKET_SYMBOL"
        )

    exchange = config.get(
        "exchange",
        {},
    )

    base_url = str(
        exchange.get(
            "contract_base_url",
            "https://api-contract.weex.com",
        )
    ).rstrip("/")

    if (
        base_url
        != "https://api-contract.weex.com"
    ):

        raise ValueError(
            "UNEXPECTED_MARKET_API_HOST"
        )

    query = _scan_url.urlencode({
        "symbol": symbol,
    })

    url = (
        base_url
        + "/capi/v3/market/exchangeInfo?"
        + query
    )

    request = _scan_http.Request(
        url,

        method="GET",

        headers={
            "Accept": "application/json",

            "User-Agent":
                "WEEX-Contract-Specs-V3",
        },
    )

    with _scan_http.urlopen(
        request,
        timeout=15,
    ) as response:

        if response.status != 200:

            raise RuntimeError(
                "CONTRACT_INFO_HTTP_"
                + str(response.status)
            )

        payload = json.loads(
            response.read().decode(
                "utf-8"
            )
        )

    if not isinstance(
        payload,
        dict,
    ):

        raise ValueError(
            "INVALID_CONTRACT_INFO_RESPONSE"
        )

    rows = payload.get("symbols")

    if not isinstance(
        rows,
        list,
    ):

        raise ValueError(
            "CONTRACT_SYMBOL_LIST_MISSING"
        )

    selected = next(
        (
            row
            for row in rows

            if isinstance(row, dict)

            and str(
                row.get("symbol", "")
            ).upper() == symbol
        ),

        None,
    )

    if selected is None:

        raise ValueError(
            "SYMBOL_NOT_IN_EXCHANGE_INFO"
        )

    return selected


# ============================================================
# NORMALIZE EXCHANGE CONTRACT SPECIFICATIONS
# ============================================================

def scan_normalize_contract(
    symbol,
    selected,
):

    if str(
        selected.get(
            "quoteAsset",
            "",
        )
    ).upper() != "USDT":

        raise ValueError(
            "NOT_USDT_QUOTED"
        )

    if selected.get(
        "size_increment"
    ) is not None:

        quantity_step = (
            scan_positive_decimal(
                selected["size_increment"],
                "QUANTITY_STEP",
            )
        )

    else:

        quantity_step = (
            scan_precision_step(
                selected["quantityPrecision"],
                "QUANTITY_PRECISION",
            )
        )

    if selected.get(
        "tick_size"
    ) is not None:

        price_step = (
            scan_positive_decimal(
                selected["tick_size"],
                "PRICE_STEP",
            )
        )

    else:

        price_step = (
            scan_precision_step(
                selected["pricePrecision"],
                "PRICE_PRECISION",
            )
        )

    minimum_quantity = (
        scan_positive_decimal(
            selected["minOrderSize"],
            "MINIMUM_ORDER_SIZE",
        )
    )

    contract_value = (
        scan_positive_decimal(
            selected["contractVal"],
            "CONTRACT_VALUE",
        )
    )

    # Preserve the existing base-asset
    # quantity calculation used by Units 8-9.
    #
    # Do not multiply base-asset quantity
    # by contractVal a second time.

    return {
        "quantity_step":
            float(quantity_step),

        "minimum_quantity":
            float(minimum_quantity),

        "price_step":
            float(price_step),

        "contract_multiplier":
            1.0,

        "contract_value":
            float(contract_value),

        "specifications_symbol":
            symbol,

        "symbol_specifications_confirmed":
            True,
    }


# ============================================================
# UNIT 9 UNIVERSAL CONTRACT SPECIFICATION LOADER
# PRESERVE ORIGINAL CALLABLE INTERFACE
# ============================================================

def unit_9_load_symbol_specifications(
    config,
    symbol,
):

    symbol = str(
        symbol
    ).strip().upper()

    precision = config.setdefault(
        "market_precision",
        {},
    )

    precision[
        "symbol_specifications_confirmed"
    ] = False

    previous_symbol = str(
        precision.get(
            "specifications_symbol",
            "",
        )
    ).upper()

    # Never carry another symbol's quantity
    # or price precision into a new symbol.

    if previous_symbol != symbol:

        for key in (
            "quantity_step",
            "minimum_quantity",
            "price_step",
            "contract_multiplier",
            "contract_value",
            "specifications_symbol",
        ):

            precision.pop(
                key,
                None,
            )

    try:

        selected = (
            scan_public_contract_information(
                config,
                symbol,
            )
        )

        print(
            "UNIT 9 EXCHANGE PRECISION FIELDS =",
            {
                key: selected.get(key)

                for key in (
                    "quantityPrecision",
                    "size_increment",
                    "pricePrecision",
                    "tick_size",
                    "minOrderSize",
                    "contractVal",
                )
            },
            flush=True,
        )

        values = (
            scan_normalize_contract(
                symbol,
                selected,
            )
        )

        precision.update(values)

        print(
            "UNIT 9 CONTRACT SPECIFICATIONS = LOADED",
            flush=True,
        )

        print(
            "UNIT 9 CONTRACT SYMBOL =",
            symbol,
            flush=True,
        )

        print(
            "UNIT 9 QUANTITY STEP =",
            precision["quantity_step"],
            flush=True,
        )

        print(
            "UNIT 9 MINIMUM QUANTITY =",
            precision["minimum_quantity"],
            flush=True,
        )

        print(
            "UNIT 9 PRICE STEP =",
            precision["price_step"],
            flush=True,
        )

        print(
            "UNIT 9 CONTRACT VALUE =",
            precision["contract_value"],
            flush=True,
        )

        print(
            "UNIT 9 CONTRACT MULTIPLIER =",
            precision["contract_multiplier"],
            flush=True,
        )

        print(
            "UNIT 9 QUANTITY BASIS = BASE_ASSET",
            flush=True,
        )

        return True

    except Exception as exc:

        precision[
            "symbol_specifications_confirmed"
        ] = False

        print(
            "UNIT 9 CONTRACT SPECIFICATIONS = UNAVAILABLE",
            flush=True,
        )

        print(
            "UNIT 9 CONTRACT SYMBOL =",
            symbol,
            flush=True,
        )

        print(
            "UNIT 9 CONTRACT REASON =",
            str(exc),
            flush=True,
        )

        return False


# ============================================================
# CURRENT SYMBOL CONTRACT DETAILS
# SHARED BY CONFIGURATION CONTROLLERS
# ============================================================

def scan_contract_details(config):

    precision = config.get(
        "market_precision",
        {},
    )

    symbol = str(
        config["exchange"]["market_symbol"]
    ).upper()

    if str(
        precision.get(
            "specifications_symbol",
            "",
        )
    ).upper() != symbol:

        raise RuntimeError(
            "CONTRACT_SYMBOL_MISMATCH"
        )

    return {
        "symbol": symbol,

        "quantity_step":
            scan_positive_decimal(
                precision["quantity_step"],
                "QUANTITY_STEP",
            ),

        "minimum_quantity":
            scan_positive_decimal(
                precision["minimum_quantity"],
                "MINIMUM_QUANTITY",
            ),

        "price_step":
            scan_positive_decimal(
                precision["price_step"],
                "PRICE_STEP",
            ),

        "contract_multiplier":
            scan_positive_decimal(
                precision.get(
                    "contract_multiplier",
                    1,
                ),
                "CONTRACT_MULTIPLIER",
            ),

        "confirmed":
            bool(
                precision.get(
                    "symbol_specifications_confirmed"
                )
            ),
    }


# ============================================================
# RESULT ERROR DETECTION
# DIAGNOSTIC ONLY
# ============================================================

def scan_result_has_error(result):

    if not isinstance(
        result,
        dict,
    ):

        return True

    status = str(
        result.get(
            "status",
            "",
        )
    ).upper()

    if (
        "ERROR" in status

        or status in (
            "FAIL",
            "FAILED",
        )

        or result.get(
            "execution_error"
        )
    ):

        return True

    for item in result.get(
        "position_results",
        [],
    ) or []:

        if isinstance(item, dict):

            if scan_result_has_error(
                item
            ):

                return True

    return False


# ============================================================
# END COMPLETE CONTINUOUS SCAN CONTROLLER V3
# END PART 1 OF 3
# ZERO INDENTATION
#
# NEXT:
# CONSOLIDATED TP ROI AND INITIAL_USDT CONTROLLERS
# ============================================================

# ============================================================
# COMPLETE CONTINUOUS SCAN CONTROLLER V3
# PART 2 OF 3
# TP NET ROI / INITIAL_USDT ACCEPTANCE
# ZERO INDENTATION
# ============================================================

from datetime import datetime, timezone
from decimal import ROUND_FLOOR


# ============================================================
# CONFIGURATION VALUE FORMATTING
# ============================================================

def scan_config_amount(value):

    return format(
        scan_decimal(value).normalize(),
        "f",
    )


def scan_config_timestamp():

    return datetime.now(
        timezone.utc
    ).isoformat()


# ============================================================
# CONSOLIDATED CONFIGURATION DATABASE
# PRESERVE EXISTING SQLITE TABLES AND HISTORY
# ============================================================

def scan_configuration_db():

    db = unit_8_symbol_switch_db()

    db.execute("""
        CREATE TABLE IF NOT EXISTS
        scan_configuration_v3 (
            setting TEXT PRIMARY KEY,
            decision_key TEXT NOT NULL,
            status TEXT NOT NULL,
            requested TEXT,
            accepted TEXT,
            minimum TEXT,
            reason TEXT,
            updated_at TEXT NOT NULL
        )
    """)

    db.execute("""
        CREATE TABLE IF NOT EXISTS
        scan_configuration_history_v3 (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            setting TEXT NOT NULL,
            decision_key TEXT NOT NULL,
            status TEXT NOT NULL,
            requested TEXT,
            accepted TEXT,
            minimum TEXT,
            reason TEXT,
            created_at TEXT NOT NULL
        )
    """)

    return db


# ============================================================
# READ PERSISTED CONFIGURATION DECISION
# ============================================================

def scan_configuration_read(setting):

    db = scan_configuration_db()

    try:

        row = db.execute("""
            SELECT
                decision_key,
                status,
                requested,
                accepted,
                minimum,
                reason
            FROM scan_configuration_v3
            WHERE setting = ?
        """, (
            setting,
        )).fetchone()

        if row is None:

            return None

        return {
            "decision_key": row[0],
            "status": row[1],

            "requested":
                json.loads(row[2])
                if row[2] is not None
                else None,

            "accepted":
                json.loads(row[3])
                if row[3] is not None
                else None,

            "minimum":
                json.loads(row[4])
                if row[4] is not None
                else None,

            "reason": row[5],
        }

    finally:

        db.close()


# ============================================================
# PERSIST DECISION AND TELEGRAM EVENT TOGETHER
# NOTIFICATION ONLY AFTER SUCCESSFUL COMMIT
# ============================================================

def scan_configuration_commit(
    setting,
    decision_key,
    status,
    requested,
    accepted,
    minimum,
    reason,
    message=None,
):

    db = scan_configuration_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        previous = db.execute("""
            SELECT
                decision_key,
                status
            FROM scan_configuration_v3
            WHERE setting = ?
        """, (
            setting,
        )).fetchone()

        changed = (
            previous is None

            or previous[0] != decision_key

            or previous[1] != status
        )

        notify = changed

        if setting == "ENTRY_MARGIN":

            if (
                previous is not None
                and previous[0] == decision_key
            ):

                if status == "QUEUED":

                    notify = False

                elif status in ("ACCEPTED", "REJECTED"):

                    already_notified = db.execute("""
                        SELECT 1
                        FROM scan_configuration_history_v3
                        WHERE setting = ?
                          AND decision_key = ?
                          AND status = ?
                        LIMIT 1
                    """, (
                        setting,
                        decision_key,
                        status,
                    )).fetchone()

                    notify = already_notified is None

        now = scan_config_timestamp()

        values = (
            setting,
            decision_key,
            status,

            json.dumps(
                requested,
                default=str,
            ),

            json.dumps(
                accepted,
                default=str,
            ),

            json.dumps(
                minimum,
                default=str,
            ),

            reason,
            now,
        )

        db.execute("""
            INSERT INTO scan_configuration_v3 (
                setting,
                decision_key,
                status,
                requested,
                accepted,
                minimum,
                reason,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)

            ON CONFLICT(setting)
            DO UPDATE SET
                decision_key =
                    excluded.decision_key,

                status =
                    excluded.status,

                requested =
                    excluded.requested,

                accepted =
                    excluded.accepted,

                minimum =
                    excluded.minimum,

                reason =
                    excluded.reason,

                updated_at =
                    excluded.updated_at
        """, values)

        if changed:

            db.execute("""
                INSERT INTO
                scan_configuration_history_v3 (
                    setting,
                    decision_key,
                    status,
                    requested,
                    accepted,
                    minimum,
                    reason,
                    created_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, values)

            if message and notify:

                unit_8_symbol_event(
                    db,

                    setting + "_" + status,

                    message,
                )

        db.execute("COMMIT")

        return changed

    except Exception:

        if db.in_transaction:

            db.execute("ROLLBACK")

        raise

    finally:

        db.close()


# ============================================================
# READ PREVIOUSLY ACCEPTED TP VALUES
# SUPPORT EXISTING LEGACY SQLITE RECORD
# ============================================================

def scan_previous_tp_values(config):

    previous = scan_configuration_read(
        "TP_NET_ROI"
    )

    if previous:

        accepted = previous.get(
            "accepted"
        )

        if isinstance(accepted, dict):

            if (
                accepted.get("TP1") is not None
                and accepted.get("TP2") is not None
            ):

                return {
                    "TP1":
                        scan_decimal(
                            accepted["TP1"]
                        ),

                    "TP2":
                        scan_decimal(
                            accepted["TP2"]
                        ),
                }

    db = scan_configuration_db()

    try:

        exists = db.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name = 'tp_net_roi_state'
        """).fetchone()

        if exists:

            row = db.execute("""
                SELECT
                    accepted_tp1,
                    accepted_tp2
                FROM tp_net_roi_state
                WHERE id = 1
            """).fetchone()

            if row:

                return {
                    "TP1":
                        scan_decimal(row[0]),

                    "TP2":
                        scan_decimal(row[1]),
                }

    finally:

        db.close()

    # No previously persisted acceptance.
    # Do not treat the current Render request
    # as an already accepted configuration.

    return None


# ============================================================
# PUBLISH ACCEPTED TP CONFIGURATION
# ============================================================

def scan_publish_tp_values(
    config,
    accepted,
):

    if accepted is None:

        return False

    strategy = config["strategy"]

    tp1 = scan_decimal(
        accepted["TP1"]
    )

    tp2 = scan_decimal(
        accepted["TP2"]
    )

    strategy[
        "tp1_net_roi_floor_percent"
    ] = float(tp1)

    strategy[
        "tp2_net_roi_floor_percent"
    ] = float(tp2)

    strategy[
        "tp1_tp2_min_roi_separation_percent"
    ] = float(tp2 - tp1)

    return True


# ============================================================
# PARSE CONSOLIDATED RENDER TP INPUT
# TP_NET_ROI_FLOOR_PERCENT=TP1:20,TP2:40
# ============================================================

def scan_parse_tp_roi(raw):

    requested = {}

    for item in str(raw).split(","):

        key, value = (
            item.strip().split(":", 1)
        )

        key = key.strip().upper()

        if key in requested:

            raise ValueError(
                "DUPLICATE_TP_KEY"
            )

        requested[key] = (
            scan_positive_decimal(
                value.strip(),
                key,
            )
        )

    if set(requested) != {
        "TP1", "TP2"
    }:

        raise ValueError(
            "TP1_AND_TP2_REQUIRED"
        )

    return requested


# ============================================================
# EXCHANGE PRICE PRECISION AND NET ROI MINIMUM
# MATCH UNIT 13 ESTIMATED FEE MODEL
# ============================================================

def scan_tp_minimums(
    config,
    account,
    market,
):

    contract = scan_contract_details(
        config
    )

    if not contract["confirmed"]:

        raise RuntimeError(
            "CONTRACT_SPECS_UNAVAILABLE"
        )

    price = scan_positive_decimal(
        market["price"],
        "MARKET_PRICE",
    )

    tick = contract["price_step"]

    long_leverage = (
        scan_positive_decimal(
            account["long_leverage"],
            "LONG_LEVERAGE",
        )
    )

    short_leverage = (
        scan_positive_decimal(
            account["short_leverage"],
            "SHORT_LEVERAGE",
        )
    )

    fee = scan_decimal(
        config["strategy"].get(
            "futures_taker_fee_percent",
            "0.08",
        )
    )

    if fee < 0 or fee >= 50:

        raise ValueError(
            "INVALID_TRADING_FEE"
        )

    fee_move = (
        Decimal("2")
        * fee
        / Decimal("100")
    )

    long_be = price * (
        Decimal("1") + fee_move
    )

    short_be = price * (
        Decimal("1") - fee_move
    )

    # First price increment strictly beyond
    # the estimated fee-adjusted break-even.

    long_first = (
        (
            long_be / tick
        ).to_integral_value(
            rounding=ROUND_FLOOR
        )
        + Decimal("1")
    ) * tick

    short_first = (
        (
            short_be / tick
        ).to_integral_value(
            rounding=ROUND_CEILING
        )
        - Decimal("1")
    ) * tick

    short_second = short_first - tick

    if short_second <= 0:

        raise RuntimeError(
            "SHORT_TP_PRICE_UNAVAILABLE"
        )

    long_min_roi = (
        (long_first - price)
        / price
        * Decimal("100")
        * long_leverage

        - Decimal("2")
        * fee
        * long_leverage
    )

    short_min_roi = (
        (price - short_first)
        / price
        * Decimal("100")
        * short_leverage

        - Decimal("2")
        * fee
        * short_leverage
    )

    long_roi_tick = (
        tick / price
        * Decimal("100")
        * long_leverage
    )

    short_roi_tick = (
        tick / price
        * Decimal("100")
        * short_leverage
    )

    minimum_tp1 = max(
        long_min_roi,
        short_min_roi,
    ).quantize(
        Decimal("0.000001"),
        rounding=ROUND_CEILING,
    )

    minimum_tp2 = max(
        long_min_roi + long_roi_tick,

        short_min_roi + short_roi_tick,
    ).quantize(
        Decimal("0.000001"),
        rounding=ROUND_CEILING,
    )

    return {
        "price": price,

        "price_step": tick,

        "fee": fee,

        "long_leverage":
            long_leverage,

        "short_leverage":
            short_leverage,

        "long_first":
            long_first,

        "short_first":
            short_first,

        "long_minimum_roi":
            long_min_roi,

        "short_minimum_roi":
            short_min_roi,

        "minimum_tp1":
            minimum_tp1,

        "minimum_tp2":
            minimum_tp2,

        "source":
            "EXCHANGE_SPECS_ESTIMATED_FEES",

        "fill_verified":
            False,
    }


# ============================================================
# VALIDATE TARGET PRICES USING UNIT 13
# ============================================================

def scan_validate_tp_targets(
    requested,
    minimums,
):

    tp1 = requested["TP1"]

    tp2 = requested["TP2"]

    if tp1 < minimums["minimum_tp1"]:

        raise ValueError(
            "TP1 "
            + scan_config_amount(tp1)
            + "% below calculated executable minimum "
            + scan_config_amount(
                minimums["minimum_tp1"]
            )
            + "%."
        )

    if tp2 <= tp1:

        raise ValueError(
            "TP2 must exceed TP1."
        )

    if tp2 < minimums["minimum_tp2"]:

        raise ValueError(
            "TP2 "
            + scan_config_amount(tp2)
            + "% below calculated minimum "
            + scan_config_amount(
                minimums["minimum_tp2"]
            )
            + "%."
        )

    targets = {}

    for side, leverage in (
        (
            "LONG",
            minimums["long_leverage"],
        ),

        (
            "SHORT",
            minimums["short_leverage"],
        ),
    ):

        t1, t2 = unit_13_v4_targets(
            minimums["price"],

            leverage,

            side,

            minimums["price_step"],

            tp1,

            tp2,

            minimums["fee"],
        )

        t1 = scan_decimal(t1)

        t2 = scan_decimal(t2)

        if side == "LONG":

            valid = (
                t2 > t1
                > minimums["price"]
            )

        else:

            valid = (
                Decimal("0") < t2
                < t1
                < minimums["price"]
            )

        if not valid:

            raise ValueError(
                side
                + "_TP_TARGETS_NOT_EXECUTABLE"
            )

        targets[side] = {
            "TP1": str(t1),
            "TP2": str(t2),
        }

    return targets


# ============================================================
# UNIT 8 TP NET ROI ACCEPTANCE CONTROLLER V3
# ============================================================

def unit_8_tp_net_roi_control(
    config,
    account,
    market,
):

    symbol = str(
        config["exchange"]["market_symbol"]
    ).strip().upper()

    raw = _scan_os.getenv(
        "TP_NET_ROI_FLOOR_PERCENT",
        "TP1:20,TP2:40",
    ).strip()

    accepted = scan_previous_tp_values(
        config
    )

    # Restore accepted configuration before
    # evaluating any new Render request.

    scan_publish_tp_values(
        config,
        accepted,
    )

    result = {
        "status": "PENDING",

        "eligible": False,

        "minimum_tp1": None,

        "minimum_tp2": None,

        "accepted_tp1":
            accepted["TP1"]
            if accepted else None,

        "accepted_tp2":
            accepted["TP2"]
            if accepted else None,

        "minimum_tp1_fill_verified":
            False,
    }

    print(
        "UNIT 8 TP ROI RENDER INPUT =",
        raw,
        flush=True,
    )

    # ========================================================
    # CHECK CURRENT EXCHANGE DETAILS
    # ========================================================

    try:

        minimums = scan_tp_minimums(
            config,
            account,
            market,
        )

    except Exception as exc:

        result.update({
            "status":
                "CONTRACT_PARAMETERS_PENDING",

            "reason":
                str(exc),
        })

        print(
            "UNIT 8 TP ROI PENDING =",
            str(exc),
            flush=True,
        )

        return result

    result.update({
        "minimum_tp1":
            minimums["minimum_tp1"],

        "minimum_tp2":
            minimums["minimum_tp2"],

        "minimum_tp1_source":
            minimums["source"],
    })

    # ========================================================
    # ACCEPT OR REJECT REQUEST
    # ========================================================

    requested = None

    targets = {}

    reason = ""

    decision_key = (
        symbol + "|" + raw
    )

    try:

        requested = scan_parse_tp_roi(
            raw
        )

        decision_key = (
            symbol

            + "|"

            + scan_config_amount(
                requested["TP1"]
            )

            + "|"

            + scan_config_amount(
                requested["TP2"]
            )
        )

        targets = scan_validate_tp_targets(
            requested,
            minimums,
        )

        status = "ACCEPTED"

        accepted = dict(requested)

        message = (
            f"{symbol} TP1 accepted, "

            f"{scan_config_amount(accepted['TP1'])}% "

            "net ROI floor enabled.\n"

            f"{symbol} TP2 accepted, "

            f"{scan_config_amount(accepted['TP2'])}% "

            "net ROI floor enabled."
        )

    except Exception as exc:

        status = "REJECTED"

        reason = str(exc)

        message = (
            f"{symbol} TP net ROI rejected.\n"

            + reason

            + "\nCalculated TP1 minimum: "

            + scan_config_amount(
                minimums["minimum_tp1"]
            )

            + "%.\nCalculated TP2 minimum: "

            + scan_config_amount(
                minimums["minimum_tp2"]
            )

            + "%.\nBased on exchange price "

            "precision and estimated fees."
        )

        if accepted:

            message += (
                "\nRetained TP1: "

                + scan_config_amount(
                    accepted["TP1"]
                )

                + "%, TP2: "

                + scan_config_amount(
                    accepted["TP2"]
                )

                + "%."
            )

        else:

            message += (
                "\nNo previously accepted "
                "TP configuration available."
            )

    # ========================================================
    # PERSIST DECISION BEFORE NOTIFICATION
    # ========================================================

    scan_configuration_commit(
        setting="TP_NET_ROI",

        decision_key=decision_key,

        status=status,

        requested=(
            requested
            if requested is not None
            else raw
        ),

        accepted=accepted,

        minimum={
            "TP1":
                minimums["minimum_tp1"],

            "TP2":
                minimums["minimum_tp2"],
        },

        reason=reason,

        message=message,
    )

    scan_publish_tp_values(
        config,
        accepted,
    )

    # ========================================================
    # REVALIDATE RETAINED CONFIGURATION
    # REJECTION DOES NOT AUTOMATICALLY INVALIDATE
    # A PREVIOUSLY ACCEPTED EXECUTABLE VALUE
    # ========================================================

    retained_eligible = False

    if accepted:

        try:

            scan_validate_tp_targets(
                accepted,
                minimums,
            )

            retained_eligible = True

        except Exception:

            retained_eligible = False

    result.update({
        "status": status,

        "eligible":
            retained_eligible,

        "accepted_tp1":
            accepted["TP1"]
            if accepted else None,

        "accepted_tp2":
            accepted["TP2"]
            if accepted else None,

        "retained_configuration":
            status == "REJECTED"
            and accepted is not None,

        "targets":
            targets,

        "reason":
            reason,
    })

    print(
        "UNIT 8 TP NET ROI STATUS =",
        status,
        flush=True,
    )

    print(
        "UNIT 8 MINIMUM TP1 NET ROI =",
        result["minimum_tp1"],
        flush=True,
    )

    print(
        "UNIT 8 MINIMUM TP2 NET ROI =",
        result["minimum_tp2"],
        flush=True,
    )

    print(
        "UNIT 8 ACCEPTED TP1 NET ROI =",
        result["accepted_tp1"],
        flush=True,
    )

    print(
        "UNIT 8 ACCEPTED TP2 NET ROI =",
        result["accepted_tp2"],
        flush=True,
    )

    print(
        "UNIT 8 TP CONFIGURATION ELIGIBLE =",
        result["eligible"],
        flush=True,
    )

    return result


# ============================================================
# INITIAL_USDT SINGLE RENDER INPUT
# NO DUPLICATE ENTRY MARGIN VARIABLES
# ============================================================

def scan_requested_initial_usdt(config):

    raw = _scan_os.getenv(
        "INITIAL_ENTRY_MARGIN_USDT"
    )

    if raw is None or not raw.strip():

        raw = str(
            config["strategy"][
                "initial_fixed_usdt"
            ]
        )

        source = "EXISTING_CONFIGURATION"

    else:

        source = "INITIAL_ENTRY_MARGIN_USDT"

    return (
        raw.strip(),
        source,
    )

# ============================================================
# READ PREVIOUSLY ACCEPTED ENTRY CAPITAL
# ============================================================

def scan_previous_initial_usdt():

    previous = scan_configuration_read(
        "ENTRY_MARGIN"
    )

    if previous:

        accepted = previous.get(
            "accepted"
        )

        if isinstance(accepted, dict):

            value = accepted.get(
                "INITIAL_USDT"
            )

            if value is not None:

                return scan_positive_decimal(
                    value,
                    "ACCEPTED_INITIAL_USDT",
                )

    return None


# ============================================================
# PUBLISH ACCEPTED ENTRY CAPITAL
# EXISTING STRATEGY CONFIGURATION
# ============================================================

def scan_publish_initial_usdt(
    config,
    margin,
):

    if margin is None:

        return False

    margin = scan_positive_decimal(
        margin,
        "INITIAL_USDT",
    )

    config["strategy"][
        "initial_fixed_usdt"
    ] = float(margin)

    return True


# ============================================================
# VERIFIED EXCHANGE POSITION STATE
# ============================================================

def scan_entry_position_state(account):

    positions = account.get(
        "positions"
    )

    verified = (
        account.get(
            "demo_positions_verified"
        ) is True
    )

    if (
        not verified

        or not isinstance(
            positions,
            list,
        )
    ):

        return {
            "verified": False,

            "flat": None,

            "count": None,

            "status":
                "POSITION_UNVERIFIED",
        }

    active = []

    for position in positions:

        if not isinstance(
            position,
            dict,
        ):

            raise ValueError(
                "INVALID_POSITION_RECORD"
            )

        size = scan_decimal(
            position.get(
                "size",
                "0",
            )
        )

        if size < 0:

            raise ValueError(
                "INVALID_POSITION_SIZE"
            )

        if size > 0:

            active.append(position)

    flat = not bool(active)

    reported_flat = account.get(
        "position_flat_verified"
    )

    if (
        isinstance(reported_flat, bool)

        and reported_flat != flat
    ):

        return {
            "verified": False,

            "flat": None,

            "count": len(active),

            "status":
                "POSITION_STATE_INCONSISTENT",
        }

    return {
        "verified": True,

        "flat": flat,

        "count": len(active),

        "status":
            "FLAT"
            if flat
            else "OCCUPIED",
    }


# ============================================================
# CALCULATE MINIMUM INITIAL_USDT
# BASED ON EXECUTABLE TP ALLOCATIONS
# ============================================================

def scan_minimum_initial_usdt(
    config,
    account,
    market,
):

    contract = scan_contract_details(
        config
    )

    if not contract["confirmed"]:

        raise RuntimeError(
            "CONTRACT_SPECS_UNAVAILABLE"
        )

    price = scan_positive_decimal(
        market["price"],
        "MARKET_PRICE",
    )

    step = contract["quantity_step"]

    minimum = contract["minimum_quantity"]

    multiplier = contract[
        "contract_multiplier"
    ]

    leverage = min(
        scan_positive_decimal(
            account["long_leverage"],
            "LONG_LEVERAGE",
        ),

        scan_positive_decimal(
            account["short_leverage"],
            "SHORT_LEVERAGE",
        ),
    )

    strategy = config["strategy"]

    allocations = [
        scan_positive_decimal(
            strategy[key],
            key,
        )

        for key in (
            "tp1_allocation_percent",
            "tp2_allocation_percent",
            "tp3_allocation_percent",
        )
    ]

    if sum(allocations) != Decimal("100"):

        raise ValueError(
            "TP_ALLOCATIONS_MUST_TOTAL_100"
        )

    executable_minimum = scan_ceil(
        minimum,
        step,
    )

    # Calculate a starting quantity sufficient
    # for all three configured TP allocations.

    required_quantity = max(
        executable_minimum

        * Decimal("100")

        / allocation

        for allocation in allocations
    )

    entry_quantity = scan_ceil(
        required_quantity,
        step,
    )

    # Confirm against actual Unit 13 allocation
    # logic rather than relying only on percentages.

    q1, q2, q3 = (
        unit_13_v4_allocation(
            entry_quantity,

            step,

            allocations[0],

            allocations[1],
        )
    )

    q1 = scan_decimal(q1)

    q2 = scan_decimal(q2)

    q3 = scan_decimal(q3)

    if min(q1, q2, q3) < executable_minimum:

        raise RuntimeError(
            "TP_ALLOCATION_SIZING_INCONSISTENT"
        )

    minimum_margin = (
        entry_quantity

        * price

        * multiplier

        / leverage
    )

    minimum_margin = minimum_margin.quantize(
        Decimal("0.01"),
        rounding=ROUND_CEILING,
    )

    return {
        "minimum_margin":
            minimum_margin,

        "minimum_order_quantity":
            executable_minimum,

        "required_entry_quantity":
            entry_quantity,

        "quantity_step":
            step,

        "price":
            price,

        "leverage":
            leverage,

        "contract_multiplier":
            multiplier,

        "tp1_quantity":
            q1,

        "tp2_quantity":
            q2,

        "tp3_quantity":
            q3,
    }


# ============================================================
# UNIT 8 INITIAL_USDT ACCEPTANCE CONTROLLER V3
# SINGLE IMPLEMENTATION
# ============================================================

def unit_8_entry_margin_control(
    config,
    account,
    market,
):

    symbol = str(
        config["exchange"]["market_symbol"]
    ).strip().upper()

    coin = (
        symbol[:-4]
        if symbol.endswith("USDT")
        else symbol
    )

    raw, source = (
        scan_requested_initial_usdt(
            config
        )
    )

    accepted = (
        scan_previous_initial_usdt()
    )

    scan_publish_initial_usdt(
        config,
        accepted,
    )

    print(
        "UNIT 8 INITIAL_USDT RECEIVED =",
        raw,
        flush=True,
    )

    print(
        "UNIT 8 INITIAL_USDT SOURCE =",
        source,
        flush=True,
    )

    result = {
        "eligible": False,

        "status": "PENDING",

        "accepted_margin": accepted,

        "minimum_margin": None,

        "source": source,
    }

    decision_key = (
        symbol + "|" + raw
    )

    requested = None

    minimum_margin = None

    reason = ""

    message = None

    status = "PENDING"

    # ========================================================
    # PARSE RENDER REQUEST
    # ========================================================

    try:

        requested = (
            scan_positive_decimal(
                raw,
                "INITIAL_USDT",
            )
        )

        decision_key = (
            symbol

            + "|"

            + scan_config_amount(
                requested
            )
        )

    except Exception as exc:

        status = "REJECTED"

        reason = str(exc)

        message = (
            f"{coin} entry rejected, "

            f"invalid INITIAL_USDT value: {raw}."
        )

    # ========================================================
    # CHECK EXCHANGE POSITION STATE
    # ========================================================

    if status != "REJECTED":

        try:

            position_state = (
                scan_entry_position_state(
                    account
                )
            )

        except Exception as exc:

            result.update({
                "status":
                    "POSITION_STATE_INCONSISTENT",

                "reason":
                    str(exc),
            })

            return result

        print(
            "ENTRY POSITION COUNT =",
            position_state["count"],
            flush=True,
        )

        print(
            "ENTRY POSITION FLAT =",
            position_state["flat"],
            flush=True,
        )

        if not position_state["verified"]:

            result["status"] = (
                position_state["status"]
            )

            return result

        # ====================================================
        # CHECK EXCHANGE EXECUTABLE MINIMUM
        # ====================================================

        try:

            sizing = (
                scan_minimum_initial_usdt(
                    config,
                    account,
                    market,
                )
            )

            minimum_margin = sizing[
                "minimum_margin"
            ]

            result.update(sizing)

        except Exception as exc:

            result.update({
                "status":
                    "ENTRY_SIZING_PENDING",

                "reason":
                    str(exc),
            })

            print(
                "UNIT 8 ENTRY SIZING PENDING =",
                str(exc),
                flush=True,
            )

            return result

        # ====================================================
        # REJECT INSUFFICIENT ENTRY CAPITAL
        # ====================================================

        if requested < minimum_margin:

            status = "REJECTED"

            reason = (
                "BELOW_EXECUTABLE_MINIMUM"
            )

            message = (
                f"{coin} entry rejected, "

                f"${scan_config_amount(requested)} "

                "below min of "

                f"${scan_config_amount(minimum_margin)}."
            )

        # ====================================================
        # QUEUE VALID CONFIGURATION IF POSITION EXISTS
        # ====================================================

        elif any(

            scan_floor(
                requested
                * scan_positive_decimal(
                    account[key],
                    key,
                )
                / (
                    sizing["price"]
                    * sizing["contract_multiplier"]
                ),
                sizing["quantity_step"] * Decimal("2"),
            ) / Decimal("2")
            < sizing["minimum_order_quantity"]

            for key in (
                "long_leverage",
                "short_leverage",
            )

        ):

            status = "REJECTED"

            reason = "INSUFFICIENT_SYMMETRICAL_QUANTITY"

            message = (
                f"{coin} entry rejected, "
                f"${scan_config_amount(requested)} "
                "cannot fund the minimum symmetrical quantity. "
                "Suggested minimum: "
                f"${scan_config_amount(minimum_margin)}."
            )
            
        elif not position_state["flat"]:

            status = "QUEUED"

            reason = "POSITION_EXISTS"

            message = (
                f"${scan_config_amount(requested)} "

                f"{coin} queued, position exists."
            )

        # ====================================================
        # ACCEPT EXECUTABLE CONFIGURATION
        # ====================================================

        else:

            status = "ACCEPTED"

            accepted = requested

            message = (
                f"{coin} entry accepted, "

                f"${scan_config_amount(accepted)} "

                "entry enabled."
            )

    # ========================================================
    # PERSIST BEFORE TELEGRAM DELIVERY
    # ========================================================

    scan_configuration_commit(
        setting="ENTRY_MARGIN",

        decision_key=decision_key,

        status=status,

        requested=(
            str(requested)
            if requested is not None
            else raw
        ),

        accepted=(
            {
                "INITIAL_USDT":
                    str(accepted),
            }

            if accepted is not None

            else None
        ),

        minimum=(
            str(minimum_margin)

            if minimum_margin is not None

            else None
        ),

        reason=reason,

        message=message,
    )

    scan_publish_initial_usdt(
        config,
        accepted,
    )

    # A queued or rejected request must not
    # silently become the new entry capital.

    eligible = (
        status == "ACCEPTED"
    )

    result.update({
        "eligible":
            eligible,

        "status":
            status,

        "requested_margin":
            requested,

        "accepted_margin":
            accepted,

        "minimum_margin":
            minimum_margin,

        "margin":
            str(accepted)
            if accepted is not None
            else None,

        "minimum":
            str(minimum_margin)
            if minimum_margin is not None
            else None,

        "reason":
            reason,

        "retained_configuration":
            status != "ACCEPTED"
            and accepted is not None,
    })

    print(
        "UNIT 8 ENTRY MARGIN STATUS =",
        status,
        flush=True,
    )

    print(
        "UNIT 8 REQUESTED INITIAL_USDT =",
        requested,
        flush=True,
    )

    print(
        "UNIT 8 ACCEPTED INITIAL_USDT =",
        accepted,
        flush=True,
    )

    print(
        "UNIT 8 MINIMUM REQUIRED MARGIN =",
        minimum_margin,
        flush=True,
    )

    print(
        "UNIT 12 ENTRY ELIGIBLE =",
        eligible,
        flush=True,
    )
    print(
        "UNIT 8 ENTRY MARGIN REASON =",
        reason,
        flush=True,
    )

    return result


# ============================================================
# LEGACY ENTRY MARGIN INTERFACE
# BOTH FUNCTION NAMES USE THE SAME CONTROLLER
# NO SECOND SQLITE SCHEMA
# ============================================================

def unit_8_render_entry_margin(
    config,
    account,
    market,
):

    return unit_8_entry_margin_control(
        config,
        account,
        market,
    )


# ============================================================
# RESTORE ACCEPTED CONFIGURATION
# AVAILABLE TO CONTINUOUS SCAN STARTUP
# ============================================================

def scan_restore_accepted_configuration(
    config,
):

    tp_values = (
        scan_previous_tp_values(
            config
        )
    )

    margin = (
        scan_previous_initial_usdt()
    )

    tp_restored = (
        scan_publish_tp_values(
            config,
            tp_values,
        )
    )

    margin_restored = (
        scan_publish_initial_usdt(
            config,
            margin,
        )
    )

    print(
        "SCAN ACCEPTED TP CONFIG RESTORED =",
        tp_restored,
        flush=True,
    )

    print(
        "SCAN ACCEPTED INITIAL_USDT RESTORED =",
        margin_restored,
        flush=True,
    )

    return {
        "tp_restored":
            tp_restored,

        "margin_restored":
            margin_restored,

        "accepted_tp":
            tp_values,

        "accepted_initial_usdt":
            margin,
    }


# ============================================================
# CONFIGURATION NOTIFICATION DELIVERY
# REUSE EXISTING UNIT 8 EVENT QUEUE
# ============================================================

def scan_flush_configuration_notifications():

    try:

        delivered = (
            unit_8_symbol_telegram_flush()
        )

        print(
            "SCAN SYMBOL TELEGRAM DELIVERED =",
            delivered,
            flush=True,
        )

        return delivered

    except Exception as exc:

        print(
            "SCAN CONFIGURATION TELEGRAM ERROR =",
            repr(exc),
            flush=True,
        )

        return None


# ============================================================
# END COMPLETE CONTINUOUS SCAN CONTROLLER V3
# END PART 2 OF 3
# ZERO INDENTATION
#
# NEXT:
# COMPLETE CONTINUOUS EXECUTION PIPELINE
# UNITS 3-15 HANDOVER
# SCAN SUPERVISOR
# ============================================================


# ============================================================
# COMPLETE CONTINUOUS SCAN CONTROLLER V3
# PART 3 OF 3
# CONTINUOUS EXECUTION / MANAGEMENT / SUPERVISION
# ZERO INDENTATION
# ============================================================


# ============================================================
# PUBLISH CURRENT ACTIVE SYMBOL PAIR
# ============================================================

def scan_refresh_active_pair(config):

    active_pair = unit_2_active_symbol_pair()

    market_symbol = str(
        active_pair.get(
            "market_symbol",
            "",
        )
    ).strip().upper()

    demo_symbol = str(
        active_pair.get(
            "demo_order_symbol",
            "",
        )
    ).strip().upper()

    if not market_symbol or not demo_symbol:

        raise RuntimeError(
            "SCAN ACTIVE SYMBOL PAIR MISSING"
        )

    exchange = config["exchange"]

    exchange["market_symbol"] = (
        market_symbol
    )

    exchange["demo_order_symbol"] = (
        demo_symbol
    )

    exchange["active_symbol_source"] = (
        active_pair.get("source")
    )

    print(
        "SCAN ACTIVE MARKET SYMBOL =",
        market_symbol,
        flush=True,
    )

    print(
        "SCAN ACTIVE DEMO SYMBOL =",
        demo_symbol,
        flush=True,
    )

    return market_symbol, demo_symbol


# ============================================================
# FRESH MARKET AND ATR PUBLICATION
# UNIT 3 -> UNIT 4 -> UNIT 14
# ============================================================

def scan_refresh_market_analysis(config):

    global FRESH_RECONSTRUCTION_MARKET_SNAPSHOT
    global FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT

    global SCAN_LAST_ATR_SYMBOL
    global SCAN_LAST_ATR_TIME
    global SCAN_LAST_MARKET_SUCCESS

    market_symbol = str(
        config["exchange"]["market_symbol"]
    ).upper()

    market = fresh_reconstruction_unit_3()

    if not isinstance(market, dict):

        raise RuntimeError(
            "SCAN UNIT 3 SNAPSHOT INVALID"
        )

    FRESH_RECONSTRUCTION_MARKET_SNAPSHOT = (
        market
    )

    analysis = fresh_reconstruction_unit_4()

    if not isinstance(analysis, dict):

        raise RuntimeError(
            "SCAN UNIT 4 SNAPSHOT INVALID"
        )

    atr = scan_positive_decimal(
        analysis["atr14"],
        "ATR14",
    )

    FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT = (
        analysis
    )

    SCAN_LAST_ATR_SYMBOL = (
        market_symbol
    )

    SCAN_LAST_ATR_TIME = (
        _scan_time.time()
    )

    SCAN_LAST_MARKET_SUCCESS = (
        SCAN_LAST_ATR_TIME
    )

    print(
        "SCAN FRESH MARKET TIMESTAMP =",
        market.get("exchange_time_ms"),
        flush=True,
    )

    print(
        "SCAN REFRESHED ATR14 =",
        atr,
        flush=True,
    )

    print(
        "SCAN ATR SYMBOL =",
        SCAN_LAST_ATR_SYMBOL,
        flush=True,
    )

    return market, analysis


# ============================================================
# SYMBOL SWITCH RECONCILIATION
# EXISTING UNIT 8 PERSISTENT CONTROLLER
# ============================================================

def scan_reconcile_symbol(
    config,
    account,
):

    global FRESH_RECONSTRUCTION_SYMBOL_SWITCH_RESULT

    position_state = (
        scan_entry_position_state(
            account
        )
    )

    if not position_state["verified"]:

        raise RuntimeError(
            position_state["status"]
        )

    requested_market = _scan_os.getenv(
        "WEEX_SYMBOL",
        "BTCUSDT",
    ).strip().upper()

    discovery = (
        unit_8_discover_demo_contract(
            requested_market
        )
    )

    requested_demo = str(
        discovery.get("demo_symbol")
        or ""
    ).strip().upper()

    active_market = str(
        config["exchange"]["market_symbol"]
    ).upper()

    active_demo = str(
        config["exchange"]["demo_order_symbol"]
    ).upper()

    switch_result = unit_8_symbol_switch(
        requested_market=requested_market,

        requested_demo=requested_demo,

        positions=account["positions"],

        positions_verified=True,

        contract_verified=False,

        candidate_ready=(
            discovery.get("candidate_ready")
            is True
        ),
    )

    FRESH_RECONSTRUCTION_SYMBOL_SWITCH_RESULT = (
        switch_result
    )

    new_market = str(
        switch_result.get(
            "active_market_symbol",
            "",
        )
    ).upper()

    new_demo = str(
        switch_result.get(
            "active_demo_symbol",
            "",
        )
    ).upper()

    changed = (
        new_market != active_market

        or new_demo != active_demo
    )

    requested_active = (
        requested_market == new_market

        and requested_demo == new_demo
    )

    print(
        "SCAN SYMBOL SWITCH STATUS =",
        switch_result.get("status"),
        flush=True,
    )

    print(
        "SCAN ACTIVE MARKET SYMBOL =",
        new_market,
        flush=True,
    )

    print(
        "SCAN ACTIVE DEMO SYMBOL =",
        new_demo,
        flush=True,
    )

    print(
        "SCAN QUEUED MARKET SYMBOL =",
        switch_result.get(
            "queued_market_symbol"
        ),
        flush=True,
    )

    print(
        "SCAN QUEUED DEMO SYMBOL =",
        switch_result.get(
            "queued_demo_symbol"
        ),
        flush=True,
    )

    return {
        "changed": changed,

        "requested_active":
            requested_active,

        "market_symbol":
            new_market,

        "demo_symbol":
            new_demo,

        "status":
            switch_result.get("status"),

        "result":
            switch_result,
    }


# ============================================================
# COMPLETE MARKET AND ENTRY PIPELINE
# UNITS 3-12
# ============================================================

def scan_refresh_entry_pipeline():

    config = FRESH_RECONSTRUCTION_CONFIG

    # ========================================================
    # RESTORE LAST ACCEPTED CONFIGURATION
    # BEFORE NEW ENTRY SIZING
    # ========================================================

    scan_restore_accepted_configuration(
        config
    )

    # ========================================================
    # ACTIVE SYMBOL
    # ========================================================

    active_market, active_demo = (
        scan_refresh_active_pair(
            config
        )
    )

    # ========================================================
    # CONTRACT SPECIFICATIONS
    # ========================================================

    specifications_loaded = (
        unit_9_load_symbol_specifications(
            config,
            active_market,
        )
    )

    # Refresh market and ATR even when
    # contract specification retrieval fails.

    market, analysis = (
        scan_refresh_market_analysis(
            config
        )
    )

    if specifications_loaded is not True:

        return scan_idle_unit12_result(
            "CONTRACT_SPECIFICATIONS_PENDING"
        )

    # ========================================================
    # UNIT 5: MARKET REGIME
    # ========================================================

    candidate = (
        fresh_reconstruction_unit_5(
            config,
            analysis,
        )
    )

    # ========================================================
    # UNIT 6: SIGNAL QUALIFICATION
    # ========================================================

    execution = (
        fresh_reconstruction_unit_6(
            config,
            analysis,
            candidate,
        )
    )

    # ========================================================
    # UNIT 7: SIZING POLICY
    # ========================================================

    sizing = (
        fresh_reconstruction_unit_7(
            config,
            execution,
        )
    )

    # ========================================================
    # UNIT 8: ACCOUNT AND LEVERAGE
    # ========================================================

    account = (
        fresh_reconstruction_unit_8(
            config,
            sizing,
            market,
        )
    )

    if not isinstance(account, dict):

        raise RuntimeError(
            "SCAN UNIT 8 ACCOUNT INVALID"
        )

    # ========================================================
    # UNIVERSAL SYMBOL SWITCHING
    # ========================================================

    symbol_decision = (
        scan_reconcile_symbol(
            config,
            account,
        )
    )

    if symbol_decision["changed"]:

        print(
            "SCAN SYMBOL CHANGED =",
            symbol_decision["market_symbol"],
            flush=True,
        )

        print(
            "SCAN NEW SYMBOL REQUIRES FRESH DATA",
            flush=True,
        )

        # The next scan refreshes market data,
        # ATR and specifications for the new pair.
        #
        # Do not use the previous symbol's
        # market snapshot for new entry.

        return scan_idle_unit12_result(
            "SYMBOL_CHANGED_REFRESH_NEXT_SCAN"
        )

    # ========================================================
    # TP NET ROI ACCEPTANCE
    # ========================================================

    tp_decision = (
        unit_8_tp_net_roi_control(
            config,
            account,
            market,
        )
    )

    print(
        "SCAN TP NET ROI STATUS =",
        tp_decision.get("status"),
        flush=True,
    )

    print(
        "SCAN TP NET ROI ELIGIBLE =",
        tp_decision.get("eligible"),
        flush=True,
    )

    # ========================================================
    # INITIAL_USDT ACCEPTANCE
    # INDEPENDENT OF TP DECISION
    # ========================================================

    margin_decision = (
        unit_8_entry_margin_control(
            config,
            account,
            market,
        )
    )

    print(
        "SCAN ENTRY MARGIN STATUS =",
        margin_decision.get("status"),
        flush=True,
    )

    print(
        "SCAN UNIT 12 ENTRY ELIGIBLE =",
        margin_decision.get("eligible"),
        flush=True,
    )

    # ========================================================
    # NEW ENTRY CONFIGURATION DECISIONS
    # DOES NOT SUSPEND EXISTING POSITION MANAGEMENT
    # ========================================================

    if not symbol_decision[
        "requested_active"
    ]:

        return scan_idle_unit12_result(
            "SYMBOL_REQUEST_"
            + str(
                symbol_decision["status"]
            )
        )

    if tp_decision.get(
        "eligible"
    ) is not True:

        return scan_idle_unit12_result(
            "TP_NET_ROI_"
            + str(
                tp_decision.get("status")
            )
        )

    if margin_decision.get(
        "eligible"
    ) is not True:

        return scan_idle_unit12_result(
            "ENTRY_MARGIN_"
            + str(
                margin_decision.get("status")
            )
        )

    # ========================================================
    # REFRESH DOWNSTREAM SIZING AFTER ACCEPTANCE
    # ========================================================

    sizing = (
        fresh_reconstruction_unit_7(
            config,
            execution,
        )
    )

    account = (
        fresh_reconstruction_unit_8(
            config,
            sizing,
            market,
        )
    )

    if not isinstance(account, dict):

        raise RuntimeError(
            "SCAN REFRESHED ACCOUNT INVALID"
        )

    # ========================================================
    # UNIT 9: EXECUTABLE ENTRY SIZING
    # ========================================================

    entry = fresh_reconstruction_unit_9(
        config,
        account,
    )

    # ========================================================
    # UNIT 10: EXECUTION HANDOVER
    # ========================================================

    boundary = fresh_unit_10_hybrid_adapter(
        config,
        entry,
    )

    # ========================================================
    # UNIT 11: EXCHANGE ORDER PAYLOAD
    # ========================================================

    prepared = fresh_unit_11_hybrid_adapter(
        config,
        boundary,
    )

    # ========================================================
    # UNIT 12: INITIAL ENTRY EXECUTION
    # BOT_MODE REMAINS CONTROLLED BY UNIT 12
    # ========================================================

    submission = (
        fresh_unit_12_hybrid_execution_adapter(
            config,
            prepared,
        )
    )

    if not isinstance(submission, dict):

        raise RuntimeError(
            "SCAN UNIT 12 RESULT INVALID"
        )

    return submission


# ============================================================
# UNIT 13 TP EXECUTION NOTIFICATION
# CONFIRMED FILLS ONLY
# ============================================================

def scan_queue_unit13_notifications(
    unit13,
):

    outcomes = unit13.get(
        "position_results",
        [],
    )

    if not outcomes:

        outcomes = [unit13]

    queued = 0

    for outcome in outcomes:

        if not isinstance(
            outcome,
            dict,
        ):

            continue

        symbol = outcome.get(
            "symbol"
        )

        side = outcome.get(
            "position_side"
        )

        action = outcome.get(
            "tp_action"
        )

        if not isinstance(
            action,
            dict,
        ):

            continue

        stage = str(
            action.get(
                "stage",
                "",
            )
        ).upper()

        if stage not in (
            "TP1",
            "TP2",
        ):

            continue

        filled = scan_decimal(
            action.get(
                "filled_quantity",
                "0",
            )
        )

        if filled <= 0:

            continue

        order_id = (
            action.get("order_id")

            or action.get("client_id")
        )

        if not order_id:

            continue

        status = str(
            action.get(
                "status",
                "",
            )
        ).upper()

        notification_id = (
            "UNIT13:"

            + str(symbol)

            + ":"

            + str(side)

            + ":"

            + stage

            + ":"

            + str(order_id)

            + ":"

            + scan_config_amount(
                filled
            )
        )

        message = (
            "WEEX DEMO TP EXECUTION\n"

            f"Symbol: {symbol}\n"

            f"Position: {side}\n"

            f"Stage: {stage}\n"

            "Confirmed filled quantity: "

            f"{scan_config_amount(filled)}\n"

            f"Order ID: {order_id}\n"

            f"Exchange status: {status}"
        )

        unit15_queue_notification(
            notification_id,
            message,
        )

        queued += 1

    return queued


# ============================================================
# EXISTING POSITION MANAGEMENT
# UNIT 13 -> UNIT 14 -> UNIT 15
# ============================================================

def scan_manage_position(unit12_result):

    global FRESH_RECONSTRUCTION_UNIT_12_RESULT
    global FRESH_RECONSTRUCTION_UNIT_13_RESULT
    global FRESH_RECONSTRUCTION_UNIT_14_RESULT
    global FRESH_RECONSTRUCTION_UNIT_15_RESULT

    config = FRESH_RECONSTRUCTION_CONFIG

    FRESH_RECONSTRUCTION_UNIT_12_RESULT = (
        unit12_result
    )

    # ========================================================
    # UNIT 13: TP1 AND TP2 EXECUTION
    # ========================================================

    try:

        unit13 = (
            fresh_unit_13_hybrid_adapter(
                config,
                unit12_result,
            )
        )

        if not isinstance(
            unit13,
            dict,
        ):

            raise RuntimeError(
                "UNIT13_RESULT_INVALID"
            )

    except Exception as exc:

        print(
            "SCAN UNIT 13 ERROR =",
            repr(exc),
            flush=True,
        )

        _scan_traceback.print_exc()

        unit13 = unit_13_v4_base_result(
            unit12_result,
            "ERROR",
            str(exc),
        )

        unit13[
            "execution_error"
        ] = str(exc)

    FRESH_RECONSTRUCTION_UNIT_13_RESULT = (
        unit13
    )

    print(
        "SCAN UNIT 13 STATUS =",
        unit13.get("status"),
        flush=True,
    )

    # ========================================================
    # UNIT 14: INDEPENDENT POSITION MANAGEMENT
    #
    # H1 / H2
    # R1 / R2
    # B1-B5
    # ATR BREAK-EVEN
    # TP3 TRAILING
    # ========================================================

    try:

        unit14 = (
            fresh_unit_14_hybrid_adapter(
                config,
                unit13,
            )
        )

        if not isinstance(
            unit14,
            dict,
        ):

            raise RuntimeError(
                "UNIT14_RESULT_INVALID"
            )

    except Exception as exc:

        print(
            "SCAN UNIT 14 ERROR =",
            repr(exc),
            flush=True,
        )

        _scan_traceback.print_exc()

        unit14 = unit_14_v3_result(
            unit13
        )

        unit14.update({
            "status": "ERROR",

            "execution_error":
                str(exc),
        })

    FRESH_RECONSTRUCTION_UNIT_14_RESULT = (
        unit14
    )

    print(
        "SCAN UNIT 14 STATUS =",
        unit14.get("status"),
        flush=True,
    )

    # ========================================================
    # UNIT 13 CONFIRMED TP NOTIFICATIONS
    # REPORTING FAILURE DOES NOT BLOCK MANAGEMENT
    # ========================================================

    try:

        tp_notifications = (
            scan_queue_unit13_notifications(
                unit13
            )
        )

        print(
            "SCAN UNIT 13 TP NOTIFICATIONS =",
            tp_notifications,
            flush=True,
        )

    except Exception as exc:

        print(
            "SCAN UNIT 13 NOTIFICATION ERROR =",
            repr(exc),
            flush=True,
        )

    # ========================================================
    # UNIT 15: CONTINUOUS HANDOVER
    # REPORTING WORKER REMAINS INDEPENDENT
    # ========================================================

    try:

        unit15 = (
            fresh_unit_15_hybrid_adapter(
                config,
                unit14,
            )
        )

        if not isinstance(
            unit15,
            dict,
        ):

            raise RuntimeError(
                "UNIT15_RESULT_INVALID"
            )

    except Exception as exc:

        print(
            "SCAN UNIT 15 HANDOVER ERROR =",
            repr(exc),
            flush=True,
        )

        _scan_traceback.print_exc()

        unit15 = {
            "unit": 15,

            "status":
                "HANDOVER_ERROR",

            "errors":
                [str(exc)],

            "exchange_write":
                False,
        }

    FRESH_RECONSTRUCTION_UNIT_15_RESULT = (
        unit15
    )

    print(
        "SCAN UNIT 15 STATUS =",
        unit15.get("status"),
        flush=True,
    )

    print(
        "SCAN UNIT 15 HANDOVER =",
        unit15.get(
            "notification_result",
            {},
        ),
        flush=True,
    )

    print(
        "SCAN UNIT 15 ERRORS =",
        unit15.get(
            "errors",
            [],
        ),
        flush=True,
    )

    return unit13, unit14


# ============================================================
# MARKET REFRESH FALLBACK
# WHEN ENTRY PIPELINE FAILS
# ============================================================

def scan_management_market_refresh():

    config = FRESH_RECONSTRUCTION_CONFIG

    active_market = str(
        config["exchange"]["market_symbol"]
    ).upper()

    # Keep the currently configured symbol
    # for management of the existing position.

    try:

        market, analysis = (
            scan_refresh_market_analysis(
                config
            )
        )

        print(
            "SCAN MANAGEMENT ATR REFRESH = PASS",
            flush=True,
        )

        return True

    except Exception as exc:

        print(
            "SCAN MANAGEMENT ATR REFRESH = FAILED",
            flush=True,
        )

        print(
            "SCAN MANAGEMENT ATR ERROR =",
            repr(exc),
            flush=True,
        )

        print(
            "SCAN MANAGEMENT ATR SYMBOL =",
            SCAN_LAST_ATR_SYMBOL,
            flush=True,
        )

        print(
            "SCAN MANAGEMENT ACTIVE SYMBOL =",
            active_market,
            flush=True,
        )

        return False


# ============================================================
# REPORTING WORKER STATUS
# ============================================================

def scan_reporting_status():

    result = globals().get(
        "FRESH_RECONSTRUCTION_UNIT_15_RESULT",
        {},
    )

    if not isinstance(result, dict):

        return False

    if scan_result_has_error(
        result
    ):

        return False

    if result.get("errors"):

        return False

    return True


# ============================================================
# MANUAL POSITION CONTROL
# PRESERVE ORIGINAL DPC CONTROLLER
# ============================================================

def scan_manual_position_control():

    control_mode = _scan_os.getenv(
        "DEMO_POSITION_CONTROL",
        "OFF",
    ).strip().upper()

    if control_mode == "OFF":

        return {
            "active": False,

            "status": "OFF",
        }

    try:

        result = dpc_process()

        print(
            "SCAN DEMO CONTROL STATUS =",
            result,
            flush=True,
        )

        return {
            "active": True,

            "status":
                "MANUAL_CONTROL",

            "result":
                result,
        }

    except Exception as exc:

        print(
            "SCAN DEMO CONTROL ERROR =",
            repr(exc),
            flush=True,
        )

        _scan_traceback.print_exc()

        return {
            "active": True,

            "status":
                "MANUAL_CONTROL_ERROR",

            "error":
                str(exc),
        }


# ============================================================
# ONE COMPLETE CONTINUOUS SCAN
# ============================================================

def scan_one_cycle():

    global SCAN_NUMBER
    global SCAN_LAST_STATUS
    global SCAN_LAST_MANAGEMENT_SUCCESS

    if not SCAN_LOCK.acquire(
        blocking=False
    ):

        print(
            "SCAN ALREADY RUNNING",
            flush=True,
        )

        return

    entry_ok = False

    management_ok = False

    reporting_ok = False

    SCAN_LAST_STATUS = "RUNNING"

    try:

        SCAN_NUMBER += 1

        now = _SCAN_DT.now(
            SCAN_TZ
        )

        print("=" * 80, flush=True)

        print(
            "CONTINUOUS SCAN NUMBER =",
            SCAN_NUMBER,
            flush=True,
        )

        print(
            "SCAN TIME WAT =",
            now.isoformat(),
            flush=True,
        )

        print(
            "SCAN BOT_MODE =",
            _scan_os.getenv(
                "BOT_MODE",
                "PAUSE",
            ),
            flush=True,
        )

        # ====================================================
        # MANUAL POSITION CONTROLLER
        # ====================================================

        manual = (
            scan_manual_position_control()
        )

        if manual["active"]:

            SCAN_LAST_STATUS = (
                manual["status"]
            )

            return

        # ====================================================
        # MARKET REFRESH AND INITIAL ENTRY
        # ====================================================

        submission = (
            scan_idle_unit12_result(
                "ENTRY_NOT_ATTEMPTED"
            )
        )

        try:

            submission = (
                scan_refresh_entry_pipeline()
            )

            entry_ok = not (
                scan_result_has_error(
                    submission
                )
            )

            print(
                "SCAN UNIT 12 STATUS =",
                submission.get("status"),
                flush=True,
            )

            print(
                "SCAN UNIT 12 REASON =",
                submission.get("skip_reason"),
                flush=True,
            )

        except Exception as exc:

            print(
                "SCAN ENTRY PIPELINE ERROR =",
                repr(exc),
                flush=True,
            )

            _scan_traceback.print_exc()

            submission = (
                scan_error_unit12_result(
                    str(exc)
                )
            )

        # ====================================================
        # MARKET DATA FALLBACK
        # ENTRY FAILURE DOES NOT END THE SCAN
        # ====================================================

        if not entry_ok:

            scan_management_market_refresh()

        # ====================================================
        # EXISTING POSITION MANAGEMENT
        # INDEPENDENT OF ENTRY ELIGIBILITY
        # ====================================================

        try:

            unit13, unit14 = (
                scan_manage_position(
                    submission
                )
            )

            unit13_error = (
                scan_result_has_error(
                    unit13
                )
            )

            unit14_error = (
                scan_result_has_error(
                    unit14
                )
            )

            management_ok = not (
                unit13_error

                or unit14_error
            )

            if management_ok:

                SCAN_LAST_MANAGEMENT_SUCCESS = (
                    _scan_time.time()
                )

            print(
                "SCAN UNIT 13 MANAGEMENT ERROR =",
                unit13_error,
                flush=True,
            )

            print(
                "SCAN UNIT 14 MANAGEMENT ERROR =",
                unit14_error,
                flush=True,
            )

        except Exception as exc:

            management_ok = False

            print(
                "SCAN POSITION MANAGEMENT ERROR =",
                repr(exc),
                flush=True,
            )

            _scan_traceback.print_exc()

        # ====================================================
        # REPORTING DIAGNOSTIC
        # ====================================================

        reporting_ok = (
            scan_reporting_status()
        )

        # ====================================================
        # FINAL SCAN STATUS
        # ====================================================

        if entry_ok and management_ok:

            SCAN_LAST_STATUS = (
                "PASS"

                if reporting_ok

                else "PASS_REPORTING_ERROR"
            )

        elif management_ok:

            SCAN_LAST_STATUS = (
                "MANAGEMENT_ONLY"

                if reporting_ok

                else "MANAGEMENT_ONLY_REPORTING_ERROR"
            )

        elif entry_ok:

            SCAN_LAST_STATUS = (
                "POSITION_MANAGEMENT_ERROR"
            )

        else:

            SCAN_LAST_STATUS = (
                "ENTRY_AND_MANAGEMENT_ERROR"
            )

        print(
            "SCAN ENTRY PIPELINE SUCCESS =",
            entry_ok,
            flush=True,
        )

        print(
            "SCAN MANAGEMENT SUCCESS =",
            management_ok,
            flush=True,
        )

        print(
            "SCAN REPORTING SUCCESS =",
            reporting_ok,
            flush=True,
        )

    except Exception as exc:

        SCAN_LAST_STATUS = (
            "SCAN_EXECUTION_ERROR"
        )

        print(
            "SCAN EXECUTION ERROR =",
            repr(exc),
            flush=True,
        )

        _scan_traceback.print_exc()

    finally:

        # ====================================================
        # DELIVER PERSISTED CONFIGURATION NOTIFICATIONS
        # EVEN WHEN ENTRY OR MANAGEMENT FAILS
        # ====================================================

        try:

            scan_flush_configuration_notifications()

        finally:

            SCAN_LOCK.release()

        print(
            "SCAN FINAL STATUS =",
            SCAN_LAST_STATUS,
            flush=True,
        )

        print(
            "SCAN EXCHANGE ENVIRONMENT = DEMO",
            flush=True,
        )

        print(
            "SCAN CONTINUES = TRUE",
            flush=True,
        )


# ============================================================
# CONTINUOUS SCAN LOCAL VALIDATION
# NO EXCHANGE ORDER SUBMISSION
# ============================================================

def scan_validation_v3():

    tests = {}

    # ========================================================
    # PRECISION CONVERSION
    # ========================================================

    tests["NEGATIVE_PRECISION"] = (
        scan_precision_step(
            -1,
            "TEST",
        ) == Decimal("10")
    )

    tests["ZERO_PRECISION"] = (
        scan_precision_step(
            0,
            "TEST",
        ) == Decimal("1")
    )

    tests["POSITIVE_PRECISION"] = (
        scan_precision_step(
            3,
            "TEST",
        ) == Decimal("0.001")
    )

    tests["FRACTIONAL_QUANTITY"] = (
        scan_floor(
            "6.5",
            "0.5",
        ) == Decimal("6.5")
    )

    # ========================================================
    # TP CONFIGURATION PARSING
    # ========================================================

    tp = scan_parse_tp_roi(
        "TP1:20,TP2:40"
    )

    tests["TP_CONFIGURATION"] = (
        tp["TP1"] == Decimal("20")

        and tp["TP2"] == Decimal("40")
    )

    # ========================================================
    # IDLE AND ERROR DISTINCTION
    # ========================================================

    idle = scan_idle_unit12_result(
        "TEST"
    )

    error = scan_error_unit12_result(
        "TEST"
    )

    tests["IDLE_NOT_ERROR"] = (
        not scan_result_has_error(
            idle
        )
    )

    tests["ERROR_DETECTION"] = (
        scan_result_has_error(
            error
        )
    )

    # ========================================================
    # CONFIGURATION DATABASE
    # ========================================================

    try:

        db = scan_configuration_db()

        db.close()

        tests["CONFIGURATION_SQLITE"] = True

    except Exception:

        tests["CONFIGURATION_SQLITE"] = False

    # ========================================================
    # EXISTING UNIT INTERFACES
    # ========================================================

    interfaces = (
        "fresh_reconstruction_unit_3",

        "fresh_reconstruction_unit_4",

        "fresh_reconstruction_unit_5",

        "fresh_reconstruction_unit_6",

        "fresh_reconstruction_unit_7",

        "fresh_reconstruction_unit_8",

        "fresh_reconstruction_unit_9",

        "fresh_unit_10_hybrid_adapter",

        "fresh_unit_11_hybrid_adapter",

        "fresh_unit_12_hybrid_execution_adapter",

        "fresh_unit_13_hybrid_adapter",

        "fresh_unit_14_hybrid_adapter",

        "fresh_unit_15_hybrid_adapter",

        "unit_8_symbol_switch",

        "unit_8_symbol_telegram_flush",
    )

    for name in interfaces:

        tests[name] = callable(
            globals().get(name)
        )

    # ========================================================
    # VALIDATION DIAGNOSTICS
    # ========================================================

    for name, passed in tests.items():

        print(
            "SCAN TEST:",
            name,
            "=",

            "PASS"
            if passed
            else "FAIL",

            flush=True,
        )

    passed = sum(
        bool(value)

        for value in tests.values()
    )

    failed = len(tests) - passed

    print(
        "SCAN VALIDATION TESTS PASSED =",
        passed,
        flush=True,
    )

    print(
        "SCAN VALIDATION TESTS FAILED =",
        failed,
        flush=True,
    )

    print(
        "SCAN VALIDATION RESULT =",

        "PASS"
        if failed == 0
        else "FAIL",

        flush=True,
    )

    return failed == 0


# ============================================================
# CONTINUOUS SCAN SUPERVISOR
# ============================================================

def scan_forever():

    print("=" * 80, flush=True)

    print(
        "CONTINUOUS SCAN CONTROLLER V3 STARTED",
        flush=True,
    )

    print(
        "SCAN INTERVAL SECONDS =",
        SCAN_INTERVAL_SECONDS,
        flush=True,
    )

    print(
        "SCAN INITIAL_USDT CONTROLLER = V3",
        flush=True,
    )

    print(
        "SCAN TP NET ROI CONTROLLER = V3",
        flush=True,
    )

    print(
        "SCAN UNIVERSAL SYMBOL SWITCHING = ENABLED",
        flush=True,
    )

    print(
        "SCAN FRESH ATR PUBLICATION = ENABLED",
        flush=True,
    )

    print(
        "SCAN UNIT 13 = TP1 / TP2",
        flush=True,
    )

    print(
        "SCAN UNIT 14 = H1 H2 R1 R2 "
        "B1-B5 BE TP3",
        flush=True,
    )

    print(
        "SCAN UNIT 15 = CONTINUOUS HANDOVER",
        flush=True,
    )

    print(
        "SCAN MANAGEMENT INDEPENDENT OF BOT_MODE",
        flush=True,
    )

    # ========================================================
    # LOCAL VALIDATION
    # DIAGNOSTIC ONLY
    # ========================================================

    try:

        validation_ready = (
            scan_validation_v3()
        )

    except Exception as exc:

        validation_ready = False

        print(
            "SCAN VALIDATION ERROR =",
            repr(exc),
            flush=True,
        )

    print(
        "SCAN LOCAL VALIDATION READY =",
        validation_ready,
        flush=True,
    )

    # ========================================================
    # RESTORE ACCEPTED CONFIGURATION
    # ========================================================

    try:

        scan_restore_accepted_configuration(
            FRESH_RECONSTRUCTION_CONFIG
        )

    except Exception as exc:

        print(
            "SCAN CONFIGURATION RESTORE ERROR =",
            repr(exc),
            flush=True,
        )

    # ========================================================
    # RESTORE PENDING NOTIFICATION DELIVERY
    # ========================================================

    scan_flush_configuration_notifications()

    print("=" * 80, flush=True)

    # Original startup units have already
    # executed once before scan_forever.

    _scan_time.sleep(
        SCAN_INTERVAL_SECONDS
    )

    # ========================================================
    # CONTINUOUS EXECUTION
    # ========================================================

    while True:

        started = (
            _scan_time.monotonic()
        )

        try:

            scan_one_cycle()

        except Exception as exc:

            print(
                "SCAN SUPERVISOR ERROR =",
                repr(exc),
                flush=True,
            )

            _scan_traceback.print_exc()

        elapsed = (
            _scan_time.monotonic()
            - started
        )

        sleep_for = max(
            5.0,

            SCAN_INTERVAL_SECONDS
            - elapsed,
        )

        print(
            "SCAN ELAPSED SECONDS =",
            round(elapsed, 2),
            flush=True,
        )

        print(
            "SCAN NEXT SLEEP SECONDS =",
            round(sleep_for, 2),
            flush=True,
        )

        _scan_time.sleep(
            sleep_for
        )


# ============================================================
# END COMPLETE CONTINUOUS SCAN CONTROLLER V3
# END PART 3 OF 3
# ZERO INDENTATION
# ============================================================
#
# PRESERVE EXISTING MANUAL POSITION CONTROLLER
# AND ORIGINAL FINAL MAIN.PY ACTIVATION.
#
# DO NOT ADD A SECOND scan_forever() CALL.
#
# ============================================================

# ============================================================
# WEEX DEMO POSITION CONTROLLER V2
# COMPLETE REPLACEMENT
# ZERO INDENTATION
#
# COMPATIBLE WITH:
# UNIT 13 V6
# UNIT 14 V4
# UNIT 15 V6
# CONTINUOUS SCAN V3
#
# UNIVERSAL SYMBOL PRECISION
# PERSISTENT SQLITE RECONCILIATION
# INDEPENDENT LONG AND SHORT CLOSING
# ============================================================

import os as _dpc_os
import json as _dpc_json
import time as _dpc_time
import sqlite3 as _dpc_sql
import hashlib as _dpc_hashlib
import uuid as _dpc_uuid

from decimal import Decimal as _DPC_D
from decimal import ROUND_DOWN as _DPC_ROUND_DOWN


# ============================================================
# PERSISTENT DATABASE
# ============================================================

_DPC_JOURNAL_DIR = (
    "/var/data/demo_position_control"
)

_DPC_DB_PATH = _dpc_os.path.join(
    _DPC_JOURNAL_DIR,
    "manual_execution_v2.sqlite3",
)


# ============================================================
# EXISTING RENDER ENVIRONMENT INTERFACE
# ============================================================

def dpc_setting(name, default=""):

    return _dpc_os.getenv(
        name,
        default,
    ).strip()


# ============================================================
# DECIMAL HELPERS
# ============================================================

def dpc_decimal(value):

    number = _DPC_D(str(value))

    if not number.is_finite():

        raise ValueError(
            "DPC_INVALID_DECIMAL"
        )

    return number


def dpc_amount(value):

    return format(
        dpc_decimal(value).normalize(),
        "f",
    )


def dpc_now_ms():

    return int(
        _dpc_time.time() * 1000
    )


# ============================================================
# ACTIVE SYMBOL INTERFACE
# ============================================================

def dpc_symbols():

    market, demo = (
        unit_13_14_active_symbols()
    )

    return (
        str(market).upper(),
        str(demo).upper(),
    )


# ============================================================
# EXCHANGE POSITION RETRIEVAL
# ============================================================

def dpc_positions():

    positions = unit_14_v3_positions()

    if not isinstance(
        positions,
        dict,
    ):

        raise RuntimeError(
            "DPC_INVALID_POSITION_RESPONSE"
        )

    return positions


# ============================================================
# CURRENT EXCHANGE CONTRACT SPECIFICATIONS
# ============================================================

def dpc_contract_details():

    config = FRESH_RECONSTRUCTION_CONFIG

    market, demo = dpc_symbols()

    loaded = (
        unit_9_load_symbol_specifications(
            config,
            market,
        )
    )

    if loaded is not True:

        raise RuntimeError(
            "DPC_CONTRACT_SPECS_UNAVAILABLE"
        )

    contract = scan_contract_details(
        config
    )

    return {
        "market_symbol":
            market,

        "demo_symbol":
            demo,

        "quantity_step":
            dpc_decimal(
                contract["quantity_step"]
            ),

        "minimum_quantity":
            dpc_decimal(
                contract["minimum_quantity"]
            ),

        "contract_multiplier":
            dpc_decimal(
                contract["contract_multiplier"]
            ),
    }


# ============================================================
# POSITION ENTRY PRICE
# ============================================================

def dpc_entry_price(position):

    for key in (
        "avgPrice",
        "entryPrice",
        "openPriceAvg",
    ):

        raw = position.get(key)

        if raw is not None:

            try:

                value = dpc_decimal(raw)

                if value > 0:

                    return value

            except Exception:

                continue

    size = dpc_decimal(
        position.get("size", "0")
    )

    open_value = dpc_decimal(
        position.get("openValue", "0")
    )

    if size > 0 and open_value > 0:

        return open_value / size

    return None


# ============================================================
# POSITION INSPECTION
# ============================================================

def dpc_inspect():

    positions = dpc_positions()

    market, demo = dpc_symbols()

    mark = dpc_decimal(
        unit_14_v3_mark()
    )

    precision = (
        FRESH_RECONSTRUCTION_CONFIG.get(
            "market_precision",
            {},
        )
    )

    multiplier = None

    if (
        precision.get(
            "specifications_symbol"
        ) == market

        and precision.get(
            "symbol_specifications_confirmed"
        ) is True
    ):

        multiplier = dpc_decimal(
            precision.get(
                "contract_multiplier",
                1,
            )
        )

    print("=" * 80, flush=True)

    print(
        "DEMO POSITION CONTROLLER = INSPECT",
        flush=True,
    )

    print(
        "DEMO MARKET SYMBOL =",
        market,
        flush=True,
    )

    print(
        "DEMO ORDER SYMBOL =",
        demo,
        flush=True,
    )

    print(
        "DEMO MARK PRICE =",
        mark,
        flush=True,
    )

    print(
        "DEMO OPEN POSITIONS =",
        len(positions),
        flush=True,
    )

    for side, position in positions.items():

        size = dpc_decimal(
            position["size"]
        )

        entry = dpc_entry_price(
            position
        )

        leverage = position.get(
            "leverage",
            "UNAVAILABLE",
        )

        liquidation = position.get(
            "liquidationPrice",

            position.get(
                "liqPrice",
                "UNAVAILABLE",
            ),
        )

        pnl = None

        if (
            entry is not None
            and multiplier is not None
        ):

            if side == "LONG":

                pnl = (
                    mark - entry
                ) * size * multiplier

            elif side == "SHORT":

                pnl = (
                    entry - mark
                ) * size * multiplier

        print("-" * 60, flush=True)

        print(
            "POSITION SIDE =",
            side,
            flush=True,
        )

        print(
            "POSITION SIZE =",
            size,
            flush=True,
        )

        print(
            "ENTRY PRICE =",
            entry,
            flush=True,
        )

        print(
            "MARK PRICE =",
            mark,
            flush=True,
        )

        print(
            "LEVERAGE =",
            leverage,
            flush=True,
        )

        print(
            "LIQUIDATION PRICE =",
            liquidation,
            flush=True,
        )

        print(
            "ESTIMATED UNREALIZED PNL =",

            pnl
            if pnl is not None
            else "UNAVAILABLE",

            flush=True,
        )

        print(
            "PNL EXCLUDES FEES AND FUNDING",
            flush=True,
        )

    print("=" * 80, flush=True)

    return positions


# ============================================================
# SQLITE MANUAL EXECUTION DATABASE
# EXISTING JSON JOURNAL FILES ARE PRESERVED
# ============================================================

def dpc_db():

    _dpc_os.makedirs(
        _DPC_JOURNAL_DIR,
        exist_ok=True,
    )

    db = _dpc_sql.connect(
        _DPC_DB_PATH,
        timeout=30,
        isolation_level=None,
    )

    db.row_factory = _dpc_sql.Row

    db.execute(
        "PRAGMA journal_mode=WAL"
    )

    db.execute("""
        CREATE TABLE IF NOT EXISTS
        dpc_commands_v2 (
            command_key TEXT PRIMARY KEY,
            command_id TEXT NOT NULL,
            symbol TEXT NOT NULL,
            position_side TEXT NOT NULL,
            position_identity TEXT NOT NULL,
            original_quantity TEXT NOT NULL,
            state TEXT NOT NULL,
            created_at INTEGER NOT NULL,
            updated_at INTEGER NOT NULL
        )
    """)

    db.execute("""
        CREATE TABLE IF NOT EXISTS
        dpc_orders_v2 (
            client_id TEXT PRIMARY KEY,
            command_key TEXT NOT NULL,
            symbol TEXT NOT NULL,
            position_side TEXT NOT NULL,
            quantity TEXT NOT NULL,
            confirmed_filled TEXT NOT NULL DEFAULT '0',
            exchange_order_id TEXT,
            state TEXT NOT NULL,
            created_at INTEGER NOT NULL,
            updated_at INTEGER NOT NULL
        )
    """)

    db.execute("""
        CREATE INDEX IF NOT EXISTS
        dpc_order_command_index_v2
        ON dpc_orders_v2 (
            command_key
        )
    """)

    return db


# ============================================================
# COMMAND IDENTITY
# SEPARATE LONG AND SHORT COMMAND RECORDS
# ============================================================

def dpc_command_key(
    command_id,
    symbol,
    side,
):

    raw = (
        str(command_id)

        + "|"

        + str(symbol)

        + "|"

        + str(side)
    )

    return _dpc_hashlib.sha256(
        raw.encode("utf-8")
    ).hexdigest()


# ============================================================
# POSITION IDENTITY
# ============================================================

def dpc_position_identity(position):

    return unit_13_cycle_id(
        position
    )


# ============================================================
# LEGACY COMMAND JOURNAL INSPECTION
# ============================================================

def dpc_legacy_command_exists(
    command_id,
):

    digest = _dpc_hashlib.sha256(
        command_id.encode("utf-8")
    ).hexdigest()

    path = _dpc_os.path.join(
        _DPC_JOURNAL_DIR,
        digest + ".json",
    )

    return _dpc_os.path.isfile(
        path
    )


# ============================================================
# READ EXISTING COMMAND
# ============================================================

def dpc_read_command(command_key):

    db = dpc_db()

    try:

        row = db.execute("""
            SELECT *
            FROM dpc_commands_v2
            WHERE command_key = ?
        """, (
            command_key,
        )).fetchone()

        return (
            dict(row)
            if row is not None
            else None
        )

    finally:

        db.close()


# ============================================================
# REGISTER MANUAL CLOSE COMMAND
# ============================================================

def dpc_command_claim(
    command_id,
    symbol,
    side,
    position,
):

    command_key = dpc_command_key(
        command_id,
        symbol,
        side,
    )

    identity = dpc_position_identity(
        position
    )

    quantity = dpc_decimal(
        position["size"]
    )

    now = dpc_now_ms()

    db = dpc_db()

    try:

        db.execute("""
            INSERT OR IGNORE INTO
            dpc_commands_v2 (
                command_key,
                command_id,
                symbol,
                position_side,
                position_identity,
                original_quantity,
                state,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            command_key,

            command_id,

            symbol,

            side,

            identity,

            str(quantity),

            "ACTIVE",

            now,

            now,
        ))

    finally:

        db.close()

    return dpc_read_command(
        command_key
    )


# ============================================================
# UPDATE COMMAND STATE
# ============================================================

def dpc_update_command(
    command_key,
    state,
):

    db = dpc_db()

    try:

        db.execute("""
            UPDATE dpc_commands_v2
            SET
                state = ?,
                updated_at = ?
            WHERE command_key = ?
        """, (
            state,

            dpc_now_ms(),

            command_key,
        ))

    finally:

        db.close()


# ============================================================
# READ COMMAND ORDER ATTEMPTS
# ============================================================

def dpc_read_orders(command_key):

    db = dpc_db()

    try:

        rows = db.execute("""
            SELECT *
            FROM dpc_orders_v2
            WHERE command_key = ?
            ORDER BY created_at
        """, (
            command_key,
        )).fetchall()

        return [
            dict(row)
            for row in rows
        ]

    finally:

        db.close()


# ============================================================
# TERMINAL EXCHANGE ORDER STATES
# ============================================================

def dpc_terminal(state):

    return str(state).upper() in (
        "FILLED",
        "CANCELED",
        "CANCELLED",
        "REJECTED",
        "EXPIRED",
    )


# ============================================================
# ATOMIC ORDER CLAIM
# ONLY ONE UNRESOLVED ATTEMPT PER COMMAND
# ============================================================

def dpc_order_claim(
    command,
    quantity,
):

    db = dpc_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        rows = db.execute("""
            SELECT state
            FROM dpc_orders_v2
            WHERE command_key = ?
        """, (
            command["command_key"],
        )).fetchall()

        for row in rows:

            if not dpc_terminal(
                row["state"]
            ):

                db.execute("ROLLBACK")

                return None

        client_id = (
            "DPC-"
            + _dpc_uuid.uuid4().hex[:24]
        )

        now = dpc_now_ms()

        db.execute("""
            INSERT INTO dpc_orders_v2 (
                client_id,
                command_key,
                symbol,
                position_side,
                quantity,
                confirmed_filled,
                state,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            client_id,

            command["command_key"],

            command["symbol"],

            command["position_side"],

            str(quantity),

            "0",

            "SUBMITTING",

            now,

            now,
        ))

        db.execute("COMMIT")

        return client_id

    except Exception:

        if db.in_transaction:

            db.execute("ROLLBACK")

        raise

    finally:

        db.close()


# ============================================================
# UPDATE ORDER ATTEMPT
# PRESERVE CONFIRMED FILLED QUANTITY
# ============================================================

def dpc_update_order(
    client_id,
    state,
    exchange_order_id=None,
    confirmed_filled=None,
):

    db = dpc_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        row = db.execute("""
            SELECT *
            FROM dpc_orders_v2
            WHERE client_id = ?
        """, (
            client_id,
        )).fetchone()

        if row is None:

            db.execute("ROLLBACK")

            return False

        previous_filled = dpc_decimal(
            row["confirmed_filled"]
        )

        if confirmed_filled is None:

            filled = previous_filled

        else:

            filled = max(
                previous_filled,

                dpc_decimal(
                    confirmed_filled
                ),
            )

        previous_id = row[
            "exchange_order_id"
        ]

        if (
            previous_id

            and exchange_order_id

            and str(previous_id)
            != str(exchange_order_id)
        ):

            raise RuntimeError(
                "DPC_EXCHANGE_ORDER_ID_CONFLICT"
            )

        order_id = (
            exchange_order_id
            or previous_id
        )

        if row["state"] == "FILLED":

            state = "FILLED"

        db.execute("""
            UPDATE dpc_orders_v2
            SET
                state = ?,
                confirmed_filled = ?,
                exchange_order_id = ?,
                updated_at = ?
            WHERE client_id = ?
        """, (
            str(state).upper(),

            str(filled),

            order_id,

            dpc_now_ms(),

            client_id,
        ))

        db.execute("COMMIT")

        return True

    except Exception:

        if db.in_transaction:

            db.execute("ROLLBACK")

        raise

    finally:

        db.close()


# ============================================================
# EXCHANGE ORDER HISTORY
# ============================================================

def dpc_history(symbol):

    history = unit_14_v3_history(
        demo_symbol=symbol,
    )

    if not isinstance(history, list):

        raise RuntimeError(
            "DPC_INVALID_HISTORY_RESPONSE"
        )

    return history


# ============================================================
# MATCH EXACT MANUAL CLOSE ORDER
# ============================================================

def dpc_match_order(
    attempt,
    history,
):

    matches = []

    expected_side = (
        "SELL"

        if attempt["position_side"] == "LONG"

        else "BUY"
    )

    for record in history:

        if not isinstance(
            record,
            dict,
        ):

            continue

        client_id = (
            record.get("clientOrderId")

            or record.get(
                "newClientOrderId"
            )
        )

        order_id = record.get(
            "orderId"
        )

        client_match = (
            client_id is not None

            and str(client_id)
            == attempt["client_id"]
        )

        exchange_match = (
            attempt.get(
                "exchange_order_id"
            ) is not None

            and order_id is not None

            and str(order_id)
            == str(
                attempt["exchange_order_id"]
            )
        )

        if not (
            client_match
            or exchange_match
        ):

            continue

        if str(
            record.get("symbol", "")
        ).upper() != attempt["symbol"]:

            continue

        if str(
            record.get(
                "positionSide",
                "",
            )
        ).upper() != attempt[
            "position_side"
        ]:

            continue

        if str(
            record.get("side", "")
        ).upper() != expected_side:

            continue

        matches.append(record)

    if not matches:

        return None

    return max(
        matches,

        key=lambda record: (
            dpc_decimal(
                record.get(
                    "executedQty",
                    "0",
                ) or "0"
            ),

            int(
                record.get(
                    "updateTime",
                    0,
                ) or 0
            ),
        ),
    )


# ============================================================
# RECONCILE ALL ATTEMPTS FOR ONE COMMAND
# ============================================================

def dpc_reconcile_command(command):

    attempts = dpc_read_orders(
        command["command_key"]
    )

    if attempts:

        history = dpc_history(
            command["symbol"]
        )

        for attempt in attempts:

            if dpc_terminal(
                attempt["state"]
            ):

                continue

            matched = dpc_match_order(
                attempt,
                history,
            )

            if matched is None:

                continue

            filled = dpc_decimal(
                matched.get(
                    "executedQty",
                    "0",
                ) or "0"
            )

            state = str(
                matched.get(
                    "status",
                    attempt["state"],
                )
            ).upper()

            dpc_update_order(
                attempt["client_id"],

                state,

                matched.get("orderId"),

                filled,
            )

    attempts = dpc_read_orders(
        command["command_key"]
    )

    confirmed = sum(
        (
            dpc_decimal(
                attempt[
                    "confirmed_filled"
                ]
            )

            for attempt in attempts
        ),

        _DPC_D("0"),
    )

    pending = any(
        not dpc_terminal(
            attempt["state"]
        )

        for attempt in attempts
    )

    original = dpc_decimal(
        command["original_quantity"]
    )

    return {
        "confirmed_filled":
            confirmed,

        "pending":
            pending,

        "original_quantity":
            original,

        "remaining_quantity":
            max(
                _DPC_D("0"),

                original - confirmed,
            ),

        "attempts":
            attempts,
    }


# ============================================================
# MANUAL CLOSE NOTIFICATION
# CONFIRMED EXECUTION ONLY
# ============================================================

def dpc_notify_completion(
    command,
    confirmed_quantity,
):

    notification_id = (
        "DPC:"

        + command["command_key"]

        + ":"

        + dpc_amount(
            confirmed_quantity
        )
    )

    message = (
        "WEEX DEMO MANUAL CLOSE\n"

        f"Symbol: {command['symbol']}\n"

        f"Position: {command['position_side']}\n"

        "Confirmed closed quantity: "

        f"{dpc_amount(confirmed_quantity)}\n"

        "Status: CLOSED_CONFIRMED"
    )

    try:

        unit15_queue_notification(
            notification_id,
            message,
        )

    except Exception as exc:

        print(
            "DPC NOTIFICATION ERROR =",
            repr(exc),
            flush=True,
        )


# ============================================================
# SUBMIT MANUAL MARKET CLOSE
# REUSE UNIT 14 EXECUTION INTERFACE
# ============================================================

def dpc_submit_close(
    command,
    quantity,
):

    client_id = dpc_order_claim(
        command,
        quantity,
    )

    if client_id is None:

        return "RECONCILIATION_PENDING"

    print(
        "DEMO CONTROL SUBMITTING CLOSE =",
        command["position_side"],
        flush=True,
    )

    print(
        "DEMO CONTROL CLOSE QUANTITY =",
        quantity,
        flush=True,
    )

    print(
        "DEMO CONTROL CLIENT ORDER ID =",
        client_id,
        flush=True,
    )

    try:

        reply = unit_14_submit_close(
            command["symbol"],

            command["position_side"],

            quantity,

            client_id,
        )

    except Exception as exc:

        dpc_update_order(
            client_id,
            "ACK_UNKNOWN",
        )

        print(
            "DEMO CONTROL ACK UNKNOWN =",
            repr(exc),
            flush=True,
        )

        return "ACK_UNKNOWN"

    print(
        "DEMO CONTROL ORDER RESPONSE =",
        reply,
        flush=True,
    )

    if isinstance(reply, dict):

        order_id = reply.get(
            "orderId"
        )

        if order_id:

            dpc_update_order(
                client_id,

                "ACKNOWLEDGED",

                order_id,
            )

            return "ACKNOWLEDGED"

        response_status = str(
            reply.get(
                "status",
                "",
            )
        ).upper()

        if response_status == "REJECTED":

            dpc_update_order(
                client_id,
                "REJECTED",
            )

            return "REJECTED"

    dpc_update_order(
        client_id,
        "ACK_UNKNOWN",
    )

    return "ACK_UNKNOWN"


# ============================================================
# COMPLETE MANUAL POSITION CLOSE
# PERSISTENT RECONCILIATION AND PARTIAL FILL CONTINUATION
# ============================================================

def dpc_close(
    side,
    command_id,
):

    side = str(side).upper()

    if side not in (
        "LONG",
        "SHORT",
    ):

        raise ValueError(
            "DPC_INVALID_POSITION_SIDE"
        )

    market, symbol = dpc_symbols()

    command_key = dpc_command_key(
        command_id,
        symbol,
        side,
    )

    command = dpc_read_command(
        command_key
    )

    # ========================================================
    # PRESERVE COMPLETED COMMANDS
    # DO NOT CLOSE A NEW POSITION WITH AN OLD COMMAND
    # ========================================================

    if command is not None:

        if command["state"] in (
            "CLOSED_CONFIRMED",
            "POSITION_CHANGED",
            "POSITION_ALREADY_FLAT",
        ):

            return command["state"]

    # ========================================================
    # LEGACY JOURNAL COMPATIBILITY
    # OLD UNRESOLVED COMMANDS REQUIRE A NEW EXPLICIT ID
    # ========================================================

    if command is None:

        if dpc_legacy_command_exists(
            command_id
        ):

            return "LEGACY_COMMAND_REQUIRES_REVIEW"

    positions = dpc_positions()

    position = positions.get(
        side
    )

    # ========================================================
    # REGISTER NEW COMMAND
    # ========================================================

    if command is None:

        if position is None:

            return "NO_POSITION"

        command = dpc_command_claim(
            command_id,

            symbol,

            side,

            position,
        )

    # ========================================================
    # RECONCILE PREVIOUS ATTEMPTS
    # ========================================================

    reconciliation = (
        dpc_reconcile_command(
            command
        )
    )

    confirmed = reconciliation[
        "confirmed_filled"
    ]

    print(
        "DEMO CONTROL CONFIRMED FILLED =",
        confirmed,
        flush=True,
    )

    print(
        "DEMO CONTROL PENDING ORDER =",
        reconciliation["pending"],
        flush=True,
    )

    # ========================================================
    # RE-READ EXCHANGE POSITION AFTER RECONCILIATION
    # ========================================================

    position = dpc_positions().get(
        side
    )

    if position is None:

        if (
            not reconciliation["pending"]

            and confirmed >= reconciliation[
                "original_quantity"
            ]
        ):

            dpc_update_command(
                command_key,
                "CLOSED_CONFIRMED",
            )

            dpc_notify_completion(
                command,
                confirmed,
            )

            return "CLOSED_CONFIRMED"

        if reconciliation["pending"]:

            return "FLAT_RECONCILIATION_PENDING"

        dpc_update_command(
            command_key,
            "POSITION_ALREADY_FLAT",
        )

        return "POSITION_ALREADY_FLAT"

    # ========================================================
    # DO NOT REUSE COMMAND ON A DIFFERENT POSITION
    # ========================================================

    current_identity = (
        dpc_position_identity(
            position
        )
    )

    if current_identity != command[
        "position_identity"
    ]:

        if reconciliation["pending"]:

            return "POSITION_CHANGED_RECONCILIATION_PENDING"

        dpc_update_command(
            command_key,
            "POSITION_CHANGED",
        )

        return "POSITION_CHANGED"

    # ========================================================
    # UNKNOWN OR OPEN ORDER
    # RECONCILE BEFORE ANOTHER SUBMISSION
    # ========================================================

    if reconciliation["pending"]:

        return "RECONCILIATION_PENDING"

    # ========================================================
    # CURRENT CONTRACT QUANTITY PRECISION
    # ========================================================

    contract = dpc_contract_details()

    step = contract[
        "quantity_step"
    ]

    minimum = contract[
        "minimum_quantity"
    ]

    current_size = dpc_decimal(
        position["size"]
    )

    remaining_target = reconciliation[
        "remaining_quantity"
    ]

    quantity = min(
        current_size,
        remaining_target,
    )

    quantity = (
        quantity / step
    ).to_integral_value(
        rounding=_DPC_ROUND_DOWN
    ) * step

    if quantity <= 0:

        return "TARGET_FILLED_POSITION_REMAINS"

    if quantity < minimum:

        print(
            "DEMO CONTROL REMAINING QUANTITY =",
            quantity,
            flush=True,
        )

        print(
            "DEMO CONTROL EXCHANGE MINIMUM =",
            minimum,
            flush=True,
        )

        return "BELOW_EXCHANGE_MINIMUM"

    # ========================================================
    # IMMEDIATE POSITION RECHECK
    # ========================================================

    latest = dpc_positions().get(
        side
    )

    if latest is None:

        return "POSITION_CHANGED"

    if dpc_position_identity(
        latest
    ) != current_identity:

        return "POSITION_CHANGED"

    latest_size = dpc_decimal(
        latest["size"]
    )

    if latest_size != current_size:

        return "POSITION_SIZE_CHANGED"

    # ========================================================
    # EXECUTE REMAINING CLOSE QUANTITY
    # ========================================================

    submission = dpc_submit_close(
        command,
        quantity,
    )

    print(
        "DEMO CONTROL SUBMISSION STATUS =",
        submission,
        flush=True,
    )

    # ========================================================
    # IMMEDIATE EXCHANGE RECONCILIATION
    # ========================================================

    reconciliation = (
        dpc_reconcile_command(
            command
        )
    )

    confirmed = reconciliation[
        "confirmed_filled"
    ]

    remaining_position = (
        dpc_positions().get(side)
    )

    if (
        remaining_position is None

        and not reconciliation["pending"]

        and confirmed >= reconciliation[
            "original_quantity"
        ]
    ):

        dpc_update_command(
            command_key,
            "CLOSED_CONFIRMED",
        )

        dpc_notify_completion(
            command,
            confirmed,
        )

        return "CLOSED_CONFIRMED"

    if reconciliation["pending"]:

        return "RECONCILIATION_PENDING"

    if remaining_position is None:

        dpc_update_command(
            command_key,
            "POSITION_ALREADY_FLAT",
        )

        return "POSITION_ALREADY_FLAT"

    return "REMAINING_POSITION_PENDING"


# ============================================================
# RENDER MANUAL POSITION COMMAND PROCESSOR
# EXISTING ENVIRONMENT VARIABLES PRESERVED
# ============================================================

def dpc_process():

    command = dpc_setting(
        "DEMO_POSITION_CONTROL",
        "OFF",
    ).upper()

    arm = dpc_setting(
        "DEMO_CONTROL_ARM",
        "NO",
    ).upper()

    command_id = dpc_setting(
        "DEMO_CONTROL_COMMAND_ID",
        "",
    )

    # Refresh the active symbol because
    # manual mode bypasses the entry pipeline.

    scan_refresh_active_pair(
        FRESH_RECONSTRUCTION_CONFIG
    )

    if command == "OFF":

        return "OFF"

    # ========================================================
    # INSPECTION COMMANDS
    # ========================================================

    if command in (
        "INSPECT",
        "STATUS",
    ):

        dpc_inspect()

        return "INSPECTED"

    # ========================================================
    # EXISTING MANUAL CLOSE COMMANDS
    # ========================================================

    if command not in (
        "CLOSE_LONG",
        "CLOSE_SHORT",
        "CLOSE_ALL",
    ):

        print(
            "DEMO CONTROL UNKNOWN COMMAND =",
            command,
            flush=True,
        )

        return "REJECTED"

    if arm != "YES":

        print(
            "DEMO CONTROL CLOSE NOT ARMED",
            flush=True,
        )

        return "NOT_ARMED"

    if not command_id:

        print(
            "DEMO CONTROL COMMAND ID REQUIRED",
            flush=True,
        )

        return "REJECTED"

    # ========================================================
    # INDEPENDENT LONG AND SHORT CLOSING
    # ========================================================

    if command == "CLOSE_ALL":

        results = {}

        for side in (
            "LONG",
            "SHORT",
        ):

            try:

                results[side] = dpc_close(
                    side,

                    command_id
                    + "-"
                    + side,
                )

            except Exception as exc:

                results[side] = (
                    "ERROR:"
                    + str(exc)
                )

                print(
                    "DEMO CONTROL SIDE ERROR =",
                    side,
                    repr(exc),
                    flush=True,
                )

        print(
            "DEMO CONTROL CLOSE ALL RESULTS =",
            results,
            flush=True,
        )

        completed_states = (
            "CLOSED_CONFIRMED",
            "NO_POSITION",
            "POSITION_ALREADY_FLAT",
        )

        if all(
            state in completed_states

            for state in results.values()
        ):

            return "CLOSE_ALL_CONFIRMED_FLAT"

        return (
            "CLOSE_ALL_PENDING:"
            + _dpc_json.dumps(results)
        )

    # ========================================================
    # SINGLE POSITION CLOSING
    # ========================================================

    side = command.split(
        "_",
        1,
    )[1]

    result = dpc_close(
        side,
        command_id,
    )

    print(
        "DEMO CONTROL RESULT =",
        result,
        flush=True,
    )

    return result


# ============================================================
# END WEEX DEMO POSITION CONTROLLER V2
# ZERO INDENTATION
# ============================================================


# ============================================================
# START COMPLETE CONTINUOUS SCAN CONTROLLER V3
# ALL FUNCTIONS NOW DEFINED
# SINGLE ACTIVATION
# ============================================================

scan_forever()


# ============================================================
# END COMPLETE MAIN.PY
# ============================================================
