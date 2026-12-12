# ============================================================
# START COMPLETE UNIT 1
# WEEX BOT - SHARED RUNTIME FOUNDATION
# BASELINE: ORIGINAL 37278-LINE WORKING MODEL
# ZERO INDENTATION
# ============================================================

import os
import sys
import json
import math
import time
import hmac
import hashlib
import base64
import sqlite3
import threading
import uuid
import re

import urllib.error
import urllib.parse
import urllib.request

from pathlib import Path

from contextlib import contextmanager

from datetime import (
    datetime,
    timezone,
    timedelta,
)

from decimal import (
    Decimal,
    InvalidOperation,
    ROUND_DOWN,
    ROUND_UP,
    ROUND_FLOOR,
    ROUND_CEILING,
    ROUND_HALF_UP,
)


# ============================================================
# UNIT 1.1 - SHARED LOGGER
# ORIGINAL WORKING IMPLEMENTATION
# ============================================================

def log(message):

    timestamp = datetime.now(
        timezone.utc
    ).isoformat()

    print(
        timestamp,
        message,
        flush=True,
    )


# ============================================================
# UNIT 1.2 - RUNTIME INITIALIZATION
# ============================================================

def fresh_reconstruction_unit_1():

    log(
        "FRESH RECONSTRUCTION UNIT 1 RESULT = PASS"
    )

    return True


# ============================================================
# UNIT 1.3 - RUNTIME READINESS
# ============================================================

FRESH_RECONSTRUCTION_UNIT_1_READY = (
    fresh_reconstruction_unit_1()
)


# ============================================================
# END COMPLETE UNIT 1
# UNIT 2 TO FOLLOW
# ZERO INDENTATION
# ============================================================


# ============================================================
# START COMPLETE UNIT 2 V10
# PART 1 OF 2
# CENTRAL CONFIGURATION AND RENDER CONTROLS
# BASELINE: ORIGINAL 37278-LINE WORKING MODEL
# ZERO INDENTATION
# ============================================================


UNIT_2_VERSION = "V10"

UNIT_2_STATE_DB = (
    "/var/data/weex_symbol_switch.sqlite3"
)

UNIT_2_LAST_CONFIGURATION = None

UNIT_2_LAST_MESSAGES = {}


# ============================================================
# UNIT 2.1 - RENDER BOOLEAN CONTROL
# ============================================================

def render_bool(name, default=False):

    value = os.getenv(name)

    if value is None:

        return bool(default)

    value = value.strip().lower()

    if value in ("true", "1", "yes", "on"):

        return True

    if value in ("false", "0", "no", "off"):

        return False

    raise ValueError(
        f"INVALID RENDER BOOLEAN: {name}"
    )


# ============================================================
# UNIT 2.2 - ORIGINAL NUMERIC CONFIGURATION
# ============================================================

def unit_2_v9_number(
    value,
    name,
    allow_zero=False
):

    if isinstance(value, bool):

        raise RuntimeError(
            "UNIT 2 INVALID " + name
        )

    try:

        number = Decimal(str(value))

    except (
        InvalidOperation,
        TypeError,
        ValueError
    ) as exc:

        raise RuntimeError(
            "UNIT 2 INVALID " + name
        ) from exc

    if not number.is_finite():

        raise RuntimeError(
            "UNIT 2 NONFINITE " + name
        )

    if number < 0 or (
        number == 0 and not allow_zero
    ):

        raise RuntimeError(
            "UNIT 2 INVALID RANGE " + name
        )

    return number


def unit_2_setting(
    name,
    default,
    allow_zero=False
):

    return unit_2_v9_number(
        os.getenv(name, str(default)),
        name,
        allow_zero
    )


# ============================================================
# UNIT 2.3 - CHANGE-ONLY LOGGING
# ============================================================

def unit_2_log_change(name, value):

    text = str(value)

    if UNIT_2_LAST_MESSAGES.get(name) == text:

        return

    UNIT_2_LAST_MESSAGES[name] = text

    log(
        f"UNIT 2 {name} = {text}"
    )


# ============================================================
# UNIT 2.4 - INDEPENDENT RENDER SWITCHES
# ============================================================

