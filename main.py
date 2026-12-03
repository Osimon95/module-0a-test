
    
    
# ============================================================
# COMPLETE UNIT 13 V6
# PART 1 OF 3
# EXCHANGE COMMUNICATION AND TP CALCULATIONS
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


UNIT13_V4_BASE = "https://api-contract.weex.com"

UNIT13_V4_POSITION = "/capi/v3/sim/position/allPosition"

UNIT13_V4_ORDER = "/capi/v3/sim/order"

UNIT13_V4_HISTORY = "/capi/v3/sim/order/history"


# ============================================================
# DECIMAL AND QUANTITY HANDLING
# ============================================================

def unit_13_v4_D(
    value,
    name="NUMBER",
    allow_zero=False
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


# ============================================================
# STEP-AWARE TP ALLOCATION
# ============================================================

def unit_13_v4_allocation(
    total,
    step,
    pct1=10,
    pct2=20,
):

    total = Decimal(str(total))
    step = Decimal(str(step))

    pct1 = Decimal(str(pct1))
    pct2 = Decimal(str(pct2))
    pct3 = Decimal("100") - pct1 - pct2

    if not all(
        value.is_finite()
        for value in (
            total,
            step,
            pct1,
            pct2,
            pct3,
        )
    ):
        raise ValueError(
            "INVALID TP ALLOCATION NUMBER"
        )

    if step <= 0 or total < 0:
        raise ValueError(
            "INVALID TP QUANTITY OR STEP"
        )

    if min(pct1, pct2, pct3) <= 0:
        raise ValueError(
            "INVALID TP ALLOCATION PERCENT"
        )

    n = int(total / step)

    s1 = int(
        Decimal(n)
        * pct1
        / Decimal("100")
    )

    s2 = int(
        Decimal(n)
        * pct2
        / Decimal("100")
    )

    s3 = n - s1 - s2

    return (
        Decimal(s1) * step,
        Decimal(s2) * step,
        Decimal(s3) * step,
    )

# ============================================================
# NET ROI TARGET CALCULATION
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
    lev = D(leverage)
    ps = D(price_step)

    p1 = D(tp1_floor)
    p2 = D(tp2_floor)
    fee = D(taker_fee)

    fee_roi = Decimal(2) * fee * lev

    move1 = (p1 + fee_roi) / lev
    move2 = (p2 + fee_roi) / lev

    if side == "LONG":

        raw1 = entry * (
            1 + move1 / Decimal(100)
        )

        raw2 = entry * (
            1 + move2 / Decimal(100)
        )

        t1 = (
            raw1 / ps
        ).to_integral_value(
            rounding=ROUND_UP
        ) * ps

        t2 = (
            raw2 / ps
        ).to_integral_value(
            rounding=ROUND_UP
        ) * ps

        if t2 <= t1:

            t2 = t1 + ps

    else:

        raw1 = entry * (
            1 - move1 / Decimal(100)
        )

        raw2 = entry * (
            1 - move2 / Decimal(100)
        )

        t1 = (
            raw1 / ps
        ).to_integral_value(
            rounding=ROUND_DOWN
        ) * ps

        t2 = (
            raw2 / ps
        ).to_integral_value(
            rounding=ROUND_DOWN
        ) * ps

        if t2 >= t1:

            t2 = t1 - ps

    return t1, t2


# ============================================================
# DIRECT WEEX SIGNED REQUEST
# ORIGINAL AUTHENTICATION MECHANISM
# ============================================================

def unit_13_v4_signed_request(
    method,
    path,
    payload=None
):

    key = (
        os.getenv("WEEX_API_KEY")
    )

    secret = (
        os.getenv("WEEX_API_SECRET")
    )

    phrase = (
        os.getenv("WEEX_API_PASSPHRASE")
        
    )

    query = (
        urllib.parse.urlencode(payload)
        if method == "GET" and payload
        else ""
    )

    request_path = path + (
        "?" + query if query else ""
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
                errors="replace"
            )

    except urllib.error.HTTPError as exc:

        detail = exc.read().decode(
            "utf-8",
            errors="replace"
        )

        raise RuntimeError(
            "UNIT 13 WEEX HTTP "
            + str(exc.code)
            + ": "
            + detail
        ) from exc

    return json.loads(raw)


# ============================================================
# ACTIVE SYMBOL HANDOVER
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
# CURRENT MARKET PRICE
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

    return Decimal(str(market["price"]))


# ============================================================
# CURRENT EXCHANGE POSITIONS
# ============================================================

def unit_13_v4_positions():

    _, demo_symbol = (
        unit_13_14_active_symbols()
    )

    records = unit_13_v4_signed_request(
        "GET",
        UNIT13_V4_POSITION,
    )

    return [
        position
        for position in records
        if str(
            position.get("symbol", "")
        ).upper() == demo_symbol
        and Decimal(
            str(position.get("size") or 0)
        ) > 0
    ]


# ============================================================
# EXCHANGE ORDER HISTORY
# ============================================================

def unit_13_v4_history(symbol):

    return unit_13_v4_signed_request(
        "GET",
        UNIT13_V4_HISTORY,
        {
            "symbol": symbol,
            "limit": 500,
            "page": 0,
        }
    )


# ============================================================
# DIRECT TP MARKET CLOSE EXECUTOR
# ORIGINAL WEEX ORDER PAYLOAD
# ============================================================

def unit_13_submit_close(
    symbol,
    side,
    quantity,
    client_id,
):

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
        "quantity": format(
            Decimal(str(quantity)),
            "f"
        ),
        "newClientOrderId": client_id,
    }

    return unit_13_v4_signed_request(
        "POST",
        UNIT13_V4_ORDER,
        payload,
    )


