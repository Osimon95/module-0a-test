

# ============================================================
# COMPLETE UNIT 14 V6 RECONSTRUCTION
# PART 1 OF 4
# DIRECT EXCHANGE EXECUTION FOUNDATION
# COMPATIBLE WITH UNIT 13 V8 HANDOVER
# ZERO INDENTATION
# ============================================================

import os
import json
import time
import uuid
import hashlib
import sqlite3
import urllib.parse

from decimal import Decimal, ROUND_DOWN


# ============================================================
# 14.01 EXCHANGE ENDPOINTS
# ============================================================

UNIT14_V3_BASE = "https://api-contract.weex.com"

UNIT14_V3_POSITION = "/capi/v3/sim/position/allPosition"

UNIT14_V3_BALANCE = "/capi/v3/sim/balance"

UNIT14_V3_HISTORY = "/capi/v3/sim/order/history"

UNIT14_V3_ORDER = "/capi/v3/sim/order"


UNIT14_HEDGE_ACTIONS = (
    "H1-C",
    "H1-H",
    "H2-C",
    "H2-H",
    "R1-C",
    "R1-O",
    "R2-C",
    "R2-O",
)

UNIT14_BACKUP_ACTIONS = (
    "B1",
    "B2",
    "B3",
    "B4",
    "B5",
)

UNIT14_PROFIT_ACTIONS = (
    "BE-C",
    "TP3-C",
)

UNIT14_STAGE_ACTIONS = (
    UNIT14_HEDGE_ACTIONS
    + UNIT14_BACKUP_ACTIONS
    + UNIT14_PROFIT_ACTIONS
)


# ============================================================
# 14.02 DECIMAL AND QUANTITY UTILITIES
# ============================================================

def unit_14_v3_D(
    value,
    name="VALUE",
    zero=False,
):

    return Decimal(str(value))


def unit_14_amount(value):

    return format(
        Decimal(str(value)),
        "f",
    )


def unit_14_v3_floor(value, step):

    value = Decimal(str(value))

    step = Decimal(str(step))

    return (
        value / step
    ).to_integral_value(
        rounding=ROUND_DOWN
    ) * step


def unit_14_opposite_side(side):

    return {
        "LONG": "SHORT",
        "SHORT": "LONG",
    }[str(side).upper()]


# ============================================================
# 14.03 UNIVERSAL ACTIVE SYMBOL
# EXISTING RENDER SYMBOL HANDOVER
# ============================================================

def unit_14_active_symbols():

    return unit_13_14_active_symbols()


# ============================================================
# 14.04 SHARED AUTHENTICATED EXCHANGE REQUEST
# ============================================================

def unit_14_v3_signed_request(
    method,
    path,
    query="",
    payload=None,
):

    if method.upper() == "GET":

        params = (

            urllib.parse.parse_qsl(
                query,
                keep_blank_values=True,
            )

            if isinstance(query, str)

            else query
        )

        return unit_13_v4_signed_request(

            method,

            path,

            params or None,
        )

    return unit_13_v4_signed_request(

        method,

        path,

        payload,
    )


# ============================================================
# 14.05 EXCHANGE RESPONSE RECORDS
# ============================================================

def unit_14_response_records(response):

    if isinstance(response, list):

        return response

    if isinstance(response, dict):

        for key in (

            "data",
            "list",
            "rows",
            "records",
            "orders",
            "positions",
            "balances",
            "orderList",
        ):

            if key in response:

                return unit_14_response_records(
                    response[key]
                )

    raise RuntimeError(

        "UNIT 14 UNRECOGNIZED EXCHANGE RESPONSE: "

        + str(response)
    )


# ============================================================
# 14.06 CURRENT EXCHANGE POSITIONS
# LONG AND SHORT
# ============================================================

def unit_14_v3_positions():

    _, symbol = unit_14_active_symbols()

    response = unit_14_v3_signed_request(

        "GET",

        UNIT14_V3_POSITION,
    )

    rows = unit_14_response_records(
        response
    )

    positions = {}

    for position in rows:

        current_symbol = str(

            position.get("symbol")
            or ""

        ).upper()

        if current_symbol != symbol.upper():

            continue

        size = Decimal(

            str(
                position.get("size")
                or 0
            )
        )

        side = str(

            position.get("side")
            or ""

        ).upper()

        if size > 0 and side in (
            "LONG",
            "SHORT",
        ):

            positions[side] = position

    return positions


def unit_14_v3_position(side=None):

    positions = unit_14_v3_positions()

    if side is not None:

        return positions.get(
            str(side).upper()
        )

    if len(positions) == 1:

        return next(
            iter(positions.values())
        )

    return None


def unit_14_position_quantities():

    positions = unit_14_v3_positions()

    return {

        side: Decimal(

            str(

                positions.get(
                    side,
                    {},
                ).get("size")

                or 0
            )
        )

        for side in (
            "LONG",
            "SHORT",
        )
    }


# ============================================================
# 14.07 AVAILABLE EXCHANGE BALANCE
# USED FOR PROGRESSIVE OPENING QUANTITY
# NOT FOR POSITION CLOSURES
# ============================================================

def unit_14_v3_balance():

    response = unit_14_v3_signed_request(

        "GET",

        UNIT14_V3_BALANCE,
    )

    rows = unit_14_response_records(
        response
    )

    for row in rows:

        if str(

            row.get("asset")
            or ""

        ).upper() == "SUSDT":

            return Decimal(

                str(
                    row["availableBalance"]
                )
            )

    raise RuntimeError(
        "UNIT 14 SUSDT BALANCE MISSING"
    )


# ============================================================
# 14.08 EXCHANGE ORDER HISTORY
# TRANSACTION ACCOUNTING
# ============================================================

def unit_14_v3_history(
    demo_symbol=None,
    start_time=None,
    end_time=None,
):

    if demo_symbol is None:

        _, demo_symbol = (
            unit_14_active_symbols()
        )

    orders = []

    for page in range(20):

        params = {

            "symbol": demo_symbol,

            "limit": 1000,

            "page": page,
        }

        if start_time is not None:

            params["startTime"] = int(
                start_time
            )

        if end_time is not None:

            params["endTime"] = int(
                end_time
            )

        response = (
            unit_14_v3_signed_request(

                "GET",

                UNIT14_V3_HISTORY,

                params,
            )
        )

        batch = (
            unit_14_response_records(
                response
            )
        )

        orders.extend(batch)

        if len(batch) < 1000:

            break

    return orders


# ============================================================
# 14.09 CURRENT MARK AND DYNAMIC ATR
# ============================================================

def unit_14_v3_mark():

    return Decimal(

        str(
            unit_13_v4_mark_price()
        )
    )


def unit_14_current_atr():

    return Decimal(

        str(

            FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT[
                "atr14"
            ]
        )
    )


# ============================================================
# 14.10 POSITION IDENTITY AND DETAILS
# ============================================================

def unit_14_v3_trade_key(position):

    return unit_13_cycle_id(
        position
    )


def unit_14_position_details(position):

    D = unit_14_v3_D

    size = D(
        position["size"]
    )

    return {

        "symbol": str(
            position["symbol"]
        ).upper(),

        "side": str(
            position["side"]
        ).upper(),

        "size": size,

        "entry": (
            D(position["openValue"])
            / size
        ),

        "leverage": D(
            position["leverage"]
        ),

        "liquidation": D(

            position.get(
                "liquidationPrice"
            )

            or 0
        ),

        "cycle_id":
            unit_14_v3_trade_key(
                position
            ),

        "position": position,
    }


# ============================================================
# 14.11 CONTRACT QUANTITY AND PRICE PRECISION
# ============================================================

def unit_14_contract_details(config):

    D = unit_14_v3_D

    precision = config[
        "market_precision"
    ]

    return {

        "step": D(
            precision["quantity_step"]
        ),

        "minimum": D(
            precision["minimum_quantity"]
        ),

        "price_step": D(
            precision["price_step"]
        ),

        "multiplier": D(

            precision.get(
                "contract_multiplier",
                "1",
            )
        ),
    }


# ============================================================
# 14.12 SYMMETRICAL HEDGE AND RECOVERY QUANTITIES
#
# FRACTIONAL HALF WHERE EXCHANGE SUPPORTS IT
# INTEGER REMAINDER PRESERVED WHERE REQUIRED
# ============================================================

def unit_14_symmetrical_quantities(
    original_quantity,
    quantity_step,
):

    D = unit_14_v3_D

    total = unit_14_v3_floor(

        D(original_quantity),

        D(quantity_step),
    )

    half = unit_14_v3_floor(

        total / D(2),

        D(quantity_step),
    )

    remainder = total - half

    return {

        "original_quantity": total,

        "h1_quantity": half,

        "h2_quantity": remainder,

        "r1_after_h1_quantity": half,

        "r1_after_h2_quantity": remainder,

        "r2_quantity": half,

        "symmetrical_step":

            D(quantity_step) * D(2),

        "exact_half_supported":

            half == remainder,
    }


# ============================================================
# 14.13 EXPECTED POSITION DISTRIBUTION
# ============================================================

def unit_14_stage_distribution(
    original_quantity,
    quantity_step,
    stage,
    recovered_before_h2=False,
):

    quantities = (
        unit_14_symmetrical_quantities(

            original_quantity,

            quantity_step,
        )
    )

    total = quantities[
        "original_quantity"
    ]

    half = quantities[
        "h1_quantity"
    ]

    remainder = quantities[
        "h2_quantity"
    ]

    distributions = {

        "E0": (
            total,
            Decimal("0"),
        ),

        "H1": (
            remainder,
            half,
        ),

        "H2": (
            Decimal("0"),
            total,
        ),

        "R1": (

            (
                total,
                Decimal("0"),
            )

            if recovered_before_h2

            else (
                remainder,
                half,
            )
        ),

        "R2": (
            total,
            Decimal("0"),
        ),
    }

    original, opposite = (
        distributions[stage]
    )

    return {

        "original_quantity": original,

        "opposite_quantity": opposite,

        "total_quantity":

            original + opposite,

        "baseline_quantity": total,
    }


# ============================================================
# 14.14 SIGNED DYNAMIC ATR REFERENCES
#
# H1 >= +1
# H2 >= +2
# R1 <= -1
# R2 <= -2
#
# HEDGE REFERENCE: ORIGINAL ENTRY
# RECOVERY REFERENCE: ADVERSE PEAK
# ============================================================

# ============================================================
# ADJUSTABLE H1 H2 R1 R2 RENDER CONFIGURATION
# ============================================================

UNIT14_ATR_CONFIG_PATH = (
    "/var/data/unit14_atr_configuration.sqlite3"
)

UNIT14_ATR_LAST_INPUT = None
UNIT14_ATR_ACCEPTED = None
UNIT14_ATR_PENDING_NOTICE = None


def unit_14_parse_atr_thresholds(raw):

    values = tuple(
        Decimal(value.strip())
        for value in str(raw).split(",")
    )

    if len(values) != 4:
        raise ValueError(
            "Expected four ATR thresholds"
        )

    if not all(
        value.is_finite()
        for value in values
    ):
        raise ValueError(
            "ATR thresholds must be finite"
        )

    h1, h2, r1, r2 = values

    if not (
        Decimal("0") < h1 < h2
        and r2 < r1 < Decimal("0")
    ):
        raise ValueError(
            "Required: H2 > H1 > 0; "
            "R2 < R1 < 0"
        )

    return values


def unit_14_atr_thresholds(config=None):

    global UNIT14_ATR_LAST_INPUT
    global UNIT14_ATR_ACCEPTED
    global UNIT14_ATR_PENDING_NOTICE

    raw = os.getenv(
        "HEDGE_ATR_THRESHOLDS",
        "5,10,-5,-10",
    ).strip()

    if (
        raw == UNIT14_ATR_LAST_INPUT
        and UNIT14_ATR_ACCEPTED is not None
    ):
        return UNIT14_ATR_ACCEPTED.copy()

    db = sqlite3.connect(
        UNIT14_ATR_CONFIG_PATH,
        timeout=10,
    )

    try:

        db.execute("""
            CREATE TABLE IF NOT EXISTS
            accepted_atr_configuration (
                id INTEGER PRIMARY KEY,
                value TEXT NOT NULL
            )
        """)

        row = db.execute("""
            SELECT value
            FROM accepted_atr_configuration
            WHERE id = 1
        """).fetchone()

        previous = (
            unit_14_parse_atr_thresholds(row[0])
            if row
            else unit_14_parse_atr_thresholds(
                "5,10,-5,-10"
            )
        )

        try:

            accepted = (
                unit_14_parse_atr_thresholds(raw)
            )

            status = "ACCEPTED"
            reason = "VALID_CONFIGURATION"

        except Exception as exc:

            accepted = previous
            status = "REJECTED"
            reason = str(exc)

        accepted_text = ",".join(
            str(value)
            for value in accepted
        )

        db.execute("""
            INSERT INTO accepted_atr_configuration
                (id, value)
            VALUES (1, ?)
            ON CONFLICT(id)
            DO UPDATE SET value = excluded.value
        """, (accepted_text,))

        db.commit()

    finally:

        db.close()

    h1, h2, r1, r2 = accepted

    UNIT14_ATR_ACCEPTED = {
        "h1": h1,
        "h2": h2,
        "r1": r1,
        "r2": r2,
    }

    UNIT14_ATR_LAST_INPUT = raw

    message = (
        f"HEDGE ATR CONFIGURATION {status}\n"
        f"Requested: {raw}\n"
        f"H1: {h1:+f} ATR\n"
        f"H2: {h2:+f} ATR\n"
        f"R1: {r1:+f} ATR\n"
        f"R2: {r2:+f} ATR\n"
        f"Reason: {reason}"
    )

    UNIT14_ATR_PENDING_NOTICE = message

    print(
        "UNIT 14 ATR CONFIGURATION STATUS =",
        status,
        flush=True,
    )

    print(
        "UNIT 14 REQUESTED ATR THRESHOLDS =",
        raw,
        flush=True,
    )

    print(
        "UNIT 14 ACCEPTED ATR THRESHOLDS =",
        accepted_text,
        flush=True,
    )

    return UNIT14_ATR_ACCEPTED.copy()

# ============================================================
# UNIFIED DYNAMIC ATR EXECUTION REFERENCES
# ============================================================

def unit_14_atr_references(
    original_side,
    original_entry,
    adverse_peak,
    mark,
    atr,
):

    D = Decimal

    side = str(original_side).upper()

    entry = D(str(original_entry))
    peak = D(str(adverse_peak))
    mark = D(str(mark))
    atr = D(str(atr))

    thresholds = unit_14_atr_thresholds()

    h1 = thresholds["h1"]
    h2 = thresholds["h2"]
    r1 = thresholds["r1"]
    r2 = thresholds["r2"]

    if atr <= 0:
        raise ValueError(
            "Dynamic ATR must be positive"
        )

    if side == "LONG":

        adverse_atr = (
            entry - mark
        ) / atr

        recovery_atr = (
            peak - mark
        ) / atr

        h1_price = entry - h1 * atr
        h2_price = entry - h2 * atr

        r1_price = peak - r1 * atr
        r2_price = peak - r2 * atr

    elif side == "SHORT":

        adverse_atr = (
            mark - entry
        ) / atr

        recovery_atr = (
            mark - peak
        ) / atr

        h1_price = entry + h1 * atr
        h2_price = entry + h2 * atr

        r1_price = peak + r1 * atr
        r2_price = peak + r2 * atr

    else:

        raise ValueError(
            "Invalid original position side"
        )

    return {

        "side": side,

        "entry": entry,

        "peak": peak,

        "mark": mark,

        "atr": atr,

        "adverse_atr": adverse_atr,

        "recovery_atr": recovery_atr,

        "h1_price": h1_price,

        "h2_price": h2_price,

        "r1_price": r1_price,

        "r2_price": r2_price,

        "h1_reached": adverse_atr >= h1,

        "h2_reached": adverse_atr >= h2,

        "r1_reached": recovery_atr <= r1,

        "r2_reached": recovery_atr <= r2,

        "h1_threshold": h1,

        "h2_threshold": h2,

        "r1_threshold": r1,

        "r2_threshold": r2,

    }

# ============================================================
# 14.15 UPDATE ADVERSE PRICE PEAK
# ============================================================

def unit_14_update_adverse_peak(
    original_side,
    previous_peak,
    mark,
):

    D = unit_14_v3_D

    mark = D(mark)

    if previous_peak is None:

        return mark

    peak = D(previous_peak)

    if str(original_side).upper() == "LONG":

        return min(
            peak,
            mark,
        )

    return max(
        peak,
        mark,
    )


# ============================================================
# 14.16 UNIQUE ORDER ATTEMPT ID
# ============================================================

def unit_14_stage_client_id(
    cycle_id,
    action,
):

    digest = hashlib.sha256(

        (

            str(cycle_id)

            + "|"

            + str(action)

            + "|"

            + uuid.uuid4().hex

        ).encode("utf-8")

    ).hexdigest()[:20]

    return (

        "U14-"

        + str(action).upper()

        + "-"

        + digest
    )


def unit_14_v3_backup_id(
    stage,
    key,
):

    return (

        "FR-B"

        + str(stage)

        + "-"

        + str(key)

    )[:36]


# ============================================================
# 14.17 DIRECT MARKET ORDER SUBMISSION
#
# NO ATR VERIFICATION INSIDE SUBMISSION
# NO BOT_MODE CONDITION
# NO OWNERSHIP LOCK
# NO AVAILABLE BALANCE CHECK INSIDE CLOSE
# ============================================================

def unit_14_submit_order(
    symbol,
    position_side,
    quantity,
    client_id,
    is_close=False,
):

    position_side = str(
        position_side
    ).upper()

    if is_close:

        order_side = {

            "LONG": "SELL",

            "SHORT": "BUY",

        }[position_side]

    else:

        order_side = {

            "LONG": "BUY",

            "SHORT": "SELL",

        }[position_side]

    payload = {

        "symbol": symbol,

        "side": order_side,

        "positionSide": position_side,

        "type": "MARKET",

        "quantity":
            unit_14_amount(quantity),

        "newClientOrderId":
            client_id,
    }

    print(

        "UNIT 14 DIRECT ORDER SUBMISSION =",

        payload,

        flush=True,
    )

    response = unit_14_v3_signed_request(

        "POST",

        UNIT14_V3_ORDER,

        payload=payload,
    )

    print(

        "UNIT 14 EXCHANGE RESPONSE =",

        response,

        flush=True,
    )

    return response


def unit_14_submit_close(
    symbol,
    side,
    quantity,
    client_id,
):

    return unit_14_submit_order(

        symbol,

        side,

        quantity,

        client_id,

        is_close=True,
    )


def unit_14_submit_open(
    symbol,
    side,
    quantity,
    client_id,
):

    return unit_14_submit_order(

        symbol,

        side,

        quantity,

        client_id,

        is_close=False,
    )


# ============================================================
# 14.18 EXCHANGE RESPONSE ACCOUNTING
# NO ASSUMED FILLS
# ============================================================

def unit_14_response_details(response):

    D = unit_14_v3_D

    if not isinstance(response, dict):

        return {

            "state": "SUBMISSION_UNCERTAIN",

            "exchange_order_id": None,

            "confirmed_filled": "0",

            "response": response,
        }

    data = response.get("data")

    order = (

        data

        if isinstance(data, dict)

        else response
    )

    exchange_id = (

        order.get("orderId")

        or order.get("order_id")
    )

    status = str(

        order.get("status")

        or order.get("state")

        or ""

    ).upper()

    filled = D(

        order.get("executedQty")

        or order.get("filledQty")

        or 0
    )

    if status == "FILLED":

        state = (

            "FILLED"

            if filled > 0

            else "FILL_QUANTITY_UNREPORTED"
        )

    elif status in (

        "REJECTED",
        "CANCELED",
        "CANCELLED",
        "EXPIRED",
    ):

        state = (

            "PARTIAL_TERMINAL"

            if filled > 0

            else status
        )

    elif response.get("success") is False:

        state = (

            "PARTIAL_TERMINAL"

            if filled > 0

            else "REJECTED"
        )

    elif filled > 0:

        state = "PARTIALLY_FILLED"

    elif exchange_id:

        state = "SUBMITTED"

    else:

        state = "SUBMISSION_UNCERTAIN"

    return {

        "state": state,

        "exchange_order_id":

            str(exchange_id)

            if exchange_id is not None

            else None,

        "confirmed_filled":
            unit_14_amount(filled),

        "response": response,
    }


# ============================================================
# 14.19 REQUIRED OPENING MARGIN
# CALCULATION ONLY
# ============================================================

def unit_14_required_margin(
    quantity,
    mark,
    leverage,
    contract_multiplier="1",
    buffer_percent="0",
):

    D = unit_14_v3_D

    return (

        D(quantity)

        * D(mark)

        * D(contract_multiplier)

        / D(leverage)

    ) * (

        D(1)

        + D(buffer_percent) / D(100)
    )


# ============================================================
# 14.20 PROGRESSIVE AFFORDABLE QUANTITY
#
# EXECUTE AFFORDABLE PORTION
# RETAIN OUTSTANDING PORTION
# NO FULL-TARGET FUNDING REQUIREMENT
# ============================================================

def unit_14_affordable_quantity(
    available,
    outstanding,
    mark,
    leverage,
    quantity_step,
    contract_multiplier="1",
    buffer_percent="0",
):

    D = unit_14_v3_D

    available = max(

        D(0),

        D(available),
    )

    outstanding = max(

        D(0),

        D(outstanding),
    )

    margin_per_contract = (
        unit_14_required_margin(

            D(1),

            mark,

            leverage,

            contract_multiplier,

            buffer_percent,
        )
    )

    affordable = (

        available

        / margin_per_contract
    )

    executable = unit_14_v3_floor(

        min(

            outstanding,

            affordable,
        ),

        quantity_step,
    )

    remaining = max(

        D(0),

        outstanding - executable,
    )

    return {

        "available": available,

        "outstanding": outstanding,

        "affordable": affordable,

        "executable": executable,

        "remaining": remaining,

        "required_margin":

            executable * margin_per_contract,
    }


# ============================================================
# 14.21 BACKUP ALLOCATION QUANTITY
# ============================================================

def unit_14_balance_quantity(
    balance,
    allocation_percent,
    mark,
    leverage,
    quantity_step,
    contract_multiplier="1",
):

    D = unit_14_v3_D

    allocation = (

        D(balance)

        * D(allocation_percent)

        / D(100)
    )

    quantity = (

        allocation

        * D(leverage)

        / (

            D(mark)

            * D(contract_multiplier)
        )
    )

    return unit_14_v3_floor(

        quantity,

        quantity_step,
    )


# ============================================================
# 14.22 EXISTING RENDER LEVERAGE CONNECTION
# ============================================================

def unit_14_opening_leverage(
    config,
    side,
    fallback=None,
):

    side = str(side).upper()

    exchange = config.get(
        "exchange",
        {},
    )

    if side == "LONG":

        value = (

            exchange.get("leverage_long")

            or os.getenv(
                "WEEX_DEMO_LONG_LEVERAGE"
            )

            or fallback
        )

    else:

        value = (

            exchange.get("leverage_short")

            or os.getenv(
                "WEEX_DEMO_SHORT_LEVERAGE"
            )

            or fallback
        )

    return Decimal(str(value))


# ============================================================
# 14.23 EXISTING BACKUP RENDER VARIABLES
# NO NEW ENVIRONMENT VARIABLES
# ============================================================

def unit_14_backup_configuration(config):

    strategy = config.get(
        "strategy",
        {},
    )

    enabled = os.getenv(
        "BACKUP_EXECUTION_ENABLED"
    )

    if enabled is None:

        enabled = strategy.get(

            "backup_execution_enabled",

            True,
        )

    enabled = str(
        enabled
    ).strip().upper() in (

        "TRUE",
        "1",
        "YES",
        "ON",
        "ENABLED",
    )

    margin_percent = Decimal(

        str(

            os.getenv(
                "BACKUP_MARGIN_PERCENT"
            )

            or strategy.get(

                "backup_available_balance_percent",

                "0.5",
            )
        )
    )

    buffer_percent = Decimal(

        str(

            os.getenv(
                "BACKUP_BUFFER_PERCENT"
            )

            or strategy.get(

                "backup_buffer_percent",

                "0.3",
            )
        )
    )

    exposure_cap = Decimal(

        str(

            os.getenv(
                "EXPOSURE_CAP_PERCENT"
            )

            or strategy.get(

                "exposure_cap_percent",

                "100",
            )
        )
    )

    return {

        "enabled": enabled,

        "margin_percent":
            margin_percent,

        "buffer_percent":
            buffer_percent,

        "exposure_cap_percent":
            exposure_cap,
    }


# ============================================================
# 14.24 LIQUIDATION BUFFER TRIGGER
# EXISTING BASELINE FORMULA
# ============================================================

def unit_14_v3_trigger(
    side,
    liquidation,
    mark,
    buffer_pct,
):

    D = unit_14_v3_D

    liquidation = D(liquidation)

    mark = D(mark)

    fraction = (
        D(buffer_pct) / D(100)
    )

    if liquidation <= 0:

        return D(0), False

    if str(side).upper() == "LONG":

        trigger = liquidation * (

            D(1) + fraction
        )

        reached = mark <= trigger

    else:

        trigger = liquidation * (

            D(1) - fraction
        )

        reached = mark >= trigger

    return trigger, reached


# ============================================================
# 14.25 UNIT 13 V8 INDEPENDENT POSITION HANDOVER
# ============================================================

def unit_14_tp_position_result(
    unit_13_result,
    side,
):

    side = str(side).upper()

    for result in unit_13_result.get(

        "position_results",

        [],
    ):

        if str(

            result.get("position_side")

            or ""

        ).upper() == side:

            return result

    if str(

        unit_13_result.get(
            "position_side"
        )

        or ""

    ).upper() == side:

        return unit_13_result

    return {}


def unit_14_tp_transactions(
    unit_13_result,
    side=None,
    cycle_id=None,
):

    transactions = unit_13_result.get(

        "tp_confirmed_transactions",

        [],
    )

    selected = []

    for transaction in transactions:

        transaction_side = str(

            transaction.get("position_side")

            or transaction.get("side")

            or ""

        ).upper()

        if side is not None:

            if transaction_side != str(side).upper():

                continue

        if cycle_id is not None:

            if transaction.get("cycle_id") != cycle_id:

                continue

        selected.append(transaction)

    return selected


# ============================================================
# 14.26 STAGE ACTION IDENTIFICATION
# ============================================================

def unit_14_pair_actions(stage):

    if stage in (
        "H1",
        "H2",
    ):

        return (

            stage + "-C",

            stage + "-H",
        )

    return (

        stage + "-C",

        stage + "-O",
    )