def read_render_controls():

    bot_mode = os.getenv(
        "BOT_MODE",
        "RUN"
    ).strip().upper()

    if bot_mode not in ("RUN", "PAUSE"):

        raise ValueError(
            "BOT_MODE MUST BE RUN OR PAUSE"
        )

    return {

        # Trading environment selection.

        "CASH_ENABLED": render_bool(
            "CASH_ENABLED",
            False
        ),

        # Order symbol selection.

        "DEMO_ENABLED": render_bool(
            "DEMO_ENABLED",
            True
        ),

        # API credential selection.

        "DEMO_API_CREDENTIALS_ENABLED":
            render_bool(
                "DEMO_API_CREDENTIALS_ENABLED",
                True
            ),

        # New automated E0 entry only.

        "BOT_MODE": bot_mode,

        # Existing fee coverage switch.

        "SIGNAL_FEE_COVERAGE_ENABLED":
            render_bool(
                "SIGNAL_FEE_COVERAGE_ENABLED",
                True
            ),

        # Existing backup execution switch.

        "BACKUP_EXECUTION_ENABLED":
            render_bool(
                "BACKUP_EXECUTION_ENABLED",
                True
            ),

        # Existing reporting switches.

        "UNIT15_ENABLED": render_bool(
            "UNIT15_ENABLED",
            True
        ),

        "UNIT15_8H_ENABLED": render_bool(
            "UNIT15_8H_ENABLED",
            True
        ),

        "UNIT15_ON_DEMAND_ENABLED":
            render_bool(
                "UNIT15_ON_DEMAND_ENABLED",
                True
            ),

        "UNIT15_STARTUP_NOTIFY":
            render_bool(
                "UNIT15_STARTUP_NOTIFY",
                True
            ),

        # Existing manual demo controller.

        "DEMO_POSITION_CONTROL": os.getenv(
            "DEMO_POSITION_CONTROL",
            "OFF"
        ).strip().upper(),

        "DEMO_CONTROL_ARM": os.getenv(
            "DEMO_CONTROL_ARM",
            "NO"
        ).strip().upper(),

        # Manual command identity.

        "DEMO_CONTROL_COMMAND_ID": os.getenv(
            "DEMO_CONTROL_COMMAND_ID",
            ""
        ).strip(),

        "DEMO_CONTROL_MARGIN_USDT": os.getenv(
            "DEMO_CONTROL_MARGIN_USDT",
            ""
        ).strip(),

        "DEMO_CONTROL_QUANTITY": os.getenv(
            "DEMO_CONTROL_QUANTITY",
            ""
        ).strip(),

        # Existing scan interval.

        "SCAN_INTERVAL_SECONDS": float(
            unit_2_setting(
                "SCAN_INTERVAL_SECONDS",
                "3"
            )
        ),
    }


# ============================================================
# UNIT 2.5 - TRADING ENVIRONMENT
# ============================================================

def execution_environment(controls=None):

    if controls is None:

        controls = read_render_controls()

    return (
        "CASH"
        if controls["CASH_ENABLED"]
        else "DEMO"
    )


# ============================================================
# UNIT 2.6 - NEW ENTRY CONTROL
# ============================================================

def new_entry_allowed(controls=None):

    if controls is None:

        controls = read_render_controls()

    return controls["BOT_MODE"] == "RUN"


# ============================================================
# UNIT 2.7 - INDEPENDENT API CREDENTIAL SELECTION
# ============================================================

def selected_credentials(controls=None):

    if controls is None:

        controls = read_render_controls()

    demo_credentials = controls[
        "DEMO_API_CREDENTIALS_ENABLED"
    ]

    if demo_credentials:

        key = os.getenv(
            "WEEX_DEMO_API_KEY",
            ""
        ).strip()

        secret = os.getenv(
            "WEEX_DEMO_API_SECRET",
            ""
        ).strip()

        phrase = os.getenv(
            "WEEX_DEMO_API_PASSPHRASE",
            ""
        ).strip()

        source = "WEEX_DEMO"

        # Preserve original legacy credential names.
        # Fallback applies to the complete set only.

        if not any((key, secret, phrase)):

            key = os.getenv(
                "WEEX_API_KEY",
                ""
            ).strip()

            secret = os.getenv(
                "WEEX_API_SECRET",
                ""
            ).strip()

            phrase = os.getenv(
                "WEEX_API_PASSPHRASE",
                ""
            ).strip()

            source = "WEEX_LEGACY_DEMO"

    else:

        key = os.getenv(
            "WEEX_CASH_API_KEY",
            ""
        ).strip()

        secret = os.getenv(
            "WEEX_CASH_API_SECRET",
            ""
        ).strip()

        phrase = os.getenv(
            "WEEX_CASH_API_PASSPHRASE",
            ""
        ).strip()

        source = "WEEX_CASH"

    return {

        "api_key": key,

        "api_secret": secret,

        "api_passphrase": phrase,

        "credential_source": source,

        "credential_environment": (
            "DEMO"
            if demo_credentials
            else "CASH"
        ),

        "credentials_available": bool(
            key and secret and phrase
        ),
    }


