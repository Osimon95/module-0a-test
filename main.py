# ============================================================
# COMPLETE UNIT 13 V9
# PART 1 OF 3
# DIRECT DEMO EXECUTION FOUNDATION
# ZERO INDENTATION
# ============================================================

import os
import json
import time
import hmac
import base64
import hashlib
import sqlite3
import uuid
import urllib.request
import urllib.parse
import urllib.error

from decimal import Decimal, ROUND_DOWN, ROUND_UP


UNIT13_V9_VERSION = "V9"

UNIT13_V4_BASE = "https://api-contract.weex.com"

UNIT13_V4_POSITION = "/capi/v3/sim/position/allPosition"

UNIT13_V4_ORDER = "/capi/v3/sim/order"

UNIT13_V4_HISTORY = "/capi/v3/sim/order/history"


# ============================================================
# 13.1 DECIMAL AND QUANTITY CALCULATIONS
# ============================================================

def unit_13_v4_D(
    value,
    name="NUMBER",
    allow_zero=False,
):
    return Decimal(str(value))


def unit_13_floor(quantity, step):

    quantity = Decimal(str(quantity))
    step = Decimal(str(step))

    return (
        quantity / step
    ).to_integral_value(
        rounding=ROUND_DOWN
    ) * step


def unit_13_amount(value):

    return format(
        Decimal(str(value)),
        "f",
    )


# ============================================================
# 13.2 STEP-AWARE TP ALLOCATION
# ============================================================

# ============================================================
# 13.2 EXCHANGE-EXECUTABLE TP ALLOCATION
# ============================================================

def unit_13_v4_allocation(
    total,
    step,
    pct1=10,
    pct2=20,
    minimum=None,
):

    D = unit_13_v4_D

    total = D(total)
    step = D(step)

    pct1 = D(pct1)
    pct2 = D(pct2)

    minimum = (
        D(minimum)
        if minimum is not None
        else step
    )

    total_steps = int(
        total / step
    )

    minimum_steps = max(
        1,
        int(
            (minimum / step).to_integral_value(
                rounding=ROUND_UP
            )
        ),
    )

    tp1_steps = 0
    tp2_steps = 0
    tp3_steps = total_steps

    # Allocate executable TP1, TP2 and TP3
    # whenever all three can be supported.

    if total_steps >= 3 * minimum_steps:

        tp1_steps = max(
            minimum_steps,
            int(
                D(total_steps)
                * pct1
                / D("100")
            ),
        )

        tp1_steps = min(
            tp1_steps,
            total_steps - 2 * minimum_steps,
        )

        tp2_steps = max(
            minimum_steps,
            int(
                D(total_steps)
                * pct2
                / D("100")
            ),
        )

        tp2_steps = min(
            tp2_steps,
            total_steps
            - tp1_steps
            - minimum_steps,
        )

        tp3_steps = (
            total_steps
            - tp1_steps
            - tp2_steps
        )

    # Smaller position:
    # executable TP1 and TP2,
    # without a remaining TP3 quantity.

    elif total_steps >= 2 * minimum_steps:

        tp1_steps = minimum_steps

        tp2_steps = (
            total_steps - tp1_steps
        )

        tp3_steps = 0

    # Single executable position:
    # close through actual TP1 execution.

    elif total_steps >= minimum_steps:

        tp1_steps = total_steps

        tp2_steps = 0

        tp3_steps = 0

    return (
        D(tp1_steps) * step,
        D(tp2_steps) * step,
        D(tp3_steps) * step,
    )

# ============================================================
# 13.3 NET ROI TARGET CALCULATION
# PRESERVE BASELINE TARGET FORMULA
# ============================================================

def unit_13_v4_targets(
    entry,
    leverage,
    side,
    price_step,
    tp1_floor,
    tp2_floor,
    taker_fee,
):

    D = unit_13_v4_D

    entry = D(entry)
    leverage = D(leverage)
    price_step = D(price_step)

    tp1_floor = D(tp1_floor)
    tp2_floor = D(tp2_floor)
    taker_fee = D(taker_fee)

    side = str(side).upper()

    fee_roi = (
        Decimal("2")
        * taker_fee
        * leverage
    )

    move1 = (
        tp1_floor + fee_roi
    ) / leverage

    move2 = (
        tp2_floor + fee_roi
    ) / leverage

    if side == "LONG":

        raw1 = entry * (
            Decimal("1")
            + move1 / Decimal("100")
        )

        raw2 = entry * (
            Decimal("1")
            + move2 / Decimal("100")
        )

        target1 = (
            raw1 / price_step
        ).to_integral_value(
            rounding=ROUND_UP
        ) * price_step

        target2 = (
            raw2 / price_step
        ).to_integral_value(
            rounding=ROUND_UP
        ) * price_step

        if target2 <= target1:

            target2 = (
                target1 + price_step
            )

    else:

        raw1 = entry * (
            Decimal("1")
            - move1 / Decimal("100")
        )

        raw2 = entry * (
            Decimal("1")
            - move2 / Decimal("100")
        )

        target1 = (
            raw1 / price_step
        ).to_integral_value(
            rounding=ROUND_DOWN
        ) * price_step

        target2 = (
            raw2 / price_step
        ).to_integral_value(
            rounding=ROUND_DOWN
        ) * price_step

        if target2 >= target1:

            target2 = (
                target1 - price_step
            )

    return target1, target2


# ============================================================
# 13.4 INCLUSIVE TP TARGET CONDITIONS
# NO FRESH CROSSING REQUIREMENT
# ============================================================

def unit_13_target_reached(
    side,
    mark,
    target,
):

    mark = Decimal(str(mark))
    target = Decimal(str(target))

    if str(side).upper() == "LONG":

        return mark >= target

    return mark <= target


# ============================================================
# 13.5 DIRECT WEEX SIGNED REQUEST
# ORIGINAL AUTHENTICATION MECHANISM
# ============================================================

