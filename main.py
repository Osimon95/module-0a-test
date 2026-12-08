

# ============================================================
# COMPLETE UNIT 15 V6 REPLACEMENT
# PART 1 OF 3
# CONFIGURATION / EXCHANGE / SQLITE
# ZERO INDENTATION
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
        "UNIT15_ENABLED", "TRUE"
    ).strip().upper() == "TRUE"
)

UNIT15_8H_ENABLED = (
    _u15_os.getenv(
        "UNIT15_8H_ENABLED", "TRUE"
    ).strip().upper() == "TRUE"
)

UNIT15_ON_DEMAND = (
    _u15_os.getenv(
        "UNIT15_ON_DEMAND_ENABLED", "TRUE"
    ).strip().upper() == "TRUE"
)

UNIT15_STARTUP_NOTIFY = (
    _u15_os.getenv(
        "UNIT15_STARTUP_NOTIFY", "TRUE"
    ).strip().upper() == "TRUE"
)


_UNIT15_TZ = _U15_Zone("Africa/Lagos")

_UNIT15_BASE = "https://api-contract.weex.com"

_UNIT15_HISTORY = "/capi/v3/sim/order/history"

_UNIT15_BALANCE = "/capi/v3/sim/balance"

_UNIT15_SLOTS = (5, 13, 21)

_UNIT15_CATCHUP_MINUTES = 120

_UNIT15_POLL_SECONDS = 10

_UNIT15_EQUITY_POLL_SECONDS = 300

_UNIT15_LOCK = _u15_thread.Lock()

_UNIT15_WORKER_LOCK = _u15_thread.Lock()

_UNIT15_LAST_EQUITY_POLL = 0

_UNIT15_LAST_REPORT = None

_UNIT15_THREAD = None


_UNIT15_DB_PATH = _u15_os.path.join(
    _u15_os.path.dirname(
        UNIT14_DB_PATH
    ) or ".",
    "unit15_reporting.sqlite3",
)


# ============================================================
# NUMBER AND DATE HELPERS
# ============================================================

def unit15_num(value):

    if value is None or value == "":

        return None

    try:

        number = _U15_D(str(value))

        return (
            number
            if number.is_finite()
            else None
        )

    except Exception:

        return None


def unit15_value(record, *names):

    for name in names:

        value = record.get(name)

        if value is not None and value != "":

            return value

    return None


def unit15_ms(value):

    try:

        number = int(
            _U15_D(str(value))
        )

        if number < 100000000000:

            number *= 1000

        return (
            number
            if number > 0
            else None
        )

    except Exception:

        return None


def unit15_now():

    return _U15_DT.now(
        _UNIT15_TZ
    )


def unit15_now_ms():

    return int(
        _u15_time.time() * 1000
    )


# ============================================================
# UNIVERSAL SYMBOL CONFIGURATION
# NO HARDCODED BTC SYMBOL
# ============================================================

def unit15_active_symbols():

    market_symbol, demo_symbol = (
        unit_13_14_active_symbols()
    )

    return (
        str(market_symbol).strip().upper(),
        str(demo_symbol).strip().upper(),
    )


# ============================================================
# CONFIGURATION DIAGNOSTICS
# NO TRADING AUTHORIZATION GATE
# ============================================================

def unit15_configuration_check():

    market_symbol, demo_symbol = (
        unit15_active_symbols()
    )

    print(
        "UNIT 15 MARKET SYMBOL =",
        market_symbol,
        flush=True,
    )

    print(
        "UNIT 15 DEMO SYMBOL =",
        demo_symbol,
        flush=True,
    )

    return bool(
        market_symbol
        and demo_symbol
    )


# ============================================================
# SHARED AUTHENTICATED EXCHANGE REQUEST
# REUSE UNIT 13 AUTHENTICATION
# ============================================================

def unit15_get(path, query=""):

    if isinstance(query, str):

        params = _u15_url.parse_qsl(
            query,
            keep_blank_values=True,
        )

    else:

        params = query

    return unit_13_v4_signed_request(
        "GET",
        path,
        params or None,
    )


# ============================================================
# PERSISTENT REPORTING DATABASE
# INDEPENDENT OF TRADING TRANSACTION TABLES
# ============================================================

def unit15_db():

    directory = _u15_os.path.dirname(
        _UNIT15_DB_PATH
    )

    if directory:

        _u15_os.makedirs(
            directory,
            exist_ok=True,
        )

    db = _u15_sql.connect(
        _UNIT15_DB_PATH,
        timeout=30,
        isolation_level=None,
    )

    db.row_factory = _u15_sql.Row

    db.execute(
        "PRAGMA busy_timeout=30000"
    )

    db.execute(
        "PRAGMA journal_mode=WAL"
    )

    db.execute("""
        CREATE TABLE IF NOT EXISTS
        unit15_runtime (
            state_key TEXT PRIMARY KEY,
            state_value TEXT,
            updated_at INTEGER NOT NULL
        )
    """)

    db.execute("""
        CREATE TABLE IF NOT EXISTS
        unit15_symbols (
            demo_symbol TEXT PRIMARY KEY,
            market_symbol TEXT,
            first_seen INTEGER NOT NULL,
            last_seen INTEGER NOT NULL
        )
    """)

    db.execute("""
        CREATE TABLE IF NOT EXISTS
        unit15_equity (
            time_ms INTEGER PRIMARY KEY,
            equity TEXT NOT NULL,
            field TEXT NOT NULL
        )
    """)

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

    return db


# ============================================================
# PERSISTENT RUNTIME SETTINGS
# ============================================================

def unit15_state_get(
    key,
    default=None,
):

    db = unit15_db()

    try:

        row = db.execute("""
            SELECT state_value
            FROM unit15_runtime
            WHERE state_key = ?
        """, (
            key,
        )).fetchone()

        if row is None:

            return default

        return _u15_json.loads(
            row["state_value"]
        )

    finally:

        db.close()


def unit15_state_set(
    key,
    value,
):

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
                state_value =
                    excluded.state_value,
                updated_at =
                    excluded.updated_at
        """, (
            key,
            _u15_json.dumps(
                value,
                default=str,
            ),
            unit15_now_ms(),
        ))

    finally:

        db.close()

    return value


# ============================================================
# REMEMBER SYMBOLS USED BY THE BOT
# SUPPORT REPORTING ACROSS SYMBOL SWITCHES
# ============================================================

def unit15_register_symbol():

    market, demo = (
        unit15_active_symbols()
    )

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
                market_symbol =
                    excluded.market_symbol,
                last_seen =
                    excluded.last_seen
        """, (
            demo,
            market,
            now,
            now,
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
            row["demo_symbol"]
            for row in rows
        ]

    finally:

        db.close()


# ============================================================
# UNIVERSAL EXCHANGE HISTORY
# NO FIXED BTC SYMBOL
# ============================================================