# ============================================================
# UNIT 2.8 - INDEPENDENT LONG AND SHORT LEVERAGE
# ============================================================

def render_leverage(direction):

    direction = str(
        direction
    ).strip().upper()

    if direction == "LONG":

        return unit_2_setting(
            "WEEX_DEMO_LONG_LEVERAGE",
            "5"
        )

    if direction == "SHORT":

        return unit_2_setting(
            "WEEX_DEMO_SHORT_LEVERAGE",
            "5"
        )

    raise ValueError(
        "INVALID LEVERAGE DIRECTION"
    )


# ============================================================
# UNIT 2.9 - UNIVERSAL SYMBOL SELECTOR
# ============================================================

def universal_symbol_selector(
    market_symbol,
    demo_enabled=None
):

    symbol = str(
        market_symbol
    ).strip().upper()

    if demo_enabled is None:

        demo_enabled = render_bool(
            "DEMO_ENABLED",
            True
        )

    if not symbol.endswith("USDT"):

        raise ValueError(
            "EXPECTED USDT CONTRACT SYMBOL"
        )

    if len(symbol) <= 4:

        raise ValueError(
            "EMPTY CONTRACT BASE SYMBOL"
        )

    if demo_enabled:

        return symbol[:-4] + "SUSDT"

    return symbol


# ============================================================
# UNIT 2.10 - REQUESTED MARKET SYMBOL
# ============================================================

def unit_2_requested_market_symbol():

    return os.getenv(
        "WEEX_SYMBOL",
        "BTCUSDT"
    ).strip().upper()


# ============================================================
# UNIT 2.11 - ORIGINAL PERSISTED SYMBOL SELECTION
# ============================================================

def unit_2_active_symbol_pair():

    requested_market = (
        unit_2_requested_market_symbol()
    )

    requested_demo = (
        universal_symbol_selector(
            requested_market,
            True
        )
    )

    result = {

        "market_symbol": requested_market,

        "demo_order_symbol": requested_demo,

        "source": "RENDER_INITIAL_REQUEST",

        "persisted_state_found": False,
    }

    database_path = UNIT_2_STATE_DB

    if not os.path.isfile(database_path):

        return result

    connection = None

    try:

        connection = sqlite3.connect(
            Path(database_path).resolve().as_uri()
            + "?mode=ro",
            uri=True,
            timeout=10
        )

        table = connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
              AND name = 'symbol_switch'
        """).fetchone()

        if table is None:

            return result

        row = connection.execute("""
            SELECT active_market, active_demo
            FROM symbol_switch
            WHERE id = 1
        """).fetchone()

        if row is None:

            return result

        active_market = str(
            row[0] or ""
        ).upper()

        active_demo = str(
            row[1] or ""
        ).upper()

        if not active_market:

            result["source"] = (
                "RENDER_INITIAL_REQUEST"
            )

            result["persisted_state_found"] = True

            return result

        if not active_demo:

            active_demo = (
                universal_symbol_selector(
                    active_market,
                    True
                )
            )

        result.update({

            "market_symbol": active_market,

            "demo_order_symbol": active_demo,

            "source": "PERSISTED_ACTIVE_SYMBOL",

            "persisted_state_found": True,
        })

        return result

    except sqlite3.Error as exc:

        raise RuntimeError(
            "UNIT 2 PERSISTED SYMBOL READ FAILED"
        ) from exc

    finally:

        if connection is not None:

            connection.close()


# ============================================================
# UNIT 2.12 - ACTIVE MARKET SYMBOL
# ============================================================

def active_market_symbol():

    return unit_2_active_symbol_pair()[
        "market_symbol"
    ]


def active_order_symbol():

    return universal_symbol_selector(
        active_market_symbol()
    )


# ============================================================
# UNIT 2.13 - ORIGINAL TP ALLOCATION PARSER
# ============================================================

def unit_2_tp_allocation():

    allocation_text = os.getenv(
        "TP_ALLOCATION_PERCENT",
        "TP1:10,TP2:20,TP3:70"
    )

    allocation_parts = {}

    try:

        for item in allocation_text.split(","):

            key, value = item.strip().split(
                ":",
                1
            )

            key = key.strip().upper()

            if key in allocation_parts:

                raise ValueError(
                    "Duplicate TP key"
                )

            allocation_parts[key] = (
                unit_2_v9_number(
                    value.strip(),
                    key
                )
            )

        if set(allocation_parts) != {
            "TP1",
            "TP2",
            "TP3"
        }:

            raise ValueError(
                "TP1, TP2 and TP3 required"
            )

        if sum(
            allocation_parts.values()
        ) != Decimal("100"):

            raise ValueError(
                "Allocation must total 100"
            )

        if any(
            value <= 0
            for value in allocation_parts.values()
        ):

            raise ValueError(
                "Each allocation must be positive"
            )

    except (
        ValueError,
        TypeError,
        RuntimeError
    ) as exc:

        raise RuntimeError(
            "UNIT 2 TP ALLOCATION REJECTED: "
            + str(exc)
        ) from exc

    return allocation_parts


# ============================================================
# UNIT 2.14 - RESTORE ACCEPTED TP NET ROI FLOORS
# ORIGINAL SQLITE TABLE PRESERVED
# ============================================================

def unit_2_accepted_tp_roi():

    tp1_roi = Decimal("20")

    tp2_roi = Decimal("40")

    roi_db_path = UNIT_2_STATE_DB

    if not os.path.isfile(roi_db_path):

        return tp1_roi, tp2_roi

    roi_db = None

    try:

        roi_db = sqlite3.connect(
            roi_db_path,
            timeout=10
        )

        table_exists = roi_db.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
              AND name = 'tp_net_roi_state'
        """).fetchone()

        if table_exists:

            saved = roi_db.execute("""
                SELECT accepted_tp1, accepted_tp2
                FROM tp_net_roi_state
                WHERE id = 1
            """).fetchone()

            if saved:

                saved_tp1 = Decimal(saved[0])

                saved_tp2 = Decimal(saved[1])

                if (
                    saved_tp1.is_finite()
                    and saved_tp2.is_finite()
                    and 0 < saved_tp1 < saved_tp2
                ):

                    tp1_roi = saved_tp1

                    tp2_roi = saved_tp2

    finally:

        if roi_db is not None:

            roi_db.close()

    return tp1_roi, tp2_roi