# ============================================================
# BASE RESULT FOR EXISTING UNIT 14 INTERFACE
# ============================================================

def unit_13_v4_base_result(
    unit_12_result,
    status,
    reason
):

    return {
        "unit": 13,
        "status": status,
        "read_only": False,

        "unit_12_status":
            unit_12_result.get("status"),

        "active_position_exists": False,
        "position_exists": False,

        "tp_management_required": False,
        "tp_execution_attempted": False,
        "tp_execution_completed": False,

        "tp1_completed": False,
        "tp2_completed": False,
        "tp3_armed": False,

        "tp_history_unresolved": False,
        "tp_legacy_closures_unattributed": False,

        "sl_execution_attempted": False,
        "backup_execution_attempted": False,

        "real_submission_attempted": False,
        "exchange_write": False,

        "position_management_independent_of_bot_mode":
            True,

        "skip_reason": reason,
    }


# ============================================================
# END COMPLETE UNIT 13 V6 - PART 1 OF 3
# ZERO INDENTATION
# NEXT: SQLITE TRANSACTION RECORDS
# ============================================================


# ============================================================
# COMPLETE UNIT 13 V6
# PART 2 OF 3
# SQLITE TRANSACTIONS AND TP RECONCILIATION
# ZERO INDENTATION
# ============================================================

UNIT13_V6_DB_PATH = "/var/data/unit13_execution.sqlite3"


# ============================================================
# SQLITE CONNECTION AND TABLE
# ============================================================

def unit_13_db():

    directory = os.path.dirname(
        UNIT13_V6_DB_PATH
    )

    if directory:

        os.makedirs(
            directory,
            exist_ok=True
        )

    db = sqlite3.connect(
        UNIT13_V6_DB_PATH,
        timeout=30
    )

    db.row_factory = sqlite3.Row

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

    db.commit()

    return db


# ============================================================
# INDEPENDENT POSITION CYCLE IDENTITY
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
# UNIQUE ORDER ID FOR EACH EXECUTION ATTEMPT
# ============================================================

def unit_13_new_client_id(stage):

    return (
        "FR13-"
        + str(stage)
        + "-"
        + uuid.uuid4().hex[:24]
    )


# ============================================================
# READ EXISTING TP TRANSACTIONS
# ============================================================

def unit_13_read_orders(
    symbol,
    side,
    cycle_id,
    stage=None,
):

    db = unit_13_db()

    try:

        if stage is None:

            rows = db.execute("""
                SELECT *
                FROM unit13_tp_orders
                WHERE symbol = ?
                AND position_side = ?
                AND cycle_id = ?
                ORDER BY created_at
            """, (
                symbol,
                side,
                cycle_id,
            )).fetchall()

        else:

            rows = db.execute("""
                SELECT *
                FROM unit13_tp_orders
                WHERE symbol = ?
                AND position_side = ?
                AND cycle_id = ?
                AND stage = ?
                ORDER BY created_at
            """, (
                symbol,
                side,
                cycle_id,
                stage,
            )).fetchall()

        return [
            dict(row)
            for row in rows
        ]

    finally:

        db.close()


