


            

# ============================================================
# COMPLETE UNIT 14 V4 REPLACEMENT
# PART 1 OF 4
# EXCHANGE EXECUTION FOUNDATION
# UNIT 13 -> UNIT 14 -> UNIT 15
# ZERO INDENTATION
# ============================================================

import os
import json
import time
import uuid
import hashlib
import sqlite3
import urllib.request
import urllib.parse
import urllib.error

from decimal import Decimal, ROUND_DOWN


UNIT14_V3_BASE = "https://api-contract.weex.com"

UNIT14_V3_POSITION = "/capi/v3/sim/position/allPosition"

UNIT14_V3_BALANCE = "/capi/v3/sim/balance"

UNIT14_V3_HISTORY = "/capi/v3/sim/order/history"

UNIT14_V3_ORDER = "/capi/v3/sim/order"


UNIT14_STAGE_ACTIONS = (
    "H1-C",
    "H1-H",
    "H2-C",
    "H2-H",
    "R1-C",
    "R1-O",
    "R2-C",
    "R2-O",
    "B1",
    "B2",
    "B3",
    "B4",
    "B5",
    "BE-C",
    "TP3-C",
)


# ============================================================
# DECIMAL AND QUANTITY UTILITIES
# ============================================================

def unit_14_v3_D(
    value,
    name="VALUE",
    zero=False,
):

    return Decimal(str(value))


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
# SHARED WEEX AUTHENTICATED REQUEST
# PRESERVE ORIGINAL UNIT 14 CALL SIGNATURE
# ============================================================

def unit_14_v3_signed_request(
    method,
    path,
    query="",
    payload=None,
):

    if method == "GET":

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
# CURRENT ACTIVE EXCHANGE POSITIONS
# LONG AND SHORT INDEPENDENT
# ============================================================

def unit_14_v3_positions():

    _, symbol = unit_13_14_active_symbols()

    rows = unit_14_v3_signed_request(
        "GET",
        UNIT14_V3_POSITION,
    )

    if not isinstance(rows, list):

        raise RuntimeError(
            "UNIT 14 INVALID POSITION RESPONSE"
        )

    active = {}

    for position in rows:

        if str(
            position.get("symbol") or ""
        ).upper() != symbol:

            continue

        size = Decimal(
            str(
                position.get("size")
                or 0
            )
        )

        if size <= 0:

            continue

        side = str(
            position.get("side") or ""
        ).upper()

        if side in ("LONG", "SHORT"):

            active[side] = position

    return active


# ============================================================
# READ ONE POSITION
# NO ORIGINAL E0 OWNERSHIP REQUIREMENT
# ============================================================

def unit_14_v3_position(side=None):

    active = unit_14_v3_positions()

    if side is not None:

        return active.get(
            str(side).upper()
        )

    if len(active) == 1:

        return next(
            iter(active.values())
        )

    return None


# ============================================================
# AVAILABLE EXCHANGE BALANCE
# ============================================================

def unit_14_v3_balance():

    rows = unit_14_v3_signed_request(
        "GET",
        UNIT14_V3_BALANCE,
    )

    for row in rows:

        if str(
            row.get("asset") or ""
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
# EXCHANGE ORDER HISTORY
# SUPPORT TARGETED HISTORICAL RECONCILIATION
# ============================================================

def unit_14_v3_history(
    demo_symbol=None,
    start_time=None,
    end_time=None,
):

    if demo_symbol is None:

        _, demo_symbol = (
            unit_13_14_active_symbols()
        )

    demo_symbol = str(
        demo_symbol
    ).strip().upper()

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

        batch = unit_14_v3_signed_request(
            "GET",
            UNIT14_V3_HISTORY,
            urllib.parse.urlencode(params),
        )

        if not isinstance(batch, list):

            raise RuntimeError(
                "UNIT 14 INVALID HISTORY RESPONSE"
            )

        orders.extend(batch)

        if len(batch) < 1000:

            break

    return orders


# ============================================================
# CURRENT MARKET MARK PRICE
# REUSE UNIT 13 IMPLEMENTATION
# ============================================================

def unit_14_v3_mark():

    return unit_13_v4_mark_price()


# ============================================================
# INDEPENDENT POSITION IDENTITY
# COMPATIBLE WITH UNIT 13 V6
# ============================================================

def unit_14_v3_trade_key(position):

    return unit_13_cycle_id(position)


# ============================================================
# POSITION DETAILS FOR EXECUTION
# ============================================================

def unit_14_position_details(position):

    D = unit_14_v3_D

    size = D(
        position["size"]
    )

    side = str(
        position["side"]
    ).upper()

    leverage = D(
        position["leverage"]
    )

    entry = (
        D(position["openValue"])
        / size
    )

    liquidation = D(
        position.get("liquidationPrice")
        or 0
    )

    return {
        "symbol": str(
            position["symbol"]
        ).upper(),

        "side": side,

        "size": size,

        "entry": entry,

        "leverage": leverage,

        "liquidation": liquidation,

        "cycle_id":
            unit_14_v3_trade_key(position),

        "position": position,
    }


# ============================================================
# UNIQUE EXECUTION ATTEMPT ID
# NO PERMANENT STAGE CONSUMPTION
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


# ============================================================
# LEGACY BACKUP ID INTERFACE
# FOR HISTORICAL ORDER IDENTIFICATION
# ============================================================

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
# DIRECT MARKET ORDER EXECUTOR
# HEDGE, RECOVERY, BACKUP, BE AND TP3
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

        "quantity": format(
            Decimal(str(quantity)),
            "f"
        ),

        "newClientOrderId": client_id,
    }

    return unit_14_v3_signed_request(
        "POST",
        UNIT14_V3_ORDER,
        payload=payload,
    )


# ============================================================
# DIRECT POSITION CLOSE
# ============================================================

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


# ============================================================
# DIRECT POSITION OPEN OR INCREASE
# ============================================================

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
# REQUIRED OPENING MARGIN
# SUPPORT EXCHANGE CONTRACT MULTIPLIER
# ============================================================

def unit_14_required_margin(
    quantity,
    mark,
    leverage,
    contract_multiplier="1",
    buffer_percent="0",
):

    D = unit_14_v3_D

    notional = (
        D(quantity)
        * D(mark)
        * D(contract_multiplier)
    )

    margin = (
        notional / D(leverage)
    )

    return margin * (
        Decimal(1)
        + D(buffer_percent)
        / Decimal(100)
    )


# ============================================================
# AVAILABLE BALANCE BASED ORDER QUANTITY
# FOR B1 - B5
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

    margin = (
        D(balance)
        * D(allocation_percent)
        / Decimal(100)
    )

    quantity = (
        margin
        * D(leverage)
        / (
            D(mark)
            * D(contract_multiplier)
        )
    )

    return unit_14_v3_floor(
        quantity,
        D(quantity_step),
    )


# ============================================================
# LIQUIDATION BUFFER TRIGGER
# ORIGINAL LONG AND SHORT FORMULA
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
        D(buffer_pct)
        / Decimal(100)
    )

    if liquidation <= 0:

        return Decimal(0), False

    if side == "LONG":

        trigger = liquidation * (
            Decimal(1) + fraction
        )

        reached = mark <= trigger

    else:

        trigger = liquidation * (
            Decimal(1) - fraction
        )

        reached = mark >= trigger

    return trigger, bool(reached)


# ============================================================
# UNIT 13 INDEPENDENT POSITION HANDOVER
# ============================================================

def unit_14_tp_position_result(
    unit_13_result,
    side,
):

    side = str(side).upper()

    for result in unit_13_result.get(
        "position_results", []
    ):

        if str(
            result.get("position_side") or ""
        ).upper() == side:

            return result

    if str(
        unit_13_result.get(
            "position_side"
        ) or ""
    ).upper() == side:

        return unit_13_result

    return {}


# ============================================================
# EXCHANGE TERMINAL TRANSACTION STATUS
# ============================================================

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
# BASE UNIT 14 RESULT
# PRESERVE EXISTING UNIT 15 INTERFACE
# ============================================================