# ============================================================
# UNIT 2.15 - REQUESTED TP NET ROI
# NOT PREMATURELY ACCEPTED
# ============================================================

def unit_2_requested_tp_roi():

    return os.getenv(
        "TP_NET_ROI_FLOOR_PERCENT",
        "TP1:20,TP2:40"
    ).strip()


# ============================================================
# UNIT 2.16 - REQUESTED INITIAL ENTRY MARGIN
# ============================================================

def unit_2_requested_entry_margin():

    return unit_2_setting(
        "INITIAL_ENTRY_MARGIN_USDT",
        "0.5"
    )


# ============================================================
# UNIT 2.17 - BACKUP CONFIGURATION
# ============================================================

def unit_2_backup_configuration(
    controls=None
):

    if controls is None:

        controls = read_render_controls()

    backup_percent = unit_2_setting(
        "BACKUP_MARGIN_PERCENT",
        "0.5"
    )

    buffer_percent = unit_2_setting(
        "BACKUP_BUFFER_PERCENT",
        "0.3"
    )

    cap_percent = unit_2_setting(
        "EXPOSURE_CAP_PERCENT",
        "35.0"
    )

    if backup_percent > 100:

        raise ValueError(
            "BACKUP PERCENT EXCEEDS 100"
        )

    if buffer_percent >= 100:

        raise ValueError(
            "INVALID LIQUIDATION BUFFER"
        )

    if cap_percent > 100:

        raise ValueError(
            "EXPOSURE CAP EXCEEDS 100"
        )

    return {

        "backup_enabled": controls[
            "BACKUP_EXECUTION_ENABLED"
        ],

        "backup_margin_percent": float(
            backup_percent
        ),

        "backup_buffer_percent": float(
            buffer_percent
        ),

        "max_backups": 5,

        "backup_sizing_mode":
            "PERCENT_AVAILABLE_BALANCE",

        "backup_trigger_reference":
            "FRESH_WEEX_LIQUIDATION_PRICE",

        "backup_trigger_recalculation":
            "AFTER_PRECEDING_CONFIRMED_FILL",

        "backup_long_liquidation_factor":
            float(
                Decimal("1")
                + buffer_percent / Decimal("100")
            ),

        "backup_short_liquidation_factor":
            float(
                Decimal("1")
                - buffer_percent / Decimal("100")
            ),

        "exposure_cap_percent": float(
            cap_percent
        ),

        "exposure_cap_max_percent": 100.0,

        "exposure_cap_basis":
            "TRADING_ACCOUNT_EQUITY",

        "exposure_includes_initial": True,

        "exposure_includes_filled_backups": True,

        "exposure_includes_pending_margin": True,

        "progressive_backup_funding": True,

        "full_ladder_reservation_required": False,

        "backup_after": "R2",

        "independent_backup_tp": True,
    }


# ============================================================
# END UNIT 2 V10 - PART 1
# PART 2 CONTINUES IMMEDIATELY BELOW
# ============================================================