# ============================================================
# RECORD ACTUAL SUBMISSION INTENT
# NOT PRICE CROSSING
# ============================================================

def unit_13_record_order(
    symbol,
    side,
    cycle_id,
    stage,
    quantity,
    client_id,
):

    now = int(time.time() * 1000)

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
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            client_id,
            symbol,
            side,
            cycle_id,
            stage,
            str(quantity),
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
# UPDATE INDIVIDUAL TRANSACTION
# ============================================================

def unit_13_update_order(
    client_id,
    status,
    exchange_order_id=None,
    filled_quantity=None,
):

    db = unit_13_db()

    try:

        db.execute("""
            UPDATE unit13_tp_orders

            SET status = ?,

                exchange_order_id = COALESCE(
                    ?,
                    exchange_order_id
                ),

                filled_quantity = COALESCE(
                    ?,
                    filled_quantity
                ),

                updated_at = ?

            WHERE client_id = ?
        """, (
            str(status).upper(),

            (
                str(exchange_order_id)
                if exchange_order_id is not None
                else None
            ),

            (
                str(filled_quantity)
                if filled_quantity is not None
                else None
            ),

            int(time.time() * 1000),

            client_id,
        ))

        db.commit()

    finally:

        db.close()


# ============================================================
# EXCHANGE TERMINAL ORDER STATES
# ============================================================

def unit_13_terminal_status(status):

    return str(status).upper() in (
        "FILLED",
        "CANCELED",
        "CANCELLED",
        "EXPIRED",
        "REJECTED",
    )


# ============================================================
# FIND EXACT EXCHANGE TRANSACTION
# ============================================================

def unit_13_find_history_order(
    order,
    history,
):

    client_id = str(
        order.get("client_id") or ""
    )

    exchange_id = str(
        order.get("exchange_order_id") or ""
    )

    opposite = (
        "SELL"
        if order["position_side"] == "LONG"
        else "BUY"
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
            record.get("orderId") or ""
        )

        matched = (
            bool(exchange_id)
            and record_id == exchange_id
        ) or (
            bool(client_id)
            and record_client == client_id
        )

        if not matched:

            continue

        if str(
            record.get("symbol") or ""
        ).upper() != order["symbol"]:

            continue

        if str(
            record.get("positionSide") or ""
        ).upper() != order["position_side"]:

            continue

        if str(
            record.get("side") or ""
        ).upper() != opposite:

            continue

        matches.append(record)

    if not matches:

        return None

    return max(
        matches,
        key=lambda record: (
            Decimal(
                str(
                    record.get("executedQty")
                    or 0
                )
            ),
            int(
                record.get("updateTime")
                or record.get("createdTime")
                or 0
            )
        )
    )


# ============================================================
# RECONCILE ONE TP TRANSACTION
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

    status = str(
        record.get("status")
        or order["status"]
    ).upper()

    confirmed = Decimal(
        str(
            record.get("executedQty")
            or 0
        )
    )

    previous = Decimal(
        str(
            order.get("filled_quantity")
            or 0
        )
    )

    confirmed = max(
        confirmed,
        previous
    )

    exchange_id = (
        record.get("orderId")
        or order.get("exchange_order_id")
    )

    unit_13_update_order(
        order["client_id"],
        status,
        exchange_id,
        confirmed,
    )

    order.update({
        "status": status,
        "exchange_order_id": exchange_id,
        "filled_quantity": str(confirmed),
    })

    return order


# ============================================================
# RECONCILE CURRENT POSITION CYCLE
# ============================================================

def unit_13_reconcile_cycle(
    symbol,
    side,
    cycle_id,
    history=None,
):

    if history is None:

        history = unit_13_v4_history(
            symbol
        )

    orders = unit_13_read_orders(
        symbol,
        side,
        cycle_id,
    )

    totals = {
        "TP1": Decimal(0),
        "TP2": Decimal(0),
    }

    pending = {
        "TP1": False,
        "TP2": False,
    }

    for order in orders:

        order = unit_13_reconcile_order(
            order,
            history,
        )

        stage = order["stage"]

        if stage not in totals:

            continue

        totals[stage] += Decimal(
            str(
                order.get("filled_quantity")
                or 0
            )
        )

        if not unit_13_terminal_status(
            order["status"]
        ):

            pending[stage] = True

    return {
        "filled": totals,
        "pending": pending,
        "orders": orders,
    }