def unit_13_v4_signed_request(
    method,
    path,
    payload=None,
):

    method = str(method).upper()

    key = os.getenv(
        "WEEX_API_KEY"
    )

    secret = os.getenv(
        "WEEX_API_SECRET"
    )

    phrase = os.getenv(
        "WEEX_API_PASSPHRASE"
    )

    query = (
        urllib.parse.urlencode(payload)
        if method == "GET" and payload
        else ""
    )

    request_path = path + (
        "?" + query
        if query
        else ""
    )

    body = (
        json.dumps(
            payload,
            separators=(",", ":"),
            ensure_ascii=False,
        )
        if method == "POST"
        and payload is not None
        else ""
    )

    timestamp = str(
        int(time.time() * 1000)
    )

    message = (
        timestamp
        + method
        + request_path
        + body
    )

    signature = base64.b64encode(
        hmac.new(
            secret.encode("utf-8"),
            message.encode("utf-8"),
            hashlib.sha256,
        ).digest()
    ).decode("utf-8")

    request = urllib.request.Request(

        UNIT13_V4_BASE + request_path,

        method=method,

        data=(
            body.encode("utf-8")
            if method == "POST"
            else None
        ),

        headers={
            "ACCESS-KEY": key,
            "ACCESS-SIGN": signature,
            "ACCESS-TIMESTAMP": timestamp,
            "ACCESS-PASSPHRASE": phrase,
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )

    try:

        with urllib.request.urlopen(
            request,
            timeout=15,
        ) as response:

            raw = response.read().decode(
                "utf-8",
                errors="replace",
            )

    except urllib.error.HTTPError as exc:

        detail = exc.read().decode(
            "utf-8",
            errors="replace",
        )

        print(
            "UNIT 13 WEEX HTTP STATUS =",
            exc.code,
            flush=True,
        )

        print(
            "UNIT 13 WEEX HTTP RESPONSE =",
            detail,
            flush=True,
        )

        error = RuntimeError(
            "UNIT 13 WEEX HTTP "
            + str(exc.code)
            + ": "
            + detail
        )

        error.http_status = exc.code

        error.exchange_response = detail

        raise error from exc

    return json.loads(raw)


# ============================================================
# 13.6 UNIVERSAL ACTIVE SYMBOL HANDOVER
# NO HARDCODED MARKET OR DEMO SYMBOL
# ============================================================

def unit_13_14_active_symbols():

    exchange = (
        FRESH_RECONSTRUCTION_CONFIG["exchange"]
    )

    market = str(
        exchange["market_symbol"]
    ).strip().upper()

    demo = str(
        exchange["demo_order_symbol"]
    ).strip().upper()

    return market, demo


# ============================================================
# 13.7 CURRENT MARKET PRICE
# ============================================================

def unit_13_v4_mark_price():

    market_symbol, _ = (
        unit_13_14_active_symbols()
    )

    query = urllib.parse.urlencode({
        "symbol": market_symbol,
        "priceType": "MARK",
    })

    request = urllib.request.Request(

        UNIT13_V4_BASE
        + "/capi/v3/market/symbolPrice?"
        + query,

        method="GET",
    )

    with urllib.request.urlopen(
        request,
        timeout=15,
    ) as response:

        market = json.loads(
            response.read().decode("utf-8")
        )

    return Decimal(
        str(market["price"])
    )


# ============================================================
# 13.8 EXCHANGE RESPONSE RECORDS
# SUPPORT DIRECT AND WRAPPED RESPONSES
# ============================================================

def unit_13_response_records(response):

    if isinstance(response, list):

        return response

    if isinstance(response, dict):

        for key in (
            "data",
            "list",
            "rows",
            "records",
            "positions",
            "orders",
            "orderList",
        ):

            value = response.get(key)

            if isinstance(value, list):

                return value

            if isinstance(value, dict):

                try:

                    return (
                        unit_13_response_records(
                            value
                        )
                    )

                except ValueError:

                    continue

    raise ValueError(
        "UNIT 13 UNRECOGNIZED EXCHANGE RESPONSE: "
        + str(response)
    )


# ============================================================
# 13.9 CURRENT ACTIVE EXCHANGE POSITIONS
# INDEPENDENT LONG AND SHORT MANAGEMENT
# ============================================================

def unit_13_v4_positions():

    _, demo_symbol = (
        unit_13_14_active_symbols()
    )

    response = unit_13_v4_signed_request(
        "GET",
        UNIT13_V4_POSITION,
    )

    records = unit_13_response_records(
        response
    )

    return [
        position

        for position in records

        if str(
            position.get("symbol") or ""
        ).upper() == demo_symbol

        and Decimal(
            str(position.get("size") or 0)
        ) > 0
    ]


def unit_13_current_position(side):

    side = str(side).upper()

    positions = unit_13_v4_positions()

    return next(
        (
            position

            for position in positions

            if str(
                position.get("side") or ""
            ).upper() == side
        ),
        None,
    )


# ============================================================
# 13.10 EXCHANGE ORDER HISTORY
# ============================================================

def unit_13_v4_history(symbol):

    response = unit_13_v4_signed_request(
        "GET",
        UNIT13_V4_HISTORY,
        {
            "symbol": symbol,
            "limit": 500,
            "page": 0,
        },
    )

    return unit_13_response_records(
        response
    )


# ============================================================
# 13.11 DIRECT TP MARKET CLOSE EXECUTOR
#
# NO AVAILABLE BALANCE CHECK
# NO REQUIRED OPENING MARGIN CHECK
# NO UNIT 12 ENTRY ELIGIBILITY CHECK
# NO BOT_MODE CHECK
# NO HEDGE STAGE CHECK
# ============================================================

def unit_13_submit_close(
    symbol,
    side,
    quantity,
    client_id,
):

    side = str(side).upper()

    close_side = (
        "SELL"
        if side == "LONG"
        else "BUY"
    )

    payload = {

        "symbol": symbol,

        "side": close_side,

        "positionSide": side,

        "type": "MARKET",

        "quantity": unit_13_amount(
            quantity
        ),

        "newClientOrderId": client_id,
    }

    print(
        "UNIT 13 DIRECT CLOSE PAYLOAD =",
        payload,
        flush=True,
    )

    return unit_13_v4_signed_request(
        "POST",
        UNIT13_V4_ORDER,
        payload,
    )


# ============================================================
# 13.12 OUTSTANDING TP QUANTITY
# ACTUAL REMAINING POSITION QUANTITY
# ============================================================

def unit_13_remaining_quantity(
    planned,
    confirmed,
    active_size,
    step,
):

    planned = Decimal(str(planned))

    confirmed = Decimal(str(confirmed))

    active_size = Decimal(str(active_size))

    outstanding = max(
        Decimal("0"),
        planned - confirmed,
    )

    executable = min(
        outstanding,
        active_size,
    )

    return unit_13_floor(
        executable,
        step,
    )


# ============================================================
# 13.13 DIRECT EXCHANGE RESPONSE DETAILS
# NO ASSUMED FILLS
# ============================================================

def unit_13_response_details(response):

    record = (
        response
        if isinstance(response, dict)
        else {}
    )

    nested = record.get("data")

    if isinstance(nested, dict):

        details = dict(record)

        details.update(nested)

        record = details

    exchange_id = (
        record.get("orderId")
        or record.get("order_id")
    )

    status = str(
        record.get("status")
        or record.get("orderStatus")
        or ""
    ).upper()

    raw_filled = record.get(
        "executedQty"
    )

    if raw_filled is None:

        raw_filled = record.get(
            "filledQty"
        )

    filled = Decimal(
        str(raw_filled or 0)
    )

    if status == "REJECTED":

        execution_status = "REJECTED"

    elif status in (
        "CANCELED",
        "CANCELLED",
        "EXPIRED",
    ):

        execution_status = status

    elif status == "FILLED" and filled > 0:

        execution_status = "FILLED"

    elif filled > 0:

        execution_status = "PARTIALLY_FILLED"

    elif status == "FILLED":

        execution_status = (
            "FILL_QUANTITY_UNREPORTED"
        )

    elif exchange_id:

        execution_status = "ACKNOWLEDGED"

    else:

        execution_status = (
            "SUBMISSION_UNCERTAIN"
        )

    return {

        "order_id": exchange_id,

        "status": execution_status,

        "filled_quantity": str(filled),

        "exchange_status": status,

        "exchange_response": response,
    }


# ============================================================
# 13.14 BASE RESULT
# PRESERVE UNIT 12 AND UNIT 14 INTERFACES
# ============================================================

def unit_13_v4_base_result(
    unit_12_result,
    status,
    reason,
):

    unit_12_result = (
        unit_12_result or {}
    )

    return {

        "unit": 13,

        "version": UNIT13_V9_VERSION,

        "status": status,

        "reason": reason,

        "skip_reason": reason,

        "read_only": False,

        "unit_12_status":
            unit_12_result.get("status"),

        "active_position_exists": False,

        "position_exists": False,

        "active_position_count": 0,

        "position_results": [],

        "tp_management_required": False,

        "tp_execution_attempted": False,

        "tp_execution_completed": False,

        "tp_execution_results": [],

        "tp1_completed": False,

        "tp2_completed": False,

        "tp3_armed": False,

        "tp1_pending": False,

        "tp2_pending": False,

        "tp_history_unresolved": False,

        "tp_legacy_closures_unattributed": False,

        "tp1_verified_filled_quantity": "0",

        "tp2_verified_filled_quantity": "0",

        "tp_action": "NONE",

        "demo_order_executed": False,

        "sl_execution_attempted": False,

        "backup_execution_attempted": False,

        "real_submission_attempted": False,

        "exchange_write": False,

        "position_management_independent_of_bot_mode":
            True,
    }


# ============================================================
# END COMPLETE UNIT 13 V9
# PART 1 OF 3
# ZERO INDENTATION
# ============================================================

# ============================================================
# COMPLETE UNIT 13 V9
# PART 2 OF 3
# TRANSACTION DATABASE
# DIRECT TP EXECUTION AND FILL ACCOUNTING
# ZERO INDENTATION
# ============================================================

UNIT13_V9_DB_PATH = (
    "/var/data/unit13_execution_v8.sqlite3"
)


# ============================================================
# 13.15 SQLITE EXECUTION DATABASE
# ============================================================

def unit_13_db():

    directory = os.path.dirname(
        UNIT13_V9_DB_PATH
    )

    if directory:

        os.makedirs(
            directory,
            exist_ok=True,
        )

    db = sqlite3.connect(
        UNIT13_V9_DB_PATH,
        timeout=30,
    )

    db.row_factory = sqlite3.Row

    db.execute(
        "PRAGMA journal_mode=WAL"
    )

    db.execute("""
        CREATE TABLE IF NOT EXISTS unit13_tp_orders (
            client_id TEXT PRIMARY KEY,
            symbol TEXT NOT NULL,
            position_side TEXT NOT NULL,
            cycle_id TEXT NOT NULL,
            stage TEXT NOT NULL,
            quantity TEXT NOT NULL,
            filled_quantity TEXT NOT NULL DEFAULT '0',
            exchange_order_id TEXT,
            status TEXT NOT NULL,
            exchange_response TEXT,
            execution_error TEXT,
            created_at INTEGER NOT NULL,
            updated_at INTEGER NOT NULL
        )
    """)

    db.execute("""
        CREATE INDEX IF NOT EXISTS
        unit13_tp_cycle_index
        ON unit13_tp_orders (
            symbol,
            position_side,
            cycle_id,
            stage
        )
    """)

    db.execute("""
        CREATE INDEX IF NOT EXISTS
        unit13_exchange_order_index
        ON unit13_tp_orders (
            exchange_order_id
        )
    """)

    db.commit()

    return db


# ============================================================
# 13.16 INITIALIZE EXECUTION DATABASE
# PRESERVE CONFIRMED V8 TRANSACTIONS
# ============================================================

def unit_13_initialize_database():

    db = unit_13_db()

    db.close()

    print(
        "UNIT 13 EXECUTION DATABASE =",
        UNIT13_V9_DB_PATH,
        flush=True,
    )

    return True


# ============================================================
# 13.17 INDEPENDENT POSITION CYCLE IDENTITY
# ============================================================

def unit_13_cycle_id(position):

    symbol = str(
        position.get("symbol") or ""
    ).upper()

    side = str(
        position.get("side") or ""
    ).upper()

    position_id = str(
        position.get("id") or ""
    )

    opened_at = str(
        position.get("createdTime")
        or position.get("openTime")
        or ""
    )

    identity = (
        symbol
        + ":"
        + side
        + ":"
        + position_id
        + ":"
        + opened_at
    )

    return hashlib.sha256(
        identity.encode("utf-8")
    ).hexdigest()[:32]


# ============================================================
# 13.18 UNIQUE EXECUTION TRANSACTION ID
# ============================================================

def unit_13_new_client_id(stage):

    return (
        "FR13-"
        + str(stage)
        + "-"
        + uuid.uuid4().hex[:24]
    )


# ============================================================
# 13.19 RECORD DIRECT EXECUTION ATTEMPT
# ============================================================

def unit_13_record_order(
    symbol,
    side,
    cycle_id,
    stage,
    quantity,
    client_id,
):

    now = int(
        time.time() * 1000
    )

    db = unit_13_db()

    try:

        db.execute("""
            INSERT INTO unit13_tp_orders (
                client_id,
                symbol,
                position_side,
                cycle_id,
                stage,
                quantity,
                filled_quantity,
                exchange_order_id,
                status,
                created_at,
                updated_at
            )
            VALUES (
                ?, ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?
            )
        """, (
            client_id,
            str(symbol).upper(),
            str(side).upper(),
            cycle_id,
            stage,
            unit_13_amount(quantity),
            "0",
            None,
            "SUBMITTING",
            now,
            now,
        ))

        db.commit()

    finally:

        db.close()

    return client_id


# ============================================================
# 13.20 UPDATE ACTUAL TRANSACTION OUTCOME
# CONFIRMED FILL IS CUMULATIVE
# ============================================================

def unit_13_update_order(
    client_id,
    status,
    exchange_order_id=None,
    filled_quantity=None,
    exchange_response=None,
    execution_error=None,
):

    db = unit_13_db()

    try:

        previous = db.execute("""
            SELECT *
            FROM unit13_tp_orders
            WHERE client_id = ?
        """, (
            client_id,
        )).fetchone()

        if previous is None:

            raise RuntimeError(
                "UNIT 13 TRANSACTION NOT FOUND: "
                + str(client_id)
            )

        previous_fill = Decimal(
            str(
                previous["filled_quantity"]
                or 0
            )
        )

        confirmed = previous_fill

        if filled_quantity is not None:

            confirmed = max(
                previous_fill,
                Decimal(
                    str(filled_quantity)
                ),
            )

        final_status = str(
            status
        ).upper()

        if (
            previous["status"] == "FILLED"
            and previous_fill >= Decimal(
                previous["quantity"]
            )
        ):

            final_status = "FILLED"

        response_text = (
            json.dumps(
                exchange_response,
                default=str,
            )
            if exchange_response is not None
            else None
        )

        updated_at = (
            int(time.time() * 1000)
            if (
                confirmed != previous_fill
                or final_status != previous["status"]
            )
            else previous["updated_at"]
        )

        db.execute("""
            UPDATE unit13_tp_orders

            SET status = ?,

                exchange_order_id = COALESCE(
                    ?,
                    exchange_order_id
                ),

                filled_quantity = ?,

                exchange_response = COALESCE(
                    ?,
                    exchange_response
                ),

                execution_error = ?,

                updated_at = ?

            WHERE client_id = ?
        """, (

            final_status,

            (
                str(exchange_order_id)
                if exchange_order_id is not None
                else None
            ),

            unit_13_amount(confirmed),

            response_text,

            (
                str(execution_error)
                if execution_error is not None
                else None
            ),

            updated_at,

            client_id,
        ))

        db.commit()

    finally:

        db.close()


# ============================================================
# 13.21 READ INDEPENDENT TP TRANSACTIONS
# ============================================================

def unit_13_read_orders(
    symbol,
    side,
    cycle_id,
    stage=None,
):

    db = unit_13_db()

    try:

        sql = """
            SELECT *
            FROM unit13_tp_orders
            WHERE symbol = ?
            AND position_side = ?
            AND cycle_id = ?
        """

        arguments = [
            str(symbol).upper(),
            str(side).upper(),
            cycle_id,
        ]

        if stage is not None:

            sql += " AND stage = ?"

            arguments.append(stage)

        sql += """
            ORDER BY created_at, client_id
        """

        rows = db.execute(
            sql,
            arguments,
        ).fetchall()

        return [
            dict(row)
            for row in rows
        ]

    finally:

        db.close()


def unit_13_read_transaction(client_id):

    db = unit_13_db()

    try:

        row = db.execute("""
            SELECT *
            FROM unit13_tp_orders
            WHERE client_id = ?
        """, (
            client_id,
        )).fetchone()

        return (
            dict(row)
            if row is not None
            else None
        )

    finally:

        db.close()


# ============================================================
# 13.22 EXCHANGE TERMINAL TRANSACTION STATES
# STATUS CLASSIFICATION ONLY
# ============================================================

def unit_13_terminal_status(status):

    return str(status).upper() in (
        "FILLED",
        "CANCELED",
        "CANCELLED",
        "EXPIRED",
        "REJECTED",
        "PARTIAL_TERMINAL",
        "TERMINAL_UNFILLED",
    )


# ============================================================
# 13.23 FIND ACTUAL EXCHANGE TRANSACTION
# ============================================================

def unit_13_find_history_order(
    order,
    history,
):

    client_id = str(
        order.get("client_id") or ""
    )

    exchange_id = str(
        order.get("exchange_order_id")
        or ""
    )

    matches = []

    for record in history:

        if not isinstance(record, dict):

            continue

        record_client = str(
            record.get("clientOrderId")
            or record.get("newClientOrderId")
            or ""
        )

        record_id = str(
            record.get("orderId")
            or ""
        )

        client_match = bool(
            client_id
            and record_client == client_id
        )

        exchange_match = bool(
            exchange_id
            and record_id == exchange_id
        )

        if not (
            client_match
            or exchange_match
        ):

            continue

        if (
            exchange_id
            and record_id
            and exchange_id != record_id
        ):

            continue

        if (
            client_id
            and record_client
            and client_id != record_client
        ):

            continue

        record_symbol = str(
            record.get("symbol") or ""
        ).upper()

        record_side = str(
            record.get("positionSide") or ""
        ).upper()

        if (
            record_symbol
            and record_symbol != order["symbol"]
        ):

            continue

        if (
            record_side
            and record_side
            != order["position_side"]
        ):

            continue

        matches.append(record)

    if not matches:

        return None

    def history_priority(record):

        quantity = record.get(
            "executedQty"
        )

        if quantity is None:

            quantity = record.get(
                "filledQty"
            )

        return (
            Decimal(
                str(quantity or 0)
            ),
            int(
                record.get("updateTime")
                or record.get("createdTime")
                or 0
            ),
        )

    return max(
        matches,
        key=history_priority,
    )


# ============================================================
# 13.24 RECONCILE ACTUAL EXCHANGE FILL
# ============================================================

def unit_13_reconcile_order(
    order,
    history,
):

    record = unit_13_find_history_order(
        order,
        history,
    )

    if record is None:

        return order

    details = unit_13_response_details(
        record
    )

    previous = Decimal(
        str(
            order.get("filled_quantity")
            or 0
        )
    )

    confirmed = max(
        previous,
        Decimal(
            details["filled_quantity"]
        ),
    )

    requested = Decimal(
        str(order["quantity"])
    )

    status = details["status"]

    exchange_status = details[
        "exchange_status"
    ]

    if confirmed >= requested:

        status = "FILLED"

    elif exchange_status in (
        "CANCELED",
        "CANCELLED",
        "EXPIRED",
        "REJECTED",
    ):

        status = (
            "PARTIAL_TERMINAL"
            if confirmed > 0
            else exchange_status
        )

    elif exchange_status == "FILLED":

        status = (
            "FILL_QUANTITY_UNREPORTED"
        )

    elif confirmed > 0:

        status = "PARTIALLY_FILLED"

    exchange_id = (
        details.get("order_id")
        or order.get("exchange_order_id")
    )

    unit_13_update_order(
        order["client_id"],
        status,
        exchange_id,
        confirmed,
        exchange_response=record,
    )

    return unit_13_read_transaction(
        order["client_id"]
    )


# ============================================================
# 13.25 INDEPENDENT TP CYCLE ACCOUNTING
# PENDING STATUS IS TRANSACTION INFORMATION
# ============================================================

def unit_13_reconcile_cycle(
    symbol,
    side,
    cycle_id,
    history=None,
):

    history_error = None

    if history is None:

        try:

            history = unit_13_v4_history(
                symbol
            )

        except Exception as exc:

            history = []

            history_error = str(exc)

            print(
                "UNIT 13 HISTORY RESPONSE =",
                history_error,
                flush=True,
            )

    orders = unit_13_read_orders(
        symbol,
        side,
        cycle_id,
    )

    totals = {
        "TP1": Decimal("0"),
        "TP2": Decimal("0"),
    }

    pending = {
        "TP1": False,
        "TP2": False,
    }

    unresolved_quantity = {
        "TP1": Decimal("0"),
        "TP2": Decimal("0"),
    }

    reconciled = []

    counted_exchange_ids = set()

    for order in orders:

        try:

            order = unit_13_reconcile_order(
                order,
                history,
            )

        except Exception as exc:

            print(
                "UNIT 13 TRANSACTION "
                "RECONCILIATION ERROR =",
                str(exc),
                flush=True,
            )

        reconciled.append(order)

        stage = order["stage"]

        if stage not in totals:

            continue

        exchange_id = str(
            order.get("exchange_order_id")
            or ""
        )

        if exchange_id:

            if exchange_id in counted_exchange_ids:

                continue

            counted_exchange_ids.add(
                exchange_id
            )

        confirmed = Decimal(
            str(
                order.get("filled_quantity")
                or 0
            )
        )

        totals[stage] += confirmed

        if not unit_13_terminal_status(
            order["status"]
        ):

            pending[stage] = True

            outstanding = max(
                Decimal("0"),
                Decimal(
                    order["quantity"]
                ) - confirmed,
            )

            unresolved_quantity[stage] += (
                outstanding
            )

    return {

        "filled": totals,

        "pending": pending,

        "unresolved_quantity":
            unresolved_quantity,

        "orders": reconciled,

        "history_error": history_error,
    }


# ============================================================
# 13.26 CLASSIFY EXCHANGE SUBMISSION ERROR
# ============================================================

def unit_13_submission_error(exc):

    http_status = getattr(
        exc,
        "http_status",
        None,
    )

    raw_response = getattr(
        exc,
        "exchange_response",
        None,
    )

    response = raw_response

    if isinstance(raw_response, str):

        try:

            response = json.loads(
                raw_response
            )

        except (
            ValueError,
            TypeError,
        ):

            response = raw_response

    explicit_rejection = False

    if isinstance(response, dict):

        details = unit_13_response_details(
            response
        )

        explicit_rejection = (
            details["status"] == "REJECTED"
        )

    if http_status in (
        400,
        401,
        403,
        404,
        405,
        422,
        429,
    ):

        explicit_rejection = True

    status = (
        "REJECTED"
        if explicit_rejection
        else "SUBMISSION_UNCERTAIN"
    )

    return {

        "status": status,

        "http_status": http_status,

        "exchange_response": response,

        "error": str(exc),
    }


# ============================================================
# 13.27 DIRECT TP EXECUTION
#
# NO AVAILABLE FUND CHECK
# NO HEDGE COMPLETION CHECK
# NO BOT_MODE CHECK
# NO ENTRY ELIGIBILITY CHECK
# NO GLOBAL PENDING TRANSACTION CHECK
# ============================================================

def unit_13_execute_tp(
    symbol,
    side,
    cycle_id,
    stage,
    quantity,
):

    quantity = Decimal(
        str(quantity)
    )

    client_id = unit_13_new_client_id(
        stage
    )

    unit_13_record_order(
        symbol,
        side,
        cycle_id,
        stage,
        quantity,
        client_id,
    )

    print(
        "UNIT 13 TP SUBMISSION =",
        stage,
        flush=True,
    )

    print(
        "UNIT 13 TP POSITION SIDE =",
        side,
        flush=True,
    )

    print(
        "UNIT 13 TP QUANTITY =",
        quantity,
        flush=True,
    )

    print(
        "UNIT 13 TP CLIENT ID =",
        client_id,
        flush=True,
    )

    execution_error = None

    exchange_response = None

    exchange_id = None

    confirmed = Decimal("0")

    status = "SUBMISSION_UNCERTAIN"

    try:

        reply = unit_13_submit_close(
            symbol,
            side,
            quantity,
            client_id,
        )

        exchange_response = reply

        details = unit_13_response_details(
            reply
        )

        status = details["status"]

        exchange_id = details["order_id"]

        confirmed = Decimal(
            details["filled_quantity"]
        )

        if confirmed >= quantity:

            status = "FILLED"

        elif (
            status == "FILLED"
            and confirmed < quantity
        ):

            status = (
                "FILL_QUANTITY_UNREPORTED"
            )

    except Exception as exc:

        failure = unit_13_submission_error(
            exc
        )

        status = failure["status"]

        exchange_response = failure[
            "exchange_response"
        ]

        execution_error = failure["error"]

    unit_13_update_order(
        client_id,
        status,
        exchange_id,
        confirmed,
        exchange_response=exchange_response,
        execution_error=execution_error,
    )

    print(
        "UNIT 13 TP EXCHANGE RESPONSE =",
        exchange_response,
        flush=True,
    )

    if execution_error:

        print(
            "UNIT 13 TP EXECUTION ERROR =",
            execution_error,
            flush=True,
        )

    # --------------------------------------------------------
    # IMMEDIATE FILL ACCOUNTING
    # HISTORY FAILURE DOES NOT ERASE CONFIRMED EXECUTION
    # --------------------------------------------------------

    try:

        history = unit_13_v4_history(
            symbol
        )

        current = unit_13_read_transaction(
            client_id
        )

        current = unit_13_reconcile_order(
            current,
            history,
        )

    except Exception as exc:

        print(
            "UNIT 13 TP HISTORY RESPONSE =",
            str(exc),
            flush=True,
        )

        current = unit_13_read_transaction(
            client_id
        )

    confirmed = Decimal(
        str(
            current.get("filled_quantity")
            or 0
        )
    )

    exchange_id = current.get(
        "exchange_order_id"
    )

    status = current["status"]

    completed = (
        confirmed >= quantity
    )

    outstanding = max(
        Decimal("0"),
        quantity - confirmed,
    )

    print(
        "UNIT 13 TP CONFIRMED FILL =",
        confirmed,
        flush=True,
    )

    print(
        "UNIT 13 TP OUTSTANDING QUANTITY =",
        outstanding,
        flush=True,
    )

    print(
        "UNIT 13 TP TRANSACTION STATUS =",
        status,
        flush=True,
    )

    print(
        "UNIT 13 TP EXCHANGE ORDER ID =",
        exchange_id,
        flush=True,
    )

    return {

        "symbol": symbol,

        "position_side": side,

        "cycle_id": cycle_id,

        "stage": stage,

        "client_id": client_id,

        "order_id": exchange_id,

        "status": status,

        "attempted": True,

        "completed": completed,

        "requested_quantity":
            unit_13_amount(quantity),

        "filled_quantity":
            unit_13_amount(confirmed),

        "remaining_quantity":
            unit_13_amount(outstanding),

        "exchange_write": bool(
            exchange_id
            or confirmed > 0
        ),

        "submission_uncertain": (
            not unit_13_terminal_status(
                status
            )
            and not completed
        ),

        "retry_available": bool(
            outstanding > 0
            and unit_13_terminal_status(
                status
            )
        ),

        "exchange_response":
            exchange_response,

        "error": execution_error,
    }


# ============================================================
# 13.28 SHARED CONFIRMED TP TRANSACTIONS
# UNIT 14 RECOVERY ACCOUNTING INTERFACE
# ============================================================

def unit_13_confirmed_transactions(
    symbol,
    side=None,
    cycle_id=None,
    since_ms=None,
    until_ms=None,
):

    db = unit_13_db()

    try:

        sql = """
            SELECT *
            FROM unit13_tp_orders
            WHERE symbol = ?
        """

        arguments = [
            str(symbol).upper()
        ]

        if side is not None:

            sql += """
                AND position_side = ?
            """

            arguments.append(
                str(side).upper()
            )

        if cycle_id is not None:

            sql += """
                AND cycle_id = ?
            """

            arguments.append(
                cycle_id
            )

        if since_ms is not None:

            sql += """
                AND updated_at >= ?
            """

            arguments.append(
                int(since_ms)
            )

        if until_ms is not None:

            sql += """
                AND updated_at <= ?
            """

            arguments.append(
                int(until_ms)
            )

        sql += """
            ORDER BY created_at, client_id
        """

        rows = db.execute(
            sql,
            arguments,
        ).fetchall()

        transactions = []

        counted = set()

        for row in rows:

            record = dict(row)

            filled = Decimal(
                str(
                    record["filled_quantity"]
                    or 0
                )
            )

            if filled <= 0:

                continue

            identity = (
                record.get(
                    "exchange_order_id"
                )
                or record["client_id"]
            )

            if identity in counted:

                continue

            counted.add(identity)

            transactions.append({

                "source_unit": 13,

                "symbol":
                    record["symbol"],

                "position_side":
                    record["position_side"],

                "cycle_id":
                    record["cycle_id"],

                "action":
                    record["stage"],

                "client_id":
                    record["client_id"],

                "order_id":
                    record["exchange_order_id"],

                "requested_quantity":
                    record["quantity"],

                "confirmed_quantity":
                    unit_13_amount(filled),

                "status":
                    record["status"],

                "created_at":
                    record["created_at"],

                "updated_at":
                    record["updated_at"],
            })

        return transactions

    finally:

        db.close()


# ============================================================
# 13.29 SHARED TP CLOSURE QUANTITY
# ============================================================

def unit_13_confirmed_close_quantity(
    symbol,
    side,
    cycle_id=None,
    since_ms=None,
    until_ms=None,
):

    transactions = (
        unit_13_confirmed_transactions(
            symbol,
            side=side,
            cycle_id=cycle_id,
            since_ms=since_ms,
            until_ms=until_ms,
        )
    )

    total = sum(
        (
            Decimal(
                item["confirmed_quantity"]
            )
            for item in transactions
        ),
        Decimal("0"),
    )

    return {

        "symbol": symbol,

        "position_side": side,

        "cycle_id": cycle_id,

        "confirmed_close_quantity":
            unit_13_amount(total),

        "transaction_count":
            len(transactions),

        "transactions":
            transactions,
    }


# ============================================================
# 13.30 TRANSACTION ACCOUNTING HANDOVER
# NO EXECUTION AUTHORIZATION FIELD
# NO OWNERSHIP LOCK
# ============================================================

def unit_13_transaction_handover(
    symbol,
    side,
    cycle_id,
):

    reconciliation = (
        unit_13_reconcile_cycle(
            symbol,
            side,
            cycle_id,
        )
    )

    confirmed = reconciliation[
        "filled"
    ]

    return {

        "symbol": symbol,

        "position_side": side,

        "cycle_id": cycle_id,

        "tp1_confirmed_quantity":
            unit_13_amount(
                confirmed["TP1"]
            ),

        "tp2_confirmed_quantity":
            unit_13_amount(
                confirmed["TP2"]
            ),

        "total_tp_confirmed_quantity":
            unit_13_amount(
                confirmed["TP1"]
                + confirmed["TP2"]
            ),

        "tp1_pending":
            reconciliation["pending"]["TP1"],

        "tp2_pending":
            reconciliation["pending"]["TP2"],

        "transactions":
            unit_13_confirmed_transactions(
                symbol,
                side=side,
                cycle_id=cycle_id,
            ),

        "history_error":
            reconciliation["history_error"],
    }


# ============================================================
# END COMPLETE UNIT 13 V9
# PART 2 OF 3
# ZERO INDENTATION
# ============================================================

# ============================================================
# COMPLETE UNIT 13 V9
# PART 3 OF 3
# INDEPENDENT TP EXECUTION
# PERSISTENT TP ACTIVATION
# EXISTING AND NEW POSITION MANAGEMENT
# UNIT 14 HANDOVER
# ZERO INDENTATION
# ============================================================


# ============================================================
# 13.31 POSITION AND STRATEGY DETAILS
# ============================================================

def unit_13_position_details(
    config,
    position,
):

    D = unit_13_v4_D

    strategy = config.get("strategy", {})
    precision = config.get("market_precision", {})

    _, symbol = unit_13_14_active_symbols()

    side = str(position["side"]).upper()

    size = D(position["size"])

    leverage = D(position["leverage"])

    entry = D(position["openValue"]) / size

    cumulative_open = max(
        size,
        D(position.get("cumOpenSize") or size),
    )

    cumulative_close = D(
        position.get("cumCloseSize") or 0
    )

    step = D(precision["quantity_step"])

    minimum = D(precision["minimum_quantity"])

    price_step = D(precision["price_step"])

    pct1 = D(
        strategy.get("tp1_allocation_percent", 10)
    )

    pct2 = D(
        strategy.get("tp2_allocation_percent", 20)
    )

    pct3 = Decimal("100") - pct1 - pct2

    tp1_floor = D(
        strategy.get(
            "tp1_net_roi_floor_percent", 20
        )
    )

    tp2_floor = D(
        strategy.get(
            "tp2_net_roi_floor_percent", 40
        )
    )

    fee = D(
        strategy.get(
            "futures_taker_fee_percent", "0.08"
        )
    )

    trail_ref = D(
        strategy.get(
            "tp3_trailing_reference_percent", "0.20"
        )
    )

    trail_min = D(
        strategy.get(
            "tp3_trailing_min_percent", "0.10"
        )
    )

    trail_max = D(
        strategy.get(
            "tp3_trailing_max_percent", "0.40"
        )
    )

    q1, q2, q3 = unit_13_v4_allocation(
        cumulative_open,
        step,
        pct1,
        pct2,
        minimum=minimum,
    )

    t1, t2 = unit_13_v4_targets(
        entry,
        leverage,
        side,
        price_step,
        tp1_floor,
        tp2_floor,
        fee,
    )

    return {
        "symbol": symbol,
        "side": side,
        "cycle_id": unit_13_cycle_id(position),
        "size": size,
        "entry": entry,
        "leverage": leverage,
        "cumulative_open": cumulative_open,
        "cumulative_close": cumulative_close,
        "step": step,
        "minimum": minimum,
        "price_step": price_step,
        "pct1": pct1,
        "pct2": pct2,
        "pct3": pct3,
        "tp1_floor": tp1_floor,
        "tp2_floor": tp2_floor,
        "fee": fee,
        "q1": q1,
        "q2": q2,
        "q3": q3,
        "t1": t1,
        "t2": t2,
        "trail_ref": trail_ref,
        "trail_min": trail_min,
        "trail_max": trail_max,
    }


# ============================================================
# 13.32 TP STAGE COMPLETION
# ACTUAL CONFIRMED QUANTITY
# ============================================================

# ============================================================
# 13.32 ACTUAL TP EXECUTION COMPLETION
# ZERO ALLOCATION IS NOT EXECUTION
# ============================================================

def unit_13_stage_completed(
    planned,
    confirmed,
):

    planned = Decimal(str(planned))

    confirmed = Decimal(str(confirmed))

    return (
        planned > Decimal("0")
        and confirmed >= planned
    )


# ============================================================
# 13.33 CURRENT POSITION QUANTITY
# ============================================================

def unit_13_active_size(
    side,
    cycle_id=None,
):

    current = unit_13_current_position(side)

    if current is None:

        return Decimal("0")

    if cycle_id is not None:

        current_cycle = unit_13_cycle_id(current)

        if current_cycle != cycle_id:

            print(
                "UNIT 13 POSITION CYCLE CHANGED =",
                current_cycle,
                flush=True,
            )

            return Decimal("0")

    return Decimal(
        str(current.get("size") or 0)
    )


# ============================================================
# 13.34 OUTSTANDING TP EXECUTION QUANTITY
#
# CORRECTION INCORPORATED
# NO UNRESOLVED QUANTITY RESERVATION
# NO AVAILABLE BALANCE REQUIREMENT
# ============================================================

def unit_13_execute_stage(
    details,
    stage,
    mark,
    reconciliation,
):

    D = unit_13_v4_D

    symbol = details["symbol"]
    side = details["side"]
    cycle_id = details["cycle_id"]
    step = details["step"]
    minimum = details["minimum"]

    if stage == "TP1":

        planned = details["q1"]
        target = details["t1"]

    else:

        planned = details["q2"]
        target = details["t2"]

    confirmed = reconciliation[
        "filled"
    ][stage]

    unresolved = reconciliation.get(
        "unresolved_quantity",
        {},
    ).get(
        stage,
        Decimal("0"),
    )

    reached = unit_13_target_reached(
        side,
        mark,
        target,
    )

    completed = unit_13_stage_completed(
        planned,
        confirmed,
    )

    outcome = {

        "stage": stage,

        "symbol": symbol,

        "position_side": side,

        "cycle_id": cycle_id,

        "target_price":
            unit_13_amount(target),

        "target_reached": reached,

        "planned_quantity":
            unit_13_amount(planned),

        "confirmed_quantity":
            unit_13_amount(confirmed),

        "unresolved_quantity":
            unit_13_amount(unresolved),

        "completed": completed,

        "attempted": False,

        "exchange_write": False,

        "status": "MONITORING",

        "execution": None,
    }

    # ZERO ALLOCATION IS NOT EXECUTION

    if planned <= 0:

        outcome["status"] = (
            "STAGE_NOT_ALLOCATED"
        )

        outcome["completed"] = False

        return outcome

    if completed:

        outcome["status"] = (
            "STAGE_COMPLETED"
        )

        return outcome

    # PERSISTENT EXECUTION ACTIVATION

    activated = unit_13_activate_stage(
        symbol,
        side,
        cycle_id,
        stage,
        reached or confirmed > 0 or unresolved > 0,
    )

    outcome["execution_activated"] = activated

    if not activated:

        outcome["status"] = (
            "TARGET_NOT_REACHED"
        )

        return outcome

    # CURRENT EXCHANGE POSITION

    active_size = unit_13_active_size(
        side,
        cycle_id,
    )

    outcome["active_size"] = (
        unit_13_amount(active_size)
    )

    if active_size <= 0:

        outcome["status"] = (
            "NO_REMAINING_POSITION"
        )

        return outcome

    # EXECUTABLE OUTSTANDING QUANTITY

    quantity = (
        unit_13_stage_executable_quantity(
            planned,
            confirmed,
            unresolved,
            active_size,
            step,
        )
    )

    outcome["executable_quantity"] = (
        unit_13_amount(quantity)
    )

    if quantity < minimum or quantity <= 0:

        outcome["status"] = (
            "BELOW_EXCHANGE_MINIMUM"
        )

        print(
            "UNIT 13",
            stage,
            "EXECUTABLE QUANTITY =",
            quantity,
            flush=True,
        )

        print(
            "UNIT 13",
            stage,
            "STATUS =",
            outcome["status"],
            flush=True,
        )

        return outcome

    # DIRECT EXCHANGE EXECUTION

    execution = unit_13_execute_tp(
        symbol,
        side,
        cycle_id,
        stage,
        quantity,
    )

    new_fill = D(
        execution.get(
            "filled_quantity",
            "0",
        )
    )

    confirmed += new_fill

    completed = unit_13_stage_completed(
        planned,
        confirmed,
    )

    outcome.update({

        "confirmed_quantity":
            unit_13_amount(confirmed),

        "completed": completed,

        "attempted": True,

        "exchange_write":
            execution.get(
                "exchange_write",
                False,
            ),

        "status":
            execution["status"],

        "execution":
            execution,
    })

    return outcome


def unit_13_stage_executable_quantity(
    planned,
    confirmed,
    unresolved,
    active_size,
    step,
):

    return unit_13_remaining_quantity(
        planned,
        confirmed,
        active_size,
        step,
    )


# ============================================================
# 13.35 PERSISTENT TP EXECUTION ACTIVATION
#
# REPLICATE BE-C AND TP3-C ACTIVATION MECHANISM
# INDEPENDENT LONG AND SHORT ACTIVATION
# INDEPENDENT TP1 AND TP2 ACTIVATION
# ============================================================

def unit_13_activate_stage(
    symbol,
    side,
    cycle_id,
    stage,
    reached,
):

    db = unit_13_db()

    try:

        db.execute("""
            CREATE TABLE IF NOT EXISTS
            unit13_tp_activation (

                symbol TEXT NOT NULL,

                side TEXT NOT NULL,

                cycle_id TEXT NOT NULL,

                stage TEXT NOT NULL,

                PRIMARY KEY (
                    symbol,
                    side,
                    cycle_id,
                    stage
                )
            )
        """)

        key = (
            symbol,
            side,
            cycle_id,
            stage,
        )

        if reached:

            db.execute("""
                INSERT OR IGNORE INTO
                unit13_tp_activation

                VALUES (?, ?, ?, ?)
            """, key)

        active = db.execute("""
            SELECT 1

            FROM unit13_tp_activation

            WHERE symbol = ?

            AND side = ?

            AND cycle_id = ?

            AND stage = ?
        """, key).fetchone()

        db.commit()

        return active is not None

    finally:

        db.close()


# ============================================================
# 13.35A INDEPENDENT TP STAGE EXECUTOR
#
# NO TP1 DEPENDENCY FOR TP2
# NO HEDGE COMPLETION DEPENDENCY
# NO AVAILABLE FUND RESTRICTION
# NO FRESH CROSSING AFTER ACTIVATION
# ============================================================

    if planned <= 0:

        outcome["status"] = (
            "STAGE_NOT_ALLOCATED"
        )

        outcome["completed"] = False

        return outcome

    if completed:

        outcome["status"] = (
            "STAGE_COMPLETED"
        )

        return outcome

    # --------------------------------------------------------
    # PERSISTENT ACTIVATION
    # --------------------------------------------------------

    activated = unit_13_activate_stage(
        symbol,
        side,
        cycle_id,
        stage,
        reached or confirmed > 0 or unresolved > 0,
    )

    outcome["execution_activated"] = activated

    print(
        "UNIT 13",
        stage,
        "EXECUTION ACTIVATED =",
        activated,
        flush=True,
    )

    if not activated:

        outcome["status"] = "TARGET_NOT_REACHED"

        return outcome

    # --------------------------------------------------------
    # ACTUAL REMAINING POSITION
    # --------------------------------------------------------

    active_size = unit_13_active_size(
        side,
        cycle_id,
    )

    outcome["active_size"] = (
        unit_13_amount(active_size)
    )

    if active_size <= 0:

        outcome["status"] = (
            "NO_REMAINING_POSITION"
        )

        return outcome

    # --------------------------------------------------------
    # PROGRESSIVE OUTSTANDING QUANTITY
    # --------------------------------------------------------

    quantity = unit_13_stage_executable_quantity(
        planned,
        confirmed,
        unresolved,
        active_size,
        step,
    )

    outcome["executable_quantity"] = (
        unit_13_amount(quantity)
    )

    print(
        "UNIT 13",
        stage,
        "PLANNED =", planned,
        "CONFIRMED =", confirmed,
        "ACTIVE SIZE =", active_size,
        "EXECUTABLE =", quantity,
        flush=True,
    )

    if quantity < minimum or quantity <= 0:

        outcome["status"] = (
            "BELOW_EXCHANGE_MINIMUM"
        )

        return outcome

    # --------------------------------------------------------
    # DIRECT EXCHANGE EXECUTION
    # --------------------------------------------------------

    execution = unit_13_execute_tp(
        symbol,
        side,
        cycle_id,
        stage,
        quantity,
    )

    new_fill = D(
        execution.get(
            "filled_quantity",
            "0",
        )
    )

    confirmed += new_fill

    completed = unit_13_stage_completed(
        planned,
        confirmed,
    )

    outcome.update({

        "confirmed_quantity":
            unit_13_amount(confirmed),

        "completed": completed,

        "attempted": True,

        "exchange_write":
            execution.get(
                "exchange_write",
                False,
            ),

        "status":
            execution["status"],

        "execution":
            execution,
    })

    return outcome


# ============================================================
# 13.36 POSITION PROFIT AND ROI
# ============================================================

def unit_13_position_profit(
    side,
    size,
    entry,
    mark,
    leverage,
    multiplier="1",
):

    D = unit_13_v4_D

    size = D(size)

    entry = D(entry)

    mark = D(mark)

    leverage = D(leverage)

    multiplier = D(multiplier)

    direction = (
        Decimal("1")
        if side == "LONG"
        else Decimal("-1")
    )

    unrealized_pnl = (
        (mark - entry)
        * size
        * multiplier
        * direction
    )

    margin = (
        entry
        * size
        * multiplier
        / leverage
    )

    roi = (
        unrealized_pnl
        / margin
        * Decimal("100")
        if margin > 0
        else Decimal("0")
    )

    return unrealized_pnl, roi


# ============================================================
# 13.37 MANAGE ONE ACTIVE POSITION
#
# TP1 AND TP2 CAN EXECUTE IN SAME SCAN
# TP3 HANDOVER INDEPENDENT OF HEDGE STATUS
# ============================================================

def unit_13_manage_position(
    config,
    unit_12_result,
    position,
    mark,
    history=None,
):

    D = unit_13_v4_D

    details = unit_13_position_details(
        config,
        position,
    )

    symbol = details["symbol"]

    side = details["side"]

    cycle_id = details["cycle_id"]

    entry = details["entry"]

    leverage = details["leverage"]

    q1 = details["q1"]

    q2 = details["q2"]

    q3 = details["q3"]

    t1 = details["t1"]

    t2 = details["t2"]

    mark = D(mark)

    reconciliation = unit_13_reconcile_cycle(
        symbol,
        side,
        cycle_id,
        history,
    )

    stage_results = []

    execution_results = []

    # --------------------------------------------------------
    # INDEPENDENT TP1 AND TP2 EXECUTION
    # --------------------------------------------------------

    for stage in ("TP1", "TP2"):

        try:

            stage_result = unit_13_execute_stage(
                details,
                stage,
                mark,
                reconciliation,
            )

            stage_results.append(stage_result)

            execution = stage_result.get("execution")

            if execution is not None:

                execution_results.append(execution)

                reconciliation = (
                    unit_13_reconcile_cycle(
                        symbol,
                        side,
                        cycle_id,
                    )
                )

        except Exception as exc:

            stage_results.append({

                "stage": stage,

                "status": "EXECUTION_ERROR",

                "error": str(exc),

                "exchange_write": False,
            })

            print(
                "UNIT 13",
                stage,
                "EXECUTION ERROR =",
                str(exc),
                flush=True,
            )

    # --------------------------------------------------------
    # FINAL CONFIRMED TRANSACTION ACCOUNTING
    # --------------------------------------------------------

    reconciliation = unit_13_reconcile_cycle(
        symbol,
        side,
        cycle_id,
    )

    tp1_filled = reconciliation["filled"]["TP1"]

    tp2_filled = reconciliation["filled"]["TP2"]

    pending = reconciliation["pending"]

    done1 = unit_13_stage_completed(
        q1,
        tp1_filled,
    )

    done2 = unit_13_stage_completed(
        q2,
        tp2_filled,
    )

    # --------------------------------------------------------
    # ACTUAL REMAINING EXCHANGE POSITION
    # --------------------------------------------------------

    current = unit_13_current_position(side)

    if (
        current is not None
        and unit_13_cycle_id(current) == cycle_id
    ):

        size = D(current["size"])

        current_entry = (
            D(current["openValue"]) / size
        )

        current_leverage = D(
            current["leverage"]
        )

    else:

        size = Decimal("0")

        current_entry = entry

        current_leverage = leverage

    reached1 = unit_13_target_reached(
        side,
        mark,
        t1,
    )

    reached2 = unit_13_target_reached(
        side,
        mark,
        t2,
    )

    # --------------------------------------------------------
    # TP3 ARMING
    # ACTUAL REMAINING POSITION
    # --------------------------------------------------------

    armed = bool(
        done1
        and done2
        and size > 0
    )

    # --------------------------------------------------------
    # POSITION PROFIT REPORT
    # --------------------------------------------------------

    multiplier = config.get(
        "market_precision",
        {},
    ).get(
        "contract_multiplier",
        "1",
    )

    unrealized_pnl, roi = unit_13_position_profit(
        side,
        size,
        current_entry,
        mark,
        current_leverage,
        multiplier,
    )

    # --------------------------------------------------------
    # EXECUTION STATUS
    # --------------------------------------------------------

    attempted = bool(execution_results)

    exchange_write = any(
        execution.get("exchange_write", False)
        for execution in execution_results
    )

    executed = any(
        D(
            execution.get("filled_quantity", "0")
        ) > 0
        for execution in execution_results
    )

    completed_execution = any(
        execution.get("completed", False)
        for execution in execution_results
    )

    actions = [
        execution["stage"]
        for execution in execution_results
    ]

    action = (
        "+".join(actions)
        if actions
        else "NONE"
    )

    status = "MONITORING"

    reason = "DYNAMIC_TP_TARGET_NOT_REACHED"

    if attempted:

        latest = execution_results[-1]

        status = (
            latest["stage"]
            + "_"
            + latest["status"]
        )

        reason = "EXCHANGE_EXECUTION_RESPONSE"

    elif reached1 or reached2:

        reason = "TP_TARGET_CONDITIONS_EVALUATED"

    if armed:

        status = "TP3_ARMED"

        reason = "DYNAMIC_TP3_RUNTIME_REQUIRED"

    if size <= 0:

        status = "POSITION_CLOSED"

        reason = "NO_REMAINING_CYCLE_POSITION"

    # --------------------------------------------------------
    # SHARED CONFIRMED TP TRANSACTIONS
    # --------------------------------------------------------

    transactions = unit_13_confirmed_transactions(
        symbol,
        side=side,
        cycle_id=cycle_id,
    )

    # --------------------------------------------------------
    # EXISTING UNIT 14 HANDOVER INTERFACE
    # --------------------------------------------------------

    result = unit_13_v4_base_result(
        unit_12_result,
        status,
        reason,
    )

    result.update({

        "symbol": symbol,

        "cycle_id": cycle_id,

        "position_side": side,

        "position_size":
            float(size),

        "active_position_exists":
            size > 0,

        "position_exists":
            size > 0,

        "tp_management_required":
            size > 0,

        "average_entry_price":
            float(current_entry),

        "position_entry_price":
            float(current_entry),

        "mark_price":
            float(mark),

        "position_mark_price":
            float(mark),

        "position_leverage":
            float(current_leverage),

        "position_unrealized_pnl":
            float(unrealized_pnl),

        "position_roi_percent":
            float(roi),

        "position_cumulative_open_quantity":
            float(details["cumulative_open"]),

        "position_cumulative_close_quantity":
            float(details["cumulative_close"]),

        "tp_target_allocation": [

            float(details["pct1"]),

            float(details["pct2"]),

            float(details["pct3"]),
        ],

        "tp1_target_price":
            float(t1),

        "tp2_target_price":
            float(t2),

        "tp1_quantity":
            float(q1),

        "tp2_quantity":
            float(q2),

        "tp3_quantity":
            float(size),

        "tp3_planned_quantity":
            float(q3),

        "tp1_verified_filled_quantity":
            unit_13_amount(tp1_filled),

        "tp2_verified_filled_quantity":
            unit_13_amount(tp2_filled),

        "tp1_completed":
            done1,

        "tp2_completed":
            done2,

        "tp3_armed":
            armed,

        "tp1_target_reached":
            reached1,

        "tp2_target_reached":
            reached2,

        "tp1_pending":
            pending["TP1"],

        "tp2_pending":
            pending["TP2"],

        "tp_history_unresolved":
            bool(
                pending["TP1"]
                or pending["TP2"]
            ),

        "tp_legacy_closures_unattributed":
            False,

        "tp1_unresolved_quantity":
            unit_13_amount(
                reconciliation[
                    "unresolved_quantity"
                ]["TP1"]
            ),

        "tp2_unresolved_quantity":
            unit_13_amount(
                reconciliation[
                    "unresolved_quantity"
                ]["TP2"]
            ),

        "tp3_trailing_percent":
            float(details["trail_ref"]),

        "tp3_trailing_reference_percent":
            float(details["trail_ref"]),

        "tp3_trailing_min_percent":
            float(details["trail_min"]),

        "tp3_trailing_max_percent":
            float(details["trail_max"]),

        "tp3_trailing_dynamic":
            True,

        "tp1_net_roi_floor_percent":
            float(details["tp1_floor"]),

        "tp2_net_roi_floor_percent":
            float(details["tp2_floor"]),

        "tp_action":
            action,

        "tp_execution_attempted":
            attempted,

        "tp_execution_completed":
            completed_execution,

        "tp_execution_results":
            execution_results,

        "tp_stage_results":
            stage_results,

        "tp_confirmed_transactions":
            transactions,

        "tp_total_confirmed_close_quantity":
            unit_13_amount(
                tp1_filled + tp2_filled
            ),

        "tp_history_error":
            reconciliation.get("history_error"),

        "demo_order_executed":
            executed,

        "exchange_write":
            exchange_write,

        "position_management_independent_of_bot_mode":
            True,

        "real_submission_attempted":
            False,
    })

    # --------------------------------------------------------
    # SINGLE EXECUTION REPORT INTERFACE
    # --------------------------------------------------------

    if execution_results:

        latest = execution_results[-1]

        result.update({

            "tp_order_id":
                latest.get("order_id"),

            "tp_client_order_id":
                latest.get("client_id"),

            "tp_close_quantity":
                latest.get(
                    "requested_quantity",
                    "0",
                ),

            "tp_execution_status":
                latest["status"],

            "tp_execution_filled_quantity":
                latest.get(
                    "filled_quantity",
                    "0",
                ),
        })

    # --------------------------------------------------------
    # EXECUTION LOG
    # --------------------------------------------------------

    diagnostics = (

        ("SYMBOL", symbol),

        ("POSITION SIDE", side),

        ("POSITION CYCLE", cycle_id),

        ("POSITION SIZE", size),

        ("ENTRY PRICE", current_entry),

        ("MARK PRICE", mark),

        ("LEVERAGE", current_leverage),

        ("TP ALLOCATION",
         result["tp_target_allocation"]),

        ("TP1 TARGET", t1),

        ("TP2 TARGET", t2),

        ("TP1 QUANTITY", q1),

        ("TP2 QUANTITY", q2),

        ("TP3 QUANTITY", size),

        ("TP1 TARGET REACHED", reached1),

        ("TP2 TARGET REACHED", reached2),

        ("TP1 VERIFIED FILLED", tp1_filled),

        ("TP2 VERIFIED FILLED", tp2_filled),

        ("TP1 COMPLETED", done1),

        ("TP2 COMPLETED", done2),

        ("TP3 ARMED", armed),

        ("TP ACTION", action),

        ("TP EXECUTION COUNT",
         len(execution_results)),

        ("STATUS", status),

        ("REASON", reason),

        ("EXCHANGE WRITE", exchange_write),
    )

    for name, value in diagnostics:

        print(
            "UNIT 13",
            name,
            "=",
            value,
            flush=True,
        )

    return result


# ============================================================
# 13.38 MAIN UNIT 13 EXECUTION
#
# MANAGE ALL ACTIVE LONG AND SHORT POSITIONS
# INDEPENDENT OF NEW ENTRY SIGNALS
# ============================================================

def fresh_reconstruction_unit_13(
    config,
    unit_12_result,
):

    print(
        "=" * 80,
        flush=True,
    )

    print(
        "UNIT 13 V9 DIRECT EXECUTION START",
        flush=True,
    )

    unit_13_initialize_database()

    positions = unit_13_v4_positions()

    if not positions:

        result = unit_13_v4_base_result(
            unit_12_result,
            "IDLE_NO_POSITION",
            "NO_ACTIVE_DEMO_POSITION",
        )

        print(
            "UNIT 13 ACTIVE POSITION COUNT = 0",
            flush=True,
        )

        print(
            "UNIT 13 STATUS = IDLE_NO_POSITION",
            flush=True,
        )

        return result

    _, symbol = unit_13_14_active_symbols()

    mark = unit_13_v4_mark_price()

    try:

        history = unit_13_v4_history(symbol)

    except Exception as exc:

        history = []

        print(
            "UNIT 13 HISTORY RESPONSE =",
            str(exc),
            flush=True,
        )

    results = []

    # --------------------------------------------------------
    # INDEPENDENT POSITION MANAGEMENT
    # --------------------------------------------------------

    for position in positions:

        try:

            result = unit_13_manage_position(
                config,
                unit_12_result,
                position,
                mark,
                history,
            )

        except Exception as exc:

            result = unit_13_v4_base_result(
                unit_12_result,
                "ERROR",
                str(exc),
            )

            result.update({

                "symbol": symbol,

                "cycle_id":
                    unit_13_cycle_id(position),

                "position_side":
                    str(
                        position.get("side") or ""
                    ).upper(),

                "position_size":
                    float(
                        position.get("size") or 0
                    ),

                "active_position_exists":
                    True,

                "position_exists":
                    True,

                "execution_error":
                    str(exc),
            })

            print(
                "UNIT 13 POSITION EXECUTION ERROR =",
                str(exc),
                flush=True,
            )

        results.append(result)

    # --------------------------------------------------------
    # PRESERVE SINGLE RESULT INTERFACE
    # INCLUDE ALL POSITION RESULTS
    # --------------------------------------------------------

    primary = next(

        (
            result
            for result in results
            if result.get("active_position_exists")
            and result.get("status") != "ERROR"
        ),

        results[0],
    )

    output = dict(primary)

    output["position_results"] = results

    output["active_position_count"] = sum(

        1

        for result in results

        if result.get("active_position_exists")
    )

    output["active_position_exists"] = bool(
        output["active_position_count"]
    )

    output["position_exists"] = (
        output["active_position_exists"]
    )

    output["exchange_write"] = any(

        result.get("exchange_write", False)

        for result in results
    )

    output["tp_execution_attempted"] = any(

        result.get(
            "tp_execution_attempted",
            False,
        )

        for result in results
    )

    output["tp_execution_completed"] = any(

        result.get(
            "tp_execution_completed",
            False,
        )

        for result in results
    )

    output["demo_order_executed"] = any(

        result.get(
            "demo_order_executed",
            False,
        )

        for result in results
    )

    output["tp_execution_results"] = [

        execution

        for result in results

        for execution in result.get(
            "tp_execution_results",
            [],
        )
    ]

    output["tp_confirmed_transactions"] = [

        transaction

        for result in results

        for transaction in result.get(
            "tp_confirmed_transactions",
            [],
        )
    ]

    output["tp_execution_count"] = len(
        output["tp_execution_results"]
    )

    print(
        "UNIT 13 ACTIVE POSITION COUNT =",
        output["active_position_count"],
        flush=True,
    )

    print(
        "UNIT 13 TOTAL TP EXECUTIONS =",
        output["tp_execution_count"],
        flush=True,
    )

    print(
        "UNIT 13 POSITION MANAGEMENT COMPLETE",
        flush=True,
    )

    print(
        "=" * 80,
        flush=True,
    )

    return output


# ============================================================
# 13.39 ORIGINAL HYBRID ADAPTER INTERFACE
# ============================================================

def fresh_unit_13_hybrid_adapter(
    config,
    unit_12_result,
):

    try:

        return fresh_reconstruction_unit_13(
            config,
            unit_12_result,
        )

    except Exception as exc:

        print(
            "UNIT 13 EXECUTION ERROR =",
            str(exc),
            flush=True,
        )

        result = unit_13_v4_base_result(
            unit_12_result,
            "ERROR",
            str(exc),
        )

        result["execution_error"] = str(exc)

        return result


# ============================================================
# 13.40 NONBLOCKING LOCAL DIAGNOSTICS
#
# DIAGNOSTICS DO NOT AUTHORIZE EXECUTION
# ============================================================

def unit_13_validation_v5():

    checks = {}

    D = unit_13_v4_D

    # --------------------------------------------------------
    # DATABASE INITIALIZATION
    # --------------------------------------------------------

    try:

        db = unit_13_db()

        db.close()

        checks["SQLITE"] = "PASS"

    except Exception as exc:

        checks["SQLITE"] = "FAIL: " + str(exc)

    # --------------------------------------------------------
    # TP ALLOCATION
    # --------------------------------------------------------

    try:

        allocation = unit_13_v4_allocation(
            D("12"),
            D("1"),
            10,
            20,
        )

        assert allocation == (
            D("1"),
            D("2"),
            D("9"),
        )

        checks["TP_ALLOCATION"] = "PASS"

    except Exception as exc:

        checks["TP_ALLOCATION"] = (
            "FAIL: " + str(exc)
        )

    # --------------------------------------------------------
    # LONG TARGET CALCULATION
    # --------------------------------------------------------

    try:

        t1, t2 = unit_13_v4_targets(
            D("100"),
            D("10"),
            "LONG",
            D("0.01"),
            D("20"),
            D("40"),
            D("0.08"),
        )

        assert t2 > t1 > D("100")

        checks["LONG_TP_TARGETS"] = "PASS"

    except Exception as exc:

        checks["LONG_TP_TARGETS"] = (
            "FAIL: " + str(exc)
        )

    # --------------------------------------------------------
    # SHORT TARGET CALCULATION
    # --------------------------------------------------------

    try:

        t1, t2 = unit_13_v4_targets(
            D("100"),
            D("10"),
            "SHORT",
            D("0.01"),
            D("20"),
            D("40"),
            D("0.08"),
        )

        assert t2 < t1 < D("100")

        checks["SHORT_TP_TARGETS"] = "PASS"

    except Exception as exc:

        checks["SHORT_TP_TARGETS"] = (
            "FAIL: " + str(exc)
        )

    # --------------------------------------------------------
    # INCLUSIVE TARGET CONDITIONS
    # --------------------------------------------------------

    try:

        assert unit_13_target_reached(
            "LONG",
            D("102"),
            D("102"),
        )

        assert unit_13_target_reached(
            "LONG",
            D("105"),
            D("102"),
        )

        assert unit_13_target_reached(
            "SHORT",
            D("98"),
            D("98"),
        )

        assert unit_13_target_reached(
            "SHORT",
            D("95"),
            D("98"),
        )

        checks["INCLUSIVE_TP_TARGETS"] = "PASS"

    except Exception as exc:

        checks["INCLUSIVE_TP_TARGETS"] = (
            "FAIL: " + str(exc)
        )

    # --------------------------------------------------------
    # OUTSTANDING QUANTITY WITHOUT RESERVATION
    # --------------------------------------------------------

    try:

        quantity = (
            unit_13_stage_executable_quantity(
                D("6"),
                D("2"),
                D("1"),
                D("10"),
                D("1"),
            )
        )

        assert quantity == D("4")

        checks["PARTIAL_FILL_ACCOUNTING"] = "PASS"

    except Exception as exc:

        checks["PARTIAL_FILL_ACCOUNTING"] = (
            "FAIL: " + str(exc)
        )

    # --------------------------------------------------------
    # ZERO ALLOCATION COMPLETION
    # --------------------------------------------------------

    try:

        assert not unit_13_stage_completed(
            D("0"),
            D("0"),
        )

        assert not unit_13_stage_completed(
            D("1"),
            D("0"),
        )

        assert unit_13_stage_completed(
            D("1"),
            D("1"),
        )

        assert unit_13_v4_allocation(
            D("9"),
            D("1"),
            10,
            20,
        ) == (
            D("1"),
            D("1"),
            D("7"),
        )

        checks["ZERO_ALLOCATION"] = "PASS"

    except Exception as exc:

        checks["ZERO_ALLOCATION"] = (
            "FAIL: " + str(exc)
        )

    # --------------------------------------------------------
    # DIAGNOSTIC REPORT
    # --------------------------------------------------------

    passed = all(
        value == "PASS"
        for value in checks.values()
    )

    for name, value in checks.items():

        print(
            "UNIT 13 TEST:",
            name,
            "=",
            value,
            flush=True,
        )

    print(
        "UNIT 13 LOCAL DIAGNOSTICS =",
        "PASS" if passed else "FAIL",
        flush=True,
    )

    return {

        "unit": 13,

        "version": "V9",

        "passed": passed,

        "checks": checks,
    }


# ============================================================
# 13.41 ORIGINAL INITIALIZATION AND HANDOVER VARIABLES
# ============================================================

FRESH_UNIT_13_VALIDATION_READY = (
    unit_13_validation_v5()
)

FRESH_RECONSTRUCTION_UNIT_13_RESULT = (
    fresh_unit_13_hybrid_adapter(
        FRESH_RECONSTRUCTION_CONFIG,
        FRESH_RECONSTRUCTION_UNIT_12_RESULT,
    )
)

print(
    "FRESH RECONSTRUCTION UNIT 13 V9 READY =",
    FRESH_UNIT_13_VALIDATION_READY,
    flush=True,
)


# ============================================================
# END COMPLETE UNIT 13 V9
# END PART 3 OF 3
# NEXT SECTION: UNIT 14
# ZERO INDENTATION
# ============================================================