def unit15_history(
    demo_symbol=None,
):

    if demo_symbol is None:

        _, demo_symbol = (
            unit15_active_symbols()
        )

    demo_symbol = str(
        demo_symbol
    ).strip().upper()

    orders = {}

    complete = False

    previous_page = None

    for page in range(20):

        query = _u15_url.urlencode({
            "symbol": demo_symbol,
            "limit": 1000,
            "page": page,
        })

        batch = unit15_get(
            _UNIT15_HISTORY,
            query,
        )

        if not isinstance(batch, list):

            raise RuntimeError(
                "UNIT 15 HISTORY RESPONSE INVALID"
            )

        page_ids = []

        for order in batch:

            if not isinstance(order, dict):

                continue

            oid = unit15_value(
                order,
                "orderId",
                "id",
                "clientOrderId",
            )

            if oid is None:

                continue

            oid = str(oid)

            symbol = str(
                order.get("symbol")
                or demo_symbol
            ).upper()

            if symbol != demo_symbol:

                continue

            key = (
                symbol,
                oid,
            )

            page_ids.append(key)

            record = dict(order)

            record["symbol"] = symbol

            old = orders.get(key)

            if old is None:

                orders[key] = record

                continue

            old_qty = unit15_num(
                unit15_value(
                    old,
                    "executedQty",
                    "filledQty",
                    "filledSize",
                )
            ) or _U15_D(0)

            new_qty = unit15_num(
                unit15_value(
                    record,
                    "executedQty",
                    "filledQty",
                    "filledSize",
                )
            ) or _U15_D(0)

            old_time = unit15_ms(
                unit15_value(
                    old,
                    "updateTime",
                    "updatedAt",
                    "createdTime",
                )
            ) or 0

            new_time = unit15_ms(
                unit15_value(
                    record,
                    "updateTime",
                    "updatedAt",
                    "createdTime",
                )
            ) or 0

            if (
                new_qty,
                new_time,
            ) >= (
                old_qty,
                old_time,
            ):

                orders[key] = record

        signature = tuple(
            sorted(page_ids)
        )

        if len(batch) < 1000:

            complete = True

            break

        if signature == previous_page:

            print(
                "UNIT 15 REPEATED HISTORY PAGE =",
                page,
                flush=True,
            )

            break

        previous_page = signature

    print(
        "UNIT 15 HISTORY SYMBOL =",
        demo_symbol,
        flush=True,
    )

    print(
        "UNIT 15 HISTORY RECORDS =",
        len(orders),
        flush=True,
    )

    print(
        "UNIT 15 HISTORY COMPLETE =",
        complete,
        flush=True,
    )

    return (
        list(orders.values()),
        complete,
    )


# ============================================================
# COMBINED HISTORY ACROSS REGISTERED SYMBOLS
# ============================================================

def unit15_all_history():

    combined = []

    complete = True

    failures = {}

    symbols = (
        unit15_registered_symbols()
    )

    for symbol in symbols:

        try:

            orders, verified = (
                unit15_history(symbol)
            )

            combined.extend(orders)

            if not verified:

                complete = False

        except Exception as exc:

            complete = False

            failures[symbol] = str(exc)

            print(
                "UNIT 15 SYMBOL HISTORY ERROR =",
                symbol,
                type(exc).__name__,
                flush=True,
            )

    return {
        "orders": combined,
        "complete": complete,
        "symbols": symbols,
        "failures": failures,
    }


# ============================================================
# PERSISTENT EQUITY SNAPSHOT STORAGE
# ============================================================

def unit15_save_equity(
    equity,
    field,
    time_ms=None,
):

    if time_ms is None:

        time_ms = unit15_now_ms()

    equity = unit15_num(equity)

    if equity is None or equity < 0:

        raise ValueError(
            "UNIT 15 INVALID EQUITY"
        )

    db = unit15_db()

    try:

        db.execute("""
            INSERT OR REPLACE INTO
            unit15_equity (
                time_ms,
                equity,
                field
            )
            VALUES (?, ?, ?)
        """, (
            int(time_ms),
            str(equity),
            str(field),
        ))

    finally:

        db.close()

    return {
        "time_ms": int(time_ms),
        "equity": equity,
        "field": str(field),
    }


# ============================================================
# READ EQUITY SNAPSHOT NEAREST REPORT BOUNDARY
# ============================================================

def unit15_equity_boundary(
    boundary_ms,
    tolerance_ms=360000,
):

    db = unit15_db()

    try:

        row = db.execute("""
            SELECT
                time_ms,
                equity,
                field
            FROM unit15_equity

            WHERE time_ms BETWEEN ? AND ?

            ORDER BY ABS(time_ms - ?)

            LIMIT 1
        """, (
            boundary_ms - tolerance_ms,
            boundary_ms + tolerance_ms,
            boundary_ms,
        )).fetchone()

        if row is None:

            return None

        return {
            "time_ms":
                row["time_ms"],

            "equity":
                _U15_D(row["equity"]),

            "field":
                row["field"],
        }

    finally:

        db.close()


# ============================================================
# REGISTER REPORT DELIVERY
# DO NOT MARK REPORT AS DELIVERED BEFORE TELEGRAM ACK
# ============================================================

def unit15_register_report(
    report_key,
    hours,
    notification,
    window_end,
):

    now = unit15_now_ms()

    db = unit15_db()

    try:

        db.execute("""
            INSERT OR IGNORE INTO
            unit15_report_delivery (
                report_key,
                report_hours,
                notification,
                window_end,
                state,
                created_at,
                updated_at
            )
            VALUES (
                ?, ?, ?, ?,
                'PENDING',
                ?, ?
            )
        """, (
            report_key,
            int(hours),
            notification,
            int(window_end),
            now,
            now,
        ))

    finally:

        db.close()

    return report_key


def unit15_report_record(
    report_key,
):

    db = unit15_db()

    try:

        row = db.execute("""
            SELECT *
            FROM unit15_report_delivery
            WHERE report_key = ?
        """, (
            report_key,
        )).fetchone()

        return (
            dict(row)
            if row is not None
            else None
        )

    finally:

        db.close()


def unit15_report_delivered(
    report_key,
):

    record = unit15_report_record(
        report_key
    )

    return bool(
        record
        and record["state"] == "DELIVERED"
    )


def unit15_update_delivery(
    report_key,
    delivered,
    message_id=None,
    error=None,
):

    db = unit15_db()

    try:

        db.execute("""
            UPDATE unit15_report_delivery
            SET
                state = ?,
                attempts = attempts + 1,
                message_id = COALESCE(
                    ?,
                    message_id
                ),
                last_error = ?,
                updated_at = ?
            WHERE report_key = ?
            AND state != 'DELIVERED'
        """, (
            (
                "DELIVERED"
                if delivered
                else "PENDING"
            ),
            message_id,
            error,
            unit15_now_ms(),
            report_key,
        ))

    finally:

        db.close()


# ============================================================
# PERSISTENT TELEGRAM COMMAND TRACKING
# ============================================================

def unit15_store_command(
    update_id,
    command,
    hours,
):

    now = unit15_now_ms()

    db = unit15_db()

    try:

        db.execute("""
            INSERT OR IGNORE INTO
            unit15_commands (
                update_id,
                command,
                report_hours,
                state,
                received_at,
                updated_at
            )
            VALUES (
                ?, ?, ?,
                'PENDING',
                ?, ?
            )
        """, (
            int(update_id),
            command,
            int(hours),
            now,
            now,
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

        return [
            dict(row)
            for row in rows
        ]

    finally:

        db.close()


def unit15_complete_command(
    update_id,
):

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
            int(update_id),
        ))

    finally:

        db.close()


# ============================================================
# TELEGRAM NOTIFICATION PERSISTENCE
# ACCEPTANCE / REJECTION / QUEUED / EXECUTION
# ============================================================