def unit_14_terminal_status(status):

    return str(status).upper() in (

        "FILLED",

        "CANCELED",

        "CANCELLED",

        "REJECTED",

        "EXPIRED",

        "TERMINAL_UNFILLED",

        "PARTIAL_TERMINAL",
    )


# ============================================================
# 14.27 UNIT 15 COMPATIBLE BASE RESULT
# ============================================================

def unit_14_v3_result(unit_13_result):

    return {

        "unit": 14,

        "version": "V6",

        "status": "MONITORING",

        "unit_13_status":

            unit_13_result.get("status"),

        "position_exists": False,

        "active_position_exists": False,

        "position_results": [],

        "stage_results": [],

        "execution_events": [],

        "backup_maximum": 5,

        "backups_filled": 0,

        "backup_next_stage": None,

        "backup_trigger_reached": False,

        "backup_submission_enabled": True,

        "backup_execution_attempted": False,

        "backup_execution_completed": False,

        "hedge_execution_attempted": False,

        "hedge_execution_completed": False,

        "recovery_execution_attempted": False,

        "recovery_execution_completed": False,

        "combined_h1_h2_execution": False,

        "combined_r1_r2_execution": False,

        "breakeven_armed": False,

        "breakeven_execution_attempted": False,

        "breakeven_execution_completed": False,

        "tp3_armed": False,

        "tp3_execution_attempted": False,

        "tp3_execution_completed": False,

        "real_submission_attempted": False,

        "sl_execution_attempted": False,

        "exchange_write": False,

        "position_management_independent_of_bot_mode":

            True,

        "skip_reason": "NONE",
    }


# ============================================================
# END COMPLETE UNIT 14 V6
# PART 1 OF 4
# NEXT: FRESH DATABASES AND TRANSACTION EXECUTOR
# ZERO INDENTATION
# ============================================================


# ============================================================
# COMPLETE UNIT 14 V6 RECONSTRUCTION
# PART 2 OF 4
# FRESH DATABASES AND DIRECT TRANSACTION EXECUTION
# ZERO INDENTATION
# ============================================================


# ============================================================
# 14.28 FRESH INDEPENDENT EXECUTION DATABASES
# NO LEGACY IMPORT
# ============================================================

UNIT14_DB_PATH = (
    "/var/data/unit14_execution_v6.sqlite3"
)

UNIT14_BACKUP_DB_PATH = (
    "/var/data/unit14_backup_v6.sqlite3"
)

UNIT14_BE_DB_PATH = (
    "/var/data/unit14_breakeven_v6.sqlite3"
)

UNIT14_TP3_DB_PATH = (
    "/var/data/unit14_tp3_v6.sqlite3"
)

UNIT14_ORDER_TABLES = (

    "hedge_orders_v6",

    "backup_orders_v6",

    "breakeven_orders_v6",

    "tp3_orders_v6",
)


# ============================================================
# 14.29 INDEPENDENT ACTION DATABASE ROUTING
# ============================================================

def unit_14_order_table(action):

    action = str(action).upper()

    if action == "BE-C":

        return "breakeven_orders_v6"

    if action == "TP3-C":

        return "tp3_orders_v6"

    if action in UNIT14_BACKUP_ACTIONS:

        return "backup_orders_v6"

    return "hedge_orders_v6"


def unit_14_table_database(table):

    return {

        "hedge_orders_v6":
            UNIT14_DB_PATH,

        "backup_orders_v6":
            UNIT14_BACKUP_DB_PATH,

        "breakeven_orders_v6":
            UNIT14_BE_DB_PATH,

        "tp3_orders_v6":
            UNIT14_TP3_DB_PATH,

    }[table]


# ============================================================
# 14.30 SQLITE CONNECTION
# ============================================================

def unit_14_open_database(path):

    directory = os.path.dirname(path)

    if directory:

        os.makedirs(

            directory,

            exist_ok=True,
        )

    db = sqlite3.connect(

        path,

        timeout=30,

        isolation_level=None,
    )

    db.row_factory = sqlite3.Row

    db.execute(
        "PRAGMA journal_mode=WAL"
    )

    return db


# ============================================================
# 14.31 FRESH ORDER ACCOUNTING TABLE
# ============================================================

def unit_14_create_order_table(
    db,
    table,
):

    db.execute(f"""

        CREATE TABLE IF NOT EXISTS {table} (

            client_id TEXT PRIMARY KEY,

            cycle_id TEXT NOT NULL,

            symbol TEXT NOT NULL,

            position_side TEXT NOT NULL,

            action TEXT NOT NULL,

            is_close INTEGER NOT NULL,

            quantity TEXT NOT NULL,

            state TEXT NOT NULL,

            exchange_order_id TEXT,

            confirmed_filled TEXT NOT NULL
                DEFAULT '0',

            response TEXT,

            error TEXT,

            created_at TEXT
                DEFAULT CURRENT_TIMESTAMP,

            updated_at TEXT
                DEFAULT CURRENT_TIMESTAMP
        )

    """)

    db.execute(f"""

        CREATE INDEX IF NOT EXISTS
            {table}_cycle_action

        ON {table} (

            cycle_id,

            action
        )

    """)


# ============================================================
# 14.32 FRESH HEDGE AND RECOVERY DATABASE
# ============================================================

def unit_14_stage_db():

    db = unit_14_open_database(
        UNIT14_DB_PATH
    )

    db.execute("""

        CREATE TABLE IF NOT EXISTS stage_cycles (

            cycle_id TEXT PRIMARY KEY,

            symbol TEXT NOT NULL,

            original_side TEXT NOT NULL,

            original_quantity TEXT NOT NULL,

            original_entry TEXT NOT NULL,

            frozen_atr TEXT NOT NULL,

            stage TEXT NOT NULL
                DEFAULT 'READY',

            state TEXT NOT NULL
                DEFAULT 'ACTIVE',

            created_at TEXT
                DEFAULT CURRENT_TIMESTAMP
        )

    """)

    db.execute("""

        CREATE TABLE IF NOT EXISTS
            unit14_stage_targets (

            cycle_id TEXT NOT NULL,

            action TEXT NOT NULL,

            target_quantity TEXT NOT NULL,

            PRIMARY KEY (

                cycle_id,

                action
            )
        )

    """)

    db.execute("""

        CREATE TABLE IF NOT EXISTS
            unit14_runtime_state (

            cycle_id TEXT NOT NULL,

            state_key TEXT NOT NULL,

            state_value TEXT,

            PRIMARY KEY (

                cycle_id,

                state_key
            )
        )

    """)

    db.execute("""

        CREATE TABLE IF NOT EXISTS
            unit14_external_transactions (

            transaction_id TEXT PRIMARY KEY,

            cycle_id TEXT NOT NULL,

            symbol TEXT NOT NULL,

            position_side TEXT NOT NULL,

            action TEXT NOT NULL,

            quantity TEXT NOT NULL,

            exchange_order_id TEXT,

            created_at TEXT
                DEFAULT CURRENT_TIMESTAMP
        )

    """)

    unit_14_create_order_table(

        db,

        "hedge_orders_v6",
    )

    return db


# ============================================================
# 14.33 INDEPENDENT ORDER DATABASE
# ============================================================

def unit_14_order_db(action):

    table = unit_14_order_table(action)

    path = unit_14_table_database(table)

    db = unit_14_open_database(path)

    unit_14_create_order_table(

        db,

        table,
    )

    return db


# ============================================================
# 14.34 INDEPENDENT PROFIT RUNTIME DATABASE
# ============================================================

def unit_14_profit_db(action):

    path = (

        UNIT14_TP3_DB_PATH

        if action == "TP3-C"

        else UNIT14_BE_DB_PATH
    )

    db = unit_14_open_database(path)

    db.execute("""

        CREATE TABLE IF NOT EXISTS
            unit14_profit_runtime (

            cycle_id TEXT NOT NULL,

            state_key TEXT NOT NULL,

            state_value TEXT,

            PRIMARY KEY (

                cycle_id,

                state_key
            )
        )

    """)

    return db


# ============================================================
# 14.35 INITIALIZE ALL FOUR FRESH DATABASES
# INITIALIZATION DOES NOT DELETE RECORDS ON RESTART
# ============================================================

def unit_14_initialize_databases():

    db = unit_14_stage_db()

    db.close()

    for action in (

        "H1-C",

        "B1",

        "BE-C",

        "TP3-C",
    ):

        db = unit_14_order_db(action)

        db.close()

    for action in (

        "BE-C",

        "TP3-C",
    ):

        db = unit_14_profit_db(action)

        db.close()

    print(

        "UNIT 14 V6 HEDGE DATABASE =",

        UNIT14_DB_PATH,

        flush=True,
    )

    print(

        "UNIT 14 V6 BACKUP DATABASE =",

        UNIT14_BACKUP_DB_PATH,

        flush=True,
    )

    print(

        "UNIT 14 V6 BREAK EVEN DATABASE =",

        UNIT14_BE_DB_PATH,

        flush=True,
    )

    print(

        "UNIT 14 V6 TP3 DATABASE =",

        UNIT14_TP3_DB_PATH,

        flush=True,
    )

    print(

        "UNIT 14 LEGACY IMPORT = DISABLED",

        flush=True,
    )

    return True


# ============================================================
# 14.36 CREATE MANAGEMENT CYCLE
# NEW OR EXISTING EXCHANGE POSITION
# ============================================================

def unit_14_stage_create_cycle(
    cycle_id,
    symbol,
    original_side,
    original_quantity,
    original_entry,
    frozen_atr,
):

    db = unit_14_stage_db()

    try:

        db.execute("""

            INSERT OR IGNORE INTO stage_cycles (

                cycle_id,

                symbol,

                original_side,

                original_quantity,

                original_entry,

                frozen_atr,

                stage,

                state
            )

            VALUES (

                ?, ?, ?, ?, ?, ?,

                'READY',

                'ACTIVE'
            )

        """, (

            str(cycle_id),

            str(symbol).upper(),

            str(original_side).upper(),

            unit_14_amount(
                original_quantity
            ),

            unit_14_amount(
                original_entry
            ),

            unit_14_amount(
                frozen_atr
            ),
        ))

    finally:

        db.close()

    return cycle_id


# ============================================================
# 14.37 READ PERSISTENT RUNTIME STATE
# ============================================================

def unit_14_state_get(
    cycle_id,
    key,
    default=None,
):

    db = unit_14_stage_db()

    try:

        row = db.execute("""

            SELECT state_value

            FROM unit14_runtime_state

            WHERE cycle_id = ?

            AND state_key = ?

        """, (

            cycle_id,

            key,

        )).fetchone()

        if row is None:

            return default

        return json.loads(
            row["state_value"]
        )

    finally:

        db.close()


# ============================================================
# 14.38 WRITE PERSISTENT RUNTIME STATE
# ============================================================

def unit_14_state_set(
    cycle_id,
    key,
    value,
):

    db = unit_14_stage_db()

    try:

        db.execute("""

            INSERT INTO unit14_runtime_state (

                cycle_id,

                state_key,

                state_value
            )

            VALUES (?, ?, ?)

            ON CONFLICT (

                cycle_id,

                state_key
            )

            DO UPDATE SET

                state_value =
                    excluded.state_value

        """, (

            cycle_id,

            key,

            json.dumps(

                value,

                default=str,
            ),
        ))

    finally:

        db.close()

    return value


# ============================================================
# 14.39 INDEPENDENT PROFIT STATE
# BE AND TP3 DO NOT SHARE RUNTIME RECORDS
# ============================================================

def unit_14_profit_state_get(
    cycle_id,
    key,
    default=None,
    action="TP3-C",
):

    db = unit_14_profit_db(action)

    try:

        row = db.execute("""

            SELECT state_value

            FROM unit14_profit_runtime

            WHERE cycle_id = ?

            AND state_key = ?

        """, (

            cycle_id,

            key,

        )).fetchone()

        if row is None:

            return default

        return json.loads(
            row["state_value"]
        )

    finally:

        db.close()


def unit_14_profit_state_set(
    cycle_id,
    key,
    value,
    action="TP3-C",
):

    db = unit_14_profit_db(action)

    try:

        db.execute("""

            INSERT INTO unit14_profit_runtime (

                cycle_id,

                state_key,

                state_value
            )

            VALUES (?, ?, ?)

            ON CONFLICT (

                cycle_id,

                state_key
            )

            DO UPDATE SET

                state_value =
                    excluded.state_value

        """, (

            cycle_id,

            key,

            json.dumps(

                value,

                default=str,
            ),
        ))

    finally:

        db.close()

    return value


# ============================================================
# 14.40 UPDATE MANAGEMENT CYCLE STAGE
# RECORDING ONLY
# ============================================================

def unit_14_set_cycle_stage(
    cycle_id,
    stage,
    state="ACTIVE",
):

    db = unit_14_stage_db()

    try:

        db.execute("""

            UPDATE stage_cycles

            SET stage = ?,

                state = ?

            WHERE cycle_id = ?

        """, (

            str(stage),

            str(state),

            cycle_id,
        ))

    finally:

        db.close()

    return stage


# ============================================================
# 14.41 READ ACTUAL ORDER ATTEMPTS
# ============================================================

def unit_14_stage_orders(
    cycle_id,
    action,
):

    table = unit_14_order_table(action)

    db = unit_14_order_db(action)

    try:

        rows = db.execute(f"""

            SELECT *

            FROM {table}

            WHERE cycle_id = ?

            AND action = ?

            ORDER BY rowid

        """, (

            cycle_id,

            action,

        )).fetchall()

        return [

            dict(row)

            for row in rows
        ]

    finally:

        db.close()


# ============================================================
# 14.42 RECORD EXECUTION TARGET
# TARGET IS QUANTITY ACCOUNTING
# NOT A SUBMISSION PERMISSION
# ============================================================

def unit_14_stage_target(
    cycle_id,
    action,
    quantity=None,
):

    db = unit_14_stage_db()

    try:

        if quantity is not None:

            db.execute("""

                INSERT OR IGNORE INTO
                    unit14_stage_targets (

                    cycle_id,

                    action,

                    target_quantity
                )

                VALUES (?, ?, ?)

            """, (

                cycle_id,

                action,

                unit_14_amount(quantity),
            ))

        row = db.execute("""

            SELECT target_quantity

            FROM unit14_stage_targets

            WHERE cycle_id = ?

            AND action = ?

        """, (

            cycle_id,

            action,

        )).fetchone()

        if row is None:

            return None

        return Decimal(
            row["target_quantity"]
        )

    finally:

        db.close()


# ============================================================
# 14.43 ADJUST TARGET TO ACTUAL EXECUTION REQUIREMENT
#
# USED WHEN CONFIRMED INDEPENDENT TP TRANSACTIONS
# CHANGE THE REMAINING POSITION DISTRIBUTION
#
# DOES NOT FABRICATE FILLED QUANTITIES
# ============================================================

def unit_14_update_stage_target(
    cycle_id,
    action,
    quantity,
):

    quantity = max(

        Decimal("0"),

        Decimal(str(quantity)),
    )

    attempts = unit_14_stage_orders(

        cycle_id,

        action,
    )

    confirmed = sum(

        (

            Decimal(
                row["confirmed_filled"]
            )

            for row in attempts
        ),

        Decimal("0"),
    )

    quantity = max(

        quantity,

        confirmed,
    )

    db = unit_14_stage_db()

    try:

        db.execute("""

            INSERT INTO unit14_stage_targets (

                cycle_id,

                action,

                target_quantity
            )

            VALUES (?, ?, ?)

            ON CONFLICT (

                cycle_id,

                action
            )

            DO UPDATE SET

                target_quantity =
                    excluded.target_quantity

        """, (

            cycle_id,

            action,

            unit_14_amount(quantity),
        ))

    finally:

        db.close()

    print(

        "UNIT 14 TARGET UPDATED",

        "ACTION =", action,

        "TARGET =", quantity,

        "CONFIRMED =", confirmed,

        flush=True,
    )

    return quantity


# ============================================================
# 14.44 RECORD INDEPENDENT CONFIRMED TP TRANSACTION
#
# UNIT 13 TRANSACTION ACCOUNTING
# DOES NOT CREDIT TP FILLS AS HEDGE OR RECOVERY FILLS
# ============================================================

def unit_14_record_external_transaction(
    cycle_id,
    transaction,
):

    D = unit_14_v3_D

    exchange_id = (

        transaction.get("exchange_order_id")

        or transaction.get("order_id")

        or transaction.get("orderId")
    )

    quantity = D(

        transaction.get("confirmed_filled")

        or transaction.get("confirmed_quantity")

        or transaction.get("executedQty")

        or 0
    )

    if exchange_id is None or quantity <= 0:

        return False

    symbol = str(

        transaction.get("symbol")

        or ""
    ).upper()

    side = str(

        transaction.get("position_side")

        or transaction.get("side")

        or ""
    ).upper()

    action = str(

        transaction.get("action")

        or "TP-C"
    ).upper()

    if not symbol or side not in (
        "LONG",
        "SHORT",
    ):

        return False

    transaction_id = (

        symbol

        + "|"

        + str(exchange_id)
    )

    db = unit_14_stage_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        previous = db.execute("""

            SELECT quantity

            FROM unit14_external_transactions

            WHERE transaction_id = ?

        """, (

            transaction_id,

        )).fetchone()

        if previous is None:

            db.execute("""

                INSERT INTO
                    unit14_external_transactions (

                    transaction_id,

                    cycle_id,

                    symbol,

                    position_side,

                    action,

                    quantity,

                    exchange_order_id
                )

                VALUES (?, ?, ?, ?, ?, ?, ?)

            """, (

                transaction_id,

                cycle_id,

                symbol,

                side,

                action,

                unit_14_amount(quantity),

                str(exchange_id),
            ))

            changed = True

        elif quantity > D(previous["quantity"]):

            db.execute("""

                UPDATE unit14_external_transactions

                SET quantity = ?

                WHERE transaction_id = ?

            """, (

                unit_14_amount(quantity),

                transaction_id,
            ))

            changed = True

        else:

            changed = False

        db.execute("COMMIT")

        return changed

    except Exception:

        if db.in_transaction:

            db.execute("ROLLBACK")

        raise

    finally:

        db.close()


def unit_14_external_transactions(cycle_id):

    db = unit_14_stage_db()

    try:

        rows = db.execute("""

            SELECT *

            FROM unit14_external_transactions

            WHERE cycle_id = ?

            ORDER BY rowid

        """, (

            cycle_id,

        )).fetchall()

        return [

            dict(row)

            for row in rows
        ]

    finally:

        db.close()


# ============================================================
# 14.45 READ MANAGEMENT CYCLE
# ============================================================

def unit_14_stage_read(cycle_id):

    db = unit_14_stage_db()

    try:

        row = db.execute("""

            SELECT *

            FROM stage_cycles

            WHERE cycle_id = ?

        """, (

            cycle_id,

        )).fetchone()

        if row is None:

            return None

        result = dict(row)

    finally:

        db.close()

    result["orders"] = {}

    result["order_attempts"] = {}

    for action in UNIT14_STAGE_ACTIONS:

        attempts = unit_14_stage_orders(

            cycle_id,

            action,
        )

        result["order_attempts"][
            action
        ] = attempts

        if attempts:

            result["orders"][
                action
            ] = attempts[-1]

    return result


# ============================================================
# 14.46 READ ACTIVE CYCLES
# NO HISTORICAL CYCLE OWNERSHIP REQUIREMENT
# ============================================================

def unit_14_active_cycles(symbol=None):

    db = unit_14_stage_db()

    try:

        if symbol is None:

            rows = db.execute("""

                SELECT *

                FROM stage_cycles

                WHERE state = 'ACTIVE'

                ORDER BY rowid

            """).fetchall()

        else:

            rows = db.execute("""

                SELECT *

                FROM stage_cycles

                WHERE state = 'ACTIVE'

                AND symbol = ?

                ORDER BY rowid

            """, (

                str(symbol).upper(),

            )).fetchall()

        return [

            dict(row)

            for row in rows
        ]

    finally:

        db.close()


# ============================================================
# 14.47 RECORD NEW ORDER ATTEMPT
#
# NO COLLECTIVE PENDING ORDER RESTRICTION
# NO LEGACY HISTORY IMPORT
# NO OWNERSHIP VERIFICATION
# ============================================================

def unit_14_stage_claim(
    cycle_id,
    action,
    quantity,
    target_quantity=None,
    symbol=None,
    side=None,
    is_close=False,
    client_id=None,
):

    quantity = Decimal(str(quantity))

    if target_quantity is not None:

        unit_14_stage_target(

            cycle_id,

            action,

            target_quantity,
        )

    if client_id is None:

        client_id = unit_14_stage_client_id(

            cycle_id,

            action,
        )

    if symbol is None:

        _, symbol = unit_14_active_symbols()

    table = unit_14_order_table(action)

    db = unit_14_order_db(action)

    try:

        db.execute(f"""

            INSERT INTO {table} (

                client_id,

                cycle_id,

                symbol,

                position_side,

                action,

                is_close,

                quantity,

                state
            )

            VALUES (

                ?, ?, ?, ?, ?, ?, ?,

                'SUBMITTING'
            )

        """, (

            client_id,

            cycle_id,

            str(symbol).upper(),

            str(side or "").upper(),

            action,

            int(bool(is_close)),

            unit_14_amount(quantity),
        ))

    finally:

        db.close()

    return {

        "claimed": True,

        "client_id": client_id,

        "state": "SUBMITTING",

        "quantity":
            unit_14_amount(quantity),
    }


# ============================================================
# 14.48 UPDATE ACTUAL ORDER RESPONSE
# CONFIRMED FILLS ARE CUMULATIVE
# ============================================================