def unit_14_v3_result(unit_13_result):

    return {
        "unit": 14,

        "status": "MONITORING",

        "unit_13_status":
            unit_13_result.get("status"),

        "position_exists": False,

        "active_position_exists": False,

        "position_results": [],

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
# END COMPLETE UNIT 14 V4 - PART 1 OF 4
# ZERO INDENTATION
# NEXT: SQLITE TRANSACTIONS AND RECONCILIATION
# ============================================================



# ============================================================
# COMPLETE UNIT 14 V4 REPLACEMENT
# PART 2 OF 4
# SQLITE TRANSACTIONS AND EXCHANGE RECONCILIATION
# ZERO INDENTATION
# ============================================================

UNIT14_DB_PATH = "/var/data/unit14_stages.sqlite3"

UNIT14_ORDER_TABLES = (
    "hedge_orders_v4",
    "backup_orders_v4",
    "breakeven_orders_v4",
    "tp3_orders_v4",
)


# ============================================================
# SELECT INDEPENDENT TRANSACTION TABLE
# ============================================================

def unit_14_order_table(action):

    action = str(action).upper()

    if action == "BE-C":

        return "breakeven_orders_v4"

    if action == "TP3-C":

        return "tp3_orders_v4"

    if action in (
        "B1", "B2", "B3", "B4", "B5"
    ):

        return "backup_orders_v4"

    return "hedge_orders_v4"


# ============================================================
# PERSISTENT SQLITE REGISTRY
# EXISTING TABLES AND HISTORY REMAIN INTACT
# ============================================================

def unit_14_stage_db():

    directory = os.path.dirname(
        UNIT14_DB_PATH
    )

    if directory:

        os.makedirs(
            directory,
            exist_ok=True
        )

    db = sqlite3.connect(
        UNIT14_DB_PATH,
        timeout=30,
        isolation_level=None,
    )

    db.execute(
        "PRAGMA busy_timeout=30000"
    )

    db.execute(
        "PRAGMA journal_mode=WAL"
    )

    db.execute("""
        CREATE TABLE IF NOT EXISTS stage_cycles (
            cycle_id TEXT PRIMARY KEY,
            symbol TEXT NOT NULL,
            original_side TEXT NOT NULL,
            original_quantity TEXT NOT NULL,
            original_entry TEXT NOT NULL,
            frozen_atr TEXT NOT NULL,
            stage TEXT NOT NULL DEFAULT 'READY',
            state TEXT NOT NULL DEFAULT 'ACTIVE',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    for table in UNIT14_ORDER_TABLES:

        db.execute(f"""
            CREATE TABLE IF NOT EXISTS {table} (
                client_id TEXT PRIMARY KEY,
                cycle_id TEXT NOT NULL,
                action TEXT NOT NULL,
                quantity TEXT NOT NULL,
                state TEXT NOT NULL,
                exchange_order_id TEXT,
                confirmed_filled TEXT NOT NULL DEFAULT '0',
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP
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

    db.execute("""
        CREATE TABLE IF NOT EXISTS unit14_stage_targets (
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
        CREATE TABLE IF NOT EXISTS unit14_runtime_state (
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
# IMPORT LEGACY TRANSACTIONS
# NO DELETION OR RESET OF EXISTING RECORDS
# ============================================================

def unit_14_import_legacy_orders(cycle_id):

    db = unit_14_stage_db()

    imported = 0

    try:

        db.execute("BEGIN IMMEDIATE")

        tables = {
            row[0]
            for row in db.execute("""
                SELECT name
                FROM sqlite_master
                WHERE type = 'table'
            """)
        }

        for source in (
            "stage_orders",
            "breakeven_orders",
            "tp3_orders",
        ):

            if source not in tables:

                continue

            rows = db.execute(f"""
                SELECT
                    client_id,
                    cycle_id,
                    action,
                    quantity,
                    state,
                    exchange_order_id,
                    confirmed_filled,
                    created_at,
                    updated_at
                FROM {source}
                WHERE cycle_id = ?
            """, (
                cycle_id,
            )).fetchall()

            for row in rows:

                destination = (
                    unit_14_order_table(
                        row[2]
                    )
                )

                cursor = db.execute(f"""
                    INSERT OR IGNORE INTO {destination} (
                        client_id,
                        cycle_id,
                        action,
                        quantity,
                        state,
                        exchange_order_id,
                        confirmed_filled,
                        created_at,
                        updated_at
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, row)

                imported += cursor.rowcount

        db.execute("COMMIT")

    except Exception:

        if db.in_transaction:

            db.execute("ROLLBACK")

        raise

    finally:

        db.close()

    return imported


# ============================================================
# CREATE INDEPENDENT MANAGEMENT CYCLE
# NO ORIGINAL E0 OWNERSHIP GATE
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
            str(original_quantity),
            str(original_entry),
            str(frozen_atr),
        ))

    finally:

        db.close()

    unit_14_import_legacy_orders(
        cycle_id
    )

    return cycle_id


# ============================================================
# READ AND WRITE PERSISTENT RUNTIME STATE
# FOR ATR, TRAILING PEAK AND RECOVERY GENERATION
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
            row[0]
        )

    finally:

        db.close()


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
                state_value = excluded.state_value
        """, (
            cycle_id,
            key,
            json.dumps(
                value,
                default=str
            ),
        ))

    finally:

        db.close()

    return value


# ============================================================
# READ ALL TRANSACTION ATTEMPTS FOR ONE ACTION
# ============================================================

def unit_14_stage_orders(
    cycle_id,
    action,
):

    table = unit_14_order_table(
        action
    )

    db = unit_14_stage_db()

    db.row_factory = sqlite3.Row

    try:

        rows = db.execute(f"""
            SELECT *
            FROM {table}
            WHERE cycle_id = ?
            AND action = ?
            ORDER BY created_at, rowid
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
# FREEZE STAGE TARGET AT FIRST ACTUAL EXECUTION
# NOT WHEN MARKET PRICE CROSSES A TRIGGER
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
                str(quantity),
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
            str(row[0])
        )

    finally:

        db.close()


# ============================================================
# CLAIM AN ACTUAL SUBMISSION ATTEMPT
# CONFIRMED TERMINAL ORDERS DO NOT BLOCK RETRIES
# ============================================================

def unit_14_stage_claim(
    cycle_id,
    action,
    quantity,
    target_quantity=None,
):

    D = unit_14_v3_D

    quantity = D(quantity)

    table = unit_14_order_table(
        action
    )

    db = unit_14_stage_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        rows = db.execute(f"""
            SELECT
                client_id,
                quantity,
                state,
                confirmed_filled
            FROM {table}
            WHERE cycle_id = ?
            AND action = ?
        """, (
            cycle_id,
            action,
        )).fetchall()

        confirmed = sum(
            (
                D(row[3])
                for row in rows
            ),
            Decimal(0),
        )

        for row in rows:

            if not unit_14_terminal_status(
                row[2]
            ):

                db.execute("COMMIT")

                return {
                    "claimed": False,
                    "client_id": row[0],
                    "state": row[2],
                    "quantity": row[1],
                }

        target_row = db.execute("""
            SELECT target_quantity
            FROM unit14_stage_targets
            WHERE cycle_id = ?
            AND action = ?
        """, (
            cycle_id,
            action,
        )).fetchone()

        if target_row is None:

            target = D(
                target_quantity
                if target_quantity is not None
                else quantity
            )

            db.execute("""
                INSERT INTO unit14_stage_targets (
                    cycle_id,
                    action,
                    target_quantity
                )
                VALUES (?, ?, ?)
            """, (
                cycle_id,
                action,
                str(target),
            ))

        else:

            target = D(
                target_row[0]
            )

        remaining = max(
            Decimal(0),
            target - confirmed
        )

        quantity = min(
            quantity,
            remaining
        )

        if quantity <= 0:

            db.execute("COMMIT")

            return {
                "claimed": False,
                "client_id": None,
                "state": "NO_OUTSTANDING_QUANTITY",
                "quantity": "0",
            }

        client_id = unit_14_stage_client_id(
            cycle_id,
            action,
        )

        db.execute(f"""
            INSERT INTO {table} (
                client_id,
                cycle_id,
                action,
                quantity,
                state
            )
            VALUES (?, ?, ?, ?, 'SUBMITTING')
        """, (
            client_id,
            cycle_id,
            action,
            str(quantity),
        ))

        db.execute("COMMIT")

        return {
            "claimed": True,
            "client_id": client_id,
            "state": "SUBMITTING",
            "quantity": str(quantity),
        }

    except Exception:

        if db.in_transaction:

            db.execute("ROLLBACK")

        raise

    finally:

        db.close()


# ============================================================
# UPDATE THE ACTUAL TRANSACTION TABLE
# CONFIRMED FILLS NEVER DECREASE
# ============================================================

def unit_14_stage_update(
    client_id,
    state,
    exchange_order_id=None,
    confirmed_filled=None,
):

    db = unit_14_stage_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        for table in UNIT14_ORDER_TABLES:

            row = db.execute(f"""
                SELECT
                    confirmed_filled,
                    exchange_order_id,
                    state
                FROM {table}
                WHERE client_id = ?
            """, (
                client_id,
            )).fetchone()

            if row is None:

                continue

            previous = Decimal(
                str(row[0])
            )

            filled = previous

            if confirmed_filled is not None:

                filled = max(
                    previous,
                    Decimal(
                        str(confirmed_filled)
                    )
                )

            if row[1] and exchange_order_id:

                if str(row[1]) != str(
                    exchange_order_id
                ):

                    raise RuntimeError(
                        "UNIT 14 ORDER ID CONFLICT"
                    )

            if row[2] == "FILLED":

                state = "FILLED"

            db.execute(f"""
                UPDATE {table}
                SET
                    state = ?,
                    exchange_order_id =
                        COALESCE(
                            ?,
                            exchange_order_id
                        ),
                    confirmed_filled = ?,
                    updated_at = CURRENT_TIMESTAMP
                WHERE client_id = ?
            """, (
                str(state).upper(),
                exchange_order_id,
                str(filled),
                client_id,
            ))

            db.execute("COMMIT")

            return True

        db.execute("COMMIT")

        return False

    except Exception:

        if db.in_transaction:

            db.execute("ROLLBACK")

        raise

    finally:

        db.close()


# ============================================================
# READ MANAGEMENT CYCLE
# RETAIN EXISTING UNIT 14 RESULT INTERFACE
# ============================================================

def unit_14_stage_read(cycle_id):

    db = unit_14_stage_db()

    db.row_factory = sqlite3.Row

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
# EXACT EXCHANGE ORDER IDENTIFICATION
# PRESERVE ORIGINAL WEEX FIELD ALIASES
# ============================================================

def unit_14_match_exchange_order(
    record,
    history,
    symbol,
):

    client_id = str(
        record["client_id"]
    )

    saved_id = str(
        record.get(
            "exchange_order_id"
        ) or ""
    )

    matches = []

    for order in history:

        if not isinstance(
            order, dict
        ):

            continue

        if order.get("symbol"):

            if str(
                order["symbol"]
            ).upper() != symbol.upper():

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

        client_match = (
            client_id in clients
        )

        exchange_match = (
            bool(saved_id)
            and saved_id in order_ids
        )

        if not (
            client_match
            or exchange_match
        ):

            continue

        if saved_id and order_ids:

            if saved_id not in order_ids:

                continue

        if clients:

            if client_id not in clients:

                continue

        matches.append(order)

    return matches