# ============================================================
# OUTSTANDING EXECUTABLE TP QUANTITY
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

    remaining = max(
        Decimal(0),
        planned - confirmed
    )

    remaining = min(
        remaining,
        active_size
    )

    return unit_13_floor(
        remaining,
        step
    )


# ============================================================
# DIRECT TP TRANSACTION EXECUTION
# ============================================================

def unit_13_execute_tp(
    symbol,
    side,
    cycle_id,
    stage,
    quantity,
):

    quantity = Decimal(str(quantity))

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
        flush=True
    )

    print(
        "UNIT 13 TP QUANTITY =",
        quantity,
        flush=True
    )

    print(
        "UNIT 13 TP CLIENT ID =",
        client_id,
        flush=True
    )

    try:

        reply = unit_13_submit_close(
            symbol,
            side,
            quantity,
            client_id,
        )

    except Exception as exc:

        unit_13_update_order(
            client_id,
            "ACK_UNKNOWN",
        )

        print(
            "UNIT 13 TP SUBMISSION RESPONSE =",
            str(exc),
            flush=True
        )

        return {
            "stage": stage,
            "client_id": client_id,
            "status": "ACK_UNKNOWN",
            "attempted": True,
            "completed": False,
            "filled_quantity": "0",
            "exchange_write": False,
            "error": str(exc),
        }

    exchange_id = None

    if isinstance(reply, dict):

        exchange_id = reply.get(
            "orderId"
        )

    if exchange_id:

        status = "ACKNOWLEDGED"

    elif (
        isinstance(reply, dict)
        and reply.get("success") is False
        and str(
            reply.get("status") or ""
        ).upper() == "REJECTED"
    ):

        status = "REJECTED"

    else:

        status = "ACK_UNKNOWN"

    unit_13_update_order(
        client_id,
        status,
        exchange_id,
    )

    print(
        "UNIT 13 TP RESPONSE =",
        reply,
        flush=True
    )

    try:

        history = unit_13_v4_history(
            symbol
        )

        orders = unit_13_read_orders(
            symbol,
            side,
            cycle_id,
            stage,
        )

        current = next(
            order
            for order in orders
            if order["client_id"] == client_id
        )

        current = unit_13_reconcile_order(
            current,
            history,
        )

        status = current["status"]

        confirmed = Decimal(
            str(
                current.get("filled_quantity")
                or 0
            )
        )

        exchange_id = current.get(
            "exchange_order_id"
        )

    except Exception as exc:

        confirmed = Decimal(0)

        print(
            "UNIT 13 TP RECONCILIATION RESPONSE =",
            str(exc),
            flush=True
        )

    completed = (
        confirmed >= quantity
    )

    print(
        "UNIT 13 TP CONFIRMED FILL =",
        confirmed,
        flush=True
    )

    print(
        "UNIT 13 TP TRANSACTION STATUS =",
        status,
        flush=True
    )

    return {
        "stage": stage,
        "client_id": client_id,
        "order_id": exchange_id,
        "status": status,
        "attempted": True,
        "completed": completed,
        "filled_quantity": str(confirmed),
        "exchange_write": bool(
            exchange_id or confirmed > 0
        ),
    }


# ============================================================
# END COMPLETE UNIT 13 V6 - PART 2 OF 3
# ZERO INDENTATION
# NEXT: MAIN EXECUTOR AND UNIT 14 HANDOVER
# ============================================================

# ============================================================
# COMPLETE UNIT 13 V6
# PART 3 OF 3
# MAIN TP EXECUTOR AND UNIT 14 HANDOVER
# ZERO INDENTATION
# ============================================================


# ============================================================
# MIGRATE EXISTING TP TRANSACTIONS
# PRESERVE PREVIOUS EXCHANGE-CONFIRMED FILLS
# ============================================================