def unit15_queue_notification(
    notification_id,
    message,
):

    now = unit15_now_ms()

    db = unit15_db()

    try:

        db.execute("""
            INSERT OR IGNORE INTO
            unit15_notifications (
                notification_id,
                message,
                state,
                created_at,
                updated_at
            )
            VALUES (
                ?, ?,
                'PENDING',
                ?, ?
            )
        """, (
            str(notification_id),
            str(message),
            now,
            now,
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

        return [
            dict(row)
            for row in rows
        ]

    finally:

        db.close()


def unit15_update_notification(
    notification_id,
    delivered,
    message_id=None,
):

    db = unit15_db()

    try:

        db.execute("""
            UPDATE unit15_notifications
            SET
                state = ?,
                attempts = attempts + 1,
                message_id = COALESCE(
                    ?,
                    message_id
                ),
                updated_at = ?
            WHERE notification_id = ?
            AND state != 'DELIVERED'
        """, (
            (
                "DELIVERED"
                if delivered
                else "PENDING"
            ),
            message_id,
            unit15_now_ms(),
            str(notification_id),
        ))

    finally:

        db.close()


# ============================================================
# END COMPLETE UNIT 15 V6 - PART 1 OF 3
# ZERO INDENTATION
# NEXT: PERFORMANCE / EQUITY / TELEGRAM
# ============================================================

# ============================================================
# COMPLETE UNIT 15 V6 REPLACEMENT
# PART 2 OF 3
# PERFORMANCE / EQUITY / TELEGRAM
# ZERO INDENTATION
# ============================================================


# ============================================================
# NORMALIZE EXCHANGE-CONFIRMED EXECUTED ORDERS
# INCLUDE PARTIAL FILLS AND TERMINAL PARTIAL FILLS
# ============================================================

def unit15_parse_order(order):

    D = _U15_D

    status = str(
        unit15_value(
            order,
            "status",
            "state",
            "orderStatus",
        ) or ""
    ).upper()

    qty = unit15_num(
        unit15_value(
            order,
            "executedQty",
            "filledQty",
            "filledSize",
            "executedQuantity",
            "dealSize",
        )
    )

    if qty is None or qty <= 0:

        return None, "NO_CONFIRMED_FILL"

    price = unit15_num(
        unit15_value(
            order,
            "avgPrice",
            "averagePrice",
            "fillPrice",
            "priceAvg",
            "executedPrice",
        )
    )

    if price is None or price <= 0:

        return None, "INVALID_PRICE"

    ts = unit15_ms(
        unit15_value(
            order,
            "lastFillTime",
            "fillTime",
            "updateTime",
            "updatedAt",
            "createdTime",
            "createTime",
            "cTime",
            "ctime",
            "createdAt",
            "timestamp",
            "time",
        )
    )

    if ts is None:

        return None, "INVALID_TIMESTAMP"

    oid = unit15_value(
        order,
        "orderId",
        "id",
        "clientOrderId",
        "newClientOrderId",
    )

    if oid is None:

        return None, "MISSING_ORDER_ID"

    symbol = str(
        order.get("symbol")
        or ""
    ).strip().upper()

    if not symbol:

        return None, "MISSING_SYMBOL"

    side = str(
        unit15_value(
            order,
            "side",
            "orderSide",
        ) or ""
    ).upper()

    direction = str(
        unit15_value(
            order,
            "positionSide",
            "holdSide",
            "posSide",
        ) or ""
    ).upper()

    action = str(
        unit15_value(
            order,
            "tradeSide",
            "tradeType",
            "offset",
        ) or ""
    ).upper()

    if (
        direction in ("LONG", "SHORT")
        and action not in ("OPEN", "CLOSE")
        and side in ("BUY", "SELL")
    ):

        action = (
            "OPEN"
            if (
                (direction == "LONG")
                == (side == "BUY")
            )
            else "CLOSE"
        )

    if (
        direction not in ("LONG", "SHORT")
        or action not in ("OPEN", "CLOSE")
    ):

        return None, "UNRESOLVED_DIRECTION"

    fully_filled = status in (
        "FILLED",
        "FULLY_FILLED",
        "FULL_FILLED",
        "FULLFILL",
    )

    client_id = str(
        unit15_value(
            order,
            "clientOrderId",
            "newClientOrderId",
            "clientOid",
        ) or ""
    )

    return {
        "id": str(oid),
        "client_id": client_id,
        "symbol": symbol,
        "time": ts,
        "qty": qty,
        "price": price,
        "direction": direction,
        "action": action,
        "status": status,
        "fully_filled": fully_filled,
        "partial_fill": not fully_filled,
    }, None


# ============================================================
# CONTRACT MULTIPLIER
# USE EXISTING CONFIGURATION WITHOUT MODIFYING UNIT 9
# ============================================================

def unit15_contract_multiplier(symbol):

    config = FRESH_RECONSTRUCTION_CONFIG

    exchange = config.get(
        "exchange", {}
    )

    active = str(
        exchange.get(
            "demo_order_symbol", ""
        )
    ).upper()

    if symbol == active:

        precision = config.get(
            "market_precision", {}
        )

        multiplier = unit15_num(
            precision.get(
                "contract_multiplier"
            )
        )

        if (
            multiplier is not None
            and multiplier > 0
        ):

            unit15_state_set(
                "MULTIPLIER:" + symbol,
                str(multiplier),
            )

            return multiplier

    saved = unit15_state_get(
        "MULTIPLIER:" + symbol,
        None,
    )

    multiplier = unit15_num(saved)

    if (
        multiplier is not None
        and multiplier > 0
    ):

        return multiplier
    return None


# ============================================================
# PERFORMANCE CALCULATION
# INDEPENDENT SYMBOL AND POSITION SIDE ACCOUNTING
# ============================================================

def unit15_analyze(
    orders,
    history_complete,
    start_ms,
    end_ms,
):

    D = _U15_D

    reasons = _U15_Counter()

    normalized = {}

    for order in orders:

        if not isinstance(order, dict):

            reasons["INVALID_RECORD"] += 1

            continue

        fill, error = (
            unit15_parse_order(order)
        )

        if fill is None:

            reasons[error] += 1

            continue

        key = (
            fill["symbol"],
            fill["id"],
        )

        previous = normalized.get(key)

        if (
            previous is None
            or (
                fill["qty"],
                fill["time"],
            ) >= (
                previous["qty"],
                previous["time"],
            )
        ):

            normalized[key] = fill

    fills = sorted(
        normalized.values(),
        key=lambda x: (
            x["time"],
            x["id"],
        ),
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

        if fill["time"] >= end_ms:

            continue

        symbol = fill["symbol"]

        direction = fill["direction"]

        key = (
            symbol,
            direction,
        )

        qty = fill["qty"]

        price = fill["price"]

        inside_window = (
            start_ms
            <= fill["time"]
            < end_ms
        )

        if inside_window:

            window_fills += 1

            if fill["fully_filled"]:

                window_full += 1

            else:

                window_partial += 1

        if symbol not in multipliers:

            multipliers[symbol] = (
                unit15_contract_multiplier(
                    symbol
                )
            )

        multiplier = multipliers[symbol]

        if multiplier is None:

            unknown_multiplier.add(symbol)

        if key not in positions:

            positions[key] = {
                "qty": D(0),
                "cost": D(0),
                "pnl": D(0),
                "unknown": False,
            }

        p = positions[key]

        if fill["action"] == "OPEN":

            p["qty"] += qty

            p["cost"] += qty * price

            continue

        if (
            p["qty"] <= 0
            or qty > p["qty"]
        ):

            unmatched += 1

            p["unknown"] = True

            p["qty"] = D(0)

            p["cost"] = D(0)

            p["pnl"] = D(0)

            continue

        average = (
            p["cost"] / p["qty"]
        )

        raw_pnl = (
            (price - average) * qty
            if direction == "LONG"
            else (average - price) * qty
        )

        if multiplier is None:

            pnl = None

            p["unknown"] = True

        else:

            pnl = raw_pnl * multiplier

            p["pnl"] += pnl

            if (
                inside_window
                and not p["unknown"]
            ):

                realized_window += pnl

        p["qty"] -= qty

        p["cost"] -= average * qty

        if p["qty"] == 0:

            if (
                inside_window
                and not p["unknown"]
            ):

                cycles.append({
                    "symbol": symbol,
                    "direction": direction,
                    "pnl": p["pnl"],
                    "closed_at": fill["time"],
                })

            p.update({
                "qty": D(0),
                "cost": D(0),
                "pnl": D(0),
                "unknown": False,
            })

    # --------------------------------------------------------
    # COMPLETED POSITION CYCLE SUMMARY
    # --------------------------------------------------------

    profit = sum(
        (
            item["pnl"]
            for item in cycles
            if item["pnl"] > 0
        ),
        D(0),
    )

    loss = sum(
        (
            -item["pnl"]
            for item in cycles
            if item["pnl"] < 0
        ),
        D(0),
    )

    for item in cycles:

        symbol = item["symbol"]

        if symbol not in symbol_results:

            symbol_results[symbol] = {
                "cycles": 0,
                "wins": 0,
                "losses": 0,
                "breakeven": 0,
                "gross_pnl": D(0),
            }

        summary = symbol_results[symbol]

        summary["cycles"] += 1

        summary["gross_pnl"] += (
            item["pnl"]
        )

        if item["pnl"] > 0:

            summary["wins"] += 1

        elif item["pnl"] < 0:

            summary["losses"] += 1

        else:

            summary["breakeven"] += 1

    provisional = bool(
        not history_complete
        or unmatched > 0
        or unknown_multiplier
        or any(
            count > 0
            for name, count
            in reasons.items()
            if name != "NO_CONFIRMED_FILL"
        )
    )

    return {
        "orders": len(orders),

        "executed_orders":
            window_fills,

        "fully_filled":
            window_full,

        "partially_filled":
            window_partial,

        "cycles":
            len(cycles),

        "wins":
            sum(
                item["pnl"] > 0
                for item in cycles
            ),

        "losses":
            sum(
                item["pnl"] < 0
                for item in cycles
            ),

        "breakeven":
            sum(
                item["pnl"] == 0
                for item in cycles
            ),

        "gross_profit":
            profit,

        "gross_loss":
            loss,

        "gross_pnl":
            profit - loss,

        "realized_window_pnl":
            realized_window,

        "unmatched":
            unmatched,

        "history_complete":
            bool(history_complete),

        "provisional":
            provisional,

        "unknown_multiplier":
            sorted(unknown_multiplier),

        "symbol_results":
            symbol_results,

        "diagnostics":
            dict(reasons),
    }


# ============================================================
# EXCHANGE EQUITY SNAPSHOT
# PERSIST IN SQLITE
# ============================================================

def unit15_equity_snapshot():

    rows = unit15_get(
        _UNIT15_BALANCE
    )

    if not isinstance(rows, list):

        raise RuntimeError(
            "UNIT 15 BALANCE RESPONSE INVALID"
        )

    for row in rows:

        if not isinstance(row, dict):

            continue

        asset = str(
            row.get("asset", "")
        ).upper()

        if asset != "SUSDT":

            continue

        for field in (
            "equity",
            "accountEquity",
            "totalEquity",
            "marginBalance",
        ):

            value = unit15_num(
                row.get(field)
            )

            if (
                value is not None
                and value >= 0
            ):

                snapshot = (
                    unit15_save_equity(
                        value,
                        field,
                    )
                )

                return snapshot

    raise RuntimeError(
        "UNIT 15 EQUITY FIELD UNAVAILABLE"
    )


# ============================================================
# PERSISTENT EQUITY COMPARISON
# ============================================================

def unit15_equity_change(
    start_ms,
    end_ms,
):

    a = unit15_equity_boundary(
        start_ms
    )

    b = unit15_equity_boundary(
        end_ms
    )

    if a is None or b is None:

        return None

    if a["field"] != b["field"]:

        return None

    if a["time_ms"] >= b["time_ms"]:

        return None

    change = (
        b["equity"] - a["equity"]
    )

    roi = (
        change * _U15_D(100)
        / a["equity"]
        if a["equity"] > 0
        else None
    )

    return {
        "starting":
            a["equity"],

        "ending":
            b["equity"],

        "change":
            change,

        "roi":
            roi,

        "starting_time_ms":
            a["time_ms"],

        "ending_time_ms":
            b["time_ms"],

        "field":
            a["field"],
    }


# ============================================================
# TELEGRAM API COMMUNICATION
# EXISTING RENDER CREDENTIALS
# ============================================================

def unit15_telegram_api(
    method,
    values,
):

    token = _u15_os.getenv(
        "TELEGRAM_BOT_TOKEN",
        "",
    ).strip()

    if not token:

        raise RuntimeError(
            "UNIT 15 TELEGRAM TOKEN MISSING"
        )

    request = _u15_http.Request(
        "https://api.telegram.org/bot"
        + token
        + "/"
        + method,

        data=_u15_url.urlencode(
            values
        ).encode("utf-8"),

        method="POST",
    )

    try:

        with _u15_http.urlopen(
            request,
            timeout=20,
        ) as response:

            reply = _u15_json.loads(
                response.read().decode(
                    "utf-8"
                )
            )

    except _u15_error.HTTPError as exc:

        raise RuntimeError(
            "TELEGRAM HTTP "
            + str(exc.code)
        ) from None

    except Exception as exc:

        raise RuntimeError(
            "TELEGRAM CONNECTION "
            + type(exc).__name__
        ) from None

    if (
        not isinstance(reply, dict)
        or reply.get("ok") is not True
    ):

        raise RuntimeError(
            "TELEGRAM ACKNOWLEDGEMENT FAILED"
        )

    return reply


# ============================================================
# TELEGRAM DELIVERY WITH ACTUAL ACKNOWLEDGEMENT
# ============================================================

def unit15_send_message(
    message,
    attempts=3,
):

    chat_id = _u15_os.getenv(
        "TELEGRAM_CHAT_ID",
        "",
    ).strip()

    if not chat_id:

        return {
            "delivered": False,
            "message_id": None,
            "error": "TELEGRAM_CHAT_ID_MISSING",
        }

    last_error = None

    for attempt in range(
        1,
        attempts + 1,
    ):

        try:

            reply = unit15_telegram_api(
                "sendMessage",
                {
                    "chat_id": chat_id,
                    "text": str(message),
                },
            )

            message_id = (
                reply.get("result", {})
                .get("message_id")
            )

            if message_id is None:

                raise RuntimeError(
                    "TELEGRAM MESSAGE ID MISSING"
                )

            print(
                "UNIT 15 TELEGRAM DELIVERY = PASS",
                flush=True,
            )

            print(
                "UNIT 15 TELEGRAM MESSAGE ID =",
                message_id,
                flush=True,
            )

            return {
                "delivered": True,
                "message_id": str(message_id),
                "error": None,
            }

        except Exception as exc:

            last_error = str(exc)[:150]

            print(
                "UNIT 15 TELEGRAM FAILURE =",
                attempt,
                last_error,
                flush=True,
            )

            if attempt < attempts:

                _u15_time.sleep(
                    3 * attempt
                )

    return {
        "delivered": False,
        "message_id": None,
        "error": last_error,
    }


# ============================================================
# PRESERVE EXISTING TELEGRAM SENDER INTERFACE
# USED BY EXISTING UNITS AND CONFIGURATION CONTROLLERS
# ============================================================

def unit15_telegram(message):

    result = unit15_send_message(
        message
    )

    return bool(
        result["delivered"]
    )


# ============================================================
# PERSISTENT NOTIFICATION QUEUE PROCESSOR
# ACCEPTANCE / REJECTION / QUEUED NOTIFICATIONS
# ============================================================

def unit15_flush_notifications():

    delivered_count = 0

    pending = (
        unit15_pending_notifications()
    )

    for record in pending[:20]:

        notification_id = (
            record["notification_id"]
        )

        result = unit15_send_message(
            record["message"],
            attempts=1,
        )

        unit15_update_notification(
            notification_id,

            result["delivered"],

            result.get("message_id"),
        )

        if result["delivered"]:

            delivered_count += 1

        else:

            print(
                "UNIT 15 NOTIFICATION RETRY =",
                notification_id,
                flush=True,
            )

    return delivered_count


# ============================================================
# FORMAT PERFORMANCE REPORT
# ============================================================

def unit15_format_report(
    hours,
    notification,
    start,
    end,
    summary,
    equity,
    symbols,
):

    count = summary["cycles"]

    wins = summary["wins"]

    winrate = (
        f"{wins * 100 / count:.2f}%"
        if count
        else "N/A"
    )

    lines = [
        "WEEX DEMO TRADING PERFORMANCE",
        "================================",
        f"Notification: {notification}",
        f"Period: {hours}h",
        (
            f"Window: {start:%Y-%m-%d %H:%M}"
            f" to {end:%Y-%m-%d %H:%M} WAT"
        ),
        (
            "Symbols: "
            + (
                ", ".join(symbols)
                if symbols
                else "N/A"
            )
        ),
        "",
        "EXECUTION SUMMARY",
        (
            "History orders scanned: "
            + str(summary["orders"])
        ),
        (
            "Executed orders: "
            + str(summary["executed_orders"])
        ),
        (
            "Fully filled: "
            + str(summary["fully_filled"])
        ),
        (
            "Partially filled: "
            + str(summary["partially_filled"])
        ),
        "",
        "COMPLETED POSITION CYCLES",
        f"Completed cycles: {count}",
        f"Winning cycles: {wins}",
        (
            "Losing cycles: "
            + str(summary["losses"])
        ),
        (
            "Break-even: "
            + str(summary["breakeven"])
        ),
        f"Gross win rate: {winrate}",
        (
            "Gross profit: "
            f"{summary['gross_profit']:.4f} SUSDT"
        ),
        (
            "Gross loss: "
            f"{summary['gross_loss']:.4f} SUSDT"
        ),
        (
            "Gross cycle P&L: "
            f"{summary['gross_pnl']:+.4f} SUSDT"
        ),
        (
            "Realized gross P&L in window: "
            f"{summary['realized_window_pnl']:+.4f}"
            " SUSDT"
        ),
        (
            "Unmatched closes: "
            + str(summary["unmatched"])
        ),
        (
            "History complete: "
            + str(summary["history_complete"])
        ),
        (
            "Provisional: "
            + str(summary["provisional"])
        ),
        "Fees/funding: Unverified",
        "Net trading P&L: Unverified",
    ]

    if summary["unknown_multiplier"]:

        lines.append(
            "Missing contract multiplier: "
            + ", ".join(
                summary["unknown_multiplier"]
            )
        )

    if summary["symbol_results"]:

        lines.extend([
            "",
            "PER-SYMBOL PERFORMANCE",
            "================================",
        ])

        for symbol, item in (
            summary["symbol_results"].items()
        ):

            lines.append(
                f"{symbol}: "
                f"{item['cycles']} cycles | "
                f"W:{item['wins']} "
                f"L:{item['losses']} | "
                f"{item['gross_pnl']:+.4f} SUSDT"
            )

    lines.extend([
        "",
        "EQUITY-BASED PERFORMANCE",
        "================================",
    ])

    if equity is None:

        lines.extend([
            "Starting equity: N/A",
            "Ending equity: N/A",
            "Equity change: N/A",
            "Equity ROI: N/A",
            "Comparable snapshots unavailable",
        ])

    else:

        roi = (
            f"{equity['roi']:+.2f}%"
            if equity["roi"] is not None
            else "N/A"
        )

        lines.extend([
            (
                "Starting equity: "
                f"{equity['starting']:.4f} SUSDT"
            ),
            (
                "Ending equity: "
                f"{equity['ending']:.4f} SUSDT"
            ),
            (
                "Equity change: "
                f"{equity['change']:+.4f} SUSDT"
            ),
            f"Equity ROI: {roi}",
            "Deposits/withdrawals: Unverified",
        ])

    return "\n".join(lines)


# ============================================================
# PERFORMANCE REPORT EXECUTOR
# PERSIST DELIVERY ONLY AFTER TELEGRAM ACK
# ============================================================

def unit15_report(
    hours=8,
    notification="ON_DEMAND",
    end=None,
    report_key=None,
):

    global _UNIT15_LAST_REPORT

    if hours not in (1, 8, 24):

        raise ValueError(
            "UNIT 15 INVALID REPORT HOURS"
        )

    if not _UNIT15_LOCK.acquire(
        blocking=False
    ):

        print(
            "UNIT 15 REPORT ALREADY RUNNING",
            flush=True,
        )

        return False

    try:

        end = end or unit15_now()

        start = end - _U15_TD(
            hours=hours
        )

        start_ms = int(
            start.timestamp() * 1000
        )

        end_ms = int(
            end.timestamp() * 1000
        )

        if report_key is None:

            report_key = (
                str(notification)
                + ":"
                + str(hours)
                + ":"
                + str(end_ms)
            )

        unit15_register_report(
            report_key,
            hours,
            notification,
            end_ms,
        )

        if unit15_report_delivered(
            report_key
        ):

            return True

        history = unit15_all_history()

        summary = unit15_analyze(
            history["orders"],
            history["complete"],
            start_ms,
            end_ms,
        )

        equity = unit15_equity_change(
            start_ms,
            end_ms,
        )

        report = unit15_format_report(
            hours,
            notification,
            start,
            end,
            summary,
            equity,
            history["symbols"],
        )

        if history["failures"]:

            report += (
                "\n\nUnavailable symbol history: "
                + ", ".join(
                    history["failures"]
                )
            )

        print(
            report,
            flush=True,
        )

        # Telegram has a message length limit.
        # Split long reports at line boundaries.

        messages = []

        current = ""

        for line in report.splitlines():

            if len(current) + len(line) + 1 > 3500:

                if current:

                    messages.append(current)

                current = ""

            current += (
                ("\n" if current else "")
                + line
            )

        if current:

            messages.append(current)

        delivery = {
            "delivered": True,
            "message_id": None,
            "error": None,
        }

        for message in messages:

            delivery = unit15_send_message(
                message
            )

            if not delivery["delivered"]:

                break

        unit15_update_delivery(
            report_key,

            delivery["delivered"],

            delivery.get("message_id"),

            delivery.get("error"),
        )

        if delivery["delivered"]:

            _UNIT15_LAST_REPORT = summary

            unit15_state_set(
                "LAST_REPORT",
                summary,
            )

        print(
            "UNIT 15 TELEGRAM SENT =",
            delivery["delivered"],
            flush=True,
        )

        return bool(
            delivery["delivered"]
        )

    except Exception as exc:

        print(
            "UNIT 15 REPORT ERROR =",
            type(exc).__name__,
            str(exc)[:150],
            flush=True,
        )

        if report_key is not None:

            try:

                unit15_update_delivery(
                    report_key,
                    False,
                    error=str(exc)[:150],
                )

            except Exception:

                pass

        return False

    finally:

        _UNIT15_LOCK.release()


# ============================================================
# EQUITY POLLING
# RESTART-PERSISTENT SNAPSHOTS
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

        symbol = unit15_register_symbol()

        if symbol:

            unit15_contract_multiplier(
                symbol
            )

        snapshot = (
            unit15_equity_snapshot()
        )

        print(
            "UNIT 15 EQUITY SNAPSHOT =",
            snapshot["equity"],
            flush=True,
        )

        return snapshot

    except Exception as exc:

        print(
            "UNIT 15 EQUITY UNAVAILABLE =",
            type(exc).__name__,
            str(exc)[:150],
            flush=True,
        )

        return None


# ============================================================
# END COMPLETE UNIT 15 V6 - PART 2 OF 3
# ZERO INDENTATION
# NEXT: COMMANDS / SCHEDULER / WORKER / ACTIVATION
# ============================================================

# ============================================================
# COMPLETE UNIT 15 V6 REPLACEMENT
# PART 3 OF 3
# COMMANDS / SCHEDULER / WORKER / ACTIVATION
# ZERO INDENTATION
# ============================================================


# ============================================================
# PERSISTENT TELEGRAM COMMAND RECEPTION
# STORE COMMAND BEFORE ADVANCING OFFSET
# ============================================================

def unit15_poll_commands():

    if not UNIT15_ON_DEMAND:

        return []

    chat_id = _u15_os.getenv(
        "TELEGRAM_CHAT_ID",
        "",
    ).strip()

    token = _u15_os.getenv(
        "TELEGRAM_BOT_TOKEN",
        "",
    ).strip()

    if not token or not chat_id:

        return []

    offset = unit15_state_get(
        "TELEGRAM_OFFSET",
        None,
    )

    query = {
        "timeout": 0,
        "limit": 100,
    }

    if offset is not None:

        query["offset"] = int(offset)

    reply = unit15_telegram_api(
        "getUpdates",
        query,
    )

    updates = reply.get(
        "result",
        [],
    )

    aliases = {
        "/report": 8,
        "/report1h": 1,
        "/report8h": 8,
        "/report24h": 24,
    }

    received = []

    for update in sorted(
        updates,
        key=lambda item: item.get(
            "update_id", 0
        ),
    ):

        uid = update.get(
            "update_id"
        )

        if uid is None:

            continue

        uid = int(uid)

        message = (
            update.get("message")
            or update.get("edited_message")
            or {}
        )

        sender = str(
            (
                message.get("chat")
                or {}
            ).get("id")
        )

        if sender == chat_id:

            text = str(
                message.get("text", "")
            ).strip()

            command = (
                text.split(" ", 1)[0]
                .split("@", 1)[0]
                .lower()
            )

            hours = aliases.get(
                command
            )

            if hours is not None:

                unit15_store_command(
                    uid,
                    command,
                    hours,
                )

                received.append(hours)

                print(
                    "UNIT 15 COMMAND RECEIVED =",
                    command,
                    flush=True,
                )

        # Advance offset only after
        # recognized commands are persisted.

        offset = max(
            int(offset or 0),
            uid + 1,
        )

        unit15_state_set(
            "TELEGRAM_OFFSET",
            offset,
        )

    return received


# ============================================================
# EXECUTE PERSISTENT ON-DEMAND REPORT COMMANDS
# FAILED DELIVERY REMAINS PENDING
# ============================================================

def unit15_process_commands():

    if not UNIT15_ON_DEMAND:

        return 0

    completed = 0

    commands = (
        unit15_pending_commands()
    )

    for record in commands[:10]:

        uid = int(
            record["update_id"]
        )

        hours = int(
            record["report_hours"]
        )

        report_key = (
            "COMMAND:" + str(uid)
        )

        if unit15_report_delivered(
            report_key
        ):

            unit15_complete_command(
                uid
            )

            completed += 1

            continue

        end = _U15_DT.fromtimestamp(
            record["received_at"] / 1000,
            tz=_UNIT15_TZ,
        )

        try:

            delivered = unit15_report(
                hours=hours,

                notification="ON_DEMAND",

                end=end,

                report_key=report_key,
            )

        except Exception as exc:

            delivered = False

            print(
                "UNIT 15 COMMAND ERROR =",
                type(exc).__name__,
                flush=True,
            )

        if delivered:

            unit15_complete_command(
                uid
            )

            completed += 1

            print(
                "UNIT 15 COMMAND COMPLETED =",
                uid,
                flush=True,
            )

        else:

            print(
                "UNIT 15 COMMAND RETRY =",
                uid,
                flush=True,
            )

    return completed


# ============================================================
# SCHEDULED REPORTING WINDOWS
# 05:00 / 13:00 / 21:00 WAT
# ============================================================

def unit15_due_slots(now):

    slots = []

    for days_back in (1, 0):

        day = (
            now
            - _U15_TD(days=days_back)
        ).date()

        for hour in _UNIT15_SLOTS:

            slot = _U15_DT(
                day.year,
                day.month,
                day.day,
                hour,
                0,
                tzinfo=_UNIT15_TZ,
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


# ============================================================
# REGISTER DUE SCHEDULED REPORTS
# PERSIST BEFORE ATTEMPTING DELIVERY
# ============================================================

def unit15_register_due_reports():

    if not UNIT15_8H_ENABLED:

        return 0

    now = unit15_now()

    count = 0

    for slot in unit15_due_slots(now):

        key = (
            "SCHEDULED:"
            + slot.strftime(
                "%Y-%m-%d %H:%M"
            )
        )

        if unit15_report_delivered(key):

            continue

        unit15_register_report(
            report_key=key,

            hours=8,

            notification="SCHEDULED_8H",

            window_end=int(
                slot.timestamp() * 1000
            ),
        )

        count += 1

    return count


# ============================================================
# READ PENDING SCHEDULED REPORTS
# SURVIVES RENDER RESTART
# ============================================================

def unit15_pending_scheduled_reports():

    db = unit15_db()

    try:

        rows = db.execute("""
            SELECT *
            FROM unit15_report_delivery

            WHERE state = 'PENDING'

            AND notification =
                'SCHEDULED_8H'

            ORDER BY window_end

        """).fetchall()

        return [
            dict(row)
            for row in rows
        ]

    finally:

        db.close()


# ============================================================
# SCHEDULED REPORT DELIVERY EXECUTOR
# NO PREMATURE DELIVERY COMPLETION
# ============================================================

def unit15_process_scheduled_reports():

    if not UNIT15_8H_ENABLED:

        return 0

    unit15_register_due_reports()

    completed = 0

    pending = (
        unit15_pending_scheduled_reports()
    )

    for record in pending[:3]:

        key = record["report_key"]

        end = _U15_DT.fromtimestamp(
            record["window_end"] / 1000,
            tz=_UNIT15_TZ,
        )

        print(
            "UNIT 15 SCHEDULE SLOT DUE =",
            key,
            flush=True,
        )

        delivered = unit15_report(
            hours=int(
                record["report_hours"]
            ),

            notification="SCHEDULED_8H",

            end=end,

            report_key=key,
        )

        if delivered:

            completed += 1

            print(
                "UNIT 15 SCHEDULE DELIVERED =",
                key,
                flush=True,
            )

        else:

            print(
                "UNIT 15 SCHEDULE RETRY =",
                key,
                flush=True,
            )

    return completed


# ============================================================
# MANUAL POSITION CONTROLLER STATUS
# PRESERVE EXISTING CONTROLLER INTERFACE
# ============================================================

def unit15_manual_controller_status():

    command = _u15_os.getenv(
        "DEMO_POSITION_CONTROL",
        "OFF",
    ).strip().upper()

    armed = (
        _u15_os.getenv(
            "DEMO_CONTROL_ARM",
            "NO",
        ).strip().upper() == "YES"
    )

    valid = {
        "OFF",
        "INSPECT",
        "STATUS",
        "CLOSE_LONG",
        "CLOSE_SHORT",
        "CLOSE_ALL",
    }

    return {
        "manual_controller_available":
            True,

        "manual_command":
            command,

        "manual_command_valid":
            command in valid,

        "manual_close_armed":
            armed,

        "manual_control_active":
            command != "OFF",

        "reporting_independent":
            True,

        "exchange_write":
            False,
    }


# ============================================================
# UNIT 14 EXECUTION NOTIFICATION
# USE CONFIRMED TRANSACTION IDENTITIES
# ============================================================

def unit15_queue_execution_notice(
    symbol,
    side,
    action,
    execution,
):

    if not isinstance(
        execution, dict
    ):

        return False

    confirmed = unit15_num(
        execution.get(
            "confirmed_filled",
            "0"
        )
    ) or _U15_D(0)

    complete = bool(
        execution.get("complete")
        or execution.get("confirmed")
    )

    if not complete or confirmed <= 0:

        return False

    order_id = (
        execution.get(
            "exchange_order_id"
        )
        or execution.get("order_id")
        or execution.get("client_id")
    )

    if not order_id:

        return False

    notification_id = (
        "EXECUTION:"
        + str(symbol)
        + ":"
        + str(action)
        + ":"
        + str(order_id)
    )

    message = (
        "WEEX DEMO EXECUTION\n"
        + str(symbol)
        + "\n"
        + "Position: "
        + str(side)
        + "\n"
        + "Action: "
        + str(action)
        + "\n"
        + "Confirmed quantity: "
        + str(confirmed)
        + "\n"
        + "Order ID: "
        + str(order_id)
        + "\n"
        + "Status: CONFIRMED"
    )

    unit15_queue_notification(
        notification_id,
        message,
    )

    return True


# ============================================================
# PROCESS UNIT 14 INDEPENDENT POSITION RESULTS
# NO TRADING AUTHORIZATION OR EXECUTION GATE
# ============================================================

def unit15_process_unit14_result(
    unit_14_result,
):

    if not isinstance(
        unit_14_result,
        dict,
    ):

        return {
            "received": False,
            "notifications": 0,
        }

    _, active_symbol = (
        unit15_active_symbols()
    )

    symbol = (
        unit_14_result.get("symbol")
        or active_symbol
    )

    outcomes = unit_14_result.get(
        "position_results",
        [],
    )

    if not outcomes:

        outcomes = [
            unit_14_result
        ]

    queued = 0

    for outcome in outcomes:

        if not isinstance(
            outcome,
            dict,
        ):

            continue

        side = str(
            outcome.get(
                "position_side",
                "",
            )
        ).upper()

        stage = outcome.get(
            "stage"
        )

        # ----------------------------------------------------
        # HEDGE AND RECOVERY TRANSACTIONS
        # ----------------------------------------------------

        if stage in (
            "H1", "H2", "R1", "R2"
        ):

            close_record = outcome.get(
                "close_record",
                {},
            )

            open_record = outcome.get(
                "open_record",
                {},
            )

            close_action, open_action = (
                unit_14_pair_actions(stage)
            )

            opposite = (
                unit_14_opposite_side(side)
                if side in ("LONG", "SHORT")
                else ""
            )

            if stage in ("H1", "H2"):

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
                    close_record,
                )
            )

            queued += int(
                unit15_queue_execution_notice(
                    symbol,
                    open_side,
                    open_action,
                    open_record,
                )
            )

        # ----------------------------------------------------
        # BACKUP EXECUTION
        # ----------------------------------------------------

        backup = outcome.get(
            "backup_execution",
            {},
        )

        if backup:

            action = backup.get(
                "action"
            ) or (
                "B"
                + str(
                    outcome.get(
                        "backup_submitted_stage",
                        "",
                    )
                )
            )

            queued += int(
                unit15_queue_execution_notice(
                    symbol,
                    side,
                    action,
                    backup,
                )
            )

        # ----------------------------------------------------
        # ATR BREAK-EVEN CLOSE
        # ----------------------------------------------------

        breakeven = outcome.get(
            "breakeven_execution",
            {},
        )

        if breakeven:

            queued += int(
                unit15_queue_execution_notice(
                    symbol,
                    side,
                    "BE-C",
                    breakeven,
                )
            )

        # ----------------------------------------------------
        # TP3 TRAILING CLOSE
        # ----------------------------------------------------

        tp3 = outcome.get(
            "tp3_execution",
            {},
        )

        if tp3:

            queued += int(
                unit15_queue_execution_notice(
                    symbol,
                    side,
                    "TP3-C",
                    tp3,
                )
            )

    return {
        "received": True,
        "notifications": queued,
    }


# ============================================================
# STARTUP REPORTING DIAGNOSTIC
# ============================================================

def unit15_startup_notification():

    if not UNIT15_STARTUP_NOTIFY:

        return False

    market, demo = (
        unit15_active_symbols()
    )

    message = (
        "WEEX DEMO UNIT 15 V6\n"
        "Reporting worker started\n"
        f"Market symbol: {market}\n"
        f"Demo symbol: {demo}\n"
        "Schedule: 05:00 / 13:00 / 21:00 WAT\n"
        "Commands: /report, /report1h, "
        "/report8h, /report24h\n"
        "SQLite reporting: ENABLED\n"
        "Reporting independent of BOT_MODE\n"
        "Startup time: "
        + unit15_now().strftime(
            "%Y-%m-%d %H:%M:%S WAT"
        )
    )

    return unit15_telegram(
        message
    )


# ============================================================
# CONTINUOUS REPORTING WORKER
# INDEPENDENT TASK EXECUTION
# ============================================================

def unit15_worker():

    print("=" * 80, flush=True)

    print(
        "UNIT 15 V6 REPORTING WORKER STARTED",
        flush=True,
    )

    print(
        "UNIT 15 SCHEDULE = "
        "05:00 / 13:00 / 21:00 WAT",
        flush=True,
    )

    print(
        "UNIT 15 SQLITE DATABASE =",
        _UNIT15_DB_PATH,
        flush=True,
    )

    print(
        "UNIT 15 EXCHANGE WRITE = NONE",
        flush=True,
    )

    try:

        success = (
            unit15_startup_notification()
        )

        print(
            "UNIT 15 STARTUP TELEGRAM =",
            success,
            flush=True,
        )

    except Exception as exc:

        print(
            "UNIT 15 STARTUP ERROR =",
            type(exc).__name__,
            flush=True,
        )

    while True:

        # ----------------------------------------------------
        # REGISTER ACTIVE SYMBOL
        # ----------------------------------------------------

        try:

            symbol = (
                unit15_register_symbol()
            )

            if symbol:

                unit15_contract_multiplier(
                    symbol
                )

        except Exception as exc:

            print(
                "UNIT 15 SYMBOL REGISTER ERROR =",
                type(exc).__name__,
                flush=True,
            )

        # ----------------------------------------------------
        # EQUITY SNAPSHOTS
        # ----------------------------------------------------

        try:

            unit15_poll_equity()

        except Exception as exc:

            print(
                "UNIT 15 EQUITY LOOP ERROR =",
                type(exc).__name__,
                flush=True,
            )

        # ----------------------------------------------------
        # PERSISTENT NOTIFICATIONS
        # ----------------------------------------------------

        try:

            unit15_flush_notifications()

        except Exception as exc:

            print(
                "UNIT 15 NOTIFICATION ERROR =",
                type(exc).__name__,
                flush=True,
            )

        # ----------------------------------------------------
        # RECEIVE TELEGRAM COMMANDS
        # ----------------------------------------------------

        if UNIT15_ON_DEMAND:

            try:

                unit15_poll_commands()

            except Exception as exc:

                print(
                    "UNIT 15 TELEGRAM POLLING ERROR =",
                    type(exc).__name__,
                    flush=True,
                )

            # Command reception failure does not
            # prevent previously stored commands.

            try:

                unit15_process_commands()

            except Exception as exc:

                print(
                    "UNIT 15 COMMAND EXECUTION ERROR =",
                    type(exc).__name__,
                    flush=True,
                )

        # ----------------------------------------------------
        # SCHEDULED REPORT DELIVERY
        # ----------------------------------------------------

        if UNIT15_8H_ENABLED:

            try:

                unit15_process_scheduled_reports()

            except Exception as exc:

                print(
                    "UNIT 15 SCHEDULER ERROR =",
                    type(exc).__name__,
                    flush=True,
                )

        _u15_time.sleep(
            _UNIT15_POLL_SECONDS
        )


# ============================================================
# START ONE REPORTING WORKER
# NO DUPLICATE THREAD ACTIVATION
# ============================================================

def unit15_start_worker():

    global _UNIT15_THREAD

    if not UNIT15_ENABLED:

        return "DISABLED"

    with _UNIT15_WORKER_LOCK:

        if (
            _UNIT15_THREAD is not None
            and _UNIT15_THREAD.is_alive()
        ):

            return "RUNNING"

        worker = _u15_thread.Thread(
            target=unit15_worker,

            name="WEEX-UNIT15-REPORTING",

            daemon=False,
        )

        _UNIT15_THREAD = worker

        worker.start()

    return "RUNNING"


# ============================================================
# ORIGINAL UNIT 15 HYBRID ADAPTER
# UNIT 14 -> UNIT 15
# ============================================================

def fresh_unit_15_hybrid_adapter(
    config,
    unit_14_result,
):

    errors = []

    status = "NOT_STARTED"

    received = (
        unit_14_result
        if isinstance(
            unit_14_result,
            dict,
        )
        else {}
    )

    manual_status = (
        unit15_manual_controller_status()
    )

    notification_result = {
        "received": False,
        "notifications": 0,
    }

    # --------------------------------------------------------
    # SYMBOL DIAGNOSTIC
    # NOT AN EXECUTION AUTHORIZATION CONDITION
    # --------------------------------------------------------

    try:

        unit15_configuration_check()

    except Exception as exc:

        errors.append(
            "CONFIGURATION:"
            + type(exc).__name__
        )

    # --------------------------------------------------------
    # REGISTER SYMBOL AND CONTRACT MULTIPLIER
    # --------------------------------------------------------

    try:

        symbol = unit15_register_symbol()

        if symbol:

            unit15_contract_multiplier(
                symbol
            )

    except Exception as exc:

        errors.append(
            "SYMBOL:"
            + type(exc).__name__
        )

    # --------------------------------------------------------
    # UNIT 14 RESULT HANDOVER
    # --------------------------------------------------------

    try:

        notification_result = (
            unit15_process_unit14_result(
                received
            )
        )

    except Exception as exc:

        errors.append(
            "HANDOVER:"
            + type(exc).__name__
        )

    # --------------------------------------------------------
    # REPORTING WORKER ACTIVATION
    # --------------------------------------------------------

    try:

        status = unit15_start_worker()

    except Exception as exc:

        status = "WORKER_START_ERROR"

        errors.append(
            "WORKER:"
            + type(exc).__name__
        )

    print(
        "UNIT 15 RECEIVED UNIT 14 STATUS =",
        received.get("status"),
        flush=True,
    )

    print(
        "UNIT 15 HYBRID ADAPTER STATUS =",
        status,
        flush=True,
    )

    print(
        "UNIT 15 MANUAL CONTROLLER =",
        manual_status["manual_command"],
        flush=True,
    )

    print(
        "UNIT 15 REPORTING ERRORS =",
        errors,
        flush=True,
    )

    return {
        "unit": 15,

        "version": "V6",

        "status": status,

        "unit_14_status":
            received.get("status"),

        "unit_14_position_results":
            received.get(
                "position_results",
                [],
            ),

        "unit_14_exchange_write":
            bool(
                received.get(
                    "exchange_write",
                    False,
                )
            ),

        "exchange_write":
            False,

        "real_cash_execution":
            False,

        "scheduled_8h_enabled":
            UNIT15_8H_ENABLED,

        "on_demand_enabled":
            UNIT15_ON_DEMAND,

        "performance_report_hours":
            (1, 8, 24),

        "timezone":
            "Africa/Lagos",

        "manual_controller":
            manual_status,

        "notification_result":
            notification_result,

        "reporting_independent":
            True,

        "errors":
            errors,
    }


# ============================================================
# NONBLOCKING LOCAL VALIDATION
# NO TELEGRAM OR EXCHANGE REQUESTS
# ============================================================

def unit15_validation_v4():

    tests = {}

    print("=" * 80, flush=True)

    print(
        "UNIT 15 V6 VALIDATION START",
        flush=True,
    )

    # --------------------------------------------------------
    # SQLITE
    # --------------------------------------------------------

    try:

        db = unit15_db()

        db.close()

        tests["SQLITE"] = True

    except Exception:

        tests["SQLITE"] = False

    # --------------------------------------------------------
    # UNIT 14 HANDOVER
    # --------------------------------------------------------

    tests["UNIT14_HANDOVER"] = (
        isinstance(
            globals().get(
                "FRESH_RECONSTRUCTION_UNIT_14_RESULT"
            ),
            dict,
        )
    )

    # --------------------------------------------------------
    # SCHEDULE
    # --------------------------------------------------------

    tests["THREE_REPORT_SLOTS"] = (
        _UNIT15_SLOTS
        == (5, 13, 21)
    )

    tests["LAGOS_TIMEZONE"] = (
        str(_UNIT15_TZ)
        == "Africa/Lagos"
    )

    test_now = _U15_DT(
        2026,
        11,
        28,
        5,
        1,
        tzinfo=_UNIT15_TZ,
    )

    due = unit15_due_slots(
        test_now
    )

    tests["MISSED_MINUTE_CATCHUP"] = (
        any(
            slot.hour == 5
            and slot.minute == 0
            for slot in due
        )
    )

    tests["NO_FUTURE_REPORT"] = (
        all(
            slot <= test_now
            for slot in due
        )
    )

    # --------------------------------------------------------
    # PARTIAL FILL NORMALIZATION
    # --------------------------------------------------------

    partial_order = {
        "orderId": "LOCAL-TEST-1",

        "symbol": "NEARSUSDT",

        "status": "CANCELED",

        "executedQty": "6.5",

        "avgPrice": "3.1",

        "updateTime": "1795842000000",

        "side": "SELL",

        "positionSide": "LONG",
    }

    parsed, error = (
        unit15_parse_order(
            partial_order
        )
    )

    tests["PARTIAL_FILL_INCLUDED"] = (
        parsed is not None
        and error is None
        and parsed["qty"] == _U15_D("6.5")
        and parsed["partial_fill"]
        and parsed["action"] == "CLOSE"
    )

    # --------------------------------------------------------
    # ZERO FILL EXCLUSION
    # --------------------------------------------------------

    zero_order = dict(
        partial_order
    )

    zero_order["executedQty"] = "0"

    parsed, error = (
        unit15_parse_order(
            zero_order
        )
    )

    tests["ZERO_FILL_EXCLUDED"] = (
        parsed is None
        and error == "NO_CONFIRMED_FILL"
    )

    # --------------------------------------------------------
    # EXISTING INTERFACES
    # --------------------------------------------------------

    tests["TELEGRAM_INTERFACE"] = (
        callable(unit15_telegram)
    )

    tests["REPORT_INTERFACE"] = (
        callable(unit15_report)
    )

    tests["SHARED_AUTHENTICATION"] = (
        callable(
            globals().get(
                "unit_13_v4_signed_request"
            )
        )
    )

    tests["UNIVERSAL_SYMBOL_INTERFACE"] = (
        callable(
            globals().get(
                "unit_13_14_active_symbols"
            )
        )
    )

    tests["MANUAL_CONTROLLER_INTERFACE"] = (
        callable(
            unit15_manual_controller_status
        )
    )

    # --------------------------------------------------------
    # VALIDATION REPORT
    # --------------------------------------------------------

    for name, passed in tests.items():

        print(
            "UNIT 15 TEST:",
            name,
            "=",
            "PASS" if passed else "FAIL",
            flush=True,
        )

    passed = sum(
        bool(value)
        for value in tests.values()
    )

    failed = len(tests) - passed

    print(
        "UNIT 15 TESTS PASSED =",
        passed,
        flush=True,
    )

    print(
        "UNIT 15 TESTS FAILED =",
        failed,
        flush=True,
    )

    print(
        "UNIT 15 V6 VALIDATION RESULT =",
        "PASS" if failed == 0 else "FAIL",
        flush=True,
    )

    # Diagnostic result only.
    # Do not terminate trading initialization.

    return failed == 0


# ============================================================
# UNIT 15 ACTIVATION
# PRESERVE ORIGINAL GLOBAL VARIABLE NAMES
# ============================================================

try:

    FRESH_UNIT_15_VALIDATION_READY = (
        unit15_validation_v4()
    )

except Exception as exc:

    FRESH_UNIT_15_VALIDATION_READY = False

    print(
        "UNIT 15 VALIDATION ERROR =",
        type(exc).__name__,
        flush=True,
    )


FRESH_RECONSTRUCTION_UNIT_15_RESULT = (
    fresh_unit_15_hybrid_adapter(
        FRESH_RECONSTRUCTION_CONFIG,
        FRESH_RECONSTRUCTION_UNIT_14_RESULT,
    )
)


print(
    "FRESH RECONSTRUCTION UNIT 15 V6 READY =",
    FRESH_UNIT_15_VALIDATION_READY,
    flush=True,
)

print(
    "UNIT 15 FINAL STATUS =",
    FRESH_RECONSTRUCTION_UNIT_15_RESULT.get(
        "status"
    ),
    flush=True,
)


# ============================================================
# END COMPLETE UNIT 15 V6 REPLACEMENT
# END PART 3 OF 3
# ZERO INDENTATION
# ============================================================
#
# PRESERVE ALL EXISTING DOWNSTREAM SECTIONS:
#
# - UNIT 9 SYMBOL CONTRACT SPECIFICATIONS
# - UNIT 8 TP NET ROI ACCEPTANCE CONTROLLER
# - UNIT 8 INITIAL_USDT ACCEPTANCE CONTROLLER
# - UNIVERSAL SYMBOL SWITCHING
# - ENTRY PIPELINE REFRESH
# - CONTINUOUS SCAN LOOP
# - MANUAL DEMO POSITION CONTROLLER
#
# ============================================================