# ============================================================
# RECONCILE ONE ACTUAL ORDER ATTEMPT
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

        raise RuntimeError(
            "UNIT 14 AMBIGUOUS ORDER ID"
        )

    expected = D(
        record["quantity"]
    )

    previous = D(
        record["confirmed_filled"]
    )

    filled = max(
        [previous] + [
            D(
                order.get(
                    "executedQty",
                    order.get(
                        "filledQty",
                        "0"
                    )
                ) or 0
            )
            for order in matches
        ]
    )

    terminal = {
        "CANCELED",
        "CANCELLED",
        "REJECTED",
        "EXPIRED",
        "FILLED",
    }

    statuses = {
        str(
            order.get("status")
            or order.get("state")
            or ""
        ).upper()
        for order in matches
    }

    if filled >= expected:

        state = "FILLED"

    elif statuses & terminal:

        state = (
            "PARTIAL_TERMINAL"
            if filled > 0
            else "TERMINAL_UNFILLED"
        )

    elif filled > 0:

        state = "PARTIAL"

    else:

        state = "PENDING"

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
        "exchange_order_id": exchange_id,
        "confirmed_filled": str(filled),
    })

    return record


# ============================================================
# RECONCILE ALL ATTEMPTS FOR ONE STAGE ACTION
# ============================================================

def unit_14_stage_reconcile_order(
    cycle_id,
    action,
    history=None,
):

    cycle = unit_14_stage_read(
        cycle_id
    )

    if cycle is None:

        return {
            "action": action,
            "state": "NOT_CLAIMED",
            "confirmed_filled": "0",
            "complete": False,
            "pending": False,
        }

    attempts = cycle[
        "order_attempts"
    ].get(action, [])

    if not attempts:

        return {
            "action": action,
            "state": "NOT_CLAIMED",
            "confirmed_filled": "0",
            "complete": False,
            "pending": False,
        }

    if history is None:

        history = unit_14_v3_history(
            cycle["symbol"]
        )

    confirmed = Decimal(0)

    pending = False

    for record in attempts:

        record = unit_14_reconcile_attempt(
            record,
            history,
            cycle["symbol"],
        )

        confirmed += Decimal(
            record["confirmed_filled"]
        )

        if not unit_14_terminal_status(
            record["state"]
        ):

            pending = True

    target = unit_14_stage_target(
        cycle_id,
        action,
    )

    if target is None:

        target = Decimal(
            attempts[0]["quantity"]
        )

    complete = (
        target > 0
        and confirmed >= target
        and not pending
    )

    remaining = max(
        Decimal(0),
        target - confirmed,
    )

    if complete:

        state = "FILLED"

    elif pending:

        state = "PENDING"

    elif confirmed > 0:

        state = "PARTIAL_TERMINAL"

    else:

        state = "TERMINAL_UNFILLED"

    return {
        "action": action,
        "state": state,
        "client_id":
            attempts[-1]["client_id"],
        "exchange_order_id":
            attempts[-1].get(
                "exchange_order_id"
            ),
        "confirmed_filled":
            str(confirmed),
        "expected_quantity":
            str(target),
        "remaining_quantity":
            str(remaining),
        "complete": complete,
        "pending": pending,
        "retry_available":
            not pending and not complete,
        "attempts": attempts,
    }


# ============================================================
# RECONCILE INDEPENDENT ACTIONS
# NO COLLECTIVE ACK_UNKNOWN EXECUTION BLOCK
# ============================================================

def unit_14_stage_reconcile_cycle(
    cycle_id,
):

    cycle = unit_14_stage_read(
        cycle_id
    )

    if cycle is None:

        return {}

    history = unit_14_v3_history(
        cycle["symbol"]
    )

    results = {}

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
                "state": "RECONCILIATION_ERROR",
                "complete": False,
                "pending": True,
                "error": str(exc),
            }

    return results


# ============================================================
# SHARED ACTUAL ORDER EXECUTOR
# ALL HEDGE, RECOVERY, BACKUP AND CLOSE ACTIONS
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

    if quantity <= 0:

        return {
            "action": action,
            "status": "NO_EXECUTABLE_QUANTITY",
            "attempted": False,
            "complete": False,
            "exchange_write": False,
        }

    history = unit_14_v3_history(
        symbol
    )

    previous = unit_14_stage_reconcile_order(
        cycle_id,
        action,
        history,
    )

    if previous["complete"]:

        return {
            **previous,
            "status": "FILLED",
            "attempted": False,
            "exchange_write": False,
        }

    if previous.get("pending"):

        return {
            **previous,
            "status": "AWAITING_RECONCILIATION",
            "attempted": False,
            "exchange_write": False,
        }

    if is_close:

        position = unit_14_v3_position(
            side
        )

        if position is None:

            return {
                "action": action,
                "status": "POSITION_NOT_PRESENT",
                "attempted": False,
                "complete": False,
                "exchange_write": False,
            }

        quantity = min(
            quantity,
            D(position["size"])
        )

    claim = unit_14_stage_claim(
        cycle_id,
        action,
        quantity,
        target_quantity,
    )

    if not claim["claimed"]:

        return {
            "action": action,
            "status": claim["state"],
            "attempted": False,
            "complete": False,
            "exchange_write": False,
        }

    client_id = claim["client_id"]

    quantity = D(
        claim["quantity"]
    )

    print(
        "UNIT 14 ORDER SUBMISSION",
        "ACTION =", action,
        "SIDE =", side,
        "QUANTITY =", quantity,
        "CLIENT ID =", client_id,
        flush=True,
    )

    try:

        reply = unit_14_submit_order(
            symbol,
            side,
            quantity,
            client_id,
            is_close,
        )

    except Exception as exc:

        unit_14_stage_update(
            client_id,
            "ACK_UNKNOWN",
        )

        return {
            "action": action,
            "status": "ACK_UNKNOWN",
            "client_id": client_id,
            "attempted": True,
            "complete": False,
            "exchange_write": False,
            "error": str(exc),
        }

    print(
        "UNIT 14 EXCHANGE RESPONSE =",
        reply,
        flush=True,
    )

    exchange_id = None

    explicit_failure = False

    if isinstance(reply, dict):

        data = reply.get("data")

        order = (
            data
            if isinstance(data, dict)
            else reply
        )

        exchange_id = (
            order.get("orderId")
            or order.get("order_id")
        )

        explicit_failure = (
            reply.get("success") is False
            or str(
                order.get("status")
                or ""
            ).upper() == "REJECTED"
        )

    if exchange_id:

        state = "SUBMITTED"

    elif explicit_failure:

        state = "TERMINAL_UNFILLED"

    else:

        state = "ACK_UNKNOWN"

    unit_14_stage_update(
        client_id,
        state,
        exchange_id,
    )

    try:

        reconciled = (
            unit_14_stage_reconcile_order(
                cycle_id,
                action,
                unit_14_v3_history(symbol),
            )
        )

    except Exception as exc:

        return {
            "action": action,
            "status": state,
            "client_id": client_id,
            "exchange_order_id": exchange_id,
            "attempted": True,
            "complete": False,
            "exchange_write": bool(exchange_id),
            "error": str(exc),
        }

    reconciled.update({
        "status": reconciled["state"],
        "attempted": True,
        "exchange_write": bool(
            exchange_id
            or D(
                reconciled["confirmed_filled"]
            ) > 0
        ),
    })

    print(
        "UNIT 14 ACTION =", action,
        "STATE =", reconciled["state"],
        "CONFIRMED FILL =",
        reconciled["confirmed_filled"],
        flush=True,
    )

    return reconciled


# ============================================================
# INDEPENDENT CYCLE TERMINATION
# HISTORICAL RECORDS ARE NOT DELETED
# ============================================================

def unit_14_finalize_flat_cycle(
    cycle_id,
):

    cycle = unit_14_stage_read(
        cycle_id
    )

    if cycle is None:

        return {
            "status": "CYCLE_NOT_FOUND",
            "terminated": False,
        }

    positions = unit_14_v3_positions()

    if positions:

        return {
            "status": "POSITIONS_STILL_ACTIVE",
            "terminated": False,
        }

    results = (
        unit_14_stage_reconcile_cycle(
            cycle_id
        )
    )

    unresolved = [
        action
        for action, record in results.items()
        if record.get("pending")
    ]

    state = (
        "CLOSED_PENDING_RECONCILIATION"
        if unresolved
        else "CLOSED"
    )

    db = unit_14_stage_db()

    try:

        db.execute("""
            UPDATE stage_cycles
            SET
                state = ?,
                stage = 'EXCHANGE_FLAT'
            WHERE cycle_id = ?
        """, (
            state,
            cycle_id,
        ))

    finally:

        db.close()

    return {
        "status": "CYCLE_TERMINATED",
        "cycle_id": cycle_id,
        "terminated": True,
        "state": state,
        "unresolved_actions": unresolved,
        "exchange_write": False,
    }


# ============================================================
# END COMPLETE UNIT 14 V4 - PART 2 OF 4
# ZERO INDENTATION
# NEXT: H1 / H2 / R1 / R2 / B1 - B5
# ============================================================


# ============================================================
# COMPLETE UNIT 14 V4 REPLACEMENT
# PART 3 OF 4
# HEDGE / RECOVERY / BACKUP EXECUTION
# ZERO INDENTATION
# ============================================================


# ============================================================
# EXCHANGE CONTRACT SPECIFICATIONS
# EXISTING UNIT 9 CONFIGURATION HANDOVER
# ============================================================

def unit_14_contract_details(config):

    precision = config["market_precision"]

    D = unit_14_v3_D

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
                "1"
            )
        ),
    }


# ============================================================
# CURRENT ATR
# EXISTING ANALYSIS SNAPSHOT
# ============================================================

def unit_14_current_atr():

    return unit_14_v3_D(
        FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT[
            "atr14"
        ]
    )


# ============================================================
# CREATE OR RECOVER INDEPENDENT MANAGEMENT CYCLE
# ============================================================

def unit_14_ensure_e0_cycle(position):

    D = unit_14_v3_D

    symbol = str(
        position["symbol"]
    ).upper()

    side = str(
        position["side"]
    ).upper()

    cycle_id = (
        "U14-"
        + unit_13_cycle_id(position)
    )

    existing = unit_14_stage_read(
        cycle_id
    )

    if existing is not None:

        return cycle_id

    size = D(
        position["size"]
    )

    entry = (
        D(position["openValue"])
        / D(
            position.get("cumOpenSize")
            or size
        )
    )

    unit_14_stage_create_cycle(
        cycle_id,
        symbol,
        side,
        size,
        entry,
        unit_14_current_atr(),
    )

    return cycle_id