def unit_13_import_legacy(
    position,
    symbol,
    side,
    cycle_id,
    entry,
    cum_open,
):

    from pathlib import Path

    root = Path("/var/data/unit13_tp")

    old_cycle = str(
        position.get("id")
        or (
            str(
                position.get("createdTime")
                or position.get("openTime")
                or ""
            )
            + ":"
            + str(entry)
            + ":"
            + str(cum_open)
        )
    )

    key = hashlib.sha256(
        (
            symbol
            + ":"
            + side
            + ":"
            + old_cycle
        ).encode()
    ).hexdigest()

    path = root / (key + ".json")

    if not path.exists():

        return

    with path.open("r") as handle:

        state = json.load(handle)

    db = unit_13_db()

    try:

        for stage, order in state.get(
            "orders", {}
        ).items():

            if stage not in ("TP1", "TP2"):

                continue

            client_id = order.get("client_id")

            if not client_id:

                continue

            now = int(time.time() * 1000)

            db.execute("""
                INSERT OR IGNORE INTO unit13_tp_orders (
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
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                client_id,
                symbol,
                side,
                cycle_id,
                stage,
                str(order["quantity"]),
                "0",
                order.get("order_id"),
                "ACK_UNKNOWN",
                int(
                    order.get("created_at_ms")
                    or now
                ),
                now,
            ))

        db.commit()

    finally:

        db.close()


# ============================================================
# MANAGE ONE ACTIVE POSITION
# ============================================================

def unit_13_manage_position(
    config,
    unit_12_result,
    position,
    mark,
    history,
):

    D = unit_13_v4_D

    strategy = config.get(
        "strategy", {}
    )

    precision = config.get(
        "market_precision", {}
    )

    _, symbol = unit_13_14_active_symbols()

    side = str(
        position["side"]
    ).upper()

    size = D(position["size"])

    leverage = D(
        position["leverage"]
    )

    entry = (
        D(position["openValue"])
        / size
    )

    cum_open = max(
        size,
        D(
            position.get("cumOpenSize")
            or size
        )
    )

    cum_close = D(
        position.get("cumCloseSize")
        or 0
    )

    step = D(
        precision["quantity_step"]
    )

    minimum = D(
        precision["minimum_quantity"]
    )

    price_step = D(
        precision["price_step"]
    )

    tp1_floor = D(
        strategy.get(
            "tp1_net_roi_floor_percent",
            20
        )
    )

    tp2_floor = D(
        strategy.get(
            "tp2_net_roi_floor_percent",
            40
        )
    )

    fee = D(
        strategy.get(
            "futures_taker_fee_percent",
            "0.08"
        )
    )

    pct1 = strategy.get(
        "tp1_allocation_percent",
        10
    )

    pct2 = strategy.get(
        "tp2_allocation_percent",
        20
    )

    pct3 = strategy.get(
        "tp3_allocation_percent",
        70
    )

    trail_ref = D(
        strategy.get(
            "tp3_trailing_reference_percent",
            "0.20"
        )
    )

    trail_min = D(
        strategy.get(
            "tp3_trailing_min_percent",
            "0.10"
        )
    )

    trail_max = D(
        strategy.get(
            "tp3_trailing_max_percent",
            "0.40"
        )
    )


    # ========================================================
    # TP QUANTITY AND TARGET CALCULATION
    # ========================================================

    q1, q2, q3 = unit_13_v4_allocation(
        cum_open,
        step,
        pct1,
        pct2,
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

    cycle_id = unit_13_cycle_id(
        position
    )


    # ========================================================
    # IMPORT EXISTING TRANSACTIONS
    # NO DELETION OF PREVIOUS RECORDS
    # ========================================================

    unit_13_import_legacy(
        position,
        symbol,
        side,
        cycle_id,
        entry,
        cum_open,
    )


    # ========================================================
    # RECONCILE EXCHANGE-CONFIRMED FILLS
    # ========================================================

    reconciliation = unit_13_reconcile_cycle(
        symbol,
        side,
        cycle_id,
        history,
    )

    filled = reconciliation["filled"]

    pending = reconciliation["pending"]

    tp1_filled = filled["TP1"]

    tp2_filled = filled["TP2"]

    done1 = (
        q1 > 0
        and tp1_filled > 0
        and tp1_filled >= q1
    )

    done2 = (
        q2 > 0
        and tp2_filled > 0
        and tp2_filled >= q2
    )


    # ========================================================
    # CURRENT MARKET TARGET CONDITIONS
    # PRICE CROSSING DOES NOT CONSUME STAGE
    # ========================================================

    reached1 = (
        mark >= t1
        if side == "LONG"
        else mark <= t1
    )

    reached2 = (
        mark >= t2
        if side == "LONG"
        else mark <= t2
    )

    action = "NONE"

    close_qty = Decimal(0)


    # ========================================================
    # TP1 EXECUTION SELECTION
    # ========================================================

    if (
        not done1
        and reached1
        and not pending["TP1"]
    ):

        action = "TP1"

        close_qty = unit_13_remaining_quantity(
            q1,
            tp1_filled,
            size,
            step,
        )


    # ========================================================
    # TP2 EXECUTION SELECTION
    # ========================================================

    elif (
        done1
        and not done2
        and reached2
        and not pending["TP2"]
    ):

        action = "TP2"

        close_qty = unit_13_remaining_quantity(
            q2,
            tp2_filled,
            size,
            step,
        )


    # ========================================================
    # EXECUTE SELECTED TP
    # ========================================================

    execution = None

    status = "MONITORING"

    reason = "DYNAMIC_TP_TARGET_NOT_REACHED"

    if action != "NONE":

        if close_qty >= minimum:

            execution = unit_13_execute_tp(
                symbol,
                side,
                cycle_id,
                action,
                close_qty,
            )

            confirmed = D(
                execution.get(
                    "filled_quantity",
                    "0"
                )
            )

            if action == "TP1":

                tp1_filled += confirmed

                done1 = (
                    q1 > 0
                    and tp1_filled > 0
                    and tp1_filled >= q1
                )

            elif action == "TP2":

                tp2_filled += confirmed

                done2 = (
                    q2 > 0
                    and tp2_filled > 0
                    and tp2_filled >= q2
                )

            pending[action] = (
                not unit_13_terminal_status(
                    execution["status"]
                )
            )

            size = max(
                Decimal(0),
                size - confirmed
            )

            if execution["status"] == "FILLED":

                status = action + "_FILLED"

                reason = "EXCHANGE_CONFIRMED_FILL"

            elif execution["status"] == "REJECTED":

                status = action + "_REJECTED"

                reason = "EXCHANGE_REJECTED_RETRY_ALLOWED"

            elif execution["status"] in (
                "CANCELED",
                "CANCELLED",
                "EXPIRED",
            ):

                status = action + "_RETRY_AVAILABLE"

                reason = "OUTSTANDING_QUANTITY_REMAINS"

            elif execution["status"] == "ACK_UNKNOWN":

                status = "TP_SUBMISSION_UNCERTAIN"

                reason = "AWAITING_ORDER_RECONCILIATION"

            else:

                status = "TP_ORDER_ACKNOWLEDGED"

                reason = "AWAITING_EXCHANGE_CONFIRMED_FILL"

        else:

            reason = (
                "TP_QUANTITY_BELOW_EXCHANGE_MINIMUM"
            )

    elif (
        pending["TP1"]
        or pending["TP2"]
    ):

        reason = "AWAITING_TP_ORDER_RECONCILIATION"


    # ========================================================
    # TP3 ARMING
    # NO LEGACY CLOSURE BLOCKER
    # ========================================================

    armed = bool(
        done1
        and done2
        and size > 0
        and q3 > 0
        and not pending["TP1"]
        and not pending["TP2"]
    )

    if armed:

        status = "TP3_ARMED"

        reason = "DYNAMIC_TP3_RUNTIME_REQUIRED"


    # ========================================================
    # POSITION PNL
    # ========================================================

    direction = (
        Decimal(1)
        if side == "LONG"
        else Decimal(-1)
    )

    unrealized_pnl = (
        (mark - entry)
        * size
        * direction
    )

    margin = (
        entry * size / leverage
    )

    roi = (
        unrealized_pnl
        / margin
        * Decimal(100)
        if margin > 0
        else Decimal(0)
    )


    # ========================================================
    # EXISTING UNIT 14 RESULT INTERFACE
    # ========================================================

    result = unit_13_v4_base_result(
        unit_12_result,
        status,
        reason,
    )

    result.update({

        "symbol": symbol,

        "cycle_id": cycle_id,

        "active_position_exists":
            size > 0,

        "position_exists":
            size > 0,

        "tp_management_required":
            size > 0,

        "position_side":
            side,

        "position_size":
            float(size),

        "average_entry_price":
            float(entry),

        "mark_price":
            float(mark),

        "position_entry_price":
            float(entry),

        "position_mark_price":
            float(mark),

        "position_leverage":
            float(leverage),

        "position_unrealized_pnl":
            float(unrealized_pnl),

        "position_unrealized_roi_percent":
            float(roi),

        "cumulative_open_quantity":
            str(cum_open),

        "cumulative_close_quantity":
            str(cum_close),

        "tp_target_allocation":
            "{}/{}/{}".format(
                pct1,
                pct2,
                pct3,
            ),

        "tp1_verified_filled_quantity":
            str(tp1_filled),

        "tp2_verified_filled_quantity":
            str(tp2_filled),

        "tp_history_unresolved":
            bool(
                pending["TP1"]
                or pending["TP2"]
            ),

        "tp1_pending":
            pending["TP1"],

        "tp2_pending":
            pending["TP2"],

        "tp_legacy_closures_unattributed":
            False,

        "tp1_target":
            float(t1),

        "tp2_target":
            float(t2),

        "tp1_target_price":
            str(t1),

        "tp2_target_price":
            str(t2),

        "tp1_quantity":
            float(q1),

        "tp2_quantity":
            float(q2),

        "tp3_quantity":
            float(q3),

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

        "tp3_trailing_percent":
            float(trail_ref),

        "tp3_trailing_reference_percent":
            float(trail_ref),

        "tp3_trailing_min_percent":
            float(trail_min),

        "tp3_trailing_max_percent":
            float(trail_max),

        "tp3_trailing_dynamic":
            True,

        "tp1_net_roi_floor_percent":
            float(tp1_floor),

        "tp2_net_roi_floor_percent":
            float(tp2_floor),

        "tp_action":
            action,

        "tp_execution_attempted":
            bool(execution),

        "tp_execution_completed":
            bool(
                execution
                and (
                    (
                        action == "TP1"
                        and done1
                    )
                    or (
                        action == "TP2"
                        and done2
                    )
                )
            ),

        "exchange_write":
            bool(
                execution
                and execution.get(
                    "exchange_write"
                )
            ),

        "demo_order_executed":
            bool(
                execution
                and D(
                    execution.get(
                        "filled_quantity",
                        "0"
                    )
                ) > 0
            ),

        "position_management_independent_of_bot_mode":
            True,

        "real_submission_attempted":
            False,

    })

    if execution:

        result.update({

            "tp_order_id":
                execution.get("order_id"),

            "tp_client_order_id":
                execution.get("client_id"),

            "tp_close_quantity":
                str(close_qty),

            "tp_execution_status":
                execution["status"],

            "tp_execution_filled_quantity":
                execution.get(
                    "filled_quantity",
                    "0"
                ),

        })


    # ========================================================
    # CONCISE EXECUTION REPORT
    # ========================================================

    print(
        "UNIT 13 SYMBOL =",
        symbol,
        flush=True
    )

    print(
        "UNIT 13 POSITION SIDE =",
        side,
        flush=True
    )

    print(
        "UNIT 13 POSITION SIZE =",
        size,
        flush=True
    )

    print(
        "UNIT 13 ENTRY PRICE =",
        entry,
        flush=True
    )

    print(
        "UNIT 13 MARK PRICE =",
        mark,
        flush=True
    )

    print(
        "UNIT 13 LEVERAGE =",
        leverage,
        flush=True
    )

    print(
        "UNIT 13 TP1 TARGET =",
        t1,
        flush=True
    )

    print(
        "UNIT 13 TP2 TARGET =",
        t2,
        flush=True
    )

    print(
        "UNIT 13 TP1 QUANTITY =",
        q1,
        flush=True
    )

    print(
        "UNIT 13 TP2 QUANTITY =",
        q2,
        flush=True
    )

    print(
        "UNIT 13 TP1 VERIFIED FILLED =",
        tp1_filled,
        flush=True
    )

    print(
        "UNIT 13 TP2 VERIFIED FILLED =",
        tp2_filled,
        flush=True
    )

    print(
        "UNIT 13 TP1 COMPLETED =",
        done1,
        flush=True
    )

    print(
        "UNIT 13 TP2 COMPLETED =",
        done2,
        flush=True
    )

    print(
        "UNIT 13 TP3 ARMED =",
        armed,
        flush=True
    )

    print(
        "UNIT 13 TP ACTION =",
        action,
        flush=True
    )

    print(
        "UNIT 13 STATUS =",
        status,
        flush=True
    )

    print(
        "UNIT 13 REASON =",
        reason,
        flush=True
    )

    print(
        "UNIT 13 EXCHANGE WRITE =",
        result["exchange_write"],
        flush=True
    )

    return result


# ============================================================
# MAIN UNIT 13
# INDEPENDENT ACTIVE POSITION MANAGEMENT
# ============================================================

def fresh_reconstruction_unit_13(
    config,
    unit_12_result,
):

    print("=" * 80, flush=True)

    print(
        "UNIT 13 V6 EXECUTION START",
        flush=True
    )

    positions = unit_13_v4_positions()

    if not positions:

        return unit_13_v4_base_result(
            unit_12_result,
            "IDLE_NO_POSITION",
            "NO_ACTIVE_DEMO_POSITION",
        )

    _, symbol = unit_13_14_active_symbols()

    mark = unit_13_v4_mark_price()

    history = unit_13_v4_history(
        symbol
    )

    results = []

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

                "symbol":
                    symbol,

                "position_side":
                    str(
                        position.get("side")
                        or ""
                    ).upper(),

                "position_size":
                    float(
                        position.get("size")
                        or 0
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
                flush=True
            )

        results.append(result)


    # ========================================================
    # PRESERVE SINGLE-RESULT UNIT 14 INTERFACE
    # ADD INDEPENDENT POSITION RESULTS
    # ========================================================

    primary = next(
        (
            result
            for result in results
            if result.get(
                "active_position_exists"
            )
            and result.get("status") != "ERROR"
        ),
        results[0],
    )

    output = dict(primary)

    output["position_results"] = results

    output["active_position_count"] = sum(
        1
        for result in results
        if result.get(
            "active_position_exists"
        )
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
            False
        )
        for result in results
    )

    print(
        "UNIT 13 ACTIVE POSITION COUNT =",
        output["active_position_count"],
        flush=True
    )

    print(
        "UNIT 13 POSITION MANAGEMENT COMPLETE",
        flush=True
    )

    print("=" * 80, flush=True)

    return output


# ============================================================
# ORIGINAL HYBRID ADAPTER INTERFACE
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
            flush=True
        )

        result = unit_13_v4_base_result(
            unit_12_result,
            "ERROR",
            str(exc),
        )

        result["execution_error"] = str(exc)

        return result


# ============================================================
# RETAIN EXISTING VALIDATION FUNCTION INTERFACE
# NONBLOCKING LOCAL CHECKS
# ============================================================

def unit_13_validation_v5():

    checks = {}

    try:

        db = unit_13_db()

        db.close()

        checks["SQLITE"] = "PASS"

    except Exception as exc:

        checks["SQLITE"] = (
            "FAIL: " + str(exc)
        )

    try:

        allocation = unit_13_v4_allocation(
            Decimal("10"),
            Decimal("1"),
            10,
            20,
        )

        assert sum(allocation) == Decimal("10")

        checks["TP_ALLOCATION"] = "PASS"

    except Exception as exc:

        checks["TP_ALLOCATION"] = (
            "FAIL: " + str(exc)
        )

    try:

        t1, t2 = unit_13_v4_targets(
            Decimal("100"),
            Decimal("10"),
            "LONG",
            Decimal("0.01"),
            Decimal("20"),
            Decimal("40"),
            Decimal("0.08"),
        )

        assert t2 > t1 > Decimal("100")

        checks["TP_TARGETS"] = "PASS"

    except Exception as exc:

        checks["TP_TARGETS"] = (
            "FAIL: " + str(exc)
        )

    passed = all(
        value == "PASS"
        for value in checks.values()
    )

    for name, value in checks.items():

        print(
            "UNIT 13",
            name,
            "=",
            value,
            flush=True
        )

    return {
        "unit": 13,
        "version": "V6",
        "passed": passed,
        "checks": checks,
    }


# ============================================================
# ORIGINAL INITIALIZATION AND HANDOVER VARIABLES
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


# ============================================================
# END COMPLETE UNIT 13 V6 REPLACEMENT
# END PART 3 OF 3
# NEXT SECTION: UNIT 14
# ZERO INDENTATION
# ============================================================