def unit_14_stage_update(
    client_id,
    state,
    exchange_order_id=None,
    confirmed_filled=None,
    response=None,
    error=None,
):

    D = unit_14_v3_D

    for table in UNIT14_ORDER_TABLES:

        path = unit_14_table_database(table)

        db = unit_14_open_database(path)

        try:

            unit_14_create_order_table(

                db,

                table,
            )

            db.execute("BEGIN IMMEDIATE")

            row = db.execute(f"""

                SELECT *

                FROM {table}

                WHERE client_id = ?

            """, (

                client_id,

            )).fetchone()

            if row is None:

                db.execute("COMMIT")

                continue

            filled = D(
                row["confirmed_filled"]
            )

            if confirmed_filled is not None:

                filled = max(

                    filled,

                    D(confirmed_filled),
                )

            state = str(state).upper()

            if filled >= D(row["quantity"]):

                state = "FILLED"

            elif row["state"] == "FILLED":

                state = "FILLED"

            db.execute(f"""

                UPDATE {table}

                SET

                    state = ?,

                    exchange_order_id =
                        COALESCE(
                            exchange_order_id,
                            ?
                        ),

                    confirmed_filled = ?,

                    response =
                        COALESCE(?, response),

                    error =
                        COALESCE(?, error),

                    updated_at =
                        CURRENT_TIMESTAMP

                WHERE client_id = ?

            """, (

                state,

                str(exchange_order_id)

                if exchange_order_id is not None

                else None,

                unit_14_amount(filled),

                json.dumps(

                    response,

                    default=str,
                )

                if response is not None

                else None,

                str(error)

                if error is not None

                else None,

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

    return False


# ============================================================
# 14.49 MATCH ACTUAL EXCHANGE ORDER
# ACCOUNTING BY EXCHANGE OR CLIENT ORDER ID
# ============================================================

def unit_14_match_exchange_order(
    record,
    history,
    symbol,
):

    client_id = str(
        record["client_id"]
    )

    exchange_id = str(

        record.get("exchange_order_id")

        or ""
    )

    matches = []

    for order in history:

        if not isinstance(order, dict):

            continue

        order_symbol = str(

            order.get("symbol")

            or symbol
        ).upper()

        if order_symbol != symbol.upper():

            continue

        clients = {

            str(order[field])

            for field in (

                "clientOrderId",

                "newClientOrderId",

                "clientOid",
            )

            if order.get(field) is not None
        }

        order_ids = {

            str(order[field])

            for field in (

                "orderId",

                "order_id",
            )

            if order.get(field) is not None
        }

        if exchange_id and order_ids:

            matched = exchange_id in order_ids

        else:

            matched = client_id in clients

        if matched:

            matches.append(order)

    return matches


# ============================================================
# 14.50 RECONCILE ONE ACTUAL TRANSACTION
#
# MISSING HISTORY DOES NOT CREATE A FALSE FILL
# OR A COLLECTIVE EXECUTION BLOCK
# ============================================================

def unit_14_reconcile_attempt(
    record,
    history,
    symbol,
):

    D = unit_14_v3_D

    matches = unit_14_match_exchange_order(

        record,

        history,

        symbol,
    )

    if not matches:

        return record

    order_ids = {

        str(

            order.get("orderId")

            or order.get("order_id")
        )

        for order in matches

        if (

            order.get("orderId")

            or order.get("order_id")
        )
    }

    if len(order_ids) > 1:

        print(

            "UNIT 14 ORDER ACCOUNTING CONFLICT",

            record["client_id"],

            order_ids,

            flush=True,
        )

        return record

    previous = D(
        record["confirmed_filled"]
    )

    requested = D(
        record["quantity"]
    )

    filled = max(

        [previous]

        + [

            D(

                order.get("executedQty")

                or order.get("filledQty")

                or 0
            )

            for order in matches
        ]
    )

    statuses = {

        str(

            order.get("status")

            or order.get("state")

            or ""
        ).upper()

        for order in matches
    }

    terminal = {

        "REJECTED",

        "CANCELED",

        "CANCELLED",

        "EXPIRED",
    }

    if filled >= requested:

        state = "FILLED"

    elif "FILLED" in statuses:

        state = (

            "PARTIAL_TERMINAL"

            if filled > 0

            else "FILL_QUANTITY_UNREPORTED"
        )

    elif statuses & terminal:

        state = (

            "PARTIAL_TERMINAL"

            if filled > 0

            else "TERMINAL_UNFILLED"
        )

    elif filled > 0:

        state = "PARTIALLY_FILLED"

    else:

        state = "SUBMITTED"

    exchange_id = (

        next(iter(order_ids), None)

        or record.get(
            "exchange_order_id"
        )
    )

    unit_14_stage_update(

        record["client_id"],

        state,

        exchange_id,

        filled,
    )

    record.update({

        "state": state,

        "exchange_order_id":
            exchange_id,

        "confirmed_filled":
            unit_14_amount(filled),
    })

    return record


# ============================================================
# 14.51 ACTION QUANTITY ACCOUNTING
#
# CONFIRMED QUANTITY
# OUTSTANDING QUANTITY
# IN-FLIGHT QUANTITY
# AVAILABLE EXECUTION QUANTITY
#
# PENDING IS INFORMATION, NOT A GLOBAL LOCK
# ============================================================

def unit_14_stage_reconcile_order(
    cycle_id,
    action,
    history=None,
):

    D = unit_14_v3_D

    attempts = unit_14_stage_orders(

        cycle_id,

        action,
    )

    target = unit_14_stage_target(

        cycle_id,

        action,
    )

    if target is None:

        target = sum(

            (

                D(row["quantity"])

                for row in attempts
            ),

            D(0),
        )

    confirmed = D(0)

    inflight = D(0)

    updated_attempts = []

    for record in attempts:

        if history is not None:

            if not unit_14_terminal_status(
                record["state"]
            ):

                record = (
                    unit_14_reconcile_attempt(

                        record,

                        history,

                        record["symbol"],
                    )
                )

        filled = D(
            record["confirmed_filled"]
        )

        requested = D(
            record["quantity"]
        )

        confirmed += filled

        if not unit_14_terminal_status(
            record["state"]
        ):

            inflight += max(

                D(0),

                requested - filled,
            )

        updated_attempts.append(record)

    remaining = max(

        D(0),

        target - confirmed,
    )

    executable = remaining

    complete = (

        target > 0

        and confirmed >= target
    )

    if complete:

        state = "FILLED"

    elif not attempts:

        state = "NOT_STARTED"

    elif confirmed > 0:

        state = "PARTIAL"

    elif inflight > 0:

        state = "SUBMITTED"

    else:

        state = "OUTSTANDING"

    latest = (

        updated_attempts[-1]

        if updated_attempts

        else {}
    )

    return {

        "action": action,

        "state": state,

        "client_id":

            latest.get("client_id"),

        "exchange_order_id":

            latest.get("exchange_order_id"),

        "confirmed_filled":

            unit_14_amount(confirmed),

        "expected_quantity":

            unit_14_amount(target),

        "remaining_quantity":

            unit_14_amount(remaining),

        "inflight_quantity":

            unit_14_amount(inflight),

        "executable_quantity":

            unit_14_amount(executable),

        "complete": complete,

        "pending": inflight > 0,

        "retry_available":

            executable > 0,

        "attempts": updated_attempts,
    }


# ============================================================
# 14.52 INDEPENDENT ACTION HISTORY REFRESH
# ============================================================

def unit_14_refresh_action(
    cycle_id,
    action,
    symbol,
):

    try:

        history = unit_14_v3_history(symbol)

        return unit_14_stage_reconcile_order(

            cycle_id,

            action,

            history,
        )

    except Exception as exc:

        result = (
            unit_14_stage_reconcile_order(

                cycle_id,

                action,
            )
        )

        result["history_error"] = str(exc)

        print(

            "UNIT 14 HISTORY ACCOUNTING ERROR",

            "ACTION =", action,

            "ERROR =", str(exc),

            flush=True,
        )

        return result


# ============================================================
# 14.53 RECONCILE CYCLE TRANSACTIONS
# HISTORY READ ONLY WHEN REQUIRED
# ============================================================

def unit_14_stage_reconcile_cycle(
    cycle_id,
):

    results = {}

    history = None

    cycle = unit_14_stage_read(cycle_id)

    if cycle is not None:

        unresolved = any(

            not unit_14_terminal_status(
                record["state"]
            )

            for attempts in cycle[
                "order_attempts"
            ].values()

            for record in attempts
        )

        if unresolved:

            try:

                history = unit_14_v3_history(
                    cycle["symbol"]
                )

            except Exception as exc:

                print(

                    "UNIT 14 CYCLE HISTORY ERROR =",

                    str(exc),

                    flush=True,
                )

    for action in UNIT14_STAGE_ACTIONS:

        try:

            results[action] = (
                unit_14_stage_reconcile_order(

                    cycle_id,

                    action,

                    history,
                )
            )

        except Exception as exc:

            results[action] = {

                "action": action,

                "state": "ACCOUNTING_ERROR",

                "complete": False,

                "confirmed_filled": "0",

                "error": str(exc),
            }

    return results


# ============================================================
# 14.54 CLASSIFY SUBMISSION ERROR
#
# EXPLICIT REJECTION IS RETRYABLE
# TRANSPORT UNCERTAINTY IS NOT ASSUMED REJECTION
# ============================================================

def unit_14_submission_error_state(exc):

    code = getattr(

        exc,

        "code",

        None,
    )

    if code in (

        400,

        401,

        403,

        404,

        422,

        429,
    ):

        return "REJECTED"

    return "SUBMISSION_UNCERTAIN"


# ============================================================
# 14.55 DIRECT TRANSACTION EXECUTOR
#
# NO FULL-TARGET FUNDING CHECK
# NO BOT_MODE CHECK
# NO ATR CROSSING CHECK
# NO HEDGE COMPLETION CHECK
# NO MANDATORY HISTORY BEFORE FIRST SUBMISSION
#
# ONLY ACTUAL OUTSTANDING QUANTITY IS SUBMITTED
# ============================================================

def unit_14_execute_action(
    cycle_id,
    action,
    symbol,
    side,
    quantity,
    is_close=False,
    target_quantity=None,
):

    D = unit_14_v3_D

    quantity = D(quantity)

    if target_quantity is None:

        target_quantity = quantity

    unit_14_stage_target(

        cycle_id,

        action,

        target_quantity,
    )

    previous = (
        unit_14_stage_reconcile_order(

            cycle_id,

            action,
        )
    )

    if previous.get("pending"):

        previous = unit_14_refresh_action(

            cycle_id,

            action,

            symbol,
        )

    outstanding = D(

        previous.get(
            "remaining_quantity",
            "0",
        )
    )

    available_quantity = D(

        previous.get(
            "executable_quantity",
            "0",
        )
    )

    executable = min(

        quantity,

        outstanding,

        available_quantity,
    )

    if executable <= 0:

        return {

            **previous,

            "status": (

                "TARGET_EXECUTED"

                if previous.get("complete")

                else "NO_UNALLOCATED_QUANTITY"
            ),

            "attempted": False,

            "exchange_write": False,
        }

    if is_close:

        position = unit_14_v3_position(side)

        current_size = (

            D(position["size"])

            if position is not None

            else D(0)
        )

        executable = min(

            executable,

            current_size,
        )

        if executable <= 0:

            return {

                **previous,

                "status":
                    "NO_CURRENT_CLOSE_QUANTITY",

                "attempted": False,

                "exchange_write": False,
            }

    claim = unit_14_stage_claim(

        cycle_id,

        action,

        executable,

        target_quantity,

        symbol=symbol,

        side=side,

        is_close=is_close,
    )

    client_id = claim["client_id"]

    print(

        "UNIT 14 EXECUTION ATTEMPT",

        "ACTION =", action,

        "SIDE =", side,

        "QUANTITY =", executable,

        "TARGET =", target_quantity,

        "CLIENT ID =", client_id,

        flush=True,
    )

    try:

        response = unit_14_submit_order(

            symbol,

            side,

            executable,

            client_id,

            is_close=is_close,
        )

        details = unit_14_response_details(
            response
        )

        unit_14_stage_update(

            client_id,

            details["state"],

            details["exchange_order_id"],

            details["confirmed_filled"],

            response=response,
        )

    except Exception as exc:

        state = (
            unit_14_submission_error_state(exc)
        )

        unit_14_stage_update(

            client_id,

            state,

            error=str(exc),
        )

        print(

            "UNIT 14 EXCHANGE SUBMISSION ERROR",

            "ACTION =", action,

            "STATE =", state,

            "ERROR =", str(exc),

            flush=True,
        )

        result = (
            unit_14_stage_reconcile_order(

                cycle_id,

                action,
            )
        )

        return {

            **result,

            "status": state,

            "submission_status": state,

            "client_id": client_id,

            "attempted": True,

            "exchange_write": False,

            "error": str(exc),
        }

    result = (
        unit_14_stage_reconcile_order(

            cycle_id,

            action,
        )
    )

    if not unit_14_terminal_status(
        details["state"]
    ):

        result = unit_14_refresh_action(

            cycle_id,

            action,

            symbol,
        )

    attempts = result.get(

        "attempts",

        [],
    )

    current_attempt = next(

        (

            row

            for row in attempts

            if row["client_id"] == client_id
        ),

        {},
    )

    actual_fill = D(

        current_attempt.get(
            "confirmed_filled",
            "0",
        )
    )

    actual_order_id = (

        current_attempt.get(
            "exchange_order_id"
        )

        or details["exchange_order_id"]
    )

    result.update({

        "status": result["state"],

        "submission_status":

            current_attempt.get(

                "state",

                details["state"],
            ),

        "client_id": client_id,

        "exchange_order_id":
            actual_order_id,

        "submitted_quantity":

            unit_14_amount(executable),

        "attempt_confirmed_filled":

            unit_14_amount(actual_fill),

        "attempted": True,

        "exchange_write":

            bool(

                actual_order_id

                or actual_fill > 0
            ),

        "position_side": side,

        "symbol": symbol,

        "is_close": is_close,
    })

    print(

        "UNIT 14 EXECUTION RESULT",

        "ACTION =", action,

        "SUBMITTED =", executable,

        "CONFIRMED =", actual_fill,

        "TOTAL CONFIRMED =",

        result["confirmed_filled"],

        "OUTSTANDING =",

        result["remaining_quantity"],

        "ORDER ID =", actual_order_id,

        flush=True,
    )

    return result


# ============================================================
# 14.56 PROGRESSIVE OPENING EXECUTOR
#
# FULL TARGET NEED NOT BE FUNDED
# EXECUTE AFFORDABLE QUANTITY
# ============================================================

def unit_14_execute_progressive_open(
    cycle_id,
    action,
    symbol,
    side,
    target_quantity,
    mark,
    leverage,
    quantity_step,
    minimum_quantity,
    contract_multiplier="1",
    margin_buffer_percent="0",
):

    D = unit_14_v3_D

    target_quantity = D(target_quantity)

    unit_14_stage_target(

        cycle_id,

        action,

        target_quantity,
    )

    previous = (
        unit_14_stage_reconcile_order(

            cycle_id,

            action,
        )
    )

    if previous.get("pending"):

        previous = unit_14_refresh_action(

            cycle_id,

            action,

            symbol,
        )

    outstanding = D(

        previous.get(
            "executable_quantity",
            "0",
        )
    )

    if outstanding <= 0:

        return {

            **previous,

            "status": (

                "TARGET_EXECUTED"

                if previous.get("complete")

                else "NO_UNALLOCATED_QUANTITY"
            ),

            "attempted": False,

            "exchange_write": False,
        }

    available = unit_14_v3_balance()

    funding = unit_14_affordable_quantity(

        available,

        outstanding,

        mark,

        leverage,

        quantity_step,

        contract_multiplier,

        margin_buffer_percent,
    )

    executable = funding["executable"]

    print(

        "UNIT 14 PROGRESSIVE FUNDING",

        "ACTION =", action,

        "AVAILABLE =", available,

        "OUTSTANDING =", outstanding,

        "AFFORDABLE =", executable,

        "REMAINING AFTER SUBMISSION =",

        funding["remaining"],

        flush=True,
    )

    if executable < D(minimum_quantity):

        return {

            **previous,

            "status":
                "AVAILABLE_QUANTITY_BELOW_EXCHANGE_MINIMUM",

            "available_balance":

                unit_14_amount(available),

            "affordable_quantity":

                unit_14_amount(executable),

            "attempted": False,

            "exchange_write": False,
        }

    result = unit_14_execute_action(

        cycle_id,

        action,

        symbol,

        side,

        executable,

        is_close=False,

        target_quantity=target_quantity,
    )

    result["progressive_funding"] = {

        key: unit_14_amount(value)

        for key, value in funding.items()
    }

    return result


# ============================================================
# 14.57 DIRECT CLOSING EXECUTOR
#
# NO AVAILABLE BALANCE REQUIREMENT
# CLOSE ACTUAL OUTSTANDING POSITION QUANTITY
# ============================================================

def unit_14_execute_progressive_close(
    cycle_id,
    action,
    symbol,
    side,
    target_quantity,
    quantity_step,
    minimum_quantity,
):

    D = unit_14_v3_D

    target_quantity = D(target_quantity)

    unit_14_stage_target(

        cycle_id,

        action,

        target_quantity,
    )

    previous = (
        unit_14_stage_reconcile_order(

            cycle_id,

            action,
        )
    )

    if previous.get("pending"):

        previous = unit_14_refresh_action(

            cycle_id,

            action,

            symbol,
        )

    outstanding = D(

        previous.get(
            "executable_quantity",
            "0",
        )
    )

    position = unit_14_v3_position(side)

    current_size = (

        D(position["size"])

        if position is not None

        else D(0)
    )

    executable = unit_14_v3_floor(

        min(

            outstanding,

            current_size,
        ),

        quantity_step,
    )

    if executable < D(minimum_quantity):

        return {

            **previous,

            "status": (

                "TARGET_EXECUTED"

                if previous.get("complete")

                else "NO_EXECUTABLE_CLOSE_QUANTITY"
            ),

            "current_position_quantity":

                unit_14_amount(current_size),

            "executable_close_quantity":

                unit_14_amount(executable),

            "attempted": False,

            "exchange_write": False,
        }

    return unit_14_execute_action(

        cycle_id,

        action,

        symbol,

        side,

        executable,

        is_close=True,

        target_quantity=target_quantity,
    )


# ============================================================
# 14.58 CONFIRMED QUANTITY HELPER
# ============================================================

def unit_14_confirmed_quantity(
    orders,
    action,
):

    return Decimal(

        str(

            orders.get(

                action,

                {},
            ).get(

                "confirmed_filled",

                "0",
            )
        )
    )


# ============================================================
# 14.59 INDEPENDENT PAIR ACCOUNTING
# ============================================================

def unit_14_read_pair(
    cycle_id,
    stage,
):

    close_action, open_action = (
        unit_14_pair_actions(stage)
    )

    return {

        close_action:

            unit_14_stage_reconcile_order(

                cycle_id,

                close_action,
            ),

        open_action:

            unit_14_stage_reconcile_order(

                cycle_id,

                open_action,
            ),
    }


def unit_14_pair_complete(
    orders,
    stage,
):

    close_action, open_action = (
        unit_14_pair_actions(stage)
    )

    return bool(

        orders.get(

            close_action,

            {},
        ).get("complete")

        and orders.get(

            open_action,

            {},
        ).get("complete")
    )


def unit_14_pair_started(
    orders,
    stage,
):

    return any(

        bool(

            orders.get(

                action,

                {},
            ).get("attempts")
        )

        for action in unit_14_pair_actions(
            stage
        )
    )


# ============================================================
# 14.60 TERMINATE FLAT MANAGEMENT CYCLE
#
# UNRESOLVED HISTORY DOES NOT KEEP A FLAT CYCLE
# ACTIVE OR PREVENT A NEW POSITION CYCLE
# ============================================================

def unit_14_finalize_flat_cycle(
    cycle_id,
):

    cycle = unit_14_stage_read(cycle_id)

    if cycle is None:

        return {

            "status": "CYCLE_NOT_FOUND",

            "terminated": False,
        }

    positions = unit_14_v3_positions()

    if positions:

        return {

            "status": "POSITIONS_ACTIVE",

            "terminated": False,
        }

    unit_14_set_cycle_stage(

        cycle_id,

        "EXCHANGE_FLAT",

        "CLOSED",
    )

    return {

        "status": "CYCLE_TERMINATED",

        "cycle_id": cycle_id,

        "terminated": True,

        "state": "CLOSED",

        "exchange_write": False,
    }


# ============================================================
# END COMPLETE UNIT 14 V6
# PART 2 OF 4
# NEXT: H1 / H2 / R1 / R2 / B1 - B5
# ZERO INDENTATION
# ============================================================



# ============================================================
# COMPLETE UNIT 14 V6 RECONSTRUCTION
# PART 3 OF 4
# H1 / H2 / R1 / R2 / B1 - B5
# DYNAMIC SIGNED ATR
# PROGRESSIVE FUNDING
# SYMMETRICAL RESTORATION
# ZERO INDENTATION
# ============================================================


# ============================================================
# 14.61 EXECUTION EVENT COLLECTION
# ============================================================

def unit_14_collect_event(events, result):

    if result.get("attempted"):

        events.append(result)

    return result


# ============================================================
# 14.62 PERSIST ACTIVATED EXECUTION STAGE
#
# ONCE ACTIVATED, OUTSTANDING EXECUTION CONTINUES
# WITHOUT REQUIRING ANOTHER ATR CROSSING
# ============================================================

def unit_14_activate_stage(
    cycle_id,
    stage,
):

    unit_14_state_set(
        cycle_id,
        stage + "_ACTIVATED",
        True,
    )

    print(
        "UNIT 14 STAGE ACTIVATED =",
        stage,
        flush=True,
    )


def unit_14_stage_activated(
    cycle_id,
    stage,
):

    return bool(

        unit_14_state_get(

            cycle_id,

            stage + "_ACTIVATED",

            False,
        )
    )


# ============================================================
# 14.63 STAGE QUANTITY ACCOUNTING
#
# ZERO TARGET REQUIRES NO EXCHANGE ORDER
# ============================================================

def unit_14_action_completed(
    cycle_id,
    action,
):

    target = unit_14_stage_target(
        cycle_id,
        action,
    )

    if target is None:

        return False

    result = unit_14_stage_reconcile_order(
        cycle_id,
        action,
    )

    confirmed = Decimal(
        result["confirmed_filled"]
    )

    return confirmed >= target


def unit_14_stage_completed(
    cycle_id,
    stage,
):

    close_action, open_action = (
        unit_14_pair_actions(stage)
    )

    return (

        unit_14_action_completed(
            cycle_id,
            close_action,
        )

        and unit_14_action_completed(
            cycle_id,
            open_action,
        )
    )


# ============================================================
# 14.64 CURRENT STAGE FILL TOTAL
# ============================================================

def unit_14_action_filled(
    cycle_id,
    action,
):

    result = unit_14_stage_reconcile_order(
        cycle_id,
        action,
    )

    return Decimal(
        result["confirmed_filled"]
    )


def unit_14_action_outstanding(
    cycle_id,
    action,
):

    result = unit_14_stage_reconcile_order(
        cycle_id,
        action,
    )

    return Decimal(
        result["remaining_quantity"]
    )


# ============================================================
# 14.65 CURRENT STAGE EXECUTABLE QUANTITY
# ============================================================

def unit_14_action_executable(
    cycle_id,
    action,
):

    result = unit_14_stage_reconcile_order(
        cycle_id,
        action,
    )

    return Decimal(
        result["executable_quantity"]
    )


# ============================================================
# 14.66 ORIGINAL AND OPPOSITE POSITION SIDES
# ============================================================

def unit_14_stage_sides(
    original_side,
    stage,
):

    opposite = unit_14_opposite_side(
        original_side
    )

    if stage in ("H1", "H2"):

        return original_side, opposite

    return opposite, original_side


# ============================================================
# 14.67 CURRENT EXCHANGE SIDE QUANTITY
# ============================================================

def unit_14_current_side_quantity(side):

    position = unit_14_v3_position(side)

    if position is None:

        return Decimal("0")

    return Decimal(
        str(position["size"])
    )


# ============================================================
# 14.68 CREATE HEDGE STAGE TARGETS
# ============================================================

def unit_14_initialize_hedge_targets(
    cycle,
    config,
):

    cycle_id = cycle["cycle_id"]

    precision = unit_14_contract_details(
        config
    )

    quantities = (
        unit_14_symmetrical_quantities(

            cycle["original_quantity"],

            precision["step"],
        )
    )

    h1 = quantities["h1_quantity"]

    h2 = quantities["h2_quantity"]

    for action in ("H1-C", "H1-H"):

        unit_14_stage_target(
            cycle_id,
            action,
            h1,
        )

    for action in ("H2-C", "H2-H"):

        unit_14_stage_target(
            cycle_id,
            action,
            h2,
        )

    return quantities


# ============================================================
# 14.69 IMPORT CONFIRMED CURRENT TP TRANSACTIONS
#
# NOT LEGACY HISTORY IMPORT
# CURRENT UNIT 13 V8 EXECUTION HANDOVER ONLY
#
# TRANSACTIONS MUST BELONG TO A KNOWN POSITION
# ASSOCIATED WITH THIS MANAGEMENT CYCLE
# ============================================================

def unit_14_sync_tp_transactions(
    cycle,
    unit_13_result,
):

    cycle_id = cycle["cycle_id"]

    symbol = cycle["symbol"]

    known_cycles = set(

        unit_14_state_get(

            cycle_id,

            "ASSOCIATED_POSITION_CYCLES",

            [cycle_id],
        )
    )

    recorded = []

    for transaction in unit_14_tp_transactions(
        unit_13_result
    ):

        if str(

            transaction.get("symbol")

            or ""

        ).upper() != symbol.upper():

            continue

        transaction_cycle = (
            transaction.get("cycle_id")
        )

        if transaction_cycle not in known_cycles:

            continue

        normalized = dict(transaction)

        normalized["confirmed_filled"] = (

            transaction.get("confirmed_filled")

            or transaction.get("filled_quantity")

            or transaction.get("confirmed_quantity")

            or transaction.get("executedQty")

            or "0"
        )

        normalized["action"] = (

            transaction.get("action")

            or transaction.get("stage")

            or "TP-C"
        )

        if unit_14_record_external_transaction(

            cycle_id,

            normalized,
        ):

            recorded.append(normalized)

    return recorded


# ============================================================
# 14.70 ASSOCIATE ACTUAL POSITION CYCLE
#
# ACCOUNTING ASSOCIATION ONLY
# DOES NOT LOCK UNIT 13 EXECUTION
# ============================================================

def unit_14_associate_position(
    cycle_id,
    position,
):

    if position is None:

        return

    position_cycle = unit_14_v3_trade_key(
        position
    )

    known = unit_14_state_get(

        cycle_id,

        "ASSOCIATED_POSITION_CYCLES",

        [cycle_id],
    )

    if position_cycle not in known:

        known.append(position_cycle)

        unit_14_state_set(

            cycle_id,

            "ASSOCIATED_POSITION_CYCLES",

            known,
        )


# ============================================================
# 14.71 CONFIRMED INDEPENDENT TP CLOSE TOTAL
# ============================================================

def unit_14_external_close_total(
    cycle_id,
    side,
):

    return sum(

        (

            Decimal(row["quantity"])

            for row in unit_14_external_transactions(
                cycle_id
            )

            if row["position_side"] == side
        ),

        Decimal("0"),
    )


# ============================================================
# 14.72 EXPECTED DISTRIBUTION FROM ACTUAL FILLS
#
# TP CLOSURES ARE ACCOUNTED FOR SEPARATELY
# ============================================================

def unit_14_cycle_distribution(cycle):

    D = unit_14_v3_D

    cycle_id = cycle["cycle_id"]

    original = cycle["original_side"]

    opposite = unit_14_opposite_side(original)

    baseline = D(
        cycle["original_quantity"]
    )

    fills = {

        action: unit_14_action_filled(

            cycle_id,

            action,
        )

        for action in UNIT14_HEDGE_ACTIONS
    }

    backup_quantity = sum(

        (

            unit_14_action_filled(

                cycle_id,

                action,
            )

            for action in UNIT14_BACKUP_ACTIONS
        ),

        D(0),
    )

    original_tp = unit_14_external_close_total(

        cycle_id,

        original,
    )

    opposite_tp = unit_14_external_close_total(

        cycle_id,

        opposite,
    )

    original_quantity = (

        baseline

        - fills["H1-C"]

        - fills["H2-C"]

        + fills["R1-O"]

        + fills["R2-O"]

        + backup_quantity

        - original_tp
    )

    opposite_quantity = (

        fills["H1-H"]

        + fills["H2-H"]

        - fills["R1-C"]

        - fills["R2-C"]

        - opposite_tp
    )

    return {

        "original_side": original,

        "opposite_side": opposite,

        "baseline_quantity": baseline,

        "original_quantity":

            max(D(0), original_quantity),

        "opposite_quantity":

            max(D(0), opposite_quantity),

        "original_tp_closed": original_tp,

        "opposite_tp_closed": opposite_tp,

        "backup_quantity": backup_quantity,

        "fills": fills,
    }


# ============================================================
# 14.73 REMAINING CYCLE QUANTITY
#
# CONFIRMED TP CLOSURES ARE NOT AUTOMATICALLY
# REOPENED AS NEW EXPOSURE
# ============================================================

def unit_14_remaining_cycle_quantity(cycle):

    distribution = unit_14_cycle_distribution(
        cycle
    )

    return max(

        Decimal("0"),

        distribution["baseline_quantity"]

        - distribution["original_tp_closed"]

        - distribution["opposite_tp_closed"],
    )


# ============================================================
# 14.74 RECALCULATE RECOVERY TARGETS
#
# ADJUST REMAINING REQUIREMENT
# DO NOT ALTER CONFIRMED EXCHANGE FILLS
# ============================================================

def unit_14_prepare_recovery_targets(
    cycle,
    config,
    stage,
    direct=False,
):

    D = unit_14_v3_D

    cycle_id = cycle["cycle_id"]

    precision = unit_14_contract_details(
        config
    )

    step = precision["step"]

    original = cycle["original_side"]

    opposite = unit_14_opposite_side(original)

    distribution = unit_14_cycle_distribution(
        cycle
    )

    remaining_total = (
        unit_14_remaining_cycle_quantity(
            cycle
        )
    )

    quantities = unit_14_symmetrical_quantities(

        remaining_total,

        step,
    )

    if direct or stage == "R2":

        desired_original = remaining_total

        desired_opposite = D(0)

    else:

        desired_original = quantities[
            "h2_quantity"
        ]

        desired_opposite = quantities[
            "h1_quantity"
        ]

    current_original = distribution[
        "original_quantity"
    ]

    current_opposite = distribution[
        "opposite_quantity"
    ]

    actual_original = (
        unit_14_current_side_quantity(
            original
        )
    )

    actual_opposite = (
        unit_14_current_side_quantity(
            opposite
        )
    )

    close_action, open_action = (
        unit_14_pair_actions(stage)
    )

    closed = unit_14_action_filled(

        cycle_id,

        close_action,
    )

    opened = unit_14_action_filled(

        cycle_id,

        open_action,
    )

    close_remaining = max(

        D(0),

        current_opposite - desired_opposite,
    )

    close_remaining = min(

        close_remaining,

        actual_opposite,
    )

    open_remaining = max(

        D(0),

        desired_original - current_original,
    )

    close_target = closed + unit_14_v3_floor(

        close_remaining,

        step,
    )

    open_target = opened + unit_14_v3_floor(

        open_remaining,

        step,
    )

    unit_14_update_stage_target(

        cycle_id,

        close_action,

        close_target,
    )

    unit_14_update_stage_target(

        cycle_id,

        open_action,

        open_target,
    )

    print(

        "UNIT 14 RECOVERY DISTRIBUTION",

        "STAGE =", stage,

        "ACTUAL ORIGINAL =", actual_original,

        "ACTUAL OPPOSITE =", actual_opposite,

        "DESIRED ORIGINAL =", desired_original,

        "DESIRED OPPOSITE =", desired_opposite,

        "CLOSE TARGET =", close_target,

        "OPEN TARGET =", open_target,

        flush=True,
    )

    return {

        "close_target": close_target,

        "open_target": open_target,

        "desired_original": desired_original,

        "desired_opposite": desired_opposite,

        "direct_recovery": direct,
    }


# ============================================================
# 14.75 ADJUST HEDGE TARGET TO REMAINING ORIGINAL
#
# CONFIRMED INDEPENDENT TP EXECUTION REDUCES
# THE QUANTITY STILL AVAILABLE FOR CONVERSION
# ============================================================

def unit_14_adjust_hedge_targets(
    cycle,
    config,
    stage,
):

    D = unit_14_v3_D

    cycle_id = cycle["cycle_id"]

    precision = unit_14_contract_details(
        config
    )

    remaining = unit_14_remaining_cycle_quantity(
        cycle
    )

    quantities = unit_14_symmetrical_quantities(

        remaining,

        precision["step"],
    )

    target = (

        quantities["h1_quantity"]

        if stage == "H1"

        else quantities["h2_quantity"]
    )

    close_action, open_action = (
        unit_14_pair_actions(stage)
    )

    closed = unit_14_action_filled(

        cycle_id,

        close_action,
    )

    opened = unit_14_action_filled(

        cycle_id,

        open_action,
    )

    actual_original = (
        unit_14_current_side_quantity(

            cycle["original_side"]
        )
    )

    target = max(

        closed,

        opened,

        min(

            target,

            closed + actual_original,
        ),
    )

    unit_14_update_stage_target(

        cycle_id,

        close_action,

        target,
    )

    unit_14_update_stage_target(

        cycle_id,

        open_action,

        target,
    )

    return target


# ============================================================
# 14.76 EXECUTE AFFORDABLE OPENING PORTION
#
# USED BY ALL HEDGE AND RECOVERY OPENING LEGS
# ============================================================

def unit_14_pair_open(
    cycle,
    config,
    action,
    side,
    mark,
    events,
):

    cycle_id = cycle["cycle_id"]

    precision = unit_14_contract_details(
        config
    )

    position = unit_14_v3_position(side)

    fallback = (

        position.get("leverage")

        if position is not None

        else unit_14_state_get(

            cycle_id,

            "ORIGINAL_LEVERAGE",

            "5",
        )
    )

    leverage = unit_14_opening_leverage(

        config,

        side,

        fallback,
    )

    target = unit_14_stage_target(

        cycle_id,

        action,
    )

    if target is None or target <= 0:

        return {

            "action": action,

            "status": "ZERO_TARGET",

            "attempted": False,

            "exchange_write": False,
        }

    result = unit_14_execute_progressive_open(

        cycle_id,

        action,

        cycle["symbol"],

        side,

        target,

        mark,

        leverage,

        precision["step"],

        precision["minimum"],

        precision["multiplier"],
    )

    unit_14_collect_event(
        events,
        result,
    )

    if Decimal(

        result.get(

            "attempt_confirmed_filled",

            "0",
        )

    ) > 0:

        unit_14_associate_position(

            cycle_id,

            unit_14_v3_position(side),
        )

    return result


# ============================================================
# 14.77 EXECUTE CLOSING PORTION
#
# NO OPENING-MARGIN REQUIREMENT
# ============================================================

def unit_14_pair_close(
    cycle,
    config,
    action,
    side,
    quantity,
    events,
):

    D = unit_14_v3_D

    cycle_id = cycle["cycle_id"]

    precision = unit_14_contract_details(
        config
    )

    target = unit_14_stage_target(

        cycle_id,

        action,
    )

    if target is None:

        return {

            "action": action,

            "status": "ZERO_TARGET",

            "attempted": False,

            "exchange_write": False,
        }

    quantity = unit_14_v3_floor(

        min(

            D(quantity),

            unit_14_action_executable(

                cycle_id,

                action,
            ),

            unit_14_current_side_quantity(side),
        ),

        precision["step"],
    )

    if quantity < precision["minimum"]:

        return {

            "action": action,

            "status": "NO_EXECUTABLE_QUANTITY",

            "attempted": False,

            "exchange_write": False,
        }

    result = unit_14_execute_action(

        cycle_id,

        action,

        cycle["symbol"],

        side,

        quantity,

        is_close=True,

        target_quantity=target,
    )

    unit_14_collect_event(
        events,
        result,
    )

    return result


# ============================================================
# 14.78 PROGRESSIVE PAIRED STAGE EXECUTION
#
# 1. OPEN AFFORDABLE PORTION
# 2. CLOSE MATCHING PORTION
# 3. RELEASE ADDITIONAL FUNDS IF NECESSARY
# 4. OPEN ADDITIONAL AFFORDABLE PORTION
# 5. RETAIN ACTUAL OUTSTANDING QUANTITIES
#
# NO REQUIREMENT TO FUND THE ENTIRE STAGE
# ============================================================

def unit_14_stage_execute_pair(
    cycle,
    config,
    stage,
    mark,
    direct=False,
):

    D = unit_14_v3_D

    cycle_id = cycle["cycle_id"]

    events = []

    precision = unit_14_contract_details(
        config
    )

    close_action, open_action = (
        unit_14_pair_actions(stage)
    )

    close_side, open_side = (
        unit_14_stage_sides(

            cycle["original_side"],

            stage,
        )
    )

    unit_14_activate_stage(

        cycle_id,

        stage,
    )

    if stage in ("H1", "H2"):

        unit_14_adjust_hedge_targets(

            cycle,

            config,

            stage,
        )

    else:

        unit_14_prepare_recovery_targets(

            cycle,

            config,

            stage,

            direct=direct,
        )

    # --------------------------------------------------------
    # EXECUTE AVAILABLE OPENING PORTION
    # --------------------------------------------------------

    opening = unit_14_pair_open(

        cycle,

        config,

        open_action,

        open_side,

        mark,

        events,
    )

    opened = unit_14_action_filled(

        cycle_id,

        open_action,
    )

    closed = unit_14_action_filled(

        cycle_id,

        close_action,
    )

    close_target = unit_14_stage_target(

        cycle_id,

        close_action,
    )

    open_target = unit_14_stage_target(

        cycle_id,

        open_action,
    )

    # --------------------------------------------------------
    # MATCH CONFIRMED OPENING WITH CLOSING
    # --------------------------------------------------------

    matched_close = max(

        D(0),

        opened - closed,
    )

    # Independent TP closures can make the two
    # remaining recovery requirements unequal.

    close_only_requirement = max(

        D(0),

        close_target - open_target,
    )

    matched_close = max(

        D(0),

        opened

        + close_only_requirement

        - closed,
    )

    if matched_close > 0:

        unit_14_pair_close(

            cycle,

            config,

            close_action,

            close_side,

            matched_close,

            events,
        )

    # --------------------------------------------------------
    # REFRESH OUTSTANDING QUANTITIES
    # --------------------------------------------------------

    close_remaining = unit_14_action_executable(

        cycle_id,

        close_action,
    )

    open_remaining = unit_14_action_executable(

        cycle_id,

        open_action,
    )

    # --------------------------------------------------------
    # IF OPENING FUNDS ARE INSUFFICIENT,
    # RELEASE FUNDS THROUGH PROGRESSIVE CLOSURE
    #
    # DO NOT REQUIRE FULL STAGE FUNDING
    # --------------------------------------------------------

    insufficient_funding = (

        opening.get("status")

        == "AVAILABLE_QUANTITY_BELOW_EXCHANGE_MINIMUM"
    )

    if (

        insufficient_funding

        and close_remaining > 0

        and open_remaining > 0
    ):

        release_quantity = min(

            close_remaining,

            open_remaining,

            unit_14_current_side_quantity(
                close_side
            ),

            max(

                precision["minimum"],

                precision["step"],
            ),
        )

        unit_14_pair_close(

            cycle,

            config,

            close_action,

            close_side,

            release_quantity,

            events,
        )

    # --------------------------------------------------------
    # RECHECK BALANCE THROUGH OPENING EXECUTOR
    # --------------------------------------------------------

    if unit_14_action_executable(

        cycle_id,

        open_action,

    ) > 0:

        unit_14_pair_open(

            cycle,

            config,

            open_action,

            open_side,

            mark,

            events,
        )

    # --------------------------------------------------------
    # FINAL MATCHING CLOSE FOR THIS SCAN
    # --------------------------------------------------------

    opened = unit_14_action_filled(

        cycle_id,

        open_action,
    )

    closed = unit_14_action_filled(

        cycle_id,

        close_action,
    )

    final_close = max(

        D(0),

        opened

        + close_only_requirement

        - closed,
    )

    if final_close > 0:

        unit_14_pair_close(

            cycle,

            config,

            close_action,

            close_side,

            final_close,

            events,
        )

    # --------------------------------------------------------
    # ACTUAL COMPLETION ACCOUNTING
    # --------------------------------------------------------

    complete = unit_14_stage_completed(

        cycle_id,

        stage,
    )

    closed = unit_14_action_filled(

        cycle_id,

        close_action,
    )

    opened = unit_14_action_filled(

        cycle_id,

        open_action,
    )

    status = (

        stage + "_COMPLETED"

        if complete

        else stage + "_IN_PROGRESS"
    )

    unit_14_set_cycle_stage(

        cycle_id,

        status,
    )

    if complete:

        unit_14_state_set(

            cycle_id,

            stage + "_COMPLETED",

            True,
        )

    print(

        "UNIT 14 STAGE =", stage,

        "CLOSE TARGET =", close_target,

        "OPEN TARGET =", open_target,

        "CLOSED =", closed,

        "OPENED =", opened,

        "COMPLETE =", complete,

        flush=True,
    )

    return {

        "stage": stage,

        "status": status,

        "complete": complete,

        "direct_recovery": direct,

        "close_side": close_side,

        "open_side": open_side,

        "closed_quantity":

            unit_14_amount(closed),

        "opened_quantity":

            unit_14_amount(opened),

        "close_target":

            unit_14_amount(close_target),

        "open_target":

            unit_14_amount(open_target),

        "execution_events": events,

        "exchange_write": any(

            event.get("exchange_write", False)

            for event in events
        ),
    }


# ============================================================
# 14.79 INITIALIZE NEW OR EXISTING POSITION CYCLE
#
# ORIGINAL ENTRY IS PRESERVED THROUGH CONVERSIONS
# ============================================================

def unit_14_initialize_position_cycle(
    config,
    position,
    mark,
    atr,
):

    details = unit_14_position_details(
        position
    )

    cycle_id = details["cycle_id"]

    unit_14_stage_create_cycle(

        cycle_id,

        details["symbol"],

        details["side"],

        details["size"],

        details["entry"],

        atr,
    )

    cycle = unit_14_stage_read(
        cycle_id
    )

    if unit_14_state_get(

        cycle_id,

        "ADVERSE_PEAK",

    ) is None:

        peak = unit_14_update_adverse_peak(

            details["side"],

            details["entry"],

            mark,
        )

        unit_14_state_set(

            cycle_id,

            "ADVERSE_PEAK",

            unit_14_amount(peak),
        )

    unit_14_state_set(

        cycle_id,

        "ORIGINAL_LEVERAGE",

        unit_14_amount(
            details["leverage"]
        ),
    )

    unit_14_associate_position(

        cycle_id,

        position,
    )

    unit_14_initialize_hedge_targets(

        cycle,

        config,
    )

    return cycle


# ============================================================
# 14.80 DYNAMIC ATR CYCLE REFERENCES
#
# CURRENT ATR USED EVERY SCAN
# FROZEN_ATR DATABASE FIELD IS NOT USED
# AS THE EXECUTION THRESHOLD
# ============================================================

def unit_14_cycle_atr(
    cycle,
    mark,
    atr,
):

    cycle_id = cycle["cycle_id"]

    previous_peak = unit_14_state_get(
        cycle_id,
        "ADVERSE_PEAK",
        cycle["original_entry"],
    )

    peak = unit_14_update_adverse_peak(
        cycle["original_side"],
        previous_peak,
        mark,
    )

    unit_14_state_set(
        cycle_id,
        "ADVERSE_PEAK",
        unit_14_amount(peak),
    )

    references = unit_14_atr_references(
        cycle["original_side"],
        cycle["original_entry"],
        peak,
        mark,
        atr,
    )

    print(
        "UNIT 14 DYNAMIC ATR =", atr,
        flush=True,
    )

    print(
        "UNIT 14 ORIGINAL ENTRY =",
        cycle["original_entry"],
        flush=True,
    )

    print(
        "UNIT 14 ADVERSE PEAK =", peak,
        flush=True,
    )

    print(
        "UNIT 14 ADVERSE ATR INDEX =",
        references["adverse_atr"],
        flush=True,
    )

    print(
        "UNIT 14 RECOVERY ATR INDEX =",
        references["recovery_atr"],
        flush=True,
    )

    for stage in ("h1", "h2", "r1", "r2"):

        print(
            "UNIT 14",
            stage.upper(),
            "ATR THRESHOLD =",
            references[stage + "_threshold"],
            "TRIGGER =",
            references[stage + "_price"],
            "REACHED =",
            references[stage + "_reached"],
            flush=True,
        )

    return references

# ============================================================
# 14.81 BACKUP EXPOSURE ACCOUNTING
#
# EXISTING RENDER EXPOSURE CAP RETAINED
# NO NEW EXPOSURE LIMIT INTRODUCED
# ============================================================

def unit_14_backup_margin_available(
    config,
    available,
    mark,
    exposure_cap_percent,
):

    D = unit_14_v3_D

    precision = unit_14_contract_details(
        config
    )

    used_margin = D(0)

    for position in unit_14_v3_positions().values():

        used_margin += unit_14_required_margin(

            position["size"],

            mark,

            position["leverage"],

            precision["multiplier"],
        )

    available = D(available)

    estimated_equity = (

        available + used_margin
    )

    permitted_margin = (

        estimated_equity

        * D(exposure_cap_percent)

        / D(100)
    )

    remaining_cap = max(

        D(0),

        permitted_margin - used_margin,
    )

    return min(

        available,

        remaining_cap,
    )


# ============================================================
# 14.82 EXECUTE ONE BACKUP STAGE
#
# B1 - B5 USE EXISTING RENDER CONFIGURATION
# PROGRESSIVE FUNDING
# ============================================================

def unit_14_execute_backup(
    cycle,
    config,
    action,
    mark,
):

    D = unit_14_v3_D

    cycle_id = cycle["cycle_id"]

    side = cycle["original_side"]

    settings = unit_14_backup_configuration(
        config
    )

    precision = unit_14_contract_details(
        config
    )

    result = {

        "action": action,

        "stage": action,

        "status": "BACKUP_MONITORING",

        "attempted": False,

        "exchange_write": False,

        "complete": False,

        "backup_trigger_reached": False,
    }

    if not settings["enabled"]:

        result["status"] = (
            "BACKUP_DISABLED_BY_RENDER"
        )

        return result

    position = unit_14_v3_position(side)

    if position is None:

        result["status"] = (
            "NO_ORIGINAL_POSITION_FOR_BACKUP"
        )

        return result

    details = unit_14_position_details(
        position
    )

    trigger, reached = unit_14_v3_trigger(

        side,

        details["liquidation"],

        mark,

        settings["buffer_percent"],
    )

    result["backup_trigger"] = (
        unit_14_amount(trigger)
    )

    result["backup_trigger_reached"] = reached

    activated = unit_14_stage_activated(

        cycle_id,

        action,
    )

    if not reached and not activated:

        return result

    unit_14_activate_stage(

        cycle_id,

        action,
    )

    leverage = unit_14_opening_leverage(

        config,

        side,

        details["leverage"],
    )

    available = unit_14_v3_balance()

    target = unit_14_stage_target(

        cycle_id,

        action,
    )

    # --------------------------------------------------------
    # INITIALIZE BACKUP ALLOCATION ON ACTIVATION
    # --------------------------------------------------------

    if target is None:

        target = unit_14_balance_quantity(

            available,

            settings["margin_percent"],

            mark,

            leverage,

            precision["step"],

            precision["multiplier"],
        )

        if target < precision["minimum"]:

            result["status"] = (
                "BACKUP_ALLOCATION_BELOW_EXCHANGE_MINIMUM"
            )

            return result

        unit_14_stage_target(

            cycle_id,

            action,

            target,
        )

    accounting = unit_14_refresh_action(

        cycle_id,

        action,

        cycle["symbol"],
    )

    outstanding = D(

        accounting["executable_quantity"]
    )

    if unit_14_action_completed(

        cycle_id,

        action,
    ):

        result.update({

            "status": action + "_COMPLETED",

            "complete": True,
        })

        return result

    # --------------------------------------------------------
    # APPLY EXISTING RENDER EXPOSURE CAP
    # TO AFFORDABLE QUANTITY, NOT FULL TARGET
    # --------------------------------------------------------

    affordable_margin = (
        unit_14_backup_margin_available(

            config,

            available,

            mark,

            settings["exposure_cap_percent"],
        )
    )

    funding = unit_14_affordable_quantity(

        affordable_margin,

        outstanding,

        mark,

        leverage,

        precision["step"],

        precision["multiplier"],
    )

    executable = funding["executable"]

    result.update({

        "target_quantity":

            unit_14_amount(target),

        "available_balance":

            unit_14_amount(available),

        "affordable_quantity":

            unit_14_amount(executable),
    })

    if executable < precision["minimum"]:

        result["status"] = (
            "BACKUP_OUTSTANDING_QUANTITY"
        )

        return result

    execution = unit_14_execute_action(

        cycle_id,

        action,

        cycle["symbol"],

        side,

        executable,

        is_close=False,

        target_quantity=target,
    )

    result.update(execution)

    result["complete"] = (
        unit_14_action_completed(

            cycle_id,

            action,
        )
    )

    result["status"] = (

        action + "_COMPLETED"

        if result["complete"]

        else action + "_IN_PROGRESS"
    )

    print(

        "UNIT 14 BACKUP =", action,

        "TARGET =", target,

        "EXECUTABLE =", executable,

        "COMPLETE =", result["complete"],

        flush=True,
    )

    return result


# ============================================================
# 14.83 B1 - B5 SEQUENTIAL EXECUTION
#
# CALLED AFTER R2 COMPLETION
# EACH BACKUP USES ITS OWN EXECUTION RECORD
# ============================================================

def unit_14_execute_backups(
    cycle,
    config,
    mark,
):

    cycle_id = cycle["cycle_id"]

    events = []

    completed = []

    next_stage = None

    latest = {}

    for action in UNIT14_BACKUP_ACTIONS:

        if unit_14_action_completed(

            cycle_id,

            action,
        ):

            completed.append(action)

            continue

        next_stage = action

        latest = unit_14_execute_backup(

            cycle,

            config,

            action,

            mark,
        )

        unit_14_collect_event(

            events,

            latest,
        )

        if latest.get("complete"):

            completed.append(action)

            next_stage = None

            continue

        break

    status = (

        "ALL_BACKUPS_COMPLETED"

        if len(completed) == 5

        else latest.get(

            "status",

            "BACKUP_MONITORING",
        )
    )

    return {

        "status": status,

        "backups_filled": len(completed),

        "completed_backups": completed,

        "backup_next_stage": next_stage,

        "backup_trigger_reached":

            latest.get(

                "backup_trigger_reached",

                False,
            ),

        "backup_execution_attempted":

            bool(events),

        "backup_execution_completed":

            any(

                event.get("complete", False)

                for event in events
            ),

        "execution_events": events,

        "exchange_write": any(

            event.get("exchange_write", False)

            for event in events
        ),
    }


# ============================================================
# 14.84 HEDGE AND RECOVERY STAGE DISPATCHER
#
# EXISTING AND NEW POSITIONS
# INCLUSIVE ATR THRESHOLDS
# COMBINED STAGE EXECUTION
# DIRECT R1 BEFORE H2
#
# NO TP3 EXECUTION DEPENDENCY
# ============================================================

# ============================================================
# 14.83A RESTART COMPLETED DIRECT RECOVERY SEQUENCE
# ============================================================

def unit_14_restart_hedge_sequence(
    cycle,
    config,
    mark,
    atr,
):

    previous_id = cycle["cycle_id"]
    original = cycle["original_side"]
    opposite = unit_14_opposite_side(original)

    positions = unit_14_v3_positions()

    position = positions.get(original)

    if position is None:
        return None

    details = unit_14_position_details(position)

    quantity = details["size"]

    if quantity <= 0:
        return None

    if positions.get(opposite) is not None:
        return None

    sequence_id = uuid.uuid4().hex

    unit_14_stage_create_cycle(
        sequence_id,
        cycle["symbol"],
        original,
        quantity,
        cycle["original_entry"],
        atr,
    )

    new_cycle = unit_14_stage_read(sequence_id)

    unit_14_state_set(
        sequence_id,
        "PREVIOUS_HEDGE_SEQUENCE",
        previous_id,
    )

    unit_14_associate_position(
        sequence_id,
        position,
    )

    unit_14_state_set(
        sequence_id,
        "ORIGINAL_LEVERAGE",
        unit_14_amount(details["leverage"]),
    )

    peak = unit_14_update_adverse_peak(
        original,
        cycle["original_entry"],
        mark,
    )

    unit_14_state_set(
        sequence_id,
        "ADVERSE_PEAK",
        unit_14_amount(peak),
    )

    unit_14_initialize_hedge_targets(
        new_cycle,
        config,
    )

    unit_14_set_cycle_stage(
        previous_id,
        "HEDGE_SEQUENCE_RESTORED",
        "CLOSED",
    )

    print(
        "UNIT 14 NEW HEDGE SEQUENCE =",
        sequence_id,
        "PREVIOUS SEQUENCE =",
        previous_id,
        "QUANTITY =",
        quantity,
        flush=True,
    )

    return new_cycle
    
def unit_14_stage_dispatch(
    cycle,
    config,
    unit_13_result,
    mark,
    atr,
):

    cycle_id = cycle["cycle_id"]

    original = cycle["original_side"]

    events = []

    processed = []

    stage_results = []

    combined_h1_h2 = False

    combined_r1_r2 = False

    status = "HEDGE_MONITORING"

    unit_14_stage_reconcile_cycle(
        cycle_id
    )

    unit_14_sync_tp_transactions(

        cycle,

        unit_13_result,
    )

    references = unit_14_cycle_atr(

        cycle,

        mark,

        atr,
    )

    tp_result = unit_14_tp_position_result(

        unit_13_result,

        original,
    )

    tp1_completed = bool(

        tp_result.get("tp1_completed")
    )

    # --------------------------------------------------------
    # LOCAL STAGE EXECUTION HELPER
    # --------------------------------------------------------

    def execute(stage, direct=False):

        nonlocal status

        result = unit_14_stage_execute_pair(

            cycle,

            config,

            stage,

            mark,

            direct=direct,
        )

        processed.append(stage)

        stage_results.append(result)

        events.extend(

            result.get(

                "execution_events",

                [],
            )
        )

        status = result["status"]

        return result["complete"]

    # --------------------------------------------------------
    # CURRENT EXECUTION STATE
    # --------------------------------------------------------

    h1_done = unit_14_stage_completed(

        cycle_id,

        "H1",
    )

    h2_done = unit_14_stage_completed(

        cycle_id,

        "H2",
    )

    r1_done = unit_14_stage_completed(

        cycle_id,

        "R1",
    )

    r2_done = unit_14_stage_completed(

        cycle_id,

        "R2",
    )

    direct_recovery = bool(

        unit_14_state_get(

            cycle_id,

            "DIRECT_R1_RECOVERY",

            False,
        )
    )

    h1_active = unit_14_stage_activated(

        cycle_id,

        "H1",
    )

    h2_active = unit_14_stage_activated(

        cycle_id,

        "H2",
    )

    r1_active = unit_14_stage_activated(

        cycle_id,

        "R1",
    )

    r2_active = unit_14_stage_activated(

        cycle_id,

        "R2",
    )

    # --------------------------------------------------------
    # R2 COMPLETED: EXECUTE BACKUPS
    # --------------------------------------------------------

    # --------------------------------------------------------
    # RESTART AFTER COMPLETED DIRECT R1
    # EXECUTE RENEWED H1 OR COMBINED H1/H2
    # --------------------------------------------------------

    if (
        direct_recovery
        and r1_done
        and references["h1_reached"]
        and not tp1_completed
    ):

        new_cycle = unit_14_restart_hedge_sequence(
            cycle,
            config,
            mark,
            atr,
        )

        if new_cycle is not None:

            return unit_14_stage_dispatch(
                new_cycle,
                config,
                unit_13_result,
                mark,
                atr,
            )
    backup_result = {}

    if r2_done:

        backup_result = unit_14_execute_backups(

            cycle,

            config,

            mark,
        )

        events.extend(

            backup_result["execution_events"]
        )

        status = backup_result["status"]

    # --------------------------------------------------------
    # DIRECT R1 ALREADY COMPLETED
    # H2 AND R2 ARE NOT REQUIRED
    # --------------------------------------------------------

    elif direct_recovery and r1_done:

        status = "DIRECT_R1_RESTORED"

    # --------------------------------------------------------
    # CONTINUE ACTIVATED R2
    # NO NEW ATR CROSSING
    # --------------------------------------------------------

    elif r2_active:

        execute("R2")

    # --------------------------------------------------------
    # CONTINUE ACTIVATED R1
    # --------------------------------------------------------

    elif r1_active:

        if (
            not direct_recovery
            and references["r2_reached"]
        ):

            unit_14_state_set(
                cycle_id,
                "COMBINED_R1_R2_REQUESTED",
                True,
            )

        r1_done = execute(
            "R1",
            direct=direct_recovery,
        )

        if (
            r1_done
            and not direct_recovery
            and (
                references["r2_reached"]
                or unit_14_state_get(
                    cycle_id,
                    "COMBINED_R1_R2_REQUESTED",
                    False,
                )
            )
        ):

            combined_r1_r2 = True

            execute("R2")
            
    # --------------------------------------------------------
    # H2 COMPLETE: RECOVERY EXECUTION
    # --------------------------------------------------------

    elif h2_done:

        if references["r1_reached"]:

            if references["r2_reached"]:

                unit_14_state_set(
                    cycle_id,
                    "COMBINED_R1_R2_REQUESTED",
                    True,
                )

            r1_done = execute("R1")

            if (
                r1_done
                and (
                    references["r2_reached"]
                    or unit_14_state_get(
                        cycle_id,
                        "COMBINED_R1_R2_REQUESTED",
                        False,
                    )
                )
            ):

                combined_r1_r2 = True

                execute("R2")

        else:

            status = "H2_RECOVERY_MONITORING"

    # --------------------------------------------------------
    # H1 COMPLETE, H2 NOT ACTIVATED:
    # DIRECT R1 RECOVERY TAKES PRECEDENCE
    # WHEN MARKET HAS RECOVERED
    # --------------------------------------------------------

    elif (

        h1_done

        and not h2_active

        and references["r1_reached"]
    ):

        direct_recovery = True

        unit_14_state_set(

            cycle_id,

            "DIRECT_R1_RECOVERY",

            True,
        )

        execute(

            "R1",

            direct=True,
        )

    # --------------------------------------------------------
    # CONTINUE ACTIVATED H2
    # --------------------------------------------------------

    elif h2_active:

        h2_done = execute("H2")

        if (

            h2_done

            and references["r1_reached"]
        ):

            r1_done = execute("R1")

            if (

                r1_done

                and references["r2_reached"]
            ):

                combined_r1_r2 = True

                execute("R2")

    # --------------------------------------------------------
    # CONTINUE ACTIVATED H1
    # OR INITIATE H1 AT +1 ATR OR MORE
    #
    # AGREED PRE-TP1 H1 ACTIVATION BOUNDARY
    # EXISTING ACTIVATED STAGES CONTINUE
    # --------------------------------------------------------

    elif not h1_done:

        if (

            h1_active

            or (

                references["h1_reached"]

                and not tp1_completed
            )
        ):

            if references["h2_reached"]:

                unit_14_state_set(
                    cycle_id,
                    "COMBINED_H1_H2_REQUESTED",
                    True,
                )
            h1_done = execute("H1")

            if h1_done:

                if references["r1_reached"]:

                    direct_recovery = True

                    unit_14_state_set(

                        cycle_id,

                        "DIRECT_R1_RECOVERY",

                        True,
                    )

                    execute(

                        "R1",

                        direct=True,
                    )

                elif (
                    references["h2_reached"]
                    or unit_14_state_get(
                        cycle_id,
                        "COMBINED_H1_H2_REQUESTED",
                        False,
                    )
                ):

                    combined_h1_h2 = True

                    execute("H2")

        elif tp1_completed:

            status = "POST_TP1_MONITORING"

    # --------------------------------------------------------
    # H1 COMPLETE: H2 AT +2 ATR OR MORE
    # --------------------------------------------------------

    elif h1_done:

        if references["h2_reached"]:

            execute("H2")

        else:

            status = "H1_MONITORING"

    # --------------------------------------------------------
    # FINAL STAGE ACCOUNTING
    # --------------------------------------------------------

    final_r2 = unit_14_stage_completed(

        cycle_id,

        "R2",
    )

    if final_r2 and not backup_result:

        backup_result = unit_14_execute_backups(

            cycle,

            config,

            mark,
        )

        events.extend(

            backup_result["execution_events"]
        )

        status = backup_result["status"]

    result = {

        "cycle_id": cycle_id,

        "symbol": cycle["symbol"],

        "original_side": original,

        "status": status,

        "stage_results": stage_results,

        "stages_processed": processed,

        "execution_events": events,

        "combined_h1_h2_execution":

            combined_h1_h2,

        "combined_r1_r2_execution":

            combined_r1_r2,

        "direct_r1_recovery":

            direct_recovery,

        "h1_completed":

            unit_14_stage_completed(

                cycle_id,

                "H1",
            ),

        "h2_completed":

            unit_14_stage_completed(

                cycle_id,

                "H2",
            ),

        "r1_completed":

            unit_14_stage_completed(

                cycle_id,

                "R1",
            ),

        "r2_completed": final_r2,

        "atr_references": {

            key: (

                unit_14_amount(value)

                if isinstance(value, Decimal)

                else value
            )

            for key, value in references.items()
        },

        "exchange_write": any(

            event.get("exchange_write", False)

            for event in events
        ),
    }

    for key, value in backup_result.items():

        if key not in (

            "execution_events",

            "exchange_write",

            "status",
        ):

            result[key] = value

    print(

        "UNIT 14 STAGES PROCESSED =",

        processed,

        flush=True,
    )

    print(

        "UNIT 14 FINAL STAGE STATUS =",

        status,

        flush=True,
    )

    print(

        "UNIT 14 COMBINED H1 H2 =",

        combined_h1_h2,

        flush=True,
    )

    print(

        "UNIT 14 COMBINED R1 R2 =",

        combined_r1_r2,

        flush=True,
    )

    print(

        "UNIT 14 DIRECT R1 RECOVERY =",

        direct_recovery,

        flush=True,
    )

    return result


# ============================================================
# 14.85 NONBLOCKING EXECUTION DIAGNOSTICS
# ============================================================

def unit_14_stage_diagnostics():

    D = unit_14_v3_D

    checks = {}

    try:

        quantities = unit_14_symmetrical_quantities(
            D("13"),
            D("0.5"),
        )

        assert quantities["h1_quantity"] == D("6.5")
        assert quantities["h2_quantity"] == D("6.5")

        checks["FRACTIONAL_SYMMETRY"] = "PASS"

    except Exception as exc:

        checks["FRACTIONAL_SYMMETRY"] = str(exc)

    try:

        references = unit_14_atr_references(
            "SHORT",
            D("100"),
            D("104"),
            D("102"),
            D("1"),
        )

        assert references["adverse_atr"] == D("2")
        assert references["recovery_atr"] == D("-2")

        thresholds = unit_14_atr_thresholds()

        assert references["h1_reached"] == (
            references["adverse_atr"]
            >= thresholds["h1"]
        )

        assert references["h2_reached"] == (
            references["adverse_atr"]
            >= thresholds["h2"]
        )

        assert references["r1_reached"] == (
            references["recovery_atr"]
            <= thresholds["r1"]
        )

        assert references["r2_reached"] == (
            references["recovery_atr"]
            <= thresholds["r2"]
        )

        checks["SHORT_SIGNED_ATR"] = "PASS"

    except Exception as exc:

        checks["SHORT_SIGNED_ATR"] = str(exc)

    try:

        references = unit_14_atr_references(
            "LONG",
            D("100"),
            D("96"),
            D("98"),
            D("1"),
        )

        assert references["adverse_atr"] == D("2")
        assert references["recovery_atr"] == D("-2")

        thresholds = unit_14_atr_thresholds()

        assert references["h1_reached"] == (
            references["adverse_atr"]
            >= thresholds["h1"]
        )

        assert references["h2_reached"] == (
            references["adverse_atr"]
            >= thresholds["h2"]
        )

        assert references["r1_reached"] == (
            references["recovery_atr"]
            <= thresholds["r1"]
        )

        assert references["r2_reached"] == (
            references["recovery_atr"]
            <= thresholds["r2"]
        )

        checks["LONG_SIGNED_ATR"] = "PASS"

    except Exception as exc:

        checks["LONG_SIGNED_ATR"] = str(exc)

    try:

        funding = unit_14_affordable_quantity(
            D("2"),
            D("6"),
            D("5"),
            D("5"),
            D("1"),
        )

        assert funding["executable"] == D("2")
        assert funding["remaining"] == D("4")

        checks["PROGRESSIVE_FUNDING"] = "PASS"

    except Exception as exc:

        checks["PROGRESSIVE_FUNDING"] = str(exc)

    for name, result in checks.items():

        print(
            "UNIT 14 TEST:",
            name,
            "=",
            result,
            flush=True,
        )

    return checks

# ============================================================
# END COMPLETE UNIT 14 V6
# PART 3 OF 4
#
# NEXT:
# INDEPENDENT BREAK EVEN
# INDEPENDENT TP3 EXECUTION
# EXISTING AND NEW POSITION ORCHESTRATION
# UNIT 15 HANDOVER
# ============================================================



# ============================================================
# COMPLETE UNIT 14 V6 RECONSTRUCTION
# PART 4 OF 4
# INDEPENDENT BE AND TP3 EXECUTION
# POSITION MANAGEMENT ORCHESTRATION
# UNIT 15 HANDOVER
# ZERO INDENTATION
# ============================================================


# ============================================================
# 14.86 CONFIRMED TP HANDOVER
# ============================================================

def unit_14_v4_tp_handover(unit_13_result):

    D = unit_14_v3_D

    tp1_filled = D(
        unit_13_result.get(
            "tp1_verified_filled_quantity",
            "0",
        )
    )

    tp2_filled = D(
        unit_13_result.get(
            "tp2_verified_filled_quantity",
            "0",
        )
    )

    tp1_completed = bool(
        unit_13_result.get("tp1_completed")
    )

    tp2_completed = bool(
        unit_13_result.get("tp2_completed")
    )

    return {

        "tp1_completed": tp1_completed,

        "tp2_completed": tp2_completed,

        "tp3_armed": (
            tp1_completed
            and tp2_completed
        ),

        "tp1_confirmed_filled":
            unit_14_amount(tp1_filled),

        "tp2_confirmed_filled":
            unit_14_amount(tp2_filled),
    }


# ============================================================
# 14.87 DYNAMIC ATR BREAK-EVEN
#
# INDEPENDENT BE DATABASE
# ORIGINAL BASELINE FORMULA PRESERVED
# ============================================================

def unit_14_atr_breakeven(
    symbol,
    position,
    mark,
    strategy,
):

    D = unit_14_v3_D

    details = unit_14_position_details(
        position
    )

    cycle_id = details["cycle_id"]

    side = details["side"]

    entry = details["entry"]

    mark = D(mark)

    atr = unit_14_current_atr()

    fee = D(
        strategy.get(
            "futures_taker_fee_percent",
            "0.08",
        )
    ) / D(100)

    if side == "LONG":

        breakeven = (
            entry * (1 + fee)
            / (1 - fee)
        )

    else:

        breakeven = (
            entry * (1 - fee)
            / (1 + fee)
        )

    previous = unit_14_profit_state_get(

        cycle_id,

        "ATR_BE",

        {},

        action="BE-C",
    )

    best = D(
        previous.get(
            "best_mark",
            mark,
        )
    )

    previous_stop = D(
        previous.get(
            "stop_price",
            breakeven,
        )
    )

    if side == "LONG":

        best = max(best, mark)

        stop = max(

            previous_stop,

            breakeven,

            best - atr,
        )

        reached = mark <= stop

    else:

        best = min(best, mark)

        stop = min(

            previous_stop,

            breakeven,

            best + atr,
        )

        reached = mark >= stop

    unit_14_profit_state_set(

        cycle_id,

        "ATR_BE",

        {

            "best_mark":
                unit_14_amount(best),

            "stop_price":
                unit_14_amount(stop),
        },

        action="BE-C",
    )

    print(

        "UNIT 14 BREAKEVEN ENTRY =",

        entry,

        flush=True,
    )

    print(

        "UNIT 14 FEE ADJUSTED BE =",

        breakeven,

        flush=True,
    )

    print(

        "UNIT 14 BREAKEVEN STOP =",

        stop,

        flush=True,
    )

    print(

        "UNIT 14 BREAKEVEN TRIGGERED =",

        reached,

        flush=True,
    )

    return {

        "trade_key": cycle_id,

        "breakeven_price":
            unit_14_amount(breakeven),

        "best_mark":
            unit_14_amount(best),

        "stop_price":
            unit_14_amount(stop),

        "atr":
            unit_14_amount(atr),

        "triggered": reached,
    }


# ============================================================
# 14.88 INDEPENDENT TP3 DYNAMIC TRAILING
#
# ORIGINAL TRAILING FORMULA PRESERVED
# INDEPENDENT TP3 DATABASE
# ============================================================

def unit_14_tp3_persistent_state(
    cycle_id,
    side,
    mark,
    atr,
    trail_ref,
    trail_min,
    trail_max,
):

    D = unit_14_v3_D

    mark = D(mark)

    atr = D(atr)

    trail_ref = D(trail_ref)

    trail_min = D(trail_min)

    trail_max = D(trail_max)

    atr_percent = (
        atr / mark
    ) * D(100)

    dynamic_percent = min(

        trail_max,

        max(

            trail_min,

            trail_ref,

            atr_percent,
        ),
    )

    fraction = (
        dynamic_percent / D(100)
    )

    previous = unit_14_profit_state_get(

        cycle_id,

        "TP3_TRAILING",

        {},

        action="TP3-C",
    )

    best = D(
        previous.get(
            "best_mark",
            mark,
        )
    )

    if side == "LONG":

        best = max(best, mark)

        calculated_stop = (
            best * (1 - fraction)
        )

        stop = max(

            calculated_stop,

            D(
                previous.get(
                    "stop_price",
                    calculated_stop,
                )
            ),
        )

        reached = mark <= stop

    else:

        best = min(best, mark)

        calculated_stop = (
            best * (1 + fraction)
        )

        stop = min(

            calculated_stop,

            D(
                previous.get(
                    "stop_price",
                    calculated_stop,
                )
            ),
        )

        reached = mark >= stop

    unit_14_profit_state_set(

        cycle_id,

        "TP3_TRAILING",

        {

            "best_mark":
                unit_14_amount(best),

            "stop_price":
                unit_14_amount(stop),

            "trailing_percent":
                unit_14_amount(
                    dynamic_percent
                ),
        },

        action="TP3-C",
    )

    print(

        "UNIT 14 TP3 BEST MARK =",

        best,

        flush=True,
    )

    print(

        "UNIT 14 TP3 STOP PRICE =",

        stop,

        flush=True,
    )

    print(

        "UNIT 14 TP3 TRAILING PERCENT =",

        dynamic_percent,

        flush=True,
    )

    print(

        "UNIT 14 TP3 TRIGGER REACHED =",

        reached,

        flush=True,
    )

    return {

        "tp3_armed": True,

        "tp3_best_mark":
            unit_14_amount(best),

        "tp3_stop_price":
            unit_14_amount(stop),

        "tp3_trailing_percent":
            unit_14_amount(
                dynamic_percent
            ),

        "tp3_trigger_reached":
            reached,

        "tp3_trailing_dynamic": True,
    }


# ============================================================
# 14.89 PROFIT CLOSE ACTIVATION
#
# ACTIVATION PERSISTS UNTIL EXECUTION
# NO FRESH PRICE CROSSING REQUIRED
# ============================================================

def unit_14_profit_activate(
    cycle_id,
    action,
):

    return unit_14_profit_state_set(

        cycle_id,

        "CLOSE_ACTIVATED",

        True,

        action=action,
    )


def unit_14_profit_activated(
    cycle_id,
    action,
):

    return bool(

        unit_14_profit_state_get(

            cycle_id,

            "CLOSE_ACTIVATED",

            False,

            action=action,
        )
    )


# ============================================================
# 14.90 PROFIT EXECUTION TARGET
#
# ACTUAL REMAINING EXCHANGE POSITION
# NOT ORIGINAL POSITION SIZE
# ============================================================

def unit_14_profit_close_target(
    cycle_id,
    action,
    side,
):

    confirmed = unit_14_action_filled(

        cycle_id,

        action,
    )

    remaining = (
        unit_14_current_side_quantity(
            side
        )
    )

    target = confirmed + remaining

    return unit_14_update_stage_target(

        cycle_id,

        action,

        target,
    )


# ============================================================
# 14.91 INDEPENDENT REMAINING POSITION CLOSE
#
# NO OPENING BALANCE CHECK
# NO BOT_MODE CHECK
# NO H1-R2 COMPLETION REQUIREMENT
# NO BACKUP COMPLETION REQUIREMENT
# ============================================================

def unit_14_execute_remaining_close(
    cycle_id,
    position,
    action,
    quantity_step,
    minimum_quantity,
):

    D = unit_14_v3_D

    symbol = str(
        position["symbol"]
    ).upper()

    side = str(
        position["side"]
    ).upper()

    current = unit_14_v3_position(side)

    if current is None:

        return {

            "action": action,

            "status": "POSITION_FLAT",

            "confirmed": False,

            "position_flat": True,

            "execution_attempted": False,

            "attempted": False,

            "exchange_write": False,

            "order_id": None,
        }

    target = unit_14_profit_close_target(

        cycle_id,

        action,

        side,
    )

    execution = (
        unit_14_execute_progressive_close(

            cycle_id,

            action,

            symbol,

            side,

            target,

            quantity_step,

            minimum_quantity,
        )
    )

    current = unit_14_v3_position(side)

    flat = current is None

    confirmed = D(

        execution.get(

            "confirmed_filled",

            "0",
        )
    )

    actual_fill = D(

        execution.get(

            "attempt_confirmed_filled",

            "0",
        )
    )

    execution.update({

        "action": action,

        "symbol": symbol,

        "position_side": side,

        "position_flat": flat,

        "confirmed": (

            flat and confirmed > 0
        ),

        "execution_attempted":

            execution.get(
                "attempted",
                False,
            ),

        "order_id":

            execution.get(
                "exchange_order_id"
            ),

        "confirmed_quantity":

            unit_14_amount(actual_fill),
    })

    if flat:

        execution["status"] = (

            action + "_CONFIRMED"

            if confirmed > 0

            else "POSITION_FLAT"
        )

        unit_14_profit_state_set(

            cycle_id,

            "CLOSE_ACTIVATED",

            False,

            action=action,
        )

    print(

        "UNIT 14 PROFIT CLOSE ACTION =",

        action,

        "CONFIRMED =", confirmed,

        "POSITION FLAT =", flat,

        flush=True,
    )

    return execution


# ============================================================
# 14.92 DIRECT BREAK-EVEN EXECUTOR
# ============================================================

def unit_14_execute_breakeven(
    cycle_id,
    position,
    quantity_step,
    minimum_quantity,
):

    return unit_14_execute_remaining_close(

        cycle_id,

        position,

        "BE-C",

        quantity_step,

        minimum_quantity,
    )


# ============================================================
# 14.93 DIRECT TP3 EXECUTOR
# ============================================================

def unit_14_execute_tp3(
    cycle_id,
    position,
    quantity_step,
    minimum_quantity,
):

    return unit_14_execute_remaining_close(

        cycle_id,

        position,

        "TP3-C",

        quantity_step,

        minimum_quantity,
    )


# ============================================================
# 14.94 INDEPENDENT PROFIT MANAGEMENT
#
# TP3 AFTER TP2
# ATR BREAK-EVEN AFTER TP1
#
# HEDGE STAGE STATUS IS NOT CONSULTED
# ============================================================

def unit_14_post_tp_management(
    config,
    cycle_id,
    position,
    tp,
    mark,
):

    strategy = config.get(
        "strategy",
        {},
    )

    precision = (
        unit_14_contract_details(config)
    )

    handover = unit_14_v4_tp_handover(tp)

    symbol = str(
        position["symbol"]
    ).upper()

    side = str(
        position["side"]
    ).upper()

    events = []

    result = {

        "cycle_id": cycle_id,

        "symbol": symbol,

        "position_side": side,

        "status": "PROFIT_MONITORING",

        "tp1_completed":
            handover["tp1_completed"],

        "tp2_completed":
            handover["tp2_completed"],

        "tp3_armed":
            handover["tp3_armed"],

        "breakeven_armed": False,

        "breakeven_execution_attempted":
            False,

        "breakeven_execution_completed":
            False,

        "tp3_execution_attempted":
            False,

        "tp3_execution_completed":
            False,

        "execution_events": events,

        "exchange_write": False,
    }

    # --------------------------------------------------------
    # CONTINUE ALREADY ACTIVATED PROFIT CLOSE
    # --------------------------------------------------------

    be_active = unit_14_profit_activated(

        cycle_id,

        "BE-C",
    )

    tp3_active = unit_14_profit_activated(

        cycle_id,

        "TP3-C",
    )

    action = None

    if be_active:

        action = "BE-C"

    elif tp3_active:

        action = "TP3-C"

    # --------------------------------------------------------
    # TP3 TRAILING AFTER TP2
    # --------------------------------------------------------

    elif handover["tp3_armed"]:

        trailing = (
            unit_14_tp3_persistent_state(

                cycle_id,

                side,

                mark,

                unit_14_current_atr(),

                strategy.get(
                    "tp3_trailing_reference_percent",
                    "0.20",
                ),

                strategy.get(
                    "tp3_trailing_min_percent",
                    "0.10",
                ),

                strategy.get(
                    "tp3_trailing_max_percent",
                    "0.40",
                ),
            )
        )

        result.update(trailing)

        result["status"] = (
            "TP3_TRAILING_MONITORING"
        )

        if trailing["tp3_trigger_reached"]:

            action = "TP3-C"

    # --------------------------------------------------------
    # DYNAMIC BREAK-EVEN AFTER TP1
    # --------------------------------------------------------

    elif handover["tp1_completed"]:

        protection = unit_14_atr_breakeven(

            symbol,

            position,

            mark,

            strategy,
        )

        result.update({

            "status":
                "ATR_BREAKEVEN_MONITORING",

            "breakeven_armed": True,

            "breakeven": protection,
        })

        if protection["triggered"]:

            action = "BE-C"

    # --------------------------------------------------------
    # DIRECT PROFIT EXECUTION
    # --------------------------------------------------------

    if action is not None:

        unit_14_profit_activate(

            cycle_id,

            action,
        )

        execution = (
            unit_14_execute_remaining_close(

                cycle_id,

                position,

                action,

                precision["step"],

                precision["minimum"],
            )
        )

        unit_14_collect_event(

            events,

            execution,
        )

        result["status"] = execution["status"]

        result["exchange_write"] = (
            execution.get(
                "exchange_write",
                False,
            )
        )

        if action == "BE-C":

            result.update({

                "breakeven_execution":
                    execution,

                "breakeven_execution_attempted":

                    execution.get(
                        "attempted",
                        False,
                    ),

                "breakeven_execution_completed":

                    execution.get(
                        "confirmed",
                        False,
                    ),

                "breakeven_order_id":

                    execution.get("order_id"),
            })

        else:

            result.update({

                "tp3_execution":
                    execution,

                "tp3_execution_attempted":

                    execution.get(
                        "attempted",
                        False,
                    ),

                "tp3_execution_completed":

                    execution.get(
                        "confirmed",
                        False,
                    ),

                "tp3_order_id":

                    execution.get("order_id"),
            })

    return result


# ============================================================
# 14.95 CURRENT POSITION TP HANDOVER
#
# MATCH CURRENT POSITION IDENTITY
# NOT ONLY LONG OR SHORT LABEL
# ============================================================

def unit_14_current_tp_result(
    unit_13_result,
    position,
):

    cycle_id = unit_14_v3_trade_key(
        position
    )

    side = str(
        position["side"]
    ).upper()

    symbol = str(
        position["symbol"]
    ).upper()

    candidates = list(

        unit_13_result.get(

            "position_results",

            [],
        )
    )

    candidates.append(
        unit_13_result
    )

    for result in candidates:

        if str(

            result.get("position_side")

            or ""

        ).upper() != side:

            continue

        result_symbol = str(

            result.get("symbol")

            or symbol

        ).upper()

        if result_symbol != symbol:

            continue

        if result.get("cycle_id") == cycle_id:

            return result

    return {}


# ============================================================
# 14.96 MANAGE ALL CURRENT PROFIT POSITIONS
#
# LONG AND SHORT INDEPENDENTLY
# INCLUDING HEDGE-GENERATED POSITIONS
# ============================================================

def unit_14_manage_profit_positions(
    config,
    unit_13_result,
    mark,
):

    results = []

    positions = unit_14_v3_positions()

    for side in ("LONG", "SHORT"):

        position = positions.get(side)

        if position is None:

            continue

        try:

            cycle_id = (
                unit_14_v3_trade_key(position)
            )

            tp = unit_14_current_tp_result(

                unit_13_result,

                position,
            )

            result = (
                unit_14_post_tp_management(

                    config,

                    cycle_id,

                    position,

                    tp,

                    mark,
                )
            )

            results.append(result)

        except Exception as exc:

            results.append({

                "position_side": side,

                "status":
                    "PROFIT_EXECUTION_ERROR",

                "error": str(exc),

                "execution_events": [],

                "exchange_write": False,
            })

            print(

                "UNIT 14 PROFIT ERROR",

                "SIDE =", side,

                "ERROR =", str(exc),

                flush=True,
            )

    return results


# ============================================================
# 14.97 POSITION CYCLE ASSOCIATION
#
# AVOID CREATING ANOTHER CONVERSION CYCLE
# FOR THE SAME EXCHANGE POSITION
#
# DOES NOT RESTRICT INDEPENDENT TP EXECUTION
# ============================================================

def unit_14_associated_cycles(cycles):

    associated = set()

    for cycle in cycles:

        cycle_id = cycle["cycle_id"]

        associated.add(cycle_id)

        associated.update(

            unit_14_state_get(

                cycle_id,

                "ASSOCIATED_POSITION_CYCLES",

                [],
            )
        )

    return associated


# ============================================================
# 14.98 DISCOVER NEW AND EXISTING POSITIONS
# ============================================================

def unit_14_discover_cycles(
    config,
    positions,
    mark,
    atr,
):

    _, symbol = unit_14_active_symbols()

    cycles = unit_14_active_cycles(symbol)

    associated = (
        unit_14_associated_cycles(cycles)
    )

    for position in positions.values():

        position_cycle = (
            unit_14_v3_trade_key(position)
        )

        if position_cycle in associated:

            continue

        cycle = (
            unit_14_initialize_position_cycle(

                config,

                position,

                mark,

                atr,
            )
        )

        cycles.append(cycle)

        associated.add(position_cycle)

    return cycles


# ============================================================
# 14.99 CLOSE COMPLETED FLAT CYCLES
#
# NO STALE RECORD MAY KEEP A FLAT
# ACCOUNT POSITION ACTIVE
# ============================================================

def unit_14_finalize_flat_cycles(symbol):

    results = []

    if unit_14_v3_positions():

        return results

    for cycle in unit_14_active_cycles(symbol):

        cycle_id = cycle["cycle_id"]

        unit_14_set_cycle_stage(

            cycle_id,

            "EXCHANGE_FLAT",

            "CLOSED",
        )

        results.append({

            "cycle_id": cycle_id,

            "status": "CYCLE_TERMINATED",

            "terminated": True,
        })

    return results


# ============================================================
# 14.100 ACCOUNT FOR PROFIT CLOSURES
#
# BE AND TP3 ARE NOT HEDGE OR RECOVERY FILLS
# ============================================================

def unit_14_sync_profit_events(
    cycle,
    profit_results,
):

    cycle_id = cycle["cycle_id"]

    associated = set(

        unit_14_state_get(

            cycle_id,

            "ASSOCIATED_POSITION_CYCLES",

            [cycle_id],
        )
    )

    associated.add(cycle_id)

    for result in profit_results:

        profit_cycle = result.get(
            "cycle_id"
        )

        if profit_cycle not in associated:

            continue

        for event in result.get(

            "execution_events",

            [],
        ):

            if Decimal(

                event.get(

                    "attempt_confirmed_filled",

                    "0",
                )

            ) <= 0:

                continue

            unit_14_record_external_transaction(

                cycle_id,

                {

                    "symbol":
                        event.get("symbol"),

                    "position_side":
                        event.get("position_side"),

                    "action":
                        event.get("action"),

                    "exchange_order_id":
                        event.get("exchange_order_id"),

                    "confirmed_filled":

                        event.get(
                            "attempt_confirmed_filled"
                        ),
                },
            )


# ============================================================
# 14.101 INDEPENDENT CONVERSION MANAGEMENT
# ============================================================

def unit_14_manage_conversion_cycles(
    config,
    unit_13_result,
    profit_results,
    mark,
    atr,
):

    results = []

    positions = unit_14_v3_positions()

    if not positions:

        return results

    cycles = unit_14_discover_cycles(

        config,

        positions,

        mark,

        atr,
    )

    for cycle in cycles:

        cycle_id = cycle["cycle_id"]

        try:

            unit_14_sync_profit_events(

                cycle,

                profit_results,
            )

            current_positions = (
                unit_14_v3_positions()
            )

            if not current_positions:

                unit_14_set_cycle_stage(

                    cycle_id,

                    "EXCHANGE_FLAT",

                    "CLOSED",
                )

                continue

            result = unit_14_stage_dispatch(

                cycle,

                config,

                unit_13_result,

                mark,

                atr,
            )

            results.append(result)

        except Exception as exc:

            results.append({

                "cycle_id": cycle_id,

                "original_side":
                    cycle["original_side"],

                "status":
                    "CONVERSION_EXECUTION_ERROR",

                "error": str(exc),

                "execution_events": [],

                "exchange_write": False,
            })

            print(

                "UNIT 14 CONVERSION ERROR",

                "CYCLE =", cycle_id,

                "ERROR =", str(exc),

                flush=True,
            )

    return results


# ============================================================
# 14.102 NORMALIZE EXECUTION EVENTS
# UNIT 15 REPORTING HANDOVER
# ============================================================

def unit_14_normalize_event(event):

    D = unit_14_v3_D

    result = dict(event)

    actual_fill = D(

        event.get(

            "attempt_confirmed_filled",

            event.get(
                "confirmed_quantity",
                "0",
            ),
        )

        or 0
    )

    order_id = (

        event.get("exchange_order_id")

        or event.get("order_id")
    )

    result.update({

        "order_id": order_id,

        "exchange_order_id": order_id,

        "confirmed_quantity":

            unit_14_amount(actual_fill),

        "filled_quantity":

            unit_14_amount(actual_fill),

        "confirmed":

            actual_fill > 0,

        "execution_attempted":

            bool(
                event.get("attempted")
            ),

        "execution_completed":

            bool(
                event.get("complete")
            ),

        "demo_order_executed":

            actual_fill > 0,

        "notification_status": (

            "CONFIRMED"

            if actual_fill > 0

            else event.get(

                "submission_status",

                event.get("status"),
            )
        ),
    })

    return result


# ============================================================
# 14.103 COLLECT ALL EXECUTION EVENTS
#
# H1-C / H1-H
# H2-C / H2-H
# R1-C / R1-O
# R2-C / R2-O
# B1-B5
# BE-C / TP3-C
# ============================================================

def unit_14_collect_execution_events(
    profit_results,
    conversion_results,
):

    events = []

    for result in (

        profit_results

        + conversion_results
    ):

        for event in result.get(

            "execution_events",

            [],
        ):

            events.append(

                unit_14_normalize_event(
                    event
                )
            )

    return events


# ============================================================
# 14.104 CLASSIFY EXECUTION EVENTS
# ============================================================

def unit_14_event_group(
    events,
    actions,
):

    return [

        event

        for event in events

        if event.get("action") in actions
    ]


# ============================================================
# 14.105 REPORTING OF PREVIOUSLY SUBMITTED
# ORDERS CONFIRMED IN A SUBSEQUENT SCAN
#
# READ ACTUAL DATABASE FILL QUANTITIES
# NO NEW EXCHANGE ORDERS HERE
# ============================================================

def unit_14_confirmed_transaction_records(
    symbol,
):

    records = []

    for table in UNIT14_ORDER_TABLES:

        path = unit_14_table_database(table)

        db = unit_14_open_database(path)

        try:

            unit_14_create_order_table(

                db,

                table,
            )

            rows = db.execute(f"""

                SELECT *

                FROM {table}

                WHERE symbol = ?

                ORDER BY rowid

            """, (

                symbol.upper(),

            )).fetchall()

            for row in rows:

                record = dict(row)

                filled = Decimal(

                    record["confirmed_filled"]
                )

                if filled <= 0:

                    continue

                record.update({

                    "order_id":

                        record[
                            "exchange_order_id"
                        ],

                    "confirmed_quantity":

                        unit_14_amount(filled),

                    "filled_quantity":

                        unit_14_amount(filled),

                    "confirmed": True,

                    "notification_status":
                        "CONFIRMED",
                })

                records.append(record)

        finally:

            db.close()

    return records


# ============================================================
# 14.106 UNIT 14 MAIN EXECUTION FUNCTION
#
# PROFIT AND CONVERSION BRANCHES ARE INDEPENDENT
# ============================================================

def fresh_reconstruction_unit_14(
    config,
    unit_13_result,
):

    result = unit_14_v3_result(
        unit_13_result
    )

    _, symbol = unit_14_active_symbols()

    result["symbol"] = symbol

    result["exchange_environment"] = "DEMO"

    result["read_only"] = False

    result["management_errors"] = []

    # --------------------------------------------------------
    # CURRENT EXCHANGE STATE
    # --------------------------------------------------------

    positions = unit_14_v3_positions()

    result["active_position_exists"] = bool(
        positions
    )

    result["position_exists"] = bool(
        positions
    )

    result["active_position_count"] = len(
        positions
    )

    if not positions:

        result.update({

            "status": "POSITION_FLAT",

            "skip_reason":
                "NO_CURRENT_POSITION",

            "position_flat": True,

            "final_position_flat": True,

            "terminated_cycles":

                unit_14_finalize_flat_cycles(
                    symbol
                ),
        })

        result["confirmed_transactions"] = (
            unit_14_confirmed_transaction_records(
                symbol
            )
        )

        return result

    # --------------------------------------------------------
    # INDEPENDENT PROFIT MANAGEMENT
    # --------------------------------------------------------

    profit_results = []

    try:

        profit_mark = unit_14_v3_mark()

        profit_results = (
            unit_14_manage_profit_positions(

                config,

                unit_13_result,

                profit_mark,
            )
        )

    except Exception as exc:

        result["management_errors"].append({

            "branch": "PROFIT",

            "error": str(exc),
        })

        print(

            "UNIT 14 PROFIT BRANCH ERROR =",

            str(exc),

            flush=True,
        )

    # --------------------------------------------------------
    # REFRESH EXCHANGE STATE AFTER PROFIT EXECUTION
    # --------------------------------------------------------

    conversion_results = []

    try:

        remaining_positions = (
            unit_14_v3_positions()
        )

        if remaining_positions:

            conversion_mark = (
                unit_14_v3_mark()
            )

            atr = unit_14_current_atr()

            conversion_results = (
                unit_14_manage_conversion_cycles(

                    config,

                    unit_13_result,

                    profit_results,

                    conversion_mark,

                    atr,
                )
            )

    except Exception as exc:

        result["management_errors"].append({

            "branch": "CONVERSION",

            "error": str(exc),
        })

        print(

            "UNIT 14 CONVERSION BRANCH ERROR =",

            str(exc),

            flush=True,
        )

    # --------------------------------------------------------
    # COLLECT EXECUTION RESULTS
    # --------------------------------------------------------

    events = (
        unit_14_collect_execution_events(

            profit_results,

            conversion_results,
        )
    )

    result["profit_results"] = (
        profit_results
    )

    result["conversion_results"] = (
        conversion_results
    )

    result["position_results"] = (

        profit_results

        + conversion_results
    )

    result["stage_results"] = [

        stage

        for conversion in conversion_results

        for stage in conversion.get(

            "stage_results",

            [],
        )
    ]

    result["execution_events"] = events

    result["execution_count"] = len(events)

    result["confirmed_execution_count"] = sum(

        1

        for event in events

        if event.get("confirmed")
    )

    result["exchange_write"] = any(

        event.get("exchange_write", False)

        for event in events
    )

    result["demo_order_executed"] = any(

        event.get("confirmed", False)

        for event in events
    )

    # --------------------------------------------------------
    # HEDGE EXECUTION HANDOVER
    # --------------------------------------------------------

    hedge_events = unit_14_event_group(

        events,

        (

            "H1-C",

            "H1-H",

            "H2-C",

            "H2-H",
        ),
    )

    result["hedge_execution_attempted"] = (
        bool(hedge_events)
    )

    result["hedge_execution_completed"] = any(

        event.get("execution_completed")

        for event in hedge_events
    )

    # --------------------------------------------------------
    # RECOVERY EXECUTION HANDOVER
    # --------------------------------------------------------

    recovery_events = unit_14_event_group(

        events,

        (

            "R1-C",

            "R1-O",

            "R2-C",

            "R2-O",
        ),
    )

    result["recovery_execution_attempted"] = (
        bool(recovery_events)
    )

    result["recovery_execution_completed"] = any(

        event.get("execution_completed")

        for event in recovery_events
    )

    # --------------------------------------------------------
    # COMBINED EXECUTION HANDOVER
    # --------------------------------------------------------

    for key in (

        "combined_h1_h2_execution",

        "combined_r1_r2_execution",

        "direct_r1_recovery",
    ):

        result[key] = any(

            conversion.get(key, False)

            for conversion in conversion_results
        )

    # --------------------------------------------------------
    # PROFIT EXECUTION HANDOVER
    # --------------------------------------------------------

    for key in (

        "tp1_completed",

        "tp2_completed",

        "tp3_armed",

        "breakeven_armed",

        "breakeven_execution_attempted",

        "breakeven_execution_completed",

        "tp3_execution_attempted",

        "tp3_execution_completed",
    ):

        result[key] = any(

            profit.get(key, False)

            for profit in profit_results
        )

    # --------------------------------------------------------
    # BACKUP EXECUTION HANDOVER
    # --------------------------------------------------------

    result["backups_filled"] = sum(

        conversion.get(
            "backups_filled",
            0,
        )

        for conversion in conversion_results
    )

    result["backup_execution_attempted"] = any(

        conversion.get(
            "backup_execution_attempted",
            False,
        )

        for conversion in conversion_results
    )

    result["backup_execution_completed"] = any(

        conversion.get(
            "backup_execution_completed",
            False,
        )

        for conversion in conversion_results
    )

    result["backup_trigger_reached"] = any(

        conversion.get(
            "backup_trigger_reached",
            False,
        )

        for conversion in conversion_results
    )

    result["backup_next_stage"] = next(

        (

            conversion.get(
                "backup_next_stage"
            )

            for conversion in conversion_results

            if conversion.get(
                "backup_next_stage"
            )
        ),

        None,
    )

    result["backup_submission_enabled"] = (

        unit_14_backup_configuration(
            config
        )["enabled"]
    )

    # --------------------------------------------------------
    # INDIVIDUAL STAGE COMPLETION
    # --------------------------------------------------------

    for stage in (

        "h1",

        "h2",

        "r1",

        "r2",
    ):

        key = stage + "_completed"

        result[key] = any(

            conversion.get(key, False)

            for conversion in conversion_results
        )

    # --------------------------------------------------------
    # REPORT ALL BRANCH ERRORS
    # --------------------------------------------------------

    for branch_result in (

        profit_results

        + conversion_results
    ):

        if branch_result.get("error"):

            result["management_errors"].append({

                "status":

                    branch_result.get("status"),

                "error":

                    branch_result.get("error"),

                "cycle_id":

                    branch_result.get("cycle_id"),
            })

    # --------------------------------------------------------
    # FINAL ACTUAL EXCHANGE POSITION STATE
    # --------------------------------------------------------

    final_positions = unit_14_v3_positions()

    result["final_position_flat"] = (
        not final_positions
    )

    result["position_flat"] = (
        not final_positions
    )

    result["final_position_count"] = len(
        final_positions
    )

    result["final_position_quantities"] = {

        side: unit_14_amount(

            final_positions.get(

                side,

                {},
            ).get("size", "0")
        )

        for side in ("LONG", "SHORT")
    }

    if not final_positions:

        result["terminated_cycles"] = (

            unit_14_finalize_flat_cycles(
                symbol
            )
        )

    # --------------------------------------------------------
    # PERSISTENT CONFIRMED TRANSACTION HANDOVER
    # --------------------------------------------------------

    result["confirmed_transactions"] = (

        unit_14_confirmed_transaction_records(
            symbol
        )
    )

    # --------------------------------------------------------
    # FINAL STATUS
    # --------------------------------------------------------

    result["profit_statuses"] = [

        profit.get("status")

        for profit in profit_results
    ]

    result["conversion_statuses"] = [

        conversion.get("status")

        for conversion in conversion_results
    ]

    if result["management_errors"]:

        result["status"] = (
            "MANAGEMENT_ERROR"
        )

    elif not final_positions:

        result["status"] = (
            "POSITION_FLAT"
        )

    elif result["tp3_execution_completed"]:

        result["status"] = (
            "TP3_CONFIRMED"
        )

    elif result["breakeven_execution_completed"]:

        result["status"] = (
            "BE_CONFIRMED"
        )

    elif conversion_results:

        result["status"] = (

            conversion_results[-1].get(

                "status",

                "MONITORING",
            )
        )

    elif profit_results:

        result["status"] = (

            profit_results[-1].get(

                "status",

                "MONITORING",
            )
        )

    else:

        result["status"] = "MONITORING"

    result["management_error"] = bool(

        result["management_errors"]
    )

    print(

        "UNIT 14 PROFIT STATUSES =",

        result["profit_statuses"],

        flush=True,
    )

    print(

        "UNIT 14 CONVERSION STATUSES =",

        result["conversion_statuses"],

        flush=True,
    )

    print(

        "UNIT 14 EXECUTION EVENTS =",

        events,

        flush=True,
    )

    print(

        "UNIT 14 FINAL POSITION QUANTITIES =",

        result["final_position_quantities"],

        flush=True,
    )

    print(

        "UNIT 14 FINAL STATUS =",

        result["status"],

        flush=True,
    )

    print(

        "UNIT 14 EXCHANGE WRITE =",

        result["exchange_write"],

        flush=True,
    )

    print(

        "UNIT 14 FINAL POSITION FLAT =",

        result["final_position_flat"],

        flush=True,
    )

    return result


# ============================================================
# 14.107 UNIT 15 COMPATIBLE HYBRID ADAPTER
# ============================================================

def fresh_unit_14_hybrid_adapter(
    config,
    unit_13_result,
):

    try:

        return fresh_reconstruction_unit_14(

            config,

            unit_13_result,
        )

    except Exception as exc:

        result = unit_14_v3_result(
            unit_13_result
        )

        result.update({

            "status":
                "UNIT14_EXECUTION_ERROR",

            "execution_error":
                str(exc),

            "management_error":
                True,

            "skip_reason":
                str(exc),
        })

        print(

            "UNIT 14 EXECUTION ERROR =",

            str(exc),

            flush=True,
        )

        return result


# ============================================================
# 14.108 HTTP ERROR CLASSIFICATION CORRECTION
#
# COMPATIBLE WITH HTTP STATUS ATTRIBUTE
# AND ORIGINAL URLLIB HTTP ERROR
# ============================================================

def unit_14_submission_error_state(exc):

    code = (

        getattr(
            exc,
            "http_status",
            None,
        )

        or getattr(
            exc,
            "code",
            None,
        )
    )

    try:

        code = int(code)

    except (TypeError, ValueError):

        code = None

    if code in (

        400,

        401,

        403,

        404,

        422,

        429,
    ):

        return "REJECTED"

    return "SUBMISSION_UNCERTAIN"


# ============================================================
# 14.109 NONBLOCKING LOCAL DIAGNOSTICS
#
# DIAGNOSTICS REPORT RESULTS
# THEY DO NOT AUTHORIZE OR PREVENT EXECUTION
# ============================================================

def unit_14_validation_v3():

    tests = {}

    try:

        unit_14_initialize_databases()

        tests["FRESH_DATABASES"] = True

    except Exception as exc:

        tests["FRESH_DATABASES"] = False

        print(

            "UNIT 14 DATABASE ERROR =",

            str(exc),

            flush=True,
        )

    try:

        diagnostics = (
            unit_14_stage_diagnostics()
        )

        for name, value in diagnostics.items():

            tests[name] = value == "PASS"

    except Exception as exc:

        tests["STAGE_DIAGNOSTICS"] = False

        print(

            "UNIT 14 DIAGNOSTIC ERROR =",

            str(exc),

            flush=True,
        )

    tests["INDEPENDENT_BE_DATABASE"] = (

        unit_14_table_database(

            unit_14_order_table("BE-C")

        ) == UNIT14_BE_DB_PATH
    )

    tests["INDEPENDENT_TP3_DATABASE"] = (

        unit_14_table_database(

            unit_14_order_table("TP3-C")

        ) == UNIT14_TP3_DB_PATH
    )

    tests["INDEPENDENT_BACKUP_DATABASE"] = (

        unit_14_table_database(

            unit_14_order_table("B1")

        ) == UNIT14_BACKUP_DB_PATH
    )

    for name, passed in tests.items():

        print(

            "UNIT 14 TEST:",

            name,

            "=",

            "PASS" if passed else "FAIL",

            flush=True,
        )

    passed = all(tests.values())

    print(

        "UNIT 14 VALIDATION RESULT =",

        "PASS" if passed else "FAIL",

        flush=True,
    )

    return passed


# ============================================================
# 14.110 ORIGINAL INITIALIZATION INTERFACE
#
# UNIT 13 -> UNIT 14 -> UNIT 15
#
# VALIDATION RESULT IS REPORTED
# NOT USED AS EXECUTION AUTHORIZATION
# ============================================================

FRESH_UNIT_14_VALIDATION_READY = (

    unit_14_validation_v3()
)

FRESH_RECONSTRUCTION_UNIT_14_RESULT = (

    fresh_unit_14_hybrid_adapter(

        FRESH_RECONSTRUCTION_CONFIG,

        FRESH_RECONSTRUCTION_UNIT_13_RESULT,
    )
)

print(

    "FRESH RECONSTRUCTION UNIT 14 V6 READY =",

    FRESH_UNIT_14_VALIDATION_READY,

    flush=True,
)


# ============================================================
# END COMPLETE UNIT 14 V6 RECONSTRUCTION
# END PART 4 OF 4
# UNIT 15 FOLLOWS
# ZERO INDENTATION
# ============================================================



# ============================================================
# UNIT 15 V7 RECONSTRUCTION
# PART 1 OF 3
# CONFIGURATION / SQLITE / SHARED INTERFACES
# ============================================================

import os as _u15_os
import time as _u15_time
import json as _u15_json
import threading as _u15_thread
import urllib.request as _u15_http
import urllib.parse as _u15_url
import urllib.error as _u15_error
import sqlite3 as _u15_sql

from decimal import Decimal as _U15_D
from datetime import datetime as _U15_DT
from datetime import timedelta as _U15_TD
from zoneinfo import ZoneInfo as _U15_Zone
from collections import Counter as _U15_Counter


# ============================================================
# EXISTING RENDER CONFIGURATION
# ============================================================

UNIT15_ENABLED = (
    _u15_os.getenv(
        'UNIT15_ENABLED', 'TRUE'
    ).strip().upper() == 'TRUE'
)

UNIT15_8H_ENABLED = (
    _u15_os.getenv(
        'UNIT15_8H_ENABLED', 'TRUE'
    ).strip().upper() == 'TRUE'
)

UNIT15_ON_DEMAND = (
    _u15_os.getenv(
        'UNIT15_ON_DEMAND_ENABLED', 'TRUE'
    ).strip().upper() == 'TRUE'
)

UNIT15_STARTUP_NOTIFY = (
    _u15_os.getenv(
        'UNIT15_STARTUP_NOTIFY', 'TRUE'
    ).strip().upper() == 'TRUE'
)


# ============================================================
# REPORTING CONSTANTS
# ============================================================

_UNIT15_TZ = _U15_Zone('Africa/Lagos')

_UNIT15_HISTORY = '/capi/v3/sim/order/history'

_UNIT15_BALANCE = '/capi/v3/sim/balance'

_UNIT15_SLOTS = (5, 13, 21)

_UNIT15_CATCHUP_MINUTES = 120

_UNIT15_POLL_SECONDS = 10

_UNIT15_EQUITY_POLL_SECONDS = 300

_UNIT15_LOCK = _u15_thread.Lock()

_UNIT15_WORKER_LOCK = _u15_thread.Lock()

_UNIT15_LAST_EQUITY_POLL = 0

_UNIT15_LAST_REPORT = None

_UNIT15_THREAD = None


# ============================================================
# INDEPENDENT PERSISTENT REPORTING DATABASE
# PRESERVE EXISTING REPORTING HISTORY
# ============================================================

_UNIT15_DB_PATH = '/var/data/unit15_reporting.sqlite3'

_UNIT15_DB_INIT_LOCK = _u15_thread.Lock()

_UNIT15_DB_INITIALIZED = False


# ============================================================
# DECIMAL AND DATA NORMALIZATION
# ============================================================

def unit15_num(value):

    if value is None or value == '':
        return None

    try:
        number = _U15_D(str(value))
        return number if number.is_finite() else None

    except Exception:
        return None


def unit15_value(record, *names):

    for name in names:

        value = record.get(name)

        if value is not None and value != '':
            return value

    return None


def unit15_ms(value):

    try:

        number = int(_U15_D(str(value)))

        if number < 100000000000:
            number *= 1000

        return number if number > 0 else None

    except Exception:
        return None


def unit15_now():

    return _U15_DT.now(_UNIT15_TZ)


def unit15_now_ms():

    return int(_u15_time.time() * 1000)


# ============================================================
# UNIVERSAL ACTIVE SYMBOL INTERFACE
# NO HARDCODED BTC OR NEAR SYMBOL
# ============================================================

def unit15_active_symbols():

    market_symbol, demo_symbol = (
        unit_13_14_active_symbols()
    )

    return (
        str(market_symbol).strip().upper(),
        str(demo_symbol).strip().upper()
    )


def unit15_configuration_check():

    market_symbol, demo_symbol = (
        unit15_active_symbols()
    )

    print(
        'UNIT 15 MARKET SYMBOL =',
        market_symbol,
        flush=True
    )

    print(
        'UNIT 15 DEMO SYMBOL =',
        demo_symbol,
        flush=True
    )

    return bool(market_symbol and demo_symbol)


# ============================================================
# SHARED AUTHENTICATED EXCHANGE READ INTERFACE
# ============================================================

def unit15_get(path, query=''):

    if isinstance(query, str):

        params = _u15_url.parse_qsl(
            query,
            keep_blank_values=True
        )

    else:

        params = query

    return unit_13_v4_signed_request(
        'GET',
        path,
        params or None
    )


# ============================================================
# SQLITE CONNECTION AND ONE-TIME INITIALIZATION
# ============================================================

def unit15_db():

    global _UNIT15_DB_INITIALIZED

    directory = _u15_os.path.dirname(
        _UNIT15_DB_PATH
    )

    if directory:

        _u15_os.makedirs(
            directory,
            exist_ok=True
        )

    db = _u15_sql.connect(
        _UNIT15_DB_PATH,
        timeout=30,
        isolation_level=None
    )

    try:

        db.row_factory = _u15_sql.Row

        db.execute(
            'PRAGMA busy_timeout=30000'
        )

        with _UNIT15_DB_INIT_LOCK:

            if not _UNIT15_DB_INITIALIZED:

                db.execute(
                    'PRAGMA journal_mode=WAL'
                )

                # Persistent runtime state.

                db.execute("""
                    CREATE TABLE IF NOT EXISTS
                    unit15_runtime (
                        state_key TEXT PRIMARY KEY,
                        state_value TEXT,
                        updated_at INTEGER NOT NULL
                    )
                """)

                # Previously encountered symbols.

                db.execute("""
                    CREATE TABLE IF NOT EXISTS
                    unit15_symbols (
                        demo_symbol TEXT PRIMARY KEY,
                        market_symbol TEXT,
                        first_seen INTEGER NOT NULL,
                        last_seen INTEGER NOT NULL
                    )
                """)

                # Historical account equity.

                db.execute("""
                    CREATE TABLE IF NOT EXISTS
                    unit15_equity (
                        time_ms INTEGER PRIMARY KEY,
                        equity TEXT NOT NULL,
                        field TEXT NOT NULL
                    )
                """)

                # Automatic and on-demand reports.

                db.execute("""
                    CREATE TABLE IF NOT EXISTS
                    unit15_report_delivery (
                        report_key TEXT PRIMARY KEY,
                        report_hours INTEGER NOT NULL,
                        notification TEXT NOT NULL,
                        window_end INTEGER NOT NULL,
                        state TEXT NOT NULL,
                        attempts INTEGER NOT NULL DEFAULT 0,
                        message_id TEXT,
                        last_error TEXT,
                        created_at INTEGER NOT NULL,
                        updated_at INTEGER NOT NULL
                    )
                """)

                # Telegram command history.

                db.execute("""
                    CREATE TABLE IF NOT EXISTS
                    unit15_commands (
                        update_id INTEGER PRIMARY KEY,
                        command TEXT NOT NULL,
                        report_hours INTEGER NOT NULL,
                        state TEXT NOT NULL,
                        received_at INTEGER NOT NULL,
                        updated_at INTEGER NOT NULL
                    )
                """)

                # Persistent notification queue.

                db.execute("""
                    CREATE TABLE IF NOT EXISTS
                    unit15_notifications (
                        notification_id TEXT PRIMARY KEY,
                        message TEXT NOT NULL,
                        state TEXT NOT NULL,
                        attempts INTEGER NOT NULL DEFAULT 0,
                        message_id TEXT,
                        created_at INTEGER NOT NULL,
                        updated_at INTEGER NOT NULL
                    )
                """)

                _UNIT15_DB_INITIALIZED = True

        return db

    except Exception:

        db.close()

        raise


# ============================================================
# PERSISTENT RUNTIME STATE
# ============================================================

def unit15_state_get(key, default=None):

    db = unit15_db()

    try:

        row = db.execute("""
            SELECT state_value
            FROM unit15_runtime
            WHERE state_key = ?
        """, (key,)).fetchone()

        if row is None:
            return default

        return _u15_json.loads(
            row['state_value']
        )

    finally:

        db.close()


def unit15_state_set(key, value):

    db = unit15_db()

    try:

        db.execute("""
            INSERT INTO unit15_runtime (
                state_key,
                state_value,
                updated_at
            )
            VALUES (?, ?, ?)

            ON CONFLICT(state_key)
            DO UPDATE SET
                state_value = excluded.state_value,
                updated_at = excluded.updated_at
        """, (
            key,
            _u15_json.dumps(
                value,
                default=str
            ),
            unit15_now_ms()
        ))

    finally:

        db.close()

    return value


# ============================================================
# PERSISTENT MULTI-SYMBOL REGISTRATION
# ============================================================

def unit15_register_symbol():

    market, demo = unit15_active_symbols()

    if not demo:
        return None

    now = unit15_now_ms()

    db = unit15_db()

    try:

        db.execute("""
            INSERT INTO unit15_symbols (
                demo_symbol,
                market_symbol,
                first_seen,
                last_seen
            )
            VALUES (?, ?, ?, ?)

            ON CONFLICT(demo_symbol)
            DO UPDATE SET
                market_symbol = excluded.market_symbol,
                last_seen = excluded.last_seen
        """, (
            demo,
            market,
            now,
            now
        ))

    finally:

        db.close()

    return demo


def unit15_registered_symbols():

    unit15_register_symbol()

    db = unit15_db()

    try:

        rows = db.execute("""
            SELECT demo_symbol
            FROM unit15_symbols
            ORDER BY first_seen
        """).fetchall()

        return [
            row['demo_symbol']
            for row in rows
        ]

    finally:

        db.close()


# ============================================================
# END UNIT 15 V7
# END PART 1 OF 3
#
# NEXT:
# EXCHANGE ORDER HISTORY
# EQUITY SNAPSHOTS
# LONG AND SHORT ACCOUNTING
# PROFIT AND LOSS REPORT GENERATION
# ============================================================


# ============================================================
# UNIT 15 V7 RECONSTRUCTION
# PART 2 OF 3
# HISTORY / EQUITY / PERFORMANCE REPORTING
# ============================================================


def unit15_history(demo_symbol=None):
    if demo_symbol is None:
        _, demo_symbol = unit15_active_symbols()

    demo_symbol = str(demo_symbol).strip().upper()
    orders = {}
    complete = False
    previous_page = None

    for page in range(20):
        query = _u15_url.urlencode({
            'symbol': demo_symbol,
            'limit': 1000,
            'page': page
        })

        batch = unit15_get(_UNIT15_HISTORY, query)

        if not isinstance(batch, list):
            raise RuntimeError(
                'UNIT 15 HISTORY RESPONSE INVALID'
            )

        page_ids = []

        for order in batch:
            if not isinstance(order, dict):
                continue

            oid = unit15_value(
                order, 'orderId', 'id', 'clientOrderId'
            )

            if oid is None:
                continue

            oid = str(oid)

            symbol = str(
                order.get('symbol') or demo_symbol
            ).upper()

            if symbol != demo_symbol:
                continue

            key = (symbol, oid)
            page_ids.append(key)

            record = dict(order)
            record['symbol'] = symbol

            old = orders.get(key)

            if old is None:
                orders[key] = record
                continue

            old_qty = unit15_num(unit15_value(
                old, 'executedQty', 'filledQty', 'filledSize'
            )) or _U15_D(0)

            new_qty = unit15_num(unit15_value(
                record, 'executedQty', 'filledQty', 'filledSize'
            )) or _U15_D(0)

            old_time = unit15_ms(unit15_value(
                old, 'updateTime', 'updatedAt', 'createdTime'
            )) or 0

            new_time = unit15_ms(unit15_value(
                record, 'updateTime', 'updatedAt', 'createdTime'
            )) or 0

            if (new_qty, new_time) >= (old_qty, old_time):
                orders[key] = record

        signature = tuple(sorted(page_ids))

        if len(batch) < 1000:
            complete = True
            break

        if signature == previous_page:
            print(
                'UNIT 15 REPEATED HISTORY PAGE =',
                page, flush=True
            )
            break

        previous_page = signature

    print('UNIT 15 HISTORY SYMBOL =', demo_symbol, flush=True)
    print('UNIT 15 HISTORY RECORDS =', len(orders), flush=True)
    print('UNIT 15 HISTORY COMPLETE =', complete, flush=True)

    return list(orders.values()), complete


# ============================================================
# MULTI-SYMBOL ORDER HISTORY
# ============================================================

def unit15_all_history():
    combined = []
    complete = True
    failures = {}

    symbols = unit15_registered_symbols()

    for symbol in symbols:
        try:
            orders, verified = unit15_history(symbol)

            combined.extend(orders)

            if not verified:
                complete = False

        except Exception as exc:
            complete = False
            failures[symbol] = str(exc)

            print(
                'UNIT 15 SYMBOL HISTORY ERROR =',
                symbol, type(exc).__name__,
                flush=True
            )

    return {
        'orders': combined,
        'complete': complete,
        'symbols': symbols,
        'failures': failures
    }


# ============================================================
# PERSISTENT EQUITY SNAPSHOTS
# ============================================================

def unit15_save_equity(equity, field, time_ms=None):
    if time_ms is None:
        time_ms = unit15_now_ms()

    equity = unit15_num(equity)

    if equity is None or equity < 0:
        raise ValueError('UNIT 15 INVALID EQUITY')

    db = unit15_db()

    try:
        db.execute("""
            INSERT OR REPLACE INTO unit15_equity (
                time_ms, equity, field
            )
            VALUES (?, ?, ?)
        """, (
            int(time_ms), str(equity), str(field)
        ))

    finally:
        db.close()

    return {
        'time_ms': int(time_ms),
        'equity': equity,
        'field': str(field)
    }


def unit15_equity_boundary(boundary_ms, tolerance_ms=360000):
    db = unit15_db()

    try:
        row = db.execute("""
            SELECT time_ms, equity, field
            FROM unit15_equity
            WHERE time_ms BETWEEN ? AND ?
            ORDER BY ABS(time_ms - ?)
            LIMIT 1
        """, (
            boundary_ms - tolerance_ms,
            boundary_ms + tolerance_ms,
            boundary_ms
        )).fetchone()

        if row is None:
            return None

        return {
            'time_ms': row['time_ms'],
            'equity': _U15_D(row['equity']),
            'field': row['field']
        }

    finally:
        db.close()


# ============================================================
# PERSISTENT REPORT DELIVERY RECORDS
# ============================================================

def unit15_register_report(
    report_key, hours, notification, window_end
):
    now = unit15_now_ms()
    db = unit15_db()

    try:
        db.execute("""
            INSERT OR IGNORE INTO unit15_report_delivery (
                report_key,
                report_hours,
                notification,
                window_end,
                state,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, 'PENDING', ?, ?)
        """, (
            report_key,
            int(hours),
            notification,
            int(window_end),
            now,
            now
        ))

    finally:
        db.close()

    return report_key


def unit15_report_record(report_key):
    db = unit15_db()

    try:
        row = db.execute("""
            SELECT *
            FROM unit15_report_delivery
            WHERE report_key = ?
        """, (report_key,)).fetchone()

        return dict(row) if row is not None else None

    finally:
        db.close()


def unit15_report_delivered(report_key):
    record = unit15_report_record(report_key)

    return bool(
        record and record['state'] == 'DELIVERED'
    )


def unit15_update_delivery(
    report_key, delivered, message_id=None, error=None
):
    db = unit15_db()

    try:
        db.execute("""
            UPDATE unit15_report_delivery
            SET
                state = ?,
                attempts = attempts + 1,
                message_id = COALESCE(?, message_id),
                last_error = ?,
                updated_at = ?
            WHERE report_key = ?
            AND state != 'DELIVERED'
        """, (
            'DELIVERED' if delivered else 'PENDING',
            message_id,
            error,
            unit15_now_ms(),
            report_key
        ))

    finally:
        db.close()


# ============================================================
# PERSISTENT TELEGRAM COMMAND RECORDS
# ============================================================

def unit15_store_command(update_id, command, hours):
    now = unit15_now_ms()
    db = unit15_db()

    try:
        db.execute("""
            INSERT OR IGNORE INTO unit15_commands (
                update_id,
                command,
                report_hours,
                state,
                received_at,
                updated_at
            )
            VALUES (?, ?, ?, 'PENDING', ?, ?)
        """, (
            int(update_id),
            command,
            int(hours),
            now,
            now
        ))

    finally:
        db.close()


def unit15_pending_commands():
    db = unit15_db()

    try:
        rows = db.execute("""
            SELECT *
            FROM unit15_commands
            WHERE state = 'PENDING'
            ORDER BY update_id
        """).fetchall()

        return [dict(row) for row in rows]

    finally:
        db.close()


def unit15_complete_command(update_id):
    db = unit15_db()

    try:
        db.execute("""
            UPDATE unit15_commands
            SET
                state = 'DELIVERED',
                updated_at = ?
            WHERE update_id = ?
        """, (
            unit15_now_ms(),
            int(update_id)
        ))

    finally:
        db.close()


# ============================================================
# PERSISTENT NOTIFICATION QUEUE
# CONFIGURATION AND EXECUTION NOTIFICATIONS
# ============================================================

def unit15_queue_notification(notification_id, message):
    now = unit15_now_ms()
    db = unit15_db()

    try:
        db.execute("""
            INSERT OR IGNORE INTO unit15_notifications (
                notification_id,
                message,
                state,
                created_at,
                updated_at
            )
            VALUES (?, ?, 'PENDING', ?, ?)
        """, (
            str(notification_id),
            str(message),
            now,
            now
        ))

    finally:
        db.close()

    return notification_id


def unit15_pending_notifications():
    db = unit15_db()

    try:
        rows = db.execute("""
            SELECT *
            FROM unit15_notifications
            WHERE state = 'PENDING'
            ORDER BY created_at
        """).fetchall()

        return [dict(row) for row in rows]

    finally:
        db.close()


def unit15_update_notification(
    notification_id, delivered, message_id=None
):
    db = unit15_db()

    try:
        db.execute("""
            UPDATE unit15_notifications
            SET
                state = ?,
                attempts = attempts + 1,
                message_id = COALESCE(?, message_id),
                updated_at = ?
            WHERE notification_id = ?
            AND state != 'DELIVERED'
        """, (
            'DELIVERED' if delivered else 'PENDING',
            message_id,
            unit15_now_ms(),
            str(notification_id)
        ))

    finally:
        db.close()


# ============================================================
# EXCHANGE ORDER NORMALIZATION
# CONFIRMED FULL AND PARTIAL FILLS
# ============================================================

def unit15_parse_order(order):
    D = _U15_D

    status = str(unit15_value(
        order, 'status', 'state', 'orderStatus'
    ) or '').upper()

    qty = unit15_num(unit15_value(
        order,
        'executedQty',
        'filledQty',
        'filledSize',
        'executedQuantity',
        'dealSize'
    ))

    if qty is None or qty <= 0:
        return None, 'NO_CONFIRMED_FILL'

    price = unit15_num(unit15_value(
        order,
        'avgPrice',
        'averagePrice',
        'fillPrice',
        'priceAvg',
        'executedPrice'
    ))

    if price is None or price <= 0:
        return None, 'INVALID_PRICE'

    ts = unit15_ms(unit15_value(
        order,
        'lastFillTime',
        'fillTime',
        'updateTime',
        'updatedAt',
        'createdTime',
        'createTime',
        'cTime',
        'ctime',
        'createdAt',
        'timestamp',
        'time'
    ))

    if ts is None:
        return None, 'INVALID_TIMESTAMP'

    oid = unit15_value(
        order,
        'orderId',
        'id',
        'clientOrderId',
        'newClientOrderId'
    )

    if oid is None:
        return None, 'MISSING_ORDER_ID'

    symbol = str(
        order.get('symbol') or ''
    ).strip().upper()

    if not symbol:
        return None, 'MISSING_SYMBOL'

    side = str(unit15_value(
        order, 'side', 'orderSide'
    ) or '').upper()

    direction = str(unit15_value(
        order, 'positionSide', 'holdSide', 'posSide'
    ) or '').upper()

    action = str(unit15_value(
        order, 'tradeSide', 'tradeType', 'offset'
    ) or '').upper()

    if (
        direction in ('LONG', 'SHORT')
        and action not in ('OPEN', 'CLOSE')
        and side in ('BUY', 'SELL')
    ):
        action = (
            'OPEN'
            if (direction == 'LONG') == (side == 'BUY')
            else 'CLOSE'
        )

    if (
        direction not in ('LONG', 'SHORT')
        or action not in ('OPEN', 'CLOSE')
    ):
        return None, 'UNRESOLVED_DIRECTION'

    fully_filled = status in (
        'FILLED',
        'FULLY_FILLED',
        'FULL_FILLED',
        'FULLFILL'
    )

    client_id = str(unit15_value(
        order,
        'clientOrderId',
        'newClientOrderId',
        'clientOid'
    ) or '')

    return {
        'id': str(oid),
        'client_id': client_id,
        'symbol': symbol,
        'time': ts,
        'qty': qty,
        'price': price,
        'direction': direction,
        'action': action,
        'status': status,
        'fully_filled': fully_filled,
        'partial_fill': not fully_filled
    }, None


# ============================================================
# UNIVERSAL CONTRACT MULTIPLIER
# ============================================================

def unit15_contract_multiplier(symbol):
    config = FRESH_RECONSTRUCTION_CONFIG

    exchange = config.get('exchange', {})

    active = str(
        exchange.get('demo_order_symbol', '')
    ).upper()

    if symbol == active:
        precision = config.get('market_precision', {})

        multiplier = unit15_num(
            precision.get('contract_multiplier')
        )

        if multiplier is not None and multiplier > 0:
            unit15_state_set(
                'MULTIPLIER:' + symbol,
                str(multiplier)
            )

            return multiplier

    saved = unit15_state_get(
        'MULTIPLIER:' + symbol, None
    )

    multiplier = unit15_num(saved)

    if multiplier is not None and multiplier > 0:
        return multiplier

    return None


# ============================================================
# TRADING PERFORMANCE ANALYSIS
# INDEPENDENT LONG AND SHORT ACCOUNTING
# FRACTIONAL QUANTITIES PRESERVED
# ============================================================

def unit15_analyze(
    orders, history_complete, start_ms, end_ms
):
    D = _U15_D

    reasons = _U15_Counter()
    normalized = {}

    for order in orders:
        if not isinstance(order, dict):
            reasons['INVALID_RECORD'] += 1
            continue

        fill, error = unit15_parse_order(order)

        if fill is None:
            reasons[error] += 1
            continue

        key = (fill['symbol'], fill['id'])

        previous = normalized.get(key)

        if (
            previous is None
            or (fill['qty'], fill['time'])
            >= (previous['qty'], previous['time'])
        ):
            normalized[key] = fill

    fills = sorted(
        normalized.values(),
        key=lambda x: (x['time'], x['id'])
    )

    positions = {}
    cycles = []
    unmatched = 0

    unknown_multiplier = set()
    multipliers = {}
    symbol_results = {}

    realized_window = D(0)

    window_fills = 0
    window_full = 0
    window_partial = 0

    for fill in fills:
        if fill['time'] >= end_ms:
            continue

        symbol = fill['symbol']
        direction = fill['direction']

        key = (symbol, direction)

        qty = fill['qty']
        price = fill['price']

        inside_window = (
            start_ms <= fill['time'] < end_ms
        )

        if inside_window:
            window_fills += 1

            if fill['fully_filled']:
                window_full += 1
            else:
                window_partial += 1

        if symbol not in multipliers:
            multipliers[symbol] = (
                unit15_contract_multiplier(symbol)
            )

        multiplier = multipliers[symbol]

        if multiplier is None:
            unknown_multiplier.add(symbol)

        if key not in positions:
            positions[key] = {
                'qty': D(0),
                'cost': D(0),
                'pnl': D(0),
                'unknown': False
            }

        p = positions[key]

        # OPEN POSITION OR INCREASE POSITION.

        if fill['action'] == 'OPEN':
            p['qty'] += qty
            p['cost'] += qty * price
            continue

        # UNMATCHED CLOSE RECORD.

        if p['qty'] <= 0 or qty > p['qty']:
            unmatched += 1

            p['unknown'] = True
            p['qty'] = D(0)
            p['cost'] = D(0)
            p['pnl'] = D(0)

            continue

        average = p['cost'] / p['qty']

        # LONG AND SHORT GROSS P&L.

        raw_pnl = (
            (price - average) * qty
            if direction == 'LONG'
            else (average - price) * qty
        )

        if multiplier is None:
            pnl = None
            p['unknown'] = True

        else:
            pnl = raw_pnl * multiplier
            p['pnl'] += pnl

            if inside_window and not p['unknown']:
                realized_window += pnl

        # UPDATE REMAINING POSITION.

        p['qty'] -= qty
        p['cost'] -= average * qty

        # COMPLETE POSITION CYCLE.

        if p['qty'] == 0:
            if inside_window and not p['unknown']:
                cycles.append({
                    'symbol': symbol,
                    'direction': direction,
                    'pnl': p['pnl'],
                    'closed_at': fill['time']
                })

            p.update({
                'qty': D(0),
                'cost': D(0),
                'pnl': D(0),
                'unknown': False
            })

    # ========================================================
    # COMPLETED CYCLE PROFIT AND LOSS
    # ========================================================

    profit = sum(
        (
            item['pnl']
            for item in cycles
            if item['pnl'] > 0
        ),
        D(0)
    )

    loss = sum(
        (
            -item['pnl']
            for item in cycles
            if item['pnl'] < 0
        ),
        D(0)
    )

    # ========================================================
    # INDIVIDUAL SYMBOL PERFORMANCE
    # ========================================================

    for item in cycles:
        symbol = item['symbol']

        if symbol not in symbol_results:
            symbol_results[symbol] = {
                'cycles': 0,
                'wins': 0,
                'losses': 0,
                'breakeven': 0,
                'gross_pnl': D(0)
            }

        summary = symbol_results[symbol]

        summary['cycles'] += 1
        summary['gross_pnl'] += item['pnl']

        if item['pnl'] > 0:
            summary['wins'] += 1

        elif item['pnl'] < 0:
            summary['losses'] += 1

        else:
            summary['breakeven'] += 1

    provisional = bool(
        not history_complete
        or unmatched > 0
        or unknown_multiplier
        or any(
            count > 0
            for name, count in reasons.items()
            if name != 'NO_CONFIRMED_FILL'
        )
    )

    return {
        'orders': len(orders),
        'executed_orders': window_fills,
        'fully_filled': window_full,
        'partially_filled': window_partial,

        'cycles': len(cycles),

        'wins': sum(
            item['pnl'] > 0 for item in cycles
        ),

        'losses': sum(
            item['pnl'] < 0 for item in cycles
        ),

        'breakeven': sum(
            item['pnl'] == 0 for item in cycles
        ),

        'gross_profit': profit,
        'gross_loss': loss,
        'gross_pnl': profit - loss,

        'realized_window_pnl': realized_window,

        'unmatched': unmatched,

        'history_complete': bool(history_complete),

        'provisional': provisional,

        'unknown_multiplier': sorted(
            unknown_multiplier
        ),

        'symbol_results': symbol_results,

        'diagnostics': dict(reasons)
    }


# ============================================================
# EXCHANGE ACCOUNT EQUITY
# ============================================================

def unit15_equity_snapshot():
    rows = unit15_get(_UNIT15_BALANCE)

    if not isinstance(rows, list):
        raise RuntimeError(
            'UNIT 15 BALANCE RESPONSE INVALID'
        )

    for row in rows:
        if not isinstance(row, dict):
            continue

        asset = str(
            row.get('asset', '')
        ).upper()

        if asset != 'SUSDT':
            continue

        for field in (
            'equity',
            'accountEquity',
            'totalEquity',
            'marginBalance'
        ):
            value = unit15_num(row.get(field))

            if value is not None and value >= 0:
                snapshot = unit15_save_equity(
                    value, field
                )

                return snapshot

    raise RuntimeError(
        'UNIT 15 EQUITY FIELD UNAVAILABLE'
    )


# ============================================================
# EQUITY CHANGE AND ROI
# ============================================================

def unit15_equity_change(start_ms, end_ms):
    a = unit15_equity_boundary(start_ms)
    b = unit15_equity_boundary(end_ms)

    if a is None or b is None:
        return None

    if a['field'] != b['field']:
        return None

    if a['time_ms'] >= b['time_ms']:
        return None

    change = b['equity'] - a['equity']

    roi = (
        change * _U15_D(100) / a['equity']
        if a['equity'] > 0
        else None
    )

    return {
        'starting': a['equity'],
        'ending': b['equity'],
        'change': change,
        'roi': roi,
        'starting_time_ms': a['time_ms'],
        'ending_time_ms': b['time_ms'],
        'field': a['field']
    }


# ============================================================
# TELEGRAM PERFORMANCE REPORT FORMAT
# ============================================================

def unit15_format_report(
    hours, notification, start, end,
    summary, equity, symbols
):
    count = summary['cycles']
    wins = summary['wins']

    winrate = (
        f'{wins * 100 / count:.2f}%'
        if count else 'N/A'
    )

    lines = [
        'WEEX DEMO TRADING PERFORMANCE',
        '================================',

        f'Notification: {notification}',
        f'Period: {hours}h',

        f'Window: {start:%Y-%m-%d %H:%M} '
        f'to {end:%Y-%m-%d %H:%M} WAT',

        'Symbols: ' + (
            ', '.join(symbols)
            if symbols else 'N/A'
        ),

        '',
        'EXECUTION SUMMARY',

        'History orders scanned: '
        + str(summary['orders']),

        'Executed orders: '
        + str(summary['executed_orders']),

        'Fully filled: '
        + str(summary['fully_filled']),

        'Partially filled: '
        + str(summary['partially_filled']),

        '',
        'COMPLETED POSITION CYCLES',

        f'Completed cycles: {count}',
        f'Winning cycles: {wins}',

        'Losing cycles: '
        + str(summary['losses']),

        'Break-even: '
        + str(summary['breakeven']),

        f'Gross win rate: {winrate}',

        f"Gross profit: "
        f"{summary['gross_profit']:.4f} SUSDT",

        f"Gross loss: "
        f"{summary['gross_loss']:.4f} SUSDT",

        f"Gross cycle P&L: "
        f"{summary['gross_pnl']:+.4f} SUSDT",

        f"Realized gross P&L in window: "
        f"{summary['realized_window_pnl']:+.4f} SUSDT",

        'Unmatched closes: '
        + str(summary['unmatched']),

        'History complete: '
        + str(summary['history_complete']),

        'Provisional: '
        + str(summary['provisional']),

        'Fees/funding: Unverified',
        'Net trading P&L: Unverified'
    ]

    if summary['unknown_multiplier']:
        lines.append(
            'Missing contract multiplier: '
            + ', '.join(summary['unknown_multiplier'])
        )

    # PER-SYMBOL REPORT.

    if summary['symbol_results']:
        lines.extend([
            '',
            'PER-SYMBOL PERFORMANCE',
            '================================'
        ])

        for symbol, item in (
            summary['symbol_results'].items()
        ):
            lines.append(
                f"{symbol}: "
                f"{item['cycles']} cycles | "
                f"W:{item['wins']} "
                f"L:{item['losses']} | "
                f"{item['gross_pnl']:+.4f} SUSDT"
            )

    # EQUITY REPORT.

    lines.extend([
        '',
        'EQUITY-BASED PERFORMANCE',
        '================================'
    ])

    if equity is None:
        lines.extend([
            'Starting equity: N/A',
            'Ending equity: N/A',
            'Equity change: N/A',
            'Equity ROI: N/A',
            'Comparable snapshots unavailable'
        ])

    else:
        roi = (
            f"{equity['roi']:+.2f}%"
            if equity['roi'] is not None
            else 'N/A'
        )

        lines.extend([
            f"Starting equity: "
            f"{equity['starting']:.4f} SUSDT",

            f"Ending equity: "
            f"{equity['ending']:.4f} SUSDT",

            f"Equity change: "
            f"{equity['change']:+.4f} SUSDT",

            f'Equity ROI: {roi}',

            'Deposits/withdrawals: Unverified'
        ])

    return '\n'.join(lines)


# ============================================================
# COMPLETE REPORT GENERATION
# AUTOMATIC AND ON-DEMAND
# ============================================================

def unit15_report(
    hours=8,
    notification='ON_DEMAND',
    end=None,
    report_key=None
):
    global _UNIT15_LAST_REPORT

    if hours not in (1, 8, 24):
        raise ValueError(
            'UNIT 15 INVALID REPORT HOURS'
        )

    if not _UNIT15_LOCK.acquire(blocking=False):
        print(
            'UNIT 15 REPORT ALREADY RUNNING',
            flush=True
        )

        return False

    try:
        end = end or unit15_now()
        start = end - _U15_TD(hours=hours)

        start_ms = int(start.timestamp() * 1000)
        end_ms = int(end.timestamp() * 1000)

        if report_key is None:
            report_key = (
                str(notification)
                + ':'
                + str(hours)
                + ':'
                + str(end_ms)
            )

        unit15_register_report(
            report_key,
            hours,
            notification,
            end_ms
        )

        if unit15_report_delivered(report_key):
            return True

        history = unit15_all_history()

        summary = unit15_analyze(
            history['orders'],
            history['complete'],
            start_ms,
            end_ms
        )

        equity = unit15_equity_change(
            start_ms,
            end_ms
        )

        report = unit15_format_report(
            hours,
            notification,
            start,
            end,
            summary,
            equity,
            history['symbols']
        )

        if history['failures']:
            report += (
                '\n\nUnavailable symbol history: '
                + ', '.join(history['failures'])
            )

        print(report, flush=True)

        # TELEGRAM MESSAGE LENGTH MANAGEMENT.

        messages = []
        current = ''

        for line in report.splitlines():
            if len(current) + len(line) + 1 > 3500:
                if current:
                    messages.append(current)

                current = ''

            current += (
                '\n' if current else ''
            ) + line

        if current:
            messages.append(current)

        delivery = {
            'delivered': True,
            'message_id': None,
            'error': None
        }

        for message in messages:
            delivery = unit15_send_message(message)

            if not delivery['delivered']:
                break

        unit15_update_delivery(
            report_key,
            delivery['delivered'],
            delivery.get('message_id'),
            delivery.get('error')
        )

        if delivery['delivered']:
            _UNIT15_LAST_REPORT = summary

            unit15_state_set(
                'LAST_REPORT',
                summary
            )

        print(
            'UNIT 15 TELEGRAM SENT =',
            delivery['delivered'],
            flush=True
        )

        return bool(delivery['delivered'])

    except Exception as exc:
        print(
            'UNIT 15 REPORT ERROR =',
            type(exc).__name__,
            str(exc)[:150],
            flush=True
        )

        if report_key is not None:
            try:
                unit15_update_delivery(
                    report_key,
                    False,
                    error=str(exc)[:150]
                )

            except Exception:
                pass

        return False

    finally:
        _UNIT15_LOCK.release()


# ============================================================
# END UNIT 15 V7
# END PART 2 OF 3
#
# NEXT:
# TELEGRAM API
# POLLING ERROR CORRECTION
# STARTUP NOTIFICATION DEDUPLICATION
# AUTOMATIC REPORT SCHEDULING
# WORKER SUPERVISION
# UNIT 14 AND CONTINUOUS SCAN HANDOVER
# ============================================================



# ============================================================
# UNIT 15 V7 RECONSTRUCTION
# PART 3 OF 3
# TELEGRAM / SCHEDULER / WORKER / HANDOVER
# ============================================================

_UNIT15_NOTIFICATION_LOCK = _u15_thread.Lock()
_UNIT15_HEALTH_LOCK = _u15_thread.Lock()

_UNIT15_HEALTH = {}
_UNIT15_NEXT_POLL = 0


# ============================================================
# REPORTING HEALTH TRACKING
# ============================================================

def unit15_health_set(component, error=None):
    with _UNIT15_HEALTH_LOCK:
        _UNIT15_HEALTH[component] = {
            'error': str(error)[:250] if error else None,
            'updated_at': unit15_now_ms()
        }


def unit15_health_errors():
    with _UNIT15_HEALTH_LOCK:
        return [
            name + ':' + item['error']
            for name, item in _UNIT15_HEALTH.items()
            if item.get('error')
        ]


# ============================================================
# TELEGRAM API
# EXPOSE ACTUAL API ERROR WITHOUT EXPOSING TOKEN
# ============================================================

def unit15_telegram_api(method, values):
    token = _u15_os.getenv(
        'TELEGRAM_BOT_TOKEN', ''
    ).strip()

    if not token:
        raise RuntimeError(
            'TELEGRAM_TOKEN_MISSING'
        )

    request = _u15_http.Request(
        'https://api.telegram.org/bot'
        + token + '/' + method,
        data=_u15_url.urlencode(values).encode('utf-8'),
        method='POST'
    )

    try:
        with _u15_http.urlopen(
            request, timeout=20
        ) as response:
            reply = _u15_json.loads(
                response.read().decode('utf-8')
            )

    except _u15_error.HTTPError as exc:
        description = ''

        try:
            body = _u15_json.loads(
                exc.read().decode('utf-8')
            )

            description = str(
                body.get('description', '')
            )

        except Exception:
            pass

        description = description.replace(
            token, '[REDACTED]'
        )

        raise RuntimeError(
            'TELEGRAM HTTP '
            + str(exc.code)
            + ' '
            + description[:200]
        ) from None

    except Exception as exc:
        raise RuntimeError(
            'TELEGRAM CONNECTION '
            + type(exc).__name__
        ) from None

    if not isinstance(reply, dict):
        raise RuntimeError(
            'TELEGRAM INVALID RESPONSE'
        )

    if reply.get('ok') is not True:
        description = str(
            reply.get('description', '')
        ).replace(token, '[REDACTED]')

        raise RuntimeError(
            'TELEGRAM API '
            + str(reply.get('error_code', 'UNKNOWN'))
            + ' '
            + description[:200]
        )

    return reply


# ============================================================
# TELEGRAM MESSAGE DELIVERY
# ============================================================

def unit15_send_message(message, attempts=3):
    chat_id = _u15_os.getenv(
        'TELEGRAM_CHAT_ID', ''
    ).strip()

    if not chat_id:
        error = 'TELEGRAM_CHAT_ID_MISSING'

        unit15_health_set(
            'TELEGRAM_SEND', error
        )

        return {
            'delivered': False,
            'message_id': None,
            'error': error
        }

    last_error = None

    for attempt in range(1, attempts + 1):
        try:
            reply = unit15_telegram_api(
                'sendMessage',
                {
                    'chat_id': chat_id,
                    'text': str(message)
                }
            )

            message_id = reply.get(
                'result', {}
            ).get('message_id')

            if message_id is None:
                raise RuntimeError(
                    'TELEGRAM MESSAGE ID MISSING'
                )

            unit15_health_set('TELEGRAM_SEND')

            print(
                'UNIT 15 TELEGRAM DELIVERY = PASS',
                flush=True
            )

            print(
                'UNIT 15 TELEGRAM MESSAGE ID =',
                message_id,
                flush=True
            )

            return {
                'delivered': True,
                'message_id': str(message_id),
                'error': None
            }

        except Exception as exc:
            last_error = str(exc)[:250]

            unit15_health_set(
                'TELEGRAM_SEND', last_error
            )

            print(
                'UNIT 15 TELEGRAM FAILURE =',
                attempt,
                last_error,
                flush=True
            )

            # Do not immediately repeat invalid
            # authentication or invalid requests.

            if any(
                code in last_error
                for code in (
                    'HTTP 400',
                    'HTTP 401',
                    'HTTP 403',
                    'TOKEN_MISSING'
                )
            ):
                break

            if attempt < attempts:
                _u15_time.sleep(3 * attempt)

    return {
        'delivered': False,
        'message_id': None,
        'error': last_error
    }


def unit15_telegram(message):
    return bool(
        unit15_send_message(message)['delivered']
    )


# ============================================================
# PERSISTENT NOTIFICATION DELIVERY
# ============================================================

def unit15_flush_notifications():
    if not _UNIT15_NOTIFICATION_LOCK.acquire(
        blocking=False
    ):
        return 0

    delivered_count = 0

    try:
        pending = unit15_pending_notifications()

        for record in pending[:20]:
            notification_id = record[
                'notification_id'
            ]

            result = unit15_send_message(
                record['message'],
                attempts=1
            )

            unit15_update_notification(
                notification_id,
                result['delivered'],
                result.get('message_id')
            )

            if result['delivered']:
                delivered_count += 1

            else:
                print(
                    'UNIT 15 NOTIFICATION RETRY =',
                    notification_id,
                    flush=True
                )

                break

        return delivered_count

    finally:
        _UNIT15_NOTIFICATION_LOCK.release()


# ============================================================
# FIVE-MINUTE EQUITY SNAPSHOTS
# ============================================================

def unit15_poll_equity():
    global _UNIT15_LAST_EQUITY_POLL

    now = _u15_time.time()

    if (
        now - _UNIT15_LAST_EQUITY_POLL
        < _UNIT15_EQUITY_POLL_SECONDS
    ):
        return None

    _UNIT15_LAST_EQUITY_POLL = now

    try:
        snapshot = unit15_equity_snapshot()

        unit15_health_set('EQUITY')

        print(
            'UNIT 15 EQUITY SNAPSHOT =',
            snapshot['equity'],
            flush=True
        )

        return snapshot

    except Exception as exc:
        unit15_health_set(
            'EQUITY', str(exc)
        )

        print(
            'UNIT 15 EQUITY UNAVAILABLE =',
            type(exc).__name__,
            str(exc)[:150],
            flush=True
        )

        return None


# ============================================================
# TELEGRAM ON-DEMAND COMMAND POLLING
# ============================================================

def unit15_poll_commands():
    global _UNIT15_NEXT_POLL

    if not UNIT15_ON_DEMAND:
        unit15_health_set('TELEGRAM_POLL')
        return []

    now = _u15_time.monotonic()

    if now < _UNIT15_NEXT_POLL:
        return []

    chat_id = _u15_os.getenv(
        'TELEGRAM_CHAT_ID', ''
    ).strip()

    token = _u15_os.getenv(
        'TELEGRAM_BOT_TOKEN', ''
    ).strip()

    if not token or not chat_id:
        error = 'TELEGRAM CONFIGURATION MISSING'

        unit15_health_set(
            'TELEGRAM_POLL', error
        )

        _UNIT15_NEXT_POLL = now + 60

        print(
            'UNIT 15 TELEGRAM POLLING ERROR =',
            error,
            flush=True
        )

        return []

    offset = unit15_state_get(
        'TELEGRAM_OFFSET', None
    )

    query = {
        'timeout': 0,
        'limit': 100
    }

    if offset is not None:
        query['offset'] = int(offset)

    try:
        reply = unit15_telegram_api(
            'getUpdates', query
        )

        updates = reply.get('result', [])

        if not isinstance(updates, list):
            raise RuntimeError(
                'TELEGRAM INVALID UPDATES'
            )

    except Exception as exc:
        error = str(exc)[:250]

        unit15_health_set(
            'TELEGRAM_POLL', error
        )

        delay = 30

        if 'HTTP 409' in error:
            delay = 60

        elif any(
            code in error
            for code in (
                'HTTP 401',
                'HTTP 403',
                'HTTP 429'
            )
        ):
            delay = 60

        _UNIT15_NEXT_POLL = (
            _u15_time.monotonic() + delay
        )

        print(
            'UNIT 15 TELEGRAM POLLING ERROR =',
            error,
            flush=True
        )

        print(
            'UNIT 15 TELEGRAM POLL RETRY SECONDS =',
            delay,
            flush=True
        )

        return []

    aliases = {
        '/report': 8,
        '/report1h': 1,
        '/report8h': 8,
        '/report24h': 24
    }

    received = []

    for update in sorted(
        updates,
        key=lambda item: item.get('update_id', 0)
    ):
        uid = update.get('update_id')

        if uid is None:
            continue

        uid = int(uid)

        message = (
            update.get('message')
            or update.get('edited_message')
            or {}
        )

        sender = str(
            (message.get('chat') or {}).get('id')
        )

        if sender == chat_id:
            text = str(
                message.get('text', '')
            ).strip()

            command = (
                text.split(' ', 1)[0]
                .split('@', 1)[0]
                .lower()
            )

            hours = aliases.get(command)

            if hours is not None:
                unit15_store_command(
                    uid, command, hours
                )

                received.append(hours)

                print(
                    'UNIT 15 COMMAND RECEIVED =',
                    command,
                    flush=True
                )

        offset = max(
            int(offset or 0), uid + 1
        )

        unit15_state_set(
            'TELEGRAM_OFFSET', offset
        )

    unit15_health_set('TELEGRAM_POLL')

    _UNIT15_NEXT_POLL = (
        _u15_time.monotonic()
        + _UNIT15_POLL_SECONDS
    )

    return received


# ============================================================
# PERSISTENT COMMAND EXECUTION
# ============================================================

def unit15_process_commands():
    if not UNIT15_ON_DEMAND:
        return 0

    completed = 0

    for record in unit15_pending_commands()[:10]:
        uid = int(record['update_id'])
        hours = int(record['report_hours'])

        report_key = 'COMMAND:' + str(uid)

        if unit15_report_delivered(report_key):
            unit15_complete_command(uid)
            completed += 1
            continue

        end = _U15_DT.fromtimestamp(
            record['received_at'] / 1000,
            tz=_UNIT15_TZ
        )

        try:
            delivered = unit15_report(
                hours=hours,
                notification='ON_DEMAND',
                end=end,
                report_key=report_key
            )

        except Exception as exc:
            delivered = False

            print(
                'UNIT 15 COMMAND ERROR =',
                type(exc).__name__,
                str(exc)[:150],
                flush=True
            )

        if delivered:
            unit15_complete_command(uid)

            completed += 1

            print(
                'UNIT 15 COMMAND COMPLETED =',
                uid,
                flush=True
            )

        else:
            print(
                'UNIT 15 COMMAND RETRY =',
                uid,
                flush=True
            )

    return completed


# ============================================================
# AUTOMATIC REPORT SCHEDULING
# 05:00 / 13:00 / 21:00 WAT
# ============================================================

def unit15_due_slots(now):
    slots = []

    for days_back in (1, 0):
        day = (
            now - _U15_TD(days=days_back)
        ).date()

        for hour in _UNIT15_SLOTS:
            slot = _U15_DT(
                day.year,
                day.month,
                day.day,
                hour,
                0,
                tzinfo=_UNIT15_TZ
            )

            minutes_late = (
                now - slot
            ).total_seconds() / 60

            if (
                0 <= minutes_late
                <= _UNIT15_CATCHUP_MINUTES
            ):
                slots.append(slot)

    return sorted(slots)


def unit15_register_due_reports():
    if not UNIT15_8H_ENABLED:
        return 0

    count = 0

    for slot in unit15_due_slots(unit15_now()):
        key = (
            'SCHEDULED:'
            + slot.strftime('%Y-%m-%d %H:%M')
        )

        if unit15_report_delivered(key):
            continue

        unit15_register_report(
            report_key=key,
            hours=8,
            notification='SCHEDULED_8H',
            window_end=int(
                slot.timestamp() * 1000
            )
        )

        count += 1

    return count


def unit15_pending_scheduled_reports():
    db = unit15_db()

    try:
        rows = db.execute("""
            SELECT *
            FROM unit15_report_delivery
            WHERE state = 'PENDING'
            AND notification = 'SCHEDULED_8H'
            ORDER BY window_end
        """).fetchall()

        return [dict(row) for row in rows]

    finally:
        db.close()


def unit15_process_scheduled_reports():
    if not UNIT15_8H_ENABLED:
        return 0

    unit15_register_due_reports()

    completed = 0

    pending = unit15_pending_scheduled_reports()

    for record in pending[:3]:
        key = record['report_key']

        end = _U15_DT.fromtimestamp(
            record['window_end'] / 1000,
            tz=_UNIT15_TZ
        )

        print(
            'UNIT 15 SCHEDULE SLOT DUE =',
            key,
            flush=True
        )

        delivered = unit15_report(
            hours=int(record['report_hours']),
            notification='SCHEDULED_8H',
            end=end,
            report_key=key
        )

        if delivered:
            completed += 1

            print(
                'UNIT 15 SCHEDULE DELIVERED =',
                key,
                flush=True
            )

        else:
            print(
                'UNIT 15 SCHEDULE RETRY =',
                key,
                flush=True
            )

    return completed


# ============================================================
# MANUAL DEMO CONTROLLER REPORTING INTERFACE
# ============================================================

def unit15_manual_controller_status():
    command = _u15_os.getenv(
        'DEMO_POSITION_CONTROL', 'OFF'
    ).strip().upper()

    armed = (
        _u15_os.getenv(
            'DEMO_CONTROL_ARM', 'NO'
        ).strip().upper() == 'YES'
    )

    valid = {
        'OFF',
        'INSPECT',
        'STATUS',
        'CLOSE_LONG',
        'CLOSE_SHORT',
        'CLOSE_ALL'
    }

    return {
        'manual_controller_available': True,
        'manual_command': command,
        'manual_command_valid': command in valid,
        'manual_close_armed': armed,
        'manual_control_active': command != 'OFF',
        'reporting_independent': True,
        'exchange_write': False
    }


# ============================================================
# CONFIRMED EXECUTION NOTIFICATIONS
# ============================================================

def unit15_queue_execution_notice(
    symbol, side, action, execution
):
    if not isinstance(execution, dict):
        return False

    confirmed = unit15_num(
        execution.get('confirmed_filled', '0')
    ) or _U15_D(0)

    complete = bool(
        execution.get('complete')
        or execution.get('confirmed')
    )

    if not complete or confirmed <= 0:
        return False

    order_id = (
        execution.get('exchange_order_id')
        or execution.get('order_id')
        or execution.get('client_id')
    )

    if not order_id:
        return False

    notification_id = (
        'EXECUTION:'
        + str(symbol)
        + ':'
        + str(action)
        + ':'
        + str(order_id)
    )

    message = (
        'WEEX DEMO EXECUTION\n'
        + str(symbol)
        + '\nPosition: '
        + str(side)
        + '\nAction: '
        + str(action)
        + '\nConfirmed quantity: '
        + str(confirmed)
        + '\nOrder ID: '
        + str(order_id)
        + '\nStatus: CONFIRMED'
    )

    unit15_queue_notification(
        notification_id, message
    )

    return True


# ============================================================
# UNIT 14 EXECUTION HANDOVER
# ============================================================

def unit15_process_unit14_result(unit_14_result):
    if not isinstance(unit_14_result, dict):
        return {
            'received': False,
            'notifications': 0
        }

    _, active_symbol = unit15_active_symbols()

    symbol = (
        unit_14_result.get('symbol')
        or active_symbol
    )

    outcomes = unit_14_result.get(
        'position_results', []
    )

    if not outcomes:
        outcomes = [unit_14_result]

    queued = 0

    for outcome in outcomes:
        if not isinstance(outcome, dict):
            continue

        side = str(
            outcome.get('position_side', '')
        ).upper()

        stage = outcome.get('stage')

        # H1 / H2 / R1 / R2.

        if stage in ('H1', 'H2', 'R1', 'R2'):
            close_record = outcome.get(
                'close_record', {}
            )

            open_record = outcome.get(
                'open_record', {}
            )

            close_action, open_action = (
                unit_14_pair_actions(stage)
            )

            opposite = (
                unit_14_opposite_side(side)
                if side in ('LONG', 'SHORT')
                else ''
            )

            if stage in ('H1', 'H2'):
                close_side = side
                open_side = opposite

            else:
                close_side = opposite
                open_side = side

            queued += int(
                unit15_queue_execution_notice(
                    symbol,
                    close_side,
                    close_action,
                    close_record
                )
            )

            queued += int(
                unit15_queue_execution_notice(
                    symbol,
                    open_side,
                    open_action,
                    open_record
                )
            )

        # B1 - B5.

        backup = outcome.get(
            'backup_execution', {}
        )

        if backup:
            action = (
                backup.get('action')
                or 'B' + str(
                    outcome.get(
                        'backup_submitted_stage', ''
                    )
                )
            )

            queued += int(
                unit15_queue_execution_notice(
                    symbol, side, action, backup
                )
            )

        # BREAK-EVEN.

        breakeven = outcome.get(
            'breakeven_execution', {}
        )

        if breakeven:
            queued += int(
                unit15_queue_execution_notice(
                    symbol,
                    side,
                    'BE-C',
                    breakeven
                )
            )

        # TP3.

        tp3 = outcome.get(
            'tp3_execution', {}
        )

        if tp3:
            queued += int(
                unit15_queue_execution_notice(
                    symbol,
                    side,
                    'TP3-C',
                    tp3
                )
            )

    return {
        'received': True,
        'notifications': queued
    }


# ============================================================
# PERSISTENT STARTUP NOTIFICATION
# ONE CONFIRMED DELIVERY PER VERSION
# ============================================================

def unit15_startup_notification():
    if not UNIT15_STARTUP_NOTIFY:
        return False

    notification_id = 'UNIT15:STARTUP:V7'

    market, demo = unit15_active_symbols()

    message = (
        'WEEX DEMO UNIT 15 V7\n'
        'Reporting worker started\n'
        f'Market symbol: {market}\n'
        f'Demo symbol: {demo}\n'
        'Schedule: 05:00 / 13:00 / 21:00 WAT\n'
        'Commands: /report, /report1h, '
        '/report8h, /report24h\n'
        'SQLite reporting: ENABLED\n'
        'Reporting independent of BOT_MODE\n'
        'Startup time: '
        + unit15_now().strftime(
            '%Y-%m-%d %H:%M:%S WAT'
        )
    )

    # INSERT OR IGNORE preserves the original
    # message and confirmed delivery record.

    unit15_queue_notification(
        notification_id,
        message
    )

    return True


# ============================================================
# INDEPENDENT REPORTING WORKER
# ============================================================

def unit15_worker():
    print('=' * 80, flush=True)

    print(
        'UNIT 15 V7 REPORTING WORKER STARTED',
        flush=True
    )

    print(
        'UNIT 15 SCHEDULE = '
        '05:00 / 13:00 / 21:00 WAT',
        flush=True
    )

    print(
        'UNIT 15 SQLITE DATABASE =',
        _UNIT15_DB_PATH,
        flush=True
    )

    print(
        'UNIT 15 EXCHANGE WRITE = NONE',
        flush=True
    )

    try:
        queued = unit15_startup_notification()

        unit15_health_set('STARTUP')

        print(
            'UNIT 15 STARTUP RECORD ENABLED =',
            queued,
            flush=True
        )

    except Exception as exc:
        unit15_health_set(
            'STARTUP', str(exc)
        )

        print(
            'UNIT 15 STARTUP ERROR =',
            type(exc).__name__,
            str(exc)[:150],
            flush=True
        )

    while True:

        # UNIVERSAL SYMBOL REGISTRATION.

        try:
            symbol = unit15_register_symbol()

            if symbol:
                unit15_contract_multiplier(symbol)

            unit15_health_set('SYMBOL')

        except Exception as exc:
            unit15_health_set(
                'SYMBOL', str(exc)
            )

            print(
                'UNIT 15 SYMBOL REGISTER ERROR =',
                type(exc).__name__,
                flush=True
            )

        # EQUITY SNAPSHOTS.

        try:
            unit15_poll_equity()

        except Exception as exc:
            unit15_health_set(
                'EQUITY', str(exc)
            )

        # PERSISTENT NOTIFICATION DELIVERY.

        try:
            unit15_flush_notifications()

            unit15_health_set('NOTIFICATION')

        except Exception as exc:
            unit15_health_set(
                'NOTIFICATION', str(exc)
            )

        # TELEGRAM COMMANDS.

        if UNIT15_ON_DEMAND:
            try:
                unit15_poll_commands()

            except Exception as exc:
                unit15_health_set(
                    'TELEGRAM_POLL', str(exc)
                )

                print(
                    'UNIT 15 TELEGRAM POLLING ERROR =',
                    str(exc)[:250],
                    flush=True
                )

            try:
                unit15_process_commands()

                unit15_health_set(
                    'COMMAND_EXECUTION'
                )

            except Exception as exc:
                unit15_health_set(
                    'COMMAND_EXECUTION', str(exc)
                )

        # AUTOMATIC EIGHT-HOUR REPORTS.

        if UNIT15_8H_ENABLED:
            try:
                unit15_process_scheduled_reports()

                unit15_health_set('SCHEDULER')

            except Exception as exc:
                unit15_health_set(
                    'SCHEDULER', str(exc)
                )

        _u15_time.sleep(
            _UNIT15_POLL_SECONDS
        )


# ============================================================
# SINGLE WORKER SUPERVISION
# ============================================================

def unit15_start_worker():
    global _UNIT15_THREAD

    if not UNIT15_ENABLED:
        return 'DISABLED'

    with _UNIT15_WORKER_LOCK:

        if (
            _UNIT15_THREAD is not None
            and _UNIT15_THREAD.is_alive()
        ):
            return 'RUNNING'

        worker = _u15_thread.Thread(
            target=unit15_worker,
            name='WEEX-UNIT15-REPORTING',
            daemon=False
        )

        _UNIT15_THREAD = worker

        worker.start()

    return 'RUNNING'


# ============================================================
# CONTINUOUS SCAN V4 HANDOVER INTERFACE
# ============================================================

def fresh_unit_15_hybrid_adapter(
    config, unit_14_result
):
    errors = []

    status = 'NOT_STARTED'

    received = (
        unit_14_result
        if isinstance(unit_14_result, dict)
        else {}
    )

    manual_status = (
        unit15_manual_controller_status()
    )

    notification_result = {
        'received': False,
        'notifications': 0
    }

    if UNIT15_ENABLED:

        try:
            unit15_configuration_check()

        except Exception as exc:
            errors.append(
                'CONFIGURATION:'
                + type(exc).__name__
            )

        try:
            symbol = unit15_register_symbol()

            if symbol:
                unit15_contract_multiplier(symbol)

        except Exception as exc:
            errors.append(
                'SYMBOL:'
                + type(exc).__name__
            )

        try:
            notification_result = (
                unit15_process_unit14_result(
                    received
                )
            )

        except Exception as exc:
            errors.append(
                'HANDOVER:'
                + type(exc).__name__
            )

        try:
            status = unit15_start_worker()

        except Exception as exc:
            status = 'WORKER_START_ERROR'

            errors.append(
                'WORKER:'
                + type(exc).__name__
            )

        # INCLUDE BACKGROUND REPORTING ERRORS.

        errors.extend(
            unit15_health_errors()
        )

    else:
        status = 'DISABLED'

    reporting_health = (
        'DISABLED'
        if status == 'DISABLED'
        else 'DEGRADED'
        if errors
        else 'NO_KNOWN_ERRORS'
    )

    print(
        'UNIT 15 RECEIVED UNIT 14 STATUS =',
        received.get('status'),
        flush=True
    )

    print(
        'UNIT 15 HYBRID ADAPTER STATUS =',
        status,
        flush=True
    )

    print(
        'UNIT 15 MANUAL CONTROLLER =',
        manual_status['manual_command'],
        flush=True
    )

    print(
        'UNIT 15 REPORTING HEALTH =',
        reporting_health,
        flush=True
    )

    print(
        'UNIT 15 REPORTING ERRORS =',
        errors,
        flush=True
    )

    return {
        'unit': 15,
        'version': 'V7',
        'status': status,

        'unit_14_status': received.get('status'),

        'unit_14_position_results': received.get(
            'position_results', []
        ),

        'unit_14_exchange_write': bool(
            received.get('exchange_write', False)
        ),

        'exchange_write': False,
        'real_cash_execution': False,

        'scheduled_8h_enabled': UNIT15_8H_ENABLED,
        'on_demand_enabled': UNIT15_ON_DEMAND,

        'performance_report_hours': (1, 8, 24),

        'timezone': 'Africa/Lagos',

        'manual_controller': manual_status,

        'notification_result': notification_result,

        'reporting_independent': True,

        'reporting_health': reporting_health,

        'errors': errors
    }


# ============================================================
# UNIT 15 INITIALIZATION
# ============================================================

try:
    _u15_db_check = unit15_db()

    _u15_db_check.close()

    FRESH_UNIT_15_VALIDATION_READY = True

except Exception as exc:
    FRESH_UNIT_15_VALIDATION_READY = False

    print(
        'UNIT 15 SQLITE INIT ERROR =',
        type(exc).__name__,
        str(exc)[:150],
        flush=True
    )


FRESH_RECONSTRUCTION_UNIT_15_RESULT = (
    fresh_unit_15_hybrid_adapter(
        FRESH_RECONSTRUCTION_CONFIG,
        FRESH_RECONSTRUCTION_UNIT_14_RESULT
    )
)

print(
    'FRESH RECONSTRUCTION UNIT 15 V7 READY =',
    FRESH_UNIT_15_VALIDATION_READY,
    flush=True
)

print(
    'UNIT 15 FINAL STATUS =',
    FRESH_RECONSTRUCTION_UNIT_15_RESULT.get(
        'status'
    ),
    flush=True
)


# ============================================================
# END UNIT 15 V7 RECONSTRUCTION
# END PART 3 OF 3
# CONTINUOUS SCAN V4 FOLLOWS
# ============================================================