# ============================================================
# STAGE ACTION IDENTIFICATION
# ============================================================

def unit_14_pair_actions(stage):

    if stage in ("H1", "H2"):

        return (
            stage + "-C",
            stage + "-H",
        )

    return (
        stage + "-C",
        stage + "-O",
    )


# ============================================================
# CONFIRMED STAGE QUANTITY
# ============================================================

def unit_14_confirmed_quantity(
    orders,
    action,
):

    return Decimal(
        str(
            orders.get(
                action, {}
            ).get(
                "confirmed_filled",
                "0"
            )
        )
    )


# ============================================================
# PAIR COMPLETION
# BOTH LEGS MUST HAVE CONFIRMED FILLS
# ============================================================

def unit_14_pair_complete(
    orders,
    stage,
):

    close_action, open_action = (
        unit_14_pair_actions(stage)
    )

    return bool(
        orders.get(
            close_action, {}
        ).get("complete")
        and orders.get(
            open_action, {}
        ).get("complete")
    )


# ============================================================
# DETERMINE WHETHER A STAGE HAS ACTUALLY STARTED
# ============================================================

def unit_14_pair_started(
    orders,
    stage,
):

    actions = unit_14_pair_actions(
        stage
    )

    return any(
        bool(
            orders.get(
                action, {}
            ).get("attempts")
        )
        for action in actions
    )


# ============================================================
# INDEPENDENT HEDGE AND RECOVERY PAIR EXECUTION
# ============================================================

def unit_14_stage_execute_pair(
    cycle_id,
    stage,
    quantity,
    mark_price,
    opening_leverage,
    quantity_step,
    minimum_quantity,
    margin_buffer_percent="0",
    contract_multiplier="1",
):

    D = unit_14_v3_D

    cycle = unit_14_stage_read(
        cycle_id
    )

    original = cycle["original_side"]

    opposite = unit_14_opposite_side(
        original
    )

    symbol = cycle["symbol"]

    step = D(quantity_step)

    minimum = D(minimum_quantity)

    quantity = unit_14_v3_floor(
        D(quantity),
        step,
    )

    close_action, open_action = (
        unit_14_pair_actions(stage)
    )

    if stage in ("H1", "H2"):

        close_side = original

        open_side = opposite

    else:

        close_side = opposite

        open_side = original

    if quantity < minimum:

        return {
            "status":
                "STAGE_BELOW_EXCHANGE_MINIMUM",

            "stage": stage,

            "complete": False,

            "handled": True,

            "execution_attempted": False,

            "exchange_write": False,

            "quantity": str(quantity),
        }

    history = unit_14_v3_history(
        symbol
    )

    close_record = (
        unit_14_stage_reconcile_order(
            cycle_id,
            close_action,
            history,
        )
    )

    open_record = (
        unit_14_stage_reconcile_order(
            cycle_id,
            open_action,
            history,
        )
    )

    close_target = unit_14_stage_target(
        cycle_id,
        close_action,
    )

    open_target = unit_14_stage_target(
        cycle_id,
        open_action,
    )

    target = (
        close_target
        or open_target
        or quantity
    )

    close_filled = D(
        close_record.get(
            "confirmed_filled",
            "0"
        )
    )

    open_filled = D(
        open_record.get(
            "confirmed_filled",
            "0"
        )
    )

    close_remaining = max(
        Decimal(0),
        target - close_filled,
    )

    open_remaining = max(
        Decimal(0),
        target - open_filled,
    )

    results = {}

    # --------------------------------------------------------
    # OPENING LEG
    # EXECUTE FIRST IF AVAILABLE FUNDS ARE SUFFICIENT
    # --------------------------------------------------------

    def execute_open():

        if open_record.get("pending"):

            return open_record

        if open_remaining < minimum:

            return open_record

        available = unit_14_v3_balance()

        required = unit_14_required_margin(
            open_remaining,
            mark_price,
            opening_leverage,
            contract_multiplier,
            margin_buffer_percent,
        )

        if available < required:

            return {
                "status":
                    "WAITING_FOR_AVAILABLE_FUNDS",

                "available": str(available),

                "required": str(required),

                "attempted": False,

                "exchange_write": False,
            }

        return unit_14_execute_action(
            cycle_id,
            open_action,
            symbol,
            open_side,
            open_remaining,
            is_close=False,
            target_quantity=target,
        )

    # --------------------------------------------------------
    # CLOSING LEG
    # INDEPENDENT EXECUTION
    # --------------------------------------------------------

    def execute_close():

        if close_record.get("pending"):

            return close_record

        if close_remaining < minimum:

            return close_record

        position = unit_14_v3_position(
            close_side
        )

        if position is None:

            return {
                "status": "POSITION_NOT_PRESENT",
                "attempted": False,
                "exchange_write": False,
            }

        executable = unit_14_v3_floor(
            min(
                close_remaining,
                D(position["size"]),
            ),
            step,
        )

        if executable < minimum:

            return {
                "status":
                    "CLOSE_QUANTITY_BELOW_MINIMUM",

                "attempted": False,

                "exchange_write": False,
            }

        return unit_14_execute_action(
            cycle_id,
            close_action,
            symbol,
            close_side,
            executable,
            is_close=True,
            target_quantity=target,
        )

    # --------------------------------------------------------
    # INDEPENDENT OR SEQUENTIAL FUNDING
    # --------------------------------------------------------

    available = unit_14_v3_balance()

    required = unit_14_required_margin(
        open_remaining,
        mark_price,
        opening_leverage,
        contract_multiplier,
        margin_buffer_percent,
    )

    independent = (
        available >= required
    )

    if independent:

        results[open_action] = (
            execute_open()
        )

        results[close_action] = (
            execute_close()
        )

    else:

        results[close_action] = (
            execute_close()
        )

        latest_close = (
            unit_14_stage_reconcile_order(
                cycle_id,
                close_action,
                unit_14_v3_history(symbol),
            )
        )

        if latest_close.get("complete"):

            results[open_action] = (
                execute_open()
            )

        else:

            results[open_action] = {
                "status":
                    "WAITING_FOR_CLOSING_FILL",

                "attempted": False,

                "exchange_write": False,
            }

    # --------------------------------------------------------
    # FINAL PAIR RECONCILIATION
    # --------------------------------------------------------

    history = unit_14_v3_history(
        symbol
    )

    close_record = (
        unit_14_stage_reconcile_order(
            cycle_id,
            close_action,
            history,
        )
    )

    open_record = (
        unit_14_stage_reconcile_order(
            cycle_id,
            open_action,
            history,
        )
    )

    complete = bool(
        close_record.get("complete")
        and open_record.get("complete")
    )

    attempted = any(
        record.get("attempted", False)
        for record in results.values()
    )

    exchange_write = any(
        record.get(
            "exchange_write", False
        )
        for record in results.values()
    )

    print(
        "UNIT 14 STAGE =", stage,
        "TARGET =", target,
        "FUNDING MODE =",
        (
            "INDEPENDENT"
            if independent
            else "SEQUENTIAL"
        ),
        flush=True,
    )

    print(
        "UNIT 14",
        close_action,
        "CONFIRMED =",
        close_record.get(
            "confirmed_filled"
        ),
        flush=True,
    )

    print(
        "UNIT 14",
        open_action,
        "CONFIRMED =",
        open_record.get(
            "confirmed_filled"
        ),
        flush=True,
    )

    return {
        "status": (
            stage + "_COMPLETE"
            if complete
            else stage + "_IN_PROGRESS"
        ),

        "stage": stage,

        "cycle_id": cycle_id,

        "complete": complete,

        "handled": True,

        "execution_attempted": attempted,

        "exchange_write": exchange_write,

        "independent_funding": independent,

        "target_quantity": str(target),

        "close_record": close_record,

        "open_record": open_record,

        "results": results,
    }


# ============================================================
# BACKUP EXECUTION B1 - B5
# ============================================================

def unit_14_execute_backup(
    config,
    cycle_id,
    position,
    mark,
):

    D = unit_14_v3_D

    strategy = config.get(
        "strategy", {}
    )

    precision = (
        unit_14_contract_details(config)
    )

    enabled = os.getenv(
        "BACKUP_EXECUTION_ENABLED",
        "true",
    ).strip().lower() == "true"

    result = {
        "status": "BACKUP_MONITORING",

        "handled": True,

        "cycle_id": cycle_id,

        "backup_execution_enabled":
            enabled,

        "backup_execution_attempted":
            False,

        "backup_execution_completed":
            False,

        "exchange_write": False,
    }

    if not enabled:

        result["status"] = (
            "BACKUP_DISABLED"
        )

        return result

    symbol = str(
        position["symbol"]
    ).upper()

    side = str(
        position["side"]
    ).upper()

    history = unit_14_v3_history(
        symbol
    )

    completed = 0

    next_stage = None

    for stage in range(1, 6):

        action = "B" + str(stage)

        record = (
            unit_14_stage_reconcile_order(
                cycle_id,
                action,
                history,
            )
        )

        if record.get("complete"):

            completed += 1

            continue

        next_stage = stage

        break

    result["backups_filled"] = (
        completed
    )

    result["backup_next_stage"] = (
        next_stage
    )

    if next_stage is None:

        result["status"] = (
            "ALL_BACKUPS_COMPLETED"
        )

        return result

    action = "B" + str(next_stage)

    liquidation = D(
        position.get("liquidationPrice")
        or 0
    )

    buffer_percent = D(
        strategy.get(
            "backup_buffer_percent",
            "0.3"
        )
    )

    backup_percent = D(
        strategy.get(
            "backup_available_balance_percent",
            "0.5"
        )
    )

    trigger, reached = (
        unit_14_v3_trigger(
            side,
            liquidation,
            mark,
            buffer_percent,
        )
    )

    result.update({
        "backup_trigger_price":
            str(trigger),

        "backup_trigger_reached":
            reached,

        "liquidation_price":
            str(liquidation),
    })

    target = unit_14_stage_target(
        cycle_id,
        action,
    )

    if not reached and target is None:

        return result

    available = unit_14_v3_balance()

    leverage = D(
        position["leverage"]
    )

    if target is None:

        target = unit_14_balance_quantity(
            available,
            backup_percent,
            mark,
            leverage,
            precision["step"],
            precision["multiplier"],
        )

    confirmed = D(
        record.get(
            "confirmed_filled",
            "0"
        )
    )

    remaining = unit_14_v3_floor(
        max(
            Decimal(0),
            target - confirmed,
        ),
        precision["step"],
    )

    result["backup_quantity"] = (
        str(remaining)
    )

    if remaining < precision["minimum"]:

        result["status"] = (
            "BACKUP_BELOW_EXCHANGE_MINIMUM"
        )

        return result

    required = unit_14_required_margin(
        remaining,
        mark,
        leverage,
        precision["multiplier"],
    )

    if available < required:

        result["status"] = (
            "BACKUP_WAITING_FOR_FUNDS"
        )

        return result

    execution = unit_14_execute_action(
        cycle_id,
        action,
        symbol,
        side,
        remaining,
        is_close=False,
        target_quantity=target,
    )

    result.update({
        "status": execution["status"],

        "backup_execution_attempted":
            execution.get(
                "attempted", False
            ),

        "backup_execution_completed":
            execution.get(
                "complete", False
            ),

        "exchange_write":
            execution.get(
                "exchange_write", False
            ),

        "backup_client_order_id":
            execution.get("client_id"),

        "backup_order_id":
            execution.get(
                "exchange_order_id"
            ),

        "backup_submitted_stage":
            next_stage,

        "backup_execution":
            execution,
    })

    if execution.get("complete"):

        result["backups_filled"] = (
            completed + 1
        )

    return result


# ============================================================
# HEDGE / RECOVERY DISPATCHER
# H1 -> H2 -> R1 -> R2 -> BACKUPS
# ============================================================

def unit_14_stage_dispatch(
    active_positions,
    original_position,
    unit_13_result,
    quantity_step,
    minimum_quantity,
    mark,
    config=None,
    cycle_id=None,
):

    D = unit_14_v3_D

    if config is None:

        config = (
            FRESH_RECONSTRUCTION_CONFIG
        )

    if original_position is None:

        if cycle_id is None:

            return {
                "status": "NO_POSITION",
                "handled": False,
            }

    if cycle_id is None:

        cycle_id = (
            unit_14_ensure_e0_cycle(
                original_position
            )
        )

    cycle = unit_14_stage_read(
        cycle_id
    )

    side = cycle["original_side"]

    opposite = unit_14_opposite_side(
        side
    )

    symbol = cycle["symbol"]

    tp = unit_14_tp_position_result(
        unit_13_result,
        side,
    )

    # --------------------------------------------------------
    # POST TP1 / TP2 HANDOVER
    # --------------------------------------------------------

    tp_handover = unit_14_v4_tp_handover(
        tp
    )

    if tp_handover["tp1_completed"]:

        return {
            "status": (
                "POST_TP2"
                if tp_handover["tp2_completed"]
                else "POST_TP1"
            ),

            "cycle_id": cycle_id,

            "handled": False,

            "execution_attempted": False,

            "exchange_write": False,
        }
    step = D(quantity_step)

    minimum = D(minimum_quantity)

    atr = D(
        cycle["frozen_atr"]
    )

    entry = D(
        cycle["original_entry"]
    )

    base_qty = D(
        cycle["original_quantity"]
    )

    mark = D(mark)

    adverse = (
        (entry - mark) / atr
        if side == "LONG"
        else (mark - entry) / atr
    )

        # TEMPORARY H1 PERSISTENCE ELIMINATION

    if symbol == "NEARSUSDT" and side == "LONG":

        db = unit_14_stage_db()

        try:

            db.execute("BEGIN IMMEDIATE")

            db.execute("""
                CREATE TABLE IF NOT EXISTS
                h1_elimination_backup AS
                SELECT *
                FROM hedge_orders_v4
                WHERE 1 = 0
            """)

            db.execute("""
                CREATE TABLE IF NOT EXISTS
                h1_elimination_completed (
                    cycle_id TEXT PRIMARY KEY
                )
            """)

            already_deleted = db.execute("""
                SELECT cycle_id
                FROM h1_elimination_completed
                WHERE cycle_id = ?
            """, (cycle_id,)).fetchone()

            if not already_deleted:

                saved = db.execute("""
                    INSERT INTO h1_elimination_backup
                    SELECT *
                    FROM hedge_orders_v4
                    WHERE cycle_id = ?
                    AND action IN ('H1-C', 'H1-H')
                    AND state = 'ACK_UNKNOWN'
                    AND exchange_order_id IS NULL
                    AND CAST(confirmed_filled AS REAL) = 0
                """, (cycle_id,)).rowcount

                deleted = db.execute("""
                    DELETE FROM hedge_orders_v4
                    WHERE cycle_id = ?
                    AND action IN ('H1-C', 'H1-H')
                    AND state = 'ACK_UNKNOWN'
                    AND exchange_order_id IS NULL
                    AND CAST(confirmed_filled AS REAL) = 0
                """, (cycle_id,)).rowcount

                if saved != deleted:
                    raise RuntimeError(
                        "H1 BACKUP MISMATCH"
                    )

                db.execute("""
                    INSERT INTO
                    h1_elimination_completed
                    (cycle_id)
                    VALUES (?)
                """, (cycle_id,))

                db.commit()

                print(
                    "H1 RECORDS SAVED =", saved,
                    flush=True,
                )

                print(
                    "H1 RECORDS DELETED =", deleted,
                    flush=True,
                )

            else:

                db.commit()

        except Exception:

            db.rollback()
            raise

        finally:

            db.close()

    # BEGIN TEMPORARY E1 ELIMINATION

    if not globals().get("_E1_DELETED", False):

        import json

        db = unit_14_stage_db()

        try:

            db.execute("BEGIN IMMEDIATE")

            db.execute("""
                CREATE TABLE IF NOT EXISTS
                e1_deleted_records (
                    source_table TEXT NOT NULL,
                    record_json TEXT NOT NULL
                )
            """)

            print("E1 BACKUP BEGIN", flush=True)

            total = 0

            for table in (
                "hedge_orders_v4",
                "stage_orders",
            ):

                exists = db.execute(
                    "SELECT name FROM sqlite_master "
                    "WHERE type='table' AND name=?",
                    (table,)
                ).fetchone()

                if not exists:
                    continue

                cursor = db.execute(f"""
                    SELECT *
                    FROM {table}
                    WHERE cycle_id = ?
                    AND action IN ('H1-C', 'H1-H')
                    AND state = 'ACK_UNKNOWN'
                    AND exchange_order_id IS NULL
                    AND CAST(confirmed_filled AS REAL) = 0
                """, (cycle_id,))

                columns = [
                    col[0]
                    for col in cursor.description
                ]

                rows = cursor.fetchall()

                for row in rows:

                    record = dict(zip(columns, row))

                    backup = json.dumps(record)

                    db.execute("""
                        INSERT INTO e1_deleted_records
                        VALUES (?, ?)
                    """, (table, backup))

                    print(
                        "E1 BACKUP RECORD =",
                        table,
                        backup,
                        flush=True
                    )

                    deleted = db.execute(f"""
                        DELETE FROM {table}
                        WHERE client_id = ?
                        AND cycle_id = ?
                    """, (
                        record["client_id"],
                        cycle_id,
                    )).rowcount

                    if deleted != 1:
                        raise RuntimeError(
                            "E1 DELETION MISMATCH"
                        )

                    total += deleted

            db.commit()

            globals()["_E1_DELETED"] = True

            print("E1 CYCLE =", cycle_id, flush=True)

            print("E1 RECORDS DELETED =", total, flush=True)

            print("E1 BACKUP END", flush=True)

        except Exception:

            db.rollback()

            raise

        finally:

            db.close()

    # END TEMPORARY E1 ELIMINATION
    orders = (
        unit_14_stage_reconcile_cycle(
            cycle_id
        )
    )

    precision = (
        unit_14_contract_details(config)
    )

    def filled(action):

        return unit_14_confirmed_quantity(
            orders,
            action,
        )

    def complete(stage):

        return unit_14_pair_complete(
            orders,
            stage,
        )

    def started(stage):

        return unit_14_pair_started(
            orders,
            stage,
        )

    def execute(stage, quantity):

        opening_side = (
            opposite
            if stage in ("H1", "H2")
            else side
        )

        exchange = config.get(
            "exchange", {}
        )

        position = (
            active_positions.get(
                opening_side
            )
            or active_positions.get(side)
            or active_positions.get(opposite)
        )

        leverage = D(
            exchange.get(
                (
                    "leverage_long"
                    if opening_side == "LONG"
                    else "leverage_short"
                )
            )
            or position["leverage"]
        )

        outcome = (
            unit_14_stage_execute_pair(
                cycle_id=cycle_id,

                stage=stage,

                quantity=quantity,

                mark_price=mark,

                opening_leverage=leverage,

                quantity_step=step,

                minimum_quantity=minimum,

                contract_multiplier=(
                    precision["multiplier"]
                ),
            )
        )

        outcome["adverse_atr"] = (
            str(adverse)
        )

        return outcome

    
    # --------------------------------------------------------
    # H1 — FIRST ADVERSE ATR
    # --------------------------------------------------------

    h1_qty = base_qty / Decimal("2")

    if not complete("H1"):

        if adverse >= Decimal("2"):

            return execute(
                "H1",
                h1_qty,
            )

        return {
            "status": "H1_MONITORING",

            "handled": True,

            "cycle_id": cycle_id,

            "adverse_atr": str(adverse),

            "exchange_write": False,
        }

    # --------------------------------------------------------
    # H2 — SECOND ADVERSE ATR
    # --------------------------------------------------------

    h2_qty = max(
        Decimal("0"),
        base_qty - filled("H1-C"),
        )

    recovery_started = (
        started("R1")
        or started("R2")
    )

    if not complete("H2"):

        if (
            started("H2")
            or (
                not recovery_started
                and adverse >= Decimal(4)
            )
        ):

            return execute(
                "H2",
                h2_qty,
            )

    # --------------------------------------------------------
    # TOTAL CONFIRMED HEDGE QUANTITY
    # --------------------------------------------------------

    hedge_total = (
        filled("H1-H")
        + filled("H2-H")
    )

    # --------------------------------------------------------
    # R1 — RECOVERY TO ORIGINAL ENTRY
    # --------------------------------------------------------

    r1_qty = min(
        base_qty / Decimal("2"),
        hedge_total,
    )

    if r1_qty < minimum:

        r1_qty = unit_14_v3_floor(
            hedge_total,
            step,
        )

    if not complete("R1"):

        if (
            adverse <= Decimal(-2)
            or started("R1")
        ):

            return execute(
                "R1",
                r1_qty,
            )

        return {
            "status": "R1_MONITORING",

            "handled": True,

            "cycle_id": cycle_id,

            "adverse_atr": str(adverse),

            "exchange_write": False,
        }

    # --------------------------------------------------------
    # R2 — FURTHER FAVORABLE ATR
    # --------------------------------------------------------

    r2_qty = max(
        Decimal("0"),
        hedge_total - filled("R1-C"),
    )

    r2_complete = (
        complete("R2")
        or (
            r2_qty == 0
            and filled("R1-C") >= hedge_total
            and filled("R1-O") >= hedge_total
        )
    )

    if not r2_complete:

        if (
            adverse <= Decimal(-4)
            or started("R2")
        ):

            return execute(
                "R2",
                r2_qty,
            )

        # ----------------------------------------------------
        # RECOVERY FAILURE
        # PRICE RETURNS TO ADVERSE ATR AFTER R1
        # ----------------------------------------------------

        if (
            adverse >= Decimal(1)
            and not started("R2")
        ):

            position = (
                unit_14_v3_position(side)
            )

            if position is not None:

                return unit_14_execute_backup(
                    config,
                    cycle_id,
                    position,
                    mark,
                )

        return {
            "status": "R2_MONITORING",

            "handled": True,

            "cycle_id": cycle_id,

            "adverse_atr": str(adverse),

            "exchange_write": False,
        }

    # --------------------------------------------------------
    # COMPLETED RECOVERY
    # NO PERMANENT RECOVERY_COMPLETE EXECUTION LOCK
    # --------------------------------------------------------

    return {
        "status": "RECOVERY_COMPLETE",

        "cycle_id": cycle_id,

        "handled": False,

        "recovery_complete": True,

        "fresh_hedge_cycle_required": True,

        "adverse_atr": str(adverse),

        "exchange_write": False,
    }


# ============================================================
# BACKUP HANDOVER
# EXISTING FUNCTION INTERFACE
# ============================================================

def unit_14_v4_backup_handover(
    stage_result,
    cycle_id,
):

    return {
        "cycle_id": cycle_id,

        "backup_ready": (
            stage_result.get(
                "backup_next_stage"
            ) is not None
        ),

        "status": stage_result.get(
            "status"
        ),

        "exchange_write":
            stage_result.get(
                "exchange_write",
                False
            ),
    }


# ============================================================
# END COMPLETE UNIT 14 V4 - PART 3 OF 4
# ZERO INDENTATION
# NEXT: ATR BREAK-EVEN / TP3 / MAIN EXECUTOR
# ============================================================


# ============================================================
# COMPLETE UNIT 14 V4 REPLACEMENT
# PART 4 OF 4
# ATR BREAK-EVEN / TP3 / MAIN EXECUTION
# ZERO INDENTATION
# ============================================================


# ============================================================
# ATR DYNAMIC BREAK-EVEN
# ACTIVE AFTER EXCHANGE-CONFIRMED TP1
# ============================================================

def unit_14_atr_breakeven(
    symbol,
    position,
    mark,
    strategy,
):

    D = unit_14_v3_D

    side = str(
        position["side"]
    ).upper()

    size = D(position["size"])

    entry = (
        D(position["openValue"])
        / size
    )

    mark = D(mark)

    atr = unit_14_current_atr()

    fee = D(
        strategy.get(
            "futures_taker_fee_percent",
            "0.08"
        )
    ) / Decimal(100)

    key = (
        "PROTECTION-"
        + unit_13_cycle_id(position)
    )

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

    previous = unit_14_state_get(
        key,
        "ATR_BE",
        {},
    )

    best = D(
        previous.get(
            "best_mark",
            mark
        )
    )

    previous_stop = D(
        previous.get(
            "stop_price",
            breakeven
        )
    )

    if side == "LONG":

        best = max(
            best,
            mark,
        )

        stop = max(
            previous_stop,
            breakeven,
            best - atr,
        )

        reached = mark <= stop

    else:

        best = min(
            best,
            mark,
        )

        stop = min(
            previous_stop,
            breakeven,
            best + atr,
        )

        reached = mark >= stop

    # Persist the dynamic stop.
    # Do not persist price crossing as completion.

    unit_14_state_set(
        key,
        "ATR_BE",
        {
            "best_mark": str(best),
            "stop_price": str(stop),
        },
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
        "UNIT 14 BREAKEVEN ATR =",
        atr,
        flush=True,
    )

    print(
        "UNIT 14 BREAKEVEN BEST MARK =",
        best,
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
        "trade_key": key,
        "breakeven_price": str(breakeven),
        "best_mark": str(best),
        "stop_price": str(stop),
        "atr": str(atr),
        "triggered": bool(reached),
    }


# ============================================================
# SHARED REMAINING POSITION CLOSE EXECUTOR
# BE-C AND TP3-C USE INDEPENDENT SQLITE TABLES
# ============================================================

def unit_14_execute_remaining_close(
    cycle_id,
    position,
    action,
    quantity_step,
    minimum_quantity,
):

    D = unit_14_v3_D

    side = str(
        position["side"]
    ).upper()

    symbol = str(
        position["symbol"]
    ).upper()

    prefix = (
        "TP3"
        if action == "TP3-C"
        else "BE"
    )

    result = {
        "status": prefix + "_MONITORING",
        "execution_attempted": False,
        "confirmed": False,
        "exchange_write": False,
        "order_id": None,
    }

    previous = (
        unit_14_stage_reconcile_order(
            cycle_id,
            action,
            unit_14_v3_history(symbol),
        )
    )

    if previous.get("pending"):

        result.update({
            "status":
                prefix + "_AWAITING_FILL",

            "confirmed_filled":
                previous.get(
                    "confirmed_filled",
                    "0"
                ),

            "order_id":
                previous.get(
                    "exchange_order_id"
                ),
        })

        return result

    # Read current exchange position.
    # Do not use stale position quantity.

    active = unit_14_v3_position(
        side
    )

    if active is None:

        result.update({
            "status":
                prefix + "_POSITION_FLAT",

            "confirmed":
                previous.get(
                    "complete",
                    False
                ),
        })

        return result

    # Do not close a replacement position
    # using an older position snapshot.

    if (
        unit_13_cycle_id(active)
        != unit_13_cycle_id(position)
    ):

        result["status"] = (
            prefix + "_POSITION_CHANGED"
        )

        return result

    quantity = unit_14_v3_floor(
        D(active["size"]),
        D(quantity_step),
    )

    if quantity < D(minimum_quantity):

        result["status"] = (
            prefix + "_BELOW_EXCHANGE_MINIMUM"
        )

        return result

    target = unit_14_stage_target(
        cycle_id,
        action,
    )

    if target is None:

        target = quantity

    confirmed = D(
        previous.get(
            "confirmed_filled",
            "0"
        )
    )

    outstanding = max(
        Decimal(0),
        target - confirmed,
    )

    quantity = unit_14_v3_floor(
        min(
            quantity,
            outstanding,
        ),
        D(quantity_step),
    )

    if quantity < D(minimum_quantity):

        result.update({
            "status":
                prefix + "_NO_OUTSTANDING_QUANTITY",

            "confirmed":
                previous.get(
                    "complete",
                    False
                ),
        })

        return result

    execution = unit_14_execute_action(
        cycle_id=cycle_id,

        action=action,

        symbol=symbol,

        side=side,

        quantity=quantity,

        is_close=True,

        target_quantity=target,
    )

    result.update({
        "status":
            prefix
            + "_"
            + execution["status"],

        "execution_attempted":
            execution.get(
                "attempted",
                False
            ),

        "confirmed":
            execution.get(
                "complete",
                False
            ),

        "exchange_write":
            execution.get(
                "exchange_write",
                False
            ),

        "order_id":
            execution.get(
                "exchange_order_id"
            ),

        "confirmed_filled":
            execution.get(
                "confirmed_filled",
                "0"
            ),

        "execution":
            execution,
    })

    return result


# ============================================================
# ATR BREAK-EVEN MARKET CLOSE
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
# TP3 MARKET CLOSE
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
# TP3 DYNAMIC TRAILING
# PERSIST BEST MARK AND TRAILING STOP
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
    ) * Decimal(100)

    dynamic_percent = min(
        trail_max,
        max(
            trail_min,
            trail_ref,
            atr_percent,
        ),
    )

    fraction = (
        dynamic_percent
        / Decimal(100)
    )

    previous = unit_14_state_get(
        cycle_id,
        "TP3_TRAILING",
        {},
    )

    best = D(
        previous.get(
            "best_mark",
            mark
        )
    )

    if side == "LONG":

        best = max(
            best,
            mark,
        )

        calculated_stop = (
            best * (1 - fraction)
        )

        stop = max(
            calculated_stop,
            D(
                previous.get(
                    "stop_price",
                    calculated_stop
                )
            ),
        )

        reached = mark <= stop

    else:

        best = min(
            best,
            mark,
        )

        calculated_stop = (
            best * (1 + fraction)
        )

        stop = min(
            calculated_stop,
            D(
                previous.get(
                    "stop_price",
                    calculated_stop
                )
            ),
        )

        reached = mark >= stop

    unit_14_state_set(
        cycle_id,
        "TP3_TRAILING",
        {
            "best_mark": str(best),
            "stop_price": str(stop),
            "trailing_percent":
                str(dynamic_percent),
        },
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
            str(best),

        "tp3_stop_price":
            str(stop),

        "tp3_trailing_percent":
            str(dynamic_percent),

        "tp3_trigger_reached":
            bool(reached),

        "tp3_trailing_dynamic":
            True,
    }


# ============================================================
# CONFIRMED TP HANDOVER
# PRICE CROSSING ALONE DOES NOT ACTIVATE PROTECTION
# ============================================================

def unit_14_v4_tp_handover(
    unit_13_result,
):

    D = unit_14_v3_D

    tp1_filled = D(
        unit_13_result.get(
            "tp1_verified_filled_quantity",
            "0"
        )
    )

    tp2_filled = D(
        unit_13_result.get(
            "tp2_verified_filled_quantity",
            "0"
        )
    )

    tp1_completed = bool(
        unit_13_result.get(
            "tp1_completed"
        )
        and tp1_filled > 0
    )

    tp2_completed = bool(
        unit_13_result.get(
            "tp2_completed"
        )
        and tp2_filled > 0
    )

    return {
        "tp1_completed":
            tp1_completed,

        "tp2_completed":
            tp2_completed,

        "tp3_armed":
            bool(
                tp1_completed
                and tp2_completed
                and unit_13_result.get(
                    "tp3_armed"
                )
            ),

        "tp1_confirmed_filled":
            str(tp1_filled),

        "tp2_confirmed_filled":
            str(tp2_filled),
    }


# ============================================================
# POST TP1 / TP2 POSITION MANAGEMENT
# ============================================================

def unit_14_post_tp_management(
    config,
    cycle_id,
    position,
    tp,
    mark,
):

    strategy = config.get(
        "strategy", {}
    )

    precision = (
        unit_14_contract_details(config)
    )

    handover = (
        unit_14_v4_tp_handover(tp)
    )

    result = {
        "status": "POST_TP_MONITORING",

        "handled": True,

        "cycle_id": cycle_id,

        "tp1_completed":
            handover["tp1_completed"],

        "tp2_completed":
            handover["tp2_completed"],

        "tp3_armed":
            handover["tp3_armed"],

        "exchange_write": False,

        "breakeven_execution_attempted":
            False,

        "breakeven_execution_completed":
            False,

        "tp3_execution_attempted":
            False,

        "tp3_execution_completed":
            False,
    }

    symbol = str(
        position["symbol"]
    ).upper()

    side = str(
        position["side"]
    ).upper()

    # Reconcile an existing close before
    # selecting another close mechanism.

    history = unit_14_v3_history(
        symbol
    )

    be_order = (
        unit_14_stage_reconcile_order(
            cycle_id,
            "BE-C",
            history,
        )
    )

    tp3_order = (
        unit_14_stage_reconcile_order(
            cycle_id,
            "TP3-C",
            history,
        )
    )

    if be_order.get("pending"):

        result["status"] = (
            "BE_AWAITING_EXCHANGE_FILL"
        )

        return result

    if tp3_order.get("pending"):

        result["status"] = (
            "TP3_AWAITING_EXCHANGE_FILL"
        )

        return result

    # ========================================================
    # TP3 DYNAMIC TRAILING
    # ========================================================

    if handover["tp3_armed"]:

        trailing = (
            unit_14_tp3_persistent_state(
                cycle_id=cycle_id,

                side=side,

                mark=mark,

                atr=unit_14_current_atr(),

                trail_ref=strategy.get(
                    "tp3_trailing_reference_percent",
                    "0.20"
                ),

                trail_min=strategy.get(
                    "tp3_trailing_min_percent",
                    "0.10"
                ),

                trail_max=strategy.get(
                    "tp3_trailing_max_percent",
                    "0.40"
                ),
            )
        )

        result.update(trailing)

        result["status"] = (
            "TP3_TRAILING_MONITORING"
        )

        if trailing["tp3_trigger_reached"]:

            execution = unit_14_execute_tp3(
                cycle_id,
                position,
                precision["step"],
                precision["minimum"],
            )

            result.update({
                "status":
                    execution["status"],

                "tp3_execution":
                    execution,

                "tp3_execution_attempted":
                    execution[
                        "execution_attempted"
                    ],

                "tp3_execution_completed":
                    execution["confirmed"],

                "tp3_order_id":
                    execution["order_id"],

                "exchange_write":
                    execution["exchange_write"],
            })

        return result

    # ========================================================
    # ATR BREAK-EVEN AFTER TP1
    # ========================================================

    protection = unit_14_atr_breakeven(
        symbol,
        position,
        mark,
        strategy,
    )

    result.update({
        "status":
            "ATR_BREAKEVEN_MONITORING",

        "breakeven_armed":
            True,

        "breakeven":
            protection,
    })

    if protection["triggered"]:

        execution = (
            unit_14_execute_breakeven(
                cycle_id,
                position,
                precision["step"],
                precision["minimum"],
            )
        )

        result.update({
            "status":
                execution["status"],

            "breakeven_execution":
                execution,

            "breakeven_execution_attempted":
                execution[
                    "execution_attempted"
                ],

            "breakeven_execution_completed":
                execution["confirmed"],

            "exchange_write":
                execution["exchange_write"],
        })

    return result


# ============================================================
# READ ACTIVE MANAGEMENT CYCLES
# ============================================================

def unit_14_active_cycles(symbol):

    db = unit_14_stage_db()

    db.row_factory = sqlite3.Row

    try:

        rows = db.execute("""
            SELECT *
            FROM stage_cycles
            WHERE symbol = ?
            AND state = 'ACTIVE'
            AND cycle_id LIKE 'U14-%'
            ORDER BY created_at, rowid
        """, (
            symbol,
        )).fetchall()

        return [
            dict(row)
            for row in rows
        ]

    finally:

        db.close()


# ============================================================
# RESOLVE CURRENT HEDGE GENERATION
# ============================================================

def unit_14_current_generation(
    position,
):

    base = (
        "U14-"
        + unit_13_cycle_id(position)
    )

    generation = unit_14_state_get(
        base,
        "CURRENT_GENERATION",
        None,
    )

    if generation:

        cycle = unit_14_stage_read(
            generation
        )

        if (
            cycle is not None
            and cycle["state"] == "ACTIVE"
        ):

            return generation

    return unit_14_ensure_e0_cycle(
        position
    )


# ============================================================
# CREATE FRESH HEDGE GENERATION AFTER RECOVERY
# NO DELETION OF COMPLETED H1/H2/R1/R2 TRANSACTIONS
# ============================================================

def unit_14_new_hedge_generation(
    old_cycle_id,
    position,
):

    D = unit_14_v3_D

    base = (
        "U14-"
        + unit_13_cycle_id(position)
    )

    size = D(
        position["size"]
    )

    entry = (
        D(position["openValue"])
        / size
    )

    new_cycle_id = (
        base
        + "-"
        + uuid.uuid4().hex[:12]
    )

    unit_14_stage_create_cycle(
        new_cycle_id,

        str(
            position["symbol"]
        ).upper(),

        str(
            position["side"]
        ).upper(),

        size,

        entry,

        unit_14_current_atr(),
    )

    db = unit_14_stage_db()

    try:

        db.execute("""
            UPDATE stage_cycles
            SET
                state = 'RECOVERED',
                stage = 'RECOVERY_COMPLETE'
            WHERE cycle_id = ?
        """, (
            old_cycle_id,
        ))

    finally:

        db.close()

    unit_14_state_set(
        base,
        "CURRENT_GENERATION",
        new_cycle_id,
    )

    print(
        "UNIT 14 PREVIOUS HEDGE CYCLE =",
        old_cycle_id,
        flush=True,
    )

    print(
        "UNIT 14 FRESH HEDGE CYCLE =",
        new_cycle_id,
        flush=True,
    )

    return new_cycle_id


# ============================================================
# FIND CONTINUING HEDGE CONVERSION
# INCLUDING FULL H2 CONVERSION
# ============================================================

def unit_14_continuing_cycles(
    symbol,
    positions,
):

    cycles = unit_14_active_cycles(
        symbol
    )

    history = unit_14_v3_history(
        symbol
    )

    continuing = []

    for cycle in cycles:

        cycle_id = cycle["cycle_id"]

        orders = {}

        for action in (
            "H1-C",
            "H1-H",
            "H2-C",
            "H2-H",
            "R1-C",
            "R1-O",
            "R2-C",
            "R2-O",
        ):

            orders[action] = (
                unit_14_stage_reconcile_order(
                    cycle_id,
                    action,
                    history,
                )
            )

        hedge_opened = (
            unit_14_confirmed_quantity(
                orders,
                "H1-H",
            )
            + unit_14_confirmed_quantity(
                orders,
                "H2-H",
            )
        )

        hedge_closed = (
            unit_14_confirmed_quantity(
                orders,
                "R1-C",
            )
            + unit_14_confirmed_quantity(
                orders,
                "R2-C",
            )
        )

        pending = any(
            order.get(
                "pending",
                False
            )
            for order in orders.values()
        )

        side = cycle["original_side"]

        opposite = unit_14_opposite_side(
            side
        )

        outstanding_hedge = (
            hedge_opened > hedge_closed
            and opposite in positions
        )

        if pending or outstanding_hedge:

            continuing.append(cycle)

    return continuing


# ============================================================
# HISTORICAL CYCLE RECONCILIATION
# NO HISTORICAL CYCLE EXECUTION AUTHORIZATION
# ============================================================

def unit_14_reconcile_historical_cycles():

    _, symbol = unit_13_14_active_symbols()

    db = unit_14_stage_db()

    try:

        rows = db.execute("""
            SELECT cycle_id
            FROM stage_cycles
            WHERE symbol = ?
            AND state =
                'CLOSED_PENDING_RECONCILIATION'
        """, (
            symbol,
        )).fetchall()

    finally:

        db.close()

    results = []

    for row in rows:

        cycle_id = row[0]

        try:

            records = (
                unit_14_stage_reconcile_cycle(
                    cycle_id
                )
            )

            unresolved = any(
                record.get("pending")
                for record in records.values()
            )

            if not unresolved:

                db = unit_14_stage_db()

                try:

                    db.execute("""
                        UPDATE stage_cycles
                        SET state = 'CLOSED'
                        WHERE cycle_id = ?
                    """, (
                        cycle_id,
                    ))

                finally:

                    db.close()

            results.append({
                "cycle_id": cycle_id,
                "unresolved": unresolved,
            })

        except Exception as exc:

            results.append({
                "cycle_id": cycle_id,
                "error": str(exc),
            })

    return results


# ============================================================
# MAIN UNIT 14 POSITION MANAGEMENT
# ============================================================

def fresh_reconstruction_unit_14(
    config,
    unit_13_result,
):

    result = unit_14_v3_result(
        unit_13_result
    )

    print("=" * 80, flush=True)

    print(
        "UNIT 14 V4 EXECUTION START",
        flush=True,
    )

    _, symbol = unit_13_14_active_symbols()

    positions = unit_14_v3_positions()

    precision = (
        unit_14_contract_details(config)
    )

    if not positions:

        for cycle in unit_14_active_cycles(
            symbol
        ):

            unit_14_finalize_flat_cycle(
                cycle["cycle_id"]
            )

        result.update({
            "status":
                "IDLE_NO_POSITION",

            "skip_reason":
                "EXCHANGE_FLAT",
        })

        return result

    mark = unit_14_v3_mark()

    result.update({
        "symbol": symbol,

        "position_exists": True,

        "active_position_exists": True,

        "active_position_count":
            len(positions),

        "mark_price":
            float(mark),
    })

    outcomes = []

    managed_sides = set()

    # ========================================================
    # CONTINUE EXISTING HEDGE CONVERSIONS
    # ========================================================

    continuing = unit_14_continuing_cycles(
        symbol,
        positions,
    )

    for cycle in continuing:

        cycle_id = cycle["cycle_id"]

        side = cycle["original_side"]

        opposite = unit_14_opposite_side(
            side
        )

        if side in managed_sides:

            continue

        try:

            outcome = unit_14_stage_dispatch(
                active_positions=positions,

                original_position=
                    positions.get(side),

                unit_13_result=
                    unit_13_result,

                quantity_step=
                    precision["step"],

                minimum_quantity=
                    precision["minimum"],

                mark=mark,

                config=config,

                cycle_id=cycle_id,
            )

            outcome["position_side"] = (
                side
            )

            outcomes.append(outcome)

            managed_sides.add(side)

            managed_sides.add(opposite)

            if outcome.get(
                "fresh_hedge_cycle_required"
            ):

                current = (
                    unit_14_v3_position(side)
                )

                if current is not None:

                    outcome[
                        "new_cycle_id"
                    ] = (
                        unit_14_new_hedge_generation(
                            cycle_id,
                            current,
                        )
                    )

        except Exception as exc:

            outcomes.append({
                "position_side": side,
                "cycle_id": cycle_id,
                "status": "STAGE_ERROR",
                "error": str(exc),
                "exchange_write": False,
            })

            managed_sides.add(side)

            managed_sides.add(opposite)

    # ========================================================
    # MANAGE OTHER CURRENT EXCHANGE POSITIONS
    # ========================================================

    positions = unit_14_v3_positions()

    for side, position in positions.items():

        if side in managed_sides:

            continue

        try:

            tp = unit_14_tp_position_result(
                unit_13_result,
                side,
            )

            handover = (
                unit_14_v4_tp_handover(tp)
            )

            cycle_id = (
                unit_14_current_generation(
                    position
                )
            )

            # ------------------------------------------------
            # POST TP1 / TP2
            # ------------------------------------------------

            if handover["tp1_completed"]:

                outcome = (
                    unit_14_post_tp_management(
                        config,
                        cycle_id,
                        position,
                        tp,
                        mark,
                    )
                )

            # ------------------------------------------------
            # PRE TP1 HEDGE / RECOVERY / BACKUP
            # ------------------------------------------------

            else:

                outcome = (
                    unit_14_stage_dispatch(
                        active_positions=
                            positions,

                        original_position=
                            position,

                        unit_13_result=
                            handover,

                        quantity_step=
                            precision["step"],

                        minimum_quantity=
                            precision["minimum"],

                        mark=mark,

                        config=config,

                        cycle_id=cycle_id,
                    )
                )

                if outcome.get(
                    "fresh_hedge_cycle_required"
                ):

                    current = (
                        unit_14_v3_position(
                            side
                        )
                    )

                    if current is not None:

                        outcome[
                            "new_cycle_id"
                        ] = (
                            unit_14_new_hedge_generation(
                                cycle_id,
                                current,
                            )
                        )

            outcome["position_side"] = side

            outcome["cycle_id"] = cycle_id

            outcomes.append(outcome)

            managed_sides.add(side)

            if outcome.get("stage") in (
                "H1", "H2", "R1", "R2"
            ):

                managed_sides.add(
                    unit_14_opposite_side(side)
                )

        except Exception as exc:

            outcomes.append({
                "position_side": side,

                "status":
                    "POSITION_EXECUTION_ERROR",

                "error": str(exc),

                "exchange_write": False,
            })

            print(
                "UNIT 14 POSITION ERROR =",
                str(exc),
                flush=True,
            )

    # ========================================================
    # UNIT 15 COMPATIBLE RESULT HANDOVER
    # ========================================================

    if outcomes:

        primary = next(
            (
                outcome
                for outcome in outcomes
                if outcome.get(
                    "exchange_write"
                )
            ),
            outcomes[0],
        )

        result.update(primary)

    result["position_results"] = outcomes

    result["exchange_write"] = any(
        outcome.get(
            "exchange_write",
            False
        )
        for outcome in outcomes
    )

    for field in (
        "backup_execution_attempted",
        "backup_execution_completed",
        "breakeven_execution_attempted",
        "breakeven_execution_completed",
        "tp3_execution_attempted",
        "tp3_execution_completed",
    ):

        result[field] = any(
            outcome.get(
                field,
                False
            )
            for outcome in outcomes
        )

    result[
        "hedge_execution_attempted"
    ] = any(
        outcome.get("stage") in (
            "H1", "H2"
        )
        and outcome.get(
            "execution_attempted"
        )
        for outcome in outcomes
    )

    result[
        "hedge_execution_completed"
    ] = any(
        outcome.get("stage") in (
            "H1", "H2"
        )
        and outcome.get("complete")
        for outcome in outcomes
    )

    result[
        "recovery_execution_attempted"
    ] = any(
        outcome.get("stage") in (
            "R1", "R2"
        )
        and outcome.get(
            "execution_attempted"
        )
        for outcome in outcomes
    )

    result[
        "recovery_execution_completed"
    ] = any(
        outcome.get("stage") in (
            "R1", "R2"
        )
        and outcome.get("complete")
        for outcome in outcomes
    )

    result["real_submission_attempted"] = False

    result["sl_execution_attempted"] = False

    result[
        "position_management_independent_of_bot_mode"
    ] = True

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
        "UNIT 14 EXECUTION COMPLETE",
        flush=True,
    )

    print("=" * 80, flush=True)

    return result


# ============================================================
# ORIGINAL HYBRID ADAPTER INTERFACE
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
# LOCAL VALIDATION
# NO EXCHANGE ORDERS DURING VALIDATION
# ============================================================

def unit_14_validation_v3():

    tests = {}

    try:

        db = unit_14_stage_db()

        db.close()

        tests["SQLITE"] = True

    except Exception:

        tests["SQLITE"] = False

    tests["FRACTIONAL_QUANTITY"] = (
        unit_14_v3_floor(
            Decimal("6.5"),
            Decimal("0.1"),
        )
        == Decimal("6.5")
    )

    tests["LONG_BUFFER"] = (
        unit_14_v3_trigger(
            "LONG",
            Decimal("80000"),
            Decimal("80200"),
            Decimal("0.3"),
        )
        == (
            Decimal("80240"),
            True,
        )
    )

    tests["SHORT_BUFFER"] = (
        unit_14_v3_trigger(
            "SHORT",
            Decimal("80000"),
            Decimal("79800"),
            Decimal("0.3"),
        )
        == (
            Decimal("79760"),
            True,
        )
    )

    tests["INDEPENDENT_BE_TABLE"] = (
        unit_14_order_table("BE-C")
        == "breakeven_orders_v4"
    )

    tests["INDEPENDENT_TP3_TABLE"] = (
        unit_14_order_table("TP3-C")
        == "tp3_orders_v4"
    )

    tests["INDEPENDENT_ATTEMPT_ID"] = (
        unit_14_stage_client_id(
            "TEST",
            "H1-C"
        )
        != unit_14_stage_client_id(
            "TEST",
            "H1-C"
        )
    )

    tests["REJECTED_RETRY"] = (
        unit_14_terminal_status(
            "REJECTED"
        )
    )

    tests["UNKNOWN_NOT_TERMINAL"] = (
        not unit_14_terminal_status(
            "ACK_UNKNOWN"
        )
    )

    for name, passed in tests.items():

        print(
            "UNIT 14 TEST:",
            name,
            "=",
            "PASS" if passed else "FAIL",
            flush=True,
        )

    passed = all(
        tests.values()
    )

    print(
        "UNIT 14 VALIDATION RESULT =",
        "PASS" if passed else "FAIL",
        flush=True,
    )

    return passed


# ============================================================
# ORIGINAL INITIALIZATION VARIABLES
# UNIT 13 -> UNIT 14 -> UNIT 15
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
    "FRESH RECONSTRUCTION UNIT 14 V4 READY =",
    FRESH_UNIT_14_VALIDATION_READY,
    flush=True,
)


# ============================================================
# END COMPLETE UNIT 14 V4 REPLACEMENT
# END PART 4 OF 4
# UNIT 15 FOLLOWS
# ZERO INDENTATION
# ============================================================


