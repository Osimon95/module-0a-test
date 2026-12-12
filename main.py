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


# ============================================================
# COMPLETE UNIT 2 V10
# PART 2 OF 2
# CENTRAL STRATEGY CONFIGURATION
# BASELINE: ORIGINAL 37278-LINE WORKING MODEL
# ZERO INDENTATION
# ============================================================


# ============================================================
# UNIT 2.18 - DYNAMIC ATR HEDGE CONFIGURATION
# ============================================================

def unit_2_hedge_configuration():

    return {

        "hedge_enabled": True,

        "hedge_mode":
            "REVERSIBLE_ATR_TWO_STAGE",

        "hedge_atr_period": 14,

        "hedge_dynamic_atr": True,

        "hedge_h1_atr_multiplier": 1.0,

        "hedge_h2_atr_multiplier": 2.0,

        "recovery_r1_atr_multiplier": 1.0,

        "recovery_r2_atr_multiplier": 2.0,

        "hedge_trigger_reference":
            "ORIGINAL_ENTRY_PRICE",

        "recovery_trigger_reference":
            "ADVERSE_PEAK_PRICE",

        "hedge_h1_quantity_percent": 50.0,

        "hedge_h2_quantity_percent": 50.0,

        "hedge_combined_execution": True,

        "recovery_combined_execution": True,

        "hedge_execute_beyond_threshold": True,

        "recovery_execute_beyond_threshold": True,

        "recovery_r1_before_h2": True,

        "hedge_independent_opposite_open": True,

        "hedge_progressive_funding": True,

        "hedge_full_reservation_required": False,

        "hedge_after_tp1": False,

        "hedge_after_backup": False,

        "backup_after": "R2",

        "fixed_stop_loss_enabled": False,
    }


# ============================================================
# UNIT 2.19 - ORIGINAL HYBRID QUALIFICATION CONTRACT
# ============================================================

def unit_2_qualification_configuration():

    return {

        "common": {

            "mode_priority": (
                "BREAKOUT",
                "STRUCTURE",
                "SCALP"
            ),

            "direction_votes_required": 2,

            "direction_votes_total": 3,

            "use_closed_candles": True,

            "protect_developing_candidates": True,

            "arbitrate_before_scalp": True,

            "scalp_requires_higher_modes_clear": True,

            "signal_expiry_seconds": 120,

            "candidate_expiry_seconds": 120,

            "spike_count_rejection_above": 2,

            "reject_late_impulse_entry": True,
        },

        "breakout": {

            "enabled": True,

            "priority": 1,

            "early_detection_enabled": True,

            "developing_candidate_enabled": True,

            "support_resistance_lookback": 20,

            "developing_proximity_atr": 0.50,

            "confirmation_distance_atr": 0.10,

            "direction_votes_required": 2,

            "momentum_lookback_fast": 5,

            "momentum_lookback_slow": 15,

            "require_momentum_confirmation": True,

            "require_direction_agreement": True,

            "require_ema_crossover": False,

            "retest_mandatory": False,

            "allow_preconfirmation": True,

            "minimum_atr_percent": 0.0,

            "max_price_extension_atr": 3.0,

            "spike_rejection_enabled": True,

            "max_spike_count": 2,

            "false_breakout_rejection": True,

            "volume_confirmation_enabled": False,

            "minimum_volume_ratio": 1.20,

            "candidate_expiry_seconds": 120,
        },

        "structure": {

            "enabled": True,

            "priority": 2,

            "early_detection_enabled": True,

            "developing_candidate_enabled": True,

            "ema_fast_period": 19,

            "ema_middle_period": 50,

            "ema_slow_period": 200,

            "direction_votes_required": 2,

            "momentum_lookback_minutes": 15,

            "require_direction_agreement": True,

            "require_ema_crossover": False,

            "allow_pullback_entry": True,

            "allow_continuation_entry": True,

            "pullback_tolerance_atr": 0.75,

            "max_price_extension_atr": 2.0,

            "minimum_ema_separation_percent": 0.0,

            "retest_mandatory": False,

            "reject_trend_exhaustion": True,

            "candidate_expiry_seconds": 120,
        },

        "scalp": {

            "enabled": True,

            "priority": 3,

            "sideways_preferred": True,

            "require_sideways_market": True,

            "protect_developing_higher_modes": True,

            "quality_threshold": 70.0,

            "price_action_weight_percent": 50.0,

            "other_factors_weight_percent": 50.0,

            "direction_votes_required": 2,

            "direction_votes_total": 3,

            "max_ema_extension_clusters": 1.5,

            "max_spike_count": 2,

            "reject_late_impulse": True,

            "early_entry_enabled": True,

            "ema_compression_atr_max": 0.70,

            "range20_atr_max": 8.0,

            "momentum15_atr_multiplier_max": 1.5,

            "fee_aware_enabled": True,

            "estimated_taker_fee_percent": 0.08,

            "estimated_slippage_percent": 0.0,

            "include_entry_fee": True,

            "include_exit_fee": True,

            "minimum_fee_coverage_multiplier": 2.0,

            "require_positive_estimated_net": True,

            "minimum_net_roi_percent": 2.0,
        },
    }


# ============================================================
# UNIT 2.20 - TAKE PROFIT CONFIGURATION
# ============================================================

def unit_2_take_profit_configuration():

    allocation_parts = unit_2_tp_allocation()

    tp1_roi, tp2_roi = (
        unit_2_accepted_tp_roi()
    )

    return {

        "tp1_allocation_percent": float(
            allocation_parts["TP1"]
        ),

        "tp2_allocation_percent": float(
            allocation_parts["TP2"]
        ),

        "tp3_allocation_percent": float(
            allocation_parts["TP3"]
        ),

        "tp1_net_roi_floor_percent": float(
            tp1_roi
        ),

        "tp2_net_roi_floor_percent": float(
            tp2_roi
        ),

        "tp1_tp2_min_roi_separation_percent": float(
            tp2_roi - tp1_roi
        ),

        "requested_tp_net_roi_floor_percent":
            unit_2_requested_tp_roi(),

        "tp3_trailing_reference_percent": 0.20,

        "tp3_trailing_min_percent": 0.10,

        "tp3_trailing_max_percent": 0.40,

        "tp1_dynamic_break_even_enabled": True,

        "tp3_trailing_enabled": True,

        "tp3_trailing_after": "TP2",

        "tp1_isolate_confirmed_profit": True,

        "tp2_isolate_confirmed_profit": True,

        "independent_position_tp": True,

        "independent_e0_tp": True,

        "independent_backup_tp": True,

        "independent_tp3_executor": True,

        "tp_management_independent_of_bot_mode":
            True,

        "futures_taker_fee_percent": 0.08,

        "estimated_round_trip_fee_percent": 0.16,
    }


# ============================================================
# UNIT 2.21 - EXCHANGE CONFIGURATION
# ============================================================

def unit_2_exchange_configuration(
    controls=None
):

    if controls is None:

        controls = read_render_controls()

    active_pair = unit_2_active_symbol_pair()

    market_symbol = active_pair[
        "market_symbol"
    ]

    requested_market = (
        unit_2_requested_market_symbol()
    )

    demo_symbol = universal_symbol_selector(
        market_symbol,
        True
    )

    order_symbol = universal_symbol_selector(
        market_symbol,
        controls["DEMO_ENABLED"]
    )

    requested_demo = universal_symbol_selector(
        requested_market,
        True
    )

    requested_order = universal_symbol_selector(
        requested_market,
        controls["DEMO_ENABLED"]
    )

    environment = execution_environment(
        controls
    )

    return {

        "name": "WEEX",

        "api_version": "V3",

        "contract_base_url":
            "https://api-contract.weex.com",

        "market_symbol": market_symbol,

        "active_market_symbol": market_symbol,

        "demo_order_symbol": demo_symbol,

        "order_symbol": order_symbol,

        "active_order_symbol": order_symbol,

        "requested_market_symbol":
            requested_market,

        "requested_demo_symbol":
            requested_demo,

        "requested_order_symbol":
            requested_order,

        "active_symbol_source":
            active_pair["source"],

        "symbol_switch_deferred_until_flat":
            True,

        "symbol_switch_requested": (
            requested_market != market_symbol
        ),

        "execution_environment":
            environment,

        "cash_enabled":
            controls["CASH_ENABLED"],

        "demo_enabled":
            controls["DEMO_ENABLED"],

        "demo_api_credentials_enabled":
            controls[
                "DEMO_API_CREDENTIALS_ENABLED"
            ],

        "long_leverage": float(
            render_leverage("LONG")
        ),

        "short_leverage": float(
            render_leverage("SHORT")
        ),

        "leverage_source":
            "FIXED_RENDER",
    }


# ============================================================
# UNIT 2.22 - CENTRAL STRATEGY CONFIGURATION
# ============================================================

def unit_2_strategy_configuration(
    controls=None
):

    if controls is None:

        controls = read_render_controls()

    requested_margin = (
        unit_2_requested_entry_margin()
    )

    strategy = {

        "initial_fixed_usdt": float(
            requested_margin
        ),

        "requested_initial_entry_margin_usdt":
            float(requested_margin),

        "initial_entry_margin_source":
            "INITIAL_ENTRY_MARGIN_USDT",

        "initial_entry_margin_status":
            "PENDING_UNIT_8_ACCEPTANCE",

        "signal_expiry_seconds": 120,

        "loss_cooldown_seconds": 300,

        "one_direction_only": True,

        "anti_duplicate_orders": True,

        "active_trade_mode_lock": True,

        "exclusive_mode": True,

        "mode_confirmations_required": 3,

        "signal_fee_coverage_enabled":
            controls[
                "SIGNAL_FEE_COVERAGE_ENABLED"
            ],

        "backup_execution_enabled":
            controls[
                "BACKUP_EXECUTION_ENABLED"
            ],

        "bot_mode":
            controls["BOT_MODE"],

        "new_automated_entry_enabled":
            new_entry_allowed(controls),

        "independent_e0_position": True,

        "independent_backup_positions": True,

        "independent_active_position_selection":
            True,

        "position_management_independent_of_bot_mode":
            True,

        "reporting_independent_of_bot_mode":
            True,
    }

    strategy.update(
        unit_2_backup_configuration(
            controls
        )
    )

    strategy.update(
        unit_2_take_profit_configuration()
    )

    strategy.update(
        unit_2_hedge_configuration()
    )

    return strategy


# ============================================================
# UNIT 2.23 - REPORTING CONFIGURATION
# ============================================================

def unit_2_reporting_configuration(
    controls=None
):

    if controls is None:

        controls = read_render_controls()

    return {

        "enabled":
            controls["UNIT15_ENABLED"],

        "scheduled_reporting_enabled":
            controls["UNIT15_8H_ENABLED"],

        "on_demand_reporting_enabled":
            controls[
                "UNIT15_ON_DEMAND_ENABLED"
            ],

        "startup_notification_enabled":
            controls[
                "UNIT15_STARTUP_NOTIFY"
            ],

        "report_hours_wat": (
            5,
            13,
            21
        ),

        "timezone": "WAT",

        "timezone_offset_hours": 1,

        "commands": (
            "/report",
            "/report1h",
            "/report8h",
            "/report24h"
        ),

        "sqlite_reporting_enabled": True,

        "independent_of_bot_mode": True,

        "duplicate_startup_notification":
            False,
    }


# ============================================================
# UNIT 2.24 - CONTINUOUS SCAN CONFIGURATION
# ============================================================

def unit_2_scan_configuration(
    controls=None
):

    if controls is None:

        controls = read_render_controls()

    return {

        "interval_seconds":
            controls["SCAN_INTERVAL_SECONDS"],

        "continuous_market_scan": True,

        "manage_new_positions": True,

        "manage_existing_positions": True,

        "manage_e0": True,

        "manage_backups": True,

        "manage_take_profits": True,

        "manage_hedges": True,

        "manage_recoveries": True,

        "manage_break_even": True,

        "manage_trailing_profit": True,

        "continue_when_bot_paused": True,

        "reporting_independent": True,

        "new_entry_enabled":
            new_entry_allowed(controls),
    }


# ============================================================
# UNIT 2.25 - MANUAL DEMO CONTROLLER CONFIGURATION
# ============================================================

def unit_2_manual_configuration(
    controls=None
):

    if controls is None:

        controls = read_render_controls()

    return {

        "command":
            controls["DEMO_POSITION_CONTROL"],

        "armed": (
            controls["DEMO_CONTROL_ARM"]
            == "YES"
        ),

        "command_id":
            controls["DEMO_CONTROL_COMMAND_ID"],

        "margin_usdt":
            controls["DEMO_CONTROL_MARGIN_USDT"],

        "quantity":
            controls["DEMO_CONTROL_QUANTITY"],

        "independent_of_bot_mode": True,

        "demo_only": True,
    }


# ============================================================
# UNIT 2.26 - CONFIGURATION PUBLICATION
# ============================================================

def fresh_reconstruction_unit_2():

    global UNIT_2_LAST_CONFIGURATION

    global FRESH_RECONSTRUCTION_CONFIG

    controls = read_render_controls()

    exchange = unit_2_exchange_configuration(
        controls
    )

    strategy = unit_2_strategy_configuration(
        controls
    )

    qualification = (
        unit_2_qualification_configuration()
    )

    qualification["scalp"]["fee_aware_enabled"] = (
        controls["SIGNAL_FEE_COVERAGE_ENABLED"]
    )

    environment = execution_environment(
        controls
    )

    # --------------------------------------------------------
    # Preserve the original configuration contract.
    #
    # No fabricated quantity or price precision.
    # Actual specifications belong to Unit 8.
    # --------------------------------------------------------

    market_precision = {

        "quantity_step": None,

        "minimum_quantity": None,

        "price_step": None,

        "contract_multiplier": None,

        "symbol_specifications_confirmed": False,
    }

    # --------------------------------------------------------
    # Retain local Unit 2 capability information.
    #
    # These values describe Unit 2 only.
    # They must not act as downstream execution gates.
    # --------------------------------------------------------

    safety = {

        "public_market_data_read_enabled": True,

        "demo_account_balance_read_enabled": True,

        "authenticated_api_enabled": False,

        "account_access_enabled": False,

        "position_access_enabled": False,

        "order_endpoint_access_enabled": False,

        "demo_order_submission_enabled": False,

        "real_order_submission_enabled": False,

        "exchange_mutation_enabled": False,

        "leverage_mutation_enabled": False,

        "margin_mode_mutation_enabled": False,

        "position_mode_mutation_enabled": False,
    }

    config = {

        "version": UNIT_2_VERSION,

        "exchange": exchange,

        "controls": controls,

        "execution_environment": environment,

        "market_symbol":
            exchange["market_symbol"],

        "active_market_symbol":
            exchange["market_symbol"],

        "demo_order_symbol":
            exchange["demo_order_symbol"],

        "order_symbol":
            exchange["order_symbol"],

        "active_order_symbol":
            exchange["order_symbol"],

        "requested_market_symbol":
            exchange["requested_market_symbol"],

        "requested_order_symbol":
            exchange["requested_order_symbol"],

        "bot_mode":
            controls["BOT_MODE"],

        "cash_enabled":
            controls["CASH_ENABLED"],

        "demo_enabled":
            controls["DEMO_ENABLED"],

        "demo_api_credentials_enabled":
            controls[
                "DEMO_API_CREDENTIALS_ENABLED"
            ],

        "safety": safety,

        "strategy": strategy,

        "market_precision": market_precision,

        "qualification": qualification,

        "reporting":
            unit_2_reporting_configuration(
                controls
            ),

        "scan":
            unit_2_scan_configuration(
                controls
            ),

        "manual_demo_controller":
            unit_2_manual_configuration(
                controls
            ),
    }

    # --------------------------------------------------------
    # Publish current configuration.
    #
    # No dependency on Unit 1 readiness flag.
    # No mandatory DEMO environment assertion.
    # No exchange request.
    # --------------------------------------------------------

    FRESH_RECONSTRUCTION_CONFIG = config

    UNIT_2_LAST_CONFIGURATION = config

    # --------------------------------------------------------
    # Log configuration changes only.
    # --------------------------------------------------------

    unit_2_log_change(
        "VERSION",
        UNIT_2_VERSION
    )

    unit_2_log_change(
        "EXECUTION ENVIRONMENT",
        environment
    )

    unit_2_log_change(
        "CASH ENABLED",
        controls["CASH_ENABLED"]
    )

    unit_2_log_change(
        "DEMO SYMBOL ENABLED",
        controls["DEMO_ENABLED"]
    )

    unit_2_log_change(
        "DEMO API CREDENTIALS ENABLED",
        controls[
            "DEMO_API_CREDENTIALS_ENABLED"
        ]
    )

    unit_2_log_change(
        "BOT MODE",
        controls["BOT_MODE"]
    )

    unit_2_log_change(
        "ACTIVE MARKET SYMBOL",
        exchange["market_symbol"]
    )

    unit_2_log_change(
        "ACTIVE ORDER SYMBOL",
        exchange["order_symbol"]
    )

    unit_2_log_change(
        "DEMO CANDIDATE SYMBOL",
        exchange["demo_order_symbol"]
    )

    unit_2_log_change(
        "REQUESTED MARKET SYMBOL",
        exchange["requested_market_symbol"]
    )

    unit_2_log_change(
        "LONG LEVERAGE",
        exchange["long_leverage"]
    )

    unit_2_log_change(
        "SHORT LEVERAGE",
        exchange["short_leverage"]
    )

    unit_2_log_change(
        "REQUESTED E0 MARGIN",
        strategy[
            "requested_initial_entry_margin_usdt"
        ]
    )

    unit_2_log_change(
        "TP ALLOCATION",
        (
            strategy["tp1_allocation_percent"],
            strategy["tp2_allocation_percent"],
            strategy["tp3_allocation_percent"]
        )
    )

    unit_2_log_change(
        "ACCEPTED TP NET ROI FLOORS",
        (
            strategy["tp1_net_roi_floor_percent"],
            strategy["tp2_net_roi_floor_percent"]
        )
    )

    unit_2_log_change(
        "FEE COVERAGE ENABLED",
        strategy["signal_fee_coverage_enabled"]
    )

    unit_2_log_change(
        "BACKUP EXECUTION ENABLED",
        strategy["backup_execution_enabled"]
    )

    unit_2_log_change(
        "BACKUP MARGIN PERCENT",
        strategy["backup_margin_percent"]
    )

    unit_2_log_change(
        "BACKUP BUFFER PERCENT",
        strategy["backup_buffer_percent"]
    )

    unit_2_log_change(
        "EXPOSURE CAP PERCENT",
        strategy["exposure_cap_percent"]
    )

    unit_2_log_change(
        "HEDGE ATR MULTIPLIERS",
        (
            strategy["hedge_h1_atr_multiplier"],
            strategy["hedge_h2_atr_multiplier"]
        )
    )

    unit_2_log_change(
        "RECOVERY ATR MULTIPLIERS",
        (
            strategy["recovery_r1_atr_multiplier"],
            strategy["recovery_r2_atr_multiplier"]
        )
    )

    unit_2_log_change(
        "BACKUP AFTER",
        strategy["backup_after"]
    )

    unit_2_log_change(
        "REPORTING ENABLED",
        config["reporting"]["enabled"]
    )

    unit_2_log_change(
        "CONFIGURATION READY",
        environment
    )

    return config


# ============================================================
# UNIT 2.27 - INITIAL CONFIGURATION
# ============================================================

FRESH_RECONSTRUCTION_CONFIG = (
    fresh_reconstruction_unit_2()
)


# ============================================================
# END COMPLETE UNIT 2 V10
# UNIT 3 FOLLOWS
# ZERO INDENTATION
# ============================================================


# START COMPLETE UNIT 4 V6 REPLACEMENT
# WEEX MARK DATA + EMA + ATR + ADJUSTABLE STRATEGIES
# ONE COMPLETE UNIT / ZERO INDENTATION
# NO SEPARATE ADAPTER / NO ORDER SUBMISSION
# ============================================================

# ============================================================
# 4.1 CENTRAL ADJUSTABLE QUALIFICATION PARAMETERS
# ============================================================
# Change values here to tune strategy sensitivity.
# These settings are also published into Unit 2's
# qualification configuration for downstream units.
#
# EARLY structure uses EMA19/50 direction.
# STRICT structure uses EMA19/50/200 alignment.
#
# SCALP remains subordinate to developing or qualified
# BREAKOUT and STRUCTURE candidates.
# ============================================================

UNIT_4_V5_TUNING = {

    "common": {
        "direction_votes_required": 2,
        "market_age_seconds_max": 120.0,
        "candle_age_seconds_max": 120.0,
    },

    "breakout": {
        "enabled": True,
        "developing_candidate_enabled": True,
        "lookback_candles": 20,
        "proximity_atr": 0.50,
        "confirmation_atr": 0.10,
        "maximum_extension_atr": 3.0,
        "minimum_atr_percent": 0.0,
        "direction_votes_required": 2,
        "fast_momentum_minutes": 5,
        "slow_momentum_minutes": 15,
        "require_fast_momentum": True,
        "require_slow_momentum": False,
    },

    "structure": {
        "enabled": True,
        "ema_alignment_mode": "EARLY",
        "direction_votes_required": 2,
        "minimum_ema_separation_percent": 0.0,
        "pullback_tolerance_atr": 0.75,
        "allow_continuation_entry": True,
        "maximum_extension_atr": 2.0,
        "fast_momentum_minutes": 5,
        "slow_momentum_minutes": 15,
        "require_fast_momentum": True,
        "require_slow_momentum": True,
    },

    "scalp": {
        "enabled": True,
        "require_sideways_market": True,
        "range_lookback_candles": 20,
        "ema_compression_atr_max": 0.70,
        "range_atr_max": 8.0,
        "momentum_atr_max": 1.50,
        "preliminary_ema_separation_percent": 0.03,
        "preliminary_move_5m_percent": 0.015,
        "quality_threshold": 70.0,
        "minimum_fee_coverage_multiplier": 2.0,
    },
}


# ============================================================
# 4.2 GENERAL VALIDATION HELPERS
# ============================================================

def unit_4_v5_number(value, name):

    if isinstance(value, bool):
        raise RuntimeError(
            "UNIT 4 INVALID NUMBER: " + name
        )

    try:
        result = float(value)
    except (TypeError, ValueError, OverflowError) as exc:
        raise RuntimeError(
            "UNIT 4 INVALID NUMBER: " + name
        ) from exc

    if not math.isfinite(result):
        raise RuntimeError(
            "UNIT 4 NONFINITE NUMBER: " + name
        )

    return result


def unit_4_v5_positive(value, name, allow_zero=True):

    result = unit_4_v5_number(value, name)

    if result < 0 or (result == 0 and not allow_zero):
        raise RuntimeError(
            "UNIT 4 INVALID RANGE: " + name
        )

    return result


def unit_4_v5_integer(value, name, minimum, maximum):

    result = unit_4_v5_number(value, name)

    if (
        not result.is_integer()
        or not minimum <= result <= maximum
    ):
        raise RuntimeError(
            "UNIT 4 INVALID INTEGER: " + name
        )

    return int(result)


def unit_4_v5_ema(prices, period):

    if len(prices) < period:
        raise RuntimeError(
            "UNIT 4 INSUFFICIENT EMA HISTORY"
        )

    current = sum(prices[:period]) / period
    alpha = 2.0 / (period + 1.0)

    for price in prices[period:]:
        current = alpha * price + (1 - alpha) * current

    return current


def unit_4_v5_same_direction(move, direction):

    if direction == "LONG":
        return move > 0

    if direction == "SHORT":
        return move < 0

    return False


# ============================================================
# 4.3 VALIDATE CLOSED WEEX CANDLES
# ============================================================

def unit_4_v5_normalize_candles(rows, market_time_ms, minimum_closed=200):

    if not isinstance(rows, list):
        raise RuntimeError(
            "UNIT 4 INVALID KLINE RESPONSE"
        )

    candles = []

    for row in rows:

        if not isinstance(row, (list, tuple)):
            raise RuntimeError(
                "UNIT 4 INVALID KLINE ROW"
            )

        if len(row) < 7:
            raise RuntimeError(
                "UNIT 4 INCOMPLETE KLINE ROW"
            )

        candle = {
            "open_time_ms": int(row[0]),
            "open": unit_4_v5_number(row[1], "OPEN"),
            "high": unit_4_v5_number(row[2], "HIGH"),
            "low": unit_4_v5_number(row[3], "LOW"),
            "close": unit_4_v5_number(row[4], "CLOSE"),
            "volume": unit_4_v5_number(row[5], "VOLUME"),
            "close_time_ms": int(row[6]),
        }

        if not (
            0 < candle["low"]
            <= min(candle["open"], candle["close"])
            <= max(candle["open"], candle["close"])
            <= candle["high"]
        ):
            raise RuntimeError(
                "UNIT 4 INVALID OHLC DATA"
            )

        if (
            candle["volume"] < 0
            or candle["close_time_ms"]
            <= candle["open_time_ms"]
        ):
            raise RuntimeError(
                "UNIT 4 INVALID CANDLE DATA"
            )

        candles.append(candle)

    candles.sort(
        key=lambda item: item["open_time_ms"]
    )

    for i in range(1, len(candles)):

        if (
            candles[i]["open_time_ms"]
            - candles[i - 1]["open_time_ms"]
        ) != 60000:
            raise RuntimeError(
                "UNIT 4 CANDLE GAP OR DUPLICATE"
            )

    closed = [
        c for c in candles
        if c["close_time_ms"] <= market_time_ms
    ]

    if len(closed) < minimum_closed:
        raise RuntimeError(
            "UNIT 4 INSUFFICIENT CLOSED HISTORY"
        )

    return candles, closed


# ============================================================
# 4.4 COMPLETE UNIT 4 MARKET ANALYSIS
# ============================================================

def weex_mark_candles(symbol=None, limit=300):
    symbol = unit_3_market_symbol(symbol)
    # ========================================================
    # LIVE PUBLIC MARK-PRICE CANDLES
    # ========================================================

    endpoint = "/capi/v3/market/markPriceKlines"

    query = urllib.parse.urlencode({
        "symbol": symbol,
        "interval": "1m",
        "limit": limit,
    })

    request = urllib.request.Request(
        UNIT_3_BASE_URL + endpoint + "?" + query,
        method="GET",
        headers={
            "Accept": "application/json",
            "User-Agent": "WEEX-Unit4-Adjustable-V5",
        }
    )

    started = time.monotonic()

    try:
        with urllib.request.urlopen(
            request, timeout=15
        ) as response:
            http_status = response.getcode()
            payload = response.read().decode("utf-8")

    except (urllib.error.HTTPError,
            urllib.error.URLError) as exc:
        raise RuntimeError(
            "UNIT 4 WEEX CANDLE REQUEST FAILED"
        ) from exc

    latency_ms = (
        time.monotonic() - started
    ) * 1000.0

    if http_status != 200:
        raise RuntimeError(
            "UNIT 4 WEEX HTTP STATUS NOT 200"
        )

    try:
        rows = json.loads(payload)
    except json.JSONDecodeError as exc:
        raise RuntimeError(
            "UNIT 4 WEEX JSON INVALID"
        ) from exc

    return rows


def unit_4_dynamic_atr(candles, period=14):
    if not isinstance(period, int) or period < 1 or len(candles) < period + 1:
        raise ValueError("UNIT 4 INSUFFICIENT ATR HISTORY")
    ranges = [max(candles[i]["high"] - candles[i]["low"],
                  abs(candles[i]["high"] - candles[i-1]["close"]),
                  abs(candles[i]["low"] - candles[i-1]["close"]))
              for i in range(len(candles)-period, len(candles))]
    atr = sum(ranges) / period
    if not math.isfinite(atr) or atr <= 0:
        raise ValueError("UNIT 4 ATR INVALID")
    return atr


def unit_4_market_atr(symbol=None, period=14, market=None):
    symbol = unit_3_market_symbol(symbol)
    if market is None:
        market = weex_mark_price(symbol=symbol)
    if market["symbol"] != symbol:
        raise ValueError("UNIT 4 ATR SYMBOL MISMATCH")
    _, closed = unit_4_v5_normalize_candles(
        weex_mark_candles(symbol), market["exchange_time_ms"],
        minimum_closed=period+1)
    if time.time()*1000 - closed[-1]["close_time_ms"] > 120000:
        raise ValueError("UNIT 4 ATR CANDLES STALE")
    return unit_4_dynamic_atr(closed, period)

def fresh_reconstruction_unit_4(config=None, market=None):

    if config is None:
        config = FRESH_RECONSTRUCTION_CONFIG

    exchange = config["exchange"]
    qualification = config["qualification"]
    tuning = UNIT_4_V5_TUNING

    if market is None:
        market = weex_mark_price(
            symbol=exchange["market_symbol"]
        )

    if market["symbol"] != exchange["market_symbol"]:
        raise ValueError(
            "UNIT 4 MARKET SYMBOL MISMATCH"
        )

    b = tuning["breakout"]
    s = tuning["structure"]
    p = tuning["scalp"]
    c = tuning["common"]

    max_age = unit_4_v5_positive(
        c["market_age_seconds_max"],
        "MARKET AGE LIMIT",
        False
    )

    max_candle_age = unit_4_v5_positive(
        c["candle_age_seconds_max"],
        "CANDLE AGE LIMIT",
        False
    )

    market_time_ms = int(
        unit_4_v5_positive(
            market["exchange_time_ms"],
            "MARKET TIMESTAMP",
            False
        )
    )

    live_mark = unit_4_v5_positive(
        market["price"],
        "MARK PRICE",
        False
    )

    current_time_ms = int(
        time.time() * 1000
    )

    if not (
        -15000 <= current_time_ms - market_time_ms
        <= max_age * 1000
    ):
        raise RuntimeError(
            "UNIT 4 STALE UNIT 3 MARK PRICE"
        )

    started = time.monotonic()

    rows = weex_mark_candles(
        exchange["market_symbol"]
    )

    latency_ms = (
        time.monotonic() - started
    ) * 1000

    candles, closed = unit_4_v5_normalize_candles(
        rows,
        market_time_ms
    )

    latest = closed[-1]
    previous = closed[-2]

    candle_age_seconds = (
        market_time_ms - latest["close_time_ms"]
    ) / 1000.0

    if not (
        0 <= candle_age_seconds <= max_candle_age
    ):
        raise RuntimeError(
            "UNIT 4 CLOSED CANDLE STALE"
        )

    prices = [
        item["close"]
        for item in closed
    ]

    ema19 = unit_4_v5_ema(prices, 19)
    ema50 = unit_4_v5_ema(prices, 50)
    ema100 = unit_4_v5_ema(prices, 100)
    ema200 = unit_4_v5_ema(prices, 200)

    latest_close = latest["close"]
    previous_close = previous["close"]

    separation = abs(
        ema19 - ema50
    ) / ema50 * 100.0

    if ema19 > ema50 > ema200:

        ema_structure = "BULLISH"

    elif ema19 < ema50 < ema200:

        ema_structure = "BEARISH"

    else:

        ema_structure = "MIXED"

    # ========================================================
    # MOMENTUM
    # ========================================================

    moves = {}

    for period in (1, 5, 15, 30, 60, 120):

        reference = prices[-period - 1]

        moves[period] = (
            latest_close - reference
        ) / reference * 100.0

    # ========================================================
    # DYNAMIC ATR14
    # ========================================================

    atr14 = unit_4_dynamic_atr(
        closed,
        14
    )

    atr_percent = (
        atr14 / latest_close
    ) * 100.0

    # ========================================================
    # DIRECTION VOTES
    # ========================================================

    ema_vote = (
        "LONG" if ema19 > ema50
        else "SHORT" if ema19 < ema50
        else "NONE"
    )

    momentum_sum = (
        moves[5] + moves[15]
    )

    momentum_vote = (
        "LONG" if momentum_sum > 0
        else "SHORT" if momentum_sum < 0
        else "NONE"
    )

    price_vote = (
        "LONG" if latest_close > ema19
        else "SHORT" if latest_close < ema19
        else "NONE"
    )

    votes = (
        ema_vote,
        momentum_vote,
        price_vote
    )

    long_votes = votes.count("LONG")

    short_votes = votes.count("SHORT")

    common_votes_required = unit_4_v5_integer(
        c["direction_votes_required"],
        "COMMON DIRECTION VOTES",
        1,
        3
    )

    direction = "NONE"

    if (
        long_votes >= common_votes_required
        and long_votes > short_votes
    ):

        direction = "LONG"

    elif (
        short_votes >= common_votes_required
        and short_votes > long_votes
    ):

        direction = "SHORT"

    def votes_sufficient(side, required):

        count = (
            long_votes if side == "LONG"
            else short_votes
        )

        return count >= unit_4_v5_integer(
            required,
            "STRATEGY DIRECTION VOTES",
            1,
            3
        )

    def momentum_at(period):

        period = unit_4_v5_integer(
            period,
            "MOMENTUM PERIOD",
            1,
            120
        )

        if period not in moves:

            raise RuntimeError(
                "UNIT 4 UNSUPPORTED MOMENTUM PERIOD"
            )

        return moves[period]

    # ========================================================
    # ADJUSTABLE BREAKOUT
    # ========================================================

    breakout_lookback = unit_4_v5_integer(
        b["lookback_candles"],
        "BREAKOUT LOOKBACK",
        2,
        45
    )

    reference_candles = closed[
        -breakout_lookback - 1:-1
    ]

    support = min(
        item["low"]
        for item in reference_candles
    )

    resistance = max(
        item["high"]
        for item in reference_candles
    )

    proximity = unit_4_v5_positive(
        b["proximity_atr"],
        "BREAKOUT PROXIMITY"
    )

    confirmation = unit_4_v5_positive(
        b["confirmation_atr"],
        "BREAKOUT CONFIRMATION"
    )

    breakout_max_extension = unit_4_v5_positive(
        b["maximum_extension_atr"],
        "BREAKOUT EXTENSION",
        False
    )

    breakout_atr_min = unit_4_v5_positive(
        b["minimum_atr_percent"],
        "BREAKOUT MIN ATR"
    )

    def breakout_eligible(side):

        fast_ok = (
            not b["require_fast_momentum"]
            or unit_4_v5_same_direction(
                momentum_at(
                    b["fast_momentum_minutes"]
                ),
                side
            )
        )

        slow_ok = (
            not b["require_slow_momentum"]
            or unit_4_v5_same_direction(
                momentum_at(
                    b["slow_momentum_minutes"]
                ),
                side
            )
        )

        return bool(
            b["enabled"]
            and direction == side
            and votes_sufficient(
                side,
                b["direction_votes_required"]
            )
            and fast_ok
            and slow_ok
            and atr_percent >= breakout_atr_min
        )

    breakout_long_eligible = (
        breakout_eligible("LONG")
    )

    breakout_short_eligible = (
        breakout_eligible("SHORT")
    )

    long_breakout_distance = (
        latest_close - resistance
    ) / atr14

    short_breakout_distance = (
        support - latest_close
    ) / atr14

    breakout_confirmed_long = bool(
        breakout_long_eligible
        and long_breakout_distance > confirmation
        and long_breakout_distance
        <= breakout_max_extension
    )

    breakout_confirmed_short = bool(
        breakout_short_eligible
        and short_breakout_distance > confirmation
        and short_breakout_distance
        <= breakout_max_extension
    )

    breakout_developing_long = bool(
        b["developing_candidate_enabled"]
        and breakout_long_eligible
        and -proximity
        <= long_breakout_distance
        <= confirmation
    )

    breakout_developing_short = bool(
        b["developing_candidate_enabled"]
        and breakout_short_eligible
        and -proximity
        <= short_breakout_distance
        <= confirmation
    )

    # ========================================================
    # ADJUSTABLE STRUCTURE
    # ========================================================

    alignment = str(
        s["ema_alignment_mode"]
    ).upper()

    if alignment not in ("STRICT", "EARLY"):

        raise RuntimeError(
            "UNIT 4 INVALID STRUCTURE ALIGNMENT MODE"
        )

    structure_side = "NONE"

    if alignment == "STRICT":

        if ema19 > ema50 > ema200:

            structure_side = "LONG"

        elif ema19 < ema50 < ema200:

            structure_side = "SHORT"

    else:

        if ema19 > ema50:

            structure_side = "LONG"

        elif ema19 < ema50:

            structure_side = "SHORT"

    structure_min_separation = unit_4_v5_positive(
        s["minimum_ema_separation_percent"],
        "STRUCTURE MIN EMA SEPARATION"
    )

    structure_pullback = unit_4_v5_positive(
        s["pullback_tolerance_atr"],
        "STRUCTURE PULLBACK"
    )

    structure_max_extension = unit_4_v5_positive(
        s["maximum_extension_atr"],
        "STRUCTURE MAX EXTENSION",
        False
    )

    fast_structure_move = momentum_at(
        s["fast_momentum_minutes"]
    )

    slow_structure_move = momentum_at(
        s["slow_momentum_minutes"]
    )

    def structure_eligible(side):

        fast_ok = (
            not s["require_fast_momentum"]
            or unit_4_v5_same_direction(
                fast_structure_move, side
            )
        )

        slow_ok = (
            not s["require_slow_momentum"]
            or unit_4_v5_same_direction(
                slow_structure_move, side
            )
        )

        signed_distance = (
            latest_close - ema19
            if side == "LONG"
            else ema19 - latest_close
        ) / atr14

        # Pullback entries are permitted near EMA19.
        # Continuation entries must remain on the
        # correct side of EMA19 and within extension.

        pullback_ok = (
            abs(signed_distance) <= structure_pullback
        )

        continuation_ok = (
            s["allow_continuation_entry"]
            and 0 <= signed_distance
            <= structure_max_extension
        )

        return bool(
            s["enabled"]
            and structure_side == side
            and direction == side
            and votes_sufficient(
                side, s["direction_votes_required"]
            )
            and fast_ok
            and slow_ok
            and separation >= structure_min_separation
            and abs(signed_distance)
            <= structure_max_extension
            and (pullback_ok or continuation_ok)
        )

    structure_developing_long = (
        structure_eligible("LONG")
    )

    structure_developing_short = (
        structure_eligible("SHORT")
    )

    structure_fast_confirmed = (
        unit_4_v5_same_direction(
            fast_structure_move, structure_side
        )
    )

    structure_slow_confirmed = (
        unit_4_v5_same_direction(
            slow_structure_move, structure_side
        )
    )

    # ========================================================
    # ADJUSTABLE SCALP / SIDEWAYS EVIDENCE
    # ========================================================

    scalp_lookback = unit_4_v5_integer(
        p["range_lookback_candles"],
        "SCALP LOOKBACK",
        2, 45
    )

    scalp_history = closed[
        -scalp_lookback - 1:-1
    ]

    scalp_high = max(
        item["high"] for item in scalp_history
    )

    scalp_low = min(
        item["low"] for item in scalp_history
    )

    ema_cluster = (
        max(ema19, ema50, ema100, ema200)
        - min(ema19, ema50, ema100, ema200)
    )

    compression_atr = ema_cluster / atr14
    scalp_range_atr = (
        scalp_high - scalp_low
    ) / atr14

    momentum15_atr = (
        abs(latest_close - prices[-16])
        / atr14
    )

    higher_mode_developing = any((
        breakout_confirmed_long,
        breakout_confirmed_short,
        breakout_developing_long,
        breakout_developing_short,
        structure_developing_long,
        structure_developing_short,
    ))

    sideways_candidate = bool(
        p["enabled"]
        and compression_atr <= unit_4_v5_positive(
            p["ema_compression_atr_max"],
            "SCALP EMA COMPRESSION"
        )
        and scalp_range_atr <= unit_4_v5_positive(
            p["range_atr_max"],
            "SCALP RANGE"
        )
        and momentum15_atr <= unit_4_v5_positive(
            p["momentum_atr_max"],
            "SCALP MOMENTUM"
        )
        and not higher_mode_developing
    )

    # Price extension is diagnostic and still
    # retained as the existing Unit 5 evidence flag.

    price_extension_atr = (
        abs(latest_close - ema19) / atr14
    )

    price_overextended = bool(
        price_extension_atr > structure_max_extension
    )

    # ========================================================
    # PROPAGATE CENTRAL TUNING FOR UNITS 5 AND 6
    # ========================================================

    common_cfg = qualification["common"]
    breakout_cfg = qualification["breakout"]
    structure_cfg = qualification["structure"]
    scalp_cfg = qualification["scalp"]

    common_cfg["direction_votes_required"] = (
        common_votes_required
    )

    breakout_cfg.update({
        "enabled": bool(b["enabled"]),
        "developing_candidate_enabled": bool(
            b["developing_candidate_enabled"]
        ),
        "support_resistance_lookback":
            breakout_lookback,
        "developing_proximity_atr": proximity,
        "confirmation_distance_atr": confirmation,
        "max_price_extension_atr":
            breakout_max_extension,
        "minimum_atr_percent": breakout_atr_min,
        "direction_votes_required":
            b["direction_votes_required"],
        "fast_momentum_minutes":
            b["fast_momentum_minutes"],
        "slow_momentum_minutes":
            b["slow_momentum_minutes"],
        "require_fast_momentum":
            b["require_fast_momentum"],
        "require_slow_momentum":
            b["require_slow_momentum"],
    })

    structure_cfg.update({
        "enabled": bool(s["enabled"]),
        "ema_alignment_mode": alignment,
        "direction_votes_required":
            s["direction_votes_required"],
        "minimum_ema_separation_percent":
            structure_min_separation,
        "pullback_tolerance_atr":
            structure_pullback,
        "allow_continuation_entry": bool(
            s["allow_continuation_entry"]
        ),
        "max_price_extension_atr":
            structure_max_extension,
        "fast_momentum_minutes":
            s["fast_momentum_minutes"],
        "slow_momentum_minutes":
            s["slow_momentum_minutes"],
        "require_fast_momentum":
            s["require_fast_momentum"],
        "require_slow_momentum":
            s["require_slow_momentum"],
    })

    scalp_cfg.update({
        "enabled": bool(p["enabled"]),
        "require_sideways_market": bool(
            p["require_sideways_market"]
        ),
        "ema_compression_atr_max":
            p["ema_compression_atr_max"],
        "range20_atr_max": p["range_atr_max"],
        "momentum15_atr_multiplier_max":
            p["momentum_atr_max"],
        "preliminary_ema_separation_percent":
            p["preliminary_ema_separation_percent"],
        "preliminary_move_5m_percent":
            p["preliminary_move_5m_percent"],
        "quality_threshold":
            p["quality_threshold"],
        "minimum_fee_coverage_multiplier":
            p["minimum_fee_coverage_multiplier"],
    })

    # ========================================================
    # BUILD UNIT 4 -> UNIT 5 SNAPSHOT
    # ========================================================

    snapshot = {
        "exchange": "WEEX",
        "api_version": "V3",
        "symbol": exchange["market_symbol"],
        "interval": "1m",
        "price_type": "MARK",

        "live_mark_price": live_mark,
        "previous_close": previous_close,
        "latest_close": latest_close,

        "latest_open_time_ms":
            latest["open_time_ms"],
        "latest_close_time_ms":
            latest["close_time_ms"],
        "exchange_time_ms": market_time_ms,

        "ema19": ema19,
        "ema50": ema50,
        "ema100": ema100,
        "ema200": ema200,

        "ema19_50_separation_pct": separation,
        "ema_structure": ema_structure,

        "short_term_move_pct": moves[1],
        "move_1m_pct": moves[1],
        "move_5m_pct": moves[5],
        "move_15m_pct": moves[15],
        "move_30m_pct": moves[30],
        "move_60m_pct": moves[60],
        "move_120m_pct": moves[120],

        "recent_closed_klines": [
            dict(item) for item in closed[-60:]
        ],
        "candle_count": len(candles),
        "closed_candle_count": len(closed),
        "newest_returned_candle_closed": (
            candles[-1]["close_time_ms"]
            <= market_time_ms
        ),
        "source":
            "WEEX_V3_PUBLIC_MARK_PRICE_KLINES",

        "atr14": atr14,
        "atr_percent": atr_percent,

        "support20": support,
        "resistance20": resistance,
        "range20_atr_ratio": (
            resistance - support
        ) / atr14,

        "near_resistance": bool(
            latest_close >= resistance - proximity * atr14
        ),
        "near_support": bool(
            latest_close <= support + proximity * atr14
        ),

        "breakout_confirmed_long":
            breakout_confirmed_long,
        "breakout_confirmed_short":
            breakout_confirmed_short,
        "breakout_developing_long":
            breakout_developing_long,
        "breakout_developing_short":
            breakout_developing_short,

        "structure_developing_long":
            structure_developing_long,
        "structure_developing_short":
            structure_developing_short,

        "structure_trend_direction":
            structure_side,
        "structure_ema_alignment_mode":
            alignment,
        "structure_momentum_fast_confirmed":
            structure_fast_confirmed,
        "structure_momentum_slow_confirmed":
            structure_slow_confirmed,

        "sideways_candidate": sideways_candidate,

        "direction_long_votes": long_votes,
        "direction_short_votes": short_votes,
        "direction_evidence": direction,

        "ema_cluster_height": ema_cluster,
        "ema_compression_atr": compression_atr,
        "scalp_range_atr": scalp_range_atr,
        "scalp_momentum_atr": momentum15_atr,

        "scalp_preliminary_ema_min_pct":
            p["preliminary_ema_separation_percent"],
        "scalp_preliminary_move_min_pct":
            p["preliminary_move_5m_percent"],

        "price_extension_cluster": (
            price_extension_atr
        ),
        "price_overextended": price_overextended,

        "strategy_evidence_version":
            "U4_HYBRID_V2",
        "qualification_tuning_revision":
            "UNIT4_V5_FULLY_INTEGRATED",

        "qualification_settings": {
            "breakout_lookback": breakout_lookback,
            "breakout_proximity_atr": proximity,
            "breakout_confirmation_atr": confirmation,
            "structure_pullback_atr":
                structure_pullback,
            "structure_max_extension_atr":
                structure_max_extension,
            "structure_ema_alignment_mode":
                alignment,
            "scalp_compression_atr":
                p["ema_compression_atr_max"],
            "scalp_range_atr":
                p["range_atr_max"],
            "scalp_momentum_atr":
                p["momentum_atr_max"],
        },

        "read_only": True,
        "trade_authorized": False,
        "order_payload_created": False,
    }

    log(f"UNIT 4 {snapshot['symbol']} CLOSED CANDLES = {len(closed)} | ATR14 = {atr14} | DIRECTION = {direction}")

    return snapshot


# ============================================================
# 4.5 SINGLE EXECUTION CALL
# ============================================================

FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT = None

try:

    FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT = (
        fresh_reconstruction_unit_4()
    )

except Exception as exc:

    log(
        f"UNIT 4 INITIAL ANALYSIS FAILED: {exc}"
    )


# ============================================================
# END COMPLETE UNIT 4 V6 REPLACEMENT
# UNIT 5 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# START COMPLETE UNIT 5 V9
# ADJUSTABLE HYBRID STRATEGY CLASSIFICATION
# BASELINE: ORIGINAL 37278-LINE WORKING MODEL
# ZERO INDENTATION
# ============================================================


# ============================================================
# 5.1 NUMERIC AND DIRECTION HELPERS
# ============================================================

def unit_5_number(value, name):

    if isinstance(value, bool):
        raise ValueError(
            "UNIT 5 INVALID " + name
        )

    try:
        value = float(value)

    except (
        TypeError,
        ValueError,
        OverflowError
    ) as exc:

        raise ValueError(
            "UNIT 5 INVALID " + name
        ) from exc

    if not math.isfinite(value):

        raise ValueError(
            "UNIT 5 NONFINITE " + name
        )

    return value


def unit_5_direction(value):

    if value > 0:
        return "LONG"

    if value < 0:
        return "SHORT"

    return "NONE"


def unit_5_side_matches(value, side):

    return (
        value > 0 if side == "LONG"
        else value < 0 if side == "SHORT"
        else False
    )


# ============================================================
# 5.2 STRATEGY CLASSIFICATION
#
# EXPLICIT CONFIGURATION AND MARKET ANALYSIS INPUTS.
#
# NO GLOBAL CONFIGURATION DEPENDENCY.
# NO UNIT READINESS DEPENDENCY.
# NO VERSION MATCHING REQUIREMENT.
# NO EXCHANGE PERMISSION CHECK.
# ============================================================

def fresh_reconstruction_unit_5(
    unit_2_config,
    unit_4_snapshot
):

    config = unit_2_config
    analysis = unit_4_snapshot

    qualification = config["qualification"]

    common = qualification["common"]
    b = qualification["breakout"]
    s = qualification["structure"]
    p = qualification["scalp"]

    def n(key):

        return unit_5_number(
            analysis[key],
            key
        )

    def flag(key):

        return bool(
            analysis[key]
        )

    def setting_number(
        section,
        key,
        fallback=None
    ):

        return unit_5_number(
            section.get(key, fallback),
            key
        )

    def setting_bool(
        section,
        key,
        fallback=None
    ):

        return bool(
            section.get(key, fallback)
        )

    # ========================================================
    # 5.3 MARKET INPUTS
    # ========================================================

    exchange_ms = n(
        "exchange_time_ms"
    )

    close_ms = n(
        "latest_close_time_ms"
    )

    candle_age = (
        exchange_ms - close_ms
    ) / 1000.0

    live_price = n(
        "live_mark_price"
    )

    previous_close = n(
        "previous_close"
    )

    latest_close = n(
        "latest_close"
    )

    ema19 = n("ema19")
    ema50 = n("ema50")
    ema200 = n("ema200")

    atr14 = n("atr14")

    separation = abs(
        n("ema19_50_separation_pct")
    )

    if min(

        live_price,
        previous_close,
        latest_close,
        ema19,
        ema50,
        ema200,
        atr14

    ) <= 0:

        raise ValueError(
            "UNIT 5 INVALID MARKET INDICATOR"
        )

    periods = (
        1, 5, 15, 30, 60, 120
    )

    moves = {

        period: n(
            "move_%dm_pct" % period
        )

        for period in periods
    }

    directions = {

        period: unit_5_direction(
            moves[period]
        )

        for period in periods
    }

    short_move = n(
        "short_term_move_pct"
    )

    ema_structure = str(
        analysis.get(
            "ema_structure",
            "MIXED"
        )
    ).upper()

    # --------------------------------------------------------
    # ORIGINAL EMA DIRECTION CLASSIFICATION
    #
    # DIAGNOSTIC ONLY.
    # DOES NOT OVERRIDE EARLY STRUCTURE MODE.
    # --------------------------------------------------------

    bullish = (
        ema19 > ema50 > ema200
    )

    bearish = (
        ema19 < ema50 < ema200
    )

    ema_direction = (

        "LONG" if bullish

        else "SHORT" if bearish

        else "NONE"
    )

    direction_evidence = str(
        analysis.get(
            "direction_evidence",
            "NONE"
        )
    ).upper()

    long_votes = n(
        "direction_long_votes"
    )

    short_votes = n(
        "direction_short_votes"
    )

    # ========================================================
    # 5.4 DIRECTIONAL VOTING
    # ========================================================

    def votes_pass(side, section):

        if side not in (
            "LONG",
            "SHORT"
        ):

            return False

        required = setting_number(

            section,

            "direction_votes_required",

            common.get(
                "direction_votes_required",
                2
            )
        )

        actual = (

            long_votes

            if side == "LONG"

            else short_votes
        )

        return actual >= required

    # ========================================================
    # 5.5 MOMENTUM CONFIRMATION
    # ========================================================

    def momentum_pass(side, section):

        if side not in (
            "LONG",
            "SHORT"
        ):

            return False

        fast = int(
            setting_number(
                section,
                "fast_momentum_minutes",
                5
            )
        )

        slow = int(
            setting_number(
                section,
                "slow_momentum_minutes",
                15
            )
        )

        require_fast = setting_bool(
            section,
            "require_fast_momentum",
            True
        )

        require_slow = setting_bool(
            section,
            "require_slow_momentum",
            True
        )

        return (

            (
                not require_fast

                or unit_5_side_matches(
                    moves[fast],
                    side
                )
            )

            and

            (
                not require_slow

                or unit_5_side_matches(
                    moves[slow],
                    side
                )
            )
        )

    # ========================================================
    # 5.6 ORIGINAL STRATEGY EVIDENCE
    # ========================================================

    b_long = flag(
        "breakout_confirmed_long"
    )

    b_short = flag(
        "breakout_confirmed_short"
    )

    bd_long = flag(
        "breakout_developing_long"
    )

    bd_short = flag(
        "breakout_developing_short"
    )

    sd_long = flag(
        "structure_developing_long"
    )

    sd_short = flag(
        "structure_developing_short"
    )

    sideways_evidence = flag(
        "sideways_candidate"
    )

    overextended = flag(
        "price_overextended"
    )

    structure_trend = str(

        analysis.get(
            "structure_trend_direction",
            "NONE"
        )

    ).upper()

    structure_ema_mode = str(

        analysis.get(
            "structure_ema_alignment_mode",
            "EARLY"
        )

    ).upper()

    # ========================================================
    # 5.7 ORIGINAL HYBRID CLASSIFIER
    # ========================================================

    scalp_direction = "NONE"

    if (
        ema19 > ema50
        and moves[5] > 0
    ):

        scalp_direction = "LONG"

    elif (
        ema19 < ema50
        and moves[5] < 0
    ):

        scalp_direction = "SHORT"

    scalp_move = abs(
        moves[5]
    )

    scalp_1m_support = (

        scalp_direction in (
            "LONG",
            "SHORT"
        )

        and directions[1]
        == scalp_direction
    )

    # --------------------------------------------------------
    # ORIGINAL STRUCTURE CLASSIFIER
    # --------------------------------------------------------

    structure_direction = "NONE"

    if (

        ema_direction != "NONE"

        and directions[15]
        == ema_direction

    ):

        structure_direction = (
            ema_direction
        )

    structure_move = abs(
        moves[15]
    )

    # --------------------------------------------------------
    # ORIGINAL BREAKOUT CLASSIFIER
    # --------------------------------------------------------

    breakout_primary = (
        directions[30]
    )

    breakout_fast_support = (

        breakout_primary != "NONE"

        and breakout_primary in (

            directions[5],

            directions[15]
        )
    )

    breakout_direction = "NONE"

    if (

        breakout_primary == "LONG"

        and breakout_fast_support

        and ema19 > ema50

        and latest_close > ema19

        and latest_close > ema200

    ):

        breakout_direction = "LONG"

    elif (

        breakout_primary == "SHORT"

        and breakout_fast_support

        and ema19 < ema50

        and latest_close < ema19

        and latest_close < ema200

    ):

        breakout_direction = "SHORT"

    breakout_move = abs(
        moves[30]
    )

    # ========================================================
    # END UNIT 5 V9 - PART 1
    # PART 2 CONTINUES INSIDE THIS FUNCTION
    # ========================================================

        # ========================================================
    # 5.8 ADJUSTABLE BREAKOUT QUALIFICATION
    # ========================================================

    breakout_side = (

        "LONG" if b_long and not b_short

        else "SHORT" if b_short and not b_long

        else "NONE"
    )

    breakout_enabled = setting_bool(
        b,
        "enabled",
        True
    )

    breakout_momentum_ok = (

        breakout_side != "NONE"

        and momentum_pass(
            breakout_side,
            b
        )
    )

    breakout_votes_ok = (

        breakout_side != "NONE"

        and votes_pass(
            breakout_side,
            b
        )
    )

    # BREAKOUT uses its own extension conditions.
    # STRUCTURE overextension must not reject BREAKOUT.

    breakout_qualified = bool(

        breakout_enabled

        and breakout_side != "NONE"

        and breakout_side == direction_evidence

        and breakout_votes_ok

        and breakout_momentum_ok
    )

    # ========================================================
    # 5.9 ADJUSTABLE STRUCTURE QUALIFICATION
    # ========================================================

    structure_enabled = setting_bool(
        s,
        "enabled",
        True
    )

    structure_side = structure_trend

    structure_developing_same_side = (

        sd_long if structure_side == "LONG"

        else sd_short if structure_side == "SHORT"

        else False
    )

    structure_votes_ok = (

        structure_side in (
            "LONG",
            "SHORT"
        )

        and votes_pass(
            structure_side,
            s
        )
    )

    structure_momentum_ok = (

        structure_side in (
            "LONG",
            "SHORT"
        )

        and momentum_pass(
            structure_side,
            s
        )
    )

    extension_atr = (

        abs(latest_close - ema19)

        / atr14
    )

    max_structure_extension = setting_number(

        s,

        "max_price_extension_atr",

        2.0
    )

    structure_extension_ok = (

        extension_atr

        <= max_structure_extension
    )

    # EARLY mode does not require EMA200 alignment.
    # STRICT alignment is already evaluated in Unit 4.
    # No additional EMA200 restriction is introduced.

    structure_qualified = bool(

        structure_enabled

        and structure_side in (
            "LONG",
            "SHORT"
        )

        and direction_evidence == structure_side

        and structure_developing_same_side

        and structure_votes_ok

        and structure_momentum_ok

        and structure_extension_ok

        and not overextended
    )

    # ========================================================
    # 5.10 ADJUSTABLE SCALP PRELIMINARY QUALIFICATION
    # ========================================================

    scalp_enabled = setting_bool(

        p,

        "enabled",

        True
    )

    scalp_ema_min = setting_number(

        p,

        "preliminary_ema_separation_percent",

        0.03
    )

    scalp_move_min = setting_number(

        p,

        "preliminary_move_5m_percent",

        0.015
    )

    if scalp_ema_min < 0 or scalp_move_min < 0:

        raise ValueError(
            "UNIT 5 INVALID SCALP THRESHOLDS"
        )

    # --------------------------------------------------------
    # ORIGINAL EMA-BASED SCALP SIGNAL
    # --------------------------------------------------------

    original_scalp_signal = bool(

        scalp_direction in (
            "LONG",
            "SHORT"
        )

        and separation >= scalp_ema_min

        and scalp_move >= scalp_move_min
    )

    # --------------------------------------------------------
    # PRICE-FIRST SCALP SIGNAL
    #
    # ALLOWS PRICE ACTION TO DEVELOP BEFORE EMA ALIGNMENT.
    # --------------------------------------------------------

    price_first_scalp_signal = bool(

        directions[5] in (
            "LONG",
            "SHORT"
        )

        and abs(moves[5]) >= scalp_move_min

        and directions[1] == directions[5]
    )

    scalp_direction_candidate = (
        scalp_direction
    )

    if (

        scalp_direction_candidate == "NONE"

        and price_first_scalp_signal

    ):

        scalp_direction_candidate = (
            directions[5]
        )

    scalp_preliminary = bool(

        scalp_enabled

        and (

            original_scalp_signal

            or price_first_scalp_signal
        )

        and scalp_direction_candidate in (
            "LONG",
            "SHORT"
        )
    )

    # ========================================================
    # 5.11 SIDEWAYS MARKET POLICY
    # ========================================================

    scalp_require_sideways = setting_bool(

        p,

        "require_sideways_market",

        True
    )

    scalp_sideways_ok = (

        sideways_evidence

        if scalp_require_sideways

        else True
    )

    scalp_quality_minimum = setting_number(

        p,

        "quality_threshold",

        70.0
    )

    fee_multiplier = setting_number(

        p,

        "minimum_fee_coverage_multiplier",

        2.0
    )

    if not (

        0 <= scalp_quality_minimum <= 100

        and fee_multiplier >= 1

    ):

        raise ValueError(
            "UNIT 5 INVALID SCALP QUALITY SETTINGS"
        )

    # ========================================================
    # 5.12 DEVELOPING HIGHER-PRIORITY CANDIDATES
    #
    # ONLY ENABLED STRATEGIES MAY RESERVE PRIORITY.
    # DISABLED STRATEGIES MUST NOT BLOCK SCALP.
    # ========================================================

    breakout_developing_enabled = setting_bool(

        b,

        "developing_candidate_enabled",

        True
    )

    breakout_developing = bool(

        breakout_enabled

        and breakout_developing_enabled

        and (bd_long != bd_short)
    )

    structure_developing = bool(

        structure_enabled

        and (sd_long != sd_short)
    )

    higher_mode_developing = bool(

        breakout_developing

        or structure_developing
    )

    developing_breakout_direction = (

        "LONG" if breakout_developing and bd_long

        else "SHORT" if breakout_developing and bd_short

        else "NONE"
    )

    developing_structure_direction = (

        "LONG" if structure_developing and sd_long

        else "SHORT" if structure_developing and sd_short

        else "NONE"
    )

    # ========================================================
    # 5.13 EXCLUSIVE STRATEGY ARBITRATION
    #
    # PRIORITY:
    #
    # 1. QUALIFIED BREAKOUT
    # 2. QUALIFIED STRUCTURE
    # 3. DEVELOPING BREAKOUT
    # 4. DEVELOPING STRUCTURE
    # 5. PRELIMINARY SCALP
    #
    # APPLIES ONLY TO NEW AUTOMATED ENTRY.
    # DOES NOT CONTROL EXISTING POSITION MANAGEMENT.
    # ========================================================

    qualified = False

    active_mode = "NONE"

    direction = "NONE"

    candidate_mode = "NONE"

    candidate_stage = "NONE"

    candidate_direction = "NONE"

    reason = "NO_ACCEPTABLE_CANDIDATE"

    breakout_ready = False

    structure_ready = False

    scalp_ready = False

    # --------------------------------------------------------
    # PRIORITY 1: QUALIFIED BREAKOUT
    # --------------------------------------------------------

    if breakout_qualified:

        qualified = True

        active_mode = "BREAKOUT"

        direction = breakout_side

        candidate_mode = "BREAKOUT"

        candidate_stage = "QUALIFIED"

        candidate_direction = breakout_side

        breakout_ready = True

        reason = "HYBRID_BREAKOUT_CONFIRMED"

    # --------------------------------------------------------
    # PRIORITY 2: QUALIFIED STRUCTURE
    # --------------------------------------------------------

    elif structure_qualified:

        qualified = True

        active_mode = "STRUCTURE"

        direction = structure_side

        candidate_mode = "STRUCTURE"

        candidate_stage = "QUALIFIED"

        candidate_direction = structure_side

        structure_ready = True

        reason = "HYBRID_STRUCTURE_QUALIFIED"

    # --------------------------------------------------------
    # PRIORITY 3: DEVELOPING BREAKOUT
    # --------------------------------------------------------

    elif breakout_developing:

        candidate_mode = "BREAKOUT"

        candidate_stage = "DEVELOPING"

        candidate_direction = (
            developing_breakout_direction
        )

        reason = "BREAKOUT_DEVELOPING_PROTECTED"

    # --------------------------------------------------------
    # PRIORITY 4: DEVELOPING STRUCTURE
    # --------------------------------------------------------

    elif structure_developing:

        candidate_mode = "STRUCTURE"

        candidate_stage = "DEVELOPING"

        candidate_direction = (
            developing_structure_direction
        )

        reason = "STRUCTURE_DEVELOPING_PROTECTED"

    # --------------------------------------------------------
    # PRIORITY 5: PRELIMINARY SCALP
    # --------------------------------------------------------

    elif scalp_preliminary and scalp_sideways_ok:

        candidate_mode = "SCALP"

        candidate_stage = "PENDING_UNIT_6"

        candidate_direction = (
            scalp_direction_candidate
        )

        scalp_ready = True

        reason = "SCALP_PENDING_UNIT_6_QUALITY"

    # --------------------------------------------------------
    # SCALP PRELIMINARY SIGNAL WITHOUT SIDEWAYS CONTEXT
    # --------------------------------------------------------

    elif scalp_preliminary:

        candidate_stage = "REJECTED"

        reason = "SCALP_NOT_SIDEWAYS_MARKET"

    # ========================================================
    # 5.14 INDEPENDENT STRATEGY DIAGNOSTICS
    #
    # DIAGNOSTICS EXPLAIN CLASSIFICATION.
    # THEY DO NOT INTRODUCE ADDITIONAL QUALIFICATION RULES.
    # ========================================================

    breakout_rejection_reason = "NOT_CONFIRMED"

    if not breakout_enabled:

        breakout_rejection_reason = "DISABLED"

    elif b_long and b_short:

        breakout_rejection_reason = (
            "CONFLICTING_DIRECTION"
        )

    elif breakout_qualified:

        breakout_rejection_reason = "NONE"

    elif breakout_side != "NONE":

        if breakout_side != direction_evidence:

            breakout_rejection_reason = (
                "DIRECTION_MISMATCH"
            )

        elif not breakout_votes_ok:

            breakout_rejection_reason = (
                "INSUFFICIENT_VOTES"
            )

        elif not breakout_momentum_ok:

            breakout_rejection_reason = (
                "MOMENTUM_FAILED"
            )

        else:

            breakout_rejection_reason = (
                "NOT_QUALIFIED"
            )

    elif breakout_developing:

        breakout_rejection_reason = "DEVELOPING"

    # --------------------------------------------------------
    # STRUCTURE DIAGNOSTICS
    # --------------------------------------------------------

    structure_rejection_reason = "NOT_QUALIFIED"

    if not structure_enabled:

        structure_rejection_reason = "DISABLED"

    elif structure_qualified:

        structure_rejection_reason = "NONE"

    elif structure_side not in (
        "LONG",
        "SHORT"
    ):

        structure_rejection_reason = (
            "NO_STRUCTURE_DIRECTION"
        )

    elif structure_side != direction_evidence:

        structure_rejection_reason = (
            "DIRECTION_MISMATCH"
        )

    elif not structure_votes_ok:

        structure_rejection_reason = (
            "INSUFFICIENT_VOTES"
        )

    elif not structure_momentum_ok:

        structure_rejection_reason = (
            "MOMENTUM_FAILED"
        )

    elif not structure_extension_ok or overextended:

        structure_rejection_reason = (
            "PRICE_OVEREXTENDED"
        )

    elif structure_developing:

        structure_rejection_reason = "DEVELOPING"

    # --------------------------------------------------------
    # SCALP DIAGNOSTICS
    # --------------------------------------------------------

    if not scalp_enabled:

        scalp_rejection_reason = "DISABLED"

    elif not scalp_preliminary:

        scalp_rejection_reason = (
            "PRELIMINARY_FAILED"
        )

    elif breakout_ready or structure_ready:

        scalp_rejection_reason = (
            "HIGHER_MODE_QUALIFIED"
        )

    elif higher_mode_developing:

        scalp_rejection_reason = (
            "HIGHER_MODE_DEVELOPING"
        )

    elif not scalp_sideways_ok:

        scalp_rejection_reason = (
            "NOT_SIDEWAYS_MARKET"
        )

    else:

        scalp_rejection_reason = (
            "PENDING_UNIT_6"
        )

    # --------------------------------------------------------
    # PRESERVE HIGHER-PRIORITY REJECTION INFORMATION
    # --------------------------------------------------------

    if (

        not qualified

        and candidate_stage == "REJECTED"

        and breakout_side != "NONE"

    ):

        reason = (

            "BREAKOUT_REJECTED_"

            + breakout_rejection_reason
        )

    # ========================================================
    # 5.15 SCALP TRANSACTION COST ESTIMATE
    #
    # ESTIMATION ONLY.
    # NO FEE COVERAGE REJECTION IN UNIT 5.
    # UNIT 6 APPLIES THE EXISTING RENDER SWITCH.
    # ========================================================

    include_entry_fee = setting_bool(

        p,

        "include_entry_fee",

        True
    )

    include_exit_fee = setting_bool(

        p,

        "include_exit_fee",

        True
    )

    fee_sides = (

        int(include_entry_fee)

        + int(include_exit_fee)
    )

    estimated_taker_fee = setting_number(

        p,

        "estimated_taker_fee_percent",

        0.08
    )

    estimated_slippage = setting_number(

        p,

        "estimated_slippage_percent",

        0.0
    )

    if (

        estimated_taker_fee < 0

        or estimated_slippage < 0

    ):

        raise ValueError(
            "UNIT 5 INVALID TRANSACTION COST"
        )

    round_trip_fee = (

        estimated_taker_fee * fee_sides

        + estimated_slippage
    )

    # ========================================================
    # END COMPLETE UNIT 5 V9 - PART 2
    # PART 3 CONTINUES INSIDE THIS FUNCTION
    # ========================================================


        # ========================================================
    # 5.16 FINAL CLASSIFICATION OUTPUT
    #
    # PRESERVE USEFUL ORIGINAL MARKET EVIDENCE.
    # NO MANDATORY FIELD COUNT.
    # NO VERSION MATCHING REQUIREMENT.
    # ========================================================

    candidate = {

        "symbol": analysis["symbol"],

        "qualified": qualified,

        "active_mode": active_mode,

        "direction": direction,

        "qualification_reason": reason,

        "candidate_mode": candidate_mode,

        "candidate_stage": candidate_stage,

        "candidate_direction": candidate_direction,

        # ----------------------------------------------------
        # MARKET PRICE EVIDENCE
        # ----------------------------------------------------

        "live_mark_price": live_price,

        "previous_close": previous_close,

        "latest_close": latest_close,

        "exchange_time_ms": int(exchange_ms),

        "latest_close_time_ms": int(close_ms),

        "candidate_age_seconds": candle_age,

        "atr14": atr14,

        "atr_percent": (
            atr14 / latest_close * 100.0
        ),

        # ----------------------------------------------------
        # EMA EVIDENCE
        # ----------------------------------------------------

        "ema19": ema19,

        "ema50": ema50,

        "ema100": analysis.get("ema100"),

        "ema200": ema200,

        "ema19_50_separation_pct": separation,

        "ema_structure": ema_structure,

        "ema_direction": ema_direction,

        "price_above_ema19": (
            live_price > ema19
        ),

        "price_above_ema50": (
            live_price > ema50
        ),

        "price_above_ema200": (
            live_price > ema200
        ),

        "latest_close_above_previous": (
            latest_close > previous_close
        ),

        # ----------------------------------------------------
        # MOMENTUM EVIDENCE
        # ----------------------------------------------------

        "momentum_direction": directions[1],

        "direction_agreement": (
            structure_direction != "NONE"
        ),

        "short_term_move_pct": short_move,

        "absolute_short_term_move_pct": (
            abs(short_move)
        ),

        "move_1m_pct": moves[1],

        "move_5m_pct": moves[5],

        "move_15m_pct": moves[15],

        "move_30m_pct": moves[30],

        "move_60m_pct": moves[60],

        "move_120m_pct": moves[120],

        "momentum_1m_direction": directions[1],

        "momentum_5m_direction": directions[5],

        "momentum_15m_direction": directions[15],

        "momentum_30m_direction": directions[30],

        "momentum_60m_direction": directions[60],

        "momentum_120m_direction": directions[120],

        # ----------------------------------------------------
        # DIRECTIONAL EVIDENCE
        # ----------------------------------------------------

        "direction_evidence": direction_evidence,

        "direction_long_votes": long_votes,

        "direction_short_votes": short_votes,

        # ----------------------------------------------------
        # ORIGINAL HYBRID CLASSIFIER EVIDENCE
        # ----------------------------------------------------

        "scalp_direction": scalp_direction,

        "scalp_move_pct": scalp_move,

        "scalp_1m_support": scalp_1m_support,

        "structure_direction": structure_direction,

        "structure_move_pct": structure_move,

        "breakout_direction": breakout_direction,

        "breakout_move_pct": breakout_move,

        "breakout_fast_support": breakout_fast_support,

        # ----------------------------------------------------
        # BREAKOUT QUALIFICATION
        # ----------------------------------------------------

        "breakout_enabled": breakout_enabled,

        "breakout_candidate": bool(

            breakout_qualified

            or breakout_developing
        ),

        "breakout_ready": breakout_ready,

        "breakout_qualified": breakout_qualified,

        "hybrid_breakout_qualified": (
            breakout_qualified
        ),

        "breakout_developing": (
            breakout_developing
        ),

        "breakout_qualified_direction": (
            breakout_side
            if breakout_qualified
            else "NONE"
        ),

        "developing_breakout_direction": (
            developing_breakout_direction
        ),

        "breakout_votes_pass": (
            breakout_votes_ok
        ),

        "breakout_momentum_pass": (
            breakout_momentum_ok
        ),

        "breakout_confirmation_votes": (

            long_votes

            if breakout_side == "LONG"

            else short_votes

            if breakout_side == "SHORT"

            else 0
        ),

        "breakout_rejection_reason": (
            breakout_rejection_reason
        ),

        # ----------------------------------------------------
        # STRUCTURE QUALIFICATION
        # ----------------------------------------------------

        "structure_enabled": structure_enabled,

        "structure_candidate": bool(

            structure_qualified

            or structure_developing
        ),

        "structure_ready": structure_ready,

        "structure_qualified": (
            structure_qualified
        ),

        "hybrid_structure_qualified": (
            structure_qualified
        ),

        "structure_developing": (
            structure_developing
        ),

        "structure_qualified_direction": (

            structure_side

            if structure_qualified

            else "NONE"
        ),

        "developing_structure_direction": (
            developing_structure_direction
        ),

        "structure_ema_alignment_mode": (
            structure_ema_mode
        ),

        "structure_trend_direction": (
            structure_trend
        ),

        "structure_direction_votes": (

            long_votes

            if structure_side == "LONG"

            else short_votes

            if structure_side == "SHORT"

            else 0
        ),

        "structure_extension_atr": extension_atr,

        "structure_extension_pass": (
            structure_extension_ok
        ),

        "structure_momentum_agreement": (
            structure_momentum_ok
        ),

        "structure_votes_pass": (
            structure_votes_ok
        ),

        "structure_momentum_pass": (
            structure_momentum_ok
        ),

        "structure_rejection_reason": (
            structure_rejection_reason
        ),

        # ----------------------------------------------------
        # SCALP PRELIMINARY QUALIFICATION
        # ----------------------------------------------------

        "scalp_enabled": scalp_enabled,

        "scalp_candidate": scalp_preliminary,

        "scalp_ready": scalp_ready,

        "scalp_preliminary": scalp_preliminary,

        "scalp_direction_candidate": (
            scalp_direction_candidate
        ),

        "scalp_original_signal": (
            original_scalp_signal
        ),

        "scalp_price_first_signal": (
            price_first_scalp_signal
        ),

        "scalp_preliminary_ema_min_pct": (
            scalp_ema_min
        ),

        "scalp_preliminary_move_min_pct": (
            scalp_move_min
        ),

        "scalp_sideways_required": (
            scalp_require_sideways
        ),

        "scalp_sideways_pass": (
            scalp_sideways_ok
        ),

        "sideways_context": sideways_evidence,

        "scalp_quality_pending_unit6": (
            scalp_ready
        ),

        "scalp_rejection_reason": (
            scalp_rejection_reason
        ),

        # ----------------------------------------------------
        # UNIT 6 QUALITY ASSESSMENT INPUTS
        # ----------------------------------------------------

        "scalp_quality_minimum": (
            scalp_quality_minimum
        ),

        "scalp_price_weight_percent": (
            setting_number(
                p,
                "price_action_weight_percent",
                50.0
            )
        ),

        "ema_compression_atr": (
            analysis.get("ema_compression_atr")
        ),

        "scalp_range_atr": (
            analysis.get("scalp_range_atr")
        ),

        "scalp_momentum_atr": (
            analysis.get("scalp_momentum_atr")
        ),

        "price_overextended": overextended,

        # ----------------------------------------------------
        # TRANSACTION COST ESTIMATION
        # ----------------------------------------------------

        "estimated_taker_fee_pct": (
            estimated_taker_fee
        ),

        "estimated_slippage_pct": (
            estimated_slippage
        ),

        "estimated_round_trip_fee_pct": (
            round_trip_fee
        ),

        "scalp_minimum_fee_coverage": (
            fee_multiplier
        ),

        "estimated_fee_coverage_move_pct": (

            round_trip_fee

            * fee_multiplier
        ),

        # ----------------------------------------------------
        # EXCLUSIVE STRATEGY ARBITRATION
        # ----------------------------------------------------

        "higher_mode_developing": (
            higher_mode_developing
        ),

        "candidate_protected": (
            candidate_stage == "DEVELOPING"
        ),

        "strategy_priority": (

            "BREAKOUT",

            "STRUCTURE",

            "SCALP"
        ),

        # ----------------------------------------------------
        # INFORMATIONAL SOURCE IDENTIFICATION
        #
        # NOT A VERSION VALIDATION REQUIREMENT.
        # ----------------------------------------------------

        "classification_source": (
            "UNIT5_V9"
        ),

        "classification_scope": (
            "NEW_ENTRY_STRATEGY"
        ),
    }

    # ========================================================
    # 5.17 CONSOLIDATED DIAGNOSTICS
    #
    # NO REPETITIVE PRINTING OF EVERY INDICATOR.
    # NO STARTUP TEST REQUIREMENT.
    # NO EXECUTION AUTHORIZATION ASSERTIONS.
    # ========================================================

    candidate["diagnostics"] = {

        "breakout": {

            "enabled": breakout_enabled,

            "qualified": breakout_qualified,

            "developing": breakout_developing,

            "direction": breakout_side,

            "votes_pass": breakout_votes_ok,

            "momentum_pass": breakout_momentum_ok,

            "reason": breakout_rejection_reason,
        },

        "structure": {

            "enabled": structure_enabled,

            "qualified": structure_qualified,

            "developing": structure_developing,

            "direction": structure_side,

            "alignment": structure_ema_mode,

            "votes_pass": structure_votes_ok,

            "momentum_pass": structure_momentum_ok,

            "extension_pass": structure_extension_ok,

            "reason": structure_rejection_reason,
        },

        "scalp": {

            "enabled": scalp_enabled,

            "preliminary": scalp_preliminary,

            "selected": scalp_ready,

            "direction": scalp_direction_candidate,

            "sideways_pass": scalp_sideways_ok,

            "quality_pending": scalp_ready,

            "reason": scalp_rejection_reason,
        },
    }

    return candidate


# ============================================================
# 5.18 CONSOLIDATED CLASSIFICATION REPORTING
#
# ZERO INDENTATION.
#
# REPORTING IS OPTIONAL AND INDEPENDENT OF CLASSIFICATION.
# NO REPORTING RESULT IS REQUIRED FOR EXECUTION.
# ============================================================

def unit_5_report(candidate):

    message = (

        f"UNIT 5 {candidate['symbol']}"

        f" | MODE = {candidate['active_mode']}"

        f" | CANDIDATE = {candidate['candidate_mode']}"

        f" | STAGE = {candidate['candidate_stage']}"

        f" | DIRECTION = {candidate['candidate_direction']}"

        f" | QUALIFIED = {candidate['qualified']}"

        f" | REASON = {candidate['qualification_reason']}"
    )

    log(message)


# ============================================================
# END COMPLETE UNIT 5 V9
#
# NO MANDATORY STARTUP EXECUTION.
# NO GLOBAL CLASSIFICATION SNAPSHOT REQUIREMENT.
# NO UNIT 5 READY FLAG.
# NO DETERMINISTIC STARTUP TEST.
#
# CONTINUOUS SCAN CALLS UNIT 5 WITH FRESH MARKET EVIDENCE.
#
# UNIT 6 FOLLOWS.
# ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 6 V10
# FINAL ADJUSTABLE SIGNAL QUALIFICATION
# BASELINE: ORIGINAL 37278-LINE WORKING MODEL
# ZERO INDENTATION
# ============================================================


# ============================================================
# 6.1 NUMERIC HELPERS
# ============================================================

def unit_6_number(value, label):

    if isinstance(value, bool):

        raise ValueError(
            "UNIT 6 INVALID " + label
        )

    try:

        number = float(value)

    except (
        TypeError,
        ValueError,
        OverflowError
    ) as exc:

        raise ValueError(
            "UNIT 6 INVALID " + label
        ) from exc

    if not math.isfinite(number):

        raise ValueError(
            "UNIT 6 NONFINITE " + label
        )

    return number


def unit_6_direction(value):

    if value > 0:

        return "LONG"

    if value < 0:

        return "SHORT"

    return "NONE"


def unit_6_clamp(value, minimum, maximum):

    return max(
        minimum,
        min(maximum, value)
    )


# ============================================================
# 6.2 INDEPENDENT SCALP MOMENTUM PERSISTENCE
#
# ORIGINAL WORKING MODEL:
#
# MOMENTUM WINDOWS: 1M, 5M, 15M
# REQUIRED AGREEMENT: 2 OF 3
#
# NO GLOBAL STATE.
# NO DATABASE DEPENDENCY.
# NO UNIT READINESS REQUIREMENT.
# ============================================================

def unit_6_momentum_persistence(
    side,
    move_1m,
    move_5m,
    move_15m
):

    move_1m = unit_6_number(
        move_1m,
        "1M MOMENTUM"
    )

    move_5m = unit_6_number(
        move_5m,
        "5M MOMENTUM"
    )

    move_15m = unit_6_number(
        move_15m,
        "15M MOMENTUM"
    )

    side = str(side).upper()

    direction_1m = unit_6_direction(
        move_1m
    )

    direction_5m = unit_6_direction(
        move_5m
    )

    direction_15m = unit_6_direction(
        move_15m
    )

    directions = (

        direction_1m,

        direction_5m,

        direction_15m
    )

    window = len(directions)

    required = 2

    valid_side = side in (
        "LONG",
        "SHORT"
    )

    confirmations = (

        sum(
            direction == side
            for direction in directions
        )

        if valid_side

        else 0
    )

    momentum_conflict = bool(

        valid_side

        and direction_5m not in (
            side,
            "NONE"
        )
    )

    return {

        "direction": side,

        "direction_1m": direction_1m,

        "direction_5m": direction_5m,

        "direction_15m": direction_15m,

        "persistence_window": window,

        "persistence_required": required,

        "persistence_confirmations":
            confirmations,

        "persistence_directions":
            directions,

        "persistence_pass": bool(

            valid_side

            and confirmations >= required
        ),

        "fifteen_minute_support_pass": bool(

            valid_side

            and direction_15m == side
        ),

        "momentum_conflict":
            momentum_conflict,
    }


# ============================================================
# 6.3 INDEPENDENT SCALP QUALITY SCORING
#
# ORIGINAL SCORING DISTRIBUTION:
#
# PRICE ACTION              30 POINTS
# MOMENTUM PERSISTENCE       20 POINTS
# EMA LOCATION              15 POINTS
# EMA QUALITY               15 POINTS
# VOLATILITY / EXHAUSTION    20 POINTS
#
# TOTAL                    100 POINTS
#
# CAN BE CALLED DIRECTLY WITHOUT RUNNING
# THE COMPLETE UNIT 6 ADMISSION FUNCTION.
# ============================================================

def unit_6_scalp_quality(
    analysis,
    side,
    settings=None
):

    if settings is None:

        settings = {}

    side = str(side).upper()

    def number(key):

        return unit_6_number(
            analysis[key],
            key
        )

    def setting(key, default):

        return unit_6_number(

            settings.get(
                key,
                default
            ),

            key
        )

    # ========================================================
    # MARKET INDICATORS
    # ========================================================

    price = number(
        "latest_close"
    )

    ema19 = number("ema19")

    ema50 = number("ema50")

    ema100 = number("ema100")

    atr = number("atr14")

    move_1m = number(
        "move_1m_pct"
    )

    move_5m = number(
        "move_5m_pct"
    )

    move_15m = number(
        "move_15m_pct"
    )

    compression_atr = number(
        "ema_compression_atr"
    )

    if min(

        price,

        ema19,

        ema50,

        ema100,

        atr

    ) <= 0:

        raise ValueError(
            "UNIT 6 INVALID SCALP INDICATORS"
        )

    # ========================================================
    # ADJUSTABLE QUALITY SETTINGS
    # ========================================================

    quality_minimum = setting(

        "quality_threshold",

        70.0
    )

    compression_limit = setting(

        "ema_compression_atr_max",

        0.7
    )

    minimum_move = setting(

        "preliminary_move_5m_percent",

        0.015
    )

    if not 0 <= quality_minimum <= 100:

        raise ValueError(
            "UNIT 6 INVALID QUALITY MINIMUM"
        )

    if min(

        compression_limit,

        minimum_move

    ) < 0:

        raise ValueError(
            "UNIT 6 INVALID SCALP SETTINGS"
        )

    # ========================================================
    # MOMENTUM PERSISTENCE
    # ========================================================

    persistence = unit_6_momentum_persistence(

        side,

        move_1m,

        move_5m,

        move_15m
    )

    direction_1m = persistence[
        "direction_1m"
    ]

    direction_5m = persistence[
        "direction_5m"
    ]

    confirmations = persistence[
        "persistence_confirmations"
    ]

    window = persistence[
        "persistence_window"
    ]

    # ========================================================
    # EMA COMPRESSION AND PRICE EXTENSION
    # ========================================================

    ema_separation_pct = (

        abs(ema19 - ema50)

        / ema50

        * 100.0
    )

    ema_compressed = (

        compression_atr

        <= compression_limit
    )

    extension_atr = (

        abs(price - ema19)

        / atr
    )

    # ========================================================
    # ORIGINAL EARLY-ENTRY PROTECTION
    #
    # EXTREME EXTENSION: GREATER THAN 1.5 ATR
    # EXTREME SPIKE: GREATER THAN 2 TIMES
    #                AVERAGE 5M MOVEMENT
    #
    # BOTH CONDITIONS INDICATE A LATE IMPULSE.
    # ========================================================

    extreme_extension = (

        extension_atr > 1.5
    )

    spike_ratio = (

        abs(move_1m)

        / max(

            abs(move_5m) / 5.0,

            0.000001
        )
    )

    extreme_spike = (

        spike_ratio > 2.0
    )

    late_impulse = bool(

        extreme_extension

        and extreme_spike
    )

    # ========================================================
    # INITIALIZE QUALITY COMPONENTS
    # ========================================================

    price_action_score = 0.0

    persistence_score = 0.0

    location_score = 0.0

    ema_score = 0.0

    volatility_score = 0.0

    valid_side = side in (

        "LONG",

        "SHORT"
    )

    if valid_side:

        # ====================================================
        # PRICE ACTION: MAXIMUM 30 POINTS
        # ====================================================

        if direction_5m == side:

            price_action_score += 15

        if direction_1m == side:

            price_action_score += 10

        if abs(move_5m) >= minimum_move:

            price_action_score += 5

        # ====================================================
        # PERSISTENCE: MAXIMUM 20 POINTS
        # ====================================================

        persistence_score = (

            20.0

            * confirmations

            / window
        )

        # ====================================================
        # EMA LOCATION: MAXIMUM 15 POINTS
        # ====================================================

        ema19_location_pass = (

            price >= ema19

            if side == "LONG"

            else price <= ema19
        )

        if ema19_location_pass:

            location_score += 10

        ema100_location_pass = (

            price >= ema100

            if side == "LONG"

            else price <= ema100
        )

        if ema100_location_pass:

            location_score += 5

        # ====================================================
        # EMA QUALITY: MAXIMUM 15 POINTS
        # ====================================================

        if ema_compressed:

            ema_score += 10

        ema_alignment_pass = (

            ema19 >= ema50

            if side == "LONG"

            else ema19 <= ema50
        )

        if ema_alignment_pass:

            ema_score += 5

        # ====================================================
        # VOLATILITY AND EXHAUSTION: MAXIMUM 20 POINTS
        # ====================================================

        if not extreme_extension:

            volatility_score += 10

        if not extreme_spike:

            volatility_score += 5

        if not late_impulse:

            volatility_score += 5

    # ========================================================
    # FINAL QUALITY SCORE
    # ========================================================

    quality_score = round(

        unit_6_clamp(

            price_action_score

            + persistence_score

            + location_score

            + ema_score

            + volatility_score,

            0.0,

            100.0
        ),

        2
    )

    quality_pass = bool(

        valid_side

        and quality_score >= quality_minimum
    )

    # ========================================================
    # INDEPENDENT QUALITY RESULT
    # ========================================================

    result = {

        "direction": side,

        "scalp_quality_score":
            quality_score,

        "scalp_quality_minimum":
            quality_minimum,

        "scalp_quality_pass":
            quality_pass,

        "ema_compressed":
            ema_compressed,

        "compression_threshold_atr":
            compression_limit,

        "ema_compression_atr":
            compression_atr,

        "ema_separation_pct":
            ema_separation_pct,

        "extension_atr":
            extension_atr,

        "spike_ratio":
            spike_ratio,

        "extreme_extension":
            extreme_extension,

        "extreme_spike":
            extreme_spike,

        "late_impulse":
            late_impulse,

        "scalp_quality_details": {

            "price_action_score":
                price_action_score,

            "persistence_score":
                round(persistence_score, 2),

            "ema_location_score":
                location_score,

            "ema_quality_score":
                ema_score,

            "volatility_score":
                volatility_score,

            "extreme_extension":
                extreme_extension,

            "extreme_spike":
                extreme_spike,

            "late_impulse":
                late_impulse,
        },
    }

    result.update(
        persistence
    )

    return result


# ============================================================
# END COMPLETE UNIT 6 V10 - PART 1
#
# ALL FUNCTIONS ABOVE ARE COMPLETE.
#
# PART 2 STARTS AT ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 6 V10 - PART 2
#
# INDEPENDENT STRATEGY-SPECIFIC FEE COVERAGE
# EXISTING RENDER SWITCH PRESERVED
# ZERO INDENTATION
# ============================================================


# ============================================================
# 6.4 FEE COVERAGE RENDER CONTROL
#
# TRUE  = ENFORCE FEE COVERAGE FOR NEW SIGNALS
# FALSE = BYPASS FEE COVERAGE ADMISSION
#
# DOES NOT CONTROL EXISTING POSITION MANAGEMENT.
# ============================================================

def unit_6_fee_coverage_enabled(config=None):

    raw = os.getenv(
        "SIGNAL_FEE_COVERAGE_ENABLED"
    )

    if raw is not None:

        value = raw.strip().lower()

        if value in (
            "true",
            "1",
            "yes",
            "on"
        ):

            return True

        if value in (
            "false",
            "0",
            "no",
            "off"
        ):

            return False

    if isinstance(config, dict):

        controls = config.get(
            "controls",
            {}
        )

        strategy = config.get(
            "strategy",
            {}
        )

        for section in (
            controls,
            strategy
        ):

            for key in (

                "SIGNAL_FEE_COVERAGE_ENABLED",

                "signal_fee_coverage_enabled"

            ):

                value = section.get(key)

                if isinstance(value, bool):

                    return value

    return True


# ============================================================
# 6.5 INDEPENDENT TRANSACTION COST ESTIMATION
#
# PERCENTAGE UNITS:
#
# 0.08 = 0.08 PERCENT
# 0.16 = 0.16 PERCENT
#
# NO EXCHANGE CREDENTIALS REQUIRED.
# NO ACCOUNT BALANCE REQUIRED.
# NO LEVERAGE MODIFICATION.
# ============================================================

def unit_6_transaction_cost(
    settings=None,
    candidate=None
):

    if settings is None:

        settings = {}

    if candidate is None:

        candidate = {}

    taker_fee = unit_6_number(

        settings.get(

            "estimated_taker_fee_percent",

            candidate.get(

                "estimated_taker_fee_pct",

                0.08
            )
        ),

        "ESTIMATED TAKER FEE"
    )

    slippage = unit_6_number(

        settings.get(

            "estimated_slippage_percent",

            candidate.get(

                "estimated_slippage_pct",

                0.0
            )
        ),

        "ESTIMATED SLIPPAGE"
    )

    multiplier = unit_6_number(

        settings.get(

            "minimum_fee_coverage_multiplier",

            candidate.get(

                "scalp_minimum_fee_coverage",

                2.0
            )
        ),

        "FEE COVERAGE MULTIPLIER"
    )

    include_entry = settings.get(

        "include_entry_fee",

        True

    ) is True

    include_exit = settings.get(

        "include_exit_fee",

        True

    ) is True

    if min(taker_fee, slippage) < 0:

        raise ValueError(
            "UNIT 6 INVALID TRANSACTION COST"
        )

    if multiplier < 1:

        raise ValueError(
            "UNIT 6 INVALID FEE MULTIPLIER"
        )

    entry_fee = (

        taker_fee

        if include_entry

        else 0.0
    )

    exit_fee = (

        taker_fee

        if include_exit

        else 0.0
    )

    round_trip_fee = (

        entry_fee

        + exit_fee

        + slippage
    )

    required_move = (

        round_trip_fee

        * multiplier
    )

    # --------------------------------------------------------
    # COST ESTIMATE COMPLETENESS
    #
    # THIS IS NOT EXCHANGE FEE VERIFICATION.
    # NO AUTHENTICATED EXCHANGE REQUEST IS REQUIRED.
    # --------------------------------------------------------

    estimate_complete = bool(

        include_entry

        and include_exit

        and taker_fee > 0

        and round_trip_fee > 0
    )

    return {

        "estimated_taker_fee_pct":
            taker_fee,

        "estimated_entry_fee_pct":
            entry_fee,

        "estimated_exit_fee_pct":
            exit_fee,

        "estimated_slippage_pct":
            slippage,

        "estimated_round_trip_fee_pct":
            round_trip_fee,

        "fee_coverage_multiplier":
            multiplier,

        "required_move_pct":
            required_move,

        "fee_estimate_complete":
            estimate_complete,

        "fee_estimate_verified":
            estimate_complete,

        "fee_estimate_source":
            "CONFIGURED_TRANSACTION_COST",
    }


# ============================================================
# 6.6 INDEPENDENT PROJECTED PRICE MOVEMENT
#
# ORIGINAL STRATEGY-SPECIFIC FORMULAS PRESERVED.
#
# BREAKOUT  = MEASURED RANGE
# STRUCTURE = SUPPORT / RESISTANCE
# SCALP     = MINIMUM OF 5M MOVEMENT AND ATR %
#
# NO STRATEGY RECLASSIFICATION.
# NO VERSION MATCHING.
# ============================================================

def unit_6_projected_movement(
    mode,
    side,
    analysis
):

    mode = str(mode).upper()

    side = str(side).upper()

    price = unit_6_number(

        analysis["latest_close"],

        "REFERENCE PRICE"
    )

    if price <= 0:

        raise ValueError(
            "UNIT 6 INVALID REFERENCE PRICE"
        )

    result = {

        "mode": mode,

        "direction": side,

        "reference_price": price,

        "target_price": None,

        "target_distance": 0.0,

        "projected_move_pct": 0.0,

        "fee_coverage_method":
            "NOT_APPLICABLE",

        "projection_available": False,

        "projection_reason":
            "NO_APPLICABLE_STRATEGY",
    }

    if side not in (

        "LONG",

        "SHORT"
    ):

        result["projection_reason"] = (
            "NO_VALID_DIRECTION"
        )

        return result

    # ========================================================
    # BREAKOUT AND STRUCTURE MARKET RANGE
    # ========================================================

    if mode in (

        "BREAKOUT",

        "STRUCTURE"
    ):

        support = unit_6_number(

            analysis["support20"],

            "SUPPORT"
        )

        resistance = unit_6_number(

            analysis["resistance20"],

            "RESISTANCE"
        )

        result.update({

            "support": support,

            "resistance": resistance,
        })

        if not (

            support > 0

            and resistance > support
        ):

            result["projection_reason"] = (
                "INVALID_MARKET_RANGE"
            )

            return result

        measured_range = (

            resistance

            - support
        )

        result["measured_range"] = (
            measured_range
        )

        # ====================================================
        # STRUCTURE: SUPPORT / RESISTANCE TARGET
        # ====================================================

        if mode == "STRUCTURE":

            target = (

                resistance

                if side == "LONG"

                else support
            )

            method = (
                "STRUCTURE_SUPPORT_RESISTANCE"
            )

        # ====================================================
        # BREAKOUT: MEASURED RANGE TARGET
        # ====================================================

        else:

            target = (

                resistance + measured_range

                if side == "LONG"

                else support - measured_range
            )

            method = (
                "BREAKOUT_MEASURED_RANGE"
            )

        distance = (

            target - price

            if side == "LONG"

            else price - target
        )

        distance = max(

            0.0,

            distance
        )

        projected_move = (

            distance

            / price

            * 100.0
        )

        result.update({

            "target_price":
                target,

            "target_distance":
                distance,

            "projected_move_pct":
                projected_move,

            "fee_coverage_method":
                method,

            "projection_available":
                True,

            "projection_reason":
                "PROJECTED",
        })

        return result

    # ========================================================
    # SCALP: SHORT-TERM OBSERVED MOVEMENT
    #
    # ORIGINAL FORMULA:
    #
    # MIN(ABSOLUTE 5M MOVEMENT, ATR PERCENTAGE)
    # ========================================================

    if mode == "SCALP":

        move_5m = unit_6_number(

            analysis["move_5m_pct"],

            "SCALP 5M MOVEMENT"
        )

        atr = unit_6_number(

            analysis["atr14"],

            "SCALP ATR"
        )

        if atr <= 0:

            raise ValueError(
                "UNIT 6 INVALID ATR"
            )

        atr_pct = (

            atr

            / price

            * 100.0
        )

        projected_move = min(

            abs(move_5m),

            atr_pct
        )

        projected_distance = (

            price

            * projected_move

            / 100.0
        )

        target = (

            price + projected_distance

            if side == "LONG"

            else price - projected_distance
        )

        result.update({

            "target_price":
                target,

            "target_distance":
                projected_distance,

            "projected_move_pct":
                projected_move,

            "observed_5m_move_pct":
                abs(move_5m),

            "atr_percent":
                atr_pct,

            "fee_coverage_method":
                "SCALP_5M_ATR",

            "projection_available":
                True,

            "projection_reason":
                "PROJECTED",
        })

    return result


# ============================================================
# 6.7 INDEPENDENT FEE COVERAGE ASSESSMENT
#
# DISABLED SWITCH MUST BYPASS FEE ADMISSION.
#
# DIAGNOSTIC FEE COVERAGE RESULT AND EFFECTIVE
# ADMISSION RESULT ARE KEPT SEPARATE.
#
# NO ADDITIONAL ORDER AUTHORIZATION.
# ============================================================

def unit_6_fee_coverage(
    mode,
    side,
    analysis,
    settings=None,
    candidate=None,
    config=None,
    enabled=None
):

    if enabled is None:

        enabled = unit_6_fee_coverage_enabled(
            config
        )

    if not isinstance(enabled, bool):

        raise ValueError(
            "UNIT 6 INVALID FEE COVERAGE SWITCH"
        )

    mode = str(mode).upper()

    side = str(side).upper()

    # --------------------------------------------------------
    # DEFAULT DIAGNOSTIC RESULT
    # --------------------------------------------------------

    result = {

        "signal_fee_coverage_enabled":
            enabled,

        "fee_coverage_enforced":
            enabled,

        "fee_coverage_pass":
            None,

        "fee_admission_pass":
            not enabled,

        "fee_coverage_bypassed":
            not enabled,

        "fee_coverage_method":
            "NOT_APPLICABLE",

        "fee_coverage_reason":
            "NOT_ASSESSED",

        "fee_estimate_complete":
            False,

        "fee_estimate_verified":
            False,

        "estimated_round_trip_fee_pct":
            None,

        "required_move_pct":
            None,

        "projected_move_pct":
            None,

        "target_price":
            None,

        "estimated_net_move_pct":
            None,

        "fee_coverage_ratio":
            None,
    }

    # ========================================================
    # CALCULATE COST AND PROJECTED MOVEMENT
    #
    # IF DISABLED, MISSING FEE DIAGNOSTICS MUST NOT
    # BECOME AN INDIRECT ADMISSION BLOCKER.
    # ========================================================

    try:

        costs = unit_6_transaction_cost(

            settings=settings,

            candidate=candidate
        )

        projection = unit_6_projected_movement(

            mode=mode,

            side=side,

            analysis=analysis
        )

    except (

        ValueError,

        TypeError,

        KeyError,

        ArithmeticError

    ) as exc:

        result["fee_coverage_error"] = (

            f"{type(exc).__name__}: {exc}"
        )

        result["fee_coverage_reason"] = (

            "FEE_ASSESSMENT_UNAVAILABLE"

            if enabled

            else "FEE_COVERAGE_BYPASSED"
        )

        return result

    # ========================================================
    # COST AND MOVEMENT COMPARISON
    # ========================================================

    estimated_fee = costs[
        "estimated_round_trip_fee_pct"
    ]

    required_move = costs[
        "required_move_pct"
    ]

    projected_move = projection[
        "projected_move_pct"
    ]

    estimate_complete = costs[
        "fee_estimate_complete"
    ]

    projection_available = projection[
        "projection_available"
    ]

    coverage_pass = bool(

        estimate_complete

        and projection_available

        and projected_move >= required_move
    )

    # --------------------------------------------------------
    # EFFECTIVE ADMISSION
    #
    # WHEN DISABLED:
    # FEE COVERAGE CAN NEVER REJECT THE SIGNAL.
    # --------------------------------------------------------

    admission_pass = (

        coverage_pass

        if enabled

        else True
    )

    estimated_net_move = (

        projected_move

        - estimated_fee
    )

    coverage_ratio = (

        projected_move / estimated_fee

        if estimated_fee > 0

        else None
    )

    # ========================================================
    # DIAGNOSTIC REASON
    # ========================================================

    if not enabled:

        reason = (
            "FEE_COVERAGE_BYPASSED"
        )

    elif not estimate_complete:

        reason = (
            "FEE_ESTIMATE_INCOMPLETE"
        )

    elif not projection_available:

        reason = (
            "MOVEMENT_PROJECTION_UNAVAILABLE"
        )

    elif coverage_pass:

        reason = (
            "FEE_COVERAGE_PASSED"
        )

    else:

        reason = (
            "INSUFFICIENT_PROJECTED_MOVEMENT"
        )

    # ========================================================
    # PUBLISH RESULT
    # ========================================================

    result.update(costs)

    result.update(projection)

    result.update({

        "signal_fee_coverage_enabled":
            enabled,

        "fee_coverage_enforced":
            enabled,

        "fee_coverage_pass":
            coverage_pass,

        "fee_admission_pass":
            admission_pass,

        "fee_coverage_bypassed":
            not enabled,

        "fee_coverage_reason":
            reason,

        "estimated_net_move_pct":
            estimated_net_move,

        "fee_coverage_ratio":
            coverage_ratio,
    })

    return result


# ============================================================
# 6.8 OPTIONAL FEE COVERAGE DIAGNOSTICS
#
# REPORTING DOES NOT CONTROL ADMISSION.
# NO MANDATORY REPORTING CALL.
# ============================================================

def unit_6_fee_report(result):

    log(

        "UNIT 6 FEE COVERAGE"

        f" | ENABLED = "

        f"{result['signal_fee_coverage_enabled']}"

        f" | METHOD = "

        f"{result['fee_coverage_method']}"

        f" | PROJECTED MOVE % = "

        f"{result['projected_move_pct']}"

        f" | REQUIRED MOVE % = "

        f"{result['required_move_pct']}"

        f" | COVERAGE PASS = "

        f"{result['fee_coverage_pass']}"

        f" | ADMISSION PASS = "

        f"{result['fee_admission_pass']}"

        f" | REASON = "

        f"{result['fee_coverage_reason']}"
    )


# ============================================================
# END COMPLETE UNIT 6 V10 - PART 2
#
# ALL FUNCTIONS ABOVE ARE COMPLETE.
#
# NO STARTUP EXECUTION.
# NO GLOBAL SNAPSHOT REQUIREMENT.
# NO EXCHANGE AUTHORIZATION REQUIREMENT.
#
# PART 3 STARTS AT ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 6 V10 - PART 3
#
# FINAL SIGNAL ADMISSION
# INDEPENDENT STRATEGY CONFIRMATION
# UNIT 7 POSITION SIZING INPUTS
#
# ZERO INDENTATION
# ============================================================


# ============================================================
# 6.9 INDEPENDENT STRATEGY CONFIRMATION
#
# DEFAULT: THREE CONSECUTIVE QUALIFYING SCANS.
#
# SEPARATE FROM SCALP MOMENTUM PERSISTENCE.
#
# NO DATABASE REQUIREMENT.
# NO GLOBAL CONFIRMATION STATE.
# NO STARTUP VALIDATION.
#
# THE CONTINUOUS SCAN RETAINS THE RETURNED STATE.
# ============================================================

def unit_6_strategy_confirmation(
    symbol,
    mode,
    direction,
    qualified,
    previous_state=None,
    required=3,
    expiry_seconds=120,
    scan_id=None
):

    symbol = str(symbol).upper()

    mode = str(mode).upper()

    direction = str(direction).upper()

    required_number = unit_6_number(
        required,
        "CONFIRMATION REQUIREMENT"
    )

    if (
        required_number < 1
        or not required_number.is_integer()
    ):

        raise ValueError(
            "UNIT 6 INVALID CONFIRMATION REQUIREMENT"
        )

    required = int(required_number)

    expiry_seconds = unit_6_number(
        expiry_seconds,
        "SIGNAL EXPIRY"
    )

    if expiry_seconds <= 0:

        raise ValueError(
            "UNIT 6 INVALID SIGNAL EXPIRY"
        )

    now = time.time()

    if previous_state is None:

        previous_state = {}

    if scan_id is None:

        scan_id = uuid.uuid4().hex

    scan_id = str(scan_id)

    valid_candidate = bool(

        qualified

        and mode in (
            "BREAKOUT",
            "STRUCTURE",
            "SCALP"
        )

        and direction in (
            "LONG",
            "SHORT"
        )
    )

    # ========================================================
    # RESET CONFIRMATION WHEN SIGNAL IS NOT QUALIFIED
    # ========================================================

    if not valid_candidate:

        return {

            "symbol": symbol,

            "mode": "NONE",

            "direction": "NONE",

            "confirmations": 0,

            "confirmations_required": required,

            "confirmation_pass": False,

            "first_confirmation_at": None,

            "last_confirmation_at": None,

            "last_scan_id": scan_id,

            "signal_age_seconds": 0.0,

            "confirmation_reason":
                "NO_QUALIFIED_SIGNAL",
        }

    # ========================================================
    # IDENTIFY CONTINUATION OF THE SAME SIGNAL
    # ========================================================

    same_candidate = bool(

        previous_state.get("symbol") == symbol

        and previous_state.get("mode") == mode

        and previous_state.get("direction")
        == direction
    )

    previous_first = previous_state.get(
        "first_confirmation_at"
    )

    previous_last = previous_state.get(
        "last_confirmation_at"
    )

    previous_count = previous_state.get(
        "confirmations",
        0
    )

    within_expiry = False

    if (

        same_candidate

        and previous_first is not None

        and previous_last is not None

    ):

        within_expiry = bool(

            0 <= now - float(previous_first)
            <= expiry_seconds

            and 0 <= now - float(previous_last)
            <= expiry_seconds
        )

    # ========================================================
    # CONTINUE EXISTING CONFIRMATION SEQUENCE
    # ========================================================

    if same_candidate and within_expiry:

        first_confirmation = float(
            previous_first
        )

        duplicate_scan = (

            previous_state.get("last_scan_id")
            == scan_id
        )

        if duplicate_scan:

            confirmations = int(
                previous_count
            )

            last_confirmation = float(
                previous_last
            )

        else:

            confirmations = min(

                required,

                int(previous_count) + 1
            )

            last_confirmation = now

    # ========================================================
    # START NEW CONFIRMATION SEQUENCE
    # ========================================================

    else:

        first_confirmation = now

        last_confirmation = now

        confirmations = 1

    confirmation_pass = (

        confirmations >= required
    )

    signal_age = max(

        0.0,

        now - first_confirmation
    )

    return {

        "symbol": symbol,

        "mode": mode,

        "direction": direction,

        "confirmations": confirmations,

        "confirmations_required": required,

        "confirmation_pass": confirmation_pass,

        "first_confirmation_at":
            first_confirmation,

        "last_confirmation_at":
            last_confirmation,

        "last_scan_id": scan_id,

        "signal_age_seconds":
            signal_age,

        "confirmation_reason": (

            "CONFIRMED"

            if confirmation_pass

            else "CONFIRMATION_IN_PROGRESS"
        ),
    }


# ============================================================
# 6.10 SCALP FINAL QUALITY ADMISSION
#
# INDEPENDENT OF BREAKOUT AND STRUCTURE.
#
# NO FEE COVERAGE DUPLICATION.
# NO EMA200 ALIGNMENT REQUIREMENT.
# NO EXCHANGE AUTHORIZATION REQUIREMENT.
# ============================================================

def unit_6_scalp_admission(
    analysis,
    candidate,
    settings=None
):

    if settings is None:

        settings = {}

    side = str(

        candidate.get(

            "scalp_direction_candidate",

            candidate.get(
                "candidate_direction",
                "NONE"
            )
        )

    ).upper()

    result = {

        "scalp_direction": side,

        "scalp_admission_pass": False,

        "scalp_admission_reason":
            "NO_SCALP_CANDIDATE",

        "scalp_quality_score": None,

        "scalp_quality_minimum": None,

        "scalp_quality_pass": False,

        "persistence_pass": False,

        "late_impulse": False,
    }

    # ========================================================
    # CONSUME UNIT 5 PRELIMINARY CLASSIFICATION
    # ========================================================

    if not candidate.get(
        "scalp_ready",
        False
    ):

        return result

    if side not in (
        "LONG",
        "SHORT"
    ):

        result["scalp_admission_reason"] = (
            "INVALID_SCALP_DIRECTION"
        )

        return result

    # ========================================================
    # INDEPENDENT QUALITY CALCULATION
    # ========================================================

    quality = unit_6_scalp_quality(

        analysis=analysis,

        side=side,

        settings=settings
    )

    result.update(
        quality
    )

    quality_pass = quality[
        "scalp_quality_pass"
    ]

    persistence_pass = quality[
        "persistence_pass"
    ]

    late_impulse = quality[
        "late_impulse"
    ]

    # ========================================================
    # FINAL SCALP QUALITY DECISION
    # ========================================================

    if not quality_pass:

        reason = (
            "SCALP_QUALITY_BELOW_MINIMUM"
        )

        admission = False

    elif not persistence_pass:

        reason = (
            "SCALP_MOMENTUM_PERSISTENCE_FAILED"
        )

        admission = False

    elif late_impulse:

        reason = (
            "SCALP_LATE_IMPULSE"
        )

        admission = False

    else:

        reason = (
            "SCALP_QUALITY_ACCEPTED"
        )

        admission = True

    result.update({

        "scalp_direction": side,

        "scalp_admission_pass":
            admission,

        "scalp_admission_reason":
            reason,
    })

    return result


# ============================================================
# 6.11 COMPLETE FINAL SIGNAL QUALIFICATION
#
# EXPLICIT INPUTS ONLY.
#
# NO GLOBAL CONFIGURATION.
# NO GLOBAL UNIT 4 OR UNIT 5 SNAPSHOT.
# NO LEGACY VERSION MATCHING.
# NO READ-ONLY PERMISSION CHECK.
#
# DOES NOT MANAGE EXISTING POSITIONS.
# ============================================================

def fresh_reconstruction_unit_6(
    config,
    analysis,
    candidate,
    confirmation_state=None,
    scan_id=None
):

    qualification = config.get(
        "qualification",
        {}
    )

    strategy = config.get(
        "strategy",
        {}
    )

    scalp_settings = qualification.get(
        "scalp",
        {}
    )

    common_settings = qualification.get(
        "common",
        {}
    )

    symbol = str(
        analysis["symbol"]
    ).upper()

    candidate_symbol = str(

        candidate.get(
            "symbol",
            symbol
        )

    ).upper()

    if candidate_symbol != symbol:

        raise ValueError(
            "UNIT 6 MARKET SYMBOL MISMATCH"
        )

    # ========================================================
    # MARKET INFORMATION
    # ========================================================

    mark_price = unit_6_number(

        analysis["live_mark_price"],

        "LIVE MARK PRICE"
    )

    latest_close = unit_6_number(

        analysis["latest_close"],

        "LATEST CLOSED PRICE"
    )

    atr14 = unit_6_number(

        analysis["atr14"],

        "DYNAMIC ATR"
    )

    if min(

        mark_price,

        latest_close,

        atr14

    ) <= 0:

        raise ValueError(
            "UNIT 6 INVALID MARKET INFORMATION"
        )

    # ========================================================
    # CONFIRMATION SETTINGS
    # ========================================================

    confirmations_required = strategy.get(

        "mode_confirmations_required",

        3
    )

    expiry_seconds = strategy.get(

        "signal_expiry_seconds",

        common_settings.get(

            "signal_expiry_seconds",

            120
        )
    )

    # ========================================================
    # FEE COVERAGE CONTROL
    # ========================================================

    fee_enabled = unit_6_fee_coverage_enabled(
        config
    )

    # ========================================================
    # INITIALIZE FINAL ADMISSION
    # ========================================================

    selected_mode = "NONE"

    selected_direction = "NONE"

    strategy_pass = False

    quality_pass = False

    reason = "NO_QUALIFIED_CANDIDATE"

    scalp_result = {

        "scalp_quality_score": None,

        "scalp_quality_minimum": None,

        "scalp_quality_pass": None,

        "scalp_admission_pass": None,

        "persistence_confirmations": None,

        "persistence_required": None,

        "persistence_pass": None,

        "late_impulse": None,
    }

    # ========================================================
    # CONSUME UNIT 5 ARBITRATION
    #
    # DO NOT REPEAT BREAKOUT OR STRUCTURE
    # QUALIFICATION CALCULATIONS.
    # ========================================================

    candidate_mode = str(

        candidate.get(
            "candidate_mode",
            "NONE"
        )

    ).upper()

    candidate_stage = str(

        candidate.get(
            "candidate_stage",
            "NONE"
        )

    ).upper()

    candidate_direction = str(

        candidate.get(
            "candidate_direction",
            "NONE"
        )

    ).upper()

    active_mode = str(

        candidate.get(
            "active_mode",
            "NONE"
        )

    ).upper()

    active_direction = str(

        candidate.get(
            "direction",
            "NONE"
        )

    ).upper()

    # ========================================================
    # BREAKOUT FINAL ADMISSION
    # ========================================================

    if (

        candidate.get("qualified", False)

        and active_mode == "BREAKOUT"

        and active_direction in (
            "LONG",
            "SHORT"
        )

    ):

        selected_mode = "BREAKOUT"

        selected_direction = active_direction

        strategy_pass = True

        quality_pass = True

        reason = "BREAKOUT_ACCEPTED"

    # ========================================================
    # STRUCTURE FINAL ADMISSION
    # ========================================================

    elif (

        candidate.get("qualified", False)

        and active_mode == "STRUCTURE"

        and active_direction in (
            "LONG",
            "SHORT"
        )

    ):

        selected_mode = "STRUCTURE"

        selected_direction = active_direction

        strategy_pass = True

        quality_pass = True

        reason = "STRUCTURE_ACCEPTED"

    # ========================================================
    # SCALP FINAL ADMISSION
    # ========================================================

    elif (

        candidate_mode == "SCALP"

        and candidate.get(
            "scalp_ready",
            False
        )

    ):

        selected_mode = "SCALP"

        selected_direction = candidate_direction

        strategy_pass = (

            selected_direction in (
                "LONG",
                "SHORT"
            )
        )

        scalp_result = unit_6_scalp_admission(

            analysis=analysis,

            candidate=candidate,

            settings=scalp_settings
        )

        selected_direction = scalp_result[
            "scalp_direction"
        ]

        quality_pass = scalp_result[
            "scalp_admission_pass"
        ]

        reason = scalp_result[
            "scalp_admission_reason"
        ]

    # ========================================================
    # DEVELOPING CANDIDATE
    #
    # PRESERVE AGREED STRATEGY PRIORITY.
    # DO NOT SUBMIT AN UNCONFIRMED NEW ENTRY.
    # ========================================================

    elif candidate_stage == "DEVELOPING":

        selected_mode = candidate_mode

        selected_direction = candidate_direction

        reason = (
            candidate_mode + "_DEVELOPING"
        )

    else:

        reason = candidate.get(

            "qualification_reason",

            "NO_QUALIFIED_CANDIDATE"
        )

    # ========================================================
    # STRATEGY-SPECIFIC FEE SETTINGS
    #
    # COMMON TRANSACTION COST DEFAULTS.
    # STRATEGY-SPECIFIC SETTINGS MAY OVERRIDE.
    # ========================================================

    fee_settings = dict(
        scalp_settings
    )

    if selected_mode in (

        "BREAKOUT",

        "STRUCTURE",

        "SCALP"

    ):

        selected_settings = qualification.get(

            selected_mode.lower(),

            {}
        )

        for key in (

            "estimated_taker_fee_percent",

            "estimated_slippage_percent",

            "minimum_fee_coverage_multiplier",

            "include_entry_fee",

            "include_exit_fee"

        ):

            if key in selected_settings:

                fee_settings[key] = (
                    selected_settings[key]
                )

    # ========================================================
    # FEE COVERAGE
    #
    # ONLY FEE_ADMISSION_PASS CONTROLS FEE ADMISSION.
    #
    # FEE_COVERAGE_PASS IS DIAGNOSTIC.
    # ========================================================

    fee_result = {

        "signal_fee_coverage_enabled":
            fee_enabled,

        "fee_coverage_enforced":
            fee_enabled,

        "fee_coverage_pass": None,

        "fee_admission_pass":
            not fee_enabled,

        "fee_coverage_bypassed":
            not fee_enabled,

        "fee_coverage_method":
            "NOT_APPLICABLE",

        "fee_coverage_reason":
            "NO_QUALIFIED_STRATEGY",

        "projected_move_pct": None,

        "required_move_pct": None,

        "estimated_round_trip_fee_pct": None,

        "estimated_net_move_pct": None,

        "target_price": None,
    }

    if strategy_pass and quality_pass:

        fee_result = unit_6_fee_coverage(

            mode=selected_mode,

            side=selected_direction,

            analysis=analysis,

            settings=fee_settings,

            candidate=candidate,

            config=config,

            enabled=fee_enabled
        )

        if not fee_result[
            "fee_admission_pass"
        ]:

            reason = fee_result[
                "fee_coverage_reason"
            ]

    fee_admission_pass = fee_result[
        "fee_admission_pass"
    ]

    # ========================================================
    # PRECONFIRMATION SIGNAL DECISION
    # ========================================================

    preconfirmation_pass = bool(

        strategy_pass

        and quality_pass

        and fee_admission_pass
    )

    # ========================================================
    # CONSECUTIVE STRATEGY CONFIRMATION
    # ========================================================

    confirmation = unit_6_strategy_confirmation(

        symbol=symbol,

        mode=selected_mode,

        direction=selected_direction,

        qualified=preconfirmation_pass,

        previous_state=confirmation_state,

        required=confirmations_required,

        expiry_seconds=expiry_seconds,

        scan_id=scan_id
    )

    confirmation_pass = confirmation[
        "confirmation_pass"
    ]

    # ========================================================
    # FINAL SIGNAL QUALIFICATION
    # ========================================================

    signal_qualified = bool(

        preconfirmation_pass

        and confirmation_pass
    )

    if preconfirmation_pass:

        if confirmation_pass:

            reason = (
                selected_mode + "_SIGNAL_QUALIFIED"
            )

        else:

            reason = (
                "MODE_CONFIRMATION_IN_PROGRESS"
            )

    # ========================================================
    # FINAL QUALIFIED MODE AND DIRECTION
    #
    # CANDIDATE INFORMATION REMAINS AVAILABLE
    # EVEN WHEN CONFIRMATION IS IN PROGRESS.
    # ========================================================

    final_mode = (

        selected_mode

        if signal_qualified

        else "NONE"
    )

    final_direction = (

        selected_direction

        if signal_qualified

        else "NONE"
    )

    # ========================================================
    # SIGNAL EXPIRATION INFORMATION
    #
    # NO ADDITIONAL EXPIRY RESTRICTION IS APPLIED
    # HERE BEYOND THE CONFIRMATION WINDOW.
    # ========================================================

    first_confirmation = confirmation.get(
        "first_confirmation_at"
    )

    signal_expires_at = None

    if first_confirmation is not None:

        signal_expires_at = (

            first_confirmation

            + float(expiry_seconds)
        )

    # ========================================================
    # UNIT 7 POSITION SIZING INPUTS
    #
    # NO LEVERAGE MODIFICATION.
    # NO ENTRY MARGIN ACCEPTANCE HERE.
    # NO CONTRACT SPECIFICATION VERIFICATION HERE.
    # ========================================================

    sizing_input = None

    if signal_qualified:

        sizing_input = {

            "symbol": symbol,

            "market_symbol": symbol,

            "direction": final_direction,

            "side": final_direction,

            "active_mode": final_mode,

            "mark_price": mark_price,

            "atr14": atr14,

            "dynamic_atr": atr14,

            "atr_percent": (

                atr14

                / mark_price

                * 100.0
            ),

            "signal_qualified": True,

            "signal_created_at":
                first_confirmation,

            "signal_expires_at":
                signal_expires_at,
        }

    # ========================================================
    # COMPLETE UNIT 6 RESULT
    # ========================================================

    result = {

        "symbol": symbol,

        "market_symbol": symbol,

        "qualified": signal_qualified,

        "signal_qualified": signal_qualified,

        "entry_signal_ready": signal_qualified,

        "active_mode": final_mode,

        "direction": final_direction,

        "side": final_direction,

        "candidate_mode": selected_mode,

        "candidate_direction": selected_direction,

        "candidate_stage": candidate_stage,

        "qualification_reason": reason,

        "signal_reason": reason,

        "strategy_pass": strategy_pass,

        "quality_pass": quality_pass,

        "preconfirmation_pass":
            preconfirmation_pass,

        "confirmation_pass":
            confirmation_pass,

        "mode_confirmations":
            confirmation["confirmations"],

        "mode_confirmations_required":
            confirmation["confirmations_required"],

        "confirmation_state":
            confirmation,

        "signal_age_seconds":
            confirmation["signal_age_seconds"],

        "signal_expiry_seconds":
            float(expiry_seconds),

        "signal_created_at":
            first_confirmation,

        "signal_expires_at":
            signal_expires_at,

        "live_mark_price":
            mark_price,

        "mark_price":
            mark_price,

        "latest_close":
            latest_close,

        "atr14":
            atr14,

        "dynamic_atr":
            atr14,

        "atr_percent": (

            atr14

            / mark_price

            * 100.0
        ),

        "exchange_time_ms":
            analysis.get("exchange_time_ms"),

        "signal_fee_coverage_enabled":
            fee_enabled,

        "fee_coverage_pass":
            fee_result["fee_coverage_pass"],

        "fee_admission_pass":
            fee_admission_pass,

        "fee_coverage_method":
            fee_result["fee_coverage_method"],

        "fee_coverage_reason":
            fee_result["fee_coverage_reason"],

        "projected_move_pct":
            fee_result["projected_move_pct"],

        "required_move_pct":
            fee_result["required_move_pct"],

        "estimated_round_trip_fee_pct":
            fee_result["estimated_round_trip_fee_pct"],

        "estimated_net_move_pct":
            fee_result["estimated_net_move_pct"],

        "projected_target_price":
            fee_result["target_price"],

        "scalp_quality_score":
            scalp_result.get("scalp_quality_score"),

        "scalp_quality_minimum":
            scalp_result.get("scalp_quality_minimum"),

        "scalp_quality_pass":
            scalp_result.get("scalp_quality_pass"),

        "scalp_persistence":
            scalp_result.get("persistence_confirmations"),

        "scalp_persistence_required":
            scalp_result.get("persistence_required"),

        "scalp_persistence_pass":
            scalp_result.get("persistence_pass"),

        "scalp_late_impulse":
            scalp_result.get("late_impulse"),

        "scalp_details":
            scalp_result,

        "fee_details":
            fee_result,

        "sizing_input":
            sizing_input,

        "qualification_source":
            "UNIT6_V10",
    }

    return result


# ============================================================
# 6.12 OPTIONAL CONSOLIDATED SIGNAL REPORTING
#
# NO REPORTING DEPENDENCY.
# NO TELEGRAM REQUIREMENT.
# NO EXECUTION PERMISSION ASSERTION.
# ============================================================

def unit_6_report(result):

    log(

        f"UNIT 6 {result['symbol']}"

        f" | CANDIDATE = "

        f"{result['candidate_mode']}"

        f" | DIRECTION = "

        f"{result['candidate_direction']}"

        f" | STRATEGY PASS = "

        f"{result['strategy_pass']}"

        f" | QUALITY PASS = "

        f"{result['quality_pass']}"

        f" | FEE ENABLED = "

        f"{result['signal_fee_coverage_enabled']}"

        f" | FEE ADMISSION = "

        f"{result['fee_admission_pass']}"

        f" | CONFIRMATION = "

        f"{result['mode_confirmations']}"

        f"/{result['mode_confirmations_required']}"

        f" | QUALIFIED = "

        f"{result['signal_qualified']}"

        f" | REASON = "

        f"{result['qualification_reason']}"
    )

    if result["candidate_mode"] == "SCALP":

        log(

            "UNIT 6 SCALP"

            f" | QUALITY = "

            f"{result['scalp_quality_score']}"

            f" | MINIMUM = "

            f"{result['scalp_quality_minimum']}"

            f" | PERSISTENCE = "

            f"{result['scalp_persistence']}"

            f"/{result['scalp_persistence_required']}"

            f" | LATE IMPULSE = "

            f"{result['scalp_late_impulse']}"
        )


# ============================================================
# END COMPLETE UNIT 6 V10
#
# ALL THREE PARTS COMPLETE.
#
# NO MANDATORY STARTUP EXECUTION.
# NO GLOBAL READINESS FLAG.
# NO GLOBAL SIGNAL SNAPSHOT.
# NO DETERMINISTIC STARTUP VALIDATION.
# NO EXCHANGE PERMISSION RESTRICTION.
#
# UNIT 7 FOLLOWS.
# ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 7 V11
#
# INDEPENDENT DYNAMIC POSITION SIZING
# PROGRESSIVE PROTECTION CALCULATIONS
#
# BASELINE: ORIGINAL 37278-LINE WORKING MODEL
#
# ZERO INDENTATION
# ============================================================


# ============================================================
# 7.1 DECIMAL NUMERIC FOUNDATION
#
# NO GLOBAL CONFIGURATION.
# NO EXCHANGE CREDENTIALS.
# NO UNIT READINESS REQUIREMENT.
# ============================================================

def unit_7_decimal(
    value,
    name,
    allow_zero=False
):

    if isinstance(value, bool):

        raise ValueError(
            "UNIT 7 INVALID BOOLEAN: " + name
        )

    try:

        number = Decimal(str(value))

    except (
        InvalidOperation,
        TypeError,
        ValueError
    ) as exc:

        raise ValueError(
            "UNIT 7 INVALID NUMBER: " + name
        ) from exc

    if not number.is_finite():

        raise ValueError(
            "UNIT 7 NONFINITE NUMBER: " + name
        )

    if number < 0:

        raise ValueError(
            "UNIT 7 NEGATIVE NUMBER: " + name
        )

    if number == 0 and not allow_zero:

        raise ValueError(
            "UNIT 7 ZERO NOT ALLOWED: " + name
        )

    return number


# ============================================================
# 7.2 INDEPENDENT QUANTITY ROUNDING
#
# USE ACTUAL EXCHANGE QUANTITY STEP.
#
# NO HARDCODED SYMBOL PRECISION.
# ============================================================

def unit_7_round_quantity(
    quantity,
    quantity_step,
    round_up=False
):

    quantity = unit_7_decimal(

        quantity,

        "QUANTITY",

        allow_zero=True
    )

    step = unit_7_decimal(

        quantity_step,

        "QUANTITY STEP"
    )

    rounding = (

        ROUND_UP

        if round_up

        else ROUND_DOWN
    )

    steps = (

        quantity / step

    ).to_integral_value(
        rounding=rounding
    )

    return steps * step


# ============================================================
# 7.3 INDEPENDENT PRICE ROUNDING
#
# USE ACTUAL EXCHANGE PRICE STEP.
# ============================================================

def unit_7_round_price(
    price,
    price_step,
    round_up=False
):

    price = unit_7_decimal(

        price,

        "PRICE"
    )

    step = unit_7_decimal(

        price_step,

        "PRICE STEP"
    )

    rounding = (

        ROUND_UP

        if round_up

        else ROUND_DOWN
    )

    steps = (

        price / step

    ).to_integral_value(
        rounding=rounding
    )

    return steps * step


# ============================================================
# 7.4 RENDER-CONTROLLED LEVERAGE SELECTION
#
# EXISTING RENDER VARIABLES:
#
# WEEX_DEMO_LONG_LEVERAGE
# WEEX_DEMO_SHORT_LEVERAGE
#
# NAMES RETAINED FOR CONFIGURATION COMPATIBILITY.
#
# APPLICABLE TO BOTH SELECTED ENVIRONMENTS.
# DOES NOT CHANGE EXCHANGE LEVERAGE.
# ============================================================

def unit_7_selected_leverage(
    direction,
    config=None
):

    direction = str(direction).upper()

    if direction == "LONG":

        variable = (
            "WEEX_DEMO_LONG_LEVERAGE"
        )

        config_key = "long_leverage"

    elif direction == "SHORT":

        variable = (
            "WEEX_DEMO_SHORT_LEVERAGE"
        )

        config_key = "short_leverage"

    else:

        raise ValueError(
            "UNIT 7 INVALID LEVERAGE DIRECTION"
        )

    exchange = {}

    if isinstance(config, dict):

        exchange = config.get(
            "exchange",
            {}
        )

    raw = exchange.get(
        config_key
    )

    source = "ACCEPTED_CONFIGURATION"

    if raw is None:

        raw = os.getenv(
            variable,
            "5"
        )

        source = variable

    leverage = unit_7_decimal(

        raw,

        "SELECTED LEVERAGE"
    )

    return {

        "direction": direction,

        "leverage": leverage,

        "leverage_source": source,

        "render_variable": variable,
    }


# ============================================================
# 7.5 MINIMUM EXCHANGE-COMPATIBLE QUANTITY
#
# SUPPORTS:
#
# QUANTITY STEP
# MINIMUM QUANTITY
# MINIMUM NOTIONAL
# CONTRACT MULTIPLIER
#
# OPTIONAL SYMMETRICAL QUANTITY REQUIREMENT.
#
# LINEAR USDT-MARGINED CONTRACT CALCULATION.
# ============================================================

def unit_7_minimum_quantity(
    mark_price,
    quantity_step,
    minimum_quantity,
    contract_multiplier,
    minimum_notional=0,
    symmetrical=False
):

    price = unit_7_decimal(

        mark_price,

        "MARK PRICE"
    )

    step = unit_7_decimal(

        quantity_step,

        "QUANTITY STEP"
    )

    minimum = unit_7_decimal(

        minimum_quantity,

        "MINIMUM QUANTITY"
    )

    multiplier = unit_7_decimal(

        contract_multiplier,

        "CONTRACT MULTIPLIER"
    )

    notional_minimum = unit_7_decimal(

        minimum_notional,

        "MINIMUM NOTIONAL",

        allow_zero=True
    )

    # --------------------------------------------------------
    # MINIMUM QUANTITY FROM MINIMUM NOTIONAL
    # --------------------------------------------------------

    notional_quantity = (

        notional_minimum

        / (price * multiplier)
    )

    executable_minimum = (

        unit_7_round_quantity(

            max(

                minimum,

                notional_quantity
            ),

            step,

            round_up=True
        )
    )

    # --------------------------------------------------------
    # SYMMETRICAL QUANTITY
    #
    # EACH HALF MUST BE EXCHANGE-COMPATIBLE.
    #
    # EXAMPLE:
    #
    # STEP 1   -> SYMMETRICAL STEP 2
    # STEP 0.1 -> SYMMETRICAL STEP 0.2
    # STEP 0.5 -> SYMMETRICAL STEP 1
    # --------------------------------------------------------

    if symmetrical:

        executable_minimum *= Decimal("2")

    return executable_minimum


# ============================================================
# 7.6 MINIMUM EXECUTABLE ENTRY MARGIN
#
# NO AUTOMATIC INCREASE OF USER ENTRY MARGIN.
#
# RETURNS CALCULATED MINIMUM FOR THE
# EXISTING ACCEPTANCE / REJECTION SYSTEM.
# ============================================================

def unit_7_minimum_entry_margin(
    mark_price,
    leverage,
    quantity_step,
    minimum_quantity,
    contract_multiplier,
    minimum_notional=0,
    symmetrical=False
):

    price = unit_7_decimal(

        mark_price,

        "MARK PRICE"
    )

    leverage = unit_7_decimal(

        leverage,

        "LEVERAGE"
    )

    multiplier = unit_7_decimal(

        contract_multiplier,

        "CONTRACT MULTIPLIER"
    )

    executable_minimum = (

        unit_7_minimum_quantity(

            mark_price=price,

            quantity_step=quantity_step,

            minimum_quantity=minimum_quantity,

            contract_multiplier=multiplier,

            minimum_notional=minimum_notional,

            symmetrical=symmetrical
        )
    )

    minimum_position_notional = (

        executable_minimum

        * multiplier

        * price
    )

    minimum_margin = (

        minimum_position_notional

        / leverage
    )

    return {

        "minimum_executable_quantity":
            executable_minimum,

        "minimum_position_notional":
            minimum_position_notional,

        "minimum_entry_margin_usdt":
            minimum_margin,

        "mark_price":
            price,

        "leverage":
            leverage,

        "contract_multiplier":
            multiplier,

        "symmetrical":
            symmetrical,
    }


# ============================================================
# 7.7 INDEPENDENT POSITION QUANTITY CALCULATION
#
# FORMULA:
#
# POSITION NOTIONAL = MARGIN * LEVERAGE
#
# QUANTITY =
# POSITION NOTIONAL /
# (MARK PRICE * CONTRACT MULTIPLIER)
#
# DOES NOT SUBMIT ORDERS.
# DOES NOT CHANGE LEVERAGE.
# DOES NOT INCREASE REQUESTED MARGIN.
# ============================================================

def unit_7_calculate_quantity(
    margin_usdt,
    leverage,
    mark_price,
    quantity_step,
    minimum_quantity,
    contract_multiplier,
    minimum_notional=0,
    symmetrical=False
):

    margin = unit_7_decimal(

        margin_usdt,

        "POSITION MARGIN",

        allow_zero=True
    )

    leverage = unit_7_decimal(

        leverage,

        "LEVERAGE"
    )

    price = unit_7_decimal(

        mark_price,

        "MARK PRICE"
    )

    step = unit_7_decimal(

        quantity_step,

        "QUANTITY STEP"
    )

    multiplier = unit_7_decimal(

        contract_multiplier,

        "CONTRACT MULTIPLIER"
    )

    # ========================================================
    # MINIMUM EXECUTABLE MARGIN
    # ========================================================

    minimum = unit_7_minimum_entry_margin(

        mark_price=price,

        leverage=leverage,

        quantity_step=step,

        minimum_quantity=minimum_quantity,

        contract_multiplier=multiplier,

        minimum_notional=minimum_notional,

        symmetrical=symmetrical
    )

    executable_minimum = minimum[
        "minimum_executable_quantity"
    ]

    minimum_margin = minimum[
        "minimum_entry_margin_usdt"
    ]

    # ========================================================
    # RAW POSITION QUANTITY
    # ========================================================

    requested_notional = (

        margin * leverage
    )

    raw_quantity = (

        requested_notional

        / (price * multiplier)
    )

    effective_step = (

        step * Decimal("2")

        if symmetrical

        else step
    )

    executable_quantity = (

        unit_7_round_quantity(

            raw_quantity,

            effective_step
        )
    )

    actual_notional = (

        executable_quantity

        * price

        * multiplier
    )

    actual_margin = (

        actual_notional

        / leverage
    )

    unused_margin = max(

        Decimal("0"),

        margin - actual_margin
    )

    quantity_eligible = bool(

        executable_quantity
        >= executable_minimum

        and executable_quantity > 0

        and actual_margin <= margin
    )

    if quantity_eligible:

        reason = "QUANTITY_CALCULATED"

    else:

        reason = "BELOW_EXECUTABLE_MINIMUM"

    # ========================================================
    # RESULT
    #
    # NO AUTOMATIC MARGIN INCREASE.
    # NO AUTOMATIC QUANTITY INCREASE.
    # ========================================================

    return {

        "requested_margin_usdt":
            margin,

        "requested_position_notional":
            requested_notional,

        "raw_quantity":
            raw_quantity,

        "quantity":
            executable_quantity,

        "proposed_quantity":
            executable_quantity,

        "quantity_eligible":
            quantity_eligible,

        "quantity_calculated":
            True,

        "minimum_executable_quantity":
            executable_minimum,

        "minimum_entry_margin_usdt":
            minimum_margin,

        "actual_position_notional":
            actual_notional,

        "actual_margin_usdt":
            actual_margin,

        "unused_margin_usdt":
            unused_margin,

        "quantity_step":
            step,

        "effective_quantity_step":
            effective_step,

        "contract_multiplier":
            multiplier,

        "mark_price":
            price,

        "leverage":
            leverage,

        "symmetrical":
            symmetrical,

        "reason":
            reason,
    }


# ============================================================
# 7.8 INDEPENDENT SYMMETRICAL HEDGE QUANTITIES
#
# BASED ON ACTUAL CONFIRMED POSITION QUANTITY.
#
# NOT BASED ON REQUESTED ENTRY QUANTITY.
#
# H1 = FIRST HALF
# H2 = REMAINING HALF
#
# R1 = FIRST RECOVERY HALF
# R2 = REMAINING RECOVERY HALF
#
# EXACT SYMMETRY WHEN SUPPORTED BY EXCHANGE.
# ============================================================

def unit_7_symmetrical_quantities(
    position_quantity,
    quantity_step,
    minimum_quantity
):

    total = unit_7_decimal(

        position_quantity,

        "CONFIRMED POSITION QUANTITY",

        allow_zero=True
    )

    step = unit_7_decimal(

        quantity_step,

        "QUANTITY STEP"
    )

    minimum = unit_7_decimal(

        minimum_quantity,

        "MINIMUM QUANTITY"
    )

    if total % step != 0:

        raise ValueError(

            "UNIT 7 POSITION QUANTITY "

            "NOT ALIGNED WITH EXCHANGE STEP"
        )

    executable_minimum = (

        unit_7_round_quantity(

            minimum,

            step,

            round_up=True
        )
    )

    exact_half = (

        total / Decimal("2")
    )

    first_half = (

        unit_7_round_quantity(

            exact_half,

            step
        )
    )

    second_half = (

        total - first_half
    )

    # --------------------------------------------------------
    # EXISTING ODD-SIZED POSITION
    #
    # PRESERVE THE COMPLETE POSITION QUANTITY.
    #
    # EXAMPLE:
    #
    # TOTAL 13, STEP 1
    # FIRST HALF 6
    # SECOND HALF 7
    #
    # NO QUANTITY IS LOST.
    # --------------------------------------------------------

    split_executable = bool(

        first_half >= executable_minimum

        and second_half >= executable_minimum
    )

    exact_symmetry = bool(

        split_executable

        and first_half == second_half
    )

    # --------------------------------------------------------
    # SMALL EXISTING POSITION
    #
    # IF TWO EXECUTABLE HALVES ARE IMPOSSIBLE,
    # RETAIN FULL QUANTITY FOR A SINGLE-STAGE
    # CONVERSION WHEN REQUIRED.
    #
    # DO NOT GENERATE AN INVALID PARTIAL ORDER.
    # --------------------------------------------------------

    if not split_executable:

        first_half = Decimal("0")

        second_half = total

    full_quantity_executable = bool(

        total >= executable_minimum
    )

    return {

        "original_quantity":
            total,

        "quantity_step":
            step,

        "symmetrical_step":
            step * Decimal("2"),

        "minimum_quantity":
            executable_minimum,

        "exact_half":
            exact_half,

        "h1_quantity":
            first_half,

        "h2_quantity":
            second_half,

        "r1_quantity":
            first_half,

        "r2_quantity":
            second_half,

        "combined_h1_h2_quantity":
            total,

        "combined_r1_r2_quantity":
            total,

        "exact_symmetry":
            exact_symmetry,

        "split_executable":
            split_executable,

        "full_quantity_executable":
            full_quantity_executable,

        "single_stage_required":
            not split_executable,

        "unallocated_quantity":

            total

            - first_half

            - second_half,
    }


# ============================================================
# END COMPLETE UNIT 7 V11 - PART 1
#
# ALL FUNCTIONS ABOVE ARE COMPLETE.
#
# NO MANDATORY STARTUP EXECUTION.
# NO GLOBAL CONFIGURATION REQUIREMENT.
# NO EXCHANGE AUTHORIZATION REQUIREMENT.
#
# PART 2 STARTS AT ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 7 V11 - PART 2
#
# INDEPENDENT DYNAMIC ATR PROTECTION
# ADJUSTABLE HEDGE AND RECOVERY THRESHOLDS
# PROGRESSIVE BACKUP CALCULATIONS
#
# ZERO INDENTATION
# ============================================================


# ============================================================
# 7.9 ADJUSTABLE HEDGE ATR THRESHOLDS
#
# EXISTING RENDER VARIABLE:
#
# HEDGE_ATR_THRESHOLDS
#
# DEFAULT:
#
# 1,2,-1,-2
#
# H1 = ADVERSE ATR INDEX 1
# H2 = ADVERSE ATR INDEX 2
# R1 = RECOVERY ATR INDEX -1
# R2 = RECOVERY ATR INDEX -2
#
# NEGATIVE RECOVERY VALUES REPRESENT MOVEMENT
# IN THE OPPOSITE DIRECTION TO ADVERSE MOVEMENT.
#
# INTERNAL DISTANCE CALCULATIONS USE POSITIVE
# MAGNITUDES.
# ============================================================

def unit_7_parse_hedge_thresholds(raw):

    if isinstance(raw, str):

        values = [

            item.strip()

            for item in raw.split(",")
        ]

    elif isinstance(raw, (list, tuple)):

        values = list(raw)

    else:

        raise ValueError(
            "UNIT 7 INVALID HEDGE THRESHOLDS"
        )

    if len(values) != 4:

        raise ValueError(

            "UNIT 7 EXPECTED FOUR "

            "HEDGE ATR THRESHOLDS"
        )

    try:

        h1, h2, r1, r2 = [

            Decimal(str(value))

            for value in values
        ]

    except (

        InvalidOperation,

        ValueError,

        TypeError

    ) as exc:

        raise ValueError(

            "UNIT 7 INVALID HEDGE ATR VALUES"

        ) from exc

    if not all(

        value.is_finite()

        for value in (h1, h2, r1, r2)
    ):

        raise ValueError(
            "UNIT 7 NONFINITE HEDGE THRESHOLDS"
        )

    if not (

        Decimal("0") < h1 < h2

        and r2 < r1 < Decimal("0")
    ):

        raise ValueError(

            "UNIT 7 EXPECTED "

            "0 < H1 < H2 AND R2 < R1 < 0"
        )

    return {

        "h1_atr": h1,

        "h2_atr": h2,

        "r1_atr": r1,

        "r2_atr": r2,

        "h1_multiplier": h1,

        "h2_multiplier": h2,

        "r1_multiplier": abs(r1),

        "r2_multiplier": abs(r2),

        "render_value": ",".join(

            format(value, "f")

            for value in (h1, h2, r1, r2)
        ),
    }


# ============================================================
# 7.10 HEDGE THRESHOLD ACCEPTANCE CALCULATION
#
# RECEIVE REQUESTED VALUES.
# CHECK NUMERIC VALIDITY.
# ACCEPT OR REJECT.
#
# REJECTED REQUEST RETAINS PREVIOUS VALID VALUES.
#
# PERSISTENCE AND TELEGRAM NOTIFICATION
# REMAIN THE RESPONSIBILITY OF THE
# CONFIGURATION CONTROLLER.
# ============================================================

def unit_7_hedge_threshold_decision(
    requested=None,
    previous_accepted=None
):

    default_values = (
        "1,2,-1,-2"
    )

    if previous_accepted is None:

        previous_accepted = default_values

    previous = unit_7_parse_hedge_thresholds(

        previous_accepted
    )

    if requested is None:

        requested = os.getenv(

            "HEDGE_ATR_THRESHOLDS"
        )

    if requested is None:

        return {

            "accepted": True,

            "changed": False,

            "status": "UNCHANGED",

            "requested": None,

            "active": previous,

            "active_render_value":
                previous["render_value"],

            "reason":
                "PREVIOUS_CONFIGURATION_RETAINED",
        }

    try:

        proposed = unit_7_parse_hedge_thresholds(

            requested
        )

    except (

        ValueError,

        InvalidOperation,

        TypeError

    ) as exc:

        return {

            "accepted": False,

            "changed": False,

            "status": "REJECTED",

            "requested": str(requested),

            "active": previous,

            "active_render_value":
                previous["render_value"],

            "reason": str(exc),
        }

    changed = any(

        proposed[key] != previous[key]

        for key in (

            "h1_atr",

            "h2_atr",

            "r1_atr",

            "r2_atr"
        )
    )

    return {

        "accepted": True,

        "changed": changed,

        "status": (

            "ACCEPTED"

            if changed

            else "UNCHANGED"
        ),

        "requested": str(requested),

        "active": proposed,

        "active_render_value":
            proposed["render_value"],

        "reason":
            "VALID_HEDGE_ATR_CONFIGURATION",
    }


# ============================================================
# 7.11 INDEPENDENT ADVERSE PEAK TRACKING
#
# LONG:
# LOWEST ADVERSE PRICE OBSERVED.
#
# SHORT:
# HIGHEST ADVERSE PRICE OBSERVED.
#
# RECOVERY REFERENCE MUST NOT FOLLOW PRICE
# IN THE FAVOURABLE DIRECTION.
# ============================================================

def unit_7_update_adverse_peak(
    direction,
    original_entry,
    current_mark,
    previous_peak=None
):

    side = str(direction).upper()

    entry = unit_7_decimal(

        original_entry,

        "ORIGINAL ENTRY"
    )

    mark = unit_7_decimal(

        current_mark,

        "CURRENT MARK"
    )

    if previous_peak is None:

        previous_peak = entry

    peak = unit_7_decimal(

        previous_peak,

        "PREVIOUS ADVERSE PEAK"
    )

    if side == "LONG":

        updated_peak = min(

            entry,

            peak,

            mark
        )

    elif side == "SHORT":

        updated_peak = max(

            entry,

            peak,

            mark
        )

    else:

        raise ValueError(
            "UNIT 7 INVALID POSITION DIRECTION"
        )

    return updated_peak


# ============================================================
# 7.12 INDEPENDENT DYNAMIC ATR PRICE REFERENCES
#
# H1 AND H2:
# ORIGINAL CONFIRMED ENTRY PRICE.
#
# R1 AND R2:
# TRACKED ADVERSE PEAK PRICE.
#
# ATR:
# LATEST VALID DYNAMIC ATR.
#
# NO FIXED ATR FROM ENTRY TIME.
# NO FIXED STOP LOSS.
# ============================================================

def unit_7_hedge_price_references(
    direction,
    original_entry,
    adverse_peak,
    dynamic_atr,
    thresholds=None
):

    side = str(direction).upper()

    entry = unit_7_decimal(

        original_entry,

        "ORIGINAL ENTRY"
    )

    peak = unit_7_decimal(

        adverse_peak,

        "ADVERSE PEAK"
    )

    atr = unit_7_decimal(

        dynamic_atr,

        "DYNAMIC ATR"
    )

    if thresholds is None:

        thresholds = unit_7_parse_hedge_thresholds(

            "1,2,-1,-2"
        )

    elif not isinstance(thresholds, dict):

        thresholds = unit_7_parse_hedge_thresholds(

            thresholds
        )

    h1_multiplier = unit_7_decimal(

        thresholds["h1_multiplier"],

        "H1 ATR MULTIPLIER"
    )

    h2_multiplier = unit_7_decimal(

        thresholds["h2_multiplier"],

        "H2 ATR MULTIPLIER"
    )

    r1_multiplier = unit_7_decimal(

        thresholds["r1_multiplier"],

        "R1 ATR MULTIPLIER"
    )

    r2_multiplier = unit_7_decimal(

        thresholds["r2_multiplier"],

        "R2 ATR MULTIPLIER"
    )

    if not (

        h1_multiplier < h2_multiplier

        and r1_multiplier < r2_multiplier
    ):

        raise ValueError(

            "UNIT 7 INVALID ATR THRESHOLD ORDER"
        )

    # ========================================================
    # LONG POSITION
    # ========================================================

    if side == "LONG":

        h1_price = (

            entry - atr * h1_multiplier
        )

        h2_price = (

            entry - atr * h2_multiplier
        )

        r1_price = (

            peak + atr * r1_multiplier
        )

        r2_price = (

            peak + atr * r2_multiplier
        )

    # ========================================================
    # SHORT POSITION
    # ========================================================

    elif side == "SHORT":

        h1_price = (

            entry + atr * h1_multiplier
        )

        h2_price = (

            entry + atr * h2_multiplier
        )

        r1_price = (

            peak - atr * r1_multiplier
        )

        r2_price = (

            peak - atr * r2_multiplier
        )

    else:

        raise ValueError(
            "UNIT 7 INVALID HEDGE DIRECTION"
        )

    return {

        "direction": side,

        "original_entry": entry,

        "adverse_peak": peak,

        "dynamic_atr": atr,

        "h1_price": h1_price,

        "h2_price": h2_price,

        "r1_price": r1_price,

        "r2_price": r2_price,

        "h1_multiplier": h1_multiplier,

        "h2_multiplier": h2_multiplier,

        "r1_multiplier": r1_multiplier,

        "r2_multiplier": r2_multiplier,

        "hedge_reference":
            "ORIGINAL_ENTRY",

        "recovery_reference":
            "ADVERSE_PEAK",
    }


# ============================================================
# 7.13 INDEPENDENT DYNAMIC ATR INDICES
#
# ADVERSE INDEX:
# POSITIVE DISTANCE FROM ORIGINAL ENTRY.
#
# RECOVERY INDEX:
# POSITIVE DISTANCE FROM ADVERSE PEAK.
#
# SIGNED RECOVERY INDEX:
# NEGATIVE RECOVERY DISTANCE.
#
# BOTH REPRESENTATIONS ARE PROVIDED TO AVOID
# CONFUSION BETWEEN DIRECTION AND MAGNITUDE.
# ============================================================

def unit_7_atr_indices(
    direction,
    original_entry,
    adverse_peak,
    current_mark,
    dynamic_atr
):

    side = str(direction).upper()

    entry = unit_7_decimal(

        original_entry,

        "ORIGINAL ENTRY"
    )

    peak = unit_7_decimal(

        adverse_peak,

        "ADVERSE PEAK"
    )

    mark = unit_7_decimal(

        current_mark,

        "CURRENT MARK"
    )

    atr = unit_7_decimal(

        dynamic_atr,

        "DYNAMIC ATR"
    )

    zero = Decimal("0")

    if side == "LONG":

        adverse_distance = max(

            zero,

            entry - mark
        )

        recovery_distance = max(

            zero,

            mark - peak
        )

    elif side == "SHORT":

        adverse_distance = max(

            zero,

            mark - entry
        )

        recovery_distance = max(

            zero,

            peak - mark
        )

    else:

        raise ValueError(
            "UNIT 7 INVALID ATR DIRECTION"
        )

    adverse_index = (

        adverse_distance / atr
    )

    recovery_index = (

        recovery_distance / atr
    )

    return {

        "adverse_distance":
            adverse_distance,

        "recovery_distance":
            recovery_distance,

        "adverse_atr_index":
            adverse_index,

        "recovery_atr_index":
            recovery_index,

        "signed_recovery_atr_index":
            -recovery_index,
    }


# ============================================================
# 7.14 INDEPENDENT INCLUSIVE ATR TRIGGERS
#
# H1 OR MORE.
# H2 OR MORE.
# R1 OR MORE.
# R2 OR MORE.
#
# NO EXACT PRICE EQUALITY REQUIREMENT.
# NO CROSSING EVENT REQUIREMENT.
# NO PROCESSED-ON-CROSS RESTRICTION.
# ============================================================

def unit_7_hedge_triggers(
    direction,
    original_entry,
    adverse_peak,
    current_mark,
    dynamic_atr,
    thresholds=None
):

    peak = unit_7_update_adverse_peak(

        direction=direction,

        original_entry=original_entry,

        current_mark=current_mark,

        previous_peak=adverse_peak
    )

    references = unit_7_hedge_price_references(

        direction=direction,

        original_entry=original_entry,

        adverse_peak=peak,

        dynamic_atr=dynamic_atr,

        thresholds=thresholds
    )

    indices = unit_7_atr_indices(

        direction=direction,

        original_entry=original_entry,

        adverse_peak=peak,

        current_mark=current_mark,

        dynamic_atr=dynamic_atr
    )

    adverse_index = indices[
        "adverse_atr_index"
    ]

    recovery_index = indices[
        "recovery_atr_index"
    ]

    h1_reached = (

        adverse_index

        >= references["h1_multiplier"]
    )

    h2_reached = (

        adverse_index

        >= references["h2_multiplier"]
    )

    r1_reached = (

        recovery_index

        >= references["r1_multiplier"]
    )

    r2_reached = (

        recovery_index

        >= references["r2_multiplier"]
    )

    result = dict(references)

    result.update(indices)

    result.update({

        "current_mark":

            unit_7_decimal(

                current_mark,

                "CURRENT MARK"
            ),

        "h1_reached": h1_reached,

        "h2_reached": h2_reached,

        "r1_reached": r1_reached,

        "r2_reached": r2_reached,

        "combined_h1_h2_reached":

            h1_reached and h2_reached,

        "combined_r1_r2_reached":

            r1_reached and r2_reached,
    })

    return result


# ============================================================
# 7.15 INDEPENDENT HEDGE / RECOVERY TARGET SELECTION
#
# USE ACTUAL CONFIRMED QUANTITIES.
#
# TARGETS ARE CUMULATIVE.
#
# UNIT 14 EXECUTES ONLY THE OUTSTANDING DIFFERENCE.
#
# H1 + H2 MAY BE COMBINED.
# R1 + R2 MAY BE COMBINED.
#
# DIRECT R1 AFTER H1 BEFORE H2.
#
# RECOVERY TAKES PRIORITY WHEN AN EXISTING
# HEDGE HAS REACHED A RECOVERY THRESHOLD.
# ============================================================

def unit_7_protection_target(
    triggers,
    quantities,
    confirmed_hedge_quantity=0,
    confirmed_recovery_quantity=0,
    tp1_completed=False,
    backup_started=False,
    recovery_started=False
):

    zero = Decimal("0")

    original = unit_7_decimal(

        quantities["original_quantity"],

        "ORIGINAL QUANTITY",

        allow_zero=True
    )

    h1_quantity = unit_7_decimal(

        quantities["h1_quantity"],

        "H1 QUANTITY",

        allow_zero=True
    )

    r1_quantity = unit_7_decimal(

        quantities["r1_quantity"],

        "R1 QUANTITY",

        allow_zero=True
    )

    hedged = unit_7_decimal(

        confirmed_hedge_quantity,

        "CONFIRMED HEDGE QUANTITY",

        allow_zero=True
    )

    recovered = unit_7_decimal(

        confirmed_recovery_quantity,

        "CONFIRMED RECOVERY QUANTITY",

        allow_zero=True
    )

    if recovered > hedged or hedged > original:

        raise ValueError(

            "UNIT 7 INCONSISTENT "

            "CONFIRMED PROTECTION QUANTITIES"
        )

    outstanding_hedge = (

        hedged - recovered
    )

    action = "NONE"

    stage = "NONE"

    target = zero

    remaining = zero

    reason = "NO_PROTECTION_TRIGGER"

    # ========================================================
    # EXISTING HEDGE RECOVERY
    #
    # R2 OR MORE RECOVERS ALL CONFIRMED HEDGE.
    #
    # DIRECT R1 AFTER H1 RECOVERS ONLY
    # THE ACTUALLY CONFIRMED HEDGE QUANTITY.
    # ========================================================

    if outstanding_hedge > zero:

        if triggers.get(
            "r2_reached",
            False
        ):

            action = "RECOVER"

            stage = (

                "R1_R2"

                if recovered == zero

                else "R2"
            )

            target = hedged

            remaining = (

                target - recovered
            )

            reason = (
                "RECOVERY_ATR_THRESHOLD_REACHED"
            )

        elif triggers.get(
            "r1_reached",
            False
        ):

            target = min(

                hedged,

                r1_quantity
            )

            if quantities.get(
                "single_stage_required",
                False
            ):

                target = hedged

            if target > recovered:

                action = "RECOVER"

                stage = "R1"

                remaining = (

                    target - recovered
                )

                reason = (
                    "DIRECT_OR_NORMAL_R1_RECOVERY"
                )

    # ========================================================
    # HEDGE EXPANSION
    #
    # NO NEW HEDGE AFTER TP1.
    # NO NEW HEDGE AFTER BACKUP ACTIVATION.
    #
    # ONCE RECOVERY HAS STARTED, DO NOT
    # REOPEN THE SAME COMPLETED HEDGE STAGES.
    # ========================================================

    if action == "NONE":

        if tp1_completed:

            reason = (
                "NEW_HEDGE_DISABLED_AFTER_TP1"
            )

        elif backup_started:

            reason = (
                "NEW_HEDGE_DISABLED_AFTER_BACKUP"
            )

        elif recovery_started or recovered > zero:

            reason = (
                "RECOVERY_SEQUENCE_ACTIVE"
            )

        elif triggers.get(
            "h2_reached",
            False
        ):

            target = original

            if target > hedged:

                action = "HEDGE"

                stage = (

                    "H1_H2"

                    if hedged == zero

                    else "H2"
                )

                remaining = (

                    target - hedged
                )

                reason = (
                    "H2_OR_COMBINED_THRESHOLD_REACHED"
                )

        elif triggers.get(
            "h1_reached",
            False
        ):

            target = h1_quantity

            if quantities.get(
                "single_stage_required",
                False
            ):

                target = original

            if target > hedged:

                action = "HEDGE"

                stage = "H1"

                remaining = (

                    target - hedged
                )

                reason = (
                    "H1_THRESHOLD_REACHED"
                )

    return {

        "action": action,

        "stage": stage,

        "target_quantity": target,

        "remaining_quantity": remaining,

        "confirmed_hedge_quantity":
            hedged,

        "confirmed_recovery_quantity":
            recovered,

        "outstanding_hedge_quantity":
            outstanding_hedge,

        "action_required":

            action != "NONE"

            and remaining > zero,

        "reason": reason,
    }


# ============================================================
# 7.16 INDEPENDENT PROGRESSIVE BACKUP MARGIN
#
# ORIGINAL DYNAMIC FORMULA:
#
# BACKUP MARGIN =
# CURRENT AVAILABLE BALANCE * BACKUP PERCENT
#
# DEFAULT 0.5 PERCENT.
#
# CALCULATED AGAIN FOR EVERY BACKUP.
# NO BACKUP MULTIPLIERS.
# NO MARTINGALE.
# NO FIVE-BACKUP ADVANCE RESERVATION.
# ============================================================

def unit_7_backup_margin(
    available_balance,
    backup_percent=0.5
):

    available = unit_7_decimal(

        available_balance,

        "AVAILABLE BALANCE",

        allow_zero=True
    )

    percent = unit_7_decimal(

        backup_percent,

        "BACKUP MARGIN PERCENT",

        allow_zero=True
    )

    if percent > Decimal("100"):

        raise ValueError(

            "UNIT 7 BACKUP PERCENT ABOVE 100"
        )

    return (

        available

        * percent

        / Decimal("100")
    )


# ============================================================
# 7.17 INDEPENDENT FRESH LIQUIDATION TRIGGER
#
# DEFAULT BUFFER: 0.3 PERCENT.
#
# LONG:
# TRIGGER ABOVE LIQUIDATION PRICE.
#
# SHORT:
# TRIGGER BELOW LIQUIDATION PRICE.
#
# INTENDED TO ACT BEFORE LIQUIDATION.
#
# NO STORED ORIGINAL LIQUIDATION PRICE.
# ============================================================

def unit_7_backup_trigger(
    liquidation_price,
    direction,
    buffer_percent=0.3
):

    liquidation = unit_7_decimal(

        liquidation_price,

        "FRESH LIQUIDATION PRICE"
    )

    buffer = unit_7_decimal(

        buffer_percent,

        "LIQUIDATION BUFFER PERCENT",

        allow_zero=True
    )

    if buffer >= Decimal("100"):

        raise ValueError(

            "UNIT 7 INVALID LIQUIDATION BUFFER"
        )

    ratio = (

        buffer / Decimal("100")
    )

    side = str(direction).upper()

    if side == "LONG":

        return liquidation * (

            Decimal("1") + ratio
        )

    if side == "SHORT":

        return liquidation * (

            Decimal("1") - ratio
        )

    raise ValueError(

        "UNIT 7 INVALID BACKUP DIRECTION"
    )


# ============================================================
# 7.18 INDEPENDENT INCLUSIVE BACKUP TRIGGER
#
# NO EXACT CROSSING REQUIREMENT.
#
# RECALCULATED USING CURRENT EXCHANGE
# LIQUIDATION PRICE BEFORE EACH BACKUP.
# ============================================================

def unit_7_backup_trigger_status(
    direction,
    liquidation_price,
    current_mark,
    buffer_percent=0.3
):

    side = str(direction).upper()

    mark = unit_7_decimal(

        current_mark,

        "CURRENT MARK"
    )

    liquidation = unit_7_decimal(

        liquidation_price,

        "FRESH LIQUIDATION PRICE"
    )

    trigger = unit_7_backup_trigger(

        liquidation_price=liquidation,

        direction=side,

        buffer_percent=buffer_percent
    )

    if side == "LONG":

        reached = mark <= trigger

        liquidation_reached = (

            mark <= liquidation
        )

    elif side == "SHORT":

        reached = mark >= trigger

        liquidation_reached = (

            mark >= liquidation
        )

    else:

        raise ValueError(

            "UNIT 7 INVALID BACKUP DIRECTION"
        )

    return {

        "direction": side,

        "current_mark": mark,

        "liquidation_price": liquidation,

        "backup_trigger_price": trigger,

        "backup_trigger_reached": reached,

        "liquidation_price_reached":
            liquidation_reached,

        "buffer_percent":

            unit_7_decimal(

                buffer_percent,

                "BUFFER PERCENT",

                allow_zero=True
            ),
    }


# ============================================================
# 7.19 INDEPENDENT EXPOSURE CAP CALCULATION
#
# ORIGINAL EQUITY-BASED EXPOSURE POLICY.
#
# INCLUDES:
#
# CURRENT INITIAL POSITION MARGIN.
# CURRENT BACKUP POSITION MARGIN.
# CURRENT HEDGE POSITION MARGIN.
# PENDING RESERVED ORDER MARGIN.
#
# NO DOUBLE COUNTING.
#
# DEFAULT CAP 35 PERCENT.
# MAXIMUM CAP 100 PERCENT.
# ============================================================

def unit_7_exposure_capacity(
    account_equity,
    available_balance,
    initial_margin=0,
    filled_backup_margin=0,
    hedge_margin=0,
    pending_margin=0,
    exposure_cap_percent=35
):

    zero = Decimal("0")

    equity = unit_7_decimal(

        account_equity,

        "ACCOUNT EQUITY",

        allow_zero=True
    )

    available = unit_7_decimal(

        available_balance,

        "AVAILABLE BALANCE",

        allow_zero=True
    )

    initial = unit_7_decimal(

        initial_margin,

        "CURRENT INITIAL MARGIN",

        allow_zero=True
    )

    backups = unit_7_decimal(

        filled_backup_margin,

        "CURRENT BACKUP MARGIN",

        allow_zero=True
    )

    hedge = unit_7_decimal(

        hedge_margin,

        "CURRENT HEDGE MARGIN",

        allow_zero=True
    )

    pending = unit_7_decimal(

        pending_margin,

        "PENDING RESERVED MARGIN",

        allow_zero=True
    )

    cap_percent = unit_7_decimal(

        exposure_cap_percent,

        "EXPOSURE CAP PERCENT",

        allow_zero=True
    )

    if cap_percent > Decimal("100"):

        raise ValueError(

            "UNIT 7 EXPOSURE CAP ABOVE 100"
        )

    exposure_limit = (

        equity

        * cap_percent

        / Decimal("100")
    )

    current_exposure = (

        initial

        + backups

        + hedge

        + pending
    )

    remaining_capacity = max(

        zero,

        exposure_limit - current_exposure
    )

    executable_capacity = min(

        available,

        remaining_capacity
    )

    exposure_percent = (

        current_exposure

        / equity

        * Decimal("100")

        if equity > zero

        else None
    )

    return {

        "account_equity": equity,

        "available_balance": available,

        "initial_margin": initial,

        "filled_backup_margin": backups,

        "hedge_margin": hedge,

        "pending_margin": pending,

        "current_exposure": current_exposure,

        "current_exposure_percent":
            exposure_percent,

        "exposure_cap_percent":
            cap_percent,

        "exposure_limit_usdt":
            exposure_limit,

        "remaining_exposure_capacity":
            remaining_capacity,

        "executable_margin_capacity":
            executable_capacity,

        "exposure_cap_reached":

            remaining_capacity <= zero,
    }


# ============================================================
# 7.20 INDEPENDENT PROGRESSIVE BACKUP SIZING
#
# CALCULATE ONE BACKUP AT A TIME.
#
# B1 -> B2 -> B3 -> B4 -> B5.
#
# NO REQUIREMENT TO FUND ALL FIVE BACKUPS.
#
# NO AUTOMATIC INCREASE TO REQUESTED MARGIN.
#
# PARTIAL FUNDING MAY PROCEED WHEN THE
# AVAILABLE EXECUTABLE QUANTITY PERMITS.
# ============================================================

def unit_7_progressive_backup_size(
    stage,
    available_balance,
    account_equity,
    leverage,
    mark_price,
    quantity_step,
    minimum_quantity,
    contract_multiplier,
    minimum_notional=0,
    backup_percent=0.5,
    exposure_cap_percent=35,
    initial_margin=0,
    filled_backup_margin=0,
    hedge_margin=0,
    pending_margin=0,
    stage_margin_already_filled=0,
    stage_target_margin=None
):

    stage = str(stage).upper()

    if stage not in (

        "B1",

        "B2",

        "B3",

        "B4",

        "B5"
    ):

        raise ValueError(

            "UNIT 7 INVALID BACKUP STAGE"
        )

    zero = Decimal("0")

    available = unit_7_decimal(

        available_balance,

        "AVAILABLE BALANCE",

        allow_zero=True
    )

    filled_stage_margin = unit_7_decimal(

        stage_margin_already_filled,

        "STAGE FILLED MARGIN",

        allow_zero=True
    )

    # ========================================================
    # CALCULATE NEW STAGE TARGET
    #
    # ONCE A STAGE STARTS, UNIT 14 RETAINS ITS
    # TARGET MARGIN TO PREVENT ENDLESS RESIZING.
    # ========================================================

    if stage_target_margin is None:

        target_margin = unit_7_backup_margin(

            available_balance=available,

            backup_percent=backup_percent
        )

    else:

        target_margin = unit_7_decimal(

            stage_target_margin,

            "EXISTING STAGE TARGET MARGIN",

            allow_zero=True
        )

    remaining_stage_margin = max(

        zero,

        target_margin - filled_stage_margin
    )

    # ========================================================
    # CURRENT EXPOSURE CAPACITY
    # ========================================================

    exposure = unit_7_exposure_capacity(

        account_equity=account_equity,

        available_balance=available,

        initial_margin=initial_margin,

        filled_backup_margin=filled_backup_margin,

        hedge_margin=hedge_margin,

        pending_margin=pending_margin,

        exposure_cap_percent=exposure_cap_percent
    )

    executable_capacity = exposure[
        "executable_margin_capacity"
    ]

    # ========================================================
    # PROGRESSIVE EXECUTABLE MARGIN
    #
    # DO NOT REQUIRE THE COMPLETE TARGET
    # WHEN A SMALLER VALID ORDER CAN EXECUTE.
    # ========================================================

    executable_margin = min(

        remaining_stage_margin,

        executable_capacity
    )

    sizing = unit_7_calculate_quantity(

        margin_usdt=executable_margin,

        leverage=leverage,

        mark_price=mark_price,

        quantity_step=quantity_step,

        minimum_quantity=minimum_quantity,

        contract_multiplier=contract_multiplier,

        minimum_notional=minimum_notional,

        symmetrical=False
    )

    stage_complete = (

        remaining_stage_margin <= zero
    )

    quantity_eligible = sizing[
        "quantity_eligible"
    ]

    # ========================================================
    # CALCULATION RESULT
    # ========================================================

    if stage_complete:

        reason = "STAGE_TARGET_FILLED"

    elif executable_capacity <= zero:

        reason = "NO_CURRENT_MARGIN_CAPACITY"

    elif not quantity_eligible:

        reason = "BELOW_EXECUTABLE_QUANTITY"

    elif executable_margin < remaining_stage_margin:

        reason = "PROGRESSIVE_PARTIAL_BACKUP"

    else:

        reason = "BACKUP_QUANTITY_CALCULATED"

    return {

        "stage": stage,

        "stage_target_margin":
            target_margin,

        "stage_filled_margin":
            filled_stage_margin,

        "remaining_stage_margin":
            remaining_stage_margin,

        "executable_margin":
            executable_margin,

        "actual_margin_usdt":
            sizing["actual_margin_usdt"],

        "quantity":
            sizing["quantity"],

        "minimum_executable_quantity":
            sizing["minimum_executable_quantity"],

        "minimum_entry_margin_usdt":
            sizing["minimum_entry_margin_usdt"],

        "quantity_eligible":
            quantity_eligible,

        "stage_complete":
            stage_complete,

        "partial_funding":

            executable_margin
            < remaining_stage_margin,

        "exposure":
            exposure,

        "sizing":
            sizing,

        "reason":
            reason,
    }


# ============================================================
# END COMPLETE UNIT 7 V11 - PART 2
#
# ALL FUNCTIONS ABOVE ARE COMPLETE.
#
# INDEPENDENT HEDGE CALCULATIONS.
# INDEPENDENT RECOVERY CALCULATIONS.
# INDEPENDENT BACKUP CALCULATIONS.
#
# NO MANDATORY NEW ENTRY SIGNAL.
# NO GLOBAL READINESS REQUIREMENT.
# NO STARTUP EXECUTION.
# NO EXCHANGE ORDER SUBMISSION.
#
# PART 3 STARTS AT ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 7 V11 - PART 3
#
# INDEPENDENT TP ALLOCATION
# MINIMUM EXECUTABLE ENTRY MARGIN
# INTEGRATED SIZING POLICY
# UNIT 8 HANDOVER
#
# ZERO INDENTATION
# ============================================================


# ============================================================
# 7.21 INDEPENDENT TP ALLOCATION CONFIGURATION
#
# DEFAULT:
#
# TP1 = 10 PERCENT
# TP2 = 20 PERCENT
# TP3 = 70 PERCENT
#
# APPLIES INDEPENDENTLY TO E0 AND EACH BACKUP.
# ============================================================

def unit_7_tp_percentages(
    tp1_percent=10,
    tp2_percent=20,
    tp3_percent=70
):

    tp1 = unit_7_decimal(

        tp1_percent,

        "TP1 ALLOCATION"
    )

    tp2 = unit_7_decimal(

        tp2_percent,

        "TP2 ALLOCATION"
    )

    tp3 = unit_7_decimal(

        tp3_percent,

        "TP3 ALLOCATION"
    )

    if tp1 + tp2 + tp3 != Decimal("100"):

        raise ValueError(

            "UNIT 7 TP ALLOCATION MUST TOTAL 100"
        )

    return {

        "tp1_percent": tp1,

        "tp2_percent": tp2,

        "tp3_percent": tp3,
    }


# ============================================================
# 7.22 INDEPENDENT TP QUANTITY ALLOCATION
#
# BASED ON ACTUAL CONFIRMED OPENING QUANTITY.
#
# EACH POSITION HAS ITS OWN TP1, TP2 AND TP3.
#
# NO AGGREGATION OF E0 AND B1-B5.
#
# TP3 RETAINS THE EXACT REMAINING QUANTITY.
# ============================================================

def unit_7_tp_allocation(
    position_quantity,
    quantity_step,
    minimum_quantity,
    tp1_percent=10,
    tp2_percent=20,
    tp3_percent=70
):

    zero = Decimal("0")

    total = unit_7_decimal(

        position_quantity,

        "CONFIRMED POSITION QUANTITY",

        allow_zero=True
    )

    step = unit_7_decimal(

        quantity_step,

        "QUANTITY STEP"
    )

    minimum = unit_7_decimal(

        minimum_quantity,

        "MINIMUM QUANTITY"
    )

    if total % step != zero:

        raise ValueError(

            "UNIT 7 POSITION QUANTITY "

            "NOT ALIGNED WITH QUANTITY STEP"
        )

    allocation = unit_7_tp_percentages(

        tp1_percent,

        tp2_percent,

        tp3_percent
    )

    executable_minimum = unit_7_round_quantity(

        minimum,

        step,

        round_up=True
    )

    raw_tp1 = (

        total

        * allocation["tp1_percent"]

        / Decimal("100")
    )

    raw_tp2 = (

        total

        * allocation["tp2_percent"]

        / Decimal("100")
    )

    tp1_quantity = unit_7_round_quantity(

        raw_tp1,

        step
    )

    tp2_quantity = unit_7_round_quantity(

        raw_tp2,

        step
    )

    tp3_quantity = (

        total

        - tp1_quantity

        - tp2_quantity
    )

    tp1_executable = (

        tp1_quantity >= executable_minimum
    )

    tp2_executable = (

        tp2_quantity >= executable_minimum
    )

    tp3_executable = (

        tp3_quantity >= executable_minimum
    )

    all_executable = bool(

        tp1_executable

        and tp2_executable

        and tp3_executable
    )

    return {

        "position_quantity": total,

        "quantity_step": step,

        "minimum_quantity":
            executable_minimum,

        "tp1_percent":
            allocation["tp1_percent"],

        "tp2_percent":
            allocation["tp2_percent"],

        "tp3_percent":
            allocation["tp3_percent"],

        "tp1_quantity": tp1_quantity,

        "tp2_quantity": tp2_quantity,

        "tp3_quantity": tp3_quantity,

        "tp1_executable": tp1_executable,

        "tp2_executable": tp2_executable,

        "tp3_executable": tp3_executable,

        "all_tp_stages_executable":
            all_executable,

        "allocated_quantity":

            tp1_quantity

            + tp2_quantity

            + tp3_quantity,

        "unallocated_quantity":

            total

            - tp1_quantity

            - tp2_quantity

            - tp3_quantity,

        "reason": (

            "TP_ALLOCATION_CALCULATED"

            if all_executable

            else "TP_ALLOCATION_BELOW_MINIMUM"
        ),
    }


# ============================================================
# 7.23 MINIMUM POSITION QUANTITY FOR THREE TPs
#
# CALCULATES THE MINIMUM QUANTITY REQUIRED
# TO SUPPORT THE CONFIGURED TP ALLOCATION.
#
# DOES NOT AUTOMATICALLY INCREASE ENTRY SIZE.
# ============================================================

def unit_7_minimum_tp_position_quantity(
    quantity_step,
    minimum_quantity,
    tp1_percent=10,
    tp2_percent=20,
    tp3_percent=70,
    symmetrical=False
):

    step = unit_7_decimal(

        quantity_step,

        "QUANTITY STEP"
    )

    minimum = unit_7_decimal(

        minimum_quantity,

        "MINIMUM QUANTITY"
    )

    minimum = unit_7_round_quantity(

        minimum,

        step,

        round_up=True
    )

    percentages = unit_7_tp_percentages(

        tp1_percent,

        tp2_percent,

        tp3_percent
    )

    smallest_percent = min(

        percentages["tp1_percent"],

        percentages["tp2_percent"],

        percentages["tp3_percent"]
    )

    required_quantity = (

        minimum

        * Decimal("100")

        / smallest_percent
    )

    effective_step = (

        step * Decimal("2")

        if symmetrical

        else step
    )

    required_quantity = unit_7_round_quantity(

        required_quantity,

        effective_step,

        round_up=True
    )

    return required_quantity


# ============================================================
# 7.24 INDEPENDENT NET ROI CALCULATION
#
# LINEAR USDT-MARGINED CONTRACTS.
#
# ENTRY FEE AND EXIT FEE ACCOUNTED SEPARATELY.
#
# NET ROI IS BASED ON THE MARGIN ATTRIBUTABLE
# TO THE QUANTITY BEING CLOSED.
#
# FUNDING AND OTHER CONFIRMED COSTS MAY BE
# SUPPLIED AS ADDITIONAL COSTS.
# ============================================================

def unit_7_net_roi(
    direction,
    entry_price,
    exit_price,
    quantity,
    leverage,
    contract_multiplier=1,
    entry_fee_percent=0.08,
    exit_fee_percent=0.08,
    additional_cost_usdt=0
):

    side = str(direction).upper()

    entry = unit_7_decimal(

        entry_price,

        "ENTRY PRICE"
    )

    exit_value = unit_7_decimal(

        exit_price,

        "EXIT PRICE"
    )

    quantity = unit_7_decimal(

        quantity,

        "POSITION QUANTITY"
    )

    leverage = unit_7_decimal(

        leverage,

        "LEVERAGE"
    )

    multiplier = unit_7_decimal(

        contract_multiplier,

        "CONTRACT MULTIPLIER"
    )

    entry_fee_rate = unit_7_decimal(

        entry_fee_percent,

        "ENTRY FEE PERCENT",

        allow_zero=True

    ) / Decimal("100")

    exit_fee_rate = unit_7_decimal(

        exit_fee_percent,

        "EXIT FEE PERCENT",

        allow_zero=True

    ) / Decimal("100")

    additional_cost = unit_7_decimal(

        additional_cost_usdt,

        "ADDITIONAL COST",

        allow_zero=True
    )

    underlying_quantity = (

        quantity * multiplier
    )

    entry_notional = (

        entry * underlying_quantity
    )

    exit_notional = (

        exit_value * underlying_quantity
    )

    allocated_margin = (

        entry_notional / leverage
    )

    if side == "LONG":

        gross_profit = (

            exit_value - entry

        ) * underlying_quantity

    elif side == "SHORT":

        gross_profit = (

            entry - exit_value

        ) * underlying_quantity

    else:

        raise ValueError(

            "UNIT 7 INVALID ROI DIRECTION"
        )

    entry_fee = (

        entry_notional * entry_fee_rate
    )

    exit_fee = (

        exit_notional * exit_fee_rate
    )

    total_cost = (

        entry_fee

        + exit_fee

        + additional_cost
    )

    net_profit = (

        gross_profit - total_cost
    )

    net_roi_percent = (

        net_profit

        / allocated_margin

        * Decimal("100")
    )

    return {

        "direction": side,

        "entry_price": entry,

        "exit_price": exit_value,

        "quantity": quantity,

        "allocated_margin_usdt":
            allocated_margin,

        "gross_profit_usdt":
            gross_profit,

        "entry_fee_usdt":
            entry_fee,

        "exit_fee_usdt":
            exit_fee,

        "additional_cost_usdt":
            additional_cost,

        "total_cost_usdt":
            total_cost,

        "net_profit_usdt":
            net_profit,

        "net_roi_percent":
            net_roi_percent,
    }


# ============================================================
# 7.25 INDEPENDENT NET ROI TARGET PRICE
#
# CALCULATES THE EXIT PRICE REQUIRED TO
# ACHIEVE THE CONFIGURED NET ROI FLOOR.
#
# LONG TARGET ROUNDED UP.
# SHORT TARGET ROUNDED DOWN.
#
# BOTH ENTRY AND EXIT FEES INCLUDED.
# ============================================================

def unit_7_net_roi_target(
    direction,
    entry_price,
    leverage,
    net_roi_percent,
    price_step,
    entry_fee_percent=0.08,
    exit_fee_percent=0.08
):

    side = str(direction).upper()

    entry = unit_7_decimal(

        entry_price,

        "ENTRY PRICE"
    )

    leverage = unit_7_decimal(

        leverage,

        "LEVERAGE"
    )

    roi = unit_7_decimal(

        net_roi_percent,

        "NET ROI FLOOR",

        allow_zero=True

    ) / Decimal("100")

    entry_fee = unit_7_decimal(

        entry_fee_percent,

        "ENTRY FEE PERCENT",

        allow_zero=True

    ) / Decimal("100")

    exit_fee = unit_7_decimal(

        exit_fee_percent,

        "EXIT FEE PERCENT",

        allow_zero=True

    ) / Decimal("100")

    one = Decimal("1")

    if entry_fee >= one or exit_fee >= one:

        raise ValueError(

            "UNIT 7 INVALID FEE RATE"
        )

    required_profit_fraction = (

        roi / leverage
    )

    if side == "LONG":

        raw_target = (

            entry

            * (

                one

                + entry_fee

                + required_profit_fraction
            )

            / (one - exit_fee)
        )

        round_up = True

    elif side == "SHORT":

        raw_target = (

            entry

            * (

                one

                - entry_fee

                - required_profit_fraction
            )

            / (one + exit_fee)
        )

        round_up = False

    else:

        raise ValueError(

            "UNIT 7 INVALID TP DIRECTION"
        )

    if raw_target <= 0:

        return {

            "direction": side,

            "target_price": None,

            "target_calculated": False,

            "reason":
                "ROI_TARGET_NOT_PRICE_FEASIBLE",
        }

    target = unit_7_round_price(

        raw_target,

        price_step,

        round_up=round_up
    )

    if target <= 0:

        return {

            "direction": side,

            "target_price": None,

            "target_calculated": False,

            "reason":
                "ROI_TARGET_BELOW_PRICE_STEP",
        }

    return {

        "direction": side,

        "entry_price": entry,

        "leverage": leverage,

        "requested_net_roi_percent":

            roi * Decimal("100"),

        "raw_target_price": raw_target,

        "target_price": target,

        "target_calculated": True,

        "reason":
            "NET_ROI_TARGET_CALCULATED",
    }


# ============================================================
# 7.26 INDEPENDENT MINIMUM ENTRY REQUIREMENTS
#
# COMBINES:
#
# EXCHANGE MINIMUM QUANTITY.
# EXCHANGE MINIMUM NOTIONAL.
# THREE EXECUTABLE TP QUANTITIES.
# OPTIONAL SYMMETRICAL HEDGE QUANTITY.
#
# DOES NOT CHANGE THE REQUESTED ENTRY MARGIN.
# ============================================================

def unit_7_entry_requirements(
    mark_price,
    leverage,
    quantity_step,
    minimum_quantity,
    contract_multiplier,
    minimum_notional=0,
    tp1_percent=10,
    tp2_percent=20,
    tp3_percent=70,
    symmetrical=True
):

    price = unit_7_decimal(

        mark_price,

        "MARK PRICE"
    )

    leverage = unit_7_decimal(

        leverage,

        "LEVERAGE"
    )

    multiplier = unit_7_decimal(

        contract_multiplier,

        "CONTRACT MULTIPLIER"
    )

    step = unit_7_decimal(

        quantity_step,

        "QUANTITY STEP"
    )

    exchange_minimum = unit_7_minimum_quantity(

        mark_price=price,

        quantity_step=step,

        minimum_quantity=minimum_quantity,

        contract_multiplier=multiplier,

        minimum_notional=minimum_notional,

        symmetrical=symmetrical
    )

    tp_minimum = unit_7_minimum_tp_position_quantity(

        quantity_step=step,

        minimum_quantity=minimum_quantity,

        tp1_percent=tp1_percent,

        tp2_percent=tp2_percent,

        tp3_percent=tp3_percent,

        symmetrical=symmetrical
    )

    effective_step = (

        step * Decimal("2")

        if symmetrical

        else step
    )

    required_quantity = unit_7_round_quantity(

        max(

            exchange_minimum,

            tp_minimum
        ),

        effective_step,

        round_up=True
    )

    required_notional = (

        required_quantity

        * price

        * multiplier
    )

    required_margin = (

        required_notional / leverage
    )

    return {

        "exchange_minimum_quantity":
            exchange_minimum,

        "tp_minimum_position_quantity":
            tp_minimum,

        "minimum_required_quantity":
            required_quantity,

        "minimum_required_notional":
            required_notional,

        "minimum_required_margin":
            required_margin,

        "minimum_required_margin_usdt":
            required_margin,

        "symmetrical":
            symmetrical,

        "effective_quantity_step":
            effective_step,

        "minimum_calculation_scope":

            "QUANTITY_AND_TP_ALLOCATION",
    }


# ============================================================
# 7.27 INDEPENDENT ENTRY MARGIN ASSESSMENT
#
# UNIT 8 PROVIDES ACTUAL EXCHANGE DETAILS.
#
# UNIT 7 CALCULATES.
#
# UNIT 8 ACCEPTS, REJECTS, QUEUES, PERSISTS
# AND SENDS TELEGRAM NOTIFICATION.
#
# NO PREMATURE ACCEPTANCE.
# ============================================================

def unit_7_assess_entry_margin(
    requested_margin,
    direction,
    mark_price,
    contract,
    leverage,
    tp1_percent=10,
    tp2_percent=20,
    tp3_percent=70,
    symmetrical=True
):

    side = str(direction).upper()

    if side not in ("LONG", "SHORT"):

        raise ValueError(

            "UNIT 7 INVALID ENTRY DIRECTION"
        )

    margin = unit_7_decimal(

        requested_margin,

        "REQUESTED ENTRY MARGIN",

        allow_zero=True
    )

    step = contract["quantity_step"]

    minimum = contract["minimum_quantity"]

    multiplier = contract["contract_multiplier"]

    minimum_notional = contract.get(

        "minimum_notional",

        0
    )

    requirements = unit_7_entry_requirements(

        mark_price=mark_price,

        leverage=leverage,

        quantity_step=step,

        minimum_quantity=minimum,

        contract_multiplier=multiplier,

        minimum_notional=minimum_notional,

        tp1_percent=tp1_percent,

        tp2_percent=tp2_percent,

        tp3_percent=tp3_percent,

        symmetrical=symmetrical
    )

    sizing = unit_7_calculate_quantity(

        margin_usdt=margin,

        leverage=leverage,

        mark_price=mark_price,

        quantity_step=step,

        minimum_quantity=minimum,

        contract_multiplier=multiplier,

        minimum_notional=minimum_notional,

        symmetrical=symmetrical
    )

    proposed_quantity = sizing["quantity"]

    allocation = unit_7_tp_allocation(

        position_quantity=proposed_quantity,

        quantity_step=step,

        minimum_quantity=minimum,

        tp1_percent=tp1_percent,

        tp2_percent=tp2_percent,

        tp3_percent=tp3_percent
    )

    minimum_required_margin = requirements[
        "minimum_required_margin"
    ]

    minimum_required_quantity = requirements[
        "minimum_required_quantity"
    ]

    quantity_pass = sizing[
        "quantity_eligible"
    ]

    tp_allocation_pass = allocation[
        "all_tp_stages_executable"
    ]

    margin_pass = bool(

        margin >= minimum_required_margin

        and proposed_quantity
        >= minimum_required_quantity
    )

    calculation_pass = bool(

        quantity_pass

        and tp_allocation_pass

        and margin_pass
    )

    # --------------------------------------------------------
    # SUGGESTED MINIMUM ROUNDED UP TO CENTS.
    #
    # SUGGESTION ONLY.
    # NEVER APPLIED AUTOMATICALLY.
    # --------------------------------------------------------

    suggested_minimum = (

        minimum_required_margin.quantize(

            Decimal("0.01"),

            rounding=ROUND_UP
        )
    )

    if calculation_pass:

        reason = (

            "ENTRY_MARGIN_CALCULATION_PASSED"
        )

    elif not quantity_pass:

        reason = (

            "ENTRY_QUANTITY_BELOW_MINIMUM"
        )

    elif not tp_allocation_pass:

        reason = (

            "ENTRY_TP_ALLOCATION_BELOW_MINIMUM"
        )

    else:

        reason = (

            "ENTRY_MARGIN_BELOW_MINIMUM"
        )

    return {

        "direction": side,

        "requested_entry_margin_usdt":
            margin,

        "minimum_required_margin":
            minimum_required_margin,

        "suggested_minimum_margin":
            suggested_minimum,

        "minimum_required_quantity":
            minimum_required_quantity,

        "proposed_quantity":
            proposed_quantity,

        "actual_margin_usdt":
            sizing["actual_margin_usdt"],

        "quantity_pass":
            quantity_pass,

        "tp_allocation_pass":
            tp_allocation_pass,

        "margin_pass":
            margin_pass,

        "calculation_pass":
            calculation_pass,

        "configuration_decision":

            "PENDING_UNIT_8",

        "requirements":
            requirements,

        "sizing":
            sizing,

        "tp_allocation":
            allocation,

        "reason":
            reason,
    }


# ============================================================
# 7.28 INDEPENDENT POSITION SIZING POLICY
#
# AVAILABLE WITHOUT A NEW ENTRY SIGNAL.
#
# CONSUMES CURRENT CONFIGURATION.
# NO MANDATORY GLOBAL CONFIGURATION.
#
# EXISTING POSITION MANAGEMENT MAY USE
# THIS POLICY DIRECTLY.
# ============================================================

def unit_7_sizing_policy(
    config,
    accepted_hedge_thresholds=None
):

    strategy = config.get(

        "strategy",

        {}
    )

    exchange = config.get(

        "exchange",

        {}
    )

    controls = config.get(

        "controls",

        {}
    )

    # ========================================================
    # ENTRY MARGIN CONFIGURATION
    #
    # REQUESTED MARGIN IS NOT ACCEPTED MARGIN.
    # ========================================================

    requested_margin = strategy.get(

        "requested_initial_entry_margin_usdt",

        strategy.get(

            "initial_fixed_usdt",

            0.5
        )
    )

    requested_margin = unit_7_decimal(

        requested_margin,

        "REQUESTED ENTRY MARGIN",

        allow_zero=True
    )

    # ========================================================
    # TP ALLOCATION
    # ========================================================

    tp_allocation = strategy.get(

        "tp_allocation_percent",

        strategy.get(

            "tp_allocation",

            {}
        )
    )

    if not isinstance(tp_allocation, dict):

        tp_allocation = {}

    percentages = unit_7_tp_percentages(

        tp1_percent=tp_allocation.get(

            "TP1",

            tp_allocation.get(

                "tp1",

                strategy.get(

                    "tp1_allocation_percent",

                    10
                )
            )
        ),

        tp2_percent=tp_allocation.get(

            "TP2",

            tp_allocation.get(

                "tp2",

                strategy.get(

                    "tp2_allocation_percent",

                    20
                )
            )
        ),

        tp3_percent=tp_allocation.get(

            "TP3",

            tp_allocation.get(

                "tp3",

                strategy.get(

                    "tp3_allocation_percent",

                    70
                )
            )
        )
    )

    # ========================================================
    # ACCEPTED TP ROI FLOORS
    #
    # UNIT 2 / UNIT 8 PROVIDE ACCEPTED VALUES.
    # NO DIRECT ACCEPTANCE OF NEW REQUESTS HERE.
    # ========================================================

    tp_floors = strategy.get(

        "tp_net_roi_floor_percent",

        strategy.get(

            "accepted_tp_roi",

            {}
        )
    )

    if not isinstance(tp_floors, dict):

        tp_floors = {}

    tp1_roi = unit_7_decimal(

        tp_floors.get(

            "TP1",

            tp_floors.get(

                "tp1",

                strategy.get(

                    "tp1_net_roi_floor_percent",

                    20
                )
            )
        ),

        "TP1 NET ROI FLOOR",

        allow_zero=True
    )

    tp2_roi = unit_7_decimal(

        tp_floors.get(

            "TP2",

            tp_floors.get(

                "tp2",

                strategy.get(

                    "tp2_net_roi_floor_percent",

                    40
                )
            )
        ),

        "TP2 NET ROI FLOOR",

        allow_zero=True
    )

    # ========================================================
    # BACKUP CONFIGURATION
    # ========================================================

    backup_percent = unit_7_decimal(

        strategy.get(

            "backup_margin_percent",

            0.5
        ),

        "BACKUP MARGIN PERCENT",

        allow_zero=True
    )

    backup_buffer = unit_7_decimal(

        strategy.get(

            "backup_buffer_percent",

            0.3
        ),

        "BACKUP BUFFER PERCENT",

        allow_zero=True
    )

    exposure_cap = unit_7_decimal(

        strategy.get(

            "exposure_cap_percent",

            35
        ),

        "EXPOSURE CAP PERCENT",

        allow_zero=True
    )

    backup_enabled = controls.get(

        "BACKUP_EXECUTION_ENABLED",

        strategy.get(

            "backup_execution_enabled",

            True
        )
    )

    # ========================================================
    # HEDGE THRESHOLD CONFIGURATION
    #
    # ONLY ACCEPTED THRESHOLDS ARE ACTIVE.
    #
    # REQUESTED THRESHOLDS ARE RETURNED
    # SEPARATELY FOR CONFIGURATION DECISION.
    # ========================================================

    if accepted_hedge_thresholds is None:

        accepted_hedge_thresholds = strategy.get(

            "accepted_hedge_atr_thresholds",

            "1,2,-1,-2"
        )

    if isinstance(

        accepted_hedge_thresholds,

        dict
    ):

        accepted_hedge_thresholds = (

            accepted_hedge_thresholds["render_value"]
        )

    hedge_decision = unit_7_hedge_threshold_decision(

        previous_accepted=accepted_hedge_thresholds
    )

    active_hedge_thresholds = (

        unit_7_parse_hedge_thresholds(

            accepted_hedge_thresholds
        )
    )

    # ========================================================
    # LEVERAGE CONFIGURATION
    # ========================================================

    long_leverage = unit_7_selected_leverage(

        "LONG",

        config
    )

    short_leverage = unit_7_selected_leverage(

        "SHORT",

        config
    )

    # ========================================================
    # COMPLETE SIZING POLICY
    # ========================================================

    return {

        "market_symbol": exchange.get(

            "market_symbol",

            config.get("market_symbol")
        ),

        "order_symbol": exchange.get(

            "order_symbol",

            exchange.get("demo_order_symbol")
        ),

        "execution_environment": exchange.get(

            "execution_environment",

            config.get("execution_environment")
        ),

        "requested_entry_margin_usdt":
            requested_margin,

        "entry_margin_source":

            "INITIAL_ENTRY_MARGIN_USDT",

        "long_leverage":

            long_leverage["leverage"],

        "short_leverage":

            short_leverage["leverage"],

        "leverage_configuration": {

            "LONG": long_leverage,

            "SHORT": short_leverage,
        },

        "tp_allocation_percent":
            percentages,

        "tp1_net_roi_floor_percent":
            tp1_roi,

        "tp2_net_roi_floor_percent":
            tp2_roi,

        "independent_position_tp":
            True,

        "tp3_uses_remaining_quantity":
            True,

        "dynamic_break_even_after_tp1":
            True,

        "trailing_profit_after_tp2":
            True,

        "symmetrical_entry_sizing":
            True,

        "hedge_thresholds":
            active_hedge_thresholds,

        "hedge_threshold_decision":
            hedge_decision,

        "dynamic_atr_period":
            14,

        "hedge_reference":
            "ORIGINAL_ENTRY",

        "recovery_reference":
            "ADVERSE_PEAK",

        "combined_hedge_execution":
            True,

        "combined_recovery_execution":
            True,

        "direct_r1_recovery":
            True,

        "new_hedge_after_tp1":
            False,

        "new_hedge_after_backup":
            False,

        "backup_execution_enabled":
            backup_enabled,

        "backup_margin_percent":
            backup_percent,

        "backup_buffer_percent":
            backup_buffer,

        "exposure_cap_percent":
            exposure_cap,

        "maximum_backups":
            5,

        "backup_stages": (

            "B1",

            "B2",

            "B3",

            "B4",

            "B5"
        ),

        "backup_after_recovery":
            True,

        "progressive_backup_funding":
            True,

        "full_ladder_reservation":
            False,

        "fresh_liquidation_reference":
            True,

        "fixed_stop_loss_enabled":
            False,
    }


# ============================================================
# 7.29 COMPLETE UNIT 7 INTEGRATED HANDOVER
#
# CAN RETURN POLICY WITHOUT A QUALIFIED SIGNAL.
#
# CAN RETURN POLICY WITHOUT CONTRACT DETAILS.
#
# UNIT 8 OBTAINS EXCHANGE DETAILS AND MAY
# CALL UNIT 7 AGAIN FOR EXECUTABLE SIZING.
#
# NO CIRCULAR EXECUTION DEPENDENCY.
# ============================================================

def fresh_reconstruction_unit_7(
    config,
    unit_6_result=None,
    contract=None,
    accepted_entry_margin=None,
    accepted_hedge_thresholds=None,
    actual_leverage=None
):

    policy = unit_7_sizing_policy(

        config=config,

        accepted_hedge_thresholds=(
            accepted_hedge_thresholds
        )
    )

    if unit_6_result is None:

        unit_6_result = {}

    signal_qualified = bool(

        unit_6_result.get(

            "signal_qualified",

            unit_6_result.get(

                "qualified",

                False
            )
        )
    )

    direction = str(

        unit_6_result.get(

            "direction",

            "NONE"
        )

    ).upper()

    active_mode = unit_6_result.get(

        "active_mode",

        "NONE"
    )

    mark_price = unit_6_result.get(

        "mark_price",

        unit_6_result.get(

            "live_mark_price"
        )
    )

    dynamic_atr = unit_6_result.get(

        "dynamic_atr",

        unit_6_result.get("atr14")
    )

    market_symbol = unit_6_result.get(

        "market_symbol",

        unit_6_result.get(

            "symbol",

            policy["market_symbol"]
        )
    )

    if (

        signal_qualified

        and policy["market_symbol"]

        and market_symbol != policy["market_symbol"]

    ):

        raise ValueError(

            "UNIT 7 ACTIVE MARKET SYMBOL MISMATCH"
        )

    # ========================================================
    # REQUESTED AND ACCEPTED MARGINS
    # ========================================================

    requested_margin = policy[
        "requested_entry_margin_usdt"
    ]

    active_margin = None

    if accepted_entry_margin is not None:

        active_margin = unit_7_decimal(

            accepted_entry_margin,

            "ACCEPTED ENTRY MARGIN",

            allow_zero=True
        )

    # ========================================================
    # SELECT LEVERAGE
    #
    # ACTUAL EXCHANGE LEVERAGE TAKES PRECEDENCE
    # FOR CALCULATION WHEN AVAILABLE.
    #
    # NO API LEVERAGE MODIFICATION.
    # ========================================================

    configured_leverage = None

    selected_leverage = None

    leverage_source = None

    leverage_matches = None

    if direction in ("LONG", "SHORT"):

        configured_leverage = policy[

            "long_leverage"

            if direction == "LONG"

            else "short_leverage"
        ]

        selected_leverage = configured_leverage

        leverage_source = (

            "RENDER_CONFIGURATION"
        )

        if actual_leverage is not None:

            selected_leverage = unit_7_decimal(

                actual_leverage,

                "ACTUAL EXCHANGE LEVERAGE"
            )

            leverage_source = (

                "ACTUAL_EXCHANGE_LEVERAGE"
            )

            leverage_matches = (

                selected_leverage
                == configured_leverage
            )

    # ========================================================
    # OPTIONAL EXECUTABLE SIZING
    #
    # NO CONTRACT DETAILS REQUIRED FOR
    # GENERAL POLICY HANDOVER.
    # ========================================================

    requested_assessment = None

    accepted_assessment = None

    sizing = None

    sizing_calculated = False

    proposed_quantity = None

    minimum_required_margin = None

    reason = "SIZING_POLICY_AVAILABLE"

    if not signal_qualified:

        reason = "NO_NEW_QUALIFIED_SIGNAL"

    elif direction not in ("LONG", "SHORT"):

        reason = "NO_VALID_SIGNAL_DIRECTION"

    elif mark_price is None:

        reason = "MARK_PRICE_REQUIRED_FOR_SIZING"

    elif contract is None:

        reason = "CONTRACT_DETAILS_PENDING_UNIT_8"

    else:

        percentages = policy[
            "tp_allocation_percent"
        ]

        assessment_inputs = {

            "direction": direction,

            "mark_price": mark_price,

            "contract": contract,

            "leverage": selected_leverage,

            "tp1_percent":
                percentages["tp1_percent"],

            "tp2_percent":
                percentages["tp2_percent"],

            "tp3_percent":
                percentages["tp3_percent"],

            "symmetrical":
                policy["symmetrical_entry_sizing"],
        }

        requested_assessment = (

            unit_7_assess_entry_margin(

                requested_margin=requested_margin,

                **assessment_inputs
            )
        )

        minimum_required_margin = (

            requested_assessment[
                "minimum_required_margin"
            ]
        )

        if active_margin is not None:

            accepted_assessment = (

                unit_7_assess_entry_margin(

                    requested_margin=active_margin,

                    **assessment_inputs
                )
            )

            sizing = accepted_assessment[
                "sizing"
            ]

            proposed_quantity = (

                accepted_assessment[
                    "proposed_quantity"
                ]
            )

            sizing_calculated = True

            reason = accepted_assessment[
                "reason"
            ]

        else:

            reason = (

                "ENTRY_MARGIN_DECISION_PENDING_UNIT_8"
            )

    # ========================================================
    # SIZING RESULT
    #
    # CALCULATION IS NOT ORDER AUTHORIZATION.
    # NO ARTIFICIAL AUTHORIZATION FLAG REQUIRED.
    # ========================================================

    return {

        "symbol": market_symbol,

        "market_symbol": market_symbol,

        "order_symbol":
            policy["order_symbol"],

        "execution_environment":
            policy["execution_environment"],

        "signal_qualified":
            signal_qualified,

        "active_mode":
            active_mode,

        "direction":
            direction,

        "mark_price":
            mark_price,

        "dynamic_atr":
            dynamic_atr,

        "atr14":
            dynamic_atr,

        "signal_created_at":

            unit_6_result.get(
                "signal_created_at"
            ),

        "signal_expires_at":

            unit_6_result.get(
                "signal_expires_at"
            ),

        "requested_entry_margin_usdt":
            requested_margin,

        "accepted_entry_margin_usdt":
            active_margin,

        "configured_leverage":
            configured_leverage,

        "selected_leverage":
            selected_leverage,

        "leverage":
            selected_leverage,

        "leverage_source":
            leverage_source,

        "leverage_matches_configuration":
            leverage_matches,

        "contract_details_available":

            contract is not None,

        "minimum_required_margin":
            minimum_required_margin,

        "requested_margin_assessment":
            requested_assessment,

        "accepted_margin_assessment":
            accepted_assessment,

        "proposed_quantity":
            proposed_quantity,

        "quantity":
            proposed_quantity,

        "sizing_calculated":
            sizing_calculated,

        "quantity_eligible": (

            accepted_assessment["calculation_pass"]

            if accepted_assessment is not None

            else None
        ),

        "sizing":
            sizing,

        "sizing_policy":
            policy,

        "reason":
            reason,

        "sizing_source":
            "UNIT7_V11",
    }


# ============================================================
# 7.30 OPTIONAL CONSOLIDATED SIZING REPORT
#
# NO REPEATED TELEGRAM ACCEPTANCE MESSAGES.
#
# REPORTING DOES NOT CONTROL EXECUTION.
# ============================================================

def unit_7_report(result):

    log(

        f"UNIT 7 {result['market_symbol']}"

        f" | MODE = "

        f"{result['active_mode']}"

        f" | DIRECTION = "

        f"{result['direction']}"

        f" | REQUESTED MARGIN = "

        f"{result['requested_entry_margin_usdt']}"

        f" | ACCEPTED MARGIN = "

        f"{result['accepted_entry_margin_usdt']}"

        f" | LEVERAGE = "

        f"{result['selected_leverage']}"

        f" | MINIMUM MARGIN = "

        f"{result['minimum_required_margin']}"

        f" | QUANTITY = "

        f"{result['proposed_quantity']}"

        f" | REASON = "

        f"{result['reason']}"
    )


# ============================================================
# END COMPLETE UNIT 7 V11
#
# ALL THREE PARTS COMPLETE.
#
# INDEPENDENT QUANTITY CALCULATIONS.
# INDEPENDENT TP ALLOCATION.
# INDEPENDENT NET ROI CALCULATIONS.
# INDEPENDENT HEDGE / RECOVERY CALCULATIONS.
# INDEPENDENT BACKUP CALCULATIONS.
#
# NO MANDATORY STARTUP EXECUTION.
# NO GLOBAL READINESS FLAG.
# NO EXCHANGE ORDER SUBMISSION.
# NO AUTOMATIC LEVERAGE MODIFICATION.
# NO AUTOMATIC ENTRY MARGIN INCREASE.
#
# UNIT 8 FOLLOWS.
# ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 8 V11
# PART 1
#
# INDEPENDENT WEEX ACCOUNT COMMUNICATION
# CASH / DEMO ENVIRONMENT SELECTION
# INDEPENDENT API CREDENTIAL SELECTION
# ACCOUNT BALANCE AND ACTIVE POSITIONS
#
# BASELINE: ORIGINAL 37278-LINE WORKING MODEL
#
# ZERO INDENTATION
# ============================================================


# ============================================================
# 8.1 EXCHANGE COMMUNICATION CONSTANTS
#
# NO HARDCODED MARKET SYMBOL.
# NO HARDCODED CONTRACT SPECIFICATIONS.
# ============================================================

UNIT_8_BASE_URL = (
    "https://api-contract.weex.com"
)

UNIT_8_REQUEST_TIMEOUT = 15

UNIT_8_ENDPOINTS = {

    "DEMO": {

        "balance":
            "/capi/v3/sim/balance",

        "positions":
            "/capi/v3/sim/position/allPosition",

        "asset":
            "SUSDT",
    },

    "CASH": {

        "balance":
            "/capi/v3/account/balance",

        "positions":
            "/capi/v3/position/allPosition",

        "asset":
            "USDT",
    },
}


# ============================================================
# 8.2 INDEPENDENT NUMERIC CONVERSION
#
# NO DEPENDENCY ON UNIT 7 NUMERIC FUNCTIONS.
#
# SUPPORTS NEGATIVE UNREALIZED PROFIT.
# SUPPORTS ZERO AVAILABLE BALANCE.
# ============================================================

def unit_8_decimal(
    value,
    name,
    allow_zero=True,
    allow_negative=False
):

    if isinstance(value, bool):

        raise ValueError(

            "UNIT 8 INVALID BOOLEAN: " + name
        )

    try:

        number = Decimal(str(value))

    except (

        InvalidOperation,

        ValueError,

        TypeError

    ) as exc:

        raise ValueError(

            "UNIT 8 INVALID NUMBER: " + name

        ) from exc

    if not number.is_finite():

        raise ValueError(

            "UNIT 8 NONFINITE NUMBER: " + name
        )

    if number < 0 and not allow_negative:

        raise ValueError(

            "UNIT 8 NEGATIVE NUMBER: " + name
        )

    if number == 0 and not allow_zero:

        raise ValueError(

            "UNIT 8 ZERO NOT ALLOWED: " + name
        )

    return number


# ============================================================
# 8.3 INDEPENDENT BOOLEAN CONFIGURATION
# ============================================================

def unit_8_boolean(value):

    if isinstance(value, bool):

        return value

    normalized = str(value).strip().upper()

    if normalized in (

        "TRUE",

        "YES",

        "ON",

        "1"
    ):

        return True

    if normalized in (

        "FALSE",

        "NO",

        "OFF",

        "0"
    ):

        return False

    raise ValueError(

        "UNIT 8 INVALID BOOLEAN CONFIGURATION"
    )


# ============================================================
# 8.4 CASH / DEMO EXECUTION ENVIRONMENT
#
# CASH_ENABLED = FALSE
# USE DEMO ACCOUNT ENDPOINTS.
#
# CASH_ENABLED = TRUE
# USE CASH ACCOUNT ENDPOINTS.
#
# DEMO_ENABLED CONTROLS SYMBOL SELECTION
# SEPARATELY THROUGH UNIT 2.
#
# DEMO_API_CREDENTIALS_ENABLED CONTROLS
# API CREDENTIAL SELECTION SEPARATELY.
# ============================================================

def unit_8_execution_environment(
    config=None
):

    config = config or {}

    exchange = config.get(

        "exchange",

        {}
    )

    controls = config.get(

        "controls",

        {}
    )

    cash_enabled = controls.get(

        "CASH_ENABLED",

        exchange.get(

            "cash_enabled",

            os.getenv(

                "CASH_ENABLED",

                "FALSE"
            )
        )
    )

    cash_enabled = unit_8_boolean(

        cash_enabled
    )

    environment = (

        "CASH"

        if cash_enabled

        else "DEMO"
    )

    return environment


# ============================================================
# 8.5 INDEPENDENT API CREDENTIAL SELECTION
#
# DEMO_API_CREDENTIALS_ENABLED = TRUE
#
# WEEX_DEMO_API_KEY
# WEEX_DEMO_API_SECRET
# WEEX_DEMO_API_PASSPHRASE
#
# LEGACY DEMO CREDENTIALS SUPPORTED:
#
# WEEX_API_KEY
# WEEX_API_SECRET
# WEEX_API_PASSPHRASE
#
# DEMO_API_CREDENTIALS_ENABLED = FALSE
#
# WEEX_CASH_API_KEY
# WEEX_CASH_API_SECRET
# WEEX_CASH_API_PASSPHRASE
#
# NO AUTOMATIC CASH CREDENTIAL FALLBACK.
# NO MIXING OF INCOMPLETE CREDENTIAL GROUPS.
# ============================================================

def unit_8_select_credentials(
    config=None
):

    config = config or {}

    controls = config.get(

        "controls",

        {}
    )

    exchange = config.get(

        "exchange",

        {}
    )

    demo_credentials_enabled = controls.get(

        "DEMO_API_CREDENTIALS_ENABLED",

        exchange.get(

            "demo_api_credentials_enabled",

            os.getenv(

                "DEMO_API_CREDENTIALS_ENABLED",

                "TRUE"
            )
        )
    )

    demo_credentials_enabled = (

        unit_8_boolean(

            demo_credentials_enabled
        )
    )

    if demo_credentials_enabled:

        environment = "DEMO"

        names = (

            "WEEX_DEMO_API_KEY",

            "WEEX_DEMO_API_SECRET",

            "WEEX_DEMO_API_PASSPHRASE"
        )

    else:

        environment = "CASH"

        names = (

            "WEEX_CASH_API_KEY",

            "WEEX_CASH_API_SECRET",

            "WEEX_CASH_API_PASSPHRASE"
        )

    values = tuple(

        os.getenv(name, "").strip()

        for name in names
    )

    source = (

        "DEMO_EXPLICIT"

        if demo_credentials_enabled

        else "CASH_EXPLICIT"
    )

    # ========================================================
    # LEGACY DEMO CREDENTIAL COMPATIBILITY
    #
    # FALLBACK ONLY WHEN THE ENTIRE EXPLICIT
    # DEMO CREDENTIAL GROUP IS EMPTY.
    # ========================================================

    if demo_credentials_enabled and not any(values):

        names = (

            "WEEX_API_KEY",

            "WEEX_API_SECRET",

            "WEEX_API_PASSPHRASE"
        )

        values = tuple(

            os.getenv(name, "").strip()

            for name in names
        )

        source = "DEMO_LEGACY"

    if not all(values):

        raise RuntimeError(

            "UNIT 8 INCOMPLETE "

            + environment

            + " API CREDENTIAL GROUP"
        )

    key, secret, passphrase = values

    return {

        "api_key": key,

        "api_secret": secret,

        "api_passphrase": passphrase,

        "credential_environment":
            environment,

        "credential_source":
            source,
    }


# ============================================================
# 8.6 INDEPENDENT ACCOUNT CONTEXT
#
# ACCOUNT IDENTIFIER DOES NOT EXPOSE API KEY.
#
# SEPARATE CASH AND DEMO ACCOUNT IDENTITIES.
#
# USED BY:
#
# UNIT 8 ACCOUNT READING.
# UNIT 12 ENTRY EXECUTION.
# UNIT 13 TP EXECUTION.
# UNIT 14 PROTECTION EXECUTION.
# UNIT 15 REPORTING.
#
# NO QUALIFIED SIGNAL REQUIRED.
# ============================================================

def unit_8_account_context(
    config=None
):

    environment = (

        unit_8_execution_environment(

            config
        )
    )

    credentials = (

        unit_8_select_credentials(

            config
        )
    )

    endpoints = UNIT_8_ENDPOINTS[
        environment
    ]

    identity_material = (

        environment

        + ":"

        + credentials["api_key"]
    )

    account_id = hashlib.sha256(

        identity_material.encode("utf-8")

    ).hexdigest()[:32]

    return {

        "account_id":
            account_id,

        "execution_environment":
            environment,

        "credential_environment":

            credentials[
                "credential_environment"
            ],

        "credential_source":

            credentials[
                "credential_source"
            ],

        "api_key":

            credentials["api_key"],

        "api_secret":

            credentials["api_secret"],

        "api_passphrase":

            credentials["api_passphrase"],

        "base_url":
            UNIT_8_BASE_URL,

        "asset":
            endpoints["asset"],

        "balance_endpoint":
            endpoints["balance"],

        "position_endpoint":
            endpoints["positions"],
    }


# ============================================================
# 8.7 PUBLIC ACCOUNT CONTEXT
#
# REMOVE ALL PRIVATE CREDENTIALS BEFORE
# LOGGING OR PERSISTING ACCOUNT INFORMATION.
# ============================================================

def unit_8_public_account_context(
    context
):

    return {

        "account_id":

            context["account_id"],

        "execution_environment":

            context["execution_environment"],

        "credential_environment":

            context["credential_environment"],

        "credential_source":

            context["credential_source"],

        "asset":

            context["asset"],

        "base_url":

            context["base_url"],
    }


# ============================================================
# 8.8 WEEX RESPONSE DECODING
#
# PRESERVE ORIGINAL SUCCESS CODE HANDLING.
#
# DO NOT CONVERT AN EXCHANGE ERROR INTO
# AN EMPTY ACCOUNT OR EMPTY POSITION LIST.
# ============================================================

def unit_8_decode_response(
    payload
):

    if isinstance(payload, dict):

        code = payload.get("code")

        if code is not None:

            if str(code) not in (

                "0",

                "200",

                "00000"
            ):

                raise RuntimeError(

                    "UNIT 8 WEEX API CODE: "

                    + str(code)
                )

        if "data" in payload:

            data = payload["data"]

            if data is None:

                raise RuntimeError(

                    "UNIT 8 EMPTY EXCHANGE DATA"
                )

            return data

    if payload is None:

        raise RuntimeError(

            "UNIT 8 EMPTY EXCHANGE RESPONSE"
        )

    return payload


# ============================================================
# 8.9 INDEPENDENT AUTHENTICATED GET REQUEST
#
# ORIGINAL WORKING SIGNATURE METHOD.
#
# TIMESTAMP + GET + REQUEST PATH + QUERY
#
# NO DEMO-ONLY ENDPOINT WHITELIST.
# NO UNIT 7 VERSION REQUIREMENT.
# NO BOT_MODE REQUIREMENT.
#
# THIS FUNCTION DOES NOT SUBMIT ORDERS.
# ============================================================

def unit_8_signed_get(
    path,
    params=None,
    context=None
):

    if context is None:

        context = unit_8_account_context()

    if not str(path).startswith("/capi/"):

        raise ValueError(

            "UNIT 8 INVALID API PATH"
        )

    query = urllib.parse.urlencode(

        params or {}
    )

    target = path + (

        "?" + query

        if query

        else ""
    )

    timestamp = str(

        int(time.time() * 1000)
    )

    message = (

        timestamp

        + "GET"

        + target
    )

    signature = base64.b64encode(

        hmac.new(

            context["api_secret"].encode(
                "utf-8"
            ),

            message.encode("utf-8"),

            hashlib.sha256

        ).digest()

    ).decode("utf-8")

    request = urllib.request.Request(

        url=UNIT_8_BASE_URL + target,

        headers={

            "ACCESS-KEY":

                context["api_key"],

            "ACCESS-SIGN":

                signature,

            "ACCESS-PASSPHRASE":

                context["api_passphrase"],

            "ACCESS-TIMESTAMP":

                timestamp,

            "Content-Type":

                "application/json",

            "locale":

                "en-US",
        },

        method="GET"
    )

    try:

        with urllib.request.urlopen(

            request,

            timeout=UNIT_8_REQUEST_TIMEOUT

        ) as response:

            payload = json.loads(

                response.read().decode(
                    "utf-8"
                )
            )

    except urllib.error.HTTPError as exc:

        raise RuntimeError(

            "UNIT 8 WEEX HTTP "

            + str(exc.code)

        ) from exc

    except (

        urllib.error.URLError,

        TimeoutError,

        ValueError

    ) as exc:

        raise RuntimeError(

            "UNIT 8 WEEX REQUEST FAILED: "

            + type(exc).__name__

        ) from exc

    return unit_8_decode_response(

        payload
    )


# ============================================================
# 8.10 INDEPENDENT PUBLIC GET REQUEST
#
# MARKET CONTRACT SPECIFICATIONS.
# PUBLIC EXCHANGE INFORMATION.
#
# NO PRIVATE API CREDENTIALS REQUIRED.
# ============================================================

def unit_8_public_get(
    path,
    params=None
):

    if not str(path).startswith("/capi/"):

        raise ValueError(

            "UNIT 8 INVALID PUBLIC API PATH"
        )

    query = urllib.parse.urlencode(

        params or {}
    )

    target = path + (

        "?" + query

        if query

        else ""
    )

    request = urllib.request.Request(

        url=UNIT_8_BASE_URL + target,

        headers={

            "Accept":

                "application/json",

            "User-Agent":

                "WEEX-Account-Controller",
        },

        method="GET"
    )

    try:

        with urllib.request.urlopen(

            request,

            timeout=UNIT_8_REQUEST_TIMEOUT

        ) as response:

            payload = json.loads(

                response.read().decode(
                    "utf-8"
                )
            )

    except urllib.error.HTTPError as exc:

        raise RuntimeError(

            "UNIT 8 PUBLIC WEEX HTTP "

            + str(exc.code)

        ) from exc

    except (

        urllib.error.URLError,

        TimeoutError,

        ValueError

    ) as exc:

        raise RuntimeError(

            "UNIT 8 PUBLIC REQUEST FAILED: "

            + type(exc).__name__

        ) from exc

    return unit_8_decode_response(

        payload
    )


# ============================================================
# 8.11 INDEPENDENT RECORD NORMALIZATION
#
# ACCEPTS:
#
# LIST OF RECORDS.
# SINGLE RECORD.
# RECOGNIZED RECORD CONTAINER.
#
# DOES NOT TREAT UNKNOWN RESPONSE FORMAT
# AS AN EMPTY ACCOUNT.
# ============================================================

def unit_8_records(
    payload,
    container_keys,
    record_keys
):

    if isinstance(payload, list):

        records = payload

    elif isinstance(payload, dict):

        if any(

            key in payload

            for key in record_keys
        ):

            records = [payload]

        else:

            records = None

            for key in container_keys:

                if key in payload:

                    records = unit_8_records(

                        payload[key],

                        container_keys,

                        record_keys
                    )

                    break

            if records is None:

                raise RuntimeError(

                    "UNIT 8 UNKNOWN RECORD FORMAT"
                )

    else:

        raise RuntimeError(

            "UNIT 8 INVALID RECORD RESPONSE"
        )

    if not all(

        isinstance(record, dict)

        for record in records
    ):

        raise RuntimeError(

            "UNIT 8 INVALID RECORD CONTENT"
        )

    return records


# ============================================================
# 8.12 INDEPENDENT ACCOUNT BALANCE
#
# DEMO: SUSDT.
# CASH: USDT.
#
# NO QUALIFIED SIGNAL REQUIRED.
# NO UNIT 7 SIZING REQUIRED.
# NO POSITION-FLAT REQUIREMENT.
#
# ZERO BALANCE IS A VALID ACCOUNT RESPONSE.
# ============================================================

def unit_8_account_balance(
    context=None
):

    if context is None:

        context = unit_8_account_context()

    payload = unit_8_signed_get(

        path=context["balance_endpoint"],

        context=context
    )

    balances = unit_8_records(

        payload=payload,

        container_keys=(

            "balances",

            "assets",

            "list",

            "rows"
        ),

        record_keys=(

            "asset",

            "availableBalance"
        )
    )

    asset_name = context["asset"]

    matching = [

        record

        for record in balances

        if str(

            record.get("asset", "")

        ).strip().upper() == asset_name
    ]

    if len(matching) != 1:

        raise RuntimeError(

            "UNIT 8 ACCOUNT ASSET NOT UNIQUE: "

            + asset_name
        )

    asset = matching[0]

    available = unit_8_decimal(

        asset.get("availableBalance"),

        "AVAILABLE BALANCE",

        allow_zero=True
    )

    wallet_balance = None

    unrealized_pnl = None

    equity = None

    equity_source = None

    # ========================================================
    # WALLET BALANCE
    # ========================================================

    if asset.get("balance") is not None:

        wallet_balance = unit_8_decimal(

            asset["balance"],

            "WALLET BALANCE"
        )

    # ========================================================
    # UNREALIZED PROFIT OR LOSS
    # ========================================================

    raw_pnl = asset.get(

        "unrealizePnl",

        asset.get("unrealizedPnl")
    )

    if raw_pnl is not None:

        unrealized_pnl = unit_8_decimal(

            raw_pnl,

            "UNREALIZED PNL",

            allow_negative=True
        )

    # ========================================================
    # PREFER EXCHANGE-REPORTED EQUITY
    # ========================================================

    if asset.get("equity") is not None:

        equity = unit_8_decimal(

            asset["equity"],

            "ACCOUNT EQUITY",

            allow_negative=True
        )

        equity_source = (

            "WEEX_REPORTED_EQUITY"
        )

    elif (

        wallet_balance is not None

        and unrealized_pnl is not None
    ):

        equity = (

            wallet_balance

            + unrealized_pnl
        )

        equity_source = (

            "PROVISIONAL_BALANCE_PLUS_PNL"
        )

    # ========================================================
    # DO NOT INVENT EQUITY WHEN EXCHANGE
    # DOES NOT SUPPLY SUFFICIENT INFORMATION.
    # ========================================================

    return {

        "account_id":

            context["account_id"],

        "execution_environment":

            context["execution_environment"],

        "asset":

            asset_name,

        "available_balance":

            available,

        "wallet_balance":

            wallet_balance,

        "unrealized_pnl":

            unrealized_pnl,

        "account_equity":

            equity,

        "account_equity_source":

            equity_source,

        "balance_received":

            True,

        "received_time_ms":

            int(time.time() * 1000),

        "raw_asset":

            asset,
    }


# ============================================================
# 8.13 POSITION DIRECTION NORMALIZATION
#
# LONG AND SHORT REMAIN INDEPENDENT.
#
# NO DIRECTION INFERENCE FROM MARKET SIGNAL.
# NO DIRECTION INFERENCE FROM SYMBOL.
# ============================================================

def unit_8_position_direction(
    position
):

    for key in (

        "holdSide",

        "positionSide",

        "side",

        "direction"
    ):

        value = position.get(key)

        if value is None:

            continue

        normalized = str(

            value

        ).strip().upper()

        if normalized in (

            "LONG",

            "BUY"
        ):

            return "LONG"

        if normalized in (

            "SHORT",

            "SELL"
        ):

            return "SHORT"

    return "UNKNOWN"


# ============================================================
# 8.14 OPTIONAL POSITION NUMERIC FIELD
#
# MISSING VALUES REMAIN NONE.
#
# DO NOT INVENT ENTRY PRICE, LEVERAGE,
# MARGIN OR LIQUIDATION PRICE.
# ============================================================

def unit_8_position_number(
    position,
    keys,
    name,
    allow_negative=False
):

    for key in keys:

        value = position.get(key)

        if value is None or value == "":

            continue

        return unit_8_decimal(

            value,

            name,

            allow_zero=True,

            allow_negative=allow_negative
        )

    return None


# ============================================================
# 8.15 INDEPENDENT ACTIVE POSITION NORMALIZATION
#
# ACTUAL EXCHANGE POSITION QUANTITY.
# ACTUAL ENTRY PRICE.
# ACTUAL POSITION LEVERAGE.
# FRESH LIQUIDATION PRICE.
#
# ORIGINAL RAW POSITION RETAINED.
# ============================================================

def unit_8_normalize_position(
    position,
    context
):

    symbol = str(

        position.get("symbol") or ""

    ).strip().upper()

    size = unit_8_position_number(

        position,

        (

            "size",

            "positionAmt",

            "positionSize",

            "quantity"
        ),

        "POSITION SIZE",

        allow_negative=True
    )

    if size is None:

        raise RuntimeError(

            "UNIT 8 POSITION SIZE MISSING"
        )

    size = abs(size)

    if size == 0:

        return None

    if not symbol:

        raise RuntimeError(

            "UNIT 8 ACTIVE POSITION SYMBOL MISSING"
        )

    direction = unit_8_position_direction(

        position
    )

    entry_price = unit_8_position_number(

        position,

        (

            "entryPrice",

            "averageOpenPrice",

            "avgOpenPrice",

            "openPrice"
        ),

        "POSITION ENTRY PRICE"
    )

    leverage = unit_8_position_number(

        position,

        (

            "leverage",

            "lever"
        ),

        "POSITION LEVERAGE"
    )

    liquidation_price = unit_8_position_number(

        position,

        (

            "liquidationPrice",

            "liquidatePrice",

            "liqPrice",

            "liquidation_price"
        ),

        "LIQUIDATION PRICE"
    )

    margin = unit_8_position_number(

        position,

        (

            "positionMargin",

            "isolatedMargin",

            "margin"
        ),

        "POSITION MARGIN"
    )

    mark_price = unit_8_position_number(

        position,

        (

            "markPrice",

            "mark_price"
        ),

        "POSITION MARK PRICE"
    )

    unrealized_pnl = unit_8_position_number(

        position,

        (

            "unrealizePnl",

            "unrealizedPnl",

            "unrealizedProfit"
        ),

        "POSITION UNREALIZED PNL",

        allow_negative=True
    )

    return {

        "account_id":

            context["account_id"],

        "execution_environment":

            context["execution_environment"],

        "symbol":

            symbol,

        "order_symbol":

            symbol,

        "direction":

            direction,

        "side":

            direction,

        "size":

            size,

        "current_size":

            size,

        "quantity":

            size,

        "entry_price":

            entry_price,

        "leverage":

            leverage,

        "liquidation_price":

            liquidation_price,

        "position_margin":

            margin,

        "mark_price":

            mark_price,

        "unrealized_pnl":

            unrealized_pnl,

        "position_id":

            position.get(

                "positionId",

                position.get("id")
            ),

        "margin_mode":

            position.get(

                "marginMode",

                position.get("marginType")
            ),

        "raw_position":

            position,
    }


# ============================================================
# 8.16 INDEPENDENT ACCOUNT-WIDE POSITION READING
#
# ALL OPEN SYMBOLS.
# BOTH LONG AND SHORT.
#
# NO FILTERING TO THE CURRENT MARKET SYMBOL.
#
# EXISTING POSITIONS MUST REMAIN MANAGEABLE
# AFTER A SYMBOL CHANGE REQUEST.
# ============================================================

def unit_8_account_positions(
    context=None
):

    if context is None:

        context = unit_8_account_context()

    payload = unit_8_signed_get(

        path=context["position_endpoint"],

        context=context
    )

    records = unit_8_records(

        payload=payload,

        container_keys=(

            "positions",

            "positionList",

            "list",

            "rows"
        ),

        record_keys=(

            "symbol",

            "size",

            "positionAmt"
        )
    )

    active_positions = []

    for record in records:

        normalized = unit_8_normalize_position(

            position=record,

            context=context
        )

        if normalized is not None:

            active_positions.append(

                normalized
            )

    open_symbols = sorted({

        position["symbol"]

        for position in active_positions
    })

    long_positions = [

        position

        for position in active_positions

        if position["direction"] == "LONG"
    ]

    short_positions = [

        position

        for position in active_positions

        if position["direction"] == "SHORT"
    ]

    unknown_positions = [

        position

        for position in active_positions

        if position["direction"] == "UNKNOWN"
    ]

    position_count = len(

        active_positions
    )

    return {

        "account_id":

            context["account_id"],

        "execution_environment":

            context["execution_environment"],

        "positions":

            active_positions,

        "open_positions":

            active_positions,

        "open_position_count":

            position_count,

        "account_wide_open_positions":

            position_count,

        "open_position_symbols":

            open_symbols,

        "long_positions":

            long_positions,

        "short_positions":

            short_positions,

        "unknown_direction_positions":

            unknown_positions,

        "position_flat":

            position_count == 0,

        "positions_received":

            True,

        "received_time_ms":

            int(time.time() * 1000),
    }


# ============================================================
# 8.17 INDEPENDENT ACTIVE POSITION SELECTION
#
# SELECT BY ACTUAL ORDER SYMBOL AND SIDE.
#
# NO CUMULATIVE LONG / SHORT MIXING.
# NO GLOBAL ACTIVE POSITION OWNERSHIP.
#
# EXCHANGE POSITION SELECTION ONLY.
#
# E0 / B1-B5 VIRTUAL POSITION SELECTION
# REMAINS IN UNIT 13.
# ============================================================

def unit_8_select_active_positions(
    positions,
    order_symbol=None,
    direction=None
):

    if isinstance(positions, dict):

        positions = positions["open_positions"]

    selected = []

    if order_symbol is not None:

        order_symbol = str(

            order_symbol

        ).strip().upper()

    if direction is not None:

        direction = str(

            direction

        ).strip().upper()

    for position in positions:

        if order_symbol is not None:

            if position["symbol"] != order_symbol:

                continue

        if direction is not None:

            if position["direction"] != direction:

                continue

        if position["size"] <= 0:

            continue

        selected.append(position)

    return selected


# ============================================================
# 8.18 INDEPENDENT ACCOUNT SNAPSHOT
#
# BALANCE AND POSITION REQUESTS ARE
# INDEPENDENT OF EACH OTHER.
#
# BALANCE FAILURE DOES NOT PREVENT
# POSITION READING.
#
# POSITION FAILURE DOES NOT ERASE
# SUCCESSFUL BALANCE INFORMATION.
#
# NO FALSE EMPTY ACCOUNT REPORT.
# ============================================================

def unit_8_account_snapshot(
    config=None,
    context=None
):

    if context is None:

        context = unit_8_account_context(

            config
        )

    balance = None

    positions = None

    balance_error = None

    positions_error = None

    # ========================================================
    # BALANCE REQUEST
    # ========================================================

    try:

        balance = unit_8_account_balance(

            context=context
        )

    except Exception as exc:

        balance_error = str(exc)

    # ========================================================
    # POSITION REQUEST
    #
    # ALWAYS ATTEMPT EVEN IF BALANCE FAILED.
    # ========================================================

    try:

        positions = unit_8_account_positions(

            context=context
        )

    except Exception as exc:

        positions_error = str(exc)

    # ========================================================
    # CONSOLIDATED ACCOUNT SNAPSHOT
    # ========================================================

    return {

        "account":

            unit_8_public_account_context(

                context
            ),

        "account_id":

            context["account_id"],

        "execution_environment":

            context["execution_environment"],

        "asset":

            context["asset"],

        "balance":

            balance,

        "position_snapshot":

            positions,

        "available_balance": (

            balance["available_balance"]

            if balance is not None

            else None
        ),

        "account_equity": (

            balance["account_equity"]

            if balance is not None

            else None
        ),

        "account_equity_source": (

            balance["account_equity_source"]

            if balance is not None

            else None
        ),

        "open_positions": (

            positions["open_positions"]

            if positions is not None

            else None
        ),

        "open_position_count": (

            positions["open_position_count"]

            if positions is not None

            else None
        ),

        "open_position_symbols": (

            positions["open_position_symbols"]

            if positions is not None

            else None
        ),

        "position_flat": (

            positions["position_flat"]

            if positions is not None

            else None
        ),

        "balance_received":

            balance is not None,

        "positions_received":

            positions is not None,

        "balance_error":

            balance_error,

        "positions_error":

            positions_error,

        "received_time_ms":

            int(time.time() * 1000),
    }


# ============================================================
# 8.19 OPTIONAL ACCOUNT DIAGNOSTICS
#
# NO PRIVATE API CREDENTIAL LOGGING.
#
# NO REPORTING-BASED EXECUTION RESTRICTION.
# ============================================================

def unit_8_report_account(
    snapshot
):

    log(

        "UNIT 8 EXECUTION ENVIRONMENT = "

        + str(

            snapshot["execution_environment"]
        )
    )

    log(

        "UNIT 8 API CREDENTIAL SOURCE = "

        + str(

            snapshot["account"][
                "credential_source"
            ]
        )
    )

    log(

        "UNIT 8 AVAILABLE "

        + str(snapshot["asset"])

        + " = "

        + str(

            snapshot["available_balance"]
        )
    )

    log(

        "UNIT 8 ACCOUNT EQUITY = "

        + str(

            snapshot["account_equity"]
        )
    )

    log(

        "UNIT 8 ACCOUNT-WIDE OPEN POSITIONS = "

        + str(

            snapshot["open_position_count"]
        )
    )

    log(

        "UNIT 8 OPEN POSITION SYMBOLS = "

        + str(

            snapshot["open_position_symbols"]
        )
    )

    log(

        "UNIT 8 POSITION FLAT = "

        + str(

            snapshot["position_flat"]
        )
    )

    if snapshot["balance_error"]:

        log(

            "UNIT 8 BALANCE ERROR = "

            + snapshot["balance_error"]
        )

    if snapshot["positions_error"]:

        log(

            "UNIT 8 POSITIONS ERROR = "

            + snapshot["positions_error"]
        )


# ============================================================
# END COMPLETE UNIT 8 V11 - PART 1
#
# INDEPENDENT ACCOUNT COMMUNICATION.
# CASH / DEMO ENDPOINT SELECTION.
# INDEPENDENT API CREDENTIAL SELECTION.
# ACCOUNT-WIDE POSITION READING.
# INDEPENDENT LONG / SHORT POSITION SELECTION.
#
# NO ORDER SUBMISSION.
# NO LEVERAGE MUTATION.
# NO MANDATORY STARTUP EXECUTION.
# NO QUALIFIED SIGNAL REQUIREMENT.
# NO BOT_MODE DEPENDENCY.
#
# PART 2 STARTS AT ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 8 V11 - PART 2
#
# DYNAMIC CONTRACT SPECIFICATIONS
# UNIVERSAL SYMBOL SELECTION
# PERSISTENT SYMBOL SWITCHING
# INDEPENDENT SYMBOL DECISION EVENTS
#
# ZERO INDENTATION
# ============================================================


# ============================================================
# 8.20 CONTRACT AND SYMBOL CONSTANTS
# ============================================================

UNIT_8_CONTRACT_ENDPOINT = (
    "/capi/v3/market/exchangeInfo"
)

UNIT_8_SYMBOL_DB = (
    "/var/data/weex_symbol_switch.sqlite3"
)

UNIT_8_SYMBOL_LOCK = threading.RLock()


# ============================================================
# 8.21 INDEPENDENT MARKET SYMBOL NORMALIZATION
#
# FORMAT NORMALIZATION ONLY.
#
# NO EXCHANGE DIRECTORY VERIFICATION.
# NO API TRADING SYMBOL WHITELIST.
# NO HARDCODED CONTRACT SYMBOL.
# ============================================================

def unit_8_normalize_market_symbol(symbol):

    normalized = str(
        symbol or ""
    ).strip().upper()

    normalized = normalized.replace(
        "/", ""
    ).replace(
        "-", ""
    )

    if not re.fullmatch(
        r"[A-Z0-9]{1,30}USDT",
        normalized
    ):

        raise ValueError(
            "UNIT 8 INVALID MARKET SYMBOL"
        )

    return normalized


# ============================================================
# 8.22 UNIVERSAL MARKET / ORDER SYMBOL MAPPING
#
# DEMO_ENABLED = TRUE:
#
# BASE ASSET + SUSDT
#
# DEMO_ENABLED = FALSE:
#
# BASE ASSET + USDT
#
# NO DIRECTORY VERIFICATION.
# NO AUTOMATIC ALTERNATIVE SYMBOL.
# ============================================================

def unit_8_order_symbol(
    market_symbol,
    demo_enabled=True
):

    market = unit_8_normalize_market_symbol(
        market_symbol
    )

    demo_enabled = unit_8_boolean(
        demo_enabled
    )

    if demo_enabled:

        return market[:-4] + "SUSDT"

    return market


# ============================================================
# 8.23 REVERSE ORDER SYMBOL MAPPING
#
# USED FOR EXISTING POSITION MANAGEMENT.
#
# DEMO SYMBOL CONVERSION IS EXPLICIT.
#
# DO NOT INFER DEMO STATUS SOLELY FROM
# A SYMBOL ENDING WITH SUSDT.
# ============================================================

def unit_8_market_from_order_symbol(
    order_symbol,
    demo_symbol_enabled
):

    symbol = str(
        order_symbol or ""
    ).strip().upper()

    demo_symbol_enabled = unit_8_boolean(
        demo_symbol_enabled
    )

    if demo_symbol_enabled:

        if not symbol.endswith("SUSDT"):

            raise ValueError(
                "UNIT 8 INVALID DEMO ORDER SYMBOL"
            )

        market = symbol[:-5] + "USDT"

    else:

        market = symbol

    return unit_8_normalize_market_symbol(
        market
    )


# ============================================================
# 8.24 REQUESTED RENDER SYMBOL PAIR
#
# WEEX_SYMBOL:
# MARKET SYMBOL REQUEST.
#
# DEMO_ENABLED:
# ORDER SYMBOL MAPPING.
#
# CASH_ENABLED AND API CREDENTIAL SWITCH
# DO NOT MODIFY THE SYMBOL MAPPING.
# ============================================================

def unit_8_requested_symbol_pair(
    config=None
):

    config = config or {}

    exchange = config.get(
        "exchange", {}
    )

    controls = config.get(
        "controls", {}
    )

    requested_market = os.getenv(
        "WEEX_SYMBOL"
    )

    if requested_market is None:

        requested_market = exchange.get(
            "requested_market_symbol",
            exchange.get("market_symbol")
        )

    if not requested_market:

        raise ValueError(
            "UNIT 8 MARKET SYMBOL NOT CONFIGURED"
        )

    demo_enabled = controls.get(
        "DEMO_ENABLED",
        exchange.get(
            "demo_enabled",
            os.getenv(
                "DEMO_ENABLED",
                "TRUE"
            )
        )
    )

    demo_enabled = unit_8_boolean(
        demo_enabled
    )

    market = unit_8_normalize_market_symbol(
        requested_market
    )

    order = unit_8_order_symbol(
        market_symbol=market,
        demo_enabled=demo_enabled
    )

    return {

        "requested_market_symbol":
            market,

        "requested_order_symbol":
            order,

        "requested_demo_symbol":
            order,

        "demo_enabled":
            demo_enabled,

        "symbol_source":
            "RENDER_WEEX_SYMBOL",

        "mapping_source":
            "AUTOMATIC_SYMBOL_MAPPING",
    }


# ============================================================
# 8.25 DYNAMIC PRECISION STEP
#
# USE EXCHANGE PRECISION WHEN EXPLICIT
# QUANTITY OR PRICE INCREMENT IS ABSENT.
# ============================================================

def unit_8_precision_step(
    precision,
    name
):

    value = unit_8_decimal(
        precision,
        name,
        allow_zero=True
    )

    if value != value.to_integral_value():

        raise ValueError(
            "UNIT 8 NONINTEGER PRECISION: "
            + name
        )

    return Decimal("1").scaleb(
        -int(value)
    )


# ============================================================
# 8.26 DECIMAL STEP PRECISION
# ============================================================

def unit_8_step_precision(step):

    step = unit_8_decimal(
        step,
        "PRECISION STEP",
        allow_zero=False
    )

    exponent = step.normalize().as_tuple().exponent

    return max(
        0,
        -exponent
    )


# ============================================================
# 8.27 PUBLIC CONTRACT INFORMATION
#
# ORIGINAL WORKING WEEX V3 ENDPOINT.
#
# QUERY MARKET SYMBOL, NOT DEMO SYMBOL.
#
# NO PRIVATE API CREDENTIAL REQUIREMENT.
# NO ACCOUNT BALANCE REQUIREMENT.
# NO OPEN POSITION REQUIREMENT.
# ============================================================

def unit_8_public_contract_information(
    market_symbol
):

    market = unit_8_normalize_market_symbol(
        market_symbol
    )

    payload = unit_8_public_get(

        path=UNIT_8_CONTRACT_ENDPOINT,

        params={
            "symbol": market
        }
    )

    records = unit_8_records(

        payload=payload,

        container_keys=(
            "symbols",
            "contracts",
            "list",
            "rows"
        ),

        record_keys=(
            "symbol",
        )
    )

    matching = [

        record

        for record in records

        if str(
            record.get("symbol", "")
        ).strip().upper() == market
    ]

    if len(matching) != 1:

        raise RuntimeError(
            "UNIT 8 CONTRACT SPECIFICATIONS "
            "NOT AVAILABLE: "
            + market
        )

    return matching[0]


# ============================================================
# 8.28 OPTIONAL CONTRACT NUMERIC FIELD
#
# NO INVENTED EXCHANGE MINIMUM NOTIONAL.
# NO INVENTED FEE RATE.
# ============================================================

def unit_8_optional_contract_number(
    contract,
    names,
    label
):

    for name in names:

        value = contract.get(name)

        if value is None or value == "":

            continue

        return unit_8_decimal(
            value,
            label,
            allow_zero=True
        )

    return None


# ============================================================
# 8.29 NORMALIZE DYNAMIC CONTRACT SPECIFICATIONS
#
# PRESERVE ORIGINAL WORKING QUANTITY BASIS.
#
# QUANTITY BASIS = BASE ASSET.
# CONTRACT MULTIPLIER = 1.
#
# CONTRACT VALUE IS RETAINED SEPARATELY.
#
# DO NOT MULTIPLY BASE ASSET QUANTITY
# AGAIN BY CONTRACT VALUE.
# ============================================================

def unit_8_normalize_contract(
    market_symbol,
    selected
):

    market = unit_8_normalize_market_symbol(
        market_symbol
    )

    returned_symbol = str(
        selected.get("symbol", "")
    ).strip().upper()

    if returned_symbol != market:

        raise ValueError(
            "UNIT 8 CONTRACT SYMBOL MISMATCH"
        )

    quote_asset = str(
        selected.get("quoteAsset", "")
    ).strip().upper()

    if quote_asset != "USDT":

        raise ValueError(
            "UNIT 8 CONTRACT QUOTE ASSET "
            "NOT SUPPORTED BY LINEAR USDT SIZING"
        )

    # --------------------------------------------------------
    # QUANTITY STEP
    # --------------------------------------------------------

    if selected.get("size_increment") is not None:

        quantity_step = unit_8_decimal(

            selected["size_increment"],

            "QUANTITY STEP",

            allow_zero=False
        )

        quantity_step_source = (
            "WEEX_SIZE_INCREMENT"
        )

    else:

        quantity_step = unit_8_precision_step(

            selected["quantityPrecision"],

            "QUANTITY PRECISION"
        )

        quantity_step_source = (
            "WEEX_QUANTITY_PRECISION"
        )

    # --------------------------------------------------------
    # PRICE STEP
    # --------------------------------------------------------

    if selected.get("tick_size") is not None:

        price_step = unit_8_decimal(

            selected["tick_size"],

            "PRICE STEP",

            allow_zero=False
        )

        price_step_source = (
            "WEEX_TICK_SIZE"
        )

    else:

        price_step = unit_8_precision_step(

            selected["pricePrecision"],

            "PRICE PRECISION"
        )

        price_step_source = (
            "WEEX_PRICE_PRECISION"
        )

    # --------------------------------------------------------
    # MINIMUM QUANTITY
    # --------------------------------------------------------

    minimum_quantity = unit_8_decimal(

        selected["minOrderSize"],

        "MINIMUM ORDER QUANTITY",

        allow_zero=False
    )

    # --------------------------------------------------------
    # ORIGINAL CONTRACT VALUE
    # --------------------------------------------------------

    contract_value = unit_8_decimal(

        selected["contractVal"],

        "CONTRACT VALUE",

        allow_zero=False
    )

    # --------------------------------------------------------
    # OPTIONAL MINIMUM NOTIONAL
    # --------------------------------------------------------

    minimum_notional = (
        unit_8_optional_contract_number(

            selected,

            (
                "minNotional",
                "minimumNotional",
                "minOrderValue"
            ),

            "MINIMUM NOTIONAL"
        )
    )

    # --------------------------------------------------------
    # OPTIONAL MAXIMUM QUANTITY
    # --------------------------------------------------------

    maximum_quantity = (
        unit_8_optional_contract_number(

            selected,

            (
                "maxOrderSize",
                "maxOrderQty",
                "maximumQuantity"
            ),

            "MAXIMUM ORDER QUANTITY"
        )
    )

    # --------------------------------------------------------
    # OPTIONAL EXCHANGE FEE INFORMATION
    #
    # RAW VALUES RETAINED.
    #
    # NO AUTOMATIC PERCENTAGE CONVERSION
    # UNTIL FIELD UNITS ARE ESTABLISHED.
    # --------------------------------------------------------

    fee_fields = {

        key: selected[key]

        for key in (

            "takerFeeRate",

            "makerFeeRate",

            "takerFee",

            "makerFee"
        )

        if selected.get(key) is not None
    }

    # --------------------------------------------------------
    # COMPLETE CONTRACT SPECIFICATIONS
    # --------------------------------------------------------

    return {

        "symbol":
            market,

        "market_symbol":
            market,

        "specifications_symbol":
            market,

        "base_asset":

            selected.get(
                "baseAsset",
                market[:-4]
            ),

        "quote_asset":
            quote_asset,

        "quantity_step":
            quantity_step,

        "quantity_precision":

            unit_8_step_precision(
                quantity_step
            ),

        "quantity_step_source":
            quantity_step_source,

        "minimum_quantity":
            minimum_quantity,

        "maximum_quantity":
            maximum_quantity,

        "price_step":
            price_step,

        "price_precision":

            unit_8_step_precision(
                price_step
            ),

        "price_step_source":
            price_step_source,

        "contract_value":
            contract_value,

        "contract_multiplier":
            Decimal("1"),

        "quantity_unit":
            "BASE_ASSET",

        "quantity_basis":
            "BASE_ASSET",

        "minimum_notional":

            minimum_notional

            if minimum_notional is not None

            else Decimal("0"),

        "minimum_notional_reported":

            minimum_notional is not None,

        "minimum_notional_source": (

            "WEEX_CONTRACT_INFORMATION"

            if minimum_notional is not None

            else "NOT_REPORTED"
        ),

        "raw_fee_fields":
            fee_fields,

        "taker_fee_rate":
            None,

        "maker_fee_rate":
            None,

        "symbol_specifications_confirmed":
            True,

        "specification_source":
            "WEEX_PUBLIC_EXCHANGE_INFO",

        "received_time_ms":

            int(time.time() * 1000),

        "raw_contract":
            selected,
    }


# ============================================================
# 8.30 INDEPENDENT CONTRACT SPECIFICATION LOADER
#
# NO GLOBAL CONFIGURATION MUTATION.
# NO GLOBAL READINESS REQUIREMENT.
#
# EXISTING POSITIONS CAN REQUEST THEIR OWN
# CONTRACT SPECIFICATIONS INDEPENDENTLY.
# ============================================================

def unit_8_contract_specifications(
    market_symbol
):

    selected = (
        unit_8_public_contract_information(
            market_symbol
        )
    )

    return unit_8_normalize_contract(

        market_symbol=market_symbol,

        selected=selected
    )


# ============================================================
# 8.31 INDEPENDENT MULTI-SYMBOL CONTRACT LOADER
#
# ONE FAILED SYMBOL DOES NOT PREVENT
# LOADING OTHER ACTIVE SYMBOLS.
# ============================================================

def unit_8_load_contracts(
    market_symbols
):

    contracts = {}

    errors = {}

    for requested_symbol in market_symbols:

        symbol = str(
            requested_symbol
        ).strip().upper()

        if symbol in contracts:

            continue

        try:

            contract = (
                unit_8_contract_specifications(
                    symbol
                )
            )

            contracts[
                contract["market_symbol"]
            ] = contract

        except Exception as exc:

            errors[symbol] = str(exc)

    return {

        "contracts":
            contracts,

        "contract_errors":
            errors,

        "loaded_symbols":

            sorted(contracts.keys()),

        "failed_symbols":

            sorted(errors.keys()),
    }


# ============================================================
# 8.32 CONTRACT SPECIFICATION HANDOVER
#
# OPTIONAL CONFIGURATION UPDATE FOR
# DOWNSTREAM UNITS.
#
# NEVER RETAIN PREVIOUS SYMBOL PRECISION
# UNDER A NEW MARKET SYMBOL.
# ============================================================

def unit_8_apply_contract_specifications(
    config,
    contract
):

    exchange = config.get(
        "exchange", {}
    )

    active_market = exchange.get(
        "market_symbol",
        config.get("market_symbol")
    )

    if active_market is not None:

        active_market = (
            unit_8_normalize_market_symbol(
                active_market
            )
        )

        if contract["market_symbol"] != active_market:

            raise ValueError(
                "UNIT 8 CONTRACT HANDOVER "
                "SYMBOL MISMATCH"
            )

    precision = {

        "specifications_symbol":

            contract["market_symbol"],

        "quantity_step":

            contract["quantity_step"],

        "minimum_quantity":

            contract["minimum_quantity"],

        "maximum_quantity":

            contract["maximum_quantity"],

        "quantity_precision":

            contract["quantity_precision"],

        "price_step":

            contract["price_step"],

        "price_precision":

            contract["price_precision"],

        "contract_multiplier":

            contract["contract_multiplier"],

        "contract_value":

            contract["contract_value"],

        "minimum_notional":

            contract["minimum_notional"],

        "minimum_notional_reported":

            contract["minimum_notional_reported"],

        "quantity_basis":

            contract["quantity_basis"],

        "symbol_specifications_confirmed":

            True,
    }

    config["market_precision"] = precision

    return precision


# ============================================================
# 8.33 PERSISTENT SYMBOL DATABASE
#
# PRESERVE ORIGINAL DATABASE NAME.
#
# PRESERVE ORIGINAL SYMBOL_SWITCH TABLE.
#
# PRESERVE ORIGINAL SYMBOL_EVENTS TABLE.
#
# ADD ACCOUNT-SPECIFIC SYMBOL STATE.
#
# NO AUTOMATIC DATABASE DELETION.
# NO LOSS OF EXISTING SYMBOL HISTORY.
# ============================================================

def unit_8_symbol_switch_db():

    directory = os.path.dirname(
        UNIT_8_SYMBOL_DB
    )

    os.makedirs(
        directory,
        exist_ok=True
    )

    db = sqlite3.connect(

        UNIT_8_SYMBOL_DB,

        timeout=30,

        isolation_level=None
    )

    db.row_factory = sqlite3.Row

    db.execute(
        "PRAGMA busy_timeout=30000"
    )

    db.execute(
        "PRAGMA journal_mode=WAL"
    )

    # --------------------------------------------------------
    # ORIGINAL UNIT 2 COMPATIBILITY TABLE
    # --------------------------------------------------------

    db.execute("""
        CREATE TABLE IF NOT EXISTS symbol_switch (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            active_market TEXT NOT NULL,
            active_demo TEXT NOT NULL,
            queued_market TEXT,
            queued_demo TEXT,
            updated_at TEXT NOT NULL
        )
    """)

    # --------------------------------------------------------
    # ORIGINAL PERSISTENT SYMBOL EVENT QUEUE
    # --------------------------------------------------------

    db.execute("""
        CREATE TABLE IF NOT EXISTS symbol_events (
            event_id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_type TEXT NOT NULL,
            message TEXT NOT NULL,
            delivered INTEGER NOT NULL DEFAULT 0
        )
    """)

    # --------------------------------------------------------
    # ACCOUNT-SPECIFIC SYMBOL STATE
    #
    # CASH AND DEMO STATES REMAIN SEPARATE.
    # --------------------------------------------------------

    db.execute("""
        CREATE TABLE IF NOT EXISTS unit8_account_symbols (
            account_id TEXT PRIMARY KEY,
            execution_environment TEXT NOT NULL,
            active_market TEXT,
            active_order TEXT,
            queued_market TEXT,
            queued_order TEXT,
            requested_market TEXT,
            requested_order TEXT,
            decision_status TEXT,
            updated_at TEXT NOT NULL
        )
    """)

    # --------------------------------------------------------
    # ACCOUNT-SPECIFIC DECISION HISTORY
    # --------------------------------------------------------

    db.execute("""
        CREATE TABLE IF NOT EXISTS unit8_symbol_decisions (
            decision_id INTEGER PRIMARY KEY AUTOINCREMENT,
            account_id TEXT NOT NULL,
            execution_environment TEXT NOT NULL,
            event_type TEXT NOT NULL,
            requested_market TEXT,
            requested_order TEXT,
            active_market TEXT,
            active_order TEXT,
            message TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    return db


# ============================================================
# 8.34 CURRENT PERSISTENT SYMBOL STATE
#
# READ ONLY.
#
# NO SIGNAL REQUIREMENT.
# NO EXCHANGE REQUEST.
# ============================================================

def unit_8_read_symbol_state(
    account_id
):

    db = unit_8_symbol_switch_db()

    try:

        row = db.execute("""

            SELECT *

            FROM unit8_account_symbols

            WHERE account_id = ?

        """, (

            account_id,

        )).fetchone()

        if row is None:

            return None

        return dict(row)

    finally:

        db.close()


# ============================================================
# 8.35 ORIGINAL SYMBOL STATE READER
#
# USED ONLY FOR CONTROLLED LEGACY MIGRATION.
#
# DOES NOT AUTOMATICALLY ASSIGN ORIGINAL
# DEMO STATE TO A CASH ACCOUNT.
# ============================================================

def unit_8_read_legacy_symbol_state(
    db
):

    row = db.execute("""

        SELECT
            active_market,
            active_demo,
            queued_market,
            queued_demo,
            updated_at

        FROM symbol_switch

        WHERE id = 1

    """).fetchone()

    if row is None:

        return None

    if not row["active_market"]:

        return None

    if not row["active_demo"]:

        return None

    return dict(row)


# ============================================================
# 8.36 INITIAL SYMBOL STATE
#
# PRIORITY:
#
# 1. EXISTING ACCOUNT-SPECIFIC STATE.
# 2. UNAMBIGUOUS EXISTING EXCHANGE POSITION.
# 3. COMPATIBLE LEGACY DEMO STATE.
# 4. REQUESTED SYMBOL WHEN ACCOUNT IS FLAT.
#
# NO FALSE FLAT ASSUMPTION.
# ============================================================

def unit_8_initial_symbol_state(
    db,
    context,
    requested,
    positions,
    positions_received
):

    account_id = context["account_id"]

    environment = context[
        "execution_environment"
    ]

    active_market = None

    active_order = None

    source = "UNINITIALIZED"

    if positions_received:

        if isinstance(positions, dict):

            positions = positions[
                "open_positions"
            ]

        open_symbols = sorted({

            str(
                position["symbol"]
            ).strip().upper()

            for position in positions

            if unit_8_decimal(
                position["size"],
                "POSITION SIZE"
            ) > 0
        })

        # ----------------------------------------------------
        # EXISTING POSITION ADOPTION
        # ----------------------------------------------------

        if len(open_symbols) == 1:

            active_order = open_symbols[0]

            if environment == "DEMO":

                if active_order.endswith("SUSDT"):

                    active_market = (
                        unit_8_market_from_order_symbol(

                            active_order,

                            True
                        )
                    )

                else:

                    active_market = (
                        unit_8_normalize_market_symbol(
                            active_order
                        )
                    )

            else:

                active_market = (
                    unit_8_normalize_market_symbol(
                        active_order
                    )
                )

            source = (
                "EXISTING_EXCHANGE_POSITION"
            )

        # ----------------------------------------------------
        # MULTIPLE EXISTING SYMBOLS
        #
        # DO NOT INVENT A SINGLE ACTIVE SYMBOL.
        #
        # ALL EXISTING POSITIONS REMAIN
        # AVAILABLE TO UNIT 13 AND UNIT 14.
        # ----------------------------------------------------

        elif len(open_symbols) > 1:

            source = (
                "MULTIPLE_EXISTING_SYMBOLS"
            )

        # ----------------------------------------------------
        # ACCOUNT FLAT
        # ----------------------------------------------------

        else:

            active_market = requested[
                "requested_market_symbol"
            ]

            active_order = requested[
                "requested_order_symbol"
            ]

            source = (
                "REQUESTED_SYMBOL_INITIALIZED"
            )

    # --------------------------------------------------------
    # LEGACY DEMO STATE
    #
    # ONLY ADOPT WHEN THE ORIGINAL ACTIVE
    # SYMBOL IS PRESENT IN THE CURRENT
    # AUTHENTICATED ACCOUNT POSITIONS.
    # --------------------------------------------------------

    if (

        active_market is None

        and environment == "DEMO"

        and positions_received

        and positions
    ):

        legacy = unit_8_read_legacy_symbol_state(
            db
        )

        if legacy is not None:

            matching = [

                position

                for position in positions

                if position["symbol"]
                == legacy["active_demo"]
            ]

            if matching:

                active_market = legacy[
                    "active_market"
                ]

                active_order = legacy[
                    "active_demo"
                ]

                source = (
                    "MATCHING_LEGACY_DEMO_STATE"
                )

    now = datetime.now(
        timezone.utc
    ).isoformat()

    db.execute("""

        INSERT INTO unit8_account_symbols (
            account_id,
            execution_environment,
            active_market,
            active_order,
            queued_market,
            queued_order,
            requested_market,
            requested_order,
            decision_status,
            updated_at
        )

        VALUES (?, ?, ?, ?, NULL, NULL,
                NULL, NULL, ?, ?)

    """, (

        account_id,

        environment,

        active_market,

        active_order,

        source,

        now
    ))

    return {

        "account_id":
            account_id,

        "execution_environment":
            environment,

        "active_market":
            active_market,

        "active_order":
            active_order,

        "queued_market":
            None,

        "queued_order":
            None,

        "requested_market":
            None,

        "requested_order":
            None,

        "decision_status":
            source,

        "updated_at":
            now,
    }


# ============================================================
# 8.37 PERSISTENT SYMBOL DECISION EVENT
#
# INSERT EVENT WITHIN THE SAME TRANSACTION
# AS THE SYMBOL STATE CHANGE.
#
# TELEGRAM DELIVERY OCCURS AFTER COMMIT.
#
# NO REPEATED EVENT FOR IDENTICAL STATE.
# ============================================================

def unit_8_symbol_event(
    db,
    context,
    event_type,
    requested_market,
    requested_order,
    active_market,
    active_order,
    message
):

    now = datetime.now(
        timezone.utc
    ).isoformat()

    db.execute("""

        INSERT INTO unit8_symbol_decisions (
            account_id,
            execution_environment,
            event_type,
            requested_market,
            requested_order,
            active_market,
            active_order,
            message,
            created_at
        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)

    """, (

        context["account_id"],

        context["execution_environment"],

        event_type,

        requested_market,

        requested_order,

        active_market,

        active_order,

        message,

        now
    ))

    db.execute("""

        INSERT INTO symbol_events (
            event_type,
            message,
            delivered
        )

        VALUES (?, ?, 0)

    """, (

        event_type,

        message
    ))


# ============================================================
# 8.38 ORIGINAL UNIT 2 SYMBOL TABLE SYNCHRONIZATION
#
# MAINTAIN ORIGINAL ACTIVE_MARKET /
# ACTIVE_DEMO INTERFACE.
#
# ACCOUNT-SPECIFIC STATE REMAINS AUTHORITATIVE.
#
# LEGACY ACTIVE_DEMO COLUMN NOW REPRESENTS
# THE SELECTED ORDER SYMBOL.
# ============================================================

def unit_8_sync_legacy_symbol_state(
    db,
    active_market,
    active_order,
    queued_market,
    queued_order
):

    now = datetime.now(
        timezone.utc
    ).isoformat()

    db.execute("""

        INSERT INTO symbol_switch (
            id,
            active_market,
            active_demo,
            queued_market,
            queued_demo,
            updated_at
        )

        VALUES (1, ?, ?, ?, ?, ?)

        ON CONFLICT(id) DO UPDATE SET

            active_market =
                excluded.active_market,

            active_demo =
                excluded.active_demo,

            queued_market =
                excluded.queued_market,

            queued_demo =
                excluded.queued_demo,

            updated_at =
                excluded.updated_at

    """, (

        active_market or "",

        active_order or "",

        queued_market,

        queued_order,

        now
    ))


# ============================================================
# 8.39 COMPLETE PERSISTENT SYMBOL SWITCH
#
# RECEIVE REQUEST.
#
# NORMALIZE SYMBOL.
#
# CHECK ACTUAL ACCOUNT OCCUPANCY.
#
# ACCEPT OR QUEUE.
#
# PERSIST STATE AND DECISION EVENT.
#
# NO DIRECTORY VERIFICATION.
# NO API TRADING SYMBOL WHITELIST.
# NO UNIT 7 READINESS REQUIREMENT.
#
# EXCHANGE ORDER COMPATIBILITY IS NOT
# CLAIMED BY SYMBOL ACCEPTANCE.
# ============================================================

def unit_8_symbol_switch(
    config,
    context,
    position_snapshot,
    pending_entry_orders=None
):

    requested = unit_8_requested_symbol_pair(
        config
    )

    requested_market = requested[
        "requested_market_symbol"
    ]

    requested_order = requested[
        "requested_order_symbol"
    ]

    requested_pair = (

        requested_market,

        requested_order
    )

    # --------------------------------------------------------
    # ACTUAL POSITION INFORMATION
    # --------------------------------------------------------

    positions_received = False

    positions = None

    position_flat = None

    if position_snapshot is not None:

        positions_received = bool(

            position_snapshot.get(
                "positions_received",
                False
            )
        )

        positions = position_snapshot.get(
            "open_positions"
        )

        if positions_received:

            if positions is None:

                positions_received = False

            else:

                position_flat = (
                    len(positions) == 0
                )

    # --------------------------------------------------------
    # OUTSTANDING ENTRY ORDER INFORMATION
    #
    # NONE MEANS UNKNOWN, NOT ZERO.
    # --------------------------------------------------------

    pending_count = None

    if pending_entry_orders is not None:

        if isinstance(
            pending_entry_orders,
            (list, tuple)
        ):

            pending_count = len(
                pending_entry_orders
            )

        else:

            count = unit_8_decimal(

                pending_entry_orders,

                "PENDING ENTRY ORDER COUNT"
            )

            if count != count.to_integral_value():

                raise ValueError(
                    "UNIT 8 INVALID PENDING ORDER COUNT"
                )

            pending_count = int(count)

    # --------------------------------------------------------
    # SYMBOL SWITCH OCCUPANCY
    # --------------------------------------------------------

    account_occupied = (

        position_flat is False

        or (

            pending_count is not None

            and pending_count > 0
        )
    )

    account_state_known = (

        positions_received

        and pending_count is not None
    )

    switch_available = (

        account_state_known

        and not account_occupied
    )

    # --------------------------------------------------------
    # PERSISTENT TRANSACTION
    # --------------------------------------------------------

    with UNIT_8_SYMBOL_LOCK:

        db = unit_8_symbol_switch_db()

        try:

            db.execute(
                "BEGIN IMMEDIATE"
            )

            row = db.execute("""

                SELECT *

                FROM unit8_account_symbols

                WHERE account_id = ?

            """, (

                context["account_id"],

            )).fetchone()

            if row is None:

                # Do not initialize a new active
                # symbol from an apparently flat
                # account while pending orders
                # remain unresolved.

                initialization_received = (

                    positions_received

                    and (

                        position_flat is False

                        or switch_available
                    )
                )

                state = unit_8_initial_symbol_state(

                    db=db,

                    context=context,

                    requested=requested,

                    positions=positions,

                    positions_received=(
                        initialization_received
                    )
                )

            else:

                state = dict(row)

            # ------------------------------------------------
            # PREVIOUS ACTIVE AND QUEUED STATE
            # ------------------------------------------------

            active_market = state[
                "active_market"
            ]

            active_order = state[
                "active_order"
            ]

            queued_market = state[
                "queued_market"
            ]

            queued_order = state[
                "queued_order"
            ]

            previous_active = (

                active_market,

                active_order
            )

            previous_queue = (

                queued_market,

                queued_order
            )

            previous_request = (

                state["requested_market"],

                state["requested_order"]
            )

            previous_status = state[
                "decision_status"
            ]

            status = "UNCHANGED"

            reason = "ACTIVE_SYMBOL_RETAINED"

            message = None

            event_type = None

            # ------------------------------------------------
            # REQUEST MATCHES CURRENT ACTIVE SYMBOL
            #
            # CANCEL AN OBSOLETE QUEUED REQUEST.
            # ------------------------------------------------

            if requested_pair == previous_active:

                queued_market = None

                queued_order = None

                if previous_queue != (None, None):

                    status = "QUEUE_CANCELLED"

                    reason = (
                        "REQUEST_RETURNED_TO_ACTIVE_SYMBOL"
                    )

                    event_type = "SYMBOL_QUEUE_CANCELLED"

                    message = (

                        f"{requested_market} retained. "

                        "Previous symbol change cancelled."
                    )

                elif previous_request == (None, None):

                    status = "ACCEPTED"

                    reason = (
                        "INITIAL_ACTIVE_SYMBOL_RECORDED"
                    )

                    event_type = "SYMBOL_ACCEPTED"

                    message = (

                        f"{requested_market} selected. "

                        f"Order symbol: {requested_order}."
                    )

            # ------------------------------------------------
            # REQUEST DIFFERS AND ACCOUNT IS FLAT
            # ------------------------------------------------

            elif switch_available:

                active_market = requested_market

                active_order = requested_order

                queued_market = None

                queued_order = None

                status = "ACCEPTED"

                reason = (
                    "SYMBOL_SELECTION_APPLIED"
                )

                event_type = "SYMBOL_ACCEPTED"

                message = (

                    f"{requested_market} selected. "

                    f"Order symbol: {requested_order}."
                )

            # ------------------------------------------------
            # EXISTING POSITION OR PENDING ENTRY
            #
            # QUEUE THE LATEST REQUEST.
            # ------------------------------------------------

            elif account_occupied:

                queued_market = requested_market

                queued_order = requested_order

                status = "QUEUED"

                reason = (

                    "EXISTING_POSITION"

                    if position_flat is False

                    else "PENDING_ENTRY_ORDER"
                )

                event_type = "SYMBOL_QUEUED"

                message = (

                    f"{requested_market} queued. "

                    f"Active symbol: "

                    f"{active_market or 'existing positions'}. "

                    f"Reason: {reason}."
                )

            # ------------------------------------------------
            # ACCOUNT STATE UNKNOWN
            #
            # DO NOT APPLY A NEW SYMBOL BASED
            # ON FAILED ACCOUNT REQUESTS.
            #
            # EXISTING POSITION MANAGEMENT
            # IS NOT DISABLED BY THIS STATUS.
            # ------------------------------------------------

            else:

                queued_market = requested_market

                queued_order = requested_order

                status = "QUEUED"

                reason = (
                    "ACCOUNT_STATE_NOT_YET_AVAILABLE"
                )

                event_type = "SYMBOL_QUEUED"

                message = (

                    f"{requested_market} queued. "

                    "Awaiting account position and "

                    "pending entry information."
                )

            # ------------------------------------------------
            # DETECT ACTUAL STATE CHANGE
            # ------------------------------------------------

            active_changed = (

                previous_active

                != (

                    active_market,

                    active_order
                )
            )

            queue_changed = (

                previous_queue

                != (

                    queued_market,

                    queued_order
                )
            )

            request_changed = (

                previous_request

                != requested_pair
            )

            decision_changed = (

                active_changed

                or queue_changed

                or request_changed
            )

            # ------------------------------------------------
            # PERSIST CURRENT SYMBOL STATE
            # ------------------------------------------------

            now = datetime.now(
                timezone.utc
            ).isoformat()

            db.execute("""

                UPDATE unit8_account_symbols

                SET

                    active_market = ?,

                    active_order = ?,

                    queued_market = ?,

                    queued_order = ?,

                    requested_market = ?,

                    requested_order = ?,

                    decision_status = ?,

                    updated_at = ?

                WHERE account_id = ?

            """, (

                active_market,

                active_order,

                queued_market,

                queued_order,

                requested_market,

                requested_order,

                status,

                now,

                context["account_id"]
            ))

            # ------------------------------------------------
            # UPDATE ORIGINAL UNIT 2 COMPATIBILITY
            # ------------------------------------------------

            unit_8_sync_legacy_symbol_state(

                db=db,

                active_market=active_market,

                active_order=active_order,

                queued_market=queued_market,

                queued_order=queued_order
            )

            # ------------------------------------------------
            # RECORD ONE EVENT PER STATE CHANGE
            # ------------------------------------------------

            event_created = False

            if (

                decision_changed

                and event_type is not None

                and message is not None
            ):

                unit_8_symbol_event(

                    db=db,

                    context=context,

                    event_type=event_type,

                    requested_market=(
                        requested_market
                    ),

                    requested_order=(
                        requested_order
                    ),

                    active_market=active_market,

                    active_order=active_order,

                    message=message
                )

                event_created = True

            db.execute(
                "COMMIT"
            )

            # ------------------------------------------------
            # COMPLETE SYMBOL SWITCH RESULT
            # ------------------------------------------------

            return {

                "account_id":

                    context["account_id"],

                "execution_environment":

                    context[
                        "execution_environment"
                    ],

                "active_market_symbol":

                    active_market,

                "active_order_symbol":

                    active_order,

                "active_demo_symbol":

                    active_order,

                "requested_market_symbol":

                    requested_market,

                "requested_order_symbol":

                    requested_order,

                "queued_market_symbol":

                    queued_market,

                "queued_order_symbol":

                    queued_order,

                "queued_demo_symbol":

                    queued_order,

                "position_flat":

                    position_flat,

                "positions_received":

                    positions_received,

                "pending_entry_order_count":

                    pending_count,

                "account_occupied":

                    account_occupied,

                "account_state_known":

                    account_state_known,

                "active_symbol_changed":

                    active_changed,

                "symbol_change_queued":

                    queued_market is not None,

                "decision_changed":

                    decision_changed,

                "decision_event_created":

                    event_created,

                "previous_status":

                    previous_status,

                "status":

                    status,

                "reason":

                    reason,

                "message":

                    message

                    if event_created

                    else None,

                "symbol_selection_source":

                    "PERSISTENT_ACCOUNT_SYMBOL_STATE",
            }

        except Exception:

            if db.in_transaction:

                db.execute(
                    "ROLLBACK"
                )

            raise

        finally:

            db.close()


# ============================================================
# 8.40 APPLY ACTIVE SYMBOL TO CURRENT CONFIGURATION
#
# ONLY ACTIVE SYMBOL IS USED FOR NEW
# ENTRY ANALYSIS AND ORDER PREPARATION.
#
# REQUESTED AND QUEUED SYMBOLS REMAIN
# SEPARATELY AVAILABLE.
#
# NO OLD CONTRACT PRECISION CARRYOVER.
# ============================================================

def unit_8_apply_symbol_state(
    config,
    symbol_state
):

    exchange = config.setdefault(
        "exchange", {}
    )

    previous_market = exchange.get(
        "market_symbol"
    )

    active_market = symbol_state[
        "active_market_symbol"
    ]

    active_order = symbol_state[
        "active_order_symbol"
    ]

    exchange.update({

        "market_symbol":

            active_market,

        "active_market_symbol":

            active_market,

        "order_symbol":

            active_order,

        "active_order_symbol":

            active_order,

        "demo_order_symbol":

            active_order,

        "requested_market_symbol":

            symbol_state[
                "requested_market_symbol"
            ],

        "requested_order_symbol":

            symbol_state[
                "requested_order_symbol"
            ],

        "requested_demo_symbol":

            symbol_state[
                "requested_order_symbol"
            ],

        "queued_market_symbol":

            symbol_state[
                "queued_market_symbol"
            ],

        "queued_order_symbol":

            symbol_state[
                "queued_order_symbol"
            ],

        "queued_demo_symbol":

            symbol_state[
                "queued_order_symbol"
            ],

        "symbol_switch_requested":

            symbol_state[
                "symbol_change_queued"
            ],

        "symbol_switch_status":

            symbol_state["status"],

        "active_symbol_source":

            "PERSISTENT_ACCOUNT_SYMBOL_STATE",
    })

    config["market_symbol"] = active_market

    config["active_market_symbol"] = active_market

    config["order_symbol"] = active_order

    config["active_order_symbol"] = active_order

    config["demo_order_symbol"] = active_order

    # --------------------------------------------------------
    # REMOVE STALE CONTRACT SPECIFICATIONS
    # --------------------------------------------------------

    if previous_market != active_market:

        config["market_precision"] = {

            "specifications_symbol":
                active_market,

            "quantity_step":
                None,

            "minimum_quantity":
                None,

            "price_step":
                None,

            "contract_multiplier":
                None,

            "contract_value":
                None,

            "symbol_specifications_confirmed":
                False,
        }

    return config


# ============================================================
# 8.41 INDEPENDENT EXISTING POSITION SYMBOL MAP
#
# EACH EXISTING POSITION RETAINS ITS ACTUAL
# EXCHANGE ORDER SYMBOL.
#
# NO REPLACEMENT WITH NEW RENDER SYMBOL.
#
# PERSISTED ORDER-TO-MARKET MAPPINGS
# MAY BE SUPPLIED BY UNIT 13 / UNIT 14.
# ============================================================

def unit_8_existing_position_symbol_map(
    positions,
    context,
    known_mappings=None
):

    known_mappings = known_mappings or {}

    if isinstance(positions, dict):

        positions = positions[
            "open_positions"
        ]

    mappings = {}

    errors = {}

    for position in positions:

        order_symbol = position[
            "symbol"
        ]

        if order_symbol in mappings:

            continue

        try:

            if order_symbol in known_mappings:

                market_symbol = (

                    unit_8_normalize_market_symbol(

                        known_mappings[
                            order_symbol
                        ]
                    )
                )

                source = (
                    "PERSISTED_POSITION_MAPPING"
                )

            elif (

                context[
                    "execution_environment"
                ] == "DEMO"

                and order_symbol.endswith(
                    "SUSDT"
                )
            ):

                market_symbol = (

                    unit_8_market_from_order_symbol(

                        order_symbol,

                        True
                    )
                )

                source = (
                    "DEMO_SYMBOL_CONVENTION"
                )

            else:

                market_symbol = (

                    unit_8_normalize_market_symbol(

                        order_symbol
                    )
                )

                source = (
                    "EXCHANGE_MARKET_SYMBOL"
                )

            mappings[order_symbol] = {

                "order_symbol":

                    order_symbol,

                "market_symbol":

                    market_symbol,

                "mapping_source":

                    source,
            }

        except Exception as exc:

            errors[order_symbol] = str(exc)

    return {

        "mappings":

            mappings,

        "mapping_errors":

            errors,

        "market_symbols":

            sorted({

                item["market_symbol"]

                for item in mappings.values()
            }),
    }


# ============================================================
# 8.42 INDEPENDENT CONTRACT AND SYMBOL DIAGNOSTICS
#
# OPTIONAL REPORTING.
#
# NO EXECUTION CONTROL.
# NO TELEGRAM ACCEPTANCE MESSAGE HERE.
# ============================================================

def unit_8_report_contract(
    contract
):

    log(

        "UNIT 8 CONTRACT SYMBOL = "

        + str(
            contract["market_symbol"]
        )
    )

    log(

        "UNIT 8 QUANTITY STEP = "

        + str(
            contract["quantity_step"]
        )
    )

    log(

        "UNIT 8 MINIMUM QUANTITY = "

        + str(
            contract["minimum_quantity"]
        )
    )

    log(

        "UNIT 8 PRICE STEP = "

        + str(
            contract["price_step"]
        )
    )

    log(

        "UNIT 8 CONTRACT VALUE = "

        + str(
            contract["contract_value"]
        )
    )

    log(

        "UNIT 8 CONTRACT MULTIPLIER = "

        + str(
            contract["contract_multiplier"]
        )
    )

    log(

        "UNIT 8 QUANTITY BASIS = "

        + str(
            contract["quantity_basis"]
        )
    )

    log(

        "UNIT 8 MINIMUM NOTIONAL = "

        + str(
            contract["minimum_notional"]
        )
    )

    log(

        "UNIT 8 MINIMUM NOTIONAL SOURCE = "

        + str(
            contract["minimum_notional_source"]
        )
    )


def unit_8_report_symbol_state(
    result
):

    log(

        "UNIT 8 ACTIVE MARKET SYMBOL = "

        + str(
            result["active_market_symbol"]
        )
    )

    log(

        "UNIT 8 ACTIVE ORDER SYMBOL = "

        + str(
            result["active_order_symbol"]
        )
    )

    log(

        "UNIT 8 REQUESTED MARKET SYMBOL = "

        + str(
            result["requested_market_symbol"]
        )
    )

    log(

        "UNIT 8 QUEUED MARKET SYMBOL = "

        + str(
            result["queued_market_symbol"]
        )
    )

    log(

        "UNIT 8 QUEUED ORDER SYMBOL = "

        + str(
            result["queued_order_symbol"]
        )
    )

    log(

        "UNIT 8 PENDING ENTRY ORDERS = "

        + str(
            result["pending_entry_order_count"]
        )
    )

    log(

        "UNIT 8 SYMBOL SWITCH STATUS = "

        + str(
            result["status"]
        )
    )

    log(

        "UNIT 8 SYMBOL SWITCH REASON = "

        + str(
            result["reason"]
        )
    )


# ============================================================
# END COMPLETE UNIT 8 V11 - PART 2
#
# DYNAMIC CONTRACT SPECIFICATIONS.
# ORIGINAL BASE ASSET QUANTITY BASIS.
# UNIVERSAL SYMBOL MAPPING.
# ACCOUNT-SPECIFIC SYMBOL PERSISTENCE.
# QUEUED SYMBOL SWITCHING.
# INDEPENDENT EXISTING POSITION MAPPING.
# PERSISTENT SYMBOL DECISION EVENTS.
#
# NO DEMO DIRECTORY VERIFICATION.
# NO API TRADING SYMBOL WHITELIST.
# NO HARDCODED CONTRACT SPECIFICATIONS.
# NO MANDATORY STARTUP EXECUTION.
# NO EXCHANGE ORDER SUBMISSION.
# NO DATABASE HISTORY DELETION.
#
# PART 3 STARTS AT ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 8 V11 - PART 3
#
# ADJUSTABLE ENTRY MARGIN
# ADJUSTABLE TP1 / TP2 NET ROI FLOORS
# INDEPENDENT EXECUTABLE MINIMUM CALCULATION
# PERSISTENT ACCEPTED CONFIGURATION
# QUEUED CONFIGURATION CHANGES
# PERSISTENT DECISION EVENTS
#
# ZERO INDENTATION
# ============================================================


# ============================================================
# 8.43 CONFIGURATION CONSTANTS
# ============================================================

UNIT_8_CONFIGURATION_DB = (
    "/var/data/unit8_configuration_v11.sqlite3"
)

UNIT_8_CONFIGURATION_LOCK = threading.RLock()

UNIT_8_MARGIN_INCREMENT = Decimal("0.01")

UNIT_8_ROI_INCREMENT = Decimal("0.000001")

UNIT_8_DEFAULT_TP1_ROI = Decimal("20")

UNIT_8_DEFAULT_TP2_ROI = Decimal("40")


# ============================================================
# 8.44 INDEPENDENT QUANTITY ROUNDING
#
# NO UNIT 7 OR UNIT 13 DEPENDENCY.
# ============================================================

def unit_8_round_down(value, step):

    value = unit_8_decimal(
        value,
        "ROUND DOWN VALUE"
    )

    step = unit_8_decimal(
        step,
        "ROUND DOWN STEP",
        allow_zero=False
    )

    return (
        value / step
    ).to_integral_value(
        rounding=ROUND_FLOOR
    ) * step


def unit_8_round_up(value, step):

    value = unit_8_decimal(
        value,
        "ROUND UP VALUE"
    )

    step = unit_8_decimal(
        step,
        "ROUND UP STEP",
        allow_zero=False
    )

    return (
        value / step
    ).to_integral_value(
        rounding=ROUND_CEILING
    ) * step


# ============================================================
# 8.45 CONFIGURATION NUMBER FORMATTING
# ============================================================

def unit_8_amount(value):

    if value is None:

        return "UNAVAILABLE"

    number = Decimal(str(value))

    return format(
        number.normalize(),
        "f"
    )


# ============================================================
# 8.46 INDEPENDENT RENDER LEVERAGE
#
# RENDER CONTROLS BOTH DIRECTIONS.
#
# NO EXCHANGE LEVERAGE MODIFICATION.
#
# ACTUAL EXISTING POSITION LEVERAGE
# REMAINS INDEPENDENT.
# ============================================================

def unit_8_render_leverages(config=None):

    config = config or {}

    exchange = config.get(
        "exchange", {}
    )

    long_leverage = os.getenv(
        "WEEX_DEMO_LONG_LEVERAGE"
    )

    short_leverage = os.getenv(
        "WEEX_DEMO_SHORT_LEVERAGE"
    )

    if long_leverage is None:

        long_leverage = exchange.get(
            "long_leverage",
            5
        )

    if short_leverage is None:

        short_leverage = exchange.get(
            "short_leverage",
            5
        )

    long_leverage = unit_8_decimal(

        long_leverage,

        "LONG LEVERAGE",

        allow_zero=False
    )

    short_leverage = unit_8_decimal(

        short_leverage,

        "SHORT LEVERAGE",

        allow_zero=False
    )

    return {

        "long_leverage":
            long_leverage,

        "short_leverage":
            short_leverage,

        "minimum_leverage":

            min(
                long_leverage,
                short_leverage
            ),

        "leverage_source":
            "RENDER_CONFIGURATION",
    }


# ============================================================
# 8.47 INDEPENDENT TP ALLOCATION CONFIGURATION
#
# TP_ALLOCATION_PERCENT=TP1:10,TP2:20,TP3:70
#
# NO HARDCODED ALLOCATION INSIDE
# THE SIZING CALCULATOR.
# ============================================================

def unit_8_tp_allocations(config=None):

    config = config or {}

    strategy = config.get(
        "strategy", {}
    )

    raw = os.getenv(
        "TP_ALLOCATION_PERCENT"
    )

    if raw is not None:

        values = {}

        for item in raw.split(","):

            key, value = item.split(
                ":", 1
            )

            key = key.strip().upper()

            if key in values:

                raise ValueError(
                    "DUPLICATE TP ALLOCATION"
                )

            values[key] = unit_8_decimal(

                value.strip(),

                key + " ALLOCATION",

                allow_zero=False
            )

        if set(values) != {

            "TP1", "TP2", "TP3"

        }:

            raise ValueError(
                "TP1 TP2 TP3 ALLOCATIONS REQUIRED"
            )

    else:

        values = {

            "TP1": unit_8_decimal(

                strategy.get(
                    "tp1_allocation_percent",
                    10
                ),

                "TP1 ALLOCATION",

                allow_zero=False
            ),

            "TP2": unit_8_decimal(

                strategy.get(
                    "tp2_allocation_percent",
                    20
                ),

                "TP2 ALLOCATION",

                allow_zero=False
            ),

            "TP3": unit_8_decimal(

                strategy.get(
                    "tp3_allocation_percent",
                    70
                ),

                "TP3 ALLOCATION",

                allow_zero=False
            ),
        }

    if sum(values.values()) != Decimal("100"):

        raise ValueError(
            "TP ALLOCATIONS MUST TOTAL 100"
        )

    return values


# ============================================================
# 8.48 INDEPENDENT FEE CONFIGURATION
#
# PREFER NORMALIZED EXCHANGE FEE RATE
# WHEN AVAILABLE.
#
# OTHERWISE USE CONFIGURED FEE ESTIMATE.
#
# FEE RATE = DECIMAL FRACTION.
# FEE PERCENT = PERCENTAGE.
# ============================================================

def unit_8_fee_configuration(
    config=None,
    contract=None
):

    config = config or {}

    contract = contract or {}

    strategy = config.get(
        "strategy", {}
    )

    exchange_rate = contract.get(
        "taker_fee_rate"
    )

    if exchange_rate is not None:

        rate = unit_8_decimal(

            exchange_rate,

            "EXCHANGE TAKER FEE RATE"
        )

        source = "NORMALIZED_EXCHANGE_FEE"

    else:

        fee_percent = unit_8_decimal(

            strategy.get(

                "futures_taker_fee_percent",

                "0.08"
            ),

            "ESTIMATED TAKER FEE PERCENT"
        )

        rate = fee_percent / Decimal("100")

        source = "CONFIGURED_FEE_ESTIMATE"

    if rate >= Decimal("0.5"):

        raise ValueError(
            "INVALID TAKER FEE RATE"
        )

    return {

        "entry_fee_rate":
            rate,

        "exit_fee_rate":
            rate,

        "taker_fee_percent":

            rate * Decimal("100"),

        "round_trip_fee_percent":

            rate * Decimal("200"),

        "fee_source":
            source,

        "fees_estimated":

            source == "CONFIGURED_FEE_ESTIMATE",
    }


# ============================================================
# 8.49 INDEPENDENT TP QUANTITY ALLOCATION
#
# TP1 AND TP2 ROUNDED DOWN.
#
# TP3 RECEIVES THE EXACT REMAINING QUANTITY.
#
# NO LOSS OF QUANTITY THROUGH ROUNDING.
#
# NO FORWARD DEPENDENCY ON UNIT 13.
# ============================================================

def unit_8_tp_quantity_allocation(
    total_quantity,
    quantity_step,
    allocations
):

    total = unit_8_decimal(

        total_quantity,

        "TOTAL ENTRY QUANTITY",

        allow_zero=False
    )

    step = unit_8_decimal(

        quantity_step,

        "QUANTITY STEP",

        allow_zero=False
    )

    if unit_8_round_down(
        total, step
    ) != total:

        raise ValueError(
            "ENTRY QUANTITY NOT STEP ALIGNED"
        )

    q1 = unit_8_round_down(

        total
        * allocations["TP1"]
        / Decimal("100"),

        step
    )

    q2 = unit_8_round_down(

        total
        * allocations["TP2"]
        / Decimal("100"),

        step
    )

    q3 = total - q1 - q2

    return {

        "TP1": q1,

        "TP2": q2,

        "TP3": q3,

        "total_quantity":
            total,

        "allocated_quantity":
            q1 + q2 + q3,
    }


# ============================================================
# 8.50 INDEPENDENT NET ROI CALCULATION
#
# ACTUAL ENTRY AND EXIT NOTIONAL
# USED FOR FEE CALCULATION.
#
# LONG:
# GROSS PROFIT = EXIT - ENTRY.
#
# SHORT:
# GROSS PROFIT = ENTRY - EXIT.
#
# NET ROI BASED ON INITIAL POSITION MARGIN.
# ============================================================

def unit_8_net_roi(
    entry_price,
    exit_price,
    leverage,
    direction,
    entry_fee_rate,
    exit_fee_rate
):

    entry = unit_8_decimal(

        entry_price,

        "ENTRY PRICE",

        allow_zero=False
    )

    exit_price = unit_8_decimal(

        exit_price,

        "EXIT PRICE",

        allow_zero=False
    )

    leverage = unit_8_decimal(

        leverage,

        "LEVERAGE",

        allow_zero=False
    )

    direction = str(
        direction
    ).strip().upper()

    if direction == "LONG":

        gross = exit_price - entry

    elif direction == "SHORT":

        gross = entry - exit_price

    else:

        raise ValueError(
            "INVALID ROI DIRECTION"
        )

    entry_fee = entry * entry_fee_rate

    exit_fee = exit_price * exit_fee_rate

    net = gross - entry_fee - exit_fee

    margin = entry / leverage

    return (
        net / margin
    ) * Decimal("100")


# ============================================================
# 8.51 INDEPENDENT NET ROI TARGET PRICE
#
# INCLUDE ENTRY AND EXIT FEES.
#
# LONG TARGET ROUNDED UP.
# SHORT TARGET ROUNDED DOWN.
#
# NO UNIT 13 TARGET FUNCTION DEPENDENCY.
# ============================================================

def unit_8_roi_target_price(
    entry_price,
    leverage,
    direction,
    roi_percent,
    price_step,
    entry_fee_rate,
    exit_fee_rate
):

    entry = unit_8_decimal(

        entry_price,

        "TARGET ENTRY PRICE",

        allow_zero=False
    )

    leverage = unit_8_decimal(

        leverage,

        "TARGET LEVERAGE",

        allow_zero=False
    )

    roi = unit_8_decimal(

        roi_percent,

        "TARGET NET ROI"
    )

    tick = unit_8_decimal(

        price_step,

        "TARGET PRICE STEP",

        allow_zero=False
    )

    required_net_profit = (

        entry
        / leverage
        * roi
        / Decimal("100")
    )

    direction = str(
        direction
    ).strip().upper()

    if direction == "LONG":

        raw_target = (

            entry
            * (Decimal("1") + entry_fee_rate)

            + required_net_profit

        ) / (

            Decimal("1") - exit_fee_rate
        )

        target = unit_8_round_up(
            raw_target,
            tick
        )

    elif direction == "SHORT":

        raw_target = (

            entry
            * (Decimal("1") - entry_fee_rate)

            - required_net_profit

        ) / (

            Decimal("1") + exit_fee_rate
        )

        if raw_target <= 0:

            raise ValueError(
                "SHORT TP TARGET BELOW ZERO"
            )

        target = unit_8_round_down(
            raw_target,
            tick
        )

    else:

        raise ValueError(
            "INVALID TP TARGET DIRECTION"
        )

    if target <= 0:

        raise ValueError(
            "TP TARGET NOT POSITIVE"
        )

    return target


# ============================================================
# 8.52 INDEPENDENT PROFITABLE PRICE TICKS
#
# FIRST PROFITABLE PRICE AFTER FEES.
#
# SECOND PROFITABLE PRICE ONE TICK FURTHER.
#
# CALCULATED SEPARATELY FOR LONG AND SHORT.
# ============================================================

def unit_8_profitable_ticks(
    entry_price,
    price_step,
    direction,
    fees
):

    entry = unit_8_decimal(

        entry_price,

        "PROFITABLE TICK ENTRY",

        allow_zero=False
    )

    tick = unit_8_decimal(

        price_step,

        "PRICE STEP",

        allow_zero=False
    )

    entry_fee = fees["entry_fee_rate"]

    exit_fee = fees["exit_fee_rate"]

    if direction == "LONG":

        break_even = (

            entry
            * (Decimal("1") + entry_fee)

        ) / (

            Decimal("1") - exit_fee
        )

        first = (

            unit_8_round_down(
                break_even,
                tick
            )

            + tick
        )

        second = first + tick

    elif direction == "SHORT":

        break_even = (

            entry
            * (Decimal("1") - entry_fee)

        ) / (

            Decimal("1") + exit_fee
        )

        first = (

            unit_8_round_up(
                break_even,
                tick
            )

            - tick
        )

        second = first - tick

    else:

        raise ValueError(
            "INVALID PROFITABLE TICK DIRECTION"
        )

    if min(first, second) <= 0:

        raise ValueError(
            "INSUFFICIENT POSITIVE PRICE TICKS"
        )

    return {

        "break_even_price":
            break_even,

        "first_profitable_price":
            first,

        "second_profitable_price":
            second,
    }


# ============================================================
# 8.53 INDEPENDENT MINIMUM TP NET ROI
#
# BOTH DIRECTIONS MUST BE EXECUTABLE.
#
# PRESERVE FIRST AND SECOND PROFITABLE
# PRICE TICK PRINCIPLE.
#
# NO UNIT 13 DEPENDENCY.
# ============================================================

def unit_8_tp_minimums(
    config,
    contract,
    market_price,
    leverages=None
):

    if leverages is None:

        leverages = unit_8_render_leverages(
            config
        )

    price = unit_8_decimal(

        market_price,

        "MARKET PRICE",

        allow_zero=False
    )

    tick = contract["price_step"]

    fees = unit_8_fee_configuration(

        config,

        contract
    )

    directional = {}

    for direction, leverage in (

        (
            "LONG",
            leverages["long_leverage"]
        ),

        (
            "SHORT",
            leverages["short_leverage"]
        )
    ):

        ticks = unit_8_profitable_ticks(

            price,

            tick,

            direction,

            fees
        )

        roi1 = unit_8_net_roi(

            price,

            ticks["first_profitable_price"],

            leverage,

            direction,

            fees["entry_fee_rate"],

            fees["exit_fee_rate"]
        )

        roi2 = unit_8_net_roi(

            price,

            ticks["second_profitable_price"],

            leverage,

            direction,

            fees["entry_fee_rate"],

            fees["exit_fee_rate"]
        )

        directional[direction] = {

            **ticks,

            "leverage":
                leverage,

            "minimum_tp1":
                roi1,

            "minimum_tp2":
                roi2,
        }

    minimum_tp1 = max(

        directional["LONG"]["minimum_tp1"],

        directional["SHORT"]["minimum_tp1"]
    ).quantize(

        UNIT_8_ROI_INCREMENT,

        rounding=ROUND_CEILING
    )

    minimum_tp2 = max(

        directional["LONG"]["minimum_tp2"],

        directional["SHORT"]["minimum_tp2"]
    ).quantize(

        UNIT_8_ROI_INCREMENT,

        rounding=ROUND_CEILING
    )

    return {

        "market_symbol":
            contract["market_symbol"],

        "price":
            price,

        "price_step":
            tick,

        "minimum_tp1":
            minimum_tp1,

        "minimum_tp2":
            minimum_tp2,

        "long_leverage":
            leverages["long_leverage"],

        "short_leverage":
            leverages["short_leverage"],

        "fees":
            fees,

        "directional":
            directional,

        "minimum_source":

            "EXCHANGE_PRICE_STEP_AND_FEE_MODEL",

        "exchange_fill_verified":
            False,
    }


# ============================================================
# 8.54 PARSE ADJUSTABLE TP NET ROI INPUT
#
# TP_NET_ROI_FLOOR_PERCENT=TP1:20,TP2:40
#
# NO SILENT AUTOMATIC ADJUSTMENT.
# ============================================================

def unit_8_parse_tp_roi(raw):

    values = {}

    for item in str(raw).split(","):

        key, value = item.strip().split(
            ":", 1
        )

        key = key.strip().upper()

        if key in values:

            raise ValueError(
                "DUPLICATE TP ROI KEY"
            )

        values[key] = unit_8_decimal(

            value.strip(),

            key + " NET ROI",

            allow_zero=False
        )

    if set(values) != {"TP1", "TP2"}:

        raise ValueError(
            "TP1 AND TP2 REQUIRED"
        )

    if values["TP2"] <= values["TP1"]:

        raise ValueError(
            "TP2 MUST EXCEED TP1"
        )

    return values


# ============================================================
# 8.55 VALIDATE REQUESTED TP ROI TARGETS
#
# CHECK BOTH LONG AND SHORT.
#
# TP1 AND TP2 MUST BE DISTINCT.
#
# EACH TARGET MUST ACHIEVE REQUESTED NET ROI
# UNDER THE CONFIGURED FEE MODEL.
# ============================================================

def unit_8_validate_tp_roi(
    requested,
    minimums
):

    tp1 = requested["TP1"]

    tp2 = requested["TP2"]

    if tp1 < minimums["minimum_tp1"]:

        raise ValueError(

            "TP1 BELOW CALCULATED MINIMUM "
            + unit_8_amount(
                minimums["minimum_tp1"]
            )
            + "%"
        )

    if tp2 < minimums["minimum_tp2"]:

        raise ValueError(

            "TP2 BELOW CALCULATED MINIMUM "
            + unit_8_amount(
                minimums["minimum_tp2"]
            )
            + "%"
        )

    if tp2 <= tp1:

        raise ValueError(
            "TP2 MUST EXCEED TP1"
        )

    fees = minimums["fees"]

    entry = minimums["price"]

    tick = minimums["price_step"]

    targets = {}

    for direction, leverage in (

        (
            "LONG",
            minimums["long_leverage"]
        ),

        (
            "SHORT",
            minimums["short_leverage"]
        )
    ):

        target1 = unit_8_roi_target_price(

            entry,

            leverage,

            direction,

            tp1,

            tick,

            fees["entry_fee_rate"],

            fees["exit_fee_rate"]
        )

        target2 = unit_8_roi_target_price(

            entry,

            leverage,

            direction,

            tp2,

            tick,

            fees["entry_fee_rate"],

            fees["exit_fee_rate"]
        )

        if direction == "LONG":

            distinct = (
                target2 > target1 > entry
            )

        else:

            distinct = (
                Decimal("0")
                < target2
                < target1
                < entry
            )

        if not distinct:

            raise ValueError(

                direction

                + " TP TARGETS NOT DISTINCT"
            )

        actual_roi1 = unit_8_net_roi(

            entry,

            target1,

            leverage,

            direction,

            fees["entry_fee_rate"],

            fees["exit_fee_rate"]
        )

        actual_roi2 = unit_8_net_roi(

            entry,

            target2,

            leverage,

            direction,

            fees["entry_fee_rate"],

            fees["exit_fee_rate"]
        )

        tolerance = Decimal("0.000000000001")

        if (

            actual_roi1 + tolerance < tp1

            or actual_roi2 + tolerance < tp2
        ):

            raise ValueError(

                direction

                + " TARGET ROI INSUFFICIENT"
            )

        targets[direction] = {

            "TP1":
                target1,

            "TP2":
                target2,

            "calculated_tp1_roi":
                actual_roi1,

            "calculated_tp2_roi":
                actual_roi2,
        }

    return targets


# ============================================================
# 8.56 MINIMUM EXECUTABLE ORDER QUANTITY
#
# INCLUDE EXCHANGE MINIMUM QUANTITY.
#
# INCLUDE REPORTED MINIMUM NOTIONAL
# WHEN AVAILABLE.
# ============================================================

def unit_8_minimum_order_quantity(
    contract,
    execution_price
):

    price = unit_8_decimal(

        execution_price,

        "EXECUTION PRICE",

        allow_zero=False
    )

    step = unit_8_decimal(

        contract["quantity_step"],

        "QUANTITY STEP",

        allow_zero=False
    )

    minimum = unit_8_decimal(

        contract["minimum_quantity"],

        "MINIMUM QUANTITY",

        allow_zero=False
    )

    multiplier = unit_8_decimal(

        contract["contract_multiplier"],

        "CONTRACT MULTIPLIER",

        allow_zero=False
    )

    minimum_notional = unit_8_decimal(

        contract.get(
            "minimum_notional",
            0
        ),

        "MINIMUM NOTIONAL"
    )

    if minimum_notional > 0:

        minimum = max(

            minimum,

            minimum_notional
            / (price * multiplier)
        )

    return unit_8_round_up(

        minimum,

        step
    )


# ============================================================
# 8.57 MINIMUM ENTRY MARGIN CALCULATION
#
# TP1 / TP2 / TP3 EXECUTABLE QUANTITIES.
#
# SYMMETRICAL H1 / H2 QUANTITY.
#
# LOWER OF LONG AND SHORT LEVERAGES.
#
# NO AVAILABLE BALANCE RESTRICTION.
#
# NO UNIT 7 SIZING DEPENDENCY.
# NO UNIT 13 ALLOCATION DEPENDENCY.
# ============================================================

def unit_8_minimum_entry_margin(
    config,
    contract,
    market_price,
    leverages=None,
    tp_targets=None
):

    price = unit_8_decimal(

        market_price,

        "ENTRY REFERENCE PRICE",

        allow_zero=False
    )

    if leverages is None:

        leverages = unit_8_render_leverages(
            config
        )

    allocations = unit_8_tp_allocations(
        config
    )

    step = unit_8_decimal(

        contract["quantity_step"],

        "QUANTITY STEP",

        allow_zero=False
    )

    multiplier = unit_8_decimal(

        contract["contract_multiplier"],

        "CONTRACT MULTIPLIER",

        allow_zero=False
    )

    leverage = min(

        leverages["long_leverage"],

        leverages["short_leverage"]
    )

    minimum_order = (
        unit_8_minimum_order_quantity(

            contract,

            price
        )
    )

    # --------------------------------------------------------
    # TP QUANTITY REQUIREMENTS
    #
    # ACCOUNT FOR LOWER SHORT TP PRICES
    # WHEN MINIMUM NOTIONAL IS REPORTED.
    # --------------------------------------------------------

    tp_minimums = {

        "TP1": minimum_order,

        "TP2": minimum_order,

        "TP3": minimum_order,
    }

    if tp_targets:

        for direction in ("LONG", "SHORT"):

            for stage in ("TP1", "TP2"):

                target_price = tp_targets[
                    direction
                ][stage]

                stage_minimum = (
                    unit_8_minimum_order_quantity(

                        contract,

                        target_price
                    )
                )

                tp_minimums[stage] = max(

                    tp_minimums[stage],

                    stage_minimum
                )

    # --------------------------------------------------------
    # REQUIRED QUANTITY FOR EACH TP ALLOCATION
    # --------------------------------------------------------

    required_quantity = max(

        tp_minimums[stage]

        * Decimal("100")

        / allocations[stage]

        for stage in ("TP1", "TP2", "TP3")
    )

    # --------------------------------------------------------
    # SYMMETRICAL HEDGE QUANTITY
    #
    # EACH HALF MUST MEET THE MINIMUM ORDER.
    # --------------------------------------------------------

    symmetrical_step = step * Decimal("2")

    required_quantity = max(

        required_quantity,

        minimum_order * Decimal("2")
    )

    entry_quantity = unit_8_round_up(

        required_quantity,

        symmetrical_step
    )

    allocated = unit_8_tp_quantity_allocation(

        entry_quantity,

        step,

        allocations
    )

    for stage in ("TP1", "TP2", "TP3"):

        if allocated[stage] < tp_minimums[stage]:

            raise ValueError(

                stage

                + " MINIMUM ALLOCATION NOT MET"
            )

    maximum_quantity = contract.get(
        "maximum_quantity"
    )

    if (

        maximum_quantity is not None

        and entry_quantity > maximum_quantity
    ):

        raise ValueError(
            "MINIMUM ENTRY EXCEEDS MAXIMUM ORDER"
        )

    exact_margin = (

        entry_quantity

        * price

        * multiplier

        / leverage
    )

    minimum_margin = unit_8_round_up(

        exact_margin,

        UNIT_8_MARGIN_INCREMENT
    )

    return {

        "market_symbol":
            contract["market_symbol"],

        "minimum_margin":
            minimum_margin,

        "exact_minimum_margin":
            exact_margin,

        "minimum_order_quantity":
            minimum_order,

        "required_entry_quantity":
            entry_quantity,

        "symmetrical_step":
            symmetrical_step,

        "quantity_step":
            step,

        "price":
            price,

        "leverage":
            leverage,

        "contract_multiplier":
            multiplier,

        "tp1_quantity":
            allocated["TP1"],

        "tp2_quantity":
            allocated["TP2"],

        "tp3_quantity":
            allocated["TP3"],

        "tp_minimum_quantities":
            tp_minimums,

        "hedge_half_quantity":

            entry_quantity / Decimal("2"),

        "allocations":
            allocations,

        "minimum_source":

            "EXCHANGE_SPECS_AND_LOCAL_ALLOCATION",

        "minimum_notional_reported":

            contract.get(
                "minimum_notional_reported",
                False
            ),
    }


# ============================================================
# 8.58 REQUESTED ENTRY MARGIN SIZING
#
# VALIDATE REQUESTED MARGIN USING THE SAME
# QUANTITY BASIS AS THE MINIMUM CALCULATOR.
#
# DO NOT ROUND QUANTITY ABOVE REQUESTED MARGIN.
#
# NO AVAILABLE BALANCE CHECK HERE.
# ============================================================

def unit_8_requested_margin_quantity(
    requested_margin,
    minimums
):

    margin = unit_8_decimal(

        requested_margin,

        "REQUESTED ENTRY MARGIN",

        allow_zero=False
    )

    raw_quantity = (

        margin

        * minimums["leverage"]

        / (

            minimums["price"]

            * minimums["contract_multiplier"]
        )
    )

    quantity = unit_8_round_down(

        raw_quantity,

        minimums["symmetrical_step"]
    )

    if quantity <= 0:

        return {

            "quantity":
                quantity,

            "allocation":
                None,

            "executable":
                False,

            "reason":
                "ZERO_EXECUTABLE_QUANTITY",
        }

    allocated = unit_8_tp_quantity_allocation(

        quantity,

        minimums["quantity_step"],

        minimums["allocations"]
    )

    executable = (

        quantity >= minimums[
            "required_entry_quantity"
        ]

        and all(

            allocated[stage]

            >= minimums[
                "tp_minimum_quantities"
            ][stage]

            for stage in (
                "TP1", "TP2", "TP3"
            )
        )

        and (

            quantity / Decimal("2")

            >= minimums[
                "minimum_order_quantity"
            ]
        )
    )

    return {

        "quantity":
            quantity,

        "allocation":
            allocated,

        "executable":
            executable,

        "reason": (

            "EXECUTABLE"

            if executable

            else "INSUFFICIENT_EXECUTABLE_QUANTITY"
        ),
    }


# ============================================================
# 8.59 PERSISTENT CONFIGURATION DATABASE
#
# ACCOUNT AND SYMBOL SPECIFIC ACCEPTED VALUES.
#
# ACCEPTED, REJECTED AND QUEUED DECISIONS.
#
# REJECTION NEVER OVERWRITES ACCEPTED VALUE.
#
# NO AUTOMATIC HISTORY DELETION.
# ============================================================

def unit_8_configuration_db():

    os.makedirs(

        os.path.dirname(
            UNIT_8_CONFIGURATION_DB
        ),

        exist_ok=True
    )

    db = sqlite3.connect(

        UNIT_8_CONFIGURATION_DB,

        timeout=30,

        isolation_level=None
    )

    db.row_factory = sqlite3.Row

    db.execute(
        "PRAGMA busy_timeout=30000"
    )

    db.execute(
        "PRAGMA journal_mode=WAL"
    )

    db.execute("""
        CREATE TABLE IF NOT EXISTS
        unit8_configuration_state (

            account_id TEXT NOT NULL,

            execution_environment TEXT NOT NULL,

            market_symbol TEXT NOT NULL,

            setting TEXT NOT NULL,

            accepted_value TEXT,

            requested_value TEXT,

            queued_value TEXT,

            decision_status TEXT,

            decision_reason TEXT,

            minimum_value TEXT,

            updated_at TEXT NOT NULL,

            PRIMARY KEY (
                account_id,
                market_symbol,
                setting
            )
        )
    """)

    db.execute("""
        CREATE TABLE IF NOT EXISTS
        unit8_configuration_events (

            event_id INTEGER PRIMARY KEY
                AUTOINCREMENT,

            account_id TEXT NOT NULL,

            execution_environment TEXT NOT NULL,

            market_symbol TEXT NOT NULL,

            setting TEXT NOT NULL,

            requested_value TEXT,

            accepted_value TEXT,

            decision_status TEXT NOT NULL,

            decision_reason TEXT,

            message TEXT NOT NULL,

            delivery_status TEXT NOT NULL
                DEFAULT 'PENDING',

            created_at TEXT NOT NULL,

            delivered_at TEXT
        )
    """)

    return db


# ============================================================
# 8.60 CONFIGURATION VALUE SERIALIZATION
#
# DECIMAL VALUES STORED WITHOUT FLOAT LOSS.
# ============================================================

def unit_8_encode_configuration(value):

    if value is None:

        return None

    def encode(item):

        if isinstance(item, Decimal):

            return unit_8_amount(item)

        raise TypeError(
            "UNSUPPORTED CONFIGURATION VALUE"
        )

    return json.dumps(

        value,

        default=encode,

        sort_keys=True,

        separators=(",", ":")
    )


def unit_8_decode_configuration(value):

    if value is None:

        return None

    return json.loads(value)


# ============================================================
# 8.61 READ PERSISTED CONFIGURATION
# ============================================================

def unit_8_read_configuration(
    account_id,
    market_symbol,
    setting
):

    db = unit_8_configuration_db()

    try:

        row = db.execute("""

            SELECT *

            FROM unit8_configuration_state

            WHERE account_id = ?

            AND market_symbol = ?

            AND setting = ?

        """, (

            account_id,

            market_symbol,

            setting

        )).fetchone()

        if row is None:

            return None

        result = dict(row)

        for key in (

            "accepted_value",

            "requested_value",

            "queued_value",

            "minimum_value"
        ):

            result[key] = (
                unit_8_decode_configuration(
                    result[key]
                )
            )

        return result

    finally:

        db.close()


# ============================================================
# 8.62 READ ACCEPTED CONFIGURATION VALUE
#
# NEVER SUBSTITUTE A REJECTED REQUEST.
# NEVER SUBSTITUTE A QUEUED REQUEST.
# ============================================================

def unit_8_accepted_configuration(
    context,
    market_symbol,
    setting
):

    state = unit_8_read_configuration(

        context["account_id"],

        market_symbol,

        setting
    )

    if state is None:

        return None

    return state["accepted_value"]


# ============================================================
# 8.63 ATOMIC CONFIGURATION DECISION
#
# ACCEPTED:
# REPLACE ACCEPTED VALUE.
#
# REJECTED:
# RETAIN PREVIOUS ACCEPTED VALUE.
#
# QUEUED:
# RETAIN PREVIOUS ACCEPTED VALUE.
#
# STATE AND NOTIFICATION EVENT COMMITTED
# IN THE SAME SQLITE TRANSACTION.
# ============================================================

def unit_8_configuration_decision(
    context,
    market_symbol,
    setting,
    requested,
    status,
    reason,
    message,
    minimum=None
):

    if status not in {

        "ACCEPTED",

        "REJECTED",

        "QUEUED",

        "PENDING"
    }:

        raise ValueError(
            "INVALID CONFIGURATION DECISION"
        )

    requested_json = (
        unit_8_encode_configuration(
            requested
        )
    )

    minimum_json = (
        unit_8_encode_configuration(
            minimum
        )
    )

    account_id = context["account_id"]

    environment = context[
        "execution_environment"
    ]

    with UNIT_8_CONFIGURATION_LOCK:

        db = unit_8_configuration_db()

        try:

            db.execute(
                "BEGIN IMMEDIATE"
            )

            row = db.execute("""

                SELECT *

                FROM unit8_configuration_state

                WHERE account_id = ?

                AND market_symbol = ?

                AND setting = ?

            """, (

                account_id,

                market_symbol,

                setting

            )).fetchone()

            previous = (

                dict(row)

                if row is not None

                else {}
            )

            previous_accepted = previous.get(
                "accepted_value"
            )

            accepted_json = previous_accepted

            queued_json = None

            if status == "ACCEPTED":

                accepted_json = requested_json

            elif status in {
                "QUEUED", "PENDING"
            }:

                queued_json = requested_json

            # ------------------------------------------------
            # ONE EVENT PER REQUEST / DECISION TRANSITION.
            #
            # CHANGING MARKET PRICE OR MINIMUM
            # ALONE DOES NOT CREATE ANOTHER EVENT.
            # ------------------------------------------------

            decision_changed = (

                previous.get("requested_value")
                != requested_json

                or previous.get("decision_status")
                != status

                or previous_accepted
                != accepted_json
            )

            now = datetime.now(
                timezone.utc
            ).isoformat()

            db.execute("""

                INSERT INTO
                unit8_configuration_state (

                    account_id,

                    execution_environment,

                    market_symbol,

                    setting,

                    accepted_value,

                    requested_value,

                    queued_value,

                    decision_status,

                    decision_reason,

                    minimum_value,

                    updated_at
                )

                VALUES (
                    ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
                )

                ON CONFLICT (
                    account_id,
                    market_symbol,
                    setting
                )

                DO UPDATE SET

                    accepted_value =
                        excluded.accepted_value,

                    requested_value =
                        excluded.requested_value,

                    queued_value =
                        excluded.queued_value,

                    decision_status =
                        excluded.decision_status,

                    decision_reason =
                        excluded.decision_reason,

                    minimum_value =
                        excluded.minimum_value,

                    updated_at =
                        excluded.updated_at

            """, (

                account_id,

                environment,

                market_symbol,

                setting,

                accepted_json,

                requested_json,

                queued_json,

                status,

                reason,

                minimum_json,

                now
            ))

            event_created = False

            if (

                decision_changed

                and message

                and status != "PENDING"
            ):

                db.execute("""

                    INSERT INTO
                    unit8_configuration_events (

                        account_id,

                        execution_environment,

                        market_symbol,

                        setting,

                        requested_value,

                        accepted_value,

                        decision_status,

                        decision_reason,

                        message,

                        created_at
                    )

                    VALUES (
                        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
                    )

                """, (

                    account_id,

                    environment,

                    market_symbol,

                    setting,

                    requested_json,

                    accepted_json,

                    status,

                    reason,

                    message,

                    now
                ))

                event_created = True

            db.execute(
                "COMMIT"
            )

            return {

                "setting":
                    setting,

                "market_symbol":
                    market_symbol,

                "status":
                    status,

                "reason":
                    reason,

                "requested_value":

                    unit_8_decode_configuration(
                        requested_json
                    ),

                "accepted_value":

                    unit_8_decode_configuration(
                        accepted_json
                    ),

                "queued_value":

                    unit_8_decode_configuration(
                        queued_json
                    ),

                "minimum_value":

                    unit_8_decode_configuration(
                        minimum_json
                    ),

                "decision_changed":
                    decision_changed,

                "decision_event_created":
                    event_created,

                "message": (

                    message

                    if event_created

                    else None
                ),
            }

        except Exception:

            if db.in_transaction:

                db.execute(
                    "ROLLBACK"
                )

            raise

        finally:

            db.close()


# ============================================================
# 8.64 INDEPENDENT CONFIGURATION OCCUPANCY
#
# ONLY CONTROLS NEW CONFIGURATION APPLICATION.
#
# DOES NOT CONTROL EXISTING POSITION MANAGEMENT.
# ============================================================

def unit_8_configuration_occupancy(
    position_snapshot,
    pending_entry_orders
):

    if position_snapshot is None:

        return "UNKNOWN"

    if not position_snapshot.get(
        "positions_received"
    ):

        return "UNKNOWN"

    positions = position_snapshot.get(
        "open_positions"
    )

    if positions is None:

        return "UNKNOWN"

    if positions:

        return "OCCUPIED"

    if pending_entry_orders is None:

        return "UNKNOWN"

    if isinstance(
        pending_entry_orders,
        (list, tuple)
    ):

        count = len(
            pending_entry_orders
        )

    else:

        count = unit_8_decimal(

            pending_entry_orders,

            "PENDING ENTRY COUNT"
        )

        if count != count.to_integral_value():

            raise ValueError(
                "INVALID PENDING ENTRY COUNT"
            )

    if count > 0:

        return "OCCUPIED"

    return "FLAT"


# ============================================================
# 8.65 RETAIN PREVIOUS CONFIGURATION DECISION
#
# NO REPEATED ACCEPTANCE OR REJECTION
# FOR AN UNCHANGED RENDER REQUEST.
#
# QUEUED AND PENDING REQUESTS ARE REVISITED.
# ============================================================

def unit_8_retained_decision(
    context,
    market_symbol,
    setting,
    requested
):

    state = unit_8_read_configuration(

        context["account_id"],

        market_symbol,

        setting
    )

    if state is None:

        return None

    if (

        unit_8_encode_configuration(
            state["requested_value"]
        )

        != unit_8_encode_configuration(
            requested
        )
    ):

        return None

    if state["decision_status"] not in {

        "ACCEPTED",

        "REJECTED"
    }:

        return None

    return {

        "setting":
            setting,

        "market_symbol":
            market_symbol,

        "status":
            state["decision_status"],

        "reason":
            state["decision_reason"],

        "requested_value":
            state["requested_value"],

        "accepted_value":
            state["accepted_value"],

        "queued_value":
            state["queued_value"],

        "minimum_value":
            state["minimum_value"],

        "decision_changed":
            False,

        "decision_event_created":
            False,

        "message":
            None,

        "retained_decision":
            True,
    }


# ============================================================
# 8.66 ADJUSTABLE TP NET ROI CONTROLLER
#
# RECEIVE.
# CHECK.
# ACCEPT / REJECT / QUEUE.
# PERSIST.
# NOTIFICATION EVENT.
#
# NO PREMATURE ACCEPTANCE MESSAGE.
# ============================================================

def unit_8_tp_net_roi_control(
    config,
    context,
    contract,
    market_price,
    position_snapshot,
    pending_entry_orders=None,
    force_recheck=False
):

    market_symbol = contract["market_symbol"]

    setting = "TP_NET_ROI"

    raw = os.getenv(
        "TP_NET_ROI_FLOOR_PERCENT",
        "TP1:20,TP2:40"
    )

    try:

        requested = unit_8_parse_tp_roi(
            raw
        )

    except (ValueError, TypeError) as exc:

        return unit_8_configuration_decision(

            context,

            market_symbol,

            setting,

            {"raw": raw},

            "REJECTED",

            "INVALID_TP_ROI_INPUT",

            (
                f"{market_symbol} TP net ROI rejected. "

                + str(exc)

                + ". Previous accepted values retained."
            )
        )

    if not force_recheck:

        retained = unit_8_retained_decision(

            context,

            market_symbol,

            setting,

            requested
        )

        if retained is not None:

            return retained

    previous = unit_8_accepted_configuration(

        context,

        market_symbol,

        setting
    )

    occupancy = unit_8_configuration_occupancy(

        position_snapshot,

        pending_entry_orders
    )

    # --------------------------------------------------------
    # UNCHANGED ACCEPTED VALUES REMAIN EFFECTIVE.
    # --------------------------------------------------------

    if (

        previous is not None

        and unit_8_encode_configuration(
            previous
        )

        == unit_8_encode_configuration(
            requested
        )

        and not force_recheck
    ):

        return unit_8_configuration_decision(

            context,

            market_symbol,

            setting,

            requested,

            "ACCEPTED",

            "PREVIOUS_ACCEPTED_VALUES_RETAINED",

            None
        )

    # --------------------------------------------------------
    # CALCULATE EXECUTABLE ROI MINIMUMS.
    #
    # TEMPORARY MARKET DATA FAILURE IS NOT
    # A CONFIGURATION REJECTION.
    # --------------------------------------------------------

    try:

        minimums = unit_8_tp_minimums(

            config,

            contract,

            market_price
        )

    except Exception as exc:

        return unit_8_configuration_decision(

            context,

            market_symbol,

            setting,

            requested,

            "PENDING",

            "TP_MINIMUM_UNAVAILABLE: " + str(exc),

            None
        )

    minimum_values = {

        "TP1":
            minimums["minimum_tp1"],

        "TP2":
            minimums["minimum_tp2"],
    }

    # --------------------------------------------------------
    # REJECT ONLY WHEN CALCULATION ESTABLISHES
    # THAT REQUESTED TARGETS ARE INVALID.
    # --------------------------------------------------------

    try:

        targets = unit_8_validate_tp_roi(

            requested,

            minimums
        )

    except ValueError as exc:

        message = (

            f"{market_symbol} TP net ROI rejected.\n"

            f"Reason: {exc}\n"

            "Calculated TP1 minimum: "

            + unit_8_amount(
                minimums["minimum_tp1"]
            )

            + "%.\nCalculated TP2 minimum: "

            + unit_8_amount(
                minimums["minimum_tp2"]
            )

            + "%.\nPrevious accepted values retained."
        )

        return unit_8_configuration_decision(

            context,

            market_symbol,

            setting,

            requested,

            "REJECTED",

            str(exc),

            message,

            minimum_values
        )

    # --------------------------------------------------------
    # VALID REQUEST WHILE POSITION EXISTS.
    #
    # QUEUE WITHOUT ALTERING EXISTING TP TARGETS.
    # --------------------------------------------------------

    if occupancy != "FLAT":

        reason = (

            "EXISTING_POSITION_OR_PENDING_ENTRY"

            if occupancy == "OCCUPIED"

            else "ACCOUNT_STATE_UNKNOWN"
        )

        message = (

            f"{market_symbol} TP net ROI queued.\n"

            "TP1: "

            + unit_8_amount(
                requested["TP1"]
            )

            + "%.\nTP2: "

            + unit_8_amount(
                requested["TP2"]
            )

            + "%.\nPrevious accepted values retained."
        )

        return unit_8_configuration_decision(

            context,

            market_symbol,

            setting,

            requested,

            "QUEUED",

            reason,

            message,

            minimum_values
        )

    # --------------------------------------------------------
    # VALID REQUEST AND ACCOUNT FLAT.
    # --------------------------------------------------------

    message = (

        f"{market_symbol} TP net ROI accepted.\n"

        "TP1: "

        + unit_8_amount(
            requested["TP1"]
        )

        + "% net ROI floor enabled.\n"

        "TP2: "

        + unit_8_amount(
            requested["TP2"]
        )

        + "% net ROI floor enabled."
    )

    result = unit_8_configuration_decision(

        context,

        market_symbol,

        setting,

        requested,

        "ACCEPTED",

        "CALCULATED_TP_TARGETS_EXECUTABLE",

        message,

        minimum_values
    )

    result["targets"] = targets

    result["minimums"] = minimums

    return result


# ============================================================
# 8.67 ADJUSTABLE ENTRY MARGIN CONTROLLER
#
# INITIAL_ENTRY_MARGIN_USDT
#
# NO SECOND INDEPENDENT ENTRY MARGIN INPUT.
#
# NO AVAILABLE BALANCE REJECTION.
#
# NO UNIT 7 RESULT REQUIREMENT.
#
# NO QUALIFIED SIGNAL REQUIREMENT.
# ============================================================

def unit_8_entry_margin_control(
    config,
    context,
    contract,
    market_price,
    position_snapshot,
    pending_entry_orders=None,
    tp_targets=None,
    force_recheck=False
):

    market_symbol = contract["market_symbol"]

    setting = "ENTRY_MARGIN"

    strategy = config.get(
        "strategy", {}
    )

    raw = os.getenv(
        "INITIAL_ENTRY_MARGIN_USDT"
    )

    if raw is None:

        raw = strategy.get(

            "requested_initial_entry_margin_usdt",

            strategy.get(
                "initial_fixed_usdt",
                "0.5"
            )
        )

    try:

        requested = unit_8_decimal(

            raw,

            "REQUESTED ENTRY MARGIN",

            allow_zero=False
        )

    except (ValueError, TypeError) as exc:

        return unit_8_configuration_decision(

            context,

            market_symbol,

            setting,

            {"raw": str(raw)},

            "REJECTED",

            "INVALID_ENTRY_MARGIN_INPUT",

            (
                f"{market_symbol} entry rejected.\n"

                + str(exc)

                + "\nPrevious accepted margin retained."
            )
        )

    if not force_recheck:

        retained = unit_8_retained_decision(

            context,

            market_symbol,

            setting,

            requested
        )

        if retained is not None:

            return retained

    previous = unit_8_accepted_configuration(

        context,

        market_symbol,

        setting
    )

    occupancy = unit_8_configuration_occupancy(

        position_snapshot,

        pending_entry_orders
    )

    # --------------------------------------------------------
    # DO NOT REJECT AN ALREADY ACCEPTED MARGIN
    # MERELY BECAUSE AN EXISTING POSITION
    # REMAINS OPEN.
    # --------------------------------------------------------

    if (

        previous is not None

        and Decimal(str(previous)) == requested

        and not force_recheck
    ):

        return unit_8_configuration_decision(

            context,

            market_symbol,

            setting,

            requested,

            "ACCEPTED",

            "PREVIOUS_ACCEPTED_MARGIN_RETAINED",

            None
        )

    # --------------------------------------------------------
    # CALCULATE THE ACTUAL QUANTITY REQUIREMENT.
    # --------------------------------------------------------

    try:

        minimums = unit_8_minimum_entry_margin(

            config,

            contract,

            market_price,

            tp_targets=tp_targets
        )

        sizing = unit_8_requested_margin_quantity(

            requested,

            minimums
        )

    except Exception as exc:

        return unit_8_configuration_decision(

            context,

            market_symbol,

            setting,

            requested,

            "PENDING",

            "ENTRY_MINIMUM_UNAVAILABLE: " + str(exc),

            None
        )

    minimum_margin = minimums[
        "minimum_margin"
    ]

    maximum_quantity = contract.get(
        "maximum_quantity"
    )

    # --------------------------------------------------------
    # REJECT BELOW MINIMUM EXECUTABLE MARGIN.
    # --------------------------------------------------------

    if (

        requested < minimum_margin

        or not sizing["executable"]
    ):

        message = (

            f"{market_symbol} entry rejected.\n"

            "Requested entry: $"

            + unit_8_amount(requested)

            + ".\nSuggested acceptable minimum: $"

            + unit_8_amount(minimum_margin)

            + ".\nPrevious accepted margin retained."
        )

        result = unit_8_configuration_decision(

            context,

            market_symbol,

            setting,

            requested,

            "REJECTED",

            "BELOW_EXECUTABLE_MINIMUM",

            message,

            minimum_margin
        )

    # --------------------------------------------------------
    # REJECT ABOVE REPORTED MAXIMUM ORDER SIZE.
    # --------------------------------------------------------

    elif (

        maximum_quantity is not None

        and sizing["quantity"] > maximum_quantity
    ):

        result = unit_8_configuration_decision(

            context,

            market_symbol,

            setting,

            requested,

            "REJECTED",

            "ABOVE_MAXIMUM_ORDER_QUANTITY",

            (
                f"{market_symbol} entry rejected.\n"

                "Requested quantity exceeds reported "

                "maximum order size.\n"

                "Previous accepted margin retained."
            ),

            minimum_margin
        )

    # --------------------------------------------------------
    # VALID REQUEST WHILE POSITION EXISTS.
    # --------------------------------------------------------

    elif occupancy != "FLAT":

        reason = (

            "EXISTING_POSITION_OR_PENDING_ENTRY"

            if occupancy == "OCCUPIED"

            else "ACCOUNT_STATE_UNKNOWN"
        )

        message = (

            "$"

            + unit_8_amount(requested)

            + f" {market_symbol} entry queued. "

            + (

                "Position or pending entry exists."

                if occupancy == "OCCUPIED"

                else "Account state unavailable."
            )
        )

        result = unit_8_configuration_decision(

            context,

            market_symbol,

            setting,

            requested,

            "QUEUED",

            reason,

            message,

            minimum_margin
        )

    # --------------------------------------------------------
    # VALID REQUEST AND ACCOUNT FLAT.
    # --------------------------------------------------------

    else:

        message = (

            f"{market_symbol} entry accepted, $"

            + unit_8_amount(requested)

            + " entry enabled."
        )

        result = unit_8_configuration_decision(

            context,

            market_symbol,

            setting,

            requested,

            "ACCEPTED",

            "EXECUTABLE_ENTRY_MARGIN",

            message,

            minimum_margin
        )

    result["minimum_margin"] = minimum_margin

    result["required_entry_quantity"] = minimums[
        "required_entry_quantity"
    ]

    result["requested_entry_quantity"] = sizing[
        "quantity"
    ]

    result["sizing"] = sizing

    result["minimums"] = minimums

    return result


# ============================================================
# 8.68 PUBLISH ACCEPTED CONFIGURATION ONLY
#
# NO REJECTED OR QUEUED VALUES PUBLISHED
# AS EFFECTIVE CONFIGURATION.
#
# EXISTING POSITION MANAGEMENT USES
# ITS OWN PERSISTED POSITION PARAMETERS.
# ============================================================

def unit_8_publish_accepted_configuration(
    config,
    context,
    market_symbol
):

    strategy = config.setdefault(
        "strategy", {}
    )

    margin = unit_8_accepted_configuration(

        context,

        market_symbol,

        "ENTRY_MARGIN"
    )

    tp_roi = unit_8_accepted_configuration(

        context,

        market_symbol,

        "TP_NET_ROI"
    )

    if margin is not None:

        accepted_margin = Decimal(
            str(margin)
        )

        strategy[
            "initial_fixed_usdt"
        ] = float(accepted_margin)

        strategy[
            "accepted_initial_entry_margin_usdt"
        ] = float(accepted_margin)

    else:

        strategy[
            "initial_fixed_usdt"
        ] = None

        strategy[
            "accepted_initial_entry_margin_usdt"
        ] = None

    if tp_roi is not None:

        accepted_tp1 = Decimal(
            str(tp_roi["TP1"])
        )

        accepted_tp2 = Decimal(
            str(tp_roi["TP2"])
        )

        strategy[
            "tp1_net_roi_floor_percent"
        ] = float(accepted_tp1)

        strategy[
            "tp2_net_roi_floor_percent"
        ] = float(accepted_tp2)

    else:

        accepted_tp1 = None

        accepted_tp2 = None

        strategy[
            "tp1_net_roi_floor_percent"
        ] = None

        strategy[
            "tp2_net_roi_floor_percent"
        ] = None

    return {

        "accepted_entry_margin":

            Decimal(str(margin))

            if margin is not None

            else None,

        "accepted_tp1_net_roi":
            accepted_tp1,

        "accepted_tp2_net_roi":
            accepted_tp2,

        "entry_margin_configured":

            margin is not None,

        "tp_roi_configured":

            tp_roi is not None,

        "configuration_source":

            "PERSISTED_ACCEPTED_CONFIGURATION",
    }


# ============================================================
# 8.69 CURRENT ENTRY EXECUTABILITY
#
# SEPARATE FROM CONFIGURATION ACCEPTANCE.
#
# PRICE CAN CHANGE AFTER ACCEPTANCE.
#
# DO NOT CHANGE ACCEPTED RENDER VALUE.
#
# DO NOT REPEATEDLY REJECT ACCEPTED INPUT.
#
# RETURN CURRENT SIZING INFORMATION.
# ============================================================

def unit_8_current_entry_executability(
    config,
    context,
    contract,
    market_price
):

    market_symbol = contract["market_symbol"]

    accepted_margin = unit_8_accepted_configuration(

        context,

        market_symbol,

        "ENTRY_MARGIN"
    )

    accepted_roi = unit_8_accepted_configuration(

        context,

        market_symbol,

        "TP_NET_ROI"
    )

    if accepted_margin is None:

        return {

            "entry_executable":
                False,

            "reason":
                "NO_ACCEPTED_ENTRY_MARGIN",
        }

    if accepted_roi is None:

        return {

            "entry_executable":
                False,

            "reason":
                "NO_ACCEPTED_TP_ROI",
        }

    try:

        requested_roi = {

            "TP1": Decimal(
                str(accepted_roi["TP1"])
            ),

            "TP2": Decimal(
                str(accepted_roi["TP2"])
            ),
        }

        roi_minimums = unit_8_tp_minimums(

            config,

            contract,

            market_price
        )

        targets = unit_8_validate_tp_roi(

            requested_roi,

            roi_minimums
        )

        minimums = unit_8_minimum_entry_margin(

            config,

            contract,

            market_price,

            tp_targets=targets
        )

        sizing = unit_8_requested_margin_quantity(

            accepted_margin,

            minimums
        )

        maximum = contract.get(
            "maximum_quantity"
        )

        executable = sizing["executable"]

        if (

            maximum is not None

            and sizing["quantity"] > maximum
        ):

            executable = False

        return {

            "entry_executable":
                executable,

            "reason": (

                "EXECUTABLE"

                if executable

                else "CURRENT_MARKET_SIZING_INSUFFICIENT"
            ),

            "accepted_entry_margin":

                Decimal(str(accepted_margin)),

            "minimum_margin":

                minimums["minimum_margin"],

            "entry_quantity":

                sizing["quantity"],

            "allocation":

                sizing["allocation"],

            "tp_targets":
                targets,

            "minimums":
                minimums,

            "configuration_changed":
                False,
        }

    except Exception as exc:

        return {

            "entry_executable":
                False,

            "reason":

                "CURRENT_ENTRY_CALCULATION_ERROR: "

                + str(exc),

            "configuration_changed":
                False,
        }


# ============================================================
# 8.70 COMPLETE ENTRY CONFIGURATION CONTROLLER
#
# TP ROI AND ENTRY MARGIN REMAIN SEPARATE.
#
# ONE CONTROLLER FAILURE DOES NOT ERASE
# PREVIOUSLY ACCEPTED CONFIGURATION.
#
# NO ORDER SUBMISSION.
# ============================================================

def unit_8_entry_configuration(
    config,
    context,
    contract,
    market_price,
    position_snapshot,
    pending_entry_orders=None
):

    tp_result = None

    margin_result = None

    tp_error = None

    margin_error = None

    market_symbol = contract["market_symbol"]

    # --------------------------------------------------------
    # TP ROI CONTROLLER
    # --------------------------------------------------------

    try:

        tp_result = unit_8_tp_net_roi_control(

            config=config,

            context=context,

            contract=contract,

            market_price=market_price,

            position_snapshot=position_snapshot,

            pending_entry_orders=pending_entry_orders
        )

    except Exception as exc:

        tp_error = str(exc)

    # --------------------------------------------------------
    # CALCULATE TARGETS FROM ACCEPTED VALUES.
    #
    # DO NOT USE QUEUED OR REJECTED ROI VALUES.
    # --------------------------------------------------------

    accepted_targets = None

    accepted_roi = unit_8_accepted_configuration(

        context,

        market_symbol,

        "TP_NET_ROI"
    )

    if accepted_roi is not None:

        try:

            roi_minimums = unit_8_tp_minimums(

                config,

                contract,

                market_price
            )

            accepted_targets = (
                unit_8_validate_tp_roi(

                    {

                        "TP1": Decimal(
                            str(accepted_roi["TP1"])
                        ),

                        "TP2": Decimal(
                            str(accepted_roi["TP2"])
                        ),
                    },

                    roi_minimums
                )
            )

        except Exception as exc:

            tp_error = str(exc)

    # --------------------------------------------------------
    # ENTRY MARGIN CONTROLLER
    #
    # ALWAYS ATTEMPT EVEN IF TP CONFIGURATION
    # CONTROLLER EXPERIENCED AN ERROR.
    # --------------------------------------------------------

    try:

        margin_result = unit_8_entry_margin_control(

            config=config,

            context=context,

            contract=contract,

            market_price=market_price,

            position_snapshot=position_snapshot,

            pending_entry_orders=pending_entry_orders,

            tp_targets=accepted_targets
        )

    except Exception as exc:

        margin_error = str(exc)

    # --------------------------------------------------------
    # RESTORE EFFECTIVE ACCEPTED VALUES.
    # --------------------------------------------------------

    accepted = (
        unit_8_publish_accepted_configuration(

            config,

            context,

            market_symbol
        )
    )

    # --------------------------------------------------------
    # CURRENT MARKET EXECUTABILITY.
    #
    # NOT A NEW CONFIGURATION DECISION.
    # --------------------------------------------------------

    executable = (
        unit_8_current_entry_executability(

            config,

            context,

            contract,

            market_price
        )
    )

    return {

        "market_symbol":
            market_symbol,

        "tp_roi_result":
            tp_result,

        "entry_margin_result":
            margin_result,

        "accepted":
            accepted,

        "current_entry":
            executable,

        "tp_roi_error":
            tp_error,

        "entry_margin_error":
            margin_error,
    }


# ============================================================
# 8.71 OPTIONAL CONFIGURATION DIAGNOSTICS
#
# LOGGING DOES NOT SUBMIT ORDERS.
#
# TELEGRAM DELIVERY IMPLEMENTED IN PART 4.
# ============================================================

def unit_8_report_entry_configuration(
    result
):

    tp = result.get(
        "tp_roi_result"
    ) or {}

    margin = result.get(
        "entry_margin_result"
    ) or {}

    accepted = result["accepted"]

    current = result["current_entry"]

    log(

        "UNIT 8 TP NET ROI STATUS = "

        + str(
            tp.get("status")
        )
    )

    log(

        "UNIT 8 MINIMUM TP NET ROI = "

        + str(
            tp.get("minimum_value")
        )
    )

    log(

        "UNIT 8 ACCEPTED TP1 NET ROI = "

        + str(
            accepted["accepted_tp1_net_roi"]
        )
    )

    log(

        "UNIT 8 ACCEPTED TP2 NET ROI = "

        + str(
            accepted["accepted_tp2_net_roi"]
        )
    )

    log(

        "UNIT 8 ENTRY MARGIN STATUS = "

        + str(
            margin.get("status")
        )
    )

    log(

        "UNIT 8 REQUESTED ENTRY MARGIN = "

        + str(
            margin.get("requested_value")
        )
    )

    log(

        "UNIT 8 ACCEPTED ENTRY MARGIN = "

        + str(
            accepted["accepted_entry_margin"]
        )
    )

    log(

        "UNIT 8 MINIMUM REQUIRED MARGIN = "

        + str(

            current.get(

                "minimum_margin",

                margin.get("minimum_value")
            )
        )
    )

    log(

        "UNIT 8 CURRENT ENTRY QUANTITY = "

        + str(
            current.get("entry_quantity")
        )
    )

    log(

        "UNIT 8 CURRENT ENTRY EXECUTABLE = "

        + str(
            current["entry_executable"]
        )
    )

    log(

        "UNIT 8 CURRENT ENTRY REASON = "

        + str(
            current["reason"]
        )
    )

    if result["tp_roi_error"]:

        log(

            "UNIT 8 TP ROI ERROR = "

            + result["tp_roi_error"]
        )

    if result["entry_margin_error"]:

        log(

            "UNIT 8 ENTRY MARGIN ERROR = "

            + result["entry_margin_error"]
        )


# ============================================================
# END COMPLETE UNIT 8 V11 - PART 3
#
# INDEPENDENT MINIMUM ENTRY MARGIN.
# INDEPENDENT TP NET ROI CALCULATION.
# INDEPENDENT SYMMETRICAL QUANTITY SIZING.
# INDEPENDENT TP ALLOCATION.
#
# ACCEPT / REJECT / QUEUE / PERSIST.
# RETAIN PREVIOUS ACCEPTED CONFIGURATION.
# PERSISTENT NOTIFICATION EVENTS.
#
# NO UNIT 13 FORWARD DEPENDENCY.
# NO UNIT 7 SIZING DEPENDENCY.
# NO AVAILABLE BALANCE REJECTION.
# NO QUALIFIED SIGNAL REQUIREMENT.
# NO BOT_MODE DEPENDENCY.
# NO ORDER SUBMISSION.
#
# PART 4 STARTS AT ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 8 V11 - PART 4
#
# ADJUSTABLE HEDGE ATR CONFIGURATION
# PERSISTENT ACCEPTED ATR THRESHOLDS
# INDEPENDENT CONFIGURATION NOTIFICATIONS
# CONSOLIDATED TELEGRAM DELIVERY
#
# ZERO INDENTATION
# ============================================================


# ============================================================
# 8.72 HEDGE CONFIGURATION CONSTANTS
# ============================================================

UNIT_8_HEDGE_DEFAULT = "1,2,-1,-2"

UNIT_8_HEDGE_LEGACY_DB = (
    "/var/data/unit14_atr_configuration.sqlite3"
)

UNIT_8_HEDGE_SETTING = "HEDGE_ATR_THRESHOLDS"

UNIT_8_HEDGE_SCOPE = "__ACCOUNT_WIDE__"

UNIT_8_NOTIFICATION_LOCK = threading.RLock()

UNIT_8_TELEGRAM_TIMEOUT = 20

UNIT_8_NOTIFICATION_BATCH = 20

UNIT_8_NOTIFICATION_INTERVAL = 10

UNIT_8_NOTIFICATION_LAST_RUN = 0.0


# ============================================================
# 8.73 INDEPENDENT SIGNED ATR PARSER
#
# ORIGINAL RENDER FORMAT:
#
# HEDGE_ATR_THRESHOLDS=1,2,-1,-2
#
# H2 > H1 > 0
# R2 < R1 < 0
#
# NO AUTOMATIC CORRECTION.
# NO SILENT ADJUSTMENT.
# ============================================================

def unit_8_parse_hedge_thresholds(raw):

    if isinstance(raw, dict):

        values = [

            raw["h1"],

            raw["h2"],

            raw["r1"],

            raw["r2"],
        ]

    else:

        values = str(raw).strip().split(",")

    if len(values) != 4:

        raise ValueError(
            "Exactly four ATR thresholds required"
        )

    try:

        h1, h2, r1, r2 = [

            Decimal(str(value).strip())

            for value in values
        ]

    except (
        InvalidOperation,
        ValueError,
        TypeError
    ):

        raise ValueError(
            "Invalid ATR threshold number"
        ) from None

    if not all(

        value.is_finite()

        for value in (
            h1, h2, r1, r2
        )
    ):

        raise ValueError(
            "ATR thresholds must be finite"
        )

    if not (

        Decimal("0") < h1 < h2

        and r2 < r1 < Decimal("0")
    ):

        raise ValueError(

            "Required: H2 > H1 > 0; "

            "R2 < R1 < 0"
        )

    return {

        "h1": h1,

        "h2": h2,

        "r1": r1,

        "r2": r2,
    }


# ============================================================
# 8.74 CANONICAL HEDGE CONFIGURATION FORMAT
# ============================================================

def unit_8_hedge_threshold_text(values):

    thresholds = (
        unit_8_parse_hedge_thresholds(
            values
        )
    )

    return ",".join(

        unit_8_amount(
            thresholds[stage]
        )

        for stage in (
            "h1", "h2", "r1", "r2"
        )
    )


# ============================================================
# 8.75 ORIGINAL ACCEPTED ATR CONFIGURATION
#
# READ ONLY.
#
# PRESERVE PREVIOUS ACCEPTED VALUES
# DURING RECONSTRUCTION.
#
# NO DELETION OR MODIFICATION OF
# ORIGINAL UNIT 14 DATABASE.
# ============================================================

def unit_8_legacy_hedge_thresholds():

    if not os.path.isfile(
        UNIT_8_HEDGE_LEGACY_DB
    ):

        return None

    db = sqlite3.connect(

        Path(
            UNIT_8_HEDGE_LEGACY_DB
        ).resolve().as_uri() + "?mode=ro",

        uri=True,

        timeout=10
    )

    try:

        table = db.execute("""

            SELECT name

            FROM sqlite_master

            WHERE type = 'table'

            AND name = 'accepted_atr_configuration'

        """).fetchone()

        if table is None:

            return None

        row = db.execute("""

            SELECT value

            FROM accepted_atr_configuration

            WHERE id = 1

        """).fetchone()

        if row is None:

            return None

        return unit_8_parse_hedge_thresholds(
            row[0]
        )

    finally:

        db.close()


# ============================================================
# 8.76 ACCOUNT-WIDE ACCEPTED ATR INITIALIZATION
#
# PRIORITY:
#
# 1. CURRENT ACCOUNT ACCEPTED CONFIGURATION.
# 2. ORIGINAL DEMO ACCEPTED CONFIGURATION.
# 3. AGREED DEFAULT CONFIGURATION.
#
# INITIALIZATION DOES NOT CREATE
# A FALSE RENDER ACCEPTANCE NOTIFICATION.
# ============================================================

def unit_8_initialize_hedge_configuration(
    context
):

    account_id = context["account_id"]

    environment = context[
        "execution_environment"
    ]

    with UNIT_8_CONFIGURATION_LOCK:

        db = unit_8_configuration_db()

        try:

            db.execute(
                "BEGIN IMMEDIATE"
            )

            row = db.execute("""

                SELECT accepted_value

                FROM unit8_configuration_state

                WHERE account_id = ?

                AND market_symbol = ?

                AND setting = ?

            """, (

                account_id,

                UNIT_8_HEDGE_SCOPE,

                UNIT_8_HEDGE_SETTING

            )).fetchone()

            if (

                row is not None

                and row["accepted_value"] is not None
            ):

                accepted = (
                    unit_8_parse_hedge_thresholds(

                        unit_8_decode_configuration(
                            row["accepted_value"]
                        )
                    )
                )

                db.execute("COMMIT")

                return accepted

            accepted = None

            source = "AGREED_DEFAULT"

            # ------------------------------------------------
            # LEGACY DEMO CONFIGURATION MIGRATION
            #
            # DO NOT ASSIGN LEGACY DEMO
            # CONFIGURATION TO CASH ACCOUNT.
            # ------------------------------------------------

            if environment == "DEMO":

                try:

                    accepted = (
                        unit_8_legacy_hedge_thresholds()
                    )

                    if accepted is not None:

                        source = (
                            "LEGACY_DEMO_CONFIGURATION"
                        )

                except Exception as exc:

                    log(

                        "UNIT 8 LEGACY ATR READ ERROR = "

                        + type(exc).__name__
                    )

            if accepted is None:

                accepted = (
                    unit_8_parse_hedge_thresholds(
                        UNIT_8_HEDGE_DEFAULT
                    )
                )

            now = datetime.now(
                timezone.utc
            ).isoformat()

            db.execute("""

                INSERT INTO unit8_configuration_state (

                    account_id,

                    execution_environment,

                    market_symbol,

                    setting,

                    accepted_value,

                    requested_value,

                    queued_value,

                    decision_status,

                    decision_reason,

                    minimum_value,

                    updated_at
                )

                VALUES (
                    ?, ?, ?, ?, ?,
                    NULL, NULL, ?, ?, NULL, ?
                )

                ON CONFLICT (
                    account_id,
                    market_symbol,
                    setting
                )

                DO UPDATE SET

                    accepted_value =
                        excluded.accepted_value,

                    decision_status =
                        excluded.decision_status,

                    decision_reason =
                        excluded.decision_reason,

                    updated_at =
                        excluded.updated_at

            """, (

                account_id,

                environment,

                UNIT_8_HEDGE_SCOPE,

                UNIT_8_HEDGE_SETTING,

                unit_8_encode_configuration(
                    accepted
                ),

                "INITIALIZED",

                source,

                now
            ))

            db.execute("COMMIT")

            return accepted

        except Exception:

            if db.in_transaction:

                db.execute("ROLLBACK")

            raise

        finally:

            db.close()


# ============================================================
# 8.77 HEDGE CONFIGURATION NOTIFICATION
#
# DISPLAY ACCEPTED VALUES EVEN WHEN
# A NEW REQUEST IS REJECTED.
# ============================================================

def unit_8_hedge_configuration_message(
    status,
    requested,
    accepted,
    reason
):

    values = (
        unit_8_parse_hedge_thresholds(
            accepted
        )
    )

    return (

        f"HEDGE ATR CONFIGURATION {status}\n"

        f"Requested: {requested}\n"

        f"H1: {values['h1']:+f} ATR\n"

        f"H2: {values['h2']:+f} ATR\n"

        f"R1: {values['r1']:+f} ATR\n"

        f"R2: {values['r2']:+f} ATR\n"

        f"Reason: {reason}"
    )


# ============================================================
# 8.78 INDEPENDENT ADJUSTABLE ATR CONTROLLER
#
# RECEIVE.
# VALIDATE.
# ACCEPT OR REJECT.
# PERSIST.
# CREATE NOTIFICATION EVENT.
#
# NO POSITION FLAT REQUIREMENT.
# NO ACCOUNT BALANCE REQUIREMENT.
# NO MARKET PRICE REQUIREMENT.
# NO UNIT 13 REQUIREMENT.
# NO UNIT 14 REQUIREMENT.
# NO BOT_MODE REQUIREMENT.
#
# ATR CONFIGURATION IS ACCOUNT-WIDE.
# ============================================================

def unit_8_hedge_threshold_control(
    config,
    context
):

    previous = (
        unit_8_initialize_hedge_configuration(
            context
        )
    )

    raw = os.getenv(

        "HEDGE_ATR_THRESHOLDS",

        UNIT_8_HEDGE_DEFAULT
    ).strip()

    # --------------------------------------------------------
    # PARSE REQUESTED CONFIGURATION
    # --------------------------------------------------------

    try:

        requested = (
            unit_8_parse_hedge_thresholds(
                raw
            )
        )

    except (
        ValueError,
        TypeError,
        KeyError,
        InvalidOperation
    ) as exc:

        reason = str(exc)

        message = (
            unit_8_hedge_configuration_message(

                status="REJECTED",

                requested=raw,

                accepted=previous,

                reason=reason
            )
        )

        result = (
            unit_8_configuration_decision(

                context=context,

                market_symbol=UNIT_8_HEDGE_SCOPE,

                setting=UNIT_8_HEDGE_SETTING,

                requested={"raw": raw},

                status="REJECTED",

                reason=reason,

                message=message
            )
        )

        result["thresholds"] = previous

        return result

    # --------------------------------------------------------
    # RETAIN UNCHANGED ACCEPTED REQUEST
    #
    # NO REPEATED TELEGRAM MESSAGE.
    # --------------------------------------------------------

    retained = unit_8_retained_decision(

        context=context,

        market_symbol=UNIT_8_HEDGE_SCOPE,

        setting=UNIT_8_HEDGE_SETTING,

        requested=requested
    )

    if retained is not None:

        accepted = (
            unit_8_parse_hedge_thresholds(

                retained["accepted_value"]
            )
        )

        retained["thresholds"] = accepted

        return retained

    # --------------------------------------------------------
    # ACCEPT VALID CONFIGURATION
    #
    # NO NEED TO WAIT FOR POSITION CLOSURE.
    # --------------------------------------------------------

    message = (
        unit_8_hedge_configuration_message(

            status="ACCEPTED",

            requested=raw,

            accepted=requested,

            reason="VALID_CONFIGURATION"
        )
    )

    result = unit_8_configuration_decision(

        context=context,

        market_symbol=UNIT_8_HEDGE_SCOPE,

        setting=UNIT_8_HEDGE_SETTING,

        requested=requested,

        status="ACCEPTED",

        reason="VALID_CONFIGURATION",

        message=message
    )

    result["thresholds"] = (
        unit_8_parse_hedge_thresholds(

            result["accepted_value"]
        )
    )

    return result


# ============================================================
# 8.79 INDEPENDENT ACCEPTED ATR READER
#
# READ ACCEPTED VALUES ONLY.
#
# NO RENDER INPUT REVALIDATION.
# NO TELEGRAM NOTIFICATION.
# NO CONFIGURATION DECISION SIDE EFFECT.
# ============================================================

def unit_8_accepted_hedge_thresholds(
    context
):

    accepted = (
        unit_8_accepted_configuration(

            context,

            UNIT_8_HEDGE_SCOPE,

            UNIT_8_HEDGE_SETTING
        )
    )

    if accepted is None:

        return (
            unit_8_initialize_hedge_configuration(
                context
            )
        )

    return unit_8_parse_hedge_thresholds(
        accepted
    )


# ============================================================
# 8.80 PUBLISH ACCEPTED HEDGE CONFIGURATION
#
# SIGNED VALUES:
#
# H1 = POSITIVE
# H2 = POSITIVE
# R1 = NEGATIVE
# R2 = NEGATIVE
#
# ABSOLUTE RECOVERY DISTANCES ALSO
# AVAILABLE EXPLICITLY.
#
# NO ORDER EXECUTION.
# ============================================================

def unit_8_publish_hedge_configuration(
    config,
    context,
    thresholds=None
):

    if thresholds is None:

        thresholds = (
            unit_8_accepted_hedge_thresholds(
                context
            )
        )

    values = unit_8_parse_hedge_thresholds(
        thresholds
    )

    strategy = config.setdefault(
        "strategy", {}
    )

    hedge = {

        "h1":
            values["h1"],

        "h2":
            values["h2"],

        "r1":
            values["r1"],

        "r2":
            values["r2"],

        "h1_atr_multiplier":
            values["h1"],

        "h2_atr_multiplier":
            values["h2"],

        "r1_atr_multiplier":
            values["r1"],

        "r2_atr_multiplier":
            values["r2"],

        "r1_atr_distance":
            abs(values["r1"]),

        "r2_atr_distance":
            abs(values["r2"]),

        "atr_period":
            14,

        "dynamic_atr":
            True,

        "hedge_reference":
            "ORIGINAL_ENTRY",

        "recovery_reference":
            "ADVERSE_PEAK",

        "inclusive_thresholds":
            True,

        "combined_h1_h2":
            True,

        "combined_r1_r2":
            True,

        "direct_r1_after_h1":
            True,

        "configuration_source":
            "PERSISTED_ACCEPTED_ATR_CONFIGURATION",
    }

    strategy["hedge_atr_thresholds"] = hedge

    strategy["h1_atr_multiplier"] = float(
        values["h1"]
    )

    strategy["h2_atr_multiplier"] = float(
        values["h2"]
    )

    strategy["r1_atr_multiplier"] = float(
        values["r1"]
    )

    strategy["r2_atr_multiplier"] = float(
        values["r2"]
    )

    strategy["r1_atr_distance"] = float(
        abs(values["r1"])
    )

    strategy["r2_atr_distance"] = float(
        abs(values["r2"])
    )

    config["hedge_atr_thresholds"] = hedge

    return hedge


# ============================================================
# 8.81 COMPLETE HEDGE CONFIGURATION HANDOVER
#
# VALIDATION FAILURE RETAINS ACCEPTED VALUES.
#
# NO HEDGE EXECUTION AUTHORIZATION FLAG.
# ============================================================

def unit_8_hedge_configuration(
    config,
    context
):

    decision = unit_8_hedge_threshold_control(

        config,

        context
    )

    accepted = decision["thresholds"]

    handover = unit_8_publish_hedge_configuration(

        config,

        context,

        thresholds=accepted
    )

    return {

        "decision":
            decision,

        "accepted_thresholds":
            accepted,

        "hedge_configuration":
            handover,

        "status":
            decision["status"],

        "reason":
            decision["reason"],

        "decision_event_created":

            decision.get(
                "decision_event_created",
                False
            ),
    }


# ============================================================
# 8.82 OPTIONAL ATR CONFIGURATION REPORT
#
# REPORTING ONLY.
# ============================================================

def unit_8_report_hedge_configuration(
    result
):

    accepted = result[
        "accepted_thresholds"
    ]

    log(

        "UNIT 8 HEDGE ATR STATUS = "

        + str(result["status"])
    )

    log(

        "UNIT 8 ACCEPTED H1 ATR = "

        + str(accepted["h1"])
    )

    log(

        "UNIT 8 ACCEPTED H2 ATR = "

        + str(accepted["h2"])
    )

    log(

        "UNIT 8 ACCEPTED R1 ATR = "

        + str(accepted["r1"])
    )

    log(

        "UNIT 8 ACCEPTED R2 ATR = "

        + str(accepted["r2"])
    )


# ============================================================
# 8.83 CONSOLIDATED TELEGRAM CONFIGURATION
#
# ORIGINAL RENDER VARIABLE NAMES.
#
# NO ADDITIONAL TELEGRAM CREDENTIALS.
# NO UNIT 15 FORWARD DEPENDENCY.
#
# NEVER LOG BOT TOKEN.
# ============================================================

def unit_8_telegram_credentials():

    token = os.getenv(

        "TELEGRAM_BOT_TOKEN",

        ""
    ).strip()

    chat_id = os.getenv(

        "TELEGRAM_CHAT_ID",

        ""
    ).strip()

    return {

        "token":
            token,

        "chat_id":
            chat_id,

        "available":

            bool(token and chat_id),
    }


# ============================================================
# 8.84 TELEGRAM MESSAGE TRANSPORT
#
# SINGLE SEND ATTEMPT PER INVOCATION.
#
# EXPLICIT REJECTION:
# TELEGRAM CONFIRMED MESSAGE NOT ACCEPTED.
#
# DELIVERY UNKNOWN:
# REQUEST MAY HAVE REACHED TELEGRAM.
#
# DO NOT AUTOMATICALLY RESEND AN
# AMBIGUOUSLY DELIVERED MESSAGE.
# ============================================================

def unit_8_telegram_send(message):

    credentials = (
        unit_8_telegram_credentials()
    )

    if not credentials["available"]:

        return {

            "status":
                "NOT_CONFIGURED",

            "delivered":
                False,

            "message_id":
                None,

            "retry_after":
                None,

            "error":
                "TELEGRAM_CREDENTIALS_MISSING",
        }

    token = credentials["token"]

    chat_id = credentials["chat_id"]

    message = str(message)

    if not message.strip():

        return {

            "status":
                "REJECTED",

            "delivered":
                False,

            "message_id":
                None,

            "retry_after":
                None,

            "error":
                "EMPTY_TELEGRAM_MESSAGE",
        }

    if len(message) > 4096:

        return {

            "status":
                "REJECTED",

            "delivered":
                False,

            "message_id":
                None,

            "retry_after":
                None,

            "error":
                "TELEGRAM_MESSAGE_TOO_LONG",
        }

    url = (

        "https://api.telegram.org/bot"

        + token

        + "/sendMessage"
    )

    body = urllib.parse.urlencode({

        "chat_id":
            chat_id,

        "text":
            message,

    }).encode("utf-8")

    request = urllib.request.Request(

        url,

        data=body,

        method="POST"
    )

    # --------------------------------------------------------
    # ACTUAL TELEGRAM REQUEST
    # --------------------------------------------------------

    try:

        with urllib.request.urlopen(

            request,

            timeout=UNIT_8_TELEGRAM_TIMEOUT

        ) as response:

            reply = json.loads(

                response.read().decode(
                    "utf-8"
                )
            )

    # --------------------------------------------------------
    # EXPLICIT HTTP RESPONSE
    # --------------------------------------------------------

    except urllib.error.HTTPError as exc:

        reply = {}

        try:

            reply = json.loads(

                exc.read().decode(
                    "utf-8"
                )
            )

        except Exception:

            pass

        description = str(

            reply.get(
                "description",
                ""
            )

            if isinstance(reply, dict)

            else ""

        ).replace(
            token,
            "[REDACTED]"
        )[:200]

        retry_after = None

        if isinstance(reply, dict):

            parameters = reply.get(
                "parameters"
            ) or {}

            if isinstance(parameters, dict):

                retry_after = parameters.get(
                    "retry_after"
                )

        # ----------------------------------------------------
        # EXPLICIT RATE LIMIT
        # ----------------------------------------------------

        if exc.code == 429:

            return {

                "status":
                    "RETRY",

                "delivered":
                    False,

                "message_id":
                    None,

                "retry_after":

                    retry_after or 60,

                "error":
                    "TELEGRAM_RATE_LIMIT",
            }

        # ----------------------------------------------------
        # SERVER ERROR MAY BE AMBIGUOUS.
        # ----------------------------------------------------

        if exc.code >= 500:

            status = "DELIVERY_UNKNOWN"

        elif (

            isinstance(reply, dict)

            and reply.get("ok") is False
        ):

            status = "REJECTED"

        else:

            status = "DELIVERY_UNKNOWN"

        return {

            "status":
                status,

            "delivered":
                False,

            "message_id":
                None,

            "retry_after":
                None,

            "error":

                "TELEGRAM_HTTP_"

                + str(exc.code)

                + " "

                + description,
        }

    # --------------------------------------------------------
    # CONNECTION OR RESPONSE FAILURE
    #
    # NO AUTOMATIC DUPLICATE MESSAGE.
    # --------------------------------------------------------

    except Exception as exc:

        return {

            "status":
                "DELIVERY_UNKNOWN",

            "delivered":
                False,

            "message_id":
                None,

            "retry_after":
                None,

            "error":

                "TELEGRAM_CONNECTION_"

                + type(exc).__name__,
        }

    # --------------------------------------------------------
    # VALIDATE TELEGRAM RESPONSE
    # --------------------------------------------------------

    if not isinstance(reply, dict):

        return {

            "status":
                "DELIVERY_UNKNOWN",

            "delivered":
                False,

            "message_id":
                None,

            "retry_after":
                None,

            "error":
                "INVALID_TELEGRAM_RESPONSE",
        }

    if reply.get("ok") is not True:

        description = str(

            reply.get(
                "description",
                ""
            )

        ).replace(

            token,

            "[REDACTED]"

        )[:200]

        return {

            "status":
                "REJECTED",

            "delivered":
                False,

            "message_id":
                None,

            "retry_after":
                None,

            "error":

                "TELEGRAM_API_REJECTED "

                + description,
        }

    result = reply.get("result")

    if not isinstance(result, dict):

        result = {}

    message_id = result.get(
        "message_id"
    )

    if message_id is None:

        return {

            "status":
                "DELIVERY_UNKNOWN",

            "delivered":
                False,

            "message_id":
                None,

            "retry_after":
                None,

            "error":
                "TELEGRAM_MESSAGE_ID_MISSING",
        }

    return {

        "status":
            "DELIVERED",

        "delivered":
            True,

        "message_id":
            str(message_id),

        "retry_after":
            None,

        "error":
            None,
    }


# ============================================================
# 8.85 NOTIFICATION DATABASE SCHEMA EXTENSION
#
# PRESERVE ORIGINAL EVENTS.
#
# ADD DELIVERY ACCOUNTING.
#
# NO DATABASE DELETION.
# ============================================================

def unit_8_add_notification_columns(
    db,
    table
):

    allowed_tables = {

        "symbol_events",

        "unit8_configuration_events",
    }

    if table not in allowed_tables:

        raise ValueError(
            "INVALID NOTIFICATION TABLE"
        )

    existing = {

        row[1]

        for row in db.execute(

            f"PRAGMA table_info({table})"
        ).fetchall()
    }

    columns = {

        "delivery_status":

            "TEXT NOT NULL DEFAULT 'PENDING'",

        "delivery_attempts":

            "INTEGER NOT NULL DEFAULT 0",

        "telegram_message_id":

            "TEXT",

        "delivery_error":

            "TEXT",

        "next_attempt_at":

            "REAL NOT NULL DEFAULT 0",

        "delivery_started_at":

            "REAL",

        "delivered_at":

            "TEXT",
    }

    for name, definition in columns.items():

        if name in existing:

            continue

        db.execute(

            f"ALTER TABLE {table} "

            f"ADD COLUMN {name} {definition}"
        )

    if table == "symbol_events":

        db.execute("""

            UPDATE symbol_events

            SET delivery_status = 'DELIVERED'

            WHERE delivered = 1

            AND delivery_status != 'DELIVERED'

        """)


# ============================================================
# 8.86 OPEN NOTIFICATION SOURCE
#
# BOTH EXISTING EVENT DATABASES.
#
# NO ADDITIONAL DATABASE REQUIRED.
# ============================================================

def unit_8_notification_source(source):

    if source == "SYMBOL":

        db = unit_8_symbol_switch_db()

        table = "symbol_events"

    elif source == "CONFIGURATION":

        db = unit_8_configuration_db()

        table = "unit8_configuration_events"

    else:

        raise ValueError(
            "UNKNOWN NOTIFICATION SOURCE"
        )

    try:

        db.execute("BEGIN IMMEDIATE")

        unit_8_add_notification_columns(

            db,

            table
        )

        db.execute("COMMIT")

        return db, table

    except Exception:

        if db.in_transaction:

            db.execute("ROLLBACK")

        db.close()

        raise


# ============================================================
# 8.87 RECOVER INTERRUPTED DELIVERY STATE
#
# IF PROCESS RESTARTS DURING MESSAGE SEND,
# DELIVERY RESULT MAY BE UNKNOWN.
#
# DO NOT ASSUME FAILURE.
# DO NOT AUTOMATICALLY RESEND.
#
# CONFIGURATION ACCEPTANCE REMAINS VALID.
# ============================================================

def unit_8_recover_notification_state(
    source
):

    db, table = (
        unit_8_notification_source(
            source
        )
    )

    try:

        cutoff = time.time() - 120

        cursor = db.execute(

            f"""

            UPDATE {table}

            SET

                delivery_status =
                    'DELIVERY_UNKNOWN',

                delivery_error =
                    'INTERRUPTED_DELIVERY'

            WHERE delivery_status = 'SENDING'

            AND delivery_started_at <= ?

            """,

            (cutoff,)
        )

        return cursor.rowcount

    finally:

        db.close()


# ============================================================
# 8.88 CLAIM NEXT NOTIFICATION ATOMICALLY
#
# PREVENT MULTIPLE WORKERS FROM CLAIMING
# THE SAME EVENT.
#
# DATABASE TRANSACTION COMPLETES BEFORE
# TELEGRAM NETWORK REQUEST.
# ============================================================

def unit_8_claim_notification(
    source
):

    db, table = (
        unit_8_notification_source(
            source
        )
    )

    try:

        db.execute("BEGIN IMMEDIATE")

        row = db.execute(

            f"""

            SELECT *

            FROM {table}

            WHERE delivery_status IN (
                'PENDING',
                'RETRY'
            )

            AND next_attempt_at <= ?

            ORDER BY event_id ASC

            LIMIT 1

            """,

            (time.time(),)

        ).fetchone()

        if row is None:

            db.execute("COMMIT")

            return None

        event = dict(row)

        event_id = event["event_id"]

        db.execute(

            f"""

            UPDATE {table}

            SET

                delivery_status = 'SENDING',

                delivery_attempts =
                    delivery_attempts + 1,

                delivery_started_at = ?

            WHERE event_id = ?

            """,

            (

                time.time(),

                event_id
            )
        )

        db.execute("COMMIT")

        event["source"] = source

        event["delivery_status"] = (
            "SENDING"
        )

        event["delivery_attempts"] = (

            int(
                event.get(
                    "delivery_attempts",
                    0
                )
            )

            + 1
        )

        return event

    except Exception:

        if db.in_transaction:

            db.execute("ROLLBACK")

        raise

    finally:

        db.close()


# ============================================================
# 8.89 PERSIST TELEGRAM DELIVERY RESULT
#
# ONLY CONFIRMED TELEGRAM SUCCESS
# MARKS EVENT AS DELIVERED.
#
# NO CHANGE TO ACCEPTED CONFIGURATION.
# ============================================================

def unit_8_finish_notification(
    event,
    result
):

    source = event["source"]

    event_id = event["event_id"]

    status = result["status"]

    if status not in {

        "DELIVERED",

        "RETRY",

        "REJECTED",

        "DELIVERY_UNKNOWN",

        "NOT_CONFIGURED",
    }:

        status = "DELIVERY_UNKNOWN"

    next_attempt_at = 0

    delivered_at = None

    message_id = None

    if status == "DELIVERED":

        delivered_at = datetime.now(
            timezone.utc
        ).isoformat()

        message_id = result["message_id"]

    elif status == "RETRY":

        try:

            delay = float(

                result.get(
                    "retry_after"
                ) or 60
            )

            if not math.isfinite(delay):

                delay = 60

        except (
            ValueError,
            TypeError
        ):

            delay = 60

        next_attempt_at = (

            time.time()

            + max(1, delay)
        )

    elif status == "NOT_CONFIGURED":

        status = "RETRY"

        next_attempt_at = (

            time.time()

            + 60
        )

    db, table = (
        unit_8_notification_source(
            source
        )
    )

    try:

        db.execute("BEGIN IMMEDIATE")

        db.execute(

            f"""

            UPDATE {table}

            SET

                delivery_status = ?,

                telegram_message_id = ?,

                delivery_error = ?,

                next_attempt_at = ?,

                delivered_at = ?

            WHERE event_id = ?

            AND delivery_status = 'SENDING'

            """,

            (

                status,

                message_id,

                result.get("error"),

                next_attempt_at,

                delivered_at,

                event_id
            )
        )

        # ----------------------------------------------------
        # ORIGINAL SYMBOL EVENTS COMPATIBILITY
        # ----------------------------------------------------

        if (

            source == "SYMBOL"

            and status == "DELIVERED"
        ):

            db.execute("""

                UPDATE symbol_events

                SET delivered = 1

                WHERE event_id = ?

                AND delivery_status = 'DELIVERED'

            """, (

                event_id,

            ))

        db.execute("COMMIT")

        return {

            "source":
                source,

            "event_id":
                event_id,

            "status":
                status,

            "message_id":
                message_id,

            "delivered_at":
                delivered_at,
        }

    except Exception:

        if db.in_transaction:

            db.execute("ROLLBACK")

        raise

    finally:

        db.close()


# ============================================================
# 8.90 INDEPENDENT NOTIFICATION DELIVERY
#
# NO BOT_MODE REQUIREMENT.
# NO SIGNAL REQUIREMENT.
# NO POSITION REQUIREMENT.
# NO BALANCE REQUIREMENT.
#
# TELEGRAM FAILURE DOES NOT INVALIDATE
# ACCEPTED CONFIGURATION.
# ============================================================

def unit_8_deliver_notification(
    source
):

    event = unit_8_claim_notification(
        source
    )

    if event is None:

        return None

    result = unit_8_telegram_send(

        event["message"]
    )

    delivery = unit_8_finish_notification(

        event,

        result
    )

    log(

        "UNIT 8 NOTIFICATION SOURCE = "

        + source
    )

    log(

        "UNIT 8 NOTIFICATION EVENT = "

        + str(event["event_id"])
    )

    log(

        "UNIT 8 NOTIFICATION STATUS = "

        + str(delivery["status"])
    )

    if result.get("error"):

        log(

            "UNIT 8 TELEGRAM ERROR = "

            + str(result["error"])
        )

    return delivery


# ============================================================
# 8.91 CONSOLIDATED NOTIFICATION SCAN
#
# SYMBOL EVENTS.
# ENTRY MARGIN EVENTS.
# TP ROI EVENTS.
# HEDGE ATR EVENTS.
#
# EACH EVENT DELIVERED INDEPENDENTLY.
#
# ONE FAILED SOURCE DOES NOT PREVENT
# PROCESSING THE OTHER SOURCE.
#
# RUN FROM REPORTING WORKER,
# NOT CRITICAL ORDER EXECUTION THREAD.
# ============================================================

def unit_8_notification_scan(
    limit=UNIT_8_NOTIFICATION_BATCH,
    force=False
):

    global UNIT_8_NOTIFICATION_LAST_RUN

    limit = max(
        1,
        int(limit)
    )

    with UNIT_8_NOTIFICATION_LOCK:

        now = time.monotonic()

        elapsed = (

            now

            - UNIT_8_NOTIFICATION_LAST_RUN
        )

        if (

            not force

            and elapsed < UNIT_8_NOTIFICATION_INTERVAL
        ):

            return {

                "status":
                    "NOTIFICATION_INTERVAL",

                "processed":
                    0,

                "results":
                    [],

                "errors":
                    {},
            }

        UNIT_8_NOTIFICATION_LAST_RUN = now

        credentials = (
            unit_8_telegram_credentials()
        )

        if not credentials["available"]:

            return {

                "status":
                    "TELEGRAM_NOT_CONFIGURED",

                "processed":
                    0,

                "results":
                    [],

                "errors":
                    {},
            }

        sources = (

            "SYMBOL",

            "CONFIGURATION"
        )

        results = []

        errors = {}

        paused_sources = set()

        # ----------------------------------------------------
        # RECOVER INTERRUPTED NOTIFICATIONS
        # ----------------------------------------------------

        for source in sources:

            try:

                unit_8_recover_notification_state(
                    source
                )

            except Exception as exc:

                errors[source] = (

                    type(exc).__name__

                    + ": "

                    + str(exc)
                )

                paused_sources.add(
                    source
                )

        # ----------------------------------------------------
        # FAIR PROCESSING OF BOTH EVENT SOURCES
        # ----------------------------------------------------

        while len(results) < limit:

            progressed = False

            for source in sources:

                if source in paused_sources:

                    continue

                if len(results) >= limit:

                    break

                try:

                    delivery = (
                        unit_8_deliver_notification(
                            source
                        )
                    )

                    if delivery is None:

                        continue

                    results.append(
                        delivery
                    )

                    progressed = True

                    if delivery["status"] == "RETRY":

                        return {

                            "status":
                                "TELEGRAM_RETRY_PENDING",

                            "processed":
                                len(results),

                            "results":
                                results,

                            "errors":
                                errors,
                        }

                    if delivery["status"] in {

                        "DELIVERY_UNKNOWN",

                        "REJECTED"
                    }:

                        paused_sources.add(
                            source
                        )

                except Exception as exc:

                    errors[source] = (

                        type(exc).__name__

                        + ": "

                        + str(exc)
                    )

                    paused_sources.add(
                        source
                    )

            if not progressed:

                break

        return {

            "status": (

                "COMPLETED_WITH_ERRORS"

                if errors

                else "COMPLETED"
            ),

            "processed":
                len(results),

            "results":
                results,

            "errors":
                errors,
        }


# ============================================================
# 8.92 NOTIFICATION STATUS INSPECTION
#
# READ DELIVERY ACCOUNTING.
#
# NO MESSAGE RESEND.
# NO CONFIGURATION MUTATION.
# ============================================================

def unit_8_notification_status():

    summary = {}

    errors = {}

    for source in (

        "SYMBOL",

        "CONFIGURATION"
    ):

        try:

            db, table = (
                unit_8_notification_source(
                    source
                )
            )

            try:

                rows = db.execute(

                    f"""

                    SELECT

                        delivery_status,

                        COUNT(*) AS total

                    FROM {table}

                    GROUP BY delivery_status

                    """

                ).fetchall()

                summary[source] = {

                    row["delivery_status"]:

                        row["total"]

                    for row in rows
                }

            finally:

                db.close()

        except Exception as exc:

            errors[source] = str(exc)

    return {

        "notification_sources":
            summary,

        "errors":
            errors,
    }


# ============================================================
# 8.93 READ UNRESOLVED NOTIFICATIONS
#
# DELIVERY_UNKNOWN AND REJECTED EVENTS
# REMAIN AVAILABLE FOR INSPECTION.
#
# NO AUTOMATIC HISTORY DELETION.
# ============================================================

def unit_8_unresolved_notifications(
    limit=50
):

    unresolved = []

    limit = max(
        1,
        int(limit)
    )

    for source in (

        "SYMBOL",

        "CONFIGURATION"
    ):

        db, table = (
            unit_8_notification_source(
                source
            )
        )

        try:

            rows = db.execute(

                f"""

                SELECT *

                FROM {table}

                WHERE delivery_status IN (

                    'DELIVERY_UNKNOWN',

                    'REJECTED',

                    'SENDING'
                )

                ORDER BY event_id DESC

                LIMIT ?

                """,

                (limit,)

            ).fetchall()

            for row in rows:

                event = dict(row)

                event["source"] = source

                unresolved.append(
                    event
                )

        finally:

            db.close()

    return unresolved


# ============================================================
# 8.94 EXPLICIT NOTIFICATION REQUEUE
#
# OPTIONAL ADMINISTRATIVE RECOVERY.
#
# ONLY CALL WHEN USER HAS CONFIRMED
# THAT RESENDING IS APPROPRIATE.
#
# NO AUTOMATIC REQUEUE OF UNKNOWN DELIVERY.
#
# NO NEW CONFIGURATION DECISION EVENT.
# ============================================================

def unit_8_requeue_notification(
    source,
    event_id
):

    db, table = (
        unit_8_notification_source(
            source
        )
    )

    try:

        cursor = db.execute(

            f"""

            UPDATE {table}

            SET

                delivery_status = 'PENDING',

                next_attempt_at = 0,

                delivery_started_at = NULL,

                delivery_error = NULL

            WHERE event_id = ?

            AND delivery_status IN (

                'REJECTED',

                'DELIVERY_UNKNOWN'
            )

            """,

            (int(event_id),)
        )

        return {

            "source":
                source,

            "event_id":
                int(event_id),

            "requeued":
                cursor.rowcount == 1,
        }

    finally:

        db.close()


# ============================================================
# 8.95 COMPLETE CONFIGURATION NOTIFICATION REPORT
#
# OPTIONAL LOGGING.
#
# NO ORDER EXECUTION.
# ============================================================

def unit_8_report_notification_status():

    result = (
        unit_8_notification_status()
    )

    for source, statuses in result[
        "notification_sources"
    ].items():

        log(

            "UNIT 8 "

            + source

            + " NOTIFICATION STATUS = "

            + str(statuses)
        )

    for source, error in result[
        "errors"
    ].items():

        log(

            "UNIT 8 "

            + source

            + " NOTIFICATION ERROR = "

            + str(error)
        )

    return result


# ============================================================
# END COMPLETE UNIT 8 V11 - PART 4
#
# ADJUSTABLE H1 H2 R1 R2 ATR THRESHOLDS.
# SIGNED RECOVERY INDICES.
# ORIGINAL RENDER VARIABLE PRESERVED.
# ACCOUNT-WIDE ACCEPTED CONFIGURATION.
# ORIGINAL ATR DATABASE READ COMPATIBILITY.
# PERSISTENT ACCEPTANCE AND REJECTION.
#
# CONSOLIDATED TELEGRAM DELIVERY.
# INDEPENDENT CONFIGURATION EVENT ACCOUNTING.
# NO REPEATED DECISION EVENTS.
# NO AUTOMATIC AMBIGUOUS DELIVERY RESEND.
#
# NO POSITION FLAT REQUIREMENT FOR ATR.
# NO BOT_MODE DEPENDENCY.
# NO UNIT 13 DEPENDENCY.
# NO UNIT 14 DEPENDENCY.
# NO UNIT 15 FORWARD DEPENDENCY.
# NO EXCHANGE ORDER SUBMISSION.
# NO AUTOMATIC DATABASE DELETION.
#
# PART 5 STARTS AT ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 8 V11 - PART 5
#
# COMPLETE ACCOUNT CONTROLLER
# INDEPENDENT POSITION MANAGEMENT HANDOVER
# ACCEPTED CONFIGURATION HANDOVER
# DIRECTIONAL ENTRY SIZING
# UNIT 9 TRADE PLAN HANDOVER
#
# ZERO INDENTATION
# ============================================================


UNIT_8_VERSION = "UNIT8_V11_DYNAMIC"

UNIT_8_LAST_RESULT = None


# ============================================================
# 8.96 INDEPENDENT COMPONENT EXECUTION
#
# COMPONENT FAILURE DOES NOT TERMINATE
# THE REMAINING ACCOUNT SCAN.
# ============================================================

def unit_8_component(
    name,
    function,
    errors,
    *args,
    **kwargs
):

    try:

        return function(
            *args,
            **kwargs
        )

    except Exception as exc:

        errors[name] = (

            type(exc).__name__

            + ": "

            + str(exc)
        )

        log(

            "UNIT 8 "

            + name

            + " ERROR = "

            + errors[name]
        )

        return None


# ============================================================
# 8.97 ACTIVE SYMBOL HANDOVER
#
# PUBLISH ACTIVE SYMBOL PAIR.
#
# REQUESTED SYMBOL IS NOT NECESSARILY
# THE CURRENT ACTIVE SYMBOL.
# ============================================================

def unit_8_publish_active_symbols(
    config,
    market_symbol,
    order_symbol
):

    market_symbol = str(
        market_symbol
    ).strip().upper()

    order_symbol = str(
        order_symbol
    ).strip().upper()

    exchange = config.setdefault(
        "exchange", {}
    )

    exchange.update({

        "market_symbol":
            market_symbol,

        "active_market_symbol":
            market_symbol,

        "demo_order_symbol":
            order_symbol,

        "order_symbol":
            order_symbol,

        "active_order_symbol":
            order_symbol,
    })

    config.update({

        "market_symbol":
            market_symbol,

        "active_market_symbol":
            market_symbol,

        "demo_order_symbol":
            order_symbol,

        "order_symbol":
            order_symbol,

        "active_order_symbol":
            order_symbol,
    })

    return {

        "market_symbol":
            market_symbol,

        "order_symbol":
            order_symbol,
    }


# ============================================================
# 8.98 CURRENT MARKET SNAPSHOT
#
# USE PROVIDED SNAPSHOT WHEN IT MATCHES
# THE ACTIVE MARKET SYMBOL.
#
# OTHERWISE OBTAIN THE ACTIVE SYMBOL PRICE.
#
# NO HARDCODED MARKET SYMBOL.
# ============================================================

def unit_8_current_market(
    config,
    market_symbol,
    market_snapshot=None
):

    if isinstance(
        market_snapshot,
        dict
    ):

        snapshot_symbol = str(

            market_snapshot.get(
                "symbol", ""
            )

        ).strip().upper()

        price = market_snapshot.get(
            "price"
        )

        if price is None:

            price = market_snapshot.get(
                "live_mark_price"
            )

        received = market_snapshot.get(
            "received_time_ms"
        )

        if received is None:

            received = market_snapshot.get(
                "exchange_time_ms"
            )

        if (

            snapshot_symbol == market_symbol

            and price is not None

            and received is not None
        ):

            age = (

                int(time.time() * 1000)

                - int(received)
            )

            if -15000 <= age <= 120000:

                return {

                    **market_snapshot,

                    "symbol":
                        market_symbol,

                    "price":

                        unit_8_decimal(

                            price,

                            "MARK PRICE",

                            allow_zero=False
                        ),
                }

    snapshot = weex_mark_price(

        symbol=market_symbol,

        config=config
    )

    return {

        **snapshot,

        "price":

            unit_8_decimal(

                snapshot["price"],

                "MARK PRICE",

                allow_zero=False
            ),
    }


# ============================================================
# 8.99 ACCOUNT-WIDE POSITION SUMMARY
#
# EXISTING POSITIONS ARE NOT LIMITED TO
# THE CURRENT ENTRY CANDIDATE SYMBOL.
#
# UNKNOWN ACCOUNT STATE IS NOT FLAT.
# ============================================================

def unit_8_position_summary(
    position_snapshot
):

    if not isinstance(
        position_snapshot,
        dict
    ):

        return {

            "positions_received":
                False,

            "position_flat":
                None,

            "open_positions":
                None,

            "open_position_count":
                None,

            "open_position_symbols":
                [],
        }

    positions = position_snapshot.get(
        "open_positions"
    )

    received = position_snapshot.get(

        "positions_received",

        position_snapshot.get(
            "positions_verified",
            False
        )
    )

    if (

        not received

        or not isinstance(
            positions,
            (list, tuple)
        )
    ):

        return {

            "positions_received":
                False,

            "position_flat":
                None,

            "open_positions":
                None,

            "open_position_count":
                None,

            "open_position_symbols":
                [],
        }

    symbols = set()

    for position in positions:

        symbol = (

            position.get("order_symbol")

            or position.get("symbol")

            or position.get("demo_symbol")
        )

        if symbol:

            symbols.add(

                str(symbol).strip().upper()
            )

    return {

        "positions_received":
            True,

        "position_flat":
            len(positions) == 0,

        "open_positions":
            list(positions),

        "open_position_count":
            len(positions),

        "open_position_symbols":
            sorted(symbols),
    }


# ============================================================
# 8.100 INDEPENDENT MANAGEMENT HANDOVER
#
# NO ENTRY MARGIN ACCEPTANCE REQUIREMENT.
# NO TP CONFIGURATION ACCEPTANCE REQUIREMENT.
# NO QUALIFIED SIGNAL REQUIREMENT.
# NO BOT_MODE REQUIREMENT.
# NO AVAILABLE BALANCE REQUIREMENT.
#
# EXISTING POSITION INFORMATION IS
# HANDED OVER EVEN IF NEW ENTRY IS IDLE.
# ============================================================

def unit_8_management_handover(
    config,
    context,
    balance,
    position_summary,
    contract=None,
    market=None,
    hedge=None
):

    positions = position_summary.get(
        "open_positions"
    )

    contracts = {}

    marks = {}

    if isinstance(contract, dict):

        symbol = contract.get(
            "market_symbol"
        )

        if symbol:

            contracts[symbol] = contract

    if isinstance(market, dict):

        symbol = market.get(
            "symbol"
        )

        if symbol:

            marks[symbol] = market.get(
                "price"
            )

    return {

        "execution_environment":

            context.get(
                "execution_environment"
            ),

        "account_id":

            context.get(
                "account_id"
            ),

        "positions_received":

            position_summary[
                "positions_received"
            ],

        "positions":
            positions,

        "open_positions":
            positions,

        "open_position_count":

            position_summary[
                "open_position_count"
            ],

        "open_position_symbols":

            position_summary[
                "open_position_symbols"
            ],

        "position_flat":

            position_summary[
                "position_flat"
            ],

        "balance":
            balance,

        "contracts":
            contracts,

        "marks":
            marks,

        "hedge_configuration":
            hedge,

        "management_independent_of_entry":
            True,

        "management_independent_of_bot_mode":
            True,

        "management_independent_of_balance":
            True,

        "management_required":

            bool(positions),

        "exchange_write":
            False,
    }


# ============================================================
# 8.101 ENTRY CANDIDATE EXTRACTION
#
# UNIT 7 PROVIDES THE ENTRY CANDIDATE.
#
# NO MANDATORY UNIT VERSION CHECK.
#
# NO SECOND STRATEGY CLASSIFICATION.
#
# UNIT 8 DOES NOT REPEAT UNIT 5 OR UNIT 6.
# ============================================================

def unit_8_entry_candidate(
    unit_7_result
):

    if not isinstance(
        unit_7_result,
        dict
    ):

        return {

            "ready":
                False,

            "direction":
                "NONE",

            "active_mode":
                "NONE",

            "reason":
                "NO_ENTRY_CANDIDATE",
        }

    plan = unit_7_result.get(
        "trade_plan"
    )

    if not isinstance(plan, dict):

        plan = {}

    direction = str(

        unit_7_result.get("direction")

        or plan.get("direction")

        or "NONE"

    ).strip().upper()

    mode = str(

        unit_7_result.get("active_mode")

        or plan.get("active_mode")

        or "NONE"

    ).strip().upper()

    ready = unit_7_result.get(
        "entry_eligible"
    )

    if ready is None:

        ready = unit_7_result.get(
            "trade_plan_ready"
        )

    if ready is None:

        ready = unit_7_result.get(
            "execution_intent"
        )

    if ready is None:

        ready = unit_7_result.get(
            "qualified",
            False
        )

    valid = (

        ready is True

        and direction in (
            "LONG", "SHORT"
        )

        and mode in (

            "SCALP",

            "STRUCTURE",

            "BREAKOUT"
        )
    )

    return {

        "ready":
            valid,

        "direction":
            direction,

        "active_mode":
            mode,

        "symbol":

            unit_7_result.get("symbol")

            or unit_7_result.get(
                "market_symbol"
            ),

        "reason": (

            "ENTRY_CANDIDATE_READY"

            if valid

            else "NO_QUALIFIED_ENTRY_CANDIDATE"
        ),

        "source":
            unit_7_result,
    }


# ============================================================
# 8.102 INDEPENDENT BOT MODE
#
# BOT_MODE ONLY CONTROLS NEW
# AUTOMATED ENTRY.
# ============================================================

def unit_8_new_entry_enabled(
    config
):

    controls = config.get(
        "controls", {}
    )

    mode = os.getenv(

        "BOT_MODE",

        str(

            controls.get(

                "BOT_MODE",

                config.get(
                    "bot_mode",
                    "RUN"
                )
            )
        )

    ).strip().upper()

    return {

        "bot_mode":
            mode,

        "new_entry_enabled":
            mode == "RUN",
    }


# ============================================================
# 8.103 DIRECTIONAL ENTRY SIZING
#
# CONFIGURATION ACCEPTANCE USES THE
# CONSERVATIVE TWO-DIRECTION MINIMUM.
#
# ACTUAL ENTRY USES THE LEVERAGE
# OF THE SELECTED DIRECTION.
#
# NO API LEVERAGE MODIFICATION.
#
# NO AUTOMATIC INCREASE OF ACCEPTED MARGIN.
# ============================================================

def unit_8_directional_entry_sizing(
    config,
    context,
    contract,
    market_price,
    direction
):

    direction = str(
        direction
    ).strip().upper()

    if direction not in (
        "LONG", "SHORT"
    ):

        raise ValueError(
            "INVALID ENTRY DIRECTION"
        )

    symbol = contract["market_symbol"]

    margin = unit_8_accepted_configuration(

        context,

        symbol,

        "ENTRY_MARGIN"
    )

    accepted_roi = (
        unit_8_accepted_configuration(

            context,

            symbol,

            "TP_NET_ROI"
        )
    )

    if margin is None:

        return {

            "executable":
                False,

            "reason":
                "NO_ACCEPTED_ENTRY_MARGIN",
        }

    if accepted_roi is None:

        return {

            "executable":
                False,

            "reason":
                "NO_ACCEPTED_TP_ROI",
        }

    margin = unit_8_decimal(

        margin,

        "ACCEPTED ENTRY MARGIN",

        allow_zero=False
    )

    price = unit_8_decimal(

        market_price,

        "CURRENT ENTRY PRICE",

        allow_zero=False
    )

    leverages = (
        unit_8_render_leverages(
            config
        )
    )

    leverage = leverages[

        "long_leverage"

        if direction == "LONG"

        else "short_leverage"
    ]

    allocations = unit_8_tp_allocations(
        config
    )

    fees = unit_8_fee_configuration(

        config,

        contract
    )

    step = unit_8_decimal(

        contract["quantity_step"],

        "QUANTITY STEP",

        allow_zero=False
    )

    multiplier = unit_8_decimal(

        contract["contract_multiplier"],

        "CONTRACT MULTIPLIER",

        allow_zero=False
    )

    tick = unit_8_decimal(

        contract["price_step"],

        "PRICE STEP",

        allow_zero=False
    )

    roi1 = Decimal(
        str(accepted_roi["TP1"])
    )

    roi2 = Decimal(
        str(accepted_roi["TP2"])
    )

    # --------------------------------------------------------
    # CURRENT DIRECTIONAL TP TARGETS
    # --------------------------------------------------------

    target1 = unit_8_roi_target_price(

        price,

        leverage,

        direction,

        roi1,

        tick,

        fees["entry_fee_rate"],

        fees["exit_fee_rate"]
    )

    target2 = unit_8_roi_target_price(

        price,

        leverage,

        direction,

        roi2,

        tick,

        fees["entry_fee_rate"],

        fees["exit_fee_rate"]
    )

    distinct = (

        target2 > target1 > price

        if direction == "LONG"

        else Decimal("0")
        < target2
        < target1
        < price
    )

    if not distinct:

        return {

            "executable":
                False,

            "reason":
                "CURRENT_TP_TARGETS_NOT_DISTINCT",
        }

    # --------------------------------------------------------
    # EXECUTABLE QUANTITY
    # --------------------------------------------------------

    raw_quantity = (

        margin

        * leverage

        / (price * multiplier)
    )

    symmetrical_step = (

        step * Decimal("2")
    )

    quantity = unit_8_round_down(

        raw_quantity,

        symmetrical_step
    )

    if quantity <= 0:

        return {

            "executable":
                False,

            "reason":
                "ZERO_EXECUTABLE_QUANTITY",
        }

    allocated = (
        unit_8_tp_quantity_allocation(

            quantity,

            step,

            allocations
        )
    )

    minimum_order = (
        unit_8_minimum_order_quantity(

            contract,

            price
        )
    )

    minimum_tp1 = (
        unit_8_minimum_order_quantity(

            contract,

            target1
        )
    )

    minimum_tp2 = (
        unit_8_minimum_order_quantity(

            contract,

            target2
        )
    )

    minimum_tp3 = minimum_order

    minimum_quantity = max(

        minimum_order * Decimal("2"),

        minimum_tp1 * Decimal("100")
        / allocations["TP1"],

        minimum_tp2 * Decimal("100")
        / allocations["TP2"],

        minimum_tp3 * Decimal("100")
        / allocations["TP3"]
    )

    minimum_quantity = unit_8_round_up(

        minimum_quantity,

        symmetrical_step
    )

    minimum_margin = unit_8_round_up(

        minimum_quantity

        * price

        * multiplier

        / leverage,

        UNIT_8_MARGIN_INCREMENT
    )

    required_margin = (

        quantity

        * price

        * multiplier

        / leverage
    )

    maximum_quantity = contract.get(
        "maximum_quantity"
    )

    reason = "EXECUTABLE"

    if quantity < minimum_quantity:

        reason = (
            "CURRENT_QUANTITY_BELOW_MINIMUM"
        )

    elif allocated["TP1"] < minimum_tp1:

        reason = (
            "CURRENT_TP1_QUANTITY_BELOW_MINIMUM"
        )

    elif allocated["TP2"] < minimum_tp2:

        reason = (
            "CURRENT_TP2_QUANTITY_BELOW_MINIMUM"
        )

    elif allocated["TP3"] < minimum_tp3:

        reason = (
            "CURRENT_TP3_QUANTITY_BELOW_MINIMUM"
        )

    elif (

        maximum_quantity is not None

        and quantity > Decimal(
            str(maximum_quantity)
        )
    ):

        reason = (
            "CURRENT_QUANTITY_ABOVE_MAXIMUM"
        )

    elif required_margin > margin:

        reason = (
            "REQUIRED_MARGIN_EXCEEDS_ACCEPTED_MARGIN"
        )

    return {

        "executable":
            reason == "EXECUTABLE",

        "reason":
            reason,

        "direction":
            direction,

        "accepted_margin":
            margin,

        "required_margin":
            required_margin,

        "minimum_margin":
            minimum_margin,

        "leverage":
            leverage,

        "long_leverage":
            leverages["long_leverage"],

        "short_leverage":
            leverages["short_leverage"],

        "price":
            price,

        "raw_quantity":
            raw_quantity,

        "quantity":
            quantity,

        "minimum_quantity":
            minimum_quantity,

        "minimum_order_quantity":
            minimum_order,

        "quantity_step":
            step,

        "price_step":
            tick,

        "contract_multiplier":
            multiplier,

        "symmetrical_step":
            symmetrical_step,

        "hedge_half_quantity":

            quantity / Decimal("2"),

        "tp1_quantity":
            allocated["TP1"],

        "tp2_quantity":
            allocated["TP2"],

        "tp3_quantity":
            allocated["TP3"],

        "tp1_net_roi_floor_percent":
            roi1,

        "tp2_net_roi_floor_percent":
            roi2,

        "tp1_reference_target":
            target1,

        "tp2_reference_target":
            target2,

        "fees":
            fees,

        "leverage_source":
            "RENDER_CONFIGURATION",
    }


# ============================================================
# 8.104 AVAILABLE BALANCE EXTRACTION
#
# UNKNOWN BALANCE REMAINS UNKNOWN.
#
# DO NOT SUBSTITUTE ZERO.
#
# BALANCE INFORMATION DOES NOT CONTROL
# EXISTING POSITION MANAGEMENT.
# ============================================================

def unit_8_available_balance(
    balance
):

    if not isinstance(
        balance,
        dict
    ):

        return None

    available = balance.get(
        "available_balance"
    )

    if available is None:

        available = balance.get(
            "available"
        )

    if available is None:

        available = balance.get(
            "available_usdt"
        )

    if available is None:

        return None

    return unit_8_decimal(

        available,

        "AVAILABLE BALANCE"
    )


# ============================================================
# 8.105 EXPOSURE INFORMATION
#
# RETAIN ADJUSTABLE EXPOSURE CAP.
#
# NO FULL BACKUP MARGIN RESERVATION.
#
# NO REQUIREMENT TO PREFUND H1-R2.
#
# EXISTING POSITION MANAGEMENT
# REMAINS INDEPENDENT.
# ============================================================

def unit_8_exposure_information(
    config,
    balance
):

    strategy = config.get(
        "strategy", {}
    )

    raw_cap = os.getenv(

        "EXPOSURE_CAP_PERCENT",

        str(

            strategy.get(

                "exposure_cap_percent",

                35
            )
        )
    )

    cap = unit_8_decimal(

        raw_cap,

        "EXPOSURE CAP",

        allow_zero=False
    )

    if cap > Decimal("100"):

        raise ValueError(
            "EXPOSURE CAP EXCEEDS 100 PERCENT"
        )

    available = unit_8_available_balance(
        balance
    )

    budget = None

    if available is not None:

        budget = (

            available

            * cap

            / Decimal("100")
        )

    backup_percent = unit_8_decimal(

        os.getenv(

            "BACKUP_MARGIN_PERCENT",

            str(

                strategy.get(

                    "backup_margin_percent",

                    "0.5"
                )
            )
        ),

        "BACKUP MARGIN PERCENT"
    )

    return {

        "available_balance":
            available,

        "exposure_cap_percent":
            cap,

        "exposure_budget":
            budget,

        "backup_margin_percent":
            backup_percent,

        "max_backups":
            5,

        "backup_margin_reserved":
            False,

        "hedge_margin_reserved":
            False,

        "backup_sizing_mode":
            "PERCENT_AVAILABLE_BALANCE",
    }


# ============================================================
# 8.106 UNIT 9 POSITION SIZING HANDOVER
#
# RETAIN USEFUL ORIGINAL OUTPUT NAMES.
#
# NO FIXED SYMBOL.
# NO FIXED DEMO ASSET.
# NO PREMATURE TRADE AUTHORIZATION.
# ============================================================

def unit_8_position_sizing_handover(
    config,
    context,
    sizing,
    exposure
):

    available = exposure.get(
        "available_balance"
    )

    margin = sizing[
        "accepted_margin"
    ]

    initial_percent = None

    if (

        available is not None

        and available > 0
    ):

        initial_percent = (

            margin

            / available

            * Decimal("100")
        )

    return {

        "asset":

            context.get("asset")

            or (

                "SUSDT"

                if context.get(
                    "execution_environment"
                ) == "DEMO"

                else "USDT"
            ),

        "available_balance":

            float(available)

            if available is not None

            else None,

        "initial_margin_percent":

            float(initial_percent)

            if initial_percent is not None

            else None,

        "margin_allocation":
            float(margin),

        "required_margin":

            float(
                sizing["required_margin"]
            ),

        "leverage_target":

            float(
                sizing["leverage"]
            ),

        "live_mark_price":

            float(
                sizing["price"]
            ),

        "raw_quantity":

            float(
                sizing["raw_quantity"]
            ),

        "quantity":

            float(
                sizing["quantity"]
            ),

        "quantity_exact":

            unit_8_amount(
                sizing["quantity"]
            ),

        "quantity_step":

            float(
                sizing["quantity_step"]
            ),

        "price_step":

            float(
                sizing["price_step"]
            ),

        "minimum_quantity":

            float(
                sizing["minimum_order_quantity"]
            ),

        "minimum_entry_quantity":

            float(
                sizing["minimum_quantity"]
            ),

        "contract_multiplier":

            float(
                sizing["contract_multiplier"]
            ),

        "minimum_margin_required":

            float(
                sizing["minimum_margin"]
            ),

        "symmetrical_step":

            float(
                sizing["symmetrical_step"]
            ),

        "hedge_half_quantity":

            float(
                sizing["hedge_half_quantity"]
            ),

        "tp1_quantity":

            float(
                sizing["tp1_quantity"]
            ),

        "tp2_quantity":

            float(
                sizing["tp2_quantity"]
            ),

        "tp3_quantity":

            float(
                sizing["tp3_quantity"]
            ),

        "tp1_net_roi_floor_percent":

            float(
                sizing["tp1_net_roi_floor_percent"]
            ),

        "tp2_net_roi_floor_percent":

            float(
                sizing["tp2_net_roi_floor_percent"]
            ),

        "position_sizing_performed":
            True,

        "quantity_calculated":
            True,

        "source":
            "WEEX_ACCOUNT_AND_ACCEPTED_CONFIGURATION",

        "read_only":
            True,

        "leverage_source":
            "RENDER_CONFIGURATION",

        "long_leverage":

            float(
                sizing["long_leverage"]
            ),

        "short_leverage":

            float(
                sizing["short_leverage"]
            ),

        "exchange_leverage_verified":
            False,

        "exposure_cap_percent":

            float(
                exposure["exposure_cap_percent"]
            ),

        "exposure_budget":

            float(
                exposure["exposure_budget"]
            )

            if exposure["exposure_budget"]
            is not None

            else None,

        "max_backups":
            5,

        "backup_margin_percent":

            float(
                exposure["backup_margin_percent"]
            ),

        "backup_sizing_mode":
            "PERCENT_AVAILABLE_BALANCE",

        "backup_margin_reserved":
            False,

        "hedge_margin_reserved":
            False,
    }


# ============================================================
# 8.107 NEW ENTRY DECISION
#
# ONLY APPLIES TO AUTOMATED E0 ENTRY.
#
# NO EFFECT ON UNIT 13 OR UNIT 14.
#
# NO CONTRACT DIRECTORY VERIFICATION GATE.
# NO DEMO SYMBOL DISCOVERY GATE.
# NO MANDATORY VERSION CHECK.
# NO TELEGRAM DELIVERY REQUIREMENT.
# NO FULL BACKUP RESERVATION.
# ============================================================

def unit_8_new_entry_decision(
    config,
    context,
    candidate,
    occupancy,
    contract,
    market,
    balance,
    exposure
):

    result = {

        "entry_eligible":
            False,

        "execution_intent":
            False,

        "trade_plan_ready":
            False,

        "trade_plan":
            None,

        "position_sizing":
            None,

        "quantity_calculated":
            False,

        "execution_quantity":
            None,

        "status":
            "IDLE",

        "reason":
            "NO_ENTRY_CANDIDATE",
    }

    def idle(reason):

        result["reason"] = reason

        result["skip_reason"] = reason

        return result

    mode = unit_8_new_entry_enabled(
        config
    )

    result["bot_mode"] = mode[
        "bot_mode"
    ]

    if not mode["new_entry_enabled"]:

        return idle(
            "BOT_MODE_PAUSED"
        )

    if occupancy == "OCCUPIED":

        return idle(
            "EXISTING_POSITION_OR_PENDING_ENTRY"
        )

    if occupancy != "FLAT":

        return idle(
            "ACCOUNT_STATE_UNKNOWN"
        )

    if not candidate["ready"]:

        return idle(
            candidate["reason"]
        )

    if contract is None:

        return idle(
            "CONTRACT_SIZING_INFORMATION_UNAVAILABLE"
        )

    if market is None:

        return idle(
            "CURRENT_MARK_PRICE_UNAVAILABLE"
        )

    market_symbol = contract[
        "market_symbol"
    ]

    candidate_symbol = candidate.get(
        "symbol"
    )

    if (

        candidate_symbol

        and str(candidate_symbol).upper()
        != market_symbol
    ):

        return idle(
            "CANDIDATE_SYMBOL_CHANGED"
        )

    sizing = unit_8_directional_entry_sizing(

        config,

        context,

        contract,

        market["price"],

        candidate["direction"]
    )

    result["directional_sizing"] = sizing

    if not sizing["executable"]:

        return idle(
            sizing["reason"]
        )

    available = unit_8_available_balance(
        balance
    )

    # --------------------------------------------------------
    # NEW ENTRY AFFORDABILITY ONLY.
    #
    # THIS DOES NOT REJECT OR MODIFY
    # ACCEPTED RENDER ENTRY MARGIN.
    #
    # NEVER APPLIED TO TP / HEDGE / BACKUP
    # MANAGEMENT.
    # --------------------------------------------------------

    if (

        available is not None

        and sizing["required_margin"]
        > available
    ):

        return idle(
            "CURRENT_E0_MARGIN_UNAVAILABLE"
        )

    if exposure is None:

        return idle(
            "EXPOSURE_CONFIGURATION_UNAVAILABLE"
        )

    budget = exposure.get(
        "exposure_budget"
    )

    if (

        budget is not None

        and sizing["required_margin"]
        > budget
    ):

        return idle(
            "E0_EXPOSURE_CAP_EXCEEDED"
        )

    position_sizing = (
        unit_8_position_sizing_handover(

            config,

            context,

            sizing,

            exposure
        )
    )

    exchange = config.get(
        "exchange", {}
    )

    order_symbol = (

        exchange.get("order_symbol")

        or exchange.get("demo_order_symbol")

        or market_symbol
    )

    trade_plan = {

        "market_symbol":
            market_symbol,

        "symbol":
            market_symbol,

        "order_symbol":
            order_symbol,

        "demo_order_symbol":
            order_symbol,

        "active_mode":
            candidate["active_mode"],

        "direction":
            candidate["direction"],

        "quantity":

            float(
                sizing["quantity"]
            ),

        "quantity_exact":

            unit_8_amount(
                sizing["quantity"]
            ),

        "position_sizing":
            position_sizing,

        "execution_environment":

            context[
                "execution_environment"
            ],

        "entry_type":
            "E0",

        "account_id":
            context["account_id"],
    }

    result.update({

        "entry_eligible":
            True,

        "execution_intent":
            True,

        "trade_plan_ready":
            True,

        "trade_plan":
            trade_plan,

        "position_sizing":
            position_sizing,

        "quantity_calculated":
            True,

        "execution_quantity":

            unit_8_amount(
                sizing["quantity"]
            ),

        "status":
            "READY",

        "reason":
            "ENTRY_PLAN_READY",

        "skip_reason":
            "NONE",
    })

    return result


# ============================================================
# 8.108 COMPLETE UNIT 8 ACCOUNT CONTROLLER
#
# ALL ACCOUNT AND MANAGEMENT COMPONENTS
# EXECUTED INDEPENDENTLY.
#
# UNIT 7 RESULT OPTIONAL.
#
# EXISTING POSITION MANAGEMENT INFORMATION
# AVAILABLE WITHOUT A NEW SIGNAL.
#
# NO STARTUP ORDER.
# NO EXCHANGE WRITE.
# ============================================================

def fresh_reconstruction_unit_8(
    config,
    unit_7_result=None,
    market_snapshot=None,
    pending_entry_orders=None,
    account_context=None,
    balance_snapshot=None,
    position_snapshot=None,
    contract_snapshot=None,
    symbol_switch_result=None
):

    errors = {}

    output = {

        "unit_8_version":
            UNIT_8_VERSION,

        "status":
            "IDLE",

        "reason":
            "ACCOUNT_SCAN_STARTED",

        "entry_eligible":
            False,

        "execution_intent":
            False,

        "trade_plan_ready":
            False,

        "trade_plan":
            None,

        "position_sizing":
            None,

        "quantity_calculated":
            False,

        "execution_quantity":
            None,

        "exchange_write":
            False,

        "order_payload_created":
            False,

        "trade_authorized":
            False,

        "read_only":
            True,

        "errors":
            errors,
    }

    # --------------------------------------------------------
    # ACCOUNT CONTEXT
    # --------------------------------------------------------

    context = account_context

    if context is None:

        context = unit_8_component(

            "ACCOUNT_CONTEXT",

            unit_8_account_context,

            errors,

            config
        )

    if context is None:

        output["status"] = "ERROR"

        output["reason"] = (
            "ACCOUNT_CONTEXT_UNAVAILABLE"
        )

        return output

    output["account_id"] = context[
        "account_id"
    ]

    output["execution_environment"] = (
        context["execution_environment"]
    )

    output["credential_source"] = (
        context.get("credential_source")
    )

    # --------------------------------------------------------
    # ACCOUNT BALANCE
    # --------------------------------------------------------

    balance = balance_snapshot

    if balance is None:

        balance = unit_8_component(

            "ACCOUNT_BALANCE",

            unit_8_account_balance,

            errors,

            context
        )

    # --------------------------------------------------------
    # ACCOUNT-WIDE OPEN POSITIONS
    # --------------------------------------------------------

    positions = position_snapshot

    if positions is None:

        positions = unit_8_component(

            "ACCOUNT_POSITIONS",

            unit_8_account_positions,

            errors,

            context
        )

    position_summary = (
        unit_8_position_summary(
            positions
        )
    )

    output.update(
        position_summary
    )

    output["balance"] = balance

    output["position_snapshot"] = (
        positions
    )

    # --------------------------------------------------------
    # PENDING ENTRY OCCUPANCY
    #
    # NEVER ASSUME NO PENDING ORDERS
    # WHEN INFORMATION IS UNAVAILABLE.
    # --------------------------------------------------------

    occupancy = unit_8_component(

        "ACCOUNT_OCCUPANCY",

        unit_8_configuration_occupancy,

        errors,

        position_summary,

        pending_entry_orders
    )

    if occupancy is None:

        occupancy = "UNKNOWN"

    output["account_occupancy"] = (
        occupancy
    )

    # --------------------------------------------------------
    # ACTIVE AND REQUESTED SYMBOLS
    # --------------------------------------------------------

    exchange = config.get(
        "exchange", {}
    )

    active_market = (

        exchange.get(
            "active_market_symbol"
        )

        or exchange.get(
            "market_symbol"
        )
    )

    active_order = (

        exchange.get(
            "active_order_symbol"
        )

        or exchange.get(
            "order_symbol"
        )

        or exchange.get(
            "demo_order_symbol"
        )
    )

    requested_market = (

        exchange.get(
            "requested_market_symbol"
        )

        or active_market
    )

    requested_order = (

        exchange.get(
            "requested_order_symbol"
        )

        or exchange.get(
            "requested_demo_symbol"
        )

        or active_order
    )

    # --------------------------------------------------------
    # SYMBOL SWITCH CONTROLLER
    #
    # USE EXISTING PART 2 CONTROLLER.
    #
    # PRECOMPUTED SWITCH RESULT CAN BE
    # PROVIDED BY CONTINUOUS SCAN.
    # --------------------------------------------------------

    switch = symbol_switch_result

    if switch is None:

        if (

            requested_market

            and requested_order
        ):

            switch = unit_8_component(

                "SYMBOL_SWITCH",

                unit_8_symbol_switch,

                errors,

                requested_market,

                requested_order,

                position_summary[
                    "open_positions"
                ] or [],

                occupancy == "FLAT"
            )

    if isinstance(switch, dict):

        active_market = (

            switch.get(
                "active_market_symbol"
            )

            or switch.get(
                "active_market"
            )

            or active_market
        )

        active_order = (

            switch.get(
                "active_order_symbol"
            )

            or switch.get(
                "active_demo_symbol"
            )

            or switch.get(
                "active_demo"
            )

            or active_order
        )

    output["symbol_switch"] = switch

    if active_market and active_order:

        unit_8_publish_active_symbols(

            config,

            active_market,

            active_order
        )

    output["market_symbol"] = (
        active_market
    )

    output["order_symbol"] = (
        active_order
    )

    output["demo_order_symbol"] = (
        active_order
    )

    # --------------------------------------------------------
    # HEDGE CONFIGURATION
    #
    # INDEPENDENT OF CONTRACT AND
    # ENTRY CONFIGURATION.
    # --------------------------------------------------------

    hedge_result = unit_8_component(

        "HEDGE_CONFIGURATION",

        unit_8_hedge_configuration,

        errors,

        config,

        context
    )

    hedge = None

    if isinstance(
        hedge_result,
        dict
    ):

        hedge = hedge_result.get(
            "hedge_configuration"
        )

    else:

        hedge = unit_8_component(

            "ACCEPTED_HEDGE_CONFIGURATION",

            unit_8_publish_hedge_configuration,

            errors,

            config,

            context
        )

    output["hedge_configuration"] = (
        hedge
    )

    output["hedge_configuration_result"] = (
        hedge_result
    )

    # --------------------------------------------------------
    # CURRENT ACTIVE MARKET PRICE
    # --------------------------------------------------------

    market = None

    if active_market:

        market = unit_8_component(

            "MARKET_PRICE",

            unit_8_current_market,

            errors,

            config,

            active_market,

            market_snapshot
        )

    output["market_snapshot"] = market

    # --------------------------------------------------------
    # CURRENT CONTRACT SPECIFICATIONS
    #
    # NO STATIC CONTRACT PRECISION.
    # --------------------------------------------------------

    contract = contract_snapshot

    if isinstance(contract, dict):

        if contract.get(
            "market_symbol"
        ) != active_market:

            contract = None

    if (

        contract is None

        and active_market
    ):

        contract = unit_8_component(

            "CONTRACT_SPECIFICATIONS",

            unit_8_contract_specifications,

            errors,

            active_market
        )

    output["contract_specifications"] = (
        contract
    )

    # --------------------------------------------------------
    # PUBLISH CONTRACT PRECISION
    #
    # FOR DOWNSTREAM PAYLOAD CONSTRUCTION.
    # --------------------------------------------------------

    if isinstance(contract, dict):

        precision = {

            key: contract.get(key)

            for key in (

                "quantity_precision",

                "price_precision",

                "quantity_step",

                "price_step",

                "minimum_quantity",

                "minimum_notional",

                "contract_multiplier",

                "maximum_quantity",
            )
        }

        config["market_precision"] = (
            precision
        )

        output["market_precision"] = (
            precision
        )

    # --------------------------------------------------------
    # ENTRY CONFIGURATION
    #
    # DOES NOT CONTROL MANAGEMENT.
    # --------------------------------------------------------

    entry_configuration = None

    if (

        isinstance(contract, dict)

        and isinstance(market, dict)
    ):

        entry_configuration = (
            unit_8_component(

                "ENTRY_CONFIGURATION",

                unit_8_entry_configuration,

                errors,

                config,

                context,

                contract,

                market["price"],

                position_summary,

                pending_entry_orders
            )
        )

    output["entry_configuration"] = (
        entry_configuration
    )

    # --------------------------------------------------------
    # ALWAYS RETAIN ACCEPTED VALUES
    #
    # EVEN WHEN CURRENT MARKET CALCULATION
    # OR CONFIGURATION PROCESSING FAILED.
    # --------------------------------------------------------

    accepted = None

    if active_market:

        accepted = unit_8_component(

            "ACCEPTED_CONFIGURATION",

            unit_8_publish_accepted_configuration,

            errors,

            config,

            context,

            active_market
        )

    output["accepted_configuration"] = (
        accepted
    )

    # --------------------------------------------------------
    # INDEPENDENT EXPOSURE INFORMATION
    # --------------------------------------------------------

    exposure = unit_8_component(

        "EXPOSURE_INFORMATION",

        unit_8_exposure_information,

        errors,

        config,

        balance
    )

    output["exposure_information"] = (
        exposure
    )

    # --------------------------------------------------------
    # EXISTING POSITION MANAGEMENT HANDOVER
    #
    # CREATED BEFORE NEW ENTRY DECISION.
    # --------------------------------------------------------

    management = (
        unit_8_management_handover(

            config,

            context,

            balance,

            position_summary,

            contract=contract,

            market=market,

            hedge=hedge
        )
    )

    output["management_handover"] = (
        management
    )

    # --------------------------------------------------------
    # UNIT 7 CANDIDATE
    # --------------------------------------------------------

    candidate = unit_8_entry_candidate(
        unit_7_result
    )

    output["candidate"] = candidate

    output["active_mode"] = candidate[
        "active_mode"
    ]

    output["direction"] = candidate[
        "direction"
    ]

    # --------------------------------------------------------
    # NEW AUTOMATED ENTRY DECISION
    #
    # INDEPENDENT OF MANAGEMENT HANDOVER.
    # --------------------------------------------------------

    entry = unit_8_component(

        "NEW_ENTRY_DECISION",

        unit_8_new_entry_decision,

        errors,

        config,

        context,

        candidate,

        occupancy,

        contract,

        market,

        balance,

        exposure
    )

    if entry is not None:

        output.update(entry)

    else:

        output["status"] = "IDLE"

        output["reason"] = (
            "NEW_ENTRY_CALCULATION_ERROR"
        )

    output["skip_reason"] = output.get(

        "skip_reason",

        output["reason"]
    )

    output["available_balance"] = (
        unit_8_component(

            "AVAILABLE_BALANCE",

            unit_8_available_balance,

            errors,

            balance
        )
    )

    output["account_equity"] = (

        balance.get("account_equity")

        if isinstance(balance, dict)

        else None
    )

    output["scan_completed_at"] = (

        datetime.now(
            timezone.utc
        ).isoformat()
    )

    return output


# ============================================================
# 8.109 OPTIONAL UNIT 8 REPORT
#
# REPORTING DOES NOT ALTER EXECUTION.
#
# NO REPEATED TELEGRAM DECISIONS.
# ============================================================

def unit_8_report(result):

    log("=" * 72)

    log(
        "UNIT 8 V11 ACCOUNT CONTROLLER"
    )

    fields = (

        (
            "EXECUTION ENVIRONMENT",
            "execution_environment"
        ),

        (
            "CREDENTIAL SOURCE",
            "credential_source"
        ),

        (
            "MARKET SYMBOL",
            "market_symbol"
        ),

        (
            "ORDER SYMBOL",
            "order_symbol"
        ),

        (
            "AVAILABLE BALANCE",
            "available_balance"
        ),

        (
            "ACCOUNT EQUITY",
            "account_equity"
        ),

        (
            "ACCOUNT-WIDE OPEN POSITIONS",
            "open_position_count"
        ),

        (
            "OPEN POSITION SYMBOLS",
            "open_position_symbols"
        ),

        (
            "POSITION FLAT",
            "position_flat"
        ),

        (
            "ACCOUNT OCCUPANCY",
            "account_occupancy"
        ),

        (
            "BOT MODE",
            "bot_mode"
        ),

        (
            "ENTRY ELIGIBLE",
            "entry_eligible"
        ),

        (
            "TRADE PLAN READY",
            "trade_plan_ready"
        ),

        (
            "EXECUTION QUANTITY",
            "execution_quantity"
        ),

        (
            "STATUS",
            "status"
        ),

        (
            "REASON",
            "reason"
        ),
    )

    for label, key in fields:

        log(

            "UNIT 8 "

            + label

            + " = "

            + str(
                result.get(key)
            )
        )

    entry_configuration = result.get(
        "entry_configuration"
    )

    if isinstance(
        entry_configuration,
        dict
    ):

        unit_8_report_entry_configuration(
            entry_configuration
        )

    hedge = result.get(
        "hedge_configuration_result"
    )

    if isinstance(hedge, dict):

        unit_8_report_hedge_configuration(
            hedge
        )

    management = result.get(
        "management_handover"
    ) or {}

    log(

        "UNIT 8 MANAGEMENT REQUIRED = "

        + str(

            management.get(
                "management_required"
            )
        )
    )

    log(

        "UNIT 8 MANAGEMENT INDEPENDENT = "

        + str(

            management.get(
                "management_independent_of_entry"
            )
        )
    )

    for name, error in result.get(
        "errors", {}
    ).items():

        log(

            "UNIT 8 "

            + name

            + " ERROR = "

            + str(error)
        )

    log(
        "UNIT 8 EXCHANGE WRITE = FALSE"
    )

    log("=" * 72)


# ============================================================
# 8.110 UNIT 8 CONTINUOUS SCAN ADAPTER
#
# ONE ACCOUNT CONTROLLER PER SCAN.
#
# NO INDEPENDENT TRADING LOOP.
#
# NO STARTUP ORDER SUBMISSION.
# ============================================================

def fresh_unit_8_hybrid_adapter(
    config,
    unit_7_result=None,
    market_snapshot=None,
    pending_entry_orders=None,
    account_context=None,
    balance_snapshot=None,
    position_snapshot=None,
    contract_snapshot=None,
    symbol_switch_result=None,
    report=False
):

    global UNIT_8_LAST_RESULT

    result = fresh_reconstruction_unit_8(

        config=config,

        unit_7_result=unit_7_result,

        market_snapshot=market_snapshot,

        pending_entry_orders=pending_entry_orders,

        account_context=account_context,

        balance_snapshot=balance_snapshot,

        position_snapshot=position_snapshot,

        contract_snapshot=contract_snapshot,

        symbol_switch_result=symbol_switch_result
    )

    UNIT_8_LAST_RESULT = result

    if report:

        unit_8_report(result)

    return result


# ============================================================
# 8.111 INDEPENDENT HANDOVER ACCESSORS
#
# OPTIONAL COMPATIBILITY FUNCTIONS.
#
# NO NETWORK REQUEST.
# NO DATABASE MUTATION.
# ============================================================

def unit_8_entry_handover(
    result
):

    return {

        "entry_eligible":

            result.get(
                "entry_eligible",
                False
            ),

        "trade_plan_ready":

            result.get(
                "trade_plan_ready",
                False
            ),

        "trade_plan":

            result.get(
                "trade_plan"
            ),

        "reason":

            result.get(
                "reason"
            ),
    }


def unit_8_existing_position_handover(
    result
):

    return result.get(
        "management_handover"
    )


# ============================================================
# 8.112 PURE LOCAL CALCULATION TEST
#
# OPTIONAL.
#
# NO NETWORK REQUEST.
# NO DATABASE MUTATION.
# NO RENDER STARTUP REQUIREMENT.
#
# TEST RESULT DOES NOT AUTHORIZE
# OR PREVENT TRADING.
# ============================================================

def unit_8_local_calculation_test():

    tests = {}

    allocations = {

        "TP1": Decimal("10"),

        "TP2": Decimal("20"),

        "TP3": Decimal("70"),
    }

    allocated = (
        unit_8_tp_quantity_allocation(

            Decimal("12"),

            Decimal("1"),

            allocations
        )
    )

    tests["TP_ALLOCATION"] = (

        allocated["TP1"] == Decimal("1")

        and allocated["TP2"] == Decimal("2")

        and allocated["TP3"] == Decimal("9")

        and allocated["allocated_quantity"]
        == Decimal("12")
    )

    tests["SYMMETRICAL_ROUNDING"] = (

        unit_8_round_down(

            Decimal("13"),

            Decimal("2")

        ) == Decimal("12")
    )

    tests["FRACTIONAL_SYMMETRY"] = (

        unit_8_round_down(

            Decimal("13"),

            Decimal("0.2")

        ) == Decimal("13")
    )

    thresholds = (
        unit_8_parse_hedge_thresholds(
            "1,2,-1,-2"
        )
    )

    tests["SIGNED_ATR_THRESHOLDS"] = (

        thresholds["h1"] == Decimal("1")

        and thresholds["h2"] == Decimal("2")

        and thresholds["r1"] == Decimal("-1")

        and thresholds["r2"] == Decimal("-2")
    )

    try:

        unit_8_parse_hedge_thresholds(
            "2,1,-1,-2"
        )

        tests["INVALID_ATR_REJECTION"] = (
            False
        )

    except ValueError:

        tests["INVALID_ATR_REJECTION"] = (
            True
        )

    entry = Decimal("3.2")

    leverage = Decimal("5")

    tick = Decimal("0.001")

    fee = Decimal("0.0008")

    roi = Decimal("20")

    for direction in (
        "LONG", "SHORT"
    ):

        target = unit_8_roi_target_price(

            entry,

            leverage,

            direction,

            roi,

            tick,

            fee,

            fee
        )

        actual = unit_8_net_roi(

            entry,

            target,

            leverage,

            direction,

            fee,

            fee
        )

        tests[

            direction + "_NET_ROI_TARGET"

        ] = actual >= roi

    return {

        "tests":
            tests,

        "passed":

            sum(
                bool(value)
                for value in tests.values()
            ),

        "total":
            len(tests),

        "all_pass":
            all(tests.values()),

        "network_used":
            False,

        "exchange_write":
            False,
    }


# ============================================================
# END COMPLETE UNIT 8 V11
#
# PART 1 - ACCOUNT COMMUNICATION
# PART 2 - CONTRACT AND SYMBOL CONTROLLER
# PART 3 - ENTRY MARGIN AND TP ROI
# PART 4 - ATR AND TELEGRAM CONTROLLER
# PART 5 - COMPLETE ACCOUNT HANDOVER
#
# INDEPENDENT EXISTING POSITION MANAGEMENT.
# INDEPENDENT NEW ENTRY DECISION.
# INDEPENDENT CONFIGURATION ACCEPTANCE.
# INDEPENDENT NOTIFICATION DELIVERY.
#
# NO MANDATORY UNIT VERSION CHECK.
# NO DEMO ONLY RESTRICTION.
# NO HARDCODED MARKET SYMBOL.
# NO FULL BACKUP RESERVATION.
# NO API LEVERAGE MODIFICATION.
# NO STARTUP ORDER.
# NO AUTOMATIC DATABASE DELETION.
#
# UNIT 9 STARTS AT ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 9 V5 REPLACEMENT
#
# INDEPENDENT EXECUTION CANDIDATE PREPARATION
#
# UNIT 8 -> UNIT 9 -> UNIT 10
#
# DYNAMIC MARKET SYMBOL
# DYNAMIC ORDER SYMBOL
# DYNAMIC EXECUTION ENVIRONMENT
# ACCEPTED ENTRY MARGIN PRESERVATION
# DIRECTIONAL LEVERAGE PRESERVATION
# EXECUTABLE QUANTITY PRESERVATION
#
# ZERO INDENTATION
# ============================================================


UNIT_9_VERSION = "UNIT9_V5_DYNAMIC_HANDOVER"

UNIT_9_LAST_RESULT = None


# ============================================================
# 9.1 INDEPENDENT NUMBER NORMALIZATION
#
# NO SIZING RECALCULATION.
# NO RENDER CONFIGURATION READ.
# ============================================================

def unit_9_decimal(
    value,
    name,
    allow_zero=False
):

    if value is None or isinstance(value, bool):

        raise ValueError(
            name + " UNAVAILABLE"
        )

    try:

        number = Decimal(str(value))

    except (
        InvalidOperation,
        ValueError,
        TypeError
    ):

        raise ValueError(
            name + " INVALID"
        ) from None

    if not number.is_finite():

        raise ValueError(
            name + " NOT FINITE"
        )

    if number < 0:

        raise ValueError(
            name + " NEGATIVE"
        )

    if not allow_zero and number == 0:

        raise ValueError(
            name + " ZERO"
        )

    return number


# ============================================================
# 9.2 EXACT DECIMAL REPRESENTATION
#
# PRESERVE EXECUTABLE QUANTITY.
#
# NO FLOAT ROUNDING BEFORE PAYLOAD
# CONSTRUCTION.
# ============================================================

def unit_9_exact(value):

    return format(
        Decimal(str(value)).normalize(),
        "f"
    )


# ============================================================
# 9.3 JSON COMPATIBLE HANDOVER
#
# PRESERVE DECIMAL VALUES AS EXACT STRINGS.
#
# NO CREDENTIAL INFORMATION REQUIRED.
# ============================================================

def unit_9_serializable(value):

    if isinstance(value, Decimal):

        return unit_9_exact(value)

    if isinstance(value, dict):

        return {

            key: unit_9_serializable(item)

            for key, item in value.items()
        }

    if isinstance(value, (list, tuple)):

        return [

            unit_9_serializable(item)

            for item in value
        ]

    return value


# ============================================================
# 9.4 ORIGINAL UNIT 10 OUTPUT STRUCTURE
#
# RETAIN USEFUL FIELD NAMES.
#
# DESCRIPTIVE FLAGS ONLY.
#
# NO MANDATORY VERSION DEPENDENCY.
# ============================================================

def unit_9_base_result(
    unit_8_result=None
):

    upstream = unit_8_result or {}

    candidate = upstream.get(
        "candidate"
    ) or {}

    return {

        "unit_9_version":
            UNIT_9_VERSION,

        "status":
            "IDLE",

        "active_mode":

            upstream.get(
                "active_mode",
                "NONE"
            ),

        "direction":

            upstream.get(
                "direction",
                "NONE"
            ),

        "signal_qualified":

            candidate.get(
                "ready",
                False
            ) is True,

        "execution_intent":
            False,

        "trade_plan_ready":
            False,

        "trade_plan":
            None,

        "execution_ready":
            False,

        "execution_candidate":
            None,

        "entry_eligible":
            False,

        "skip_reason":
            "NONE",

        "reason":
            "NONE",

        "market_symbol":

            upstream.get(
                "market_symbol"
            ),

        "order_symbol":

            upstream.get(
                "order_symbol"
            ),

        "execution_environment":

            upstream.get(
                "execution_environment"
            ),

        "account_id":

            upstream.get(
                "account_id"
            ),

        "entry_margin_usdt":
            None,

        "entry_margin_source":
            None,

        "entry_margin_verified":
            False,

        "quantity":
            None,

        "quantity_exact":
            None,

        "selected_leverage":
            None,

        "leverage_source":
            None,

        "exchange_leverage_verified":
            False,

        "margin_budget_prechecked":
            False,

        "margin_budget_fresh_verified":
            False,

        "order_payload_created":
            False,

        "tp_execution_requested":
            False,

        "sl_execution_requested":
            False,

        "trade_authorized":
            False,

        "exchange_write":
            False,

        "read_only":
            True,
    }


# ============================================================
# 9.5 NORMAL IDLE HANDOVER
#
# NO NEW ENTRY DOES NOT MEAN
# ACCOUNT OR MANAGEMENT FAILURE.
#
# NO EXCEPTION FOR ORDINARY IDLE STATE.
# ============================================================

def unit_9_idle(
    result,
    reason
):

    result.update({

        "status":
            "IDLE",

        "reason":
            str(reason),

        "skip_reason":
            str(reason),

        "entry_eligible":
            False,

        "execution_intent":
            False,

        "trade_plan_ready":
            False,

        "execution_ready":
            False,

        "trade_plan":
            None,

        "execution_candidate":
            None,
    })

    return result


# ============================================================
# 9.6 MALFORMED HANDOVER REPORT
#
# ONLY FOR UNUSABLE EXECUTION INFORMATION.
#
# NOT A STRATEGY REJECTION.
# NOT A CONFIGURATION REJECTION.
# NOT A MANAGEMENT RESTRICTION.
# ============================================================

def unit_9_handover_error(
    result,
    reason
):

    result = unit_9_idle(

        result,

        reason
    )

    result["status"] = "ERROR"

    result["handover_error"] = str(
        reason
    )

    return result


# ============================================================
# 9.7 EXTRACT ACCEPTED ENTRY MARGIN
#
# UNIT 8 IS THE CONFIGURATION AUTHORITY.
#
# NO READING INITIAL_ENTRY_MARGIN_USDT.
# NO SECOND CONFIGURATION DECISION.
# NO UNIT 7 GLOBAL DEPENDENCY.
# ============================================================

def unit_9_entry_margin(
    unit_8_result
):

    plan = unit_8_result.get(
        "trade_plan"
    ) or {}

    sizing = plan.get(
        "position_sizing"
    ) or {}

    margin = unit_9_decimal(

        sizing.get(
            "margin_allocation"
        ),

        "ACCEPTED ENTRY MARGIN"
    )

    return {

        "entry_margin":
            margin,

        "entry_margin_exact":
            unit_9_exact(margin),

        "entry_margin_source":
            "UNIT_8_ACCEPTED_CONFIGURATION",
    }


# ============================================================
# 9.8 EXECUTION PLAN EXTRACTION
#
# PRESERVE UNIT 8 EXECUTABLE QUANTITY.
#
# PRESERVE UNIT 8 DIRECTIONAL LEVERAGE.
#
# NO SECOND SIZING CALCULATOR.
# NO ROUNDING OR AUTOMATIC ADJUSTMENT.
# ============================================================

def unit_9_extract_plan(
    unit_8_result
):

    plan = unit_8_result.get(
        "trade_plan"
    )

    if not isinstance(plan, dict):

        raise ValueError(
            "TRADE PLAN UNAVAILABLE"
        )

    sizing = plan.get(
        "position_sizing"
    )

    if not isinstance(sizing, dict):

        raise ValueError(
            "POSITION SIZING UNAVAILABLE"
        )

    direction = str(

        plan.get(
            "direction",
            ""
        )

    ).strip().upper()

    mode = str(

        plan.get(
            "active_mode",
            ""
        )

    ).strip().upper()

    market_symbol = str(

        plan.get("market_symbol")

        or plan.get("symbol")

        or ""

    ).strip().upper()

    order_symbol = str(

        plan.get("order_symbol")

        or plan.get("demo_order_symbol")

        or ""

    ).strip().upper()

    environment = str(

        plan.get(
            "execution_environment",
            ""
        )

    ).strip().upper()

    account_id = plan.get(
        "account_id"
    )

    # --------------------------------------------------------
    # ESSENTIAL EXECUTION IDENTITY
    #
    # NO EXCHANGE DIRECTORY VERIFICATION.
    # NO HARDCODED SYMBOL.
    # NO SYMBOL SUFFIX RESTRICTION.
    # --------------------------------------------------------

    if not market_symbol or not order_symbol:

        raise ValueError(
            "EXECUTION SYMBOL UNAVAILABLE"
        )

    if not account_id:

        raise ValueError(
            "ACCOUNT IDENTITY UNAVAILABLE"
        )

    if direction not in (
        "LONG", "SHORT"
    ):

        raise ValueError(
            "EXECUTION DIRECTION INVALID"
        )

    if not mode or mode == "NONE":

        raise ValueError(
            "ENTRY MODE UNAVAILABLE"
        )

    if environment not in (
        "DEMO", "CASH"
    ):

        raise ValueError(
            "EXECUTION ENVIRONMENT INVALID"
        )

    # --------------------------------------------------------
    # PRESERVE EXACT EXECUTABLE QUANTITY
    # --------------------------------------------------------

    raw_quantity = plan.get(
        "quantity_exact"
    )

    if raw_quantity is None:

        raw_quantity = sizing.get(
            "quantity_exact"
        )

    if raw_quantity is None:

        raw_quantity = plan.get(
            "quantity"
        )

    quantity = unit_9_decimal(

        raw_quantity,

        "EXECUTION QUANTITY"
    )

    leverage = unit_9_decimal(

        sizing.get(
            "leverage_target"
        ),

        "SELECTED LEVERAGE"
    )

    margin = unit_9_entry_margin(
        unit_8_result
    )

    # --------------------------------------------------------
    # PRESERVE SIGNAL LIFETIME INFORMATION
    #
    # NO NEW EXPIRY TIMER CREATED HERE.
    # --------------------------------------------------------

    candidate = unit_8_result.get(
        "candidate"
    ) or {}

    source = candidate.get(
        "source"
    ) or {}

    signal_created_at = source.get(
        "signal_created_at"
    )

    signal_expires_at = source.get(
        "signal_expires_at"
    )

    return {

        "plan":
            plan,

        "sizing":
            sizing,

        "market_symbol":
            market_symbol,

        "order_symbol":
            order_symbol,

        "execution_environment":
            environment,

        "account_id":
            account_id,

        "direction":
            direction,

        "active_mode":
            mode,

        "quantity":
            quantity,

        "quantity_exact":
            unit_9_exact(quantity),

        "selected_leverage":
            leverage,

        "entry_margin":
            margin["entry_margin"],

        "entry_margin_exact":
            margin["entry_margin_exact"],

        "entry_margin_source":
            margin["entry_margin_source"],

        "signal_created_at":
            signal_created_at,

        "signal_expires_at":
            signal_expires_at,
    }


# ============================================================
# 9.9 INDEPENDENT BACKUP POLICY HANDOVER
#
# B1 B2 B3 B4 B5
#
# NO BACKUP QUANTITY CALCULATION.
# NO ADVANCE MARGIN RESERVATION.
# NO BACKUP MULTIPLIERS.
#
# UNIT 14 CALCULATES EACH BACKUP AT
# ITS ACTUAL EXECUTION TRIGGER.
# ============================================================

def unit_9_backup_policy(
    config,
    sizing
):

    strategy = config.get(
        "strategy", {}
    )

    controls = config.get(
        "controls", {}
    )

    enabled = controls.get(

        "BACKUP_EXECUTION_ENABLED",

        strategy.get(
            "backup_execution_enabled",
            True
        )
    )

    return {

        "enabled":
            enabled,

        "max_backups":
            5,

        "stages": [

            "B1",

            "B2",

            "B3",

            "B4",

            "B5",
        ],

        "backup_margin_percent":

            sizing.get(

                "backup_margin_percent",

                strategy.get(
                    "backup_margin_percent",
                    0.5
                )
            ),

        "backup_buffer_percent":

            strategy.get(
                "backup_buffer_percent",
                0.3
            ),

        "exposure_cap_percent":

            sizing.get(

                "exposure_cap_percent",

                strategy.get(
                    "exposure_cap_percent",
                    35
                )
            ),

        "backup_sizing_mode":
            "PERCENT_AVAILABLE_BALANCE",

        "execution_sequence":
            "AFTER_RECOVERY_SEQUENCE",

        "progressive_execution":
            True,

        "independent_positions":
            True,

        "independent_tp1_tp2_tp3":
            True,

        "backup_margin_reserved":
            False,

        "hedge_margin_reserved":
            False,
    }


# ============================================================
# 9.10 EXECUTION CANDIDATE CONSTRUCTION
#
# NO EXCHANGE ORDER PAYLOAD.
#
# NO ORDER SUBMISSION.
#
# NO NEW ENTRY OWNERSHIP RECORD.
#
# UNIT 12 WILL ASSIGN AND PERSIST
# THE ACTUAL EXECUTION IDENTITY.
# ============================================================

def unit_9_execution_candidate(
    config,
    extracted
):

    plan = extracted["plan"]

    sizing = extracted["sizing"]

    return {

        "active_mode":
            extracted["active_mode"],

        "direction":
            extracted["direction"],

        "market_symbol":
            extracted["market_symbol"],

        "symbol":
            extracted["market_symbol"],

        "order_symbol":
            extracted["order_symbol"],

        "demo_order_symbol":
            extracted["order_symbol"],

        "execution_environment":
            extracted["execution_environment"],

        "account_id":
            extracted["account_id"],

        "entry_type":
            "E0",

        "quantity":

            float(
                extracted["quantity"]
            ),

        "quantity_exact":
            extracted["quantity_exact"],

        "selected_leverage":

            float(
                extracted["selected_leverage"]
            ),

        "entry_margin_usdt":
            extracted["entry_margin_exact"],

        "entry_margin_source":
            extracted["entry_margin_source"],

        "signal_created_at":
            extracted["signal_created_at"],

        "signal_expires_at":
            extracted["signal_expires_at"],

        "position_sizing":
            sizing,

        "trade_plan":
            plan,

        "backup_policy":

            unit_9_backup_policy(

                config,

                sizing
            ),

        "source":
            "UNIT_8_EXECUTABLE_TRADE_PLAN",
    }


# ============================================================
# 9.11 COMPLETE UNIT 9 CONTROLLER
#
# NO REPEATED STRATEGY QUALIFICATION.
# NO REPEATED ENTRY MARGIN ACCEPTANCE.
# NO REPEATED BALANCE CHECK.
# NO REPEATED EXPOSURE CHECK.
# NO REPEATED LEVERAGE CHECK.
# NO REPEATED QUANTITY SIZING.
#
# PRESERVE THE UNIT 8 DECISION.
# ============================================================

def fresh_reconstruction_unit_9(
    config,
    unit_8_result
):

    if not isinstance(
        unit_8_result,
        dict
    ):

        return unit_9_handover_error(

            unit_9_base_result(),

            "UNIT_8_RESULT_UNAVAILABLE"
        )

    result = unit_9_base_result(
        unit_8_result
    )

    # --------------------------------------------------------
    # EXISTING POSITION MANAGEMENT
    #
    # RETAIN HANDOVER FOR OPTIONAL ACCESS.
    #
    # DO NOT MODIFY OR CONDITION IT
    # ON NEW ENTRY READINESS.
    # --------------------------------------------------------

    result["management_handover"] = (
        unit_8_result.get(
            "management_handover"
        )
    )

    # --------------------------------------------------------
    # ORDINARY NO-ENTRY CONDITION
    # --------------------------------------------------------

    if unit_8_result.get(
        "entry_eligible"
    ) is not True:

        reason = (

            unit_8_result.get("reason")

            or unit_8_result.get(
                "skip_reason"
            )

            or "NO_NEW_ENTRY"
        )

        return unit_9_idle(

            result,

            reason
        )

    # --------------------------------------------------------
    # EXTRACT EXECUTABLE TRADE PLAN
    # --------------------------------------------------------

    try:

        extracted = unit_9_extract_plan(
            unit_8_result
        )

        candidate = unit_9_execution_candidate(

            config,

            extracted
        )

    except (
        ValueError,
        TypeError,
        KeyError,
        InvalidOperation
    ) as exc:

        return unit_9_handover_error(

            result,

            "EXECUTION_HANDOVER_ERROR: "

            + str(exc)
        )

    # --------------------------------------------------------
    # PRESERVE UNIT 8 TRADE PLAN
    #
    # NO RECONSTRUCTION OF ENTRY QUANTITY.
    # NO NEW ENTRY MARGIN.
    # NO LEVERAGE ADJUSTMENT.
    # --------------------------------------------------------

    result.update({

        "status":
            "READY",

        "reason":
            "EXECUTION_CANDIDATE_READY",

        "skip_reason":
            "NONE",

        "active_mode":
            extracted["active_mode"],

        "direction":
            extracted["direction"],

        "market_symbol":
            extracted["market_symbol"],

        "order_symbol":
            extracted["order_symbol"],

        "demo_order_symbol":
            extracted["order_symbol"],

        "execution_environment":
            extracted["execution_environment"],

        "account_id":
            extracted["account_id"],

        "signal_qualified":
            True,

        "execution_intent":
            True,

        "trade_plan_ready":
            True,

        "execution_ready":
            True,

        "entry_eligible":
            True,

        "trade_plan":
            extracted["plan"],

        "execution_candidate":
            candidate,

        "position_sizing":
            extracted["sizing"],

        "entry_margin_usdt":
            extracted["entry_margin_exact"],

        "entry_margin_source":
            extracted["entry_margin_source"],

        "entry_margin_verified":
            False,

        "entry_margin_preserved":
            True,

        "quantity":

            float(
                extracted["quantity"]
            ),

        "quantity_exact":
            extracted["quantity_exact"],

        "selected_leverage":

            float(
                extracted["selected_leverage"]
            ),

        "leverage_source":

            extracted["sizing"].get(

                "leverage_source",

                "UNIT_8_SELECTED_LEVERAGE"
            ),

        "exchange_leverage_verified":
            False,

        "margin_budget_prechecked":
            False,

        "margin_budget_fresh_verified":
            False,

        "signal_created_at":
            extracted["signal_created_at"],

        "signal_expires_at":
            extracted["signal_expires_at"],

        "backup_policy":
            candidate["backup_policy"],

        "order_payload_created":
            False,

        "trade_authorized":
            False,

        "exchange_write":
            False,

        "read_only":
            True,
    })

    return result


# ============================================================
# 9.12 UNIVERSAL CONTRACT SPECIFICATION ACCESSOR
#
# ORIGINAL CALLABLE NAME PRESERVED.
#
# UNIT 8 OWNS CONTRACT SPECIFICATION
# RETRIEVAL AND NORMALIZATION.
#
# NO DUPLICATE EXCHANGE IMPLEMENTATION.
#
# OPTIONAL COMPATIBILITY ACCESSOR.
#
# NOT CALLED BY THE MAIN UNIT 9 CONTROLLER.
# ============================================================

def unit_9_load_symbol_specifications(
    config,
    symbol
):

    symbol = str(
        symbol
    ).strip().upper()

    if not symbol:

        raise ValueError(
            "CONTRACT SYMBOL UNAVAILABLE"
        )

    specifications = (
        unit_8_contract_specifications(
            symbol
        )
    )

    if not isinstance(
        specifications,
        dict
    ):

        raise ValueError(
            "CONTRACT SPECIFICATIONS UNAVAILABLE"
        )

    precision = {

        key: specifications.get(key)

        for key in (

            "quantity_precision",

            "price_precision",

            "quantity_step",

            "minimum_quantity",

            "price_step",

            "contract_multiplier",

            "contract_value",

            "minimum_notional",

            "maximum_quantity",
        )
    }

    precision["specifications_symbol"] = (
        symbol
    )

    config["market_precision"] = precision

    return precision


# ============================================================
# 9.13 OPTIONAL UNIT 9 REPORT
#
# NO TELEGRAM CONFIGURATION MESSAGE.
#
# NO EXCHANGE REQUEST.
#
# NO EXECUTION SIDE EFFECT.
# ============================================================

def unit_9_report(result):

    log("=" * 72)

    log(
        "UNIT 9 V5 EXECUTION HANDOVER"
    )

    fields = (

        (
            "MARKET SYMBOL",
            "market_symbol"
        ),

        (
            "ORDER SYMBOL",
            "order_symbol"
        ),

        (
            "EXECUTION ENVIRONMENT",
            "execution_environment"
        ),

        (
            "ACTIVE MODE",
            "active_mode"
        ),

        (
            "DIRECTION",
            "direction"
        ),

        (
            "ENTRY MARGIN USDT",
            "entry_margin_usdt"
        ),

        (
            "ENTRY MARGIN SOURCE",
            "entry_margin_source"
        ),

        (
            "EXECUTION QUANTITY",
            "quantity_exact"
        ),

        (
            "SELECTED LEVERAGE",
            "selected_leverage"
        ),

        (
            "EXECUTION READY",
            "execution_ready"
        ),

        (
            "STATUS",
            "status"
        ),

        (
            "REASON",
            "reason"
        ),
    )

    for label, key in fields:

        log(

            "UNIT 9 "

            + label

            + " = "

            + str(
                result.get(key)
            )
        )

    log(
        "UNIT 9 SIZING RECALCULATED = FALSE"
    )

    log(
        "UNIT 9 ORDER PAYLOAD CREATED = FALSE"
    )

    log(
        "UNIT 9 EXCHANGE WRITE = FALSE"
    )

    log("=" * 72)


# ============================================================
# 9.14 CONTINUOUS SCAN ADAPTER
#
# NO INDEPENDENT LOOP.
# NO STARTUP EXECUTION.
#
# EXPLICIT CURRENT UNIT 8 INPUT.
# NO STALE UPSTREAM GLOBAL DEPENDENCY.
# ============================================================

def fresh_unit_9_hybrid_adapter(
    config,
    unit_8_result,
    report=False
):

    global UNIT_9_LAST_RESULT

    result = fresh_reconstruction_unit_9(

        config,

        unit_8_result
    )

    UNIT_9_LAST_RESULT = result

    if report:

        unit_9_report(result)

    return result


# ============================================================
# 9.15 OPTIONAL LOCAL FUNCTIONAL TEST
#
# NO NETWORK REQUEST.
# NO DATABASE MUTATION.
# NO RENDER VARIABLE MODIFICATION.
# NO ORDER SUBMISSION.
#
# NOT A STARTUP REQUIREMENT.
# ============================================================

def unit_9_local_test():

    tests = {}

    config = {

        "strategy": {},

        "controls": {},
    }

    # --------------------------------------------------------
    # TEST 1: ORDINARY IDLE
    # --------------------------------------------------------

    idle = fresh_reconstruction_unit_9(

        config,

        {

            "status":
                "IDLE",

            "entry_eligible":
                False,

            "reason":
                "NO_ENTRY_CANDIDATE",
        }
    )

    tests["NORMAL_IDLE"] = (

        idle["status"] == "IDLE"

        and not idle["execution_ready"]
    )

    # --------------------------------------------------------
    # TEST 2: DEMO EXECUTION HANDOVER
    # --------------------------------------------------------

    sizing = {

        "margin_allocation":
            8,

        "quantity":
            12,

        "quantity_exact":
            "12",

        "leverage_target":
            5,

        "quantity_step":
            1,

        "price_step":
            0.001,

        "max_backups":
            5,

        "backup_margin_percent":
            0.5,

        "leverage_source":
            "RENDER_CONFIGURATION",
    }

    plan = {

        "market_symbol":
            "NEARUSDT",

        "order_symbol":
            "NEARSUSDT",

        "execution_environment":
            "DEMO",

        "account_id":
            "LOCAL_TEST_DEMO",

        "active_mode":
            "STRUCTURE",

        "direction":
            "SHORT",

        "quantity":
            12,

        "quantity_exact":
            "12",

        "position_sizing":
            sizing,
    }

    upstream = {

        "status":
            "READY",

        "entry_eligible":
            True,

        "trade_plan":
            plan,
    }

    demo = fresh_reconstruction_unit_9(

        config,

        upstream
    )

    tests["DEMO_HANDOVER"] = (

        demo["execution_ready"]

        and demo["order_symbol"]
        == "NEARSUSDT"
    )

    tests["ENTRY_MARGIN_PRESERVED"] = (

        demo["entry_margin_usdt"]
        == "8"
    )

    tests["QUANTITY_PRESERVED"] = (

        demo["quantity_exact"]
        == "12"
    )

    tests["LEVERAGE_PRESERVED"] = (

        demo["selected_leverage"]
        == 5
    )

    tests["PLAN_PRESERVED"] = (

        demo["trade_plan"] is plan
    )

    # --------------------------------------------------------
    # TEST 3: CASH ENVIRONMENT HANDOVER
    #
    # LOCAL DATA ONLY.
    # NO CASH ORDER.
    # --------------------------------------------------------

    cash_plan = {

        **plan,

        "market_symbol":
            "LINKUSDT",

        "order_symbol":
            "LINKUSDT",

        "execution_environment":
            "CASH",

        "account_id":
            "LOCAL_TEST_CASH",
    }

    cash = fresh_reconstruction_unit_9(

        config,

        {

            "entry_eligible":
                True,

            "trade_plan":
                cash_plan,
        }
    )

    tests["CASH_HANDOVER"] = (

        cash["execution_ready"]

        and cash["execution_environment"]
        == "CASH"

        and cash["order_symbol"]
        == "LINKUSDT"
    )

    # --------------------------------------------------------
    # TEST 4: EXISTING MANAGEMENT INDEPENDENCE
    # --------------------------------------------------------

    management = {

        "management_required":
            True,

        "open_position_count":
            1,
    }

    occupied = fresh_reconstruction_unit_9(

        config,

        {

            "entry_eligible":
                False,

            "reason":
                "EXISTING_POSITION_OR_PENDING_ENTRY",

            "management_handover":
                management,
        }
    )

    tests["MANAGEMENT_INDEPENDENCE"] = (

        not occupied["execution_ready"]

        and occupied["management_handover"]
        is management
    )

    # --------------------------------------------------------
    # TEST 5: UNUSABLE QUANTITY
    # --------------------------------------------------------

    invalid_plan = {

        **plan,

        "quantity_exact":
            "0",
    }

    invalid = fresh_reconstruction_unit_9(

        config,

        {

            "entry_eligible":
                True,

            "trade_plan":
                invalid_plan,
        }
    )

    tests["INVALID_QUANTITY_HANDOVER"] = (

        invalid["status"] == "ERROR"

        and not invalid["execution_ready"]
    )

    # --------------------------------------------------------
    # TEST 6: INDEPENDENT BACKUP TP POLICY
    # --------------------------------------------------------

    backup = demo.get(
        "backup_policy"
    ) or {}

    tests["INDEPENDENT_BACKUP_TP"] = (

        backup.get(
            "independent_tp1_tp2_tp3"
        ) is True

        and backup.get(
            "max_backups"
        ) == 5

        and backup.get(
            "backup_margin_reserved"
        ) is False
    )

    # --------------------------------------------------------
    # TEST 7: NO EXCHANGE MUTATION
    # --------------------------------------------------------

    tests["NO_EXCHANGE_WRITE"] = all(

        item["exchange_write"] is False

        for item in (

            idle,

            demo,

            cash,

            occupied,

            invalid
        )
    )

    return {

        "tests":
            tests,

        "passed":

            sum(
                bool(value)
                for value in tests.values()
            ),

        "total":
            len(tests),

        "all_pass":
            all(tests.values()),

        "network_used":
            False,

        "exchange_write":
            False,
    }


# ============================================================
# END COMPLETE UNIT 9 V5
#
# ORIGINAL EXECUTION CANDIDATE FUNCTIONALITY.
#
# DYNAMIC MARKET SYMBOL.
# DYNAMIC ORDER SYMBOL.
# DYNAMIC DEMO / CASH ENVIRONMENT.
#
# ACCEPTED ENTRY MARGIN PRESERVED.
# EXECUTABLE QUANTITY PRESERVED.
# DIRECTIONAL LEVERAGE PRESERVED.
#
# INDEPENDENT B1-B5 TP POLICY.
#
# NO DUPLICATE SIZING.
# NO DUPLICATE CONFIGURATION CONTROLLER.
# NO DUPLICATE QUALIFICATION.
# NO MANDATORY VERSION CHECK.
# NO FIXED BTC DEPENDENCY.
# NO DEMO ONLY RESTRICTION.
# NO STARTUP EXECUTION.
# NO EXCHANGE WRITE.
#
# UNIT 10 STARTS AT ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 10 V4 REPLACEMENT
#
# DYNAMIC WEEX EXECUTION INSTRUCTION
#
# UNIT 9 -> UNIT 10 -> UNIT 11
#
# DEMO AND CASH ENVIRONMENT SUPPORT
# DYNAMIC MARKET AND ORDER SYMBOL
# EXACT EXECUTION QUANTITY PRESERVATION
# ACCEPTED ENTRY MARGIN PRESERVATION
# DIRECTIONAL LEVERAGE PRESERVATION
#
# ZERO INDENTATION
# ============================================================


UNIT_10_VERSION = "UNIT10_V4_DYNAMIC_EXECUTION"

UNIT_10_LAST_RESULT = None


# ============================================================
# 10.1 ESSENTIAL EXECUTION NUMBER NORMALIZATION
#
# NO QUANTITY RECALCULATION.
# NO LEVERAGE RECALCULATION.
# NO MARGIN RECALCULATION.
# ============================================================

def unit_10_decimal(value, name):

    if value is None or isinstance(value, bool):

        raise ValueError(
            name + " UNAVAILABLE"
        )

    try:

        number = Decimal(str(value))

    except (
        InvalidOperation,
        ValueError,
        TypeError
    ):

        raise ValueError(
            name + " INVALID"
        ) from None

    if not number.is_finite() or number <= 0:

        raise ValueError(
            name + " MUST BE POSITIVE AND FINITE"
        )

    return number


# ============================================================
# 10.2 EXACT DECIMAL REPRESENTATION
#
# NO FLOAT ROUNDING.
# NO SCIENTIFIC NOTATION IN QUANTITY.
# ============================================================

def unit_10_exact(value):

    return format(
        Decimal(str(value)),
        "f"
    )


# ============================================================
# 10.3 ORIGINAL 19-FIELD OUTPUT CONTRACT
#
# RETAIN ORIGINAL USEFUL OUTPUT NAMES.
#
# EXTEND WITH DYNAMIC EXECUTION INFORMATION.
#
# LEGACY FLAGS ARE DESCRIPTIVE ONLY.
# ============================================================

def unit_10_base_result(
    unit_9_result=None
):

    upstream = unit_9_result or {}

    return {

        "status":
            "IDLE",

        "active_mode":

            upstream.get(
                "active_mode",
                "NONE"
            ),

        "direction":

            upstream.get(
                "direction",
                "NONE"
            ),

        "signal_qualified":

            upstream.get(
                "signal_qualified",
                False
            ) is True,

        "execution_intent":
            False,

        "trade_plan_ready":
            False,

        "trade_plan":
            None,

        "execution_ready":
            False,

        "execution_candidate":
            None,

        "demo_boundary_ready":
            False,

        "demo_submission_instruction":
            None,

        "skip_reason":
            "NONE",

        "order_payload_created":
            False,

        "demo_submission_requested":
            False,

        "real_submission_requested":
            False,

        "tp_execution_requested":
            False,

        "sl_execution_requested":
            False,

        "backup_execution_requested":
            False,

        "read_only":
            True,

        # ----------------------------------------------------
        # DYNAMIC EXECUTION EXTENSIONS
        # ----------------------------------------------------

        "unit_10_version":
            UNIT_10_VERSION,

        "execution_environment":

            upstream.get(
                "execution_environment"
            ),

        "market_symbol":

            upstream.get(
                "market_symbol"
            ),

        "order_symbol":

            upstream.get(
                "order_symbol"
            ),

        "account_id":

            upstream.get(
                "account_id"
            ),

        "execution_boundary_ready":
            False,

        "cash_boundary_ready":
            False,

        "execution_instruction":
            None,

        "cash_submission_instruction":
            None,

        "entry_eligible":
            False,

        "entry_margin_usdt":
            None,

        "entry_margin_source":
            None,

        "quantity":
            None,

        "quantity_exact":
            None,

        "selected_leverage":
            None,

        "leverage_source":
            None,

        "position_sizing":
            None,

        "signal_created_at":
            None,

        "signal_expires_at":
            None,

        "backup_policy":
            None,

        "reason":
            "NONE",

        "trade_authorized":
            False,

        "exchange_write":
            False,

        "management_handover":

            upstream.get(
                "management_handover"
            ),
    }


# ============================================================
# 10.4 NORMAL NON-READY HANDOVER
#
# IDLE IS NOT AN EXECUTION ERROR.
#
# NO EFFECT ON EXISTING POSITIONS.
# ============================================================

def unit_10_nonready(
    result,
    reason,
    status="IDLE"
):

    result.update({

        "status":
            status,

        "reason":
            str(reason),

        "skip_reason":
            str(reason),

        "execution_intent":
            False,

        "entry_eligible":
            False,

        "trade_plan_ready":
            False,

        "execution_ready":
            False,

        "execution_boundary_ready":
            False,

        "demo_boundary_ready":
            False,

        "cash_boundary_ready":
            False,

        "trade_plan":
            None,

        "execution_candidate":
            None,

        "execution_instruction":
            None,

        "demo_submission_instruction":
            None,

        "cash_submission_instruction":
            None,
    })

    return result


# ============================================================
# 10.5 ESSENTIAL EXECUTION HANDOVER EXTRACTION
#
# RECEIVE CURRENT UNIT 9 RESULT.
#
# NO GLOBAL UPSTREAM RESULT.
# NO MANDATORY VERSION CHECK.
# NO EXCHANGE API REQUEST.
# NO RENDER VARIABLE REPROCESSING.
# ============================================================

def unit_10_extract_execution(
    unit_9_result
):

    plan = unit_9_result.get(
        "trade_plan"
    )

    candidate = unit_9_result.get(
        "execution_candidate"
    )

    if not isinstance(plan, dict):

        raise ValueError(
            "TRADE PLAN UNAVAILABLE"
        )

    if not isinstance(candidate, dict):

        raise ValueError(
            "EXECUTION CANDIDATE UNAVAILABLE"
        )

    sizing = plan.get(
        "position_sizing"
    )

    if not isinstance(sizing, dict):

        raise ValueError(
            "POSITION SIZING UNAVAILABLE"
        )

    # --------------------------------------------------------
    # DYNAMIC EXECUTION IDENTITY
    # --------------------------------------------------------

    market_symbol = str(

        candidate.get("market_symbol")

        or plan.get("market_symbol")

        or plan.get("symbol")

        or ""

    ).strip().upper()

    order_symbol = str(

        candidate.get("order_symbol")

        or plan.get("order_symbol")

        or plan.get("demo_order_symbol")

        or ""

    ).strip().upper()

    environment = str(

        candidate.get("execution_environment")

        or plan.get("execution_environment")

        or ""

    ).strip().upper()

    account_id = (

        candidate.get("account_id")

        or plan.get("account_id")
    )

    direction = str(

        candidate.get("direction")

        or plan.get("direction")

        or ""

    ).strip().upper()

    active_mode = str(

        candidate.get("active_mode")

        or plan.get("active_mode")

        or ""

    ).strip().upper()

    # --------------------------------------------------------
    # ESSENTIAL ORDER IDENTITY
    #
    # NO SYMBOL SUFFIX VERIFICATION.
    # NO DEMO DIRECTORY VERIFICATION.
    # NO API PERMISSION VERIFICATION.
    # --------------------------------------------------------

    if not market_symbol or not order_symbol:

        raise ValueError(
            "EXECUTION SYMBOL UNAVAILABLE"
        )

    if environment not in (
        "DEMO", "CASH"
    ):

        raise ValueError(
            "EXECUTION ENVIRONMENT INVALID"
        )

    if not account_id:

        raise ValueError(
            "ACCOUNT IDENTITY UNAVAILABLE"
        )

    if direction not in (
        "LONG", "SHORT"
    ):

        raise ValueError(
            "EXECUTION DIRECTION INVALID"
        )

    if not active_mode or active_mode == "NONE":

        raise ValueError(
            "ACTIVE MODE UNAVAILABLE"
        )

    # --------------------------------------------------------
    # PRESERVE EXECUTION QUANTITY
    # --------------------------------------------------------

    raw_quantity = candidate.get(
        "quantity_exact"
    )

    if raw_quantity is None:

        raw_quantity = plan.get(
            "quantity_exact"
        )

    if raw_quantity is None:

        raw_quantity = sizing.get(
            "quantity_exact"
        )

    if raw_quantity is None:

        raw_quantity = plan.get(
            "quantity"
        )

    quantity = unit_10_decimal(

        raw_quantity,

        "EXECUTION QUANTITY"
    )

    # --------------------------------------------------------
    # PRESERVE ACCEPTED ENTRY MARGIN
    # --------------------------------------------------------

    raw_margin = candidate.get(
        "entry_margin_usdt"
    )

    if raw_margin is None:

        raw_margin = unit_9_result.get(
            "entry_margin_usdt"
        )

    if raw_margin is None:

        raw_margin = sizing.get(
            "margin_allocation"
        )

    entry_margin = unit_10_decimal(

        raw_margin,

        "ACCEPTED ENTRY MARGIN"
    )

    # --------------------------------------------------------
    # PRESERVE SELECTED LEVERAGE
    # --------------------------------------------------------

    raw_leverage = candidate.get(
        "selected_leverage"
    )

    if raw_leverage is None:

        raw_leverage = sizing.get(
            "leverage_target"
        )

    leverage = unit_10_decimal(

        raw_leverage,

        "SELECTED LEVERAGE"
    )

    # --------------------------------------------------------
    # ESSENTIAL IDENTITY CONSISTENCY
    #
    # COMPARE VALUES, NOT PYTHON OBJECT IDENTITY.
    #
    # SERIALIZED AND RESTORED DICTIONARIES
    # REMAIN ACCEPTABLE.
    # --------------------------------------------------------

    expected_identity = {

        "market_symbol":
            market_symbol,

        "order_symbol":
            order_symbol,

        "execution_environment":
            environment,

        "account_id":
            account_id,

        "direction":
            direction,

        "active_mode":
            active_mode,
    }

    for source in (
        plan,
        candidate,
        unit_9_result
    ):

        for key, expected in expected_identity.items():

            actual = source.get(key)

            if actual is None:

                continue

            if key != "account_id":

                actual = str(
                    actual
                ).strip().upper()

            if actual != expected:

                raise ValueError(

                    "CONFLICTING EXECUTION IDENTITY: "

                    + key
                )

    # --------------------------------------------------------
    # PRESERVE EXACT QUANTITY ACROSS HANDOVERS
    #
    # NO NEW SIZING CALCULATION.
    # --------------------------------------------------------

    for source in (
        plan,
        sizing,
        candidate,
        unit_9_result
    ):

        exact = source.get(
            "quantity_exact"
        )

        if exact is None:

            continue

        if unit_10_decimal(

            exact,

            "HANDOVER QUANTITY"

        ) != quantity:

            raise ValueError(
                "CONFLICTING EXACT EXECUTION QUANTITY"
            )

    return {

        "trade_plan":
            plan,

        "execution_candidate":
            candidate,

        "position_sizing":
            sizing,

        "market_symbol":
            market_symbol,

        "order_symbol":
            order_symbol,

        "execution_environment":
            environment,

        "account_id":
            account_id,

        "direction":
            direction,

        "active_mode":
            active_mode,

        "quantity":
            quantity,

        "quantity_exact":
            unit_10_exact(quantity),

        "entry_margin_usdt":
            unit_10_exact(entry_margin),

        "selected_leverage":
            leverage,

        "entry_margin_source":

            candidate.get(

                "entry_margin_source",

                "UNIT_8_ACCEPTED_CONFIGURATION"
            ),

        "leverage_source":

            sizing.get(

                "leverage_source",

                "UNIT_8_SELECTED_LEVERAGE"
            ),

        "signal_created_at":

            candidate.get(
                "signal_created_at"
            ),

        "signal_expires_at":

            candidate.get(
                "signal_expires_at"
            ),

        "backup_policy":

            candidate.get(
                "backup_policy"
            ),
    }


# ============================================================
# 10.6 DYNAMIC EXECUTION INSTRUCTION
#
# INTERNAL INSTRUCTION ONLY.
#
# NOT A WEEX ORDER PAYLOAD.
# NOT AN EXCHANGE ORDER.
#
# UNIT 11 BUILDS THE ACTUAL PAYLOAD.
# UNIT 12 SUBMITS THE ACTUAL ORDER.
# ============================================================

def unit_10_build_instruction(
    config,
    execution
):

    exchange = config.get(
        "exchange", {}
    )

    return {

        "exchange":

            exchange.get(
                "name",
                "WEEX"
            ),

        "api_version":

            exchange.get(
                "api_version",
                "V3"
            ),

        "execution_environment":

            execution[
                "execution_environment"
            ],

        "account_id":

            execution[
                "account_id"
            ],

        "market_symbol":

            execution[
                "market_symbol"
            ],

        "order_symbol":

            execution[
                "order_symbol"
            ],

        "demo_order_symbol":

            execution[
                "order_symbol"
            ],

        "active_mode":

            execution[
                "active_mode"
            ],

        "direction":

            execution[
                "direction"
            ],

        "entry_type":
            "E0",

        "order_type":
            "MARKET",

        "position_action":
            "OPEN",

        "quantity":

            float(
                execution["quantity"]
            ),

        "quantity_exact":

            execution[
                "quantity_exact"
            ],

        "entry_margin_usdt":

            execution[
                "entry_margin_usdt"
            ],

        "entry_margin_source":

            execution[
                "entry_margin_source"
            ],

        "selected_leverage":

            float(
                execution[
                    "selected_leverage"
                ]
            ),

        "leverage_source":

            execution[
                "leverage_source"
            ],

        "trade_plan":

            execution[
                "trade_plan"
            ],

        "execution_candidate":

            execution[
                "execution_candidate"
            ],

        "position_sizing":

            execution[
                "position_sizing"
            ],

        "signal_created_at":

            execution[
                "signal_created_at"
            ],

        "signal_expires_at":

            execution[
                "signal_expires_at"
            ],

        "backup_policy":

            execution[
                "backup_policy"
            ],

        # ----------------------------------------------------
        # EXECUTION RESPONSIBILITY
        #
        # THESE ARE DESCRIPTIVE.
        #
        # DO NOT REQUIRE UNIT 11 TO VERIFY
        # THESE FLAGS BEFORE BUILDING PAYLOAD.
        # ----------------------------------------------------

        "anti_duplicate_required":
            True,

        "one_direction_only_required":
            True,

        "active_trade_mode_lock_required":
            True,

        "payload_creation_allowed":
            True,

        "submission_allowed":
            False,

        "payload_owner":
            "UNIT_11",

        "submission_owner":
            "UNIT_12",

        "read_only":
            True,
    }


# ============================================================
# 10.7 COMPLETE UNIT 10 CONTROLLER
#
# NO REPEATED STRATEGY QUALIFICATION.
# NO REPEATED ENTRY MARGIN ACCEPTANCE.
# NO REPEATED ACCOUNT VERIFICATION.
# NO REPEATED LEVERAGE VERIFICATION.
# NO REPEATED QUANTITY CALCULATION.
# NO REPEATED EXPOSURE CHECK.
# NO DEMO ONLY RESTRICTION.
#
# EXISTING POSITION MANAGEMENT REMAINS
# INDEPENDENT OF THIS CONTROLLER.
# ============================================================

def fresh_reconstruction_unit_10(
    config,
    unit_9_result
):

    if not isinstance(
        unit_9_result,
        dict
    ):

        return unit_10_nonready(

            unit_10_base_result(),

            "UNIT_9_RESULT_UNAVAILABLE",

            status="ERROR"
        )

    result = unit_10_base_result(
        unit_9_result
    )

    # --------------------------------------------------------
    # PRESERVE ORDINARY IDLE STATE
    # --------------------------------------------------------

    if unit_9_result.get(
        "execution_ready"
    ) is not True:

        reason = (

            unit_9_result.get("reason")

            or unit_9_result.get("skip_reason")

            or "NO_EXECUTION_CANDIDATE"
        )

        upstream_status = str(

            unit_9_result.get(
                "status",
                "IDLE"
            )

        ).upper()

        if upstream_status not in (

            "IDLE",

            "BLOCKED",

            "ERROR"
        ):

            upstream_status = "IDLE"

        return unit_10_nonready(

            result,

            reason,

            status=upstream_status
        )

    # --------------------------------------------------------
    # PREPARE EXECUTION INSTRUCTION
    # --------------------------------------------------------

    try:

        execution = (
            unit_10_extract_execution(
                unit_9_result
            )
        )

        instruction = (
            unit_10_build_instruction(

                config,

                execution
            )
        )

    except (
        ValueError,
        TypeError,
        KeyError,
        AttributeError,
        InvalidOperation,
        OverflowError
    ) as exc:

        return unit_10_nonready(

            result,

            "EXECUTION_INSTRUCTION_ERROR: "

            + str(exc),

            status="ERROR"
        )

    # --------------------------------------------------------
    # DYNAMIC EXECUTION ENVIRONMENT
    # --------------------------------------------------------

    environment = execution[
        "execution_environment"
    ]

    demo_ready = environment == "DEMO"

    cash_ready = environment == "CASH"

    # --------------------------------------------------------
    # COMPLETE UNIT 11 HANDOVER
    #
    # ONE AUTHORITATIVE EXECUTION INSTRUCTION.
    #
    # LEGACY DEMO FIELD RETAINED FOR
    # DEMO COMPATIBILITY ONLY.
    # --------------------------------------------------------

    result.update({

        "status":
            "READY",

        "reason":
            "EXECUTION_INSTRUCTION_READY",

        "skip_reason":
            "NONE",

        "active_mode":

            execution[
                "active_mode"
            ],

        "direction":

            execution[
                "direction"
            ],

        "market_symbol":

            execution[
                "market_symbol"
            ],

        "order_symbol":

            execution[
                "order_symbol"
            ],

        "demo_order_symbol":

            execution[
                "order_symbol"
            ],

        "execution_environment":
            environment,

        "account_id":

            execution[
                "account_id"
            ],

        "signal_qualified":

            unit_9_result.get(
                "signal_qualified",
                False
            ),

        "entry_eligible":
            True,

        "execution_intent":
            True,

        "trade_plan_ready":
            True,

        "trade_plan":

            execution[
                "trade_plan"
            ],

        "execution_ready":
            True,

        "execution_candidate":

            execution[
                "execution_candidate"
            ],

        "execution_boundary_ready":
            True,

        "execution_instruction":
            instruction,

        "demo_boundary_ready":
            demo_ready,

        "cash_boundary_ready":
            cash_ready,

        "demo_submission_instruction":

            instruction

            if demo_ready

            else None,

        "cash_submission_instruction":

            instruction

            if cash_ready

            else None,

        "position_sizing":

            execution[
                "position_sizing"
            ],

        "quantity":

            float(
                execution["quantity"]
            ),

        "quantity_exact":

            execution[
                "quantity_exact"
            ],

        "entry_margin_usdt":

            execution[
                "entry_margin_usdt"
            ],

        "entry_margin_source":

            execution[
                "entry_margin_source"
            ],

        "selected_leverage":

            float(
                execution[
                    "selected_leverage"
                ]
            ),

        "leverage_source":

            execution[
                "leverage_source"
            ],

        "signal_created_at":

            execution[
                "signal_created_at"
            ],

        "signal_expires_at":

            execution[
                "signal_expires_at"
            ],

        "backup_policy":

            execution[
                "backup_policy"
            ],

        "order_payload_created":
            False,

        "demo_submission_requested":
            False,

        "real_submission_requested":
            False,

        "tp_execution_requested":
            False,

        "sl_execution_requested":
            False,

        "backup_execution_requested":
            False,

        "trade_authorized":
            False,

        "exchange_write":
            False,

        "read_only":
            True,
    })

    return result


# ============================================================
# 10.8 OPTIONAL UNIT 10 REPORT
#
# NO TELEGRAM MESSAGE.
# NO DATABASE MUTATION.
# NO NETWORK REQUEST.
# NO ORDER SUBMISSION.
# ============================================================

def unit_10_report(result):

    log("=" * 72)

    log(
        "UNIT 10 V4 DYNAMIC EXECUTION INSTRUCTION"
    )

    fields = (

        (
            "MARKET SYMBOL",
            "market_symbol"
        ),

        (
            "ORDER SYMBOL",
            "order_symbol"
        ),

        (
            "EXECUTION ENVIRONMENT",
            "execution_environment"
        ),

        (
            "ACTIVE MODE",
            "active_mode"
        ),

        (
            "DIRECTION",
            "direction"
        ),

        (
            "ENTRY MARGIN PRESERVED",
            "entry_margin_usdt"
        ),

        (
            "ENTRY MARGIN SOURCE",
            "entry_margin_source"
        ),

        (
            "LEVERAGE PRESERVED",
            "selected_leverage"
        ),

        (
            "QUANTITY PRESERVED",
            "quantity_exact"
        ),

        (
            "EXECUTION READY",
            "execution_ready"
        ),

        (
            "EXECUTION BOUNDARY READY",
            "execution_boundary_ready"
        ),

        (
            "DEMO BOUNDARY READY",
            "demo_boundary_ready"
        ),

        (
            "CASH BOUNDARY READY",
            "cash_boundary_ready"
        ),

        (
            "STATUS",
            "status"
        ),

        (
            "REASON",
            "reason"
        ),
    )

    for label, key in fields:

        log(

            "UNIT 10 "

            + label

            + " = "

            + str(
                result.get(key)
            )
        )

    log(
        "UNIT 10 QUANTITY RECALCULATED = FALSE"
    )

    log(
        "UNIT 10 LEVERAGE RECALCULATED = FALSE"
    )

    log(
        "UNIT 10 ORDER PAYLOAD CREATED = FALSE"
    )

    log(
        "UNIT 10 EXCHANGE WRITE = FALSE"
    )

    log("=" * 72)


# ============================================================
# 10.9 CONTINUOUS SCAN ADAPTER
#
# ORIGINAL CALLABLE NAME PRESERVED.
#
# NO STARTUP EXECUTION.
# NO INDEPENDENT TRADING LOOP.
# NO STALE UPSTREAM GLOBAL DEPENDENCY.
# ============================================================

def fresh_unit_10_hybrid_adapter(
    execution_config,
    unit_9_result,
    report=False
):

    global UNIT_10_LAST_RESULT

    result = fresh_reconstruction_unit_10(

        execution_config,

        unit_9_result
    )

    UNIT_10_LAST_RESULT = result

    if report:

        unit_10_report(
            result
        )

    return result


# ============================================================
# 10.10 OPTIONAL UNIT 11 INSTRUCTION ACCESSOR
#
# NO NETWORK REQUEST.
# NO ADDITIONAL QUALIFICATION.
# ============================================================

def unit_10_execution_handover(
    result
):

    return {

        "execution_ready":

            result.get(
                "execution_ready",
                False
            ),

        "execution_instruction":

            result.get(
                "execution_instruction"
            ),

        "execution_environment":

            result.get(
                "execution_environment"
            ),

        "reason":

            result.get(
                "reason"
            ),
    }


# ============================================================
# 10.11 OPTIONAL LOCAL FUNCTIONAL TEST
#
# NO EXCHANGE CONNECTION.
# NO SQLITE MUTATION.
# NO RENDER MODIFICATION.
# NO ACTUAL DEMO OR CASH ORDER.
#
# NOT A STARTUP REQUIREMENT.
# ============================================================

def unit_10_local_test():

    tests = {}

    config = {

        "exchange": {

            "name":
                "WEEX",

            "api_version":
                "V3",
        }
    }

    # --------------------------------------------------------
    # TEST 1: ORDINARY IDLE
    # --------------------------------------------------------

    idle = fresh_reconstruction_unit_10(

        config,

        {

            "status":
                "IDLE",

            "execution_ready":
                False,

            "reason":
                "NO_ENTRY_CANDIDATE",
        }
    )

    tests["NORMAL_IDLE"] = (

        idle["status"] == "IDLE"

        and not idle["execution_ready"]

        and idle["execution_instruction"] is None
    )

    # --------------------------------------------------------
    # TEST 2: DYNAMIC DEMO INSTRUCTION
    # --------------------------------------------------------

    sizing = {

        "margin_allocation":
            8,

        "quantity_exact":
            "12",

        "leverage_target":
            5,

        "leverage_source":
            "RENDER_CONFIGURATION",
    }

    plan = {

        "market_symbol":
            "NEARUSDT",

        "order_symbol":
            "NEARSUSDT",

        "execution_environment":
            "DEMO",

        "account_id":
            "LOCAL_DEMO_TEST",

        "active_mode":
            "STRUCTURE",

        "direction":
            "SHORT",

        "quantity_exact":
            "12",

        "position_sizing":
            sizing,
    }

    candidate = {

        **plan,

        "entry_margin_usdt":
            "8",

        "selected_leverage":
            5,

        "trade_plan":
            plan,

        "backup_policy": {

            "max_backups":
                5,

            "independent_tp1_tp2_tp3":
                True,
        }
    }

    upstream = {

        "status":
            "READY",

        "signal_qualified":
            True,

        "execution_ready":
            True,

        "trade_plan":
            plan,

        "execution_candidate":
            candidate,
    }

    demo = fresh_reconstruction_unit_10(

        config,

        upstream
    )

    tests["DEMO_INSTRUCTION"] = (

        demo["execution_ready"]

        and demo["demo_boundary_ready"]

        and not demo["cash_boundary_ready"]
    )

    tests["DYNAMIC_MARKET_SYMBOL"] = (

        demo["market_symbol"]
        == "NEARUSDT"
    )

    tests["DYNAMIC_ORDER_SYMBOL"] = (

        demo["order_symbol"]
        == "NEARSUSDT"
    )

    tests["QUANTITY_PRESERVED"] = (

        demo["quantity_exact"]
        == "12"
    )

    tests["ENTRY_MARGIN_PRESERVED"] = (

        demo["entry_margin_usdt"]
        == "8"
    )

    tests["LEVERAGE_PRESERVED"] = (

        demo["selected_leverage"]
        == 5
    )

    # --------------------------------------------------------
    # TEST 3: DYNAMIC CASH INSTRUCTION
    #
    # LOCAL TEST DATA ONLY.
    # --------------------------------------------------------

    cash_plan = {

        **plan,

        "market_symbol":
            "LINKUSDT",

        "order_symbol":
            "LINKUSDT",

        "execution_environment":
            "CASH",

        "account_id":
            "LOCAL_CASH_TEST",
    }

    cash_candidate = {

        **candidate,

        **cash_plan,

        "trade_plan":
            cash_plan,
    }

    cash = fresh_reconstruction_unit_10(

        config,

        {

            "status":
                "READY",

            "signal_qualified":
                True,

            "execution_ready":
                True,

            "trade_plan":
                cash_plan,

            "execution_candidate":
                cash_candidate,
        }
    )

    tests["CASH_INSTRUCTION"] = (

        cash["execution_ready"]

        and cash["cash_boundary_ready"]

        and not cash["demo_boundary_ready"]

        and cash["order_symbol"]
        == "LINKUSDT"

        and cash["execution_environment"]
        == "CASH"
    )

    # --------------------------------------------------------
    # TEST 4: FRACTIONAL QUANTITY PRESERVATION
    # --------------------------------------------------------

    fractional_sizing = {

        **sizing,

        "quantity_exact":
            "6.5",
    }

    fractional_plan = {

        **plan,

        "quantity_exact":
            "6.5",

        "position_sizing":
            fractional_sizing,
    }

    fractional_candidate = {

        **candidate,

        **fractional_plan,

        "trade_plan":
            fractional_plan,
    }

    fractional = (
        fresh_reconstruction_unit_10(

            config,

            {

                "execution_ready":
                    True,

                "trade_plan":
                    fractional_plan,

                "execution_candidate":
                    fractional_candidate,
            }
        )
    )

    tests["FRACTIONAL_QUANTITY"] = (

        fractional["execution_ready"]

        and fractional["quantity_exact"]
        == "6.5"
    )

    # --------------------------------------------------------
    # TEST 5: CONFLICTING EXECUTION IDENTITY
    # --------------------------------------------------------

    conflicting = (
        fresh_reconstruction_unit_10(

            config,

            {

                **upstream,

                "execution_candidate": {

                    **candidate,

                    "order_symbol":
                        "LINKSUSDT",
                }
            }
        )
    )

    tests["CONFLICTING_SYMBOL_REJECTED"] = (

        conflicting["status"] == "ERROR"

        and not conflicting["execution_ready"]
    )

    # --------------------------------------------------------
    # TEST 6: EXISTING POSITION MANAGEMENT
    # --------------------------------------------------------

    management = {

        "management_required":
            True,

        "open_position_count":
            1,
    }

    occupied = (
        fresh_reconstruction_unit_10(

            config,

            {

                "status":
                    "IDLE",

                "execution_ready":
                    False,

                "reason":
                    "EXISTING_POSITION",

                "management_handover":
                    management,
            }
        )
    )

    tests["MANAGEMENT_INDEPENDENCE"] = (

        not occupied["execution_ready"]

        and occupied["management_handover"]
        is management
    )

    # --------------------------------------------------------
    # TEST 7: NO EXCHANGE MUTATION
    # --------------------------------------------------------

    tests["NO_EXCHANGE_WRITE"] = all(

        item["exchange_write"] is False

        and item["order_payload_created"] is False

        for item in (

            idle,

            demo,

            cash,

            fractional,

            conflicting,

            occupied
        )
    )

    return {

        "tests":
            tests,

        "passed":

            sum(

                bool(value)

                for value in tests.values()
            ),

        "total":
            len(tests),

        "all_pass":
            all(tests.values()),

        "network_used":
            False,

        "exchange_write":
            False,
    }


# ============================================================
# END COMPLETE UNIT 10 V4
#
# ORIGINAL EXECUTION INSTRUCTION FUNCTIONALITY.
#
# ORIGINAL 19-FIELD OUTPUT CONTRACT EXTENDED.
#
# DYNAMIC MARKET SYMBOL.
# DYNAMIC ORDER SYMBOL.
# DYNAMIC EXECUTION ENVIRONMENT.
#
# EXACT QUANTITY PRESERVATION.
# ACCEPTED ENTRY MARGIN PRESERVATION.
# SELECTED LEVERAGE PRESERVATION.
#
# NO HARDCODED BTC DEPENDENCY.
# NO DEMO ONLY RESTRICTION.
# NO MANDATORY UNIT VERSION CHECK.
# NO REPEATED CONFIGURATION VERIFICATION.
# NO REPEATED STRATEGY QUALIFICATION.
# NO REPEATED POSITION SIZING.
# NO STARTUP EXECUTION.
# NO ORDER PAYLOAD.
# NO EXCHANGE WRITE.
#
# UNIT 11 STARTS AT ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 11 V4 REPLACEMENT
#
# DYNAMIC WEEX ORDER PAYLOAD CONSTRUCTION
#
# UNIT 10 -> UNIT 11 -> UNIT 12
#
# ORIGINAL SIX-FIELD WEEX PAYLOAD
# ORIGINAL 21-FIELD HANDOVER EXTENDED
#
# DEMO AND CASH ENVIRONMENT SUPPORT
# DYNAMIC MARKET AND ORDER SYMBOL
# EXACT EXECUTION QUANTITY
# UNIQUE CLIENT ORDER ID
#
# ZERO INDENTATION
# ============================================================


UNIT_11_VERSION = "UNIT11_V4_DYNAMIC_PAYLOAD"

UNIT_11_LAST_RESULT = None

UNIT_11_CLIENT_ID_MAX_LENGTH = 36

UNIT_11_PAYLOAD_FIELDS = (
    "symbol",
    "side",
    "positionSide",
    "type",
    "quantity",
    "newClientOrderId",
)


# ============================================================
# 11.1 ESSENTIAL DECIMAL NORMALIZATION
#
# NO QUANTITY RECALCULATION.
# NO MARGIN RECALCULATION.
# NO LEVERAGE RECALCULATION.
# ============================================================

def unit_11_decimal(value, name):

    if value is None or isinstance(value, bool):

        raise ValueError(
            name + " UNAVAILABLE"
        )

    try:

        number = Decimal(str(value))

    except (
        InvalidOperation,
        ValueError,
        TypeError
    ):

        raise ValueError(
            name + " INVALID"
        ) from None

    if not number.is_finite() or number <= 0:

        raise ValueError(
            name + " MUST BE POSITIVE AND FINITE"
        )

    return number


# ============================================================
# 11.2 EXACT QUANTITY REPRESENTATION
#
# NO INTEGER CONVERSION.
# NO FLOAT ROUNDING.
# NO SCIENTIFIC NOTATION.
#
# 13 REMAINS 13.
# 6.5 REMAINS 6.5.
# 0.002 REMAINS 0.002.
# ============================================================

def unit_11_quantity_text(value):

    quantity = unit_11_decimal(
        value,
        "EXECUTION QUANTITY"
    )

    text = format(
        quantity,
        "f"
    )

    if "." in text:

        text = text.rstrip("0").rstrip(".")

    return text


# ============================================================
# 11.3 ORIGINAL DIRECTIONAL ORDER MAPPING
#
# LONG OPEN  = BUY / LONG
# SHORT OPEN = SELL / SHORT
#
# NO STRATEGY RECLASSIFICATION.
# ============================================================

def unit_11_opening_side(direction):

    direction = str(
        direction
    ).strip().upper()

    if direction == "LONG":

        return {
            "side": "BUY",
            "positionSide": "LONG",
        }

    if direction == "SHORT":

        return {
            "side": "SELL",
            "positionSide": "SHORT",
        }

    raise ValueError(
        "INVALID EXECUTION DIRECTION"
    )


# ============================================================
# 11.4 ORIGINAL CLIENT ORDER ID ARCHITECTURE
#
# PRESERVE FR11 PREFIX.
#
# MAXIMUM 36 CHARACTERS.
#
# NO HARDCODED SYMBOL.
# NO DEPENDENCY ON ACCOUNT BALANCE.
#
# UNIT 12 MUST PERSIST THE ID BEFORE
# ACTUAL EXCHANGE SUBMISSION.
# ============================================================

def unit_11_client_order_id(
    direction,
    existing_client_id=None
):

    direction = str(
        direction
    ).strip().upper()

    if direction not in (
        "LONG",
        "SHORT"
    ):

        raise ValueError(
            "INVALID CLIENT ORDER DIRECTION"
        )

    if existing_client_id is not None:

        client_id = str(
            existing_client_id
        ).strip()

    else:

        client_id = (

            "FR11"

            + (
                "L"
                if direction == "LONG"
                else "S"
            )

            + uuid.uuid4().hex[:24]
        )

    if not client_id:

        raise ValueError(
            "CLIENT ORDER ID EMPTY"
        )

    if len(client_id) > (
        UNIT_11_CLIENT_ID_MAX_LENGTH
    ):

        raise ValueError(
            "CLIENT ORDER ID TOO LONG"
        )

    return client_id


# ============================================================
# 11.5 ORIGINAL 21-FIELD OUTPUT CONTRACT
#
# EXTENDED WITH DYNAMIC ENVIRONMENT,
# ACCOUNT IDENTITY AND EXACT QUANTITY.
#
# LEGACY FLAGS ARE DESCRIPTIVE.
# ============================================================

def unit_11_base_result(
    unit_10_result=None
):

    upstream = unit_10_result or {}

    return {

        # ----------------------------------------------------
        # ORIGINAL 21 FIELDS
        # ----------------------------------------------------

        "status":
            "IDLE",

        "active_mode":

            upstream.get(
                "active_mode",
                "NONE"
            ),

        "direction":

            upstream.get(
                "direction",
                "NONE"
            ),

        "signal_qualified":

            upstream.get(
                "signal_qualified",
                False
            ) is True,

        "execution_intent":
            False,

        "trade_plan_ready":
            False,

        "trade_plan":
            None,

        "execution_ready":
            False,

        "execution_candidate":
            None,

        "demo_boundary_ready":
            False,

        "demo_submission_instruction":
            None,

        "payload_ready":
            False,

        "order_payload":
            None,

        "skip_reason":
            "NONE",

        "order_payload_created":
            False,

        "demo_submission_requested":
            False,

        "real_submission_requested":
            False,

        "tp_execution_requested":
            False,

        "sl_execution_requested":
            False,

        "backup_execution_requested":
            False,

        "read_only":
            True,

        # ----------------------------------------------------
        # DYNAMIC EXECUTION EXTENSIONS
        # ----------------------------------------------------

        "unit_11_version":
            UNIT_11_VERSION,

        "execution_environment":

            upstream.get(
                "execution_environment"
            ),

        "account_id":

            upstream.get(
                "account_id"
            ),

        "market_symbol":

            upstream.get(
                "market_symbol"
            ),

        "order_symbol":

            upstream.get(
                "order_symbol"
            ),

        "demo_order_symbol":

            upstream.get(
                "order_symbol"
            ),

        "execution_boundary_ready":
            False,

        "cash_boundary_ready":
            False,

        "execution_instruction":
            None,

        "cash_submission_instruction":
            None,

        "entry_eligible":
            False,

        "entry_type":
            "E0",

        "quantity":
            None,

        "quantity_exact":
            None,

        "client_order_id":
            None,

        "entry_margin_usdt":
            None,

        "entry_margin_source":
            None,

        "selected_leverage":
            None,

        "leverage_source":
            None,

        "position_sizing":
            None,

        "signal_created_at":
            None,

        "signal_expires_at":
            None,

        "backup_policy":
            None,

        "submission_handover":
            None,

        "reason":
            "NONE",

        "trade_authorized":
            False,

        "exchange_write":
            False,

        "management_handover":

            upstream.get(
                "management_handover"
            ),
    }


# ============================================================
# 11.6 NORMAL NON-READY RESULT
#
# IDLE IS NOT A SYSTEM FAILURE.
#
# NO EFFECT ON EXISTING POSITION
# MANAGEMENT.
# ============================================================

def unit_11_nonready(
    result,
    reason,
    status="IDLE"
):

    result.update({

        "status":
            status,

        "reason":
            str(reason),

        "skip_reason":
            str(reason),

        "entry_eligible":
            False,

        "execution_intent":
            False,

        "trade_plan_ready":
            False,

        "execution_ready":
            False,

        "execution_boundary_ready":
            False,

        "demo_boundary_ready":
            False,

        "cash_boundary_ready":
            False,

        "payload_ready":
            False,

        "order_payload_created":
            False,

        "trade_plan":
            None,

        "execution_candidate":
            None,

        "execution_instruction":
            None,

        "demo_submission_instruction":
            None,

        "cash_submission_instruction":
            None,

        "order_payload":
            None,

        "client_order_id":
            None,

        "submission_handover":
            None,
    })

    return result


# ============================================================
# 11.7 UNIVERSAL EXECUTION INSTRUCTION
#
# CONSUME UNIT 10 DYNAMIC INSTRUCTION.
#
# NO DEMO-ONLY REQUIREMENT.
# NO FIXED BTC REQUIREMENT.
# NO SYMBOL SUFFIX VERIFICATION.
# NO MANDATORY VERSION CHECK.
# ============================================================

def unit_11_extract_instruction(
    unit_10_result
):

    instruction = unit_10_result.get(
        "execution_instruction"
    )

    if not isinstance(
        instruction,
        dict
    ):

        raise ValueError(
            "EXECUTION INSTRUCTION UNAVAILABLE"
        )

    plan = instruction.get(
        "trade_plan"
    )

    candidate = instruction.get(
        "execution_candidate"
    )

    sizing = instruction.get(
        "position_sizing"
    )

    if not isinstance(plan, dict):

        raise ValueError(
            "TRADE PLAN UNAVAILABLE"
        )

    if not isinstance(candidate, dict):

        raise ValueError(
            "EXECUTION CANDIDATE UNAVAILABLE"
        )

    if not isinstance(sizing, dict):

        raise ValueError(
            "POSITION SIZING UNAVAILABLE"
        )

    # --------------------------------------------------------
    # EXECUTION IDENTITY
    # --------------------------------------------------------

    market_symbol = str(

        instruction.get(
            "market_symbol",
            ""
        )

    ).strip().upper()

    order_symbol = str(

        instruction.get(
            "order_symbol",
            ""
        )

    ).strip().upper()

    environment = str(

        instruction.get(
            "execution_environment",
            ""
        )

    ).strip().upper()

    account_id = instruction.get(
        "account_id"
    )

    direction = str(

        instruction.get(
            "direction",
            ""
        )

    ).strip().upper()

    active_mode = str(

        instruction.get(
            "active_mode",
            ""
        )

    ).strip().upper()

    if not market_symbol or not order_symbol:

        raise ValueError(
            "EXECUTION SYMBOL UNAVAILABLE"
        )

    if not account_id:

        raise ValueError(
            "ACCOUNT IDENTITY UNAVAILABLE"
        )

    if environment not in (
        "DEMO",
        "CASH"
    ):

        raise ValueError(
            "EXECUTION ENVIRONMENT INVALID"
        )

    if direction not in (
        "LONG",
        "SHORT"
    ):

        raise ValueError(
            "EXECUTION DIRECTION INVALID"
        )

    if not active_mode or active_mode == "NONE":

        raise ValueError(
            "ACTIVE MODE UNAVAILABLE"
        )

    # --------------------------------------------------------
    # EXACT QUANTITY FROM UNIT 10
    #
    # NO QUANTITY RECALCULATION.
    # --------------------------------------------------------

    quantity = unit_11_decimal(

        instruction.get(
            "quantity_exact"
        ),

        "EXECUTION QUANTITY"
    )

    quantity_text = unit_11_quantity_text(
        quantity
    )

    # --------------------------------------------------------
    # PRESERVE ACCEPTED ENTRY MARGIN
    # --------------------------------------------------------

    margin = unit_11_decimal(

        instruction.get(
            "entry_margin_usdt"
        ),

        "ACCEPTED ENTRY MARGIN"
    )

    # --------------------------------------------------------
    # PRESERVE DIRECTIONAL LEVERAGE
    # --------------------------------------------------------

    leverage = unit_11_decimal(

        instruction.get(
            "selected_leverage"
        ),

        "SELECTED LEVERAGE"
    )

    # --------------------------------------------------------
    # ESSENTIAL PAYLOAD PURPOSE
    #
    # THIS CONTROLLER PREPARES E0
    # MARKET OPENING ORDERS.
    #
    # TP / HEDGE / RECOVERY / BACKUP
    # EXECUTION REMAINS INDEPENDENT.
    # --------------------------------------------------------

    entry_type = str(

        instruction.get(
            "entry_type",
            "E0"
        )

    ).upper()

    order_type = str(

        instruction.get(
            "order_type",
            "MARKET"
        )

    ).upper()

    position_action = str(

        instruction.get(
            "position_action",
            "OPEN"
        )

    ).upper()

    if entry_type != "E0":

        raise ValueError(
            "UNIT 11 EXPECTS E0 ENTRY"
        )

    if order_type != "MARKET":

        raise ValueError(
            "UNIT 11 EXPECTS MARKET ORDER"
        )

    if position_action != "OPEN":

        raise ValueError(
            "UNIT 11 EXPECTS OPENING ORDER"
        )

    # --------------------------------------------------------
    # ESSENTIAL IDENTITY CONSISTENCY
    #
    # NO PYTHON OBJECT IDENTITY CHECK.
    #
    # SERIALIZED AND RESTORED HANDOVERS
    # ARE ACCEPTABLE.
    # --------------------------------------------------------

    expected = {

        "market_symbol":
            market_symbol,

        "order_symbol":
            order_symbol,

        "execution_environment":
            environment,

        "account_id":
            account_id,

        "direction":
            direction,

        "active_mode":
            active_mode,
    }

    for source in (

        plan,

        candidate,

        unit_10_result
    ):

        for key, expected_value in expected.items():

            actual = source.get(key)

            if actual is None:

                continue

            if key != "account_id":

                actual = str(
                    actual
                ).strip().upper()

            if actual != expected_value:

                raise ValueError(

                    "CONFLICTING EXECUTION IDENTITY: "

                    + key
                )

    # --------------------------------------------------------
    # EXACT QUANTITY CONSISTENCY
    #
    # NO SECOND SIZING CALCULATOR.
    # --------------------------------------------------------

    for source in (

        plan,

        candidate,

        sizing,

        unit_10_result
    ):

        exact = source.get(
            "quantity_exact"
        )

        if exact is None:

            continue

        if unit_11_decimal(

            exact,

            "HANDOVER QUANTITY"

        ) != quantity:

            raise ValueError(
                "CONFLICTING EXECUTION QUANTITY"
            )

    return {

        "instruction":
            instruction,

        "trade_plan":
            plan,

        "execution_candidate":
            candidate,

        "position_sizing":
            sizing,

        "market_symbol":
            market_symbol,

        "order_symbol":
            order_symbol,

        "execution_environment":
            environment,

        "account_id":
            account_id,

        "direction":
            direction,

        "active_mode":
            active_mode,

        "entry_type":
            entry_type,

        "order_type":
            order_type,

        "position_action":
            position_action,

        "quantity":
            quantity,

        "quantity_exact":
            quantity_text,

        "entry_margin_usdt":

            format(
                margin,
                "f"
            ),

        "selected_leverage":
            leverage,

        "entry_margin_source":

            instruction.get(
                "entry_margin_source"
            ),

        "leverage_source":

            instruction.get(
                "leverage_source"
            ),

        "signal_created_at":

            instruction.get(
                "signal_created_at"
            ),

        "signal_expires_at":

            instruction.get(
                "signal_expires_at"
            ),

        "backup_policy":

            instruction.get(
                "backup_policy"
            ),
    }


# ============================================================
# 11.8 ORIGINAL SIX-FIELD WEEX PAYLOAD
#
# NO EXTRA INTERNAL METADATA SENT
# TO THE EXCHANGE.
#
# NO LEVERAGE FIELD.
# NO ENTRY MARGIN FIELD.
# NO TP OR SL FIELD.
# NO STRATEGY FIELD.
#
# ACTUAL WEEX PAYLOAD ONLY.
# ============================================================

def unit_11_build_order_payload(
    execution,
    existing_client_id=None
):

    mapping = unit_11_opening_side(

        execution["direction"]
    )

    client_id = unit_11_client_order_id(

        execution["direction"],

        existing_client_id
    )

    payload = {

        "symbol":

            execution[
                "order_symbol"
            ],

        "side":

            mapping[
                "side"
            ],

        "positionSide":

            mapping[
                "positionSide"
            ],

        "type":
            "MARKET",

        "quantity":

            execution[
                "quantity_exact"
            ],

        "newClientOrderId":
            client_id,
    }

    return payload


# ============================================================
# 11.9 INTERNAL SUBMISSION HANDOVER
#
# INTERNAL METADATA SEPARATED FROM
# THE ACTUAL SIX-FIELD WEEX PAYLOAD.
#
# UNIT 12 OWNS:
#
# ACCOUNT CONTEXT.
# ENDPOINT SELECTION.
# SIGNED REQUEST.
# PERSISTENT ORDER IDENTITY.
# DUPLICATE ORDER PREVENTION.
# ORDER SUBMISSION.
# ACTUAL FILL ACCOUNTING.
# ACK_UNKNOWN RECONCILIATION.
# ============================================================

def unit_11_submission_handover(
    execution,
    payload
):

    return {

        "account_id":

            execution[
                "account_id"
            ],

        "execution_environment":

            execution[
                "execution_environment"
            ],

        "market_symbol":

            execution[
                "market_symbol"
            ],

        "order_symbol":

            execution[
                "order_symbol"
            ],

        "direction":

            execution[
                "direction"
            ],

        "active_mode":

            execution[
                "active_mode"
            ],

        "entry_type":
            "E0",

        "order_type":
            "MARKET",

        "position_action":
            "OPEN",

        "client_order_id":

            payload[
                "newClientOrderId"
            ],

        "requested_quantity":

            payload[
                "quantity"
            ],

        "quantity_exact":

            payload[
                "quantity"
            ],

        "requested_entry_margin_usdt":

            execution[
                "entry_margin_usdt"
            ],

        "selected_leverage":

            format(

                execution[
                    "selected_leverage"
                ],

                "f"
            ),

        "entry_margin_source":

            execution[
                "entry_margin_source"
            ],

        "leverage_source":

            execution[
                "leverage_source"
            ],

        "signal_created_at":

            execution[
                "signal_created_at"
            ],

        "signal_expires_at":

            execution[
                "signal_expires_at"
            ],

        "position_sizing":

            execution[
                "position_sizing"
            ],

        "backup_policy":

            execution[
                "backup_policy"
            ],

        "order_payload":
            dict(payload),

        "submission_owner":
            "UNIT_12",

        "payload_source":
            UNIT_11_VERSION,

        "submission_attempted":
            False,

        "exchange_order_id":
            None,

        "confirmed_quantity":
            None,

        "average_fill_price":
            None,

        "transaction_status":
            "PAYLOAD_PREPARED",
    }


# ============================================================
# 11.10 COMPLETE UNIT 11 CONTROLLER
#
# NO ACCOUNT BALANCE CHECK.
# NO CONTRACT DIRECTORY CHECK.
# NO STRATEGY REQUALIFICATION.
# NO MARGIN REACCEPTANCE.
# NO QUANTITY RECALCULATION.
# NO LEVERAGE VERIFICATION.
# NO DEMO ONLY RESTRICTION.
#
# NO EXCHANGE WRITE.
# ============================================================

def fresh_reconstruction_unit_11(
    config,
    unit_10_result,
    existing_client_id=None
):

    if not isinstance(
        unit_10_result,
        dict
    ):

        return unit_11_nonready(

            unit_11_base_result(),

            "UNIT_10_RESULT_UNAVAILABLE",

            status="ERROR"
        )

    result = unit_11_base_result(
        unit_10_result
    )

    # --------------------------------------------------------
    # ORDINARY IDLE CONDITION
    #
    # NO NEW ENTRY IS NOT A FAILURE.
    # --------------------------------------------------------

    if unit_10_result.get(
        "execution_ready"
    ) is not True:

        reason = (

            unit_10_result.get("reason")

            or unit_10_result.get(
                "skip_reason"
            )

            or "NO_EXECUTION_INSTRUCTION"
        )

        status = str(

            unit_10_result.get(
                "status",
                "IDLE"
            )

        ).upper()

        if status not in (

            "IDLE",

            "BLOCKED",

            "ERROR"
        ):

            status = "IDLE"

        return unit_11_nonready(

            result,

            reason,

            status=status
        )

    # --------------------------------------------------------
    # EXTRACT EXECUTION INSTRUCTION
    # --------------------------------------------------------

    try:

        execution = (
            unit_11_extract_instruction(
                unit_10_result
            )
        )

        # ----------------------------------------------------
        # CONSTRUCT ACTUAL SIX-FIELD PAYLOAD
        # ----------------------------------------------------

        payload = (
            unit_11_build_order_payload(

                execution,

                existing_client_id
            )
        )

        # ----------------------------------------------------
        # PREPARE INTERNAL UNIT 12 HANDOVER
        # ----------------------------------------------------

        submission = (
            unit_11_submission_handover(

                execution,

                payload
            )
        )

    except (
        ValueError,
        TypeError,
        KeyError,
        AttributeError,
        InvalidOperation,
        OverflowError
    ) as exc:

        return unit_11_nonready(

            result,

            "PAYLOAD_CONSTRUCTION_ERROR: "

            + str(exc),

            status="ERROR"
        )

    # --------------------------------------------------------
    # DYNAMIC ENVIRONMENT
    # --------------------------------------------------------

    environment = execution[
        "execution_environment"
    ]

    demo_ready = environment == "DEMO"

    cash_ready = environment == "CASH"

    instruction = execution[
        "instruction"
    ]

    # --------------------------------------------------------
    # COMPLETE UNIT 12 HANDOVER
    #
    # NO EXCHANGE SUBMISSION HERE.
    # --------------------------------------------------------

    result.update({

        "status":
            "READY",

        "reason":
            "ORDER_PAYLOAD_READY",

        "skip_reason":
            "NONE",

        "active_mode":

            execution[
                "active_mode"
            ],

        "direction":

            execution[
                "direction"
            ],

        "market_symbol":

            execution[
                "market_symbol"
            ],

        "order_symbol":

            execution[
                "order_symbol"
            ],

        "demo_order_symbol":

            execution[
                "order_symbol"
            ],

        "execution_environment":
            environment,

        "account_id":

            execution[
                "account_id"
            ],

        "signal_qualified":

            unit_10_result.get(
                "signal_qualified",
                False
            ),

        "entry_eligible":
            True,

        "execution_intent":
            True,

        "trade_plan_ready":
            True,

        "trade_plan":

            execution[
                "trade_plan"
            ],

        "execution_ready":
            True,

        "execution_candidate":

            execution[
                "execution_candidate"
            ],

        "execution_boundary_ready":
            True,

        "execution_instruction":
            instruction,

        "demo_boundary_ready":
            demo_ready,

        "cash_boundary_ready":
            cash_ready,

        "demo_submission_instruction":

            instruction

            if demo_ready

            else None,

        "cash_submission_instruction":

            instruction

            if cash_ready

            else None,

        "payload_ready":
            True,

        "order_payload":
            payload,

        "order_payload_created":
            True,

        "entry_type":
            "E0",

        "quantity":

            float(
                execution["quantity"]
            ),

        "quantity_exact":

            execution[
                "quantity_exact"
            ],

        "client_order_id":

            payload[
                "newClientOrderId"
            ],

        "entry_margin_usdt":

            execution[
                "entry_margin_usdt"
            ],

        "entry_margin_source":

            execution[
                "entry_margin_source"
            ],

        "selected_leverage":

            float(

                execution[
                    "selected_leverage"
                ]
            ),

        "leverage_source":

            execution[
                "leverage_source"
            ],

        "position_sizing":

            execution[
                "position_sizing"
            ],

        "signal_created_at":

            execution[
                "signal_created_at"
            ],

        "signal_expires_at":

            execution[
                "signal_expires_at"
            ],

        "backup_policy":

            execution[
                "backup_policy"
            ],

        "submission_handover":
            submission,

        "demo_submission_requested":
            False,

        "real_submission_requested":
            False,

        "tp_execution_requested":
            False,

        "sl_execution_requested":
            False,

        "backup_execution_requested":
            False,

        "trade_authorized":
            False,

        "exchange_write":
            False,

        "read_only":
            True,
    })

    return result


# ============================================================
# 11.11 OPTIONAL UNIT 11 REPORT
#
# NO TELEGRAM MESSAGE.
# NO API CONNECTION.
# NO SQLITE MUTATION.
# NO EXCHANGE SUBMISSION.
# ============================================================

def unit_11_report(result):

    log("=" * 72)

    log(
        "UNIT 11 V4 DYNAMIC WEEX PAYLOAD"
    )

    fields = (

        (
            "MARKET SYMBOL",
            "market_symbol"
        ),

        (
            "ORDER SYMBOL",
            "order_symbol"
        ),

        (
            "EXECUTION ENVIRONMENT",
            "execution_environment"
        ),

        (
            "ACTIVE MODE",
            "active_mode"
        ),

        (
            "DIRECTION",
            "direction"
        ),

        (
            "ENTRY MARGIN PRESERVED",
            "entry_margin_usdt"
        ),

        (
            "LEVERAGE PRESERVED",
            "selected_leverage"
        ),

        (
            "EXACT QUANTITY",
            "quantity_exact"
        ),

        (
            "CLIENT ORDER ID",
            "client_order_id"
        ),

        (
            "PAYLOAD READY",
            "payload_ready"
        ),

        (
            "ORDER PAYLOAD CREATED",
            "order_payload_created"
        ),

        (
            "STATUS",
            "status"
        ),

        (
            "REASON",
            "reason"
        ),
    )

    for label, key in fields:

        log(

            "UNIT 11 "

            + label

            + " = "

            + str(
                result.get(key)
            )
        )

    payload = result.get(
        "order_payload"
    )

    if isinstance(payload, dict):

        log(

            "UNIT 11 ORDER PAYLOAD = "

            + json.dumps(

                payload,

                separators=(",", ":")
            )
        )

    log(
        "UNIT 11 QUANTITY RECALCULATED = FALSE"
    )

    log(
        "UNIT 11 DEMO SUBMISSION REQUESTED = FALSE"
    )

    log(
        "UNIT 11 REAL SUBMISSION REQUESTED = FALSE"
    )

    log(
        "UNIT 11 EXCHANGE WRITE = FALSE"
    )

    log("=" * 72)


# ============================================================
# 11.12 CONTINUOUS SCAN ADAPTER
#
# ORIGINAL CALLABLE NAME PRESERVED.
#
# NO EXACT OUTPUT KEY COUNT REQUIREMENT.
# NO PYTHON OBJECT IDENTITY REQUIREMENT.
# NO STALE UPSTREAM GLOBAL DEPENDENCY.
# NO INDEPENDENT TRADING LOOP.
# ============================================================

def fresh_unit_11_hybrid_adapter(
    execution_config,
    unit_10_result,
    report=False,
    existing_client_id=None
):

    global UNIT_11_LAST_RESULT

    result = fresh_reconstruction_unit_11(

        config=execution_config,

        unit_10_result=unit_10_result,

        existing_client_id=existing_client_id
    )

    UNIT_11_LAST_RESULT = result

    if report:

        unit_11_report(result)

    return result


# ============================================================
# 11.13 INDEPENDENT UNIT 12 ACCESSOR
#
# NO NEW CLIENT ORDER ID GENERATION.
# NO PAYLOAD RECONSTRUCTION.
# NO ADDITIONAL QUALIFICATION.
# NO EXCHANGE REQUEST.
# ============================================================

def unit_11_execution_handover(
    result
):

    return {

        "payload_ready":

            result.get(
                "payload_ready",
                False
            ),

        "order_payload":

            result.get(
                "order_payload"
            ),

        "submission_handover":

            result.get(
                "submission_handover"
            ),

        "client_order_id":

            result.get(
                "client_order_id"
            ),

        "execution_environment":

            result.get(
                "execution_environment"
            ),

        "account_id":

            result.get(
                "account_id"
            ),

        "reason":

            result.get(
                "reason"
            ),
    }


# ============================================================
# 11.14 OPTIONAL LOCAL FUNCTIONAL TEST
#
# NO NETWORK REQUEST.
# NO SQLITE MUTATION.
# NO RENDER MODIFICATION.
# NO ACTUAL ORDER SUBMISSION.
#
# NOT A STARTUP REQUIREMENT.
# ============================================================

def unit_11_local_test():

    tests = {}

    config = {}

    # --------------------------------------------------------
    # TEST DATA GENERATOR
    #
    # TEST SYMBOLS ONLY.
    # NOT PRODUCTION DEFAULT SYMBOLS.
    # --------------------------------------------------------

    def test_input(
        direction="LONG",
        market_symbol="NEARUSDT",
        order_symbol="NEARSUSDT",
        environment="DEMO",
        quantity="12"
    ):

        account_id = (

            "LOCAL_TEST_"

            + environment
        )

        sizing = {

            "quantity_exact":
                quantity,

            "margin_allocation":
                8,

            "leverage_target":
                5,
        }

        plan = {

            "market_symbol":
                market_symbol,

            "order_symbol":
                order_symbol,

            "execution_environment":
                environment,

            "account_id":
                account_id,

            "direction":
                direction,

            "active_mode":
                "STRUCTURE",

            "quantity_exact":
                quantity,

            "position_sizing":
                sizing,
        }

        candidate = {

            **plan,

            "trade_plan":
                plan,

            "entry_margin_usdt":
                "8",

            "selected_leverage":
                5,
        }

        instruction = {

            **plan,

            "exchange":
                "WEEX",

            "api_version":
                "V3",

            "entry_type":
                "E0",

            "order_type":
                "MARKET",

            "position_action":
                "OPEN",

            "entry_margin_usdt":
                "8",

            "selected_leverage":
                5,

            "entry_margin_source":
                "UNIT_8_ACCEPTED_CONFIGURATION",

            "leverage_source":
                "RENDER_CONFIGURATION",

            "trade_plan":
                plan,

            "execution_candidate":
                candidate,

            "position_sizing":
                sizing,
        }

        return {

            "status":
                "READY",

            "signal_qualified":
                True,

            "execution_ready":
                True,

            "execution_instruction":
                instruction,
        }

    # --------------------------------------------------------
    # TEST 1: ORDINARY IDLE
    # --------------------------------------------------------

    idle = fresh_reconstruction_unit_11(

        config,

        {

            "status":
                "IDLE",

            "execution_ready":
                False,

            "reason":
                "NO_ENTRY_CANDIDATE",
        }
    )

    tests["NORMAL_IDLE"] = (

        idle["status"] == "IDLE"

        and not idle["payload_ready"]

        and idle["order_payload"] is None
    )

    # --------------------------------------------------------
    # TEST 2: LONG MARKET OPEN
    # --------------------------------------------------------

    long_result = (
        fresh_reconstruction_unit_11(

            config,

            test_input(
                direction="LONG"
            )
        )
    )

    long_payload = (
        long_result.get("order_payload")
        or {}
    )

    tests["LONG_OPEN_MAPPING"] = (

        long_result["payload_ready"]

        and long_payload.get("side")
        == "BUY"

        and long_payload.get("positionSide")
        == "LONG"
    )

    # --------------------------------------------------------
    # TEST 3: SHORT MARKET OPEN
    # --------------------------------------------------------

    short_result = (
        fresh_reconstruction_unit_11(

            config,

            test_input(
                direction="SHORT"
            )
        )
    )

    short_payload = (
        short_result.get("order_payload")
        or {}
    )

    tests["SHORT_OPEN_MAPPING"] = (

        short_result["payload_ready"]

        and short_payload.get("side")
        == "SELL"

        and short_payload.get("positionSide")
        == "SHORT"
    )

    # --------------------------------------------------------
    # TEST 4: ORIGINAL SIX-FIELD PAYLOAD
    # --------------------------------------------------------

    tests["ORIGINAL_SIX_FIELDS"] = (

        set(long_payload)

        == set(
            UNIT_11_PAYLOAD_FIELDS
        )

        and len(long_payload) == 6
    )

    # --------------------------------------------------------
    # TEST 5: DYNAMIC DEMO SYMBOL
    # --------------------------------------------------------

    tests["DYNAMIC_DEMO_SYMBOL"] = (

        long_payload.get("symbol")

        == "NEARSUSDT"
    )

    # --------------------------------------------------------
    # TEST 6: CASH PAYLOAD CONSTRUCTION
    #
    # LOCAL TEST ONLY.
    # NO CASH API REQUEST.
    # --------------------------------------------------------

    cash_result = (
        fresh_reconstruction_unit_11(

            config,

            test_input(

                direction="SHORT",

                market_symbol="LINKUSDT",

                order_symbol="LINKUSDT",

                environment="CASH"
            )
        )
    )

    cash_payload = (
        cash_result.get("order_payload")
        or {}
    )

    tests["DYNAMIC_CASH_PAYLOAD"] = (

        cash_result["payload_ready"]

        and cash_result["cash_boundary_ready"]

        and not cash_result["demo_boundary_ready"]

        and cash_payload.get("symbol")
        == "LINKUSDT"
    )

    # --------------------------------------------------------
    # TEST 7: FRACTIONAL QUANTITY
    # --------------------------------------------------------

    fractional = (
        fresh_reconstruction_unit_11(

            config,

            test_input(
                quantity="6.5"
            )
        )
    )

    tests["FRACTIONAL_QUANTITY_PRESERVED"] = (

        fractional["payload_ready"]

        and fractional["order_payload"]["quantity"]
        == "6.5"
    )

    # --------------------------------------------------------
    # TEST 8: SMALL DECIMAL QUANTITY
    # --------------------------------------------------------

    small = (
        fresh_reconstruction_unit_11(

            config,

            test_input(
                quantity="0.002"
            )
        )
    )

    tests["SMALL_DECIMAL_QUANTITY"] = (

        small["payload_ready"]

        and small["order_payload"]["quantity"]
        == "0.002"
    )

    # --------------------------------------------------------
    # TEST 9: CLIENT ORDER ID LENGTH
    # --------------------------------------------------------

    client_id = long_payload.get(
        "newClientOrderId",
        ""
    )

    tests["CLIENT_ID_LENGTH"] = (

        0 < len(client_id) <= 36
    )

    # --------------------------------------------------------
    # TEST 10: UNIQUE CLIENT ORDER IDS
    # --------------------------------------------------------

    tests["UNIQUE_CLIENT_IDS"] = (

        long_payload.get(
            "newClientOrderId"
        )

        != short_payload.get(
            "newClientOrderId"
        )
    )

    # --------------------------------------------------------
    # TEST 11: EXISTING CLIENT ID PRESERVATION
    #
    # NO NEW ID WHEN RESTORING AN
    # EXISTING EXECUTION INSTRUCTION.
    # --------------------------------------------------------

    restored = (
        fresh_reconstruction_unit_11(

            config,

            test_input(
                direction="LONG"
            ),

            existing_client_id=client_id
        )
    )

    tests["EXISTING_CLIENT_ID_PRESERVED"] = (

        restored["payload_ready"]

        and restored["client_order_id"]
        == client_id
    )

    # --------------------------------------------------------
    # TEST 12: ZERO QUANTITY
    # --------------------------------------------------------

    invalid = (
        fresh_reconstruction_unit_11(

            config,

            test_input(
                quantity="0"
            )
        )
    )

    tests["ZERO_QUANTITY_REJECTED"] = (

        invalid["status"] == "ERROR"

        and not invalid["payload_ready"]
    )

    # --------------------------------------------------------
    # TEST 13: CONFLICTING SYMBOL
    # --------------------------------------------------------

    conflicting_input = test_input()

    conflicting_input[
        "execution_instruction"
    ][
        "order_symbol"
    ] = "LINKSUSDT"

    conflicting = (
        fresh_reconstruction_unit_11(

            config,

            conflicting_input
        )
    )

    tests["CONFLICTING_SYMBOL_REJECTED"] = (

        conflicting["status"] == "ERROR"

        and not conflicting["payload_ready"]
    )

    # --------------------------------------------------------
    # TEST 14: MANAGEMENT INDEPENDENCE
    # --------------------------------------------------------

    management = {

        "management_required":
            True,

        "open_position_count":
            1,
    }

    occupied = (
        fresh_reconstruction_unit_11(

            config,

            {

                "status":
                    "IDLE",

                "execution_ready":
                    False,

                "reason":
                    "EXISTING_POSITION",

                "management_handover":
                    management,
            }
        )
    )

    tests["MANAGEMENT_INDEPENDENCE"] = (

        not occupied["payload_ready"]

        and occupied["management_handover"]
        is management
    )

    # --------------------------------------------------------
    # TEST 15: UNIT 12 INTERNAL HANDOVER
    # --------------------------------------------------------

    submission = long_result.get(
        "submission_handover"
    ) or {}

    tests["SUBMISSION_HANDOVER"] = (

        submission.get(
            "client_order_id"
        ) == client_id

        and submission.get(
            "requested_quantity"
        ) == "12"

        and submission.get(
            "submission_attempted"
        ) is False

        and submission.get(
            "transaction_status"
        ) == "PAYLOAD_PREPARED"
    )

    # --------------------------------------------------------
    # TEST 16: NO EXCHANGE WRITE
    # --------------------------------------------------------

    tests["NO_EXCHANGE_WRITE"] = all(

        item["exchange_write"] is False

        and item["demo_submission_requested"]
        is False

        and item["real_submission_requested"]
        is False

        for item in (

            idle,

            long_result,

            short_result,

            cash_result,

            fractional,

            small,

            restored,

            invalid,

            conflicting,

            occupied
        )
    )

    return {

        "tests":
            tests,

        "passed":

            sum(

                bool(value)

                for value in tests.values()
            ),

        "total":
            len(tests),

        "all_pass":
            all(tests.values()),

        "network_used":
            False,

        "exchange_write":
            False,
    }


# ============================================================
# END COMPLETE UNIT 11 V4
#
# ORIGINAL SIX-FIELD WEEX PAYLOAD.
# ORIGINAL 21-FIELD HANDOVER EXTENDED.
#
# DYNAMIC MARKET SYMBOL.
# DYNAMIC ORDER SYMBOL.
# DYNAMIC DEMO / CASH ENVIRONMENT.
#
# EXACT EXECUTION QUANTITY.
# ORIGINAL DIRECTIONAL ORDER MAPPING.
# UNIQUE CLIENT ORDER ID.
# EXISTING CLIENT ORDER ID PRESERVATION.
#
# INDEPENDENT UNIT 12 SUBMISSION HANDOVER.
#
# NO HARDCODED BTC DEPENDENCY.
# NO DEMO ONLY RESTRICTION.
# NO MANDATORY VERSION CHECK.
# NO REPEATED STRATEGY QUALIFICATION.
# NO REPEATED QUANTITY SIZING.
# NO REPEATED MARGIN VERIFICATION.
# NO REPEATED LEVERAGE VERIFICATION.
# NO MANDATORY STARTUP VALIDATION.
# NO EXCHANGE WRITE.
#
# UNIT 12 STARTS AT ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 12 V6 REPLACEMENT
#
# DYNAMIC WEEX ENTRY EXECUTION
# PERSISTENT TRANSACTION ACCOUNTING
# ACK_UNKNOWN RECONCILIATION
# ACTUAL E0 FILL HANDOVER
#
# UNIT 11 -> UNIT 12 -> UNIT 13 / UNIT 14
#
# ZERO INDENTATION
# ============================================================

UNIT_12_VERSION = "UNIT12_V6"

UNIT_12_DB_PATH = (
    "/var/data/unit12_execution_v6.sqlite3"
)

UNIT_12_BASE_URL = (
    "https://api-contract.weex.com"
)

UNIT_12_ENDPOINTS = {

    "DEMO": {

        "order":
            "/capi/v3/sim/order",

        "history":
            "/capi/v3/sim/order/history",

        "positions":
            "/capi/v3/sim/position/allPosition",
    },

    "CASH": {

        "order":
            "/capi/v3/order",

        "history":
            "/capi/v3/order/history",

        "positions":
            "/capi/v3/position/allPosition",
    },
}

UNIT_12_LOCK = threading.RLock()

UNIT_12_LAST_RESULT = None

UNIT_12_PENDING_STATES = (

    "SUBMITTING",

    "ACK_UNKNOWN",

    "ACKNOWLEDGED",

    "PARTIALLY_FILLED",
)

UNIT_12_TERMINAL_STATES = (

    "FILLED",

    "REJECTED",

    "CANCELED",

    "EXPIRED",
)


# ============================================================
# 12.1 DECIMAL ACCOUNTING
# ============================================================

def unit_12_decimal(
    value,
    name="NUMBER",
    allow_zero=False
):

    if value is None or isinstance(value, bool):

        raise ValueError(
            name + " UNAVAILABLE"
        )

    number = Decimal(str(value))

    if not number.is_finite():

        raise ValueError(
            name + " NOT FINITE"
        )

    if number < 0:

        raise ValueError(
            name + " NEGATIVE"
        )

    if not allow_zero and number == 0:

        raise ValueError(
            name + " ZERO"
        )

    return number


def unit_12_exact(value):

    return format(
        Decimal(str(value)),
        "f"
    )


def unit_12_json_default(value):

    if isinstance(value, Decimal):

        return unit_12_exact(value)

    raise TypeError(
        "UNSUPPORTED JSON VALUE"
    )


def unit_12_json(value):

    return json.dumps(

        value,

        separators=(",", ":"),

        ensure_ascii=False,

        default=unit_12_json_default
    )


def unit_12_now():

    return time.time()


# ============================================================
# 12.2 INDEPENDENT SQLITE TRANSACTION DATABASE
#
# NO DELETION OF EXISTING TRANSACTION HISTORY.
#
# PERSIST CLIENT ID BEFORE POST.
# PERSIST ACTUAL EXECUTED QUANTITY.
# PERSIST ACTUAL AVERAGE FILL PRICE.
# ============================================================

def unit_12_db():

    Path(
        UNIT_12_DB_PATH
    ).parent.mkdir(

        parents=True,

        exist_ok=True
    )

    db = sqlite3.connect(

        UNIT_12_DB_PATH,

        timeout=30
    )

    db.row_factory = sqlite3.Row

    db.execute(
        "PRAGMA journal_mode=WAL"
    )

    db.execute(
        "PRAGMA busy_timeout=30000"
    )

    db.execute(
        "PRAGMA synchronous=FULL"
    )

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS
        unit12_transactions (

            transaction_id TEXT PRIMARY KEY,

            account_id TEXT NOT NULL,

            execution_environment TEXT NOT NULL,

            market_symbol TEXT NOT NULL,

            order_symbol TEXT NOT NULL,

            direction TEXT NOT NULL,

            active_mode TEXT NOT NULL,

            entry_type TEXT NOT NULL,

            client_order_id TEXT NOT NULL,

            signal_key TEXT NOT NULL,

            exchange_order_id TEXT,

            requested_quantity TEXT NOT NULL,

            requested_margin TEXT,

            selected_leverage TEXT,

            confirmed_quantity TEXT NOT NULL
                DEFAULT '0',

            average_fill_price TEXT,

            status TEXT NOT NULL,

            request_payload TEXT NOT NULL,

            submission_handover TEXT NOT NULL,

            exchange_response TEXT,

            last_error TEXT,

            created_at REAL NOT NULL,

            updated_at REAL NOT NULL,

            submitted_at REAL,

            confirmed_at REAL,

            UNIQUE (
                account_id,
                client_order_id
            ),

            UNIQUE (
                account_id,
                signal_key
            )
        )
        """
    )

    db.execute(
        """
        CREATE INDEX IF NOT EXISTS
        unit12_pending_index

        ON unit12_transactions (
            account_id,
            status
        )
        """
    )

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS
        unit12_transaction_events (

            event_id INTEGER PRIMARY KEY
                AUTOINCREMENT,

            transaction_id TEXT NOT NULL,

            event_type TEXT NOT NULL,

            event_data TEXT,

            created_at REAL NOT NULL
        )
        """
    )

    db.commit()

    return db


# ============================================================
# 12.3 PERSISTENT TRANSACTION ACCESS
# ============================================================

def unit_12_transaction(transaction_id):

    db = unit_12_db()

    try:

        row = db.execute(
            """
            SELECT *

            FROM unit12_transactions

            WHERE transaction_id = ?
            """,

            (transaction_id,)
        ).fetchone()

        return dict(row) if row else None

    finally:

        db.close()


def unit_12_pending_transactions(
    account_id
):

    db = unit_12_db()

    try:

        rows = db.execute(
            """
            SELECT *

            FROM unit12_transactions

            WHERE account_id = ?

            AND status IN (

                'SUBMITTING',

                'ACK_UNKNOWN',

                'ACKNOWLEDGED',

                'PARTIALLY_FILLED'
            )

            ORDER BY created_at
            """,

            (account_id,)
        ).fetchall()

        return [
            dict(row)
            for row in rows
        ]

    finally:

        db.close()


def unit_12_pending_entry_count(
    account_id
):

    return len(

        unit_12_pending_transactions(
            account_id
        )
    )


# ============================================================
# 12.4 TRANSACTION EVENT ACCOUNTING
# ============================================================

def unit_12_event(
    db,
    transaction_id,
    event_type,
    event_data=None
):

    db.execute(
        """
        INSERT INTO unit12_transaction_events (

            transaction_id,

            event_type,

            event_data,

            created_at
        )

        VALUES (?, ?, ?, ?)
        """,

        (

            transaction_id,

            event_type,

            unit_12_json(event_data),

            unit_12_now()
        )
    )


# ============================================================
# 12.5 TRANSACTION STATE UPDATE
#
# CONFIRMED QUANTITY MUST NEVER
# DECREASE BECAUSE OF STALE HISTORY.
#
# TERMINAL STATES ARE NOT RESET
# TO PENDING STATES.
# ============================================================

def unit_12_update_transaction(
    transaction_id,
    status=None,
    exchange_order_id=None,
    confirmed_quantity=None,
    average_fill_price=None,
    exchange_response=None,
    last_error=None
):

    db = unit_12_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        row = db.execute(
            """
            SELECT *

            FROM unit12_transactions

            WHERE transaction_id = ?
            """,

            (transaction_id,)
        ).fetchone()

        if row is None:

            raise RuntimeError(
                "UNIT 12 TRANSACTION NOT FOUND"
            )

        old = dict(row)

        old_quantity = unit_12_decimal(

            old["confirmed_quantity"],

            allow_zero=True
        )

        new_quantity = old_quantity

        new_price = old[
            "average_fill_price"
        ]

        if confirmed_quantity is not None:

            received_quantity = (
                unit_12_decimal(

                    confirmed_quantity,

                    allow_zero=True
                )
            )

            if received_quantity >= old_quantity:

                new_quantity = received_quantity

                if average_fill_price is not None:

                    new_price = unit_12_exact(

                        unit_12_decimal(
                            average_fill_price
                        )
                    )

                elif received_quantity > old_quantity:

                    # Previous average cannot describe
                    # a larger cumulative fill.

                    new_price = None

        new_status = status or old["status"]

        if old["status"] in (
            UNIT_12_TERMINAL_STATES
        ):

            new_status = old["status"]

        order_id = (

            str(exchange_order_id)

            if exchange_order_id is not None

            else old["exchange_order_id"]
        )

        if (

            old["exchange_order_id"]

            and order_id

            and old["exchange_order_id"]
            != order_id
        ):

            raise RuntimeError(
                "CONFLICTING EXCHANGE ORDER ID"
            )

        response_text = (

            unit_12_json(exchange_response)

            if exchange_response is not None

            else old["exchange_response"]
        )

        confirmed_at = old["confirmed_at"]

        if new_quantity > 0 and new_price:

            confirmed_at = (
                confirmed_at
                or unit_12_now()
            )

        db.execute(
            """
            UPDATE unit12_transactions

            SET

                status = ?,

                exchange_order_id = ?,

                confirmed_quantity = ?,

                average_fill_price = ?,

                exchange_response = ?,

                last_error = ?,

                updated_at = ?,

                confirmed_at = ?

            WHERE transaction_id = ?
            """,

            (

                new_status,

                order_id,

                unit_12_exact(new_quantity),

                new_price,

                response_text,

                last_error,

                unit_12_now(),

                confirmed_at,

                transaction_id
            )
        )

        changed = (

            new_status != old["status"]

            or new_quantity != old_quantity

            or new_price != old[
                "average_fill_price"
            ]

            or order_id != old[
                "exchange_order_id"
            ]
        )

        if changed:

            unit_12_event(

                db,

                transaction_id,

                new_status,

                {

                    "confirmed_quantity":

                        unit_12_exact(
                            new_quantity
                        ),

                    "average_fill_price":
                        new_price,

                    "exchange_order_id":
                        order_id,
                }
            )

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()

    return unit_12_transaction(
        transaction_id
    )


# ============================================================
# 12.6 DYNAMIC ACCOUNT CONTEXT
#
# UNIT 8 OWNS CREDENTIAL SELECTION.
#
# NO DUPLICATE CREDENTIAL SELECTOR.
# NO LEVERAGE MUTATION.
# ============================================================

def unit_12_account_context(config):

    context = unit_8_account_context(
        config
    )

    environment = context[
        "execution_environment"
    ]

    if environment not in UNIT_12_ENDPOINTS:

        raise ValueError(
            "INVALID EXECUTION ENVIRONMENT"
        )

    return context


def unit_12_endpoint(
    context,
    endpoint_type
):

    environment = context[
        "execution_environment"
    ]

    return UNIT_12_ENDPOINTS[
        environment
    ][endpoint_type]


# ============================================================
# 12.7 ORIGINAL WEEX SIGNED API COMMUNICATION
#
# TIMESTAMP + METHOD + REQUEST PATH + BODY
#
# HMAC SHA256
# BASE64 SIGNATURE
#
# NO AUTOMATIC POST RETRY.
# ============================================================

def unit_12_signed_request(
    context,
    method,
    path,
    params=None,
    body=None
):

    method = str(method).upper()

    query = ""

    if params:

        query = urllib.parse.urlencode(
            params
        )

    request_path = path

    if query:

        request_path += "?" + query

    body_text = (

        unit_12_json(body)

        if body is not None

        else ""
    )

    timestamp = str(

        int(
            time.time() * 1000
        )
    )

    message = (

        timestamp

        + method

        + request_path

        + body_text
    )

    signature = base64.b64encode(

        hmac.new(

            context[
                "api_secret"
            ].encode("utf-8"),

            message.encode("utf-8"),

            hashlib.sha256

        ).digest()

    ).decode("utf-8")

    request = urllib.request.Request(

        UNIT_12_BASE_URL
        + request_path,

        data=(

            body_text.encode("utf-8")

            if body is not None

            else None
        ),

        method=method,

        headers={

            "ACCESS-KEY":

                context["api_key"],

            "ACCESS-SIGN":
                signature,

            "ACCESS-TIMESTAMP":
                timestamp,

            "ACCESS-PASSPHRASE":

                context["api_passphrase"],

            "Content-Type":
                "application/json",

            "Accept":
                "application/json",
        }
    )

    try:

        with urllib.request.urlopen(

            request,

            timeout=15

        ) as response:

            http_status = response.getcode()

            raw = response.read().decode(

                "utf-8",

                errors="replace"
            )

    except urllib.error.HTTPError as exc:

        http_status = exc.code

        raw = exc.read().decode(

            "utf-8",

            errors="replace"
        )

    # Network errors propagate to the caller.
    # A POST timeout is not a confirmed rejection.

    try:

        response_data = json.loads(raw)

    except ValueError:

        response_data = {

            "invalid_json": True
        }

    return {

        "http_status":
            http_status,

        "response":
            response_data,
    }


# ============================================================
# 12.8 BOT_MODE CONTROL
#
# APPLIES ONLY TO NEW AUTOMATED E0.
#
# DOES NOT CONTROL RECONCILIATION.
# DOES NOT CONTROL TP.
# DOES NOT CONTROL HEDGE.
# DOES NOT CONTROL RECOVERY.
# DOES NOT CONTROL BACKUPS.
# ============================================================

def unit_12_bot_mode(config):

    controls = config.get(
        "controls", {}
    )

    mode = os.getenv(
        "BOT_MODE"
    )

    if mode is None:

        mode = controls.get(

            "BOT_MODE",

            config.get(
                "bot_mode",
                "RUN"
            )
        )

    return str(mode).strip().upper()


# ============================================================
# 12.9 ESSENTIAL SUBMISSION HANDOVER
#
# NO SECOND POSITION SIZING.
# NO SECOND MARGIN ACCEPTANCE.
# NO STRATEGY REQUALIFICATION.
# ============================================================

def unit_12_extract_submission(
    unit_11_result,
    context
):

    handover = unit_11_result.get(
        "submission_handover"
    )

    payload = unit_11_result.get(
        "order_payload"
    )

    if not isinstance(handover, dict):

        raise ValueError(
            "SUBMISSION HANDOVER MISSING"
        )

    if not isinstance(payload, dict):

        raise ValueError(
            "ORDER PAYLOAD MISSING"
        )

    if handover.get(
        "order_payload"
    ) != payload:

        raise ValueError(
            "CONFLICTING ORDER PAYLOAD"
        )

    required = {

        "symbol",

        "side",

        "positionSide",

        "type",

        "quantity",

        "newClientOrderId",
    }

    if set(payload) != required:

        raise ValueError(
            "INVALID WEEX PAYLOAD FIELDS"
        )

    if handover.get(
        "account_id"
    ) != context["account_id"]:

        raise ValueError(
            "EXECUTION ACCOUNT CHANGED"
        )

    if handover.get(
        "execution_environment"
    ) != context[
        "execution_environment"
    ]:

        raise ValueError(
            "EXECUTION ENVIRONMENT CHANGED"
        )

    if payload["symbol"] != handover.get(
        "order_symbol"
    ):

        raise ValueError(
            "ORDER SYMBOL CONFLICT"
        )

    direction = handover.get(
        "direction"
    )

    mapping = {

        "LONG": ("BUY", "LONG"),

        "SHORT": ("SELL", "SHORT"),
    }

    if direction not in mapping:

        raise ValueError(
            "INVALID ENTRY DIRECTION"
        )

    if (

        payload["side"],

        payload["positionSide"]

    ) != mapping[direction]:

        raise ValueError(
            "ENTRY SIDE CONFLICT"
        )

    if payload["type"] != "MARKET":

        raise ValueError(
            "INVALID ENTRY ORDER TYPE"
        )

    quantity = unit_12_decimal(

        payload["quantity"],

        "REQUESTED QUANTITY"
    )

    if quantity != unit_12_decimal(

        handover.get(
            "requested_quantity"
        ),

        "HANDOVER QUANTITY"
    ):

        raise ValueError(
            "ENTRY QUANTITY CONFLICT"
        )

    client_id = str(

        payload["newClientOrderId"]
    )

    if not client_id or len(client_id) > 36:

        raise ValueError(
            "INVALID CLIENT ORDER ID"
        )

    if client_id != handover.get(
        "client_order_id"
    ):

        raise ValueError(
            "CLIENT ORDER ID CONFLICT"
        )

    return {

        "handover":
            handover,

        "payload":
            dict(payload),

        "quantity":
            quantity,

        "client_order_id":
            client_id,
    }


# ============================================================
# 12.10 PERSISTENT SIGNAL IDENTITY
#
# A NEW UUID EVERY SCAN MUST NOT
# PRODUCE A DUPLICATE ENTRY.
#
# SIGNAL IDENTITY IS INDEPENDENT
# OF CLIENT ORDER ID.
# ============================================================

def unit_12_signal_key(
    handover
):

    created_at = handover.get(
        "signal_created_at"
    )

    explicit_signal_id = handover.get(
        "signal_id"
    )

    if (

        explicit_signal_id is None

        and created_at is None
    ):

        raise ValueError(
            "STABLE SIGNAL IDENTITY UNAVAILABLE"
        )

    identity = [

        handover["account_id"],

        handover["execution_environment"],

        handover["order_symbol"],

        handover["direction"],

        handover["active_mode"],

        str(

            explicit_signal_id

            if explicit_signal_id is not None

            else created_at
        ),
    ]

    return hashlib.sha256(

        unit_12_json(
            identity
        ).encode("utf-8")

    ).hexdigest()


# ============================================================
# 12.11 SIGNAL EXPIRY
#
# NO NEW EXPIRY TIMER.
# PRESERVE ORIGINAL SIGNAL LIFETIME.
# ============================================================

def unit_12_signal_expired(
    handover
):

    expires = handover.get(
        "signal_expires_at"
    )

    if expires is None:

        return False

    expires = float(expires)

    if not math.isfinite(expires):

        raise ValueError(
            "INVALID SIGNAL EXPIRY"
        )

    # Support seconds and milliseconds.

    if expires > 100000000000:

        expires /= 1000

    return unit_12_now() >= expires


# ============================================================
# 12.12 ATOMIC ENTRY RESERVATION
#
# ONE PERSISTENT E0 INTENT PER SIGNAL.
#
# SUBMITTING STATE IS WRITTEN BEFORE POST.
#
# A RESTART DURING POST DOES NOT
# GENERATE ANOTHER ORDER.
# ============================================================

def unit_12_reserve_transaction(
    context,
    submission
):

    handover = submission[
        "handover"
    ]

    payload = submission[
        "payload"
    ]

    signal_key = unit_12_signal_key(
        handover
    )

    account_id = context[
        "account_id"
    ]

    db = unit_12_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        existing = db.execute(
            """
            SELECT *

            FROM unit12_transactions

            WHERE account_id = ?

            AND (

                signal_key = ?

                OR client_order_id = ?
            )
            """,

            (

                account_id,

                signal_key,

                submission[
                    "client_order_id"
                ]
            )
        ).fetchone()

        if existing:

            db.commit()

            return {

                "reserved": False,

                "reason":
                    "SIGNAL_ALREADY_ACCOUNTED",

                "transaction":
                    dict(existing),
            }

        pending = db.execute(
            """
            SELECT *

            FROM unit12_transactions

            WHERE account_id = ?

            AND status IN (

                'SUBMITTING',

                'ACK_UNKNOWN',

                'ACKNOWLEDGED',

                'PARTIALLY_FILLED'
            )

            LIMIT 1
            """,

            (account_id,)
        ).fetchone()

        if pending:

            db.commit()

            return {

                "reserved": False,

                "reason":
                    "EXISTING_PENDING_E0",

                "transaction":
                    dict(pending),
            }

        transaction_id = uuid.uuid4().hex

        now = unit_12_now()

        db.execute(
            """
            INSERT INTO unit12_transactions (

                transaction_id,

                account_id,

                execution_environment,

                market_symbol,

                order_symbol,

                direction,

                active_mode,

                entry_type,

                client_order_id,

                signal_key,

                requested_quantity,

                requested_margin,

                selected_leverage,

                confirmed_quantity,

                status,

                request_payload,

                submission_handover,

                created_at,

                updated_at,

                submitted_at
            )

            VALUES (

                ?, ?, ?, ?, ?, ?,

                ?, ?, ?, ?, ?, ?,

                ?, ?, ?, ?, ?, ?,

                ?, ?
            )
            """,

            (

                transaction_id,

                account_id,

                context[
                    "execution_environment"
                ],

                handover["market_symbol"],

                handover["order_symbol"],

                handover["direction"],

                handover["active_mode"],

                "E0",

                submission["client_order_id"],

                signal_key,

                unit_12_exact(
                    submission["quantity"]
                ),

                str(

                    handover.get(
                        "requested_entry_margin_usdt"
                    )
                ),

                str(

                    handover.get(
                        "selected_leverage"
                    )
                ),

                "0",

                "SUBMITTING",

                unit_12_json(payload),

                unit_12_json(handover),

                now,

                now,

                now
            )
        )

        unit_12_event(

            db,

            transaction_id,

            "SUBMITTING",

            payload
        )

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()

    return {

        "reserved": True,

        "reason":
            "TRANSACTION_PERSISTED",

        "transaction":

            unit_12_transaction(
                transaction_id
            ),
    }


# ============================================================
# 12.13 WEEX RESPONSE CLASSIFICATION
#
# ACKNOWLEDGEMENT IS NOT A FILL.
#
# HTTP TIMEOUT / SERVER ERROR /
# MALFORMED RESPONSE = ACK_UNKNOWN.
# ============================================================

def unit_12_response_data(response):

    if not isinstance(response, dict):

        return {}

    data = response.get("data")

    if isinstance(data, dict):

        return {

            **response,

            **data,
        }

    return response


def unit_12_classify_submission(
    reply
):

    http_status = reply[
        "http_status"
    ]

    response = reply[
        "response"
    ]

    if not isinstance(response, dict):

        return {

            "status":
                "ACK_UNKNOWN",

            "order_id":
                None,

            "reason":
                "UNRECOGNIZED_RESPONSE",
        }

    data = unit_12_response_data(
        response
    )

    order_id = data.get(
        "orderId"
    )

    code = response.get(
        "code"
    )

    success = (

        response.get("success") is True

        or str(code) in (
            "0", "00000", "200"
        )
    )

    if (

        200 <= http_status < 300

        and success

        and order_id
    ):

        return {

            "status":
                "ACKNOWLEDGED",

            "order_id":
                str(order_id),

            "reason":
                "EXCHANGE_ORDER_ACKNOWLEDGED",
        }

    # A server failure or rate limit may
    # leave the submission outcome uncertain.

    if (

        http_status >= 500

        or http_status in (
            408, 409, 425, 429
        )

        or response.get("invalid_json")
    ):

        return {

            "status":
                "ACK_UNKNOWN",

            "order_id":
                order_id,

            "reason":
                "UNCERTAIN_HTTP_RESPONSE",
        }

    # Recognize only explicit application
    # rejection, not an ambiguous response.
    #
    # Without a documented WEEX rejection-code
    # allowlist, retain uncertain cases.

    message = str(

        response.get("msg")

        or response.get("errorMessage")

        or response.get("message")

        or ""
    )

    return {

        "status":
            "ACK_UNKNOWN",

        "order_id":
            order_id,

        "reason":

            "WEEX_RESPONSE_REQUIRES_RECONCILIATION: "

            + message[:200],
    }


# ============================================================
# 12.14 ACTUAL ORDER SUBMISSION
#
# EXACTLY ONE POST FOR A NEWLY
# RESERVED TRANSACTION.
#
# NO BLIND RETRY.
# ============================================================

def unit_12_submit_reserved(
    context,
    transaction
):

    transaction_id = transaction[
        "transaction_id"
    ]

    payload = json.loads(

        transaction[
            "request_payload"
        ]
    )

    path = unit_12_endpoint(

        context,

        "order"
    )

    try:

        reply = unit_12_signed_request(

            context,

            "POST",

            path,

            body=payload
        )

        classification = (
            unit_12_classify_submission(
                reply
            )
        )

    except Exception as exc:

        return unit_12_update_transaction(

            transaction_id,

            status="ACK_UNKNOWN",

            last_error=(

                type(exc).__name__

                + ": "

                + str(exc)[:200]
            )
        )

    return unit_12_update_transaction(

        transaction_id,

        status=classification["status"],

        exchange_order_id=classification[
            "order_id"
        ],

        exchange_response=reply[
            "response"
        ],

        last_error=classification[
            "reason"
        ]
    )


# ============================================================
# 12.15 ORDER HISTORY NORMALIZATION
#
# SUPPORT LIST AND NESTED DATA RESPONSES.
#
# AN EMPTY HISTORY IS NOT PROOF
# THAT AN ORDER WAS REJECTED.
# ============================================================

def unit_12_history_records(
    payload
):

    if isinstance(payload, list):

        if not all(

            isinstance(item, dict)

            for item in payload
        ):

            raise ValueError(
                "INVALID HISTORY RECORD"
            )

        return payload

    if isinstance(payload, dict):

        if (

            payload.get("success") is False

            or payload.get("invalid_json")
        ):

            raise ValueError(
                "WEEX HISTORY REQUEST FAILED"
            )

        code = payload.get("code")

        if (

            code is not None

            and str(code) not in (
                "0", "00000", "200"
            )
        ):

            raise ValueError(
                "WEEX HISTORY RESPONSE ERROR"
            )

        if (

            payload.get("orderId")

            or payload.get("clientOrderId")

            or payload.get("newClientOrderId")
        ):

            return [payload]

        for key in (

            "data",

            "orders",

            "orderList",

            "list",

            "rows",

            "records"
        ):

            if key in payload:

                return unit_12_history_records(
                    payload[key]
                )

    raise ValueError(
        "UNRECOGNIZED ORDER HISTORY"
    )


# ============================================================
# 12.16 ACTUAL WEEX ORDER HISTORY
#
# DYNAMIC SYMBOL.
# NO HARDCODED BTC.
# ============================================================

def unit_12_order_history(
    context,
    order_symbol
):

    reply = unit_12_signed_request(

        context,

        "GET",

        unit_12_endpoint(

            context,

            "history"
        ),

        params={

            "symbol":
                order_symbol
        }
    )

    if not (

        200 <= reply["http_status"] < 300
    ):

        raise RuntimeError(
            "ORDER HISTORY HTTP ERROR"
        )

    return unit_12_history_records(

        reply["response"]
    )


# ============================================================
# 12.17 EXACT ORDER HISTORY MATCH
#
# MATCH PERSISTED CLIENT ID OR
# PERSISTED EXCHANGE ORDER ID.
#
# NEVER MATCH BY SYMBOL ALONE.
# NEVER MATCH BY QUANTITY ALONE.
# NEVER ADOPT AN UNRELATED ORDER.
# ============================================================

def unit_12_find_history_order(
    transaction,
    records
):

    matches = []

    expected_client = transaction[
        "client_order_id"
    ]

    expected_order = transaction[
        "exchange_order_id"
    ]

    expected_symbol = transaction[
        "order_symbol"
    ]

    for record in records:

        symbol = record.get(
            "symbol"
        )

        if (

            symbol

            and str(symbol).upper()
            != expected_symbol
        ):

            continue

        client_id = (

            record.get("clientOrderId")

            or record.get("newClientOrderId")

            or record.get("clientOid")
        )

        order_id = record.get(
            "orderId"
        )

        client_match = (

            client_id is not None

            and str(client_id)
            == expected_client
        )

        order_match = (

            expected_order is not None

            and order_id is not None

            and str(order_id)
            == str(expected_order)
        )

        if not (
            client_match or order_match
        ):

            continue

        if (

            client_id is not None

            and str(client_id)
            != expected_client
        ):

            continue

        if (

            expected_order is not None

            and order_id is not None

            and str(order_id)
            != str(expected_order)
        ):

            continue

        matches.append(record)

    if not matches:

        return None

    # Prefer the largest cumulative executed
    # quantity when multiple snapshots exist.

    def sort_key(record):

        quantity = (
            unit_12_history_quantity(record)
        )

        status = str(

            record.get("status")

            or record.get("orderStatus")

            or ""
        ).upper()

        terminal = status in (

            "FILLED",

            "CANCELED",

            "CANCELLED",

            "REJECTED",

            "EXPIRED"
        )

        return (

            quantity
            if quantity is not None
            else Decimal("0"),

            terminal
        )

    return max(
        matches,
        key=sort_key
    )


# ============================================================
# 12.18 ACTUAL EXECUTED QUANTITY
#
# NEVER SUBSTITUTE REQUESTED QUANTITY
# FOR EXECUTED QUANTITY.
# ============================================================

def unit_12_history_quantity(
    record
):

    for key in (

        "executedQty",

        "filledQty",

        "filledSize",

        "executedQuantity"
    ):

        value = record.get(key)

        if value is not None:

            return unit_12_decimal(

                value,

                "ACTUAL FILLED QUANTITY",

                allow_zero=True
            )

    return None


# ============================================================
# 12.19 ACTUAL AVERAGE FILL PRICE
#
# NEVER SUBSTITUTE MARK PRICE.
# NEVER SUBSTITUTE REQUEST PRICE.
# ============================================================

def unit_12_history_fill_price(
    record
):

    for key in (

        "avgPrice",

        "averagePrice",

        "avgFillPrice",

        "averageFillPrice"
    ):

        value = record.get(key)

        if value is None:

            continue

        price = unit_12_decimal(

            value,

            "ACTUAL FILL PRICE",

            allow_zero=True
        )

        if price > 0:

            return price

    return None


# ============================================================
# 12.20 HISTORY STATE CLASSIFICATION
# ============================================================

def unit_12_history_status(
    record,
    quantity
):

    raw_status = str(

        record.get("status")

        or record.get("orderStatus")

        or ""

    ).strip().upper()

    if raw_status == "FILLED":

        return "FILLED"

    if raw_status in (

        "CANCELED",

        "CANCELLED"
    ):

        return "CANCELED"

    if raw_status == "REJECTED":

        return "REJECTED"

    if raw_status == "EXPIRED":

        return "EXPIRED"

    if quantity is not None and quantity > 0:

        return "PARTIALLY_FILLED"

    if raw_status in (

        "NEW",

        "OPEN",

        "PENDING",

        "ACCEPTED"
    ):

        return "ACKNOWLEDGED"

    return "ACK_UNKNOWN"


# ============================================================
# 12.21 INDEPENDENT TRANSACTION RECONCILIATION
#
# RUN EVEN WHEN BOT_MODE = PAUSE.
#
# NO AUTOMATIC ORDER RESUBMISSION.
# ============================================================

def unit_12_reconcile_transaction(
    context,
    transaction,
    records=None
):

    transaction_id = transaction[
        "transaction_id"
    ]

    if transaction["account_id"] != context[
        "account_id"
    ]:

        raise ValueError(
            "RECONCILIATION ACCOUNT CONFLICT"
        )

    try:

        if records is None:

            records = unit_12_order_history(

                context,

                transaction["order_symbol"]
            )

        record = unit_12_find_history_order(

            transaction,

            records
        )

        if record is None:

            return unit_12_update_transaction(

                transaction_id,

                status=(

                    "ACK_UNKNOWN"

                    if transaction["status"]
                    == "SUBMITTING"

                    else transaction["status"]
                ),

                last_error=(
                    "ORDER_NOT_YET_VISIBLE_IN_HISTORY"
                )
            )

        quantity = (
            unit_12_history_quantity(record)
        )

        price = (
            unit_12_history_fill_price(record)
        )

        status = unit_12_history_status(

            record,

            quantity
        )

        # Terminal history without complete
        # execution accounting is not enough
        # to release the transaction.

        if status in UNIT_12_TERMINAL_STATES:

            if quantity is None:

                status = "ACK_UNKNOWN"

            elif status == "FILLED" and quantity == 0:

                status = "ACK_UNKNOWN"

            elif quantity > 0 and price is None:

                status = "PARTIALLY_FILLED"

        return unit_12_update_transaction(

            transaction_id,

            status=status,

            exchange_order_id=record.get(
                "orderId"
            ),

            confirmed_quantity=quantity,

            average_fill_price=price,

            exchange_response=record,

            last_error=None
        )

    except Exception as exc:

        return unit_12_update_transaction(

            transaction_id,

            status=(

                "ACK_UNKNOWN"

                if transaction["status"]
                == "SUBMITTING"

                else transaction["status"]
            ),

            last_error=(

                "RECONCILIATION_ERROR: "

                + str(exc)[:200]
            )
        )


# ============================================================
# 12.22 ACCOUNT-WIDE PENDING RECONCILIATION
#
# ONE HISTORY REQUEST PER PENDING SYMBOL
# DURING EACH RECONCILIATION PASS.
# ============================================================

def unit_12_reconcile_pending(
    context
):

    pending = unit_12_pending_transactions(

        context["account_id"]
    )

    histories = {}

    errors = {}

    results = []

    for transaction in pending:

        symbol = transaction[
            "order_symbol"
        ]

        if (

            symbol not in histories

            and symbol not in errors
        ):

            try:

                histories[symbol] = (
                    unit_12_order_history(

                        context,

                        symbol
                    )
                )

            except Exception as exc:

                errors[symbol] = str(exc)

        if symbol in errors:

            result = (
                unit_12_update_transaction(

                    transaction[
                        "transaction_id"
                    ],

                    status=(

                        "ACK_UNKNOWN"

                        if transaction["status"]
                        == "SUBMITTING"

                        else transaction["status"]
                    ),

                    last_error=errors[symbol]
                )
            )

        else:

            result = (
                unit_12_reconcile_transaction(

                    context,

                    transaction,

                    histories[symbol]
                )
            )

        results.append(result)

    return {

        "transactions":
            results,

        "history_errors":
            errors,

        "reconciled_count":
            len(results),

        "pending_entry_count":

            unit_12_pending_entry_count(

                context["account_id"]
            ),
    }


# ============================================================
# 12.23 ACTUAL E0 FILL HANDOVER
#
# EACH E0 HAS AN INDEPENDENT LOT ID.
#
# USE CUMULATIVE CONFIRMED FILL.
#
# UNIT 13 MUST UPSERT BY LOT ID,
# NOT CREATE A NEW LOT EVERY SCAN.
# ============================================================

def unit_12_fill_handover(
    transaction
):

    if not transaction:

        return None

    quantity = unit_12_decimal(

        transaction["confirmed_quantity"],

        allow_zero=True
    )

    price = transaction[
        "average_fill_price"
    ]

    if quantity <= 0 or price is None:

        return None

    handover = json.loads(

        transaction[
            "submission_handover"
        ]
    )

    lot_id = (

        "E0-"

        + transaction[
            "transaction_id"
        ]
    )

    return {

        "lot_id":
            lot_id,

        "cycle_id":
            lot_id,

        "transaction_id":

            transaction[
                "transaction_id"
            ],

        "account_id":

            transaction[
                "account_id"
            ],

        "execution_environment":

            transaction[
                "execution_environment"
            ],

        "market_symbol":

            transaction[
                "market_symbol"
            ],

        "order_symbol":

            transaction[
                "order_symbol"
            ],

        "symbol":

            transaction[
                "order_symbol"
            ],

        "direction":

            transaction[
                "direction"
            ],

        "side":

            transaction[
                "direction"
            ],

        "active_mode":

            transaction[
                "active_mode"
            ],

        "entry_type":
            "E0",

        "position_type":
            "E0",

        "client_order_id":

            transaction[
                "client_order_id"
            ],

        "exchange_order_id":

            transaction[
                "exchange_order_id"
            ],

        "requested_quantity":

            transaction[
                "requested_quantity"
            ],

        "confirmed_quantity":
            unit_12_exact(quantity),

        "cumulative_filled_quantity":
            unit_12_exact(quantity),

        "original_quantity":
            unit_12_exact(quantity),

        "entry_price":
            str(price),

        "average_fill_price":
            str(price),

        "selected_leverage":

            transaction[
                "selected_leverage"
            ],

        "requested_entry_margin_usdt":

            transaction[
                "requested_margin"
            ],

        "position_sizing":

            handover.get(
                "position_sizing"
            ),

        "backup_policy":

            handover.get(
                "backup_policy"
            ),

        "fill_status":

            transaction[
                "status"
            ],

        "entry_order_terminal":

            transaction["status"]
            in UNIT_12_TERMINAL_STATES,

        "fill_confirmed":
            True,

        "independent_position":
            True,

        "independent_tp1_tp2_tp3":
            True,

        "management_registration_mode":
            "IDEMPOTENT_CUMULATIVE_UPSERT",

        "confirmed_at":

            transaction[
                "confirmed_at"
            ],

        "updated_at":

            transaction[
                "updated_at"
            ],

        "source":
            "UNIT_12_ACTUAL_EXCHANGE_FILL",
    }


# ============================================================
# 12.24 PERSISTENT CONFIRMED FILL ACCESS
#
# AVAILABLE AFTER RESTART.
#
# NO ONE-TIME IN-MEMORY HANDOVER.
#
# HISTORICAL FILLS ARE ACCOUNTING RECORDS,
# NOT PROOF OF CURRENT OPEN POSITIONS.
# ============================================================

def unit_12_confirmed_fill_handovers(
    account_id
):

    db = unit_12_db()

    try:

        rows = db.execute(
            """
            SELECT *

            FROM unit12_transactions

            WHERE account_id = ?

            AND average_fill_price IS NOT NULL

            ORDER BY created_at
            """,

            (account_id,)
        ).fetchall()

    finally:

        db.close()

    handovers = []

    for row in rows:

        handover = unit_12_fill_handover(
            dict(row)
        )

        if handover is not None:

            handovers.append(handover)

    return handovers


# ============================================================
# 12.25 UNIT 12 BASE RESULT
#
# MANAGEMENT HANDOVER REMAINS AVAILABLE
# REGARDLESS OF NEW ENTRY STATUS.
# ============================================================

def unit_12_base_result(
    unit_11_result=None
):

    upstream = unit_11_result or {}

    return {

        "unit_12_version":
            UNIT_12_VERSION,

        "status":
            "IDLE",

        "reason":
            "NONE",

        "skip_reason":
            "NONE",

        "bot_mode":
            None,

        "active_mode":

            upstream.get(
                "active_mode"
            ),

        "direction":

            upstream.get(
                "direction"
            ),

        "market_symbol":

            upstream.get(
                "market_symbol"
            ),

        "order_symbol":

            upstream.get(
                "order_symbol"
            ),

        "execution_environment":

            upstream.get(
                "execution_environment"
            ),

        "account_id":

            upstream.get(
                "account_id"
            ),

        "entry_eligible":
            False,

        "payload_ready":

            upstream.get(
                "payload_ready",
                False
            ),

        "submission_attempted":
            False,

        "demo_submission_attempted":
            False,

        "real_submission_attempted":
            False,

        "demo_submission_completed":
            False,

        "real_submission_completed":
            False,

        "order_acknowledged":
            False,

        "order_fill_confirmed":
            False,

        "exchange_write":
            False,

        "order_id":
            None,

        "client_order_id":
            None,

        "transaction_id":
            None,

        "transaction":
            None,

        "requested_quantity":
            None,

        "confirmed_quantity":
            "0",

        "average_fill_price":
            None,

        "request_payload":
            None,

        "request_path":
            None,

        "weex_response":
            None,

        "pending_entry_count":
            None,

        "reconciliation":
            None,

        "confirmed_fill_handovers":
            [],

        "entry_fill_handover":
            None,

        "management_handover":

            upstream.get(
                "management_handover"
            ),

        "position_management_allowed":
            True,

        "leverage_mutation":
            False,
    }


# ============================================================
# 12.26 APPLY ACTUAL TRANSACTION RESULT
# ============================================================

def unit_12_apply_transaction(
    result,
    transaction
):

    if not transaction:

        return result

    environment = transaction[
        "execution_environment"
    ]

    order_id = transaction[
        "exchange_order_id"
    ]

    fill = unit_12_fill_handover(
        transaction
    )

    result.update({

        "status":

            transaction["status"],

        "reason":

            transaction.get("last_error")

            or transaction["status"],

        "transaction":
            transaction,

        "transaction_id":

            transaction[
                "transaction_id"
            ],

        "client_order_id":

            transaction[
                "client_order_id"
            ],

        "order_id":
            order_id,

        "order_acknowledged":
            bool(order_id),

        "requested_quantity":

            transaction[
                "requested_quantity"
            ],

        "confirmed_quantity":

            transaction[
                "confirmed_quantity"
            ],

        "average_fill_price":

            transaction[
                "average_fill_price"
            ],

        "order_fill_confirmed":
            fill is not None,

        "entry_fill_handover":
            fill,

        "demo_submission_completed": (

            environment == "DEMO"

            and bool(order_id)
        ),

        "real_submission_completed": (

            environment == "CASH"

            and bool(order_id)
        ),

        "request_payload":

            json.loads(

                transaction[
                    "request_payload"
                ]
            ),

        "weex_response": (

            json.loads(

                transaction[
                    "exchange_response"
                ]
            )

            if transaction[
                "exchange_response"
            ]

            else None
        ),
    })

    return result


# ============================================================
# 12.27 FINAL NEW-ENTRY POSITION CHECK
#
# NO REPEATED BALANCE CHECK.
# NO REPEATED SIZING CHECK.
#
# ONLY PREVENT ANOTHER E0 WHEN THE
# ACCOUNT ALREADY HAS AN OPEN POSITION.
#
# THIS DOES NOT APPLY TO UNIT 13 OR 14.
# ============================================================

def unit_12_current_positions(
    context
):

    snapshot = unit_8_account_positions(
        context
    )

    if snapshot.get(
        "positions_received"
    ) is not True:

        raise RuntimeError(
            "CURRENT POSITION STATE UNAVAILABLE"
        )

    return snapshot


# ============================================================
# 12.28 MAIN UNIT 12 EXECUTION CONTROLLER
#
# FIRST: RECONCILE EXISTING ORDERS.
#
# SECOND: HANDLE NEW AUTOMATED E0.
#
# THIRD: RETURN ACTUAL FILL HANDOVER.
#
# BOT_MODE NEVER STOPS RECONCILIATION.
# ============================================================

def fresh_reconstruction_unit_12(
    config,
    unit_11_result=None
):

    result = unit_12_base_result(
        unit_11_result
    )

    with UNIT_12_LOCK:

        try:

            context = (
                unit_12_account_context(
                    config
                )
            )

            account_id = context[
                "account_id"
            ]

            environment = context[
                "execution_environment"
            ]

            result["account_id"] = (
                account_id
            )

            result[
                "execution_environment"
            ] = environment

            # ------------------------------------------------
            # RECONCILE EXISTING ORDERS FIRST.
            # INDEPENDENT OF BOT_MODE.
            # ------------------------------------------------

            reconciliation = (
                unit_12_reconcile_pending(
                    context
                )
            )

            result["reconciliation"] = (
                reconciliation
            )

            result["pending_entry_count"] = (
                reconciliation[
                    "pending_entry_count"
                ]
            )

            result[
                "confirmed_fill_handovers"
            ] = (

                unit_12_confirmed_fill_handovers(
                    account_id
                )
            )

            # ------------------------------------------------
            # BOT_MODE APPLIES TO NEW E0 ONLY.
            # ------------------------------------------------

            mode = unit_12_bot_mode(
                config
            )

            result["bot_mode"] = mode

            if mode != "RUN":

                result["reason"] = (

                    "NEW_ENTRIES_PAUSED"

                    if mode == "PAUSE"

                    else "BOT_MODE_INVALID"
                )

                result["skip_reason"] = (
                    result["reason"]
                )

                return result

            # ------------------------------------------------
            # ORDINARY NO-SIGNAL CONDITION.
            # ------------------------------------------------

            if not isinstance(
                unit_11_result,
                dict
            ):

                result["reason"] = (
                    "NO_NEW_ENTRY_PAYLOAD"
                )

                return result

            if unit_11_result.get(
                "payload_ready"
            ) is not True:

                result["reason"] = (

                    unit_11_result.get(
                        "reason"
                    )

                    or "NO_NEW_ENTRY_PAYLOAD"
                )

                result["skip_reason"] = (
                    result["reason"]
                )

                return result

            # ------------------------------------------------
            # CASH ENDPOINTS REQUIRE CONFIRMATION
            # BEFORE REAL FUNDS ARE EXPOSED.
            #
            # DEMO EXECUTION IS UNAFFECTED.
            # ------------------------------------------------

            if environment == "CASH":

                result["reason"] = (
                    "CASH_ENDPOINT_COMPATIBILITY_UNCONFIRMED"
                )

                result["skip_reason"] = (
                    result["reason"]
                )

                return result

            # ------------------------------------------------
            # EXISTING UNCERTAIN E0.
            #
            # DO NOT CREATE ANOTHER E0.
            # EXISTING POSITION MANAGEMENT CONTINUES.
            # ------------------------------------------------

            if result["pending_entry_count"] > 0:

                result["reason"] = (
                    "EXISTING_PENDING_E0"
                )

                result["skip_reason"] = (
                    result["reason"]
                )

                return result

            # ------------------------------------------------
            # RECEIVE EXACT UNIT 11 PAYLOAD.
            # ------------------------------------------------

            submission = (
                unit_12_extract_submission(

                    unit_11_result,

                    context
                )
            )

            handover = submission[
                "handover"
            ]

            if unit_12_signal_expired(
                handover
            ):

                result["reason"] = (
                    "ENTRY_SIGNAL_EXPIRED"
                )

                result["skip_reason"] = (
                    result["reason"]
                )

                return result

            # ------------------------------------------------
            # CURRENT ACCOUNT POSITION STATE.
            #
            # NO NEW E0 WHILE AN EXISTING
            # POSITION IS PRESENT.
            # ------------------------------------------------

            positions = (
                unit_12_current_positions(
                    context
                )
            )

            if positions.get(
                "open_position_count",
                0
            ) > 0:

                result["reason"] = (
                    "EXISTING_ACCOUNT_POSITION"
                )

                result["skip_reason"] = (
                    result["reason"]
                )

                return result

            # ------------------------------------------------
            # FINAL BOT_MODE CHECK.
            # ------------------------------------------------

            if unit_12_bot_mode(config) != "RUN":

                result["reason"] = (
                    "NEW_ENTRIES_PAUSED"
                )

                return result

            # ------------------------------------------------
            # PERSIST E0 TRANSACTION BEFORE POST.
            # ------------------------------------------------

            reservation = (
                unit_12_reserve_transaction(

                    context,

                    submission
                )
            )

            transaction = reservation[
                "transaction"
            ]

            if not reservation["reserved"]:

                result["reason"] = (
                    reservation["reason"]
                )

                result["skip_reason"] = (
                    reservation["reason"]
                )

                result["transaction"] = (
                    transaction
                )

                return result

            # ------------------------------------------------
            # ACTUAL WEEX ORDER SUBMISSION.
            # ------------------------------------------------

            result["entry_eligible"] = True

            result["submission_attempted"] = True

            result[
                "demo_submission_attempted"
            ] = environment == "DEMO"

            result[
                "real_submission_attempted"
            ] = environment == "CASH"

            result["request_path"] = (
                unit_12_endpoint(

                    context,

                    "order"
                )
            )

            transaction = (
                unit_12_submit_reserved(

                    context,

                    transaction
                )
            )

            # ------------------------------------------------
            # IMMEDIATE HISTORY RECONCILIATION.
            #
            # NO WAITING LOOP.
            # NO SLEEP BLOCKING MANAGEMENT.
            #
            # SUBSEQUENT SCANS CONTINUE RECONCILIATION.
            # ------------------------------------------------

            if transaction["status"] in (
                UNIT_12_PENDING_STATES
            ):

                transaction = (
                    unit_12_reconcile_transaction(

                        context,

                        transaction
                    )
                )

            result = unit_12_apply_transaction(

                result,

                transaction
            )

            result["exchange_write"] = bool(

                transaction[
                    "exchange_order_id"
                ]

                or result[
                    "order_fill_confirmed"
                ]
            )

            result["pending_entry_count"] = (
                unit_12_pending_entry_count(
                    account_id
                )
            )

            result[
                "confirmed_fill_handovers"
            ] = (

                unit_12_confirmed_fill_handovers(
                    account_id
                )
            )

            return result

        except Exception as exc:

            result["status"] = "ERROR"

            result["reason"] = (

                type(exc).__name__

                + ": "

                + str(exc)[:250]
            )

            result["skip_reason"] = (
                result["reason"]
            )

            return result


# ============================================================
# 12.29 OPTIONAL UNIT 12 REPORT
#
# NO CREDENTIAL EXPOSURE.
# NO REPEATED TELEGRAM MESSAGES.
# ============================================================

def unit_12_report(result):

    log("=" * 72)

    log(
        "UNIT 12 V6 EXECUTION ACCOUNTING"
    )

    fields = (

        ("BOT MODE", "bot_mode"),

        ("ENVIRONMENT", "execution_environment"),

        ("MARKET SYMBOL", "market_symbol"),

        ("ORDER SYMBOL", "order_symbol"),

        ("DIRECTION", "direction"),

        ("ACTIVE MODE", "active_mode"),

        ("STATUS", "status"),

        ("REASON", "reason"),

        ("CLIENT ORDER ID", "client_order_id"),

        ("EXCHANGE ORDER ID", "order_id"),

        ("TRANSACTION ID", "transaction_id"),

        ("REQUESTED QUANTITY", "requested_quantity"),

        ("CONFIRMED QUANTITY", "confirmed_quantity"),

        ("AVERAGE FILL PRICE", "average_fill_price"),

        ("ORDER ACKNOWLEDGED", "order_acknowledged"),

        ("FILL CONFIRMED", "order_fill_confirmed"),

        ("PENDING ENTRIES", "pending_entry_count"),

        ("SUBMISSION ATTEMPTED", "submission_attempted"),

        ("EXCHANGE WRITE", "exchange_write"),

        (

            "POSITION MANAGEMENT ALLOWED",

            "position_management_allowed"
        ),
    )

    for label, key in fields:

        log(

            "UNIT 12 "

            + label

            + " = "

            + str(result.get(key))
        )

    log(
        "UNIT 12 QUANTITY RECALCULATED = FALSE"
    )

    log(
        "UNIT 12 LEVERAGE MUTATION = NONE"
    )

    log("=" * 72)


# ============================================================
# 12.30 CONTINUOUS SCAN ADAPTER
#
# CALL EVERY SCAN.
#
# CALL EVEN WITHOUT A UNIT 11 PAYLOAD.
#
# CALL EVEN WHEN BOT_MODE = PAUSE.
# ============================================================

def fresh_unit_12_hybrid_adapter(
    execution_config,
    unit_11_result=None,
    report=False
):

    global UNIT_12_LAST_RESULT

    result = fresh_reconstruction_unit_12(

        execution_config,

        unit_11_result
    )

    UNIT_12_LAST_RESULT = result

    if report:

        unit_12_report(result)

    return result


# ============================================================
# 12.31 INDEPENDENT MANAGEMENT ACCESSOR
#
# UNIT 13 AND UNIT 14 MAY ACCESS
# CONFIRMED ENTRY ACCOUNTING WITHOUT
# REQUIRING A NEW ENTRY SIGNAL.
# ============================================================

def unit_12_management_handover(
    config
):

    context = unit_12_account_context(
        config
    )

    return {

        "account_id":

            context[
                "account_id"
            ],

        "execution_environment":

            context[
                "execution_environment"
            ],

        "confirmed_fill_handovers":

            unit_12_confirmed_fill_handovers(

                context["account_id"]
            ),

        "pending_entry_count":

            unit_12_pending_entry_count(

                context["account_id"]
            ),

        "position_management_allowed":
            True,
    }


# ============================================================
# 12.32 OPTIONAL PURE FUNCTION TESTS
#
# NO API CONNECTION.
# NO ORDER SUBMISSION.
# NO DATABASE MUTATION.
# NO MANDATORY STARTUP TEST.
# ============================================================

def unit_12_local_test():

    tests = {}

    acknowledged = (
        unit_12_classify_submission({

            "http_status": 200,

            "response": {

                "success": True,

                "orderId": "TEST123",
            }
        })
    )

    tests["ACKNOWLEDGEMENT"] = (

        acknowledged["status"]
        == "ACKNOWLEDGED"
    )

    uncertain = (
        unit_12_classify_submission({

            "http_status": 503,

            "response": {},
        })
    )

    tests["UNCERTAIN_SERVER_RESPONSE"] = (

        uncertain["status"]
        == "ACK_UNKNOWN"
    )

    record = {

        "symbol": "NEARSUSDT",

        "orderId": "TEST123",

        "clientOrderId": "TESTCLIENT123",

        "status": "FILLED",

        "executedQty": "6.5",

        "avgPrice": "3.245",
    }

    quantity = unit_12_history_quantity(
        record
    )

    price = unit_12_history_fill_price(
        record
    )

    tests["FRACTIONAL_FILL"] = (

        quantity == Decimal("6.5")
    )

    tests["ACTUAL_AVERAGE_PRICE"] = (

        price == Decimal("3.245")
    )

    tests["FILLED_STATUS"] = (

        unit_12_history_status(

            record,

            quantity

        ) == "FILLED"
    )

    tests["REQUESTED_NOT_ACTUAL_FILL"] = (

        unit_12_history_quantity({

            "quantity": "12"

        }) is None
    )

    tests["MARK_NOT_ACTUAL_FILL_PRICE"] = (

        unit_12_history_fill_price({

            "markPrice": "3.250"

        }) is None
    )

    transaction = {

        "client_order_id":
            "TESTCLIENT123",

        "exchange_order_id":
            "TEST123",

        "order_symbol":
            "NEARSUSDT",
    }

    matched = unit_12_find_history_order(

        transaction,

        [record]
    )

    tests["EXACT_ORDER_MATCH"] = (

        matched == record
    )

    unrelated = {

        **record,

        "clientOrderId":
            "UNRELATED",

        "orderId":
            "UNRELATED",
    }

    tests["UNRELATED_ORDER_IGNORED"] = (

        unit_12_find_history_order(

            transaction,

            [unrelated]

        ) is None
    )

    tests["EMPTY_HISTORY"] = (

        unit_12_history_records({

            "data": []

        }) == []
    )

    return {

        "tests":
            tests,

        "passed":

            sum(

                bool(value)

                for value in tests.values()
            ),

        "total":
            len(tests),

        "all_pass":
            all(tests.values()),

        "network_used":
            False,

        "exchange_write":
            False,
    }


# ============================================================
# END COMPLETE UNIT 12 V6 REPLACEMENT
#
# DYNAMIC WEEX EXECUTION ENVIRONMENT.
# DYNAMIC MARKET AND ORDER SYMBOL.
#
# ORIGINAL WEEX SIGNED COMMUNICATION.
# ORIGINAL SIX-FIELD ORDER PAYLOAD.
#
# PERSISTENT E0 TRANSACTION ACCOUNTING.
# CLIENT ID PERSISTENCE BEFORE POST.
# SIGNAL IDENTITY PERSISTENCE.
# ACK_UNKNOWN RECONCILIATION.
# PARTIAL FILL ACCOUNTING.
# ACTUAL AVERAGE ENTRY PRICE.
#
# INDEPENDENT E0 LOT ID.
# PERSISTENT UNIT 13 / UNIT 14 HANDOVER.
#
# NO HARDCODED PRODUCTION SYMBOL.
# NO REPEATED SIZING.
# NO REPEATED MARGIN ACCEPTANCE.
# NO LEVERAGE MUTATION.
# NO MANDATORY VERSION CHECK.
# NO MANDATORY STARTUP VALIDATION.
# NO AUTOMATIC POST RETRY.
#
# UNIT 13 STARTS AT ZERO INDENTATION.
# ============================================================


# ============================================================
# START COMPLETE UNIT 13 V11
# PART 1 OF 3
#
# INDEPENDENT VIRTUAL POSITION FOUNDATION
# INDEPENDENT ACTIVE POSITION SELECTION
# PERSISTENT LOT AND TRANSACTION ACCOUNTING
#
# ZERO INDENTATION
# ============================================================

UNIT_13_VERSION = "UNIT13_V11"

UNIT_13_DB_PATH = (
    "/var/data/unit13_execution_v11.sqlite3"
)

UNIT_13_LOCK = threading.RLock()

UNIT_13_LAST_RESULT = None

UNIT_13_POSITION_TYPES = (
    "E0",
    "B1",
    "B2",
    "B3",
    "B4",
    "B5",
)

UNIT_13_PENDING_STATES = (
    "SUBMITTING",
    "ACK_UNKNOWN",
    "ACKNOWLEDGED",
    "PARTIALLY_FILLED",
)

UNIT_13_TERMINAL_STATES = (
    "FILLED",
    "REJECTED",
    "CANCELED",
    "EXPIRED",
)


# ============================================================
# 13.1 DECIMAL QUANTITY ACCOUNTING
# ============================================================

def unit_13_v4_D(
    value,
    name="NUMBER",
    allow_zero=False
):

    if value is None or isinstance(value, bool):

        raise ValueError(
            name + " UNAVAILABLE"
        )

    number = Decimal(str(value))

    if not number.is_finite():

        raise ValueError(
            name + " NOT FINITE"
        )

    if number < 0:

        raise ValueError(
            name + " NEGATIVE"
        )

    if number == 0 and not allow_zero:

        raise ValueError(
            name + " ZERO"
        )

    return number


def unit_13_floor(quantity, step):

    quantity = unit_13_v4_D(
        quantity,
        allow_zero=True
    )

    step = unit_13_v4_D(step)

    return (

        quantity / step

    ).to_integral_value(

        rounding=ROUND_DOWN

    ) * step


def unit_13_ceil(quantity, step):

    quantity = unit_13_v4_D(
        quantity,
        allow_zero=True
    )

    step = unit_13_v4_D(step)

    return (

        quantity / step

    ).to_integral_value(

        rounding=ROUND_UP

    ) * step


def unit_13_amount(value):

    return format(
        Decimal(str(value)),
        "f"
    )


def unit_13_json(value):

    return json.dumps(

        value,

        separators=(",", ":"),

        default=unit_12_json_default
    )


def unit_13_now():

    return time.time()


# ============================================================
# 13.2 ORIGINAL STEP-AWARE TP ALLOCATION
#
# DEFAULT:
#
# TP1 = 10%
# TP2 = 20%
# TP3 = REMAINING QUANTITY
#
# SMALL EXISTING POSITIONS ARE NOT
# EXCLUDED FROM MANAGEMENT.
# ============================================================

def unit_13_v4_allocation(
    total,
    step,
    pct1=10,
    pct2=20,
    minimum=None
):

    D = unit_13_v4_D

    total = D(
        total,
        allow_zero=True
    )

    step = D(step)

    pct1 = D(pct1)

    pct2 = D(pct2)

    if pct1 + pct2 >= Decimal("100"):

        raise ValueError(
            "INVALID TP ALLOCATION"
        )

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
        )
    )

    tp1_steps = 0

    tp2_steps = 0

    tp3_steps = total_steps

    if total_steps >= 3 * minimum_steps:

        tp1_steps = max(

            minimum_steps,

            int(

                Decimal(total_steps)

                * pct1

                / Decimal("100")
            )
        )

        tp1_steps = min(

            tp1_steps,

            total_steps - 2 * minimum_steps
        )

        tp2_steps = max(

            minimum_steps,

            int(

                Decimal(total_steps)

                * pct2

                / Decimal("100")
            )
        )

        tp2_steps = min(

            tp2_steps,

            total_steps

            - tp1_steps

            - minimum_steps
        )

        tp3_steps = (

            total_steps

            - tp1_steps

            - tp2_steps
        )

    elif total_steps >= 2 * minimum_steps:

        tp1_steps = minimum_steps

        tp2_steps = (

            total_steps - tp1_steps
        )

        tp3_steps = 0

    elif total_steps >= minimum_steps:

        tp1_steps = total_steps

        tp2_steps = 0

        tp3_steps = 0

    return (

        Decimal(tp1_steps) * step,

        Decimal(tp2_steps) * step,

        Decimal(tp3_steps) * step,
    )


# ============================================================
# 13.3 INDEPENDENT SQLITE FOUNDATION
#
# NO DELETION OF PREVIOUS DATABASES.
#
# EACH LOT HAS ITS OWN:
#
# ENTRY PRICE
# ORIGINAL QUANTITY
# REMAINING QUANTITY
# TP1
# TP2
# TP3
# BREAK EVEN
# TRAILING PROFIT
# REALIZED PROFIT
# ============================================================

def unit_13_db():

    Path(
        UNIT_13_DB_PATH
    ).parent.mkdir(

        parents=True,

        exist_ok=True
    )

    db = sqlite3.connect(

        UNIT_13_DB_PATH,

        timeout=30
    )

    db.row_factory = sqlite3.Row

    db.execute(
        "PRAGMA journal_mode=WAL"
    )

    db.execute(
        "PRAGMA synchronous=FULL"
    )

    db.execute(
        "PRAGMA busy_timeout=30000"
    )

    db.execute(
        "PRAGMA foreign_keys=ON"
    )

    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS unit13_lots (

            lot_id TEXT PRIMARY KEY,

            account_id TEXT NOT NULL,

            execution_environment TEXT NOT NULL,

            market_symbol TEXT NOT NULL,

            order_symbol TEXT NOT NULL,

            direction TEXT NOT NULL,

            position_type TEXT NOT NULL,

            parent_cycle_id TEXT,

            source_transaction_id TEXT,

            source_order_id TEXT,

            exchange_position_id TEXT,

            entry_price TEXT NOT NULL,

            original_quantity TEXT NOT NULL,

            remaining_quantity TEXT NOT NULL,

            tp_closed_quantity TEXT NOT NULL
                DEFAULT '0',

            external_closed_quantity TEXT NOT NULL
                DEFAULT '0',

            restored_quantity TEXT NOT NULL
                DEFAULT '0',

            leverage TEXT NOT NULL,

            contract_multiplier TEXT NOT NULL
                DEFAULT '1',

            quantity_step TEXT NOT NULL,

            minimum_quantity TEXT NOT NULL,

            price_step TEXT NOT NULL,

            minimum_notional TEXT NOT NULL
                DEFAULT '0',

            tp1_percent TEXT NOT NULL,

            tp2_percent TEXT NOT NULL,

            tp3_percent TEXT NOT NULL,

            tp1_floor TEXT NOT NULL,

            tp2_floor TEXT NOT NULL,

            tp1_quantity TEXT NOT NULL,

            tp2_quantity TEXT NOT NULL,

            tp3_quantity TEXT NOT NULL,

            tp1_filled TEXT NOT NULL
                DEFAULT '0',

            tp2_filled TEXT NOT NULL
                DEFAULT '0',

            tp3_filled TEXT NOT NULL
                DEFAULT '0',

            break_even_filled TEXT NOT NULL
                DEFAULT '0',

            tp1_completed INTEGER NOT NULL
                DEFAULT 0,

            tp2_completed INTEGER NOT NULL
                DEFAULT 0,

            tp3_armed INTEGER NOT NULL
                DEFAULT 0,

            break_even_armed INTEGER NOT NULL
                DEFAULT 0,

            break_even_price TEXT,

            trailing_peak TEXT,

            trailing_price TEXT,

            estimated_realized_pnl TEXT NOT NULL
                DEFAULT '0',

            confirmed_realized_pnl TEXT,

            confirmed_fees TEXT,

            entry_order_terminal INTEGER NOT NULL
                DEFAULT 0,

            status TEXT NOT NULL,

            source TEXT NOT NULL,

            created_at REAL NOT NULL,

            updated_at REAL NOT NULL,

            closed_at REAL
        );

        CREATE INDEX IF NOT EXISTS
        unit13_active_lot_index

        ON unit13_lots (

            account_id,

            order_symbol,

            direction,

            status
        );

        CREATE TABLE IF NOT EXISTS unit13_orders (

            client_order_id TEXT PRIMARY KEY,

            lot_id TEXT NOT NULL,

            account_id TEXT NOT NULL,

            order_symbol TEXT NOT NULL,

            direction TEXT NOT NULL,

            stage TEXT NOT NULL,

            requested_quantity TEXT NOT NULL,

            confirmed_quantity TEXT NOT NULL
                DEFAULT '0',

            accounted_quantity TEXT NOT NULL
                DEFAULT '0',

            average_fill_price TEXT,

            exchange_order_id TEXT,

            status TEXT NOT NULL,

            request_payload TEXT NOT NULL,

            exchange_response TEXT,

            last_error TEXT,

            created_at REAL NOT NULL,

            updated_at REAL NOT NULL,

            FOREIGN KEY (lot_id)

                REFERENCES unit13_lots(lot_id)
        );

        CREATE INDEX IF NOT EXISTS
        unit13_pending_order_index

        ON unit13_orders (

            account_id,

            order_symbol,

            direction,

            status
        );

        CREATE TABLE IF NOT EXISTS
        unit13_external_movements (

            movement_id TEXT PRIMARY KEY,

            lot_id TEXT NOT NULL,

            account_id TEXT NOT NULL,

            movement_type TEXT NOT NULL,

            quantity TEXT NOT NULL,

            execution_price TEXT,

            source_transaction_id TEXT,

            created_at REAL NOT NULL,

            FOREIGN KEY (lot_id)

                REFERENCES unit13_lots(lot_id)
        );

        CREATE TABLE IF NOT EXISTS unit13_events (

            event_id INTEGER PRIMARY KEY
                AUTOINCREMENT,

            lot_id TEXT NOT NULL,

            event_type TEXT NOT NULL,

            event_data TEXT,

            created_at REAL NOT NULL
        );
        """
    )

    db.commit()

    return db


# ============================================================
# 13.4 PERSISTENT LOT ACCESS
# ============================================================

def unit_13_get_lot(lot_id):

    db = unit_13_db()

    try:

        row = db.execute(
            """
            SELECT *

            FROM unit13_lots

            WHERE lot_id = ?
            """,

            (lot_id,)
        ).fetchone()

        return dict(row) if row else None

    finally:

        db.close()


def unit_13_active_lots(
    account_id,
    order_symbol=None,
    direction=None
):

    conditions = [

        "account_id = ?",

        "status IN ('ACTIVE', 'SUSPENDED')"
    ]

    parameters = [account_id]

    if order_symbol is not None:

        conditions.append(
            "order_symbol = ?"
        )

        parameters.append(
            order_symbol
        )

    if direction is not None:

        conditions.append(
            "direction = ?"
        )

        parameters.append(
            direction
        )

    sql = (

        "SELECT * FROM unit13_lots WHERE "

        + " AND ".join(conditions)

        + " ORDER BY created_at, lot_id"
    )

    db = unit_13_db()

    try:

        rows = db.execute(

            sql,

            parameters

        ).fetchall()

        return [

            dict(row)

            for row in rows
        ]

    finally:

        db.close()


def unit_13_event(
    db,
    lot_id,
    event_type,
    event_data=None
):

    db.execute(
        """
        INSERT INTO unit13_events (

            lot_id,

            event_type,

            event_data,

            created_at
        )

        VALUES (?, ?, ?, ?)
        """,

        (

            lot_id,

            event_type,

            unit_13_json(event_data),

            unit_13_now()
        )
    )


# ============================================================
# 13.5 ACCEPTED TP CONFIGURATION
#
# USE ACCEPTED VALUES.
#
# NO DIRECT ACCEPTANCE OF UNVALIDATED
# RENDER TP INPUT.
#
# UNIT 8 OWNS ACCEPTANCE AND REJECTION.
# ============================================================

def unit_13_tp_configuration(config):

    strategy = config.get(
        "strategy", {}
    )

    allocation = (

        strategy.get(
            "tp_allocation_percent"
        )

        or strategy.get(
            "tp_allocation"
        )

        or {}
    )

    floors = (

        strategy.get(
            "accepted_tp_roi"
        )

        or strategy.get(
            "tp_net_roi_floor_percent"
        )

        or {}
    )

    pct1 = unit_13_v4_D(

        allocation.get(

            "TP1",

            allocation.get(

                "tp1_percent",

                strategy.get(
                    "tp1_allocation_percent",
                    10
                )
            )
        )
    )

    pct2 = unit_13_v4_D(

        allocation.get(

            "TP2",

            allocation.get(

                "tp2_percent",

                strategy.get(
                    "tp2_allocation_percent",
                    20
                )
            )
        )
    )

    pct3 = (

        Decimal("100")

        - pct1

        - pct2
    )

    if pct3 <= 0:

        raise ValueError(
            "INVALID TP ALLOCATION"
        )

    floor1 = unit_13_v4_D(

        floors.get(

            "TP1",

            floors.get(

                "tp1",

                strategy.get(
                    "tp1_net_roi_floor_percent",
                    20
                )
            )
        )
    )

    floor2 = unit_13_v4_D(

        floors.get(

            "TP2",

            floors.get(

                "tp2",

                strategy.get(
                    "tp2_net_roi_floor_percent",
                    40
                )
            )
        )
    )

    if floor2 <= floor1:

        raise ValueError(
            "INVALID ACCEPTED TP ROI FLOORS"
        )

    return {

        "tp1_percent":
            pct1,

        "tp2_percent":
            pct2,

        "tp3_percent":
            pct3,

        "tp1_floor":
            floor1,

        "tp2_floor":
            floor2,
    }


# ============================================================
# 13.6 INDEPENDENT CONTRACT DETAILS
#
# EACH LOT USES ITS OWN MARKET SYMBOL.
#
# NO DEPENDENCY ON THE CURRENT
# ENTRY CANDIDATE SYMBOL.
# ============================================================

def unit_13_contract_details(
    market_symbol,
    contract=None
):

    if contract is None:

        contract = (
            unit_8_contract_specifications(
                market_symbol
            )
        )

    reported_symbol = (

        contract.get("market_symbol")

        or contract.get("symbol")
    )

    if reported_symbol != market_symbol:

        raise ValueError(
            "LOT CONTRACT SYMBOL CONFLICT"
        )

    return {

        "quantity_step":

            unit_13_v4_D(

                contract["quantity_step"]
            ),

        "minimum_quantity":

            unit_13_v4_D(

                contract["minimum_quantity"]
            ),

        "price_step":

            unit_13_v4_D(

                contract["price_step"]
            ),

        "contract_multiplier":

            unit_13_v4_D(

                contract.get(
                    "contract_multiplier",
                    1
                )
            ),

        "minimum_notional":

            unit_13_v4_D(

                contract.get(
                    "minimum_notional",
                    0
                ),

                allow_zero=True
            ),
    }


# ============================================================
# 13.7 ACTUAL REMAINING LOT QUANTITY
#
# REMAINING =
#
# CONFIRMED ORIGINAL FILLS
# + CONFIRMED RESTORATIONS
# - CONFIRMED TP CLOSES
# - CONFIRMED EXTERNAL CLOSES
#
# NEVER USE CUMULATIVE EXCHANGE SIZE
# AS THE INDEPENDENT LOT SIZE.
# ============================================================

def unit_13_remaining_quantity(
    original_quantity,
    tp_closed_quantity=0,
    external_closed_quantity=0,
    restored_quantity=0
):

    D = unit_13_v4_D

    original = D(

        original_quantity,

        allow_zero=True
    )

    tp_closed = D(

        tp_closed_quantity,

        allow_zero=True
    )

    external_closed = D(

        external_closed_quantity,

        allow_zero=True
    )

    restored = D(

        restored_quantity,

        allow_zero=True
    )

    remaining = (

        original

        + restored

        - tp_closed

        - external_closed
    )

    if remaining < 0:

        raise ValueError(
            "LOT QUANTITY ACCOUNTING CONFLICT"
        )

    return remaining


# ============================================================
# 13.8 REGISTER INDEPENDENT CONFIRMED LOT
#
# E0 FROM UNIT 12.
#
# B1-B5 FROM UNIT 14.
#
# NO REQUESTED QUANTITY SUBSTITUTION.
# NO MARK PRICE SUBSTITUTION.
#
# SAME LOT ID UPDATES THE EXISTING LOT.
# ============================================================

def unit_13_register_lot(
    config,
    handover,
    contract=None
):

    if handover.get(
        "fill_confirmed"
    ) is not True:

        raise ValueError(
            "ACTUAL LOT FILL REQUIRED"
        )

    lot_id = str(

        handover["lot_id"]
    )

    account_id = handover[
        "account_id"
    ]

    environment = handover[
        "execution_environment"
    ]

    market_symbol = handover[
        "market_symbol"
    ]

    order_symbol = handover[
        "order_symbol"
    ]

    direction = str(

        handover["direction"]

    ).upper()

    position_type = str(

        handover.get(

            "position_type",

            handover.get(
                "entry_type",
                "E0"
            )
        )

    ).upper()

    if direction not in (
        "LONG", "SHORT"
    ):

        raise ValueError(
            "INVALID LOT DIRECTION"
        )

    if position_type not in (
        UNIT_13_POSITION_TYPES
    ):

        raise ValueError(
            "INVALID INDEPENDENT LOT TYPE"
        )

    quantity = unit_13_v4_D(

        handover[
            "confirmed_quantity"
        ]
    )

    entry = unit_13_v4_D(

        handover[
            "entry_price"
        ]
    )

    leverage = unit_13_v4_D(

        handover.get(

            "actual_leverage",

            handover.get(
                "selected_leverage"
            )
        )
    )

    terminal = int(

        handover.get(
            "entry_order_terminal",
            False
        )
    )

    existing = unit_13_get_lot(
        lot_id
    )

    # --------------------------------------------------------
    # EXISTING LOT USES PERSISTED
    # CONTRACT AND TP CONFIGURATION.
    # --------------------------------------------------------

    if existing:

        details = {

            key: Decimal(existing[key])

            for key in (

                "quantity_step",

                "minimum_quantity",

                "price_step",

                "contract_multiplier",

                "minimum_notional"
            )
        }

        tp = {

            key: Decimal(existing[key])

            for key in (

                "tp1_percent",

                "tp2_percent",

                "tp3_percent",

                "tp1_floor",

                "tp2_floor"
            )
        }

    else:

        details = unit_13_contract_details(

            market_symbol,

            contract
        )

        tp = unit_13_tp_configuration(
            config
        )

    q1, q2, q3 = unit_13_v4_allocation(

        quantity,

        details["quantity_step"],

        tp["tp1_percent"],

        tp["tp2_percent"],

        details["minimum_quantity"]
    )

    db = unit_13_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        row = db.execute(
            """
            SELECT *

            FROM unit13_lots

            WHERE lot_id = ?
            """,

            (lot_id,)
        ).fetchone()

        now = unit_13_now()

        if row:

            old = dict(row)

            identity = {

                "account_id":
                    account_id,

                "execution_environment":
                    environment,

                "market_symbol":
                    market_symbol,

                "order_symbol":
                    order_symbol,

                "direction":
                    direction,

                "position_type":
                    position_type,
            }

            for key, value in identity.items():

                if old[key] != value:

                    raise ValueError(

                        "LOT IDENTITY CONFLICT: "

                        + key
                    )

            old_quantity = Decimal(

                old["original_quantity"]
            )

            # Ignore stale cumulative fill snapshots.

            if quantity < old_quantity:

                db.commit()

                return old

            # Do not resurrect completed lots
            # from historical Unit 12 handovers.

            if old["status"] == "CLOSED":

                if quantity > old_quantity:

                    unit_13_event(

                        db,

                        lot_id,

                        "LATE_FILL_AFTER_LOT_CLOSE",

                        {

                            "old_quantity":
                                old_quantity,

                            "new_quantity":
                                quantity,
                        }
                    )

                db.commit()

                return old

            # Preserve TP allocations after
            # execution has already started.

            execution_started = (

                Decimal(
                    old["tp_closed_quantity"]
                ) > 0

                or Decimal(
                    old["external_closed_quantity"]
                ) > 0

                or old["tp1_completed"]

                or old["tp2_completed"]
            )

            if execution_started:

                q1 = Decimal(
                    old["tp1_quantity"]
                )

                q2 = Decimal(
                    old["tp2_quantity"]
                )

                q3 = max(

                    Decimal("0"),

                    quantity - q1 - q2
                )

            remaining = (
                unit_13_remaining_quantity(

                    quantity,

                    old["tp_closed_quantity"],

                    old["external_closed_quantity"],

                    old["restored_quantity"]
                )
            )

            changed = (

                quantity != old_quantity

                or entry != Decimal(
                    old["entry_price"]
                )

                or terminal > old[
                    "entry_order_terminal"
                ]
            )

            if changed:

                db.execute(
                    """
                    UPDATE unit13_lots

                    SET

                        original_quantity = ?,

                        remaining_quantity = ?,

                        entry_price = ?,

                        tp1_quantity = ?,

                        tp2_quantity = ?,

                        tp3_quantity = ?,

                        entry_order_terminal = ?,

                        updated_at = ?

                    WHERE lot_id = ?
                    """,

                    (

                        unit_13_amount(quantity),

                        unit_13_amount(remaining),

                        unit_13_amount(entry),

                        unit_13_amount(q1),

                        unit_13_amount(q2),

                        unit_13_amount(q3),

                        max(

                            terminal,

                            old["entry_order_terminal"]
                        ),

                        now,

                        lot_id
                    )
                )

                unit_13_event(

                    db,

                    lot_id,

                    "CUMULATIVE_FILL_UPDATED",

                    {

                        "original_quantity":
                            quantity,

                        "remaining_quantity":
                            remaining,

                        "entry_price":
                            entry,
                    }
                )

        else:

            values = {

                "lot_id":
                    lot_id,

                "account_id":
                    account_id,

                "execution_environment":
                    environment,

                "market_symbol":
                    market_symbol,

                "order_symbol":
                    order_symbol,

                "direction":
                    direction,

                "position_type":
                    position_type,

                "parent_cycle_id":

                    handover.get(
                        "parent_cycle_id"
                    ),

                "source_transaction_id":

                    handover.get(
                        "transaction_id"
                    ),

                "source_order_id":

                    handover.get(
                        "exchange_order_id"
                    ),

                "exchange_position_id":

                    handover.get(
                        "exchange_position_id"
                    ),

                "entry_price":
                    unit_13_amount(entry),

                "original_quantity":
                    unit_13_amount(quantity),

                "remaining_quantity":
                    unit_13_amount(quantity),

                "leverage":
                    unit_13_amount(leverage),

                "tp1_quantity":
                    unit_13_amount(q1),

                "tp2_quantity":
                    unit_13_amount(q2),

                "tp3_quantity":
                    unit_13_amount(q3),

                "entry_order_terminal":
                    terminal,

                "status":
                    "ACTIVE",

                "source":

                    handover.get(

                        "source",

                        "CONFIRMED_EXCHANGE_FILL"
                    ),

                "created_at":
                    now,

                "updated_at":
                    now,
            }

            values.update({

                key: unit_13_amount(value)

                for key, value in details.items()
            })

            values.update({

                key: unit_13_amount(value)

                for key, value in tp.items()
            })

            columns = tuple(
                values.keys()
            )

            placeholders = ",".join(

                "?"

                for _ in columns
            )

            db.execute(

                "INSERT INTO unit13_lots ("

                + ",".join(columns)

                + ") VALUES ("

                + placeholders

                + ")",

                tuple(

                    values[key]

                    for key in columns
                )
            )

            unit_13_event(

                db,

                lot_id,

                "INDEPENDENT_LOT_REGISTERED",

                {

                    "position_type":
                        position_type,

                    "quantity":
                        quantity,

                    "entry_price":
                        entry,

                    "tp1_quantity":
                        q1,

                    "tp2_quantity":
                        q2,

                    "tp3_quantity":
                        q3,
                }
            )

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()

    return unit_13_get_lot(
        lot_id
    )


# ============================================================
# 13.9 UNIT 12 CONFIRMED E0 HANDOVER
#
# HISTORICAL RECORDS ARE NOT AUTOMATICALLY
# ASSUMED TO BE ACTIVE POSITIONS.
#
# EXISTING REGISTERED LOTS ARE UPDATED.
#
# NEW LOTS REQUIRE CURRENT OWNERSHIP
# ESTABLISHED BY THE MANAGEMENT SCAN.
# ============================================================

def unit_13_import_entry_fills(
    config,
    unit_12_result,
    active_lot_ids=None,
    contracts=None
):

    contracts = contracts or {}

    active_lot_ids = set(
        active_lot_ids or []
    )

    imported = []

    errors = []

    handovers = (

        unit_12_result.get(
            "confirmed_fill_handovers"
        )

        or []
    )

    for handover in handovers:

        lot_id = handover.get(
            "lot_id"
        )

        existing = unit_13_get_lot(
            lot_id
        )

        if (

            existing is None

            and lot_id not in active_lot_ids
        ):

            continue

        try:

            market_symbol = handover[
                "market_symbol"
            ]

            lot = unit_13_register_lot(

                config,

                handover,

                contracts.get(
                    market_symbol
                )
            )

            imported.append(lot)

        except Exception as exc:

            errors.append({

                "lot_id":
                    lot_id,

                "error":
                    str(exc),
            })

    return {

        "imported_lots":
            imported,

        "import_errors":
            errors,
    }


# ============================================================
# 13.10 UNIT 14 INDEPENDENT BACKUP HANDOVER
#
# EACH BACKUP HAS ITS OWN LOT ID.
#
# NO MERGING B1 WITH E0.
# NO MERGING B2 WITH B1.
# NO MERGING B3 WITH B2.
# NO MERGING B4 WITH B3.
# NO MERGING B5 WITH B4.
# ============================================================

def unit_13_register_backup_fill(
    config,
    handover,
    contract=None
):

    position_type = str(

        handover.get(

            "position_type",

            handover.get(
                "entry_type",
                ""
            )
        )

    ).upper()

    if position_type not in (

        "B1",

        "B2",

        "B3",

        "B4",

        "B5"
    ):

        raise ValueError(
            "INVALID BACKUP LOT TYPE"
        )

    if not handover.get(
        "parent_cycle_id"
    ):

        raise ValueError(
            "BACKUP PARENT CYCLE UNAVAILABLE"
        )

    return unit_13_register_lot(

        config,

        handover,

        contract
    )


# ============================================================
# 13.11 CONFIRMED EXTERNAL LOT MOVEMENTS
#
# UNIT 14 HEDGE CLOSE:
# REDUCE ORIGINAL LOT REMAINING QUANTITY.
#
# UNIT 14 RECOVERY OPEN:
# RESTORE CONFIRMED LOT QUANTITY.
#
# MOVEMENT ID MUST IDENTIFY THE
# ACTUAL INCREMENTAL CONFIRMED FILL.
#
# SAME MOVEMENT CANNOT BE COUNTED TWICE.
# ============================================================

def unit_13_apply_external_movement(
    lot_id,
    movement_id,
    movement_type,
    quantity,
    execution_price=None,
    source_transaction_id=None
):

    movement_type = str(
        movement_type
    ).upper()

    if movement_type not in (

        "HEDGE_CLOSE",

        "RECOVERY_OPEN",

        "EXTERNAL_CLOSE"
    ):

        raise ValueError(
            "INVALID LOT MOVEMENT"
        )

    quantity = unit_13_v4_D(
        quantity
    )

    db = unit_13_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        existing = db.execute(
            """
            SELECT *

            FROM unit13_external_movements

            WHERE movement_id = ?
            """,

            (movement_id,)
        ).fetchone()

        if existing:

            if (

                existing["lot_id"] != lot_id

                or existing["movement_type"]
                != movement_type

                or Decimal(
                    existing["quantity"]
                ) != quantity
            ):

                raise ValueError(
                    "MOVEMENT ID CONFLICT"
                )

            db.commit()

            return unit_13_get_lot(
                lot_id
            )

        row = db.execute(
            """
            SELECT *

            FROM unit13_lots

            WHERE lot_id = ?
            """,

            (lot_id,)
        ).fetchone()

        if row is None:

            raise ValueError(
                "MOVEMENT LOT NOT FOUND"
            )

        lot = dict(row)

        if lot["status"] == "CLOSED":

            raise ValueError(
                "MOVEMENT TARGET LOT CLOSED"
            )

        external_closed = Decimal(

            lot["external_closed_quantity"]
        )

        restored = Decimal(

            lot["restored_quantity"]
        )

        if movement_type in (

            "HEDGE_CLOSE",

            "EXTERNAL_CLOSE"
        ):

            external_closed += quantity

        else:

            restored += quantity

        remaining = (
            unit_13_remaining_quantity(

                lot["original_quantity"],

                lot["tp_closed_quantity"],

                external_closed,

                restored
            )
        )

        now = unit_13_now()

        status = "ACTIVE"

        closed_at = None

        if remaining == 0:

            if movement_type == "HEDGE_CLOSE":

                status = "SUSPENDED"

            else:

                status = "CLOSED"

                closed_at = now

        db.execute(
            """
            INSERT INTO
            unit13_external_movements (

                movement_id,

                lot_id,

                account_id,

                movement_type,

                quantity,

                execution_price,

                source_transaction_id,

                created_at
            )

            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,

            (

                movement_id,

                lot_id,

                lot["account_id"],

                movement_type,

                unit_13_amount(quantity),

                (

                    unit_13_amount(
                        execution_price
                    )

                    if execution_price is not None

                    else None
                ),

                source_transaction_id,

                now
            )
        )

        db.execute(
            """
            UPDATE unit13_lots

            SET

                external_closed_quantity = ?,

                restored_quantity = ?,

                remaining_quantity = ?,

                status = ?,

                updated_at = ?,

                closed_at = ?

            WHERE lot_id = ?
            """,

            (

                unit_13_amount(
                    external_closed
                ),

                unit_13_amount(restored),

                unit_13_amount(remaining),

                status,

                now,

                closed_at,

                lot_id
            )
        )

        unit_13_event(

            db,

            lot_id,

            movement_type,

            {

                "movement_id":
                    movement_id,

                "quantity":
                    quantity,

                "remaining_quantity":
                    remaining,
            }
        )

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()

    return unit_13_get_lot(
        lot_id
    )


# ============================================================
# 13.12 PENDING TP ORDER ACCOUNTING
#
# PERSISTENT RESERVATIONS ARE USED TO
# PREVENT DUPLICATE CLOSE ORDERS.
#
# NO AVAILABLE BALANCE DEPENDENCY.
# ============================================================

def unit_13_pending_orders(
    account_id,
    order_symbol=None,
    direction=None,
    lot_id=None
):

    conditions = [

        "account_id = ?",

        """

        status IN (

            'SUBMITTING',

            'ACK_UNKNOWN',

            'ACKNOWLEDGED',

            'PARTIALLY_FILLED'
        )

        """
    ]

    parameters = [account_id]

    for key, value in (

        ("order_symbol", order_symbol),

        ("direction", direction),

        ("lot_id", lot_id)
    ):

        if value is not None:

            conditions.append(
                key + " = ?"
            )

            parameters.append(value)

    sql = (

        "SELECT * FROM unit13_orders WHERE "

        + " AND ".join(conditions)

        + " ORDER BY created_at"
    )

    db = unit_13_db()

    try:

        rows = db.execute(

            sql,

            parameters

        ).fetchall()

        return [

            dict(row)

            for row in rows
        ]

    finally:

        db.close()


def unit_13_pending_close_quantity(
    account_id,
    order_symbol,
    direction,
    lot_id=None
):

    pending = unit_13_pending_orders(

        account_id,

        order_symbol,

        direction,

        lot_id
    )

    reserved = Decimal("0")

    for order in pending:

        requested = Decimal(

            order["requested_quantity"]
        )

        confirmed = Decimal(

            order["confirmed_quantity"]
        )

        reserved += max(

            Decimal("0"),

            requested - confirmed
        )

    return reserved


# ============================================================
# 13.13 INDEPENDENT ACTIVE POSITION SELECTION
#
# SELECT ACTUAL ACCOUNT POSITION BY:
#
# ACCOUNT
# SYMBOL
# DIRECTION
#
# NEVER BY THE CURRENT ENTRY SIGNAL.
# ============================================================

def unit_13_select_active_position(
    position_snapshot,
    account_id,
    order_symbol,
    direction
):

    if position_snapshot.get(
        "positions_received"
    ) is not True:

        raise ValueError(
            "EXCHANGE POSITION STATE UNAVAILABLE"
        )

    if position_snapshot.get(
        "account_id"
    ) != account_id:

        raise ValueError(
            "POSITION ACCOUNT CONFLICT"
        )

    positions = position_snapshot.get(

        "open_positions",

        []
    )

    selected = []

    for position in positions:

        symbol = (

            position.get("order_symbol")

            or position.get("symbol")
        )

        side = str(

            position.get(

                "direction",

                position.get("side", "")
            )

        ).upper()

        if symbol != order_symbol:

            continue

        if side != direction:

            continue

        quantity = unit_13_v4_D(

            position["size"],

            allow_zero=True
        )

        if quantity > 0:

            selected.append(position)

    if not selected:

        return None

    if len(selected) != 1:

        raise ValueError(
            "MULTIPLE MATCHING EXCHANGE POSITIONS"
        )

    return selected[0]


# ============================================================
# 13.14 INDEPENDENT LOT EXECUTABLE CAPACITY
#
# LOT REMAINING QUANTITY IS INDEPENDENT.
#
# ACTUAL EXCHANGE SIZE IS ONLY THE
# PHYSICAL CLOSING CAPACITY.
#
# DO NOT CLOSE QUANTITY OWNED BY
# ANOTHER INDEPENDENT LOT.
# ============================================================

def unit_13_lot_close_capacity(
    lot,
    position_snapshot,
    external_pending_quantity=0
):

    D = unit_13_v4_D

    remaining = D(

        lot["remaining_quantity"],

        allow_zero=True
    )

    position = (
        unit_13_select_active_position(

            position_snapshot,

            lot["account_id"],

            lot["order_symbol"],

            lot["direction"]
        )
    )

    exchange_size = (

        D(

            position["size"],

            allow_zero=True
        )

        if position is not None

        else Decimal("0")
    )

    all_lots = unit_13_active_lots(

        lot["account_id"],

        lot["order_symbol"],

        lot["direction"]
    )

    total_owned = sum(

        (

            Decimal(
                item["remaining_quantity"]
            )

            for item in all_lots
        ),

        Decimal("0")
    )

    total_pending = (
        unit_13_pending_close_quantity(

            lot["account_id"],

            lot["order_symbol"],

            lot["direction"]
        )
    )

    lot_pending = (
        unit_13_pending_close_quantity(

            lot["account_id"],

            lot["order_symbol"],

            lot["direction"],

            lot["lot_id"]
        )
    )

    external_pending = D(

        external_pending_quantity,

        allow_zero=True
    )

    exchange_available = max(

        Decimal("0"),

        exchange_size

        - total_pending

        - external_pending
    )

    lot_available = max(

        Decimal("0"),

        remaining - lot_pending
    )

    ownership_shortfall = max(

        Decimal("0"),

        total_owned - exchange_size
    )

    # An unexplained ownership shortfall
    # must not be assigned arbitrarily
    # to E0 or any backup lot.

    executable = (

        min(

            exchange_available,

            lot_available
        )

        if ownership_shortfall == 0

        else Decimal("0")
    )

    executable = unit_13_floor(

        executable,

        lot["quantity_step"]
    )

    return {

        "lot_id":

            lot["lot_id"],

        "position_type":

            lot["position_type"],

        "lot_remaining_quantity":
            remaining,

        "exchange_position_quantity":
            exchange_size,

        "total_owned_quantity":
            total_owned,

        "ownership_shortfall":
            ownership_shortfall,

        "unassigned_exchange_quantity":

            max(

                Decimal("0"),

                exchange_size - total_owned
            ),

        "total_pending_close_quantity":
            total_pending,

        "lot_pending_close_quantity":
            lot_pending,

        "external_pending_quantity":
            external_pending,

        "executable_close_quantity":
            executable,

        "exchange_position":
            position,

        "reason":

            "OWNERSHIP_RECONCILIATION_REQUIRED"

            if ownership_shortfall > 0

            else "CAPACITY_CALCULATED",
    }


# ============================================================
# 13.15 INDEPENDENT LOT REPORT
# ============================================================

def unit_13_lot_report(lot):

    log("-" * 72)

    fields = (

        ("LOT ID", "lot_id"),

        ("POSITION TYPE", "position_type"),

        ("MARKET SYMBOL", "market_symbol"),

        ("ORDER SYMBOL", "order_symbol"),

        ("DIRECTION", "direction"),

        ("ENTRY PRICE", "entry_price"),

        ("ORIGINAL QUANTITY", "original_quantity"),

        ("REMAINING QUANTITY", "remaining_quantity"),

        ("LEVERAGE", "leverage"),

        ("TP1 QUANTITY", "tp1_quantity"),

        ("TP2 QUANTITY", "tp2_quantity"),

        ("TP3 QUANTITY", "tp3_quantity"),

        ("TP1 FILLED", "tp1_filled"),

        ("TP2 FILLED", "tp2_filled"),

        ("TP3 FILLED", "tp3_filled"),

        ("TP1 COMPLETED", "tp1_completed"),

        ("TP2 COMPLETED", "tp2_completed"),

        ("BREAK EVEN ARMED", "break_even_armed"),

        ("TP3 ARMED", "tp3_armed"),

        ("STATUS", "status"),
    )

    for label, key in fields:

        log(

            "UNIT 13 "

            + label

            + " = "

            + str(lot.get(key))
        )


# ============================================================
# END UNIT 13 V11
# PART 1 OF 3
#
# INDEPENDENT E0 AND B1-B5 LOTS.
# PERSISTENT ACTUAL FILL ACCOUNTING.
# INDEPENDENT TP ALLOCATION.
# INDEPENDENT ACTIVE POSITION SELECTION.
# IDEMPOTENT EXTERNAL MOVEMENT ACCOUNTING.
#
# PART 2 STARTS AT ZERO INDENTATION.
# ============================================================


# ============================================================
# START UNIT 13 V11
# PART 2 OF 3
#
# INDEPENDENT TP1 / TP2 / TP3
# DYNAMIC BREAK EVEN
# DYNAMIC ATR TRAILING PROFIT
# INCLUSIVE PRICE TRIGGERS
#
# ZERO INDENTATION
# ============================================================

UNIT_13_DEFAULT_TAKER_FEE = Decimal("0.0008")

UNIT_13_DEFAULT_TRAILING_ATR = Decimal("1")

UNIT_13_DEFAULT_BREAK_EVEN_ATR = Decimal("0")

UNIT_13_TP_STAGES = (

    "TP1",

    "TP2",

    "TP3",

    "BREAK_EVEN",
)


# ============================================================
# 13.16 INDEPENDENT SIGNED DECIMAL
# ============================================================

def unit_13_signed_decimal(
    value,
    name="NUMBER"
):

    if value is None or isinstance(value, bool):

        raise ValueError(
            name + " UNAVAILABLE"
        )

    number = Decimal(str(value))

    if not number.is_finite():

        raise ValueError(
            name + " NOT FINITE"
        )

    return number


# ============================================================
# 13.17 PRICE ROUNDING
#
# LONG PROFIT TARGET:
# ROUND UP.
#
# SHORT PROFIT TARGET:
# ROUND DOWN.
# ============================================================

def unit_13_round_target_price(
    price,
    price_step,
    direction
):

    price = unit_13_v4_D(price)

    step = unit_13_v4_D(price_step)

    direction = str(direction).upper()

    if direction == "LONG":

        result = unit_13_ceil(
            price,
            step
        )

    elif direction == "SHORT":

        result = unit_13_floor(
            price,
            step
        )

    else:

        raise ValueError(
            "INVALID TARGET DIRECTION"
        )

    if result <= 0:

        raise ValueError(
            "TARGET PRICE NOT EXECUTABLE"
        )

    return result


# ============================================================
# 13.18 FEE CONFIGURATION
#
# NO FEE COVERAGE ENTRY RESTRICTION.
#
# FEES ARE USED FOR PROFIT ACCOUNTING.
#
# MANAGEMENT CONTINUES REGARDLESS
# OF SIGNAL_FEE_COVERAGE_ENABLED.
# ============================================================

def unit_13_fee_configuration(
    config,
    contract=None
):

    strategy = config.get(
        "strategy", {}
    )

    contract = contract or {}

    rate = contract.get(
        "taker_fee_rate"
    )

    source = "CONTRACT_FEE_RATE"

    if rate is None:

        percent = strategy.get(

            "futures_taker_fee_percent",

            "0.08"
        )

        rate = (

            unit_13_v4_D(

                percent,

                allow_zero=True
            )

            / Decimal("100")
        )

        source = "CONFIGURED_FEE_ESTIMATE"

    rate = unit_13_v4_D(

        rate,

        allow_zero=True
    )

    if rate >= 1:

        raise ValueError(
            "INVALID FEE RATE"
        )

    return {

        "entry_fee_rate":
            rate,

        "exit_fee_rate":
            rate,

        "round_trip_fee_rate":
            rate * 2,

        "fee_source":
            source,

        "fees_estimated":
            True,
    }


# ============================================================
# 13.19 INDEPENDENT LOT GROSS PNL
#
# USE INDEPENDENT ENTRY PRICE.
#
# NEVER USE AGGREGATE EXCHANGE
# AVERAGE ENTRY FOR BACKUP LOTS.
# ============================================================

def unit_13_gross_pnl(
    direction,
    entry_price,
    exit_price,
    quantity,
    contract_multiplier=1
):

    D = unit_13_v4_D

    entry = D(entry_price)

    exit_price = D(exit_price)

    quantity = D(

        quantity,

        allow_zero=True
    )

    multiplier = D(
        contract_multiplier
    )

    if direction == "LONG":

        movement = exit_price - entry

    elif direction == "SHORT":

        movement = entry - exit_price

    else:

        raise ValueError(
            "INVALID PNL DIRECTION"
        )

    return (

        movement

        * quantity

        * multiplier
    )


# ============================================================
# 13.20 INDEPENDENT LOT FEE ESTIMATE
#
# ENTRY AND EXIT NOTIONALS
# ARE CALCULATED SEPARATELY.
# ============================================================

def unit_13_estimated_fees(
    entry_price,
    exit_price,
    quantity,
    contract_multiplier,
    entry_fee_rate,
    exit_fee_rate
):

    D = unit_13_v4_D

    entry = D(entry_price)

    exit_price = D(exit_price)

    quantity = D(

        quantity,

        allow_zero=True
    )

    multiplier = D(
        contract_multiplier
    )

    entry_rate = D(

        entry_fee_rate,

        allow_zero=True
    )

    exit_rate = D(

        exit_fee_rate,

        allow_zero=True
    )

    entry_fee = (

        entry

        * quantity

        * multiplier

        * entry_rate
    )

    exit_fee = (

        exit_price

        * quantity

        * multiplier

        * exit_rate
    )

    return {

        "entry_fee":
            entry_fee,

        "exit_fee":
            exit_fee,

        "total_fee":

            entry_fee + exit_fee,
    }


# ============================================================
# 13.21 INDEPENDENT NET PROFIT
# ============================================================

def unit_13_net_pnl(
    direction,
    entry_price,
    exit_price,
    quantity,
    contract_multiplier,
    entry_fee_rate,
    exit_fee_rate
):

    gross = unit_13_gross_pnl(

        direction,

        entry_price,

        exit_price,

        quantity,

        contract_multiplier
    )

    fees = unit_13_estimated_fees(

        entry_price,

        exit_price,

        quantity,

        contract_multiplier,

        entry_fee_rate,

        exit_fee_rate
    )

    return {

        "gross_pnl":
            gross,

        "estimated_entry_fee":

            fees["entry_fee"],

        "estimated_exit_fee":

            fees["exit_fee"],

        "estimated_total_fee":

            fees["total_fee"],

        "estimated_net_pnl":

            gross - fees["total_fee"],

        "pnl_source":
            "INDEPENDENT_LOT_ESTIMATE",
    }


# ============================================================
# 13.22 INDEPENDENT NET ROI
#
# ROI IS BASED ON ESTIMATED ENTRY MARGIN.
#
# ACTUAL EXCHANGE MARGIN MAY DIFFER.
# ============================================================

def unit_13_net_roi(
    direction,
    entry_price,
    exit_price,
    leverage,
    entry_fee_rate,
    exit_fee_rate
):

    D = unit_13_v4_D

    entry = D(entry_price)

    leverage = D(leverage)

    pnl = unit_13_net_pnl(

        direction,

        entry,

        exit_price,

        Decimal("1"),

        Decimal("1"),

        entry_fee_rate,

        exit_fee_rate
    )

    entry_margin = (

        entry / leverage
    )

    return (

        pnl["estimated_net_pnl"]

        / entry_margin

        * Decimal("100")
    )


# ============================================================
# 13.23 EXACT NET ROI TARGET
#
# LONG:
#
# EXIT =
# ENTRY * (1 + ENTRY_FEE + ROI/LEVERAGE)
# / (1 - EXIT_FEE)
#
# SHORT:
#
# EXIT =
# ENTRY * (1 - ENTRY_FEE - ROI/LEVERAGE)
# / (1 + EXIT_FEE)
#
# ROI CONVERTED FROM PERCENT.
# ============================================================

def unit_13_net_roi_target(
    direction,
    entry_price,
    leverage,
    roi_percent,
    price_step,
    entry_fee_rate,
    exit_fee_rate
):

    D = unit_13_v4_D

    entry = D(entry_price)

    leverage = D(leverage)

    roi = D(

        roi_percent,

        allow_zero=True
    )

    entry_fee = D(

        entry_fee_rate,

        allow_zero=True
    )

    exit_fee = D(

        exit_fee_rate,

        allow_zero=True
    )

    if entry_fee >= 1 or exit_fee >= 1:

        raise ValueError(
            "INVALID FEE CONFIGURATION"
        )

    required_move = (

        roi

        / Decimal("100")

        / leverage
    )

    if direction == "LONG":

        raw_target = (

            entry

            * (

                Decimal("1")

                + entry_fee

                + required_move
            )

            / (

                Decimal("1")

                - exit_fee
            )
        )

    elif direction == "SHORT":

        raw_target = (

            entry

            * (

                Decimal("1")

                - entry_fee

                - required_move
            )

            / (

                Decimal("1")

                + exit_fee
            )
        )

    else:

        raise ValueError(
            "INVALID TP DIRECTION"
        )

    if raw_target <= 0:

        raise ValueError(
            "NET ROI TARGET UNREACHABLE"
        )

    return unit_13_round_target_price(

        raw_target,

        price_step,

        direction
    )


# ============================================================
# 13.24 INDEPENDENT TP1 AND TP2 TARGETS
#
# EACH LOT USES ITS OWN:
#
# ENTRY PRICE
# LEVERAGE
# ACCEPTED TP FLOORS
# PRICE PRECISION
# ============================================================

def unit_13_tp_targets(
    lot,
    fees
):

    direction = lot["direction"]

    entry = lot["entry_price"]

    leverage = lot["leverage"]

    step = Decimal(
        lot["price_step"]
    )

    targets = {}

    errors = {}

    for stage, floor_key in (

        ("TP1", "tp1_floor"),

        ("TP2", "tp2_floor")
    ):

        try:

            targets[stage] = (

                unit_13_net_roi_target(

                    direction,

                    entry,

                    leverage,

                    lot[floor_key],

                    step,

                    fees["entry_fee_rate"],

                    fees["exit_fee_rate"]
                )
            )

        except Exception as exc:

            targets[stage] = None

            errors[stage] = str(exc)

    tp1 = targets["TP1"]

    tp2 = targets["TP2"]

    # Ensure distinct TP targets
    # where price precision permits.

    if tp1 is not None and tp2 is not None:

        if direction == "LONG":

            tp2 = max(

                tp2,

                tp1 + step
            )

        else:

            tp2 = min(

                tp2,

                tp1 - step
            )

            if tp2 <= 0:

                errors["TP2"] = (
                    "TP2 DISTINCT PRICE UNAVAILABLE"
                )

                tp2 = None

    return {

        "tp1_price":
            tp1,

        "tp2_price":
            tp2,

        "tp1_net_roi":

            unit_13_net_roi(

                direction,

                entry,

                tp1,

                leverage,

                fees["entry_fee_rate"],

                fees["exit_fee_rate"]
            )

            if tp1 is not None

            else None,

        "tp2_net_roi":

            unit_13_net_roi(

                direction,

                entry,

                tp2,

                leverage,

                fees["entry_fee_rate"],

                fees["exit_fee_rate"]
            )

            if tp2 is not None

            else None,

        "target_errors":
            errors,
    }


# ============================================================
# 13.25 INCLUSIVE PROFIT TRIGGERS
#
# LONG: MARK >= TARGET.
#
# SHORT: MARK <= TARGET.
#
# NO EXACT PRICE MATCH REQUIREMENT.
# NO PROCESSED-ON-CROSS BLOCKER.
# ============================================================

def unit_13_profit_trigger(
    direction,
    mark_price,
    target_price
):

    if target_price is None:

        return False

    mark = unit_13_v4_D(
        mark_price
    )

    target = unit_13_v4_D(
        target_price
    )

    if direction == "LONG":

        return mark >= target

    if direction == "SHORT":

        return mark <= target

    raise ValueError(
        "INVALID PROFIT TRIGGER DIRECTION"
    )


# ============================================================
# 13.26 INCLUSIVE REVERSAL TRIGGERS
#
# LONG: MARK <= PROTECTION PRICE.
#
# SHORT: MARK >= PROTECTION PRICE.
# ============================================================

def unit_13_reversal_trigger(
    direction,
    mark_price,
    protection_price
):

    if protection_price is None:

        return False

    mark = unit_13_v4_D(
        mark_price
    )

    protection = unit_13_v4_D(
        protection_price
    )

    if direction == "LONG":

        return mark <= protection

    if direction == "SHORT":

        return mark >= protection

    raise ValueError(
        "INVALID REVERSAL DIRECTION"
    )


# ============================================================
# 13.27 REMAINING TP STAGE QUANTITIES
#
# CONFIRMED FILLS ONLY.
#
# NO REQUESTED CLOSE QUANTITY
# IS TREATED AS EXECUTED.
# ============================================================

def unit_13_stage_quantities(
    lot
):

    remaining = Decimal(

        lot["remaining_quantity"]
    )

    tp1_target = Decimal(

        lot["tp1_quantity"]
    )

    tp2_target = Decimal(

        lot["tp2_quantity"]
    )

    tp1_filled = Decimal(

        lot["tp1_filled"]
    )

    tp2_filled = Decimal(

        lot["tp2_filled"]
    )

    tp1_remaining = min(

        remaining,

        max(

            Decimal("0"),

            tp1_target - tp1_filled
        )
    )

    tp2_remaining = min(

        remaining,

        max(

            Decimal("0"),

            tp2_target - tp2_filled
        )
    )

    return {

        "tp1_remaining":
            tp1_remaining,

        "tp2_remaining":
            tp2_remaining,

        "tp3_remaining":
            remaining,

        "break_even_remaining":
            remaining,

        "lot_remaining":
            remaining,
    }


# ============================================================
# 13.28 MINIMUM EXECUTABLE CLOSE QUANTITY
#
# USE CURRENT PRICE AND CONTRACT DETAILS.
#
# NO AVAILABLE ACCOUNT BALANCE CHECK.
# ============================================================

def unit_13_minimum_close_quantity(
    lot,
    mark_price
):

    mark = unit_13_v4_D(
        mark_price
    )

    step = Decimal(

        lot["quantity_step"]
    )

    minimum = Decimal(

        lot["minimum_quantity"]
    )

    minimum_notional = Decimal(

        lot["minimum_notional"]
    )

    multiplier = Decimal(

        lot["contract_multiplier"]
    )

    notional_quantity = (

        minimum_notional

        / (mark * multiplier)

        if minimum_notional > 0

        else Decimal("0")
    )

    return unit_13_ceil(

        max(

            minimum,

            notional_quantity
        ),

        step
    )


# ============================================================
# 13.29 EXECUTABLE STAGE QUANTITY
#
# NEVER INCREASE A CLOSE ABOVE
# THE ACTUAL OWNED LOT QUANTITY.
#
# NEVER CLOSE ANOTHER LOT'S QUANTITY.
# ============================================================

def unit_13_executable_stage_quantity(
    lot,
    requested_quantity,
    mark_price,
    close_capacity
):

    requested = unit_13_v4_D(

        requested_quantity,

        allow_zero=True
    )

    capacity = unit_13_v4_D(

        close_capacity,

        allow_zero=True
    )

    remaining = Decimal(

        lot["remaining_quantity"]
    )

    step = Decimal(

        lot["quantity_step"]
    )

    quantity = unit_13_floor(

        min(

            requested,

            capacity,

            remaining
        ),

        step
    )

    minimum = (
        unit_13_minimum_close_quantity(

            lot,

            mark_price
        )
    )

    if quantity <= 0:

        return {

            "quantity":
                Decimal("0"),

            "executable":
                False,

            "reason":
                "NO_EXECUTABLE_CLOSE_QUANTITY",
        }

    if quantity < minimum:

        return {

            "quantity":
                quantity,

            "minimum_quantity":
                minimum,

            "executable":
                False,

            "reason":
                "BELOW_REPORTED_CLOSE_MINIMUM",
        }

    return {

        "quantity":
            quantity,

        "minimum_quantity":
            minimum,

        "executable":
            True,

        "reason":
            "CLOSE_QUANTITY_READY",
    }


# ============================================================
# 13.30 DYNAMIC BREAK EVEN
#
# AFTER TP1:
#
# PRESERVE TP1 PROCEEDS.
#
# REMAINING LOT BREAK EVEN IS
# CALCULATED INDEPENDENTLY.
#
# DO NOT USE TP1 PROFIT TO SUBSIDIZE
# LOSSES ON THE REMAINING POSITION.
# ============================================================

def unit_13_dynamic_break_even(
    lot,
    fees,
    dynamic_atr=None,
    atr_offset=0
):

    direction = lot["direction"]

    entry = Decimal(

        lot["entry_price"]
    )

    step = Decimal(

        lot["price_step"]
    )

    base_price = unit_13_net_roi_target(

        direction,

        entry,

        lot["leverage"],

        Decimal("0"),

        step,

        fees["entry_fee_rate"],

        fees["exit_fee_rate"]
    )

    offset = unit_13_v4_D(

        atr_offset,

        allow_zero=True
    )

    atr = (

        unit_13_v4_D(

            dynamic_atr,

            allow_zero=True
        )

        if dynamic_atr is not None

        else Decimal("0")
    )

    if direction == "LONG":

        candidate = (

            base_price + atr * offset
        )

    else:

        candidate = (

            base_price - atr * offset
        )

    if candidate <= 0:

        candidate = base_price

    candidate = unit_13_round_target_price(

        candidate,

        step,

        direction
    )

    previous = lot.get(
        "break_even_price"
    )

    if previous is not None:

        previous = Decimal(previous)

        if direction == "LONG":

            candidate = max(

                previous,

                candidate
            )

        else:

            candidate = min(

                previous,

                candidate
            )

    return {

        "break_even_price":
            candidate,

        "fee_adjusted_break_even":
            base_price,

        "dynamic_atr":
            atr,

        "atr_offset":
            offset,

        "tp1_profit_isolated":
            True,
    }


# ============================================================
# 13.31 INDEPENDENT FAVORABLE PRICE PEAK
#
# LONG:
# HIGHEST OBSERVED PRICE.
#
# SHORT:
# LOWEST OBSERVED PRICE.
#
# EACH LOT MAINTAINS ITS OWN PEAK.
# ============================================================

def unit_13_favorable_peak(
    direction,
    mark_price,
    previous_peak=None
):

    mark = unit_13_v4_D(
        mark_price
    )

    if previous_peak is None:

        return mark

    previous = unit_13_v4_D(
        previous_peak
    )

    if direction == "LONG":

        return max(

            mark,

            previous
        )

    if direction == "SHORT":

        return min(

            mark,

            previous
        )

    raise ValueError(
        "INVALID TRAILING DIRECTION"
    )


# ============================================================
# 13.32 TRAILING CONFIGURATION
#
# NO NEW MANDATORY RENDER VARIABLE.
#
# DEFAULT TRAILING DISTANCE:
# DYNAMIC ATR x 1.
# ============================================================

def unit_13_trailing_configuration(
    config
):

    strategy = config.get(

        "strategy",

        {}
    )

    multiplier = unit_13_v4_D(

        strategy.get(

            "tp3_trailing_atr_multiplier",

            UNIT_13_DEFAULT_TRAILING_ATR
        )
    )

    break_even_offset = unit_13_v4_D(

        strategy.get(

            "break_even_atr_offset",

            UNIT_13_DEFAULT_BREAK_EVEN_ATR
        ),

        allow_zero=True
    )

    return {

        "trailing_atr_multiplier":
            multiplier,

        "break_even_atr_offset":
            break_even_offset,

        "dynamic_atr":
            True,

        "trailing_ratchet":
            True,
    }


# ============================================================
# 13.33 INDEPENDENT TP3 TRAILING PROFIT
#
# AFTER TP2:
#
# LONG:
# PEAK - DYNAMIC ATR x MULTIPLIER.
#
# SHORT:
# PEAK + DYNAMIC ATR x MULTIPLIER.
#
# TRAILING PRICE NEVER MOVES BACKWARD
# TO INCREASE THE PROTECTED LOSS.
# ============================================================

def unit_13_dynamic_trailing(
    lot,
    mark_price,
    dynamic_atr,
    break_even_price,
    atr_multiplier=1
):

    direction = lot["direction"]

    step = Decimal(

        lot["price_step"]
    )

    peak = unit_13_favorable_peak(

        direction,

        mark_price,

        lot.get(
            "trailing_peak"
        )
    )

    previous = lot.get(

        "trailing_price"
    )

    previous = (

        Decimal(previous)

        if previous is not None

        else None
    )

    break_even = unit_13_v4_D(

        break_even_price
    )

    multiplier = unit_13_v4_D(

        atr_multiplier
    )

    atr = None

    if dynamic_atr is not None:

        atr = unit_13_v4_D(

            dynamic_atr,

            allow_zero=True
        )

    # ATR unavailable:
    #
    # Preserve existing trailing price.
    # If none exists, retain break-even
    # protection instead of disabling
    # management completely.

    if atr is None or atr == 0:

        trailing = (

            previous

            if previous is not None

            else break_even
        )

        return {

            "trailing_peak":
                peak,

            "trailing_price":
                trailing,

            "dynamic_atr":
                atr,

            "atr_multiplier":
                multiplier,

            "trailing_distance":
                None,

            "reason":
                "PRESERVED_EXISTING_PROTECTION",
        }

    distance = (

        atr * multiplier
    )

    if direction == "LONG":

        raw_trailing = max(

            break_even,

            peak - distance
        )

        trailing = unit_13_ceil(

            raw_trailing,

            step
        )

        if previous is not None:

            trailing = max(

                previous,

                trailing
            )

    elif direction == "SHORT":

        raw_trailing = min(

            break_even,

            peak + distance
        )

        trailing = unit_13_floor(

            raw_trailing,

            step
        )

        if previous is not None:

            trailing = min(

                previous,

                trailing
            )

    else:

        raise ValueError(
            "INVALID TRAILING DIRECTION"
        )

    if trailing <= 0:

        raise ValueError(
            "INVALID TRAILING PRICE"
        )

    return {

        "trailing_peak":
            peak,

        "trailing_price":
            trailing,

        "dynamic_atr":
            atr,

        "atr_multiplier":
            multiplier,

        "trailing_distance":
            distance,

        "reason":
            "DYNAMIC_TRAILING_UPDATED",
    }


# ============================================================
# 13.34 PERSISTENT PROTECTION STATE
#
# BREAK EVEN AND TRAILING SURVIVE
# RENDER RESTART.
#
# NO TEMPORARY MEMORY DEPENDENCY.
# ============================================================

def unit_13_persist_protection(
    lot_id,
    break_even_price=None,
    trailing_peak=None,
    trailing_price=None
):

    db = unit_13_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        row = db.execute(
            """
            SELECT *

            FROM unit13_lots

            WHERE lot_id = ?
            """,

            (lot_id,)
        ).fetchone()

        if row is None:

            raise ValueError(
                "PROTECTION LOT NOT FOUND"
            )

        lot = dict(row)

        if lot["status"] != "ACTIVE":

            db.commit()

            return lot

        direction = lot["direction"]

        updates = {}

        for key, value in (

            (
                "break_even_price",

                break_even_price
            ),

            (
                "trailing_peak",

                trailing_peak
            ),

            (
                "trailing_price",

                trailing_price
            )
        ):

            if value is None:

                continue

            candidate = unit_13_v4_D(
                value
            )

            previous = lot.get(key)

            if previous is not None:

                previous = Decimal(
                    previous
                )

                if direction == "LONG":

                    candidate = max(

                        candidate,

                        previous
                    )

                else:

                    candidate = min(

                        candidate,

                        previous
                    )

            candidate_text = (

                unit_13_amount(
                    candidate
                )
            )

            if candidate_text != lot.get(key):

                updates[key] = candidate_text

        if updates:

            updates["updated_at"] = (

                unit_13_now()
            )

            assignments = ",".join(

                key + " = ?"

                for key in updates
            )

            db.execute(

                "UPDATE unit13_lots SET "

                + assignments

                + " WHERE lot_id = ?",

                tuple(updates.values())

                + (lot_id,)
            )

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()

    return unit_13_get_lot(
        lot_id
    )


# ============================================================
# 13.35 TP COMPLETION ACCOUNTING
#
# COMPLETION IS BASED ON
# ACTUAL CONFIRMED CLOSE QUANTITY.
#
# ZERO-ALLOCATION STAGES ARE SKIPPED.
#
# A SKIPPED TP1 DOES NOT REPRESENT
# ACTUAL TP1 PROFIT.
# ============================================================

def unit_13_stage_completion(
    lot
):

    remaining = Decimal(

        lot["remaining_quantity"]
    )

    q1 = Decimal(

        lot["tp1_quantity"]
    )

    q2 = Decimal(

        lot["tp2_quantity"]
    )

    f1 = Decimal(

        lot["tp1_filled"]
    )

    f2 = Decimal(

        lot["tp2_filled"]
    )

    tp1_completed = (

        q1 > 0

        and f1 >= q1
    )

    tp2_completed = (

        q2 > 0

        and f2 >= q2
    )

    tp1_satisfied = (

        q1 == 0

        or tp1_completed
    )

    tp2_satisfied = (

        q2 == 0

        or tp2_completed
    )

    break_even_armed = (

        tp1_completed

        and remaining > 0
    )

    tp3_armed = (

        tp1_satisfied

        and tp2_satisfied

        and remaining > 0

        and (

            tp1_completed

            or tp2_completed
        )
    )

    return {

        "tp1_completed":
            tp1_completed,

        "tp2_completed":
            tp2_completed,

        "tp1_satisfied":
            tp1_satisfied,

        "tp2_satisfied":
            tp2_satisfied,

        "tp1_skipped":
            q1 == 0,

        "tp2_skipped":
            q2 == 0,

        "break_even_armed":
            break_even_armed,

        "tp3_armed":
            tp3_armed,

        "lot_closed":
            remaining == 0,
    }


# ============================================================
# 13.36 PERSIST STAGE COMPLETION
#
# PART 3 CALLS THIS AFTER EACH
# CONFIRMED CLOSE FILL.
# ============================================================

def unit_13_refresh_stage_state(
    lot_id
):

    db = unit_13_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        row = db.execute(
            """
            SELECT *

            FROM unit13_lots

            WHERE lot_id = ?
            """,

            (lot_id,)
        ).fetchone()

        if row is None:

            raise ValueError(
                "STAGE LOT NOT FOUND"
            )

        lot = dict(row)

        state = unit_13_stage_completion(
            lot
        )

        updates = {

            "tp1_completed":

                int(
                    state["tp1_completed"]
                ),

            "tp2_completed":

                int(
                    state["tp2_completed"]
                ),

            "break_even_armed":

                int(
                    state["break_even_armed"]
                ),

            "tp3_armed":

                int(
                    state["tp3_armed"]
                ),
        }

        changed = any(

            lot[key] != value

            for key, value in updates.items()
        )

        if changed:

            db.execute(
                """
                UPDATE unit13_lots

                SET

                    tp1_completed = ?,

                    tp2_completed = ?,

                    break_even_armed = ?,

                    tp3_armed = ?,

                    updated_at = ?

                WHERE lot_id = ?
                """,

                (

                    updates["tp1_completed"],

                    updates["tp2_completed"],

                    updates["break_even_armed"],

                    updates["tp3_armed"],

                    unit_13_now(),

                    lot_id
                )
            )

            unit_13_event(

                db,

                lot_id,

                "TP_STAGE_STATE_UPDATED",

                updates
            )

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()

    return unit_13_get_lot(
        lot_id
    )


# ============================================================
# 13.37 INDEPENDENT TP PROTECTION UPDATE
#
# NO ENTRY SIGNAL REQUIREMENT.
# NO BOT_MODE REQUIREMENT.
# NO AVAILABLE BALANCE REQUIREMENT.
# ============================================================

def unit_13_update_lot_protection(
    config,
    lot,
    mark_price,
    dynamic_atr,
    fees
):

    state = unit_13_stage_completion(
        lot
    )

    settings = (

        unit_13_trailing_configuration(
            config
        )
    )

    result = {

        "lot_id":
            lot["lot_id"],

        "break_even_price":
            None,

        "trailing_peak":
            None,

        "trailing_price":
            None,

        "break_even_trigger":
            False,

        "tp3_trigger":
            False,

        "protection_errors":
            {},
    }

    if lot["status"] != "ACTIVE":

        return result

    if not (

        state["break_even_armed"]

        or state["tp3_armed"]
    ):

        return result

    break_even = None

    try:

        break_even = (

            unit_13_dynamic_break_even(

                lot,

                fees,

                dynamic_atr,

                settings[
                    "break_even_atr_offset"
                ]
            )["break_even_price"]
        )

    except Exception as exc:

        result["protection_errors"][
            "BREAK_EVEN"
        ] = str(exc)

        if lot.get(
            "break_even_price"
        ) is not None:

            break_even = Decimal(

                lot["break_even_price"]
            )

    result["break_even_price"] = (

        break_even
    )

    if state["tp3_armed"]:

        try:

            if break_even is None:

                raise ValueError(
                    "BREAK EVEN PRICE UNAVAILABLE"
                )

            trailing = (

                unit_13_dynamic_trailing(

                    lot,

                    mark_price,

                    dynamic_atr,

                    break_even,

                    settings[
                        "trailing_atr_multiplier"
                    ]
                )
            )

            result["trailing_peak"] = (

                trailing["trailing_peak"]
            )

            result["trailing_price"] = (

                trailing["trailing_price"]
            )

        except Exception as exc:

            result["protection_errors"][
                "TP3"
            ] = str(exc)

            for key in (

                "trailing_peak",

                "trailing_price"
            ):

                if lot.get(key) is not None:

                    result[key] = Decimal(

                        lot[key]
                    )

    updated = unit_13_persist_protection(

        lot["lot_id"],

        result["break_even_price"],

        result["trailing_peak"],

        result["trailing_price"]
    )

    for key in (

        "break_even_price",

        "trailing_peak",

        "trailing_price"
    ):

        if updated.get(key) is not None:

            result[key] = Decimal(

                updated[key]
            )

    if state["tp3_armed"]:

        effective_price = (

            result["trailing_price"]

            if result["trailing_price"]
            is not None

            else result["break_even_price"]
        )

        result["tp3_trigger"] = (

            unit_13_reversal_trigger(

                lot["direction"],

                mark_price,

                effective_price
            )
        )

    elif state["break_even_armed"]:

        result["break_even_trigger"] = (

            unit_13_reversal_trigger(

                lot["direction"],

                mark_price,

                result["break_even_price"]
            )
        )

    return result


# ============================================================
# 13.38 INDEPENDENT LOT MARKET DATA
#
# USE THE LOT'S MARKET SYMBOL.
#
# DO NOT USE THE CURRENT ENTRY
# CANDIDATE'S SYMBOL OR ATR.
# ============================================================

def unit_13_lot_market_data(
    lot,
    market_data
):

    symbol = lot["market_symbol"]

    data = market_data.get(
        symbol
    )

    if not isinstance(data, dict):

        raise ValueError(
            "LOT MARKET DATA UNAVAILABLE"
        )

    reported_symbol = (

        data.get("market_symbol")

        or data.get("symbol")

        or symbol
    )

    if reported_symbol != symbol:

        raise ValueError(
            "LOT MARKET DATA SYMBOL CONFLICT"
        )

    mark = data.get(
        "live_mark_price"
    )

    if mark is None:

        mark = data.get(
            "mark_price"
        )

    if mark is None:

        mark = data.get(
            "price"
        )

    mark = unit_13_v4_D(

        mark,

        "LOT MARK PRICE"
    )

    atr = data.get(
        "dynamic_atr"
    )

    if atr is None:

        atr = data.get(
            "atr14"
        )

    atr_error = None

    if atr is not None:

        try:

            atr = unit_13_v4_D(

                atr,

                "DYNAMIC ATR",

                allow_zero=True
            )

        except Exception as exc:

            atr_error = str(exc)

            atr = None

    return {

        "market_symbol":
            symbol,

        "mark_price":
            mark,

        "dynamic_atr":
            atr,

        "atr_available":

            atr is not None

            and atr > 0,

        "atr_error":
            atr_error,
    }


# ============================================================
# 13.39 INDEPENDENT LOT PROFIT SNAPSHOT
#
# ESTIMATED PROFIT IS SEPARATE FROM
# CONFIRMED EXCHANGE REALIZED PROFIT.
# ============================================================

def unit_13_lot_profit_snapshot(
    lot,
    mark_price,
    fees
):

    remaining = Decimal(

        lot["remaining_quantity"]
    )

    pnl = unit_13_net_pnl(

        lot["direction"],

        lot["entry_price"],

        mark_price,

        remaining,

        lot["contract_multiplier"],

        fees["entry_fee_rate"],

        fees["exit_fee_rate"]
    )

    realized = Decimal(

        lot["estimated_realized_pnl"]
    )

    confirmed = lot.get(

        "confirmed_realized_pnl"
    )

    confirmed = (

        Decimal(confirmed)

        if confirmed is not None

        else None
    )

    return {

        "estimated_unrealized_gross_pnl":

            pnl["gross_pnl"],

        "estimated_remaining_fees":

            pnl["estimated_total_fee"],

        "estimated_unrealized_net_pnl":

            pnl["estimated_net_pnl"],

        "estimated_realized_pnl":
            realized,

        "confirmed_realized_pnl":
            confirmed,

        "estimated_total_lot_pnl":

            realized

            + pnl["estimated_net_pnl"],

        "estimated_net_roi":

            unit_13_net_roi(

                lot["direction"],

                lot["entry_price"],

                mark_price,

                lot["leverage"],

                fees["entry_fee_rate"],

                fees["exit_fee_rate"]
            ),

        "hedge_cycle_pnl_included":
            False,
    }


# ============================================================
# 13.40 INDEPENDENT LOT ACTION TEMPLATE
# ============================================================

def unit_13_action_template(
    lot,
    mark_price=None
):

    return {

        "lot_id":
            lot["lot_id"],

        "account_id":
            lot["account_id"],

        "execution_environment":

            lot["execution_environment"],

        "market_symbol":

            lot["market_symbol"],

        "order_symbol":

            lot["order_symbol"],

        "direction":
            lot["direction"],

        "position_type":

            lot["position_type"],

        "parent_cycle_id":

            lot.get(
                "parent_cycle_id"
            ),

        "mark_price":
            mark_price,

        "stage":
            None,

        "quantity":
            Decimal("0"),

        "target_price":
            None,

        "trigger_reached":
            False,

        "action_ready":
            False,

        "status":
            "MONITORING",

        "reason":
            "NO_TP_TRIGGER",

        "targets":
            None,

        "protection":
            None,

        "stage_state":
            None,

        "profit_snapshot":
            None,

        "close_capacity":
            None,

        "exchange_write":
            False,
    }


# ============================================================
# 13.41 INDEPENDENT TP ACTION SELECTION
#
# PRIORITY:
#
# 1. EXISTING TP3 TRAILING REVERSAL.
# 2. EXISTING BREAK EVEN REVERSAL.
# 3. TP1.
# 4. TP2.
#
# IF PRICE PASSES TP1 AND TP2:
#
# EXECUTE TP1.
# CONFIRM ACTUAL FILL.
# REASSESS IMMEDIATELY.
# EXECUTE TP2 IF STILL REACHED.
#
# NO ARTIFICIAL COOLDOWN BETWEEN
# TP1 AND TP2.
# ============================================================

def unit_13_select_tp_action(
    config,
    lot,
    market_data,
    position_snapshot,
    contract=None,
    external_pending_quantity=0
):

    action = unit_13_action_template(
        lot
    )

    if lot["status"] != "ACTIVE":

        action["status"] = (

            lot["status"]
        )

        action["reason"] = (
            "LOT_NOT_CURRENTLY_ACTIVE"
        )

        return action

    if Decimal(

        lot["remaining_quantity"]

    ) <= 0:

        action["status"] = (
            "NO_REMAINING_QUANTITY"
        )

        return action

    market = unit_13_lot_market_data(

        lot,

        market_data
    )

    mark = market["mark_price"]

    atr = market["dynamic_atr"]

    action["mark_price"] = mark

    fees = unit_13_fee_configuration(

        config,

        contract
    )

    targets = unit_13_tp_targets(

        lot,

        fees
    )

    state = unit_13_stage_completion(

        lot
    )

    quantities = unit_13_stage_quantities(

        lot
    )

    protection = (

        unit_13_update_lot_protection(

            config,

            lot,

            mark,

            atr,

            fees
        )
    )

    action["targets"] = targets

    action["stage_state"] = state

    action["protection"] = protection

    action["profit_snapshot"] = (

        unit_13_lot_profit_snapshot(

            lot,

            mark,

            fees
        )
    )

    # --------------------------------------------------------
    # TP3 TRAILING PROFIT
    # --------------------------------------------------------

    if (

        state["tp3_armed"]

        and protection["tp3_trigger"]
    ):

        action["stage"] = "TP3"

        action["quantity"] = (

            quantities["tp3_remaining"]
        )

        action["target_price"] = (

            protection["trailing_price"]

            or protection["break_even_price"]
        )

        action["trigger_reached"] = True

        action["reason"] = (
            "TP3_TRAILING_REVERSAL_REACHED"
        )

    # --------------------------------------------------------
    # BREAK EVEN AFTER TP1
    # --------------------------------------------------------

    elif (

        state["break_even_armed"]

        and protection["break_even_trigger"]
    ):

        action["stage"] = "BREAK_EVEN"

        action["quantity"] = (

            quantities[
                "break_even_remaining"
            ]
        )

        action["target_price"] = (

            protection["break_even_price"]
        )

        action["trigger_reached"] = True

        action["reason"] = (
            "DYNAMIC_BREAK_EVEN_REACHED"
        )

    # --------------------------------------------------------
    # TP1
    # --------------------------------------------------------

    elif (

        not state["tp1_satisfied"]

        and unit_13_profit_trigger(

            lot["direction"],

            mark,

            targets["tp1_price"]
        )
    ):

        action["stage"] = "TP1"

        action["quantity"] = (

            quantities["tp1_remaining"]
        )

        action["target_price"] = (

            targets["tp1_price"]
        )

        action["trigger_reached"] = True

        action["reason"] = (
            "TP1_TARGET_REACHED"
        )

    # --------------------------------------------------------
    # TP2
    # --------------------------------------------------------

    elif (

        state["tp1_satisfied"]

        and not state["tp2_satisfied"]

        and unit_13_profit_trigger(

            lot["direction"],

            mark,

            targets["tp2_price"]
        )
    ):

        action["stage"] = "TP2"

        action["quantity"] = (

            quantities["tp2_remaining"]
        )

        action["target_price"] = (

            targets["tp2_price"]
        )

        action["trigger_reached"] = True

        action["reason"] = (
            "TP2_TARGET_REACHED"
        )

    # --------------------------------------------------------
    # SMALL POSITION WITH NO EXECUTABLE
    # TP1 OR TP2 ALLOCATION.
    #
    # USE TP1 PROFIT TARGET FOR A
    # SINGLE REMAINING CLOSE.
    # --------------------------------------------------------

    elif (

        state["tp1_skipped"]

        and state["tp2_skipped"]

        and unit_13_profit_trigger(

            lot["direction"],

            mark,

            targets["tp1_price"]
        )
    ):

        action["stage"] = "TP3"

        action["quantity"] = (

            quantities["lot_remaining"]
        )

        action["target_price"] = (

            targets["tp1_price"]
        )

        action["trigger_reached"] = True

        action["reason"] = (
            "SINGLE_POSITION_PROFIT_TARGET"
        )

    if not action["trigger_reached"]:

        if state["tp3_armed"]:

            action["status"] = (
                "TP3_ARMED"
            )

        elif state["break_even_armed"]:

            action["status"] = (
                "BREAK_EVEN_ARMED"
            )

        return action

    # --------------------------------------------------------
    # ACTUAL LOT AND EXCHANGE CAPACITY.
    #
    # THIS IS NOT AN ACCOUNT BALANCE
    # OR ENTRY ELIGIBILITY CHECK.
    # --------------------------------------------------------

    capacity = unit_13_lot_close_capacity(

        lot,

        position_snapshot,

        external_pending_quantity
    )

    action["close_capacity"] = capacity

    # An unresolved close on this same
    # lot must be reconciled before
    # submitting another close.

    pending = unit_13_pending_orders(

        lot["account_id"],

        lot["order_symbol"],

        lot["direction"],

        lot["lot_id"]
    )

    if pending:

        action["status"] = (
            "CLOSE_RECONCILIATION"
        )

        action["reason"] = (
            "EXISTING_LOT_CLOSE_ORDER"
        )

        return action

    executable = (

        unit_13_executable_stage_quantity(

            lot,

            action["quantity"],

            mark,

            capacity[
                "executable_close_quantity"
            ]
        )
    )

    action["requested_stage_quantity"] = (

        action["quantity"]
    )

    action["quantity"] = (

        executable["quantity"]
    )

    action["action_ready"] = (

        executable["executable"]
    )

    if executable["executable"]:

        action["status"] = (
            "TP_EXECUTION_READY"
        )

    else:

        action["status"] = (
            "CLOSE_QUANTITY_UNAVAILABLE"
        )

        action["reason"] = (

            capacity["reason"]

            if capacity["ownership_shortfall"] > 0

            else executable["reason"]
        )

    return action


# ============================================================
# 13.42 INDEPENDENT ACCOUNT-WIDE TP PLANNING
#
# PROCESS ALL ACTIVE E0 AND BACKUP LOTS.
#
# FAILURE OF ONE LOT DOES NOT
# TERMINATE MANAGEMENT OF OTHER LOTS.
#
# NO NEW ENTRY HANDOVER REQUIREMENT.
# ============================================================

def unit_13_plan_active_lots(
    config,
    account_id,
    market_data,
    position_snapshot,
    contracts=None,
    external_pending=None
):

    contracts = contracts or {}

    external_pending = (

        external_pending or {}
    )

    lots = unit_13_active_lots(
        account_id
    )

    actions = []

    errors = []

    for lot in lots:

        try:

            key = (

                lot["order_symbol"],

                lot["direction"]
            )

            action = unit_13_select_tp_action(

                config,

                lot,

                market_data,

                position_snapshot,

                contracts.get(

                    lot["market_symbol"]
                ),

                external_pending.get(

                    key,

                    Decimal("0")
                )
            )

            actions.append(action)

        except Exception as exc:

            errors.append({

                "lot_id":

                    lot["lot_id"],

                "position_type":

                    lot["position_type"],

                "order_symbol":

                    lot["order_symbol"],

                "direction":

                    lot["direction"],

                "error":

                    str(exc),
            })

    ready = [

        action

        for action in actions

        if action["action_ready"]
    ]

    return {

        "account_id":
            account_id,

        "active_lot_count":
            len(lots),

        "evaluated_lot_count":
            len(actions),

        "ready_action_count":
            len(ready),

        "actions":
            actions,

        "ready_actions":
            ready,

        "lot_errors":
            errors,

        "management_continues":
            True,

        "exchange_write":
            False,
    }


# ============================================================
# 13.43 ACCEPTED TP CONFIGURATION UPDATE
#
# OPTIONAL UPDATE FOR UNEXECUTED STAGES.
#
# DO NOT RESET CONFIRMED TP FILLS.
#
# DO NOT RESET TRAILING PEAK.
#
# DO NOT RESET BREAK EVEN.
#
# COMPLETED STAGES REMAIN COMPLETED.
# ============================================================

def unit_13_update_unfinished_tp_floors(
    lot_id,
    accepted_tp1,
    accepted_tp2
):

    floor1 = unit_13_v4_D(
        accepted_tp1
    )

    floor2 = unit_13_v4_D(
        accepted_tp2
    )

    if floor2 <= floor1:

        raise ValueError(
            "INVALID ACCEPTED TP FLOORS"
        )

    db = unit_13_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        row = db.execute(
            """
            SELECT *

            FROM unit13_lots

            WHERE lot_id = ?
            """,

            (lot_id,)
        ).fetchone()

        if row is None:

            raise ValueError(
                "TP CONFIGURATION LOT NOT FOUND"
            )

        lot = dict(row)

        if lot["status"] == "CLOSED":

            db.commit()

            return lot

        pending = db.execute(
            """
            SELECT stage

            FROM unit13_orders

            WHERE lot_id = ?

            AND status IN (

                'SUBMITTING',

                'ACK_UNKNOWN',

                'ACKNOWLEDGED',

                'PARTIALLY_FILLED'
            )
            """,

            (lot_id,)
        ).fetchall()

        pending_stages = {

            item["stage"]

            for item in pending
        }

        new_floor1 = Decimal(

            lot["tp1_floor"]
        )

        new_floor2 = Decimal(

            lot["tp2_floor"]
        )

        if (

            not lot["tp1_completed"]

            and Decimal(lot["tp1_filled"]) == 0

            and "TP1" not in pending_stages
        ):

            new_floor1 = floor1

        if (

            not lot["tp2_completed"]

            and Decimal(lot["tp2_filled"]) == 0

            and "TP2" not in pending_stages
        ):

            new_floor2 = floor2

        if new_floor2 <= new_floor1:

            db.commit()

            return lot

        changed = (

            new_floor1 != Decimal(
                lot["tp1_floor"]
            )

            or new_floor2 != Decimal(
                lot["tp2_floor"]
            )
        )

        if changed:

            db.execute(
                """
                UPDATE unit13_lots

                SET

                    tp1_floor = ?,

                    tp2_floor = ?,

                    updated_at = ?

                WHERE lot_id = ?
                """,

                (

                    unit_13_amount(
                        new_floor1
                    ),

                    unit_13_amount(
                        new_floor2
                    ),

                    unit_13_now(),

                    lot_id
                )
            )

            unit_13_event(

                db,

                lot_id,

                "ACCEPTED_TP_FLOORS_UPDATED",

                {

                    "tp1_floor":
                        new_floor1,

                    "tp2_floor":
                        new_floor2,
                }
            )

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()

    return unit_13_get_lot(
        lot_id
    )


# ============================================================
# 13.44 INDEPENDENT TP ACTION REPORT
# ============================================================

def unit_13_action_report(
    action
):

    log("-" * 72)

    log(
        "UNIT 13 INDEPENDENT TP MANAGEMENT"
    )

    fields = (

        ("LOT ID", "lot_id"),

        ("POSITION TYPE", "position_type"),

        ("SYMBOL", "order_symbol"),

        ("DIRECTION", "direction"),

        ("MARK PRICE", "mark_price"),

        ("TP ACTION", "stage"),

        ("ACTION QUANTITY", "quantity"),

        ("TARGET PRICE", "target_price"),

        ("TRIGGER REACHED", "trigger_reached"),

        ("ACTION READY", "action_ready"),

        ("STATUS", "status"),

        ("REASON", "reason"),
    )

    for label, key in fields:

        log(

            "UNIT 13 "

            + label

            + " = "

            + str(action.get(key))
        )

    targets = action.get(

        "targets"

    ) or {}

    protection = action.get(

        "protection"

    ) or {}

    state = action.get(

        "stage_state"

    ) or {}

    pnl = action.get(

        "profit_snapshot"

    ) or {}

    for label, value in (

        (

            "TP1 PRICE",

            targets.get(
                "tp1_price"
            )
        ),

        (

            "TP2 PRICE",

            targets.get(
                "tp2_price"
            )
        ),

        (

            "TP1 COMPLETED",

            state.get(
                "tp1_completed"
            )
        ),

        (

            "TP2 COMPLETED",

            state.get(
                "tp2_completed"
            )
        ),

        (

            "BREAK EVEN ARMED",

            state.get(
                "break_even_armed"
            )
        ),

        (

            "BREAK EVEN PRICE",

            protection.get(
                "break_even_price"
            )
        ),

        (

            "TP3 ARMED",

            state.get(
                "tp3_armed"
            )
        ),

        (

            "TRAILING PEAK",

            protection.get(
                "trailing_peak"
            )
        ),

        (

            "TRAILING PRICE",

            protection.get(
                "trailing_price"
            )
        ),

        (

            "ESTIMATED NET ROI",

            pnl.get(
                "estimated_net_roi"
            )
        ),

        (

            "ESTIMATED REALIZED PNL",

            pnl.get(
                "estimated_realized_pnl"
            )
        )
    ):

        log(

            "UNIT 13 "

            + label

            + " = "

            + str(value)
        )


# ============================================================
# 13.45 OPTIONAL LOCAL CALCULATION TESTS
#
# NO API CONNECTION.
# NO ORDER SUBMISSION.
# NO SQLITE MUTATION.
#
# NOT A MANDATORY STARTUP REQUIREMENT.
# ============================================================

def unit_13_part2_local_test():

    D = Decimal

    tests = {}

    fee = D("0.0008")

    entry = D("3.200")

    step = D("0.001")

    leverage = D("5")

    long_tp1 = unit_13_net_roi_target(

        "LONG",

        entry,

        leverage,

        20,

        step,

        fee,

        fee
    )

    short_tp1 = unit_13_net_roi_target(

        "SHORT",

        entry,

        leverage,

        20,

        step,

        fee,

        fee
    )

    tests["LONG_TP1_NET_ROI"] = (

        unit_13_net_roi(

            "LONG",

            entry,

            long_tp1,

            leverage,

            fee,

            fee

        ) >= D("20")
    )

    tests["SHORT_TP1_NET_ROI"] = (

        unit_13_net_roi(

            "SHORT",

            entry,

            short_tp1,

            leverage,

            fee,

            fee

        ) >= D("20")
    )

    tests["LONG_PASSED_TARGET"] = (

        unit_13_profit_trigger(

            "LONG",

            "3.500",

            "3.400"
        )
    )

    tests["SHORT_PASSED_TARGET"] = (

        unit_13_profit_trigger(

            "SHORT",

            "2.900",

            "3.000"
        )
    )

    tests["LONG_EXACT_TARGET"] = (

        unit_13_profit_trigger(

            "LONG",

            "3.400",

            "3.400"
        )
    )

    tests["SHORT_EXACT_TARGET"] = (

        unit_13_profit_trigger(

            "SHORT",

            "3.000",

            "3.000"
        )
    )

    lot = {

        "direction":
            "LONG",

        "entry_price":
            "3.200",

        "leverage":
            "5",

        "price_step":
            "0.001",

        "trailing_peak":
            "3.500",

        "trailing_price":
            "3.450",

        "break_even_price":
            None,
    }

    trailing = unit_13_dynamic_trailing(

        lot,

        "3.520",

        "0.100",

        "3.206",

        1
    )

    tests["LONG_TRAILING_NO_BACKWARD_MOVE"] = (

        trailing["trailing_price"]

        == D("3.450")
    )

    short_lot = {

        **lot,

        "direction":
            "SHORT",

        "trailing_peak":
            "2.900",

        "trailing_price":
            "2.950",
    }

    short_trailing = (

        unit_13_dynamic_trailing(

            short_lot,

            "2.880",

            "0.100",

            "3.194",

            1
        )
    )

    tests["SHORT_TRAILING_NO_BACKWARD_MOVE"] = (

        short_trailing["trailing_price"]

        == D("2.950")
    )

    stage_lot = {

        "remaining_quantity":
            "14",

        "tp1_quantity":
            "2",

        "tp2_quantity":
            "4",

        "tp1_filled":
            "2",

        "tp2_filled":
            "4",
    }

    state = unit_13_stage_completion(

        stage_lot
    )

    tests["TP1_CONFIRMED_COMPLETE"] = (

        state["tp1_completed"]
    )

    tests["TP2_CONFIRMED_COMPLETE"] = (

        state["tp2_completed"]
    )

    tests["TP3_ARMED"] = (

        state["tp3_armed"]
    )

    partial_lot = {

        **stage_lot,

        "tp2_filled":
            "3",
    }

    partial = unit_13_stage_completion(

        partial_lot
    )

    tests["PARTIAL_TP2_NOT_COMPLETE"] = (

        not partial["tp2_completed"]

        and not partial["tp3_armed"]
    )

    tests["BREAK_EVEN_AFTER_TP1"] = (

        partial["break_even_armed"]
    )

    return {

        "tests":
            tests,

        "passed":

            sum(

                bool(value)

                for value in tests.values()
            ),

        "total":
            len(tests),

        "all_pass":
            all(tests.values()),

        "network_used":
            False,

        "exchange_write":
            False,
    }


# ============================================================
# END UNIT 13 V11
# PART 2 OF 3
#
# INDEPENDENT TP1 AND TP2 TARGETS.
# FEE-ADJUSTED NET ROI.
# INCLUSIVE EXECUTION TRIGGERS.
# DYNAMIC BREAK EVEN AFTER TP1.
# INDEPENDENT ATR TRAILING AFTER TP2.
# PERSISTENT TRAILING PEAK.
# ACTUAL REMAINING TP3 QUANTITY.
# INDEPENDENT ACCOUNT-WIDE TP PLANNING.
#
# NO AVAILABLE BALANCE RESTRICTION.
# NO BOT_MODE MANAGEMENT RESTRICTION.
# NO SIGNAL REQUALIFICATION.
# NO EXACT PRICE CROSS REQUIREMENT.
# NO MANDATORY STARTUP TEST.
#
# PART 3 STARTS AT ZERO INDENTATION.
# ============================================================

# ============================================================
# START UNIT 13 V11
# PART 3 OF 3
#
# DIRECT EXCHANGE EXECUTION
# CONFIRMED INCREMENTAL FILL ACCOUNTING
# PERSISTENT ORDER RECONCILIATION
# INDEPENDENT ACTIVE POSITION MANAGEMENT
# CONTINUOUS SCAN INTERFACE
#
# ZERO INDENTATION
# ============================================================

UNIT_13_DEMO_ORDER_ENDPOINT = (
    "/capi/v3/sim/order"
)

UNIT_13_DEMO_HISTORY_ENDPOINT = (
    "/capi/v3/sim/order/history"
)

UNIT_13_MAX_STAGE_PROGRESSIONS = 3


# ============================================================
# 13.46 DIRECT EXECUTION ENDPOINTS
# ============================================================

def unit_13_execution_endpoints(context):

    environment = context[
        "execution_environment"
    ]

    if environment == "DEMO":

        return {

            "order":
                UNIT_13_DEMO_ORDER_ENDPOINT,

            "history":
                UNIT_13_DEMO_HISTORY_ENDPOINT,
        }

    # Cash endpoints must be supplied
    # by the validated execution adapter.

    endpoints = context.get(
        "execution_endpoints", {}
    )

    if not endpoints.get("order"):

        raise ValueError(
            "CASH ORDER ENDPOINT UNAVAILABLE"
        )

    if not endpoints.get("history"):

        raise ValueError(
            "CASH HISTORY ENDPOINT UNAVAILABLE"
        )

    return endpoints


# ============================================================
# 13.47 DIRECT SIGNED REQUEST
#
# PRESERVE ORIGINAL WEEX AUTHENTICATION.
# NO AUTOMATIC POST RETRY.
# ============================================================

def unit_13_v4_signed_request(
    method,
    path,
    payload=None,
    context=None
):

    if context is None:

        context = unit_8_account_context()

    method = str(method).upper()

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

            ensure_ascii=False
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

            context["api_secret"].encode(
                "utf-8"
            ),

            message.encode("utf-8"),

            hashlib.sha256

        ).digest()

    ).decode("utf-8")

    request = urllib.request.Request(

        context["base_url"].rstrip("/")

        + request_path,

        method=method,

        data=(

            body.encode("utf-8")

            if method == "POST"

            else None
        ),

        headers={

            "ACCESS-KEY":
                context["api_key"],

            "ACCESS-SIGN":
                signature,

            "ACCESS-TIMESTAMP":
                timestamp,

            "ACCESS-PASSPHRASE":
                context["api_passphrase"],

            "Content-Type":
                "application/json",

            "Accept":
                "application/json",
        }
    )

    with urllib.request.urlopen(

        request,

        timeout=15

    ) as response:

        raw = response.read().decode(
            "utf-8"
        )

    return json.loads(raw)


# ============================================================
# 13.48 UNIQUE PERSISTENT CLIENT ORDER ID
#
# EVERY INDEPENDENT CLOSE HAS
# ITS OWN ORDER IDENTITY.
# ============================================================

def unit_13_client_order_id(stage):

    prefixes = {

        "TP1": "U13T1",

        "TP2": "U13T2",

        "TP3": "U13T3",

        "BREAK_EVEN": "U13BE",
    }

    prefix = prefixes[stage]

    return (

        prefix

        + uuid.uuid4().hex[:22]
    )


# ============================================================
# 13.49 ORIGINAL DIRECT MARKET CLOSE PAYLOAD
#
# LONG CLOSE = SELL / LONG
# SHORT CLOSE = BUY / SHORT
# ============================================================

def unit_13_close_payload(
    order_symbol,
    direction,
    quantity,
    client_order_id
):

    direction = str(direction).upper()

    if direction not in (
        "LONG", "SHORT"
    ):

        raise ValueError(
            "INVALID CLOSE DIRECTION"
        )

    quantity = unit_13_v4_D(
        quantity
    )

    return {

        "symbol":
            order_symbol,

        "side":

            "SELL"

            if direction == "LONG"

            else "BUY",

        "positionSide":
            direction,

        "type":
            "MARKET",

        "quantity":

            unit_13_amount(quantity),

        "newClientOrderId":
            client_order_id,
    }


# ============================================================
# 13.50 PERSISTENT ORDER ACCESS
# ============================================================

def unit_13_get_order(client_order_id):

    db = unit_13_db()

    try:

        row = db.execute(
            """
            SELECT *

            FROM unit13_orders

            WHERE client_order_id = ?
            """,

            (client_order_id,)
        ).fetchone()

        return dict(row) if row else None

    finally:

        db.close()


# ============================================================
# 13.51 RESERVE INDEPENDENT CLOSE ORDER
#
# PERSIST BEFORE EXCHANGE SUBMISSION.
#
# NO DUPLICATE ORDER FOR AN
# UNRESOLVED CLOSE ON THE SAME LOT.
# ============================================================

def unit_13_reserve_close(
    action,
    context
):

    if not action["action_ready"]:

        raise ValueError(
            "CLOSE ACTION NOT READY"
        )

    if action["account_id"] != context[
        "account_id"
    ]:

        raise ValueError(
            "CLOSE ACCOUNT CONFLICT"
        )

    if action["execution_environment"] != context[
        "execution_environment"
    ]:

        raise ValueError(
            "CLOSE ENVIRONMENT CONFLICT"
        )

    stage = action["stage"]

    if stage not in UNIT_13_TP_STAGES:

        raise ValueError(
            "INVALID CLOSE STAGE"
        )

    quantity = unit_13_v4_D(
        action["quantity"]
    )

    client_id = unit_13_client_order_id(
        stage
    )

    payload = unit_13_close_payload(

        action["order_symbol"],

        action["direction"],

        quantity,

        client_id
    )

    db = unit_13_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        row = db.execute(
            """
            SELECT *

            FROM unit13_lots

            WHERE lot_id = ?
            """,

            (action["lot_id"],)
        ).fetchone()

        if row is None:

            raise ValueError(
                "CLOSE LOT NOT FOUND"
            )

        lot = dict(row)

        if lot["status"] != "ACTIVE":

            raise ValueError(
                "CLOSE LOT NO LONGER ACTIVE"
            )

        if lot["account_id"] != context[
            "account_id"
        ]:

            raise ValueError(
                "LOT ACCOUNT CONFLICT"
            )

        if lot["order_symbol"] != action[
            "order_symbol"
        ] or lot["direction"] != action[
            "direction"
        ]:

            raise ValueError(
                "LOT IDENTITY CONFLICT"
            )

        if quantity > Decimal(
            lot["remaining_quantity"]
        ):

            raise ValueError(
                "CLOSE EXCEEDS REMAINING LOT"
            )

        stage_quantities = (
            unit_13_stage_quantities(lot)
        )

        stage_keys = {

            "TP1": "tp1_remaining",

            "TP2": "tp2_remaining",

            "TP3": "tp3_remaining",

            "BREAK_EVEN":
                "break_even_remaining",
        }

        if quantity > stage_quantities[
            stage_keys[stage]
        ]:

            raise ValueError(
                "CLOSE EXCEEDS STAGE QUANTITY"
            )

        pending = db.execute(
            """
            SELECT client_order_id

            FROM unit13_orders

            WHERE lot_id = ?

            AND status IN (

                'SUBMITTING',

                'ACK_UNKNOWN',

                'ACKNOWLEDGED',

                'PARTIALLY_FILLED'
            )
            """,

            (lot["lot_id"],)
        ).fetchone()

        if pending:

            db.commit()

            return {

                "created":
                    False,

                "client_order_id":

                    pending["client_order_id"],

                "reason":
                    "EXISTING_CLOSE_ORDER",
            }

        now = unit_13_now()

        db.execute(
            """
            INSERT INTO unit13_orders (

                client_order_id,

                lot_id,

                account_id,

                order_symbol,

                direction,

                stage,

                requested_quantity,

                status,

                request_payload,

                created_at,

                updated_at
            )

            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,

            (

                client_id,

                lot["lot_id"],

                lot["account_id"],

                lot["order_symbol"],

                lot["direction"],

                stage,

                unit_13_amount(quantity),

                "SUBMITTING",

                unit_13_json(payload),

                now,

                now
            )
        )

        unit_13_event(

            db,

            lot["lot_id"],

            "CLOSE_ORDER_RESERVED",

            {

                "client_order_id":
                    client_id,

                "stage":
                    stage,

                "quantity":
                    quantity,
            }
        )

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()

    return {

        "created":
            True,

        "client_order_id":
            client_id,

        "payload":
            payload,

        "reason":
            "CLOSE_ORDER_RESERVED",
    }


# ============================================================
# 13.52 EXCHANGE RESPONSE NORMALIZATION
#
# ORDER ACKNOWLEDGMENT IS NOT A FILL.
#
# FILLED STATUS WITHOUT ACTUAL
# EXECUTED QUANTITY IS NOT ACCOUNTED.
# ============================================================

def unit_13_response_details(response):

    if not isinstance(response, dict):

        raise ValueError(
            "UNRECOGNIZED ORDER RESPONSE"
        )

    record = dict(response)

    nested = response.get("data")

    if isinstance(nested, dict):

        record.update(nested)

    exchange_id = (

        record.get("orderId")

        or record.get("order_id")
    )

    client_id = (

        record.get("clientOrderId")

        or record.get("newClientOrderId")
    )

    raw_status = str(

        record.get("status")

        or record.get("orderStatus")

        or ""

    ).upper()

    raw_quantity = record.get(
        "executedQty"
    )

    if raw_quantity is None:

        raw_quantity = record.get(
            "filledQty"
        )

    quantity_reported = (

        raw_quantity is not None
    )

    filled = unit_13_v4_D(

        raw_quantity

        if quantity_reported

        else 0,

        allow_zero=True
    )

    average_price = None

    for key in (

        "avgPrice",

        "averagePrice",

        "avgFillPrice",

        "averageFillPrice"
    ):

        value = record.get(key)

        if value is not None:

            candidate = unit_13_v4_D(

                value,

                allow_zero=True
            )

            if candidate > 0:

                average_price = candidate

                break

    cumulative_quote = None

    for key in (

        "cumQuote",

        "cumQuoteQty",

        "executedQuoteQty"
    ):

        value = record.get(key)

        if value is not None:

            cumulative_quote = (
                unit_13_v4_D(

                    value,

                    allow_zero=True
                )
            )

            break

    if (

        average_price is None

        and cumulative_quote is not None

        and cumulative_quote > 0

        and filled > 0
    ):

        average_price = (

            cumulative_quote / filled
        )

    if raw_status == "CANCELLED":

        raw_status = "CANCELED"

    if raw_status == "FILLED":

        status = (

            "FILLED"

            if filled > 0

            else "ACK_UNKNOWN"
        )

    elif raw_status in (

        "REJECTED",

        "CANCELED",

        "EXPIRED"
    ):

        status = (

            raw_status

            if quantity_reported

            else "ACK_UNKNOWN"
        )

    elif filled > 0:

        status = "PARTIALLY_FILLED"

    elif exchange_id:

        status = "ACKNOWLEDGED"

    else:

        status = "ACK_UNKNOWN"

    return {

        "exchange_order_id":
            exchange_id,

        "client_order_id":
            client_id,

        "exchange_status":
            raw_status,

        "status":
            status,

        "filled_quantity":
            filled,

        "quantity_reported":
            quantity_reported,

        "average_fill_price":
            average_price,

        "symbol":

            record.get("symbol"),

        "direction":

            record.get("positionSide"),

        "response":
            response,
    }


# ============================================================
# 13.53 EXACT ORDER IDENTITY MATCH
#
# NEVER MATCH BY QUANTITY ALONE.
# NEVER MATCH BY SYMBOL ALONE.
# NEVER MATCH BY PRICE ALONE.
# ============================================================

def unit_13_order_identity_matches(
    order,
    details,
    require_identity=True
):

    expected_client = str(

        order["client_order_id"]
    )

    expected_exchange = str(

        order.get("exchange_order_id")

        or ""
    )

    actual_client = str(

        details.get("client_order_id")

        or ""
    )

    actual_exchange = str(

        details.get("exchange_order_id")

        or ""
    )

    if (

        actual_client

        and actual_client != expected_client
    ):

        return False

    if (

        expected_exchange

        and actual_exchange

        and expected_exchange != actual_exchange
    ):

        return False

    symbol = details.get("symbol")

    if (

        symbol

        and symbol != order["order_symbol"]
    ):

        return False

    direction = details.get("direction")

    if (

        direction

        and str(direction).upper()
        != order["direction"]
    ):

        return False

    matched = bool(

        actual_client == expected_client

        or (

            expected_exchange

            and actual_exchange
            == expected_exchange
        )
    )

    return (

        matched

        if require_identity

        else True
    )


# ============================================================
# 13.54 ACK_UNKNOWN PERSISTENCE
#
# NETWORK TIMEOUT DOES NOT MEAN
# THE EXCHANGE REJECTED THE ORDER.
#
# DO NOT BLINDLY RESUBMIT.
# ============================================================

def unit_13_mark_ack_unknown(
    client_order_id,
    error
):

    db = unit_13_db()

    try:

        db.execute(
            """
            UPDATE unit13_orders

            SET

                status = 'ACK_UNKNOWN',

                last_error = ?,

                updated_at = ?

            WHERE client_order_id = ?

            AND status NOT IN (

                'FILLED',

                'REJECTED',

                'CANCELED',

                'EXPIRED'
            )
            """,

            (

                str(error)[:1000],

                unit_13_now(),

                client_order_id
            )
        )

        db.commit()

    finally:

        db.close()

    return unit_13_get_order(
        client_order_id
    )


# ============================================================
# 13.55 INCREMENTAL FILL PRICE
#
# EXCHANGE AVERAGE PRICE IS CUMULATIVE.
#
# INCREMENTAL VALUE =
#
# NEW CUMULATIVE VALUE
# MINUS PREVIOUS CUMULATIVE VALUE.
# ============================================================

def unit_13_incremental_fill_price(
    previous_quantity,
    previous_average,
    cumulative_quantity,
    cumulative_average
):

    previous_quantity = Decimal(
        str(previous_quantity)
    )

    cumulative_quantity = Decimal(
        str(cumulative_quantity)
    )

    delta = (

        cumulative_quantity

        - previous_quantity
    )

    if delta <= 0:

        return None

    if cumulative_average is None:

        return None

    cumulative_average = Decimal(
        str(cumulative_average)
    )

    if previous_quantity == 0:

        return cumulative_average

    if previous_average is None:

        return None

    previous_average = Decimal(
        str(previous_average)
    )

    incremental_value = (

        cumulative_quantity

        * cumulative_average

        - previous_quantity

        * previous_average
    )

    if incremental_value <= 0:

        return None

    return incremental_value / delta


# ============================================================
# 13.56 ATOMIC CONFIRMED CLOSE ACCOUNTING
#
# SAME TRANSACTION UPDATES:
#
# ORDER CONFIRMED QUANTITY
# ORDER ACCOUNTED QUANTITY
# INDEPENDENT LOT REMAINING QUANTITY
# TP STAGE FILLED QUANTITY
# ESTIMATED REALIZED PROFIT
# STAGE COMPLETION
#
# NO DUPLICATE FILL ACCOUNTING.
# ============================================================

def unit_13_account_close_response(
    config,
    client_order_id,
    response,
    contract=None,
    require_identity=True
):

    details = unit_13_response_details(
        response
    )

    fees = unit_13_fee_configuration(

        config,

        contract
    )

    db = unit_13_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        order_row = db.execute(
            """
            SELECT *

            FROM unit13_orders

            WHERE client_order_id = ?
            """,

            (client_order_id,)
        ).fetchone()

        if order_row is None:

            raise ValueError(
                "CLOSE ORDER NOT FOUND"
            )

        order = dict(order_row)

        if not unit_13_order_identity_matches(

            order,

            details,

            require_identity
        ):

            raise ValueError(
                "EXCHANGE ORDER IDENTITY CONFLICT"
            )

        lot_row = db.execute(
            """
            SELECT *

            FROM unit13_lots

            WHERE lot_id = ?
            """,

            (order["lot_id"],)
        ).fetchone()

        if lot_row is None:

            raise ValueError(
                "ORDER LOT NOT FOUND"
            )

        lot = dict(lot_row)

        previous_confirmed = Decimal(

            order["confirmed_quantity"]
        )

        previous_accounted = Decimal(

            order["accounted_quantity"]
        )

        requested = Decimal(

            order["requested_quantity"]
        )

        cumulative = details[
            "filled_quantity"
        ]

        # Acknowledgments without fill
        # quantity cannot erase fills.

        if not details["quantity_reported"]:

            cumulative = previous_confirmed

        if cumulative < previous_confirmed:

            db.commit()

            return {

                "status":
                    order["status"],

                "reason":
                    "STALE_EXCHANGE_RESPONSE",

                "accounted_delta":
                    Decimal("0"),

                "client_order_id":
                    client_order_id,
            }

        if cumulative > requested:

            raise ValueError(
                "EXCHANGE FILL EXCEEDS REQUEST"
            )

        if order["status"] in (
            UNIT_13_TERMINAL_STATES
        ):

            if cumulative != previous_confirmed:

                raise ValueError(
                    "TERMINAL ORDER FILL CONFLICT"
                )

            db.commit()

            return {

                "status":
                    order["status"],

                "reason":
                    "TERMINAL_ORDER_ALREADY_ACCOUNTED",

                "accounted_delta":
                    Decimal("0"),

                "client_order_id":
                    client_order_id,
            }

        delta = (

            cumulative

            - previous_accounted
        )

        remaining = Decimal(

            lot["remaining_quantity"]
        )

        if delta < 0:

            raise ValueError(
                "NEGATIVE ACCOUNTING DELTA"
            )

        if delta > remaining:

            raise ValueError(
                "CONFIRMED CLOSE EXCEEDS LOT"
            )

        average = details[
            "average_fill_price"
        ]

        incremental_price = (
            unit_13_incremental_fill_price(

                previous_accounted,

                order["average_fill_price"],

                cumulative,

                average
            )
        )

        pnl_delta = None

        if delta > 0:

            stage_columns = {

                "TP1":
                    "tp1_filled",

                "TP2":
                    "tp2_filled",

                "TP3":
                    "tp3_filled",

                "BREAK_EVEN":
                    "break_even_filled",
            }

            column = stage_columns[
                order["stage"]
            ]

            stage_filled = (

                Decimal(lot[column])

                + delta
            )

            tp_closed = (

                Decimal(
                    lot["tp_closed_quantity"]
                )

                + delta
            )

            remaining = (
                unit_13_remaining_quantity(

                    lot["original_quantity"],

                    tp_closed,

                    lot["external_closed_quantity"],

                    lot["restored_quantity"]
                )
            )

            realized = Decimal(

                lot["estimated_realized_pnl"]
            )

            if incremental_price is not None:

                pnl = unit_13_net_pnl(

                    lot["direction"],

                    lot["entry_price"],

                    incremental_price,

                    delta,

                    lot["contract_multiplier"],

                    fees["entry_fee_rate"],

                    fees["exit_fee_rate"]
                )

                pnl_delta = pnl[
                    "estimated_net_pnl"
                ]

                realized += pnl_delta

            lot[column] = unit_13_amount(
                stage_filled
            )

            lot["remaining_quantity"] = (
                unit_13_amount(remaining)
            )

            stage_state = (
                unit_13_stage_completion(lot)
            )

            now = unit_13_now()

            updates = {

                column:

                    unit_13_amount(
                        stage_filled
                    ),

                "tp_closed_quantity":

                    unit_13_amount(
                        tp_closed
                    ),

                "remaining_quantity":

                    unit_13_amount(
                        remaining
                    ),

                "estimated_realized_pnl":

                    unit_13_amount(
                        realized
                    ),

                "tp1_completed":

                    int(
                        stage_state[
                            "tp1_completed"
                        ]
                    ),

                "tp2_completed":

                    int(
                        stage_state[
                            "tp2_completed"
                        ]
                    ),

                "break_even_armed":

                    int(
                        stage_state[
                            "break_even_armed"
                        ]
                    ),

                "tp3_armed":

                    int(
                        stage_state[
                            "tp3_armed"
                        ]
                    ),

                "status":

                    "CLOSED"

                    if remaining == 0

                    else "ACTIVE",

                "closed_at":

                    now

                    if remaining == 0

                    else None,

                "updated_at":
                    now,
            }

            assignments = ",".join(

                key + " = ?"

                for key in updates
            )

            db.execute(

                "UPDATE unit13_lots SET "

                + assignments

                + " WHERE lot_id = ?",

                tuple(updates.values())

                + (lot["lot_id"],)
            )

            unit_13_event(

                db,

                lot["lot_id"],

                "CONFIRMED_CLOSE_FILL",

                {

                    "client_order_id":
                        client_order_id,

                    "exchange_order_id":

                        details[
                            "exchange_order_id"
                        ],

                    "stage":
                        order["stage"],

                    "incremental_quantity":
                        delta,

                    "cumulative_quantity":
                        cumulative,

                    "incremental_fill_price":
                        incremental_price,

                    "estimated_pnl_delta":
                        pnl_delta,

                    "pnl_price_available":

                        incremental_price
                        is not None,

                    "remaining_quantity":
                        remaining,
                }
            )

        status = details["status"]

        if (

            status == "FILLED"

            and cumulative < requested
        ):

            status = "ACK_UNKNOWN"

        if (

            status == "ACKNOWLEDGED"

            and cumulative > 0
        ):

            status = "PARTIALLY_FILLED"

        exchange_id = (

            details["exchange_order_id"]

            or order["exchange_order_id"]
        )

        if average is None:

            if cumulative == previous_confirmed:

                average = order[
                    "average_fill_price"
                ]

        db.execute(
            """
            UPDATE unit13_orders

            SET

                confirmed_quantity = ?,

                accounted_quantity = ?,

                average_fill_price = ?,

                exchange_order_id = ?,

                status = ?,

                exchange_response = ?,

                last_error = ?,

                updated_at = ?

            WHERE client_order_id = ?
            """,

            (

                unit_13_amount(cumulative),

                unit_13_amount(cumulative),

                (

                    unit_13_amount(average)

                    if average is not None

                    else None
                ),

                exchange_id,

                status,

                unit_13_json(response),

                (

                    "FILL_PRICE_UNAVAILABLE"

                    if cumulative > 0
                    and average is None

                    else None
                ),

                unit_13_now(),

                client_order_id
            )
        )

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()

    return {

        "client_order_id":
            client_order_id,

        "lot_id":
            order["lot_id"],

        "stage":
            order["stage"],

        "status":
            status,

        "confirmed_quantity":
            cumulative,

        "accounted_delta":
            delta,

        "remaining_quantity":
            remaining,

        "incremental_fill_price":
            incremental_price,

        "estimated_pnl_delta":
            pnl_delta,

        "exchange_order_id":
            exchange_id,

        "reason":
            "EXCHANGE_RESPONSE_ACCOUNTED",
    }


# ============================================================
# 13.57 DIRECT TP CLOSE SUBMISSION
#
# NO AVAILABLE BALANCE CHECK.
# NO ENTRY MARGIN CHECK.
# NO BOT_MODE CHECK.
# NO ENTRY SIGNAL REQUALIFICATION.
# ============================================================

def unit_13_submit_close(
    config,
    action,
    context,
    contract=None
):

    endpoints = unit_13_execution_endpoints(
        context
    )

    with UNIT_13_LOCK:

        reservation = unit_13_reserve_close(

            action,

            context
        )

        client_id = reservation[
            "client_order_id"
        ]

        if not reservation["created"]:

            return {

                "client_order_id":
                    client_id,

                "status":
                    "CLOSE_RECONCILIATION",

                "exchange_write":
                    False,

                "reason":
                    reservation["reason"],
            }

        payload = reservation["payload"]

        log(

            "UNIT 13 DIRECT CLOSE PAYLOAD = "

            + unit_13_json(payload)
        )

        try:

            response = (
                unit_13_v4_signed_request(

                    "POST",

                    endpoints["order"],

                    payload,

                    context
                )
            )

            result = (
                unit_13_account_close_response(

                    config,

                    client_id,

                    response,

                    contract,

                    require_identity=False
                )
            )

            result["exchange_write"] = True

            return result

        except Exception as exc:

            unit_13_mark_ack_unknown(

                client_id,

                str(exc)
            )

            return {

                "client_order_id":
                    client_id,

                "lot_id":
                    action["lot_id"],

                "stage":
                    action["stage"],

                "status":
                    "ACK_UNKNOWN",

                "accounted_delta":
                    Decimal("0"),

                "exchange_write":
                    True,

                "reason":
                    str(exc),
            }


# ============================================================
# 13.58 ORIGINAL ORDER HISTORY RETRIEVAL
# ============================================================

def unit_13_response_records(response):

    if isinstance(response, list):

        return response

    if not isinstance(response, dict):

        raise ValueError(
            "INVALID ORDER HISTORY RESPONSE"
        )

    if "code" in response:

        code = str(response["code"])

        if code not in (
            "0", "00000", "200"
        ):

            raise RuntimeError(

                "ORDER HISTORY API ERROR: "

                + code
            )

    for key in (

        "data",

        "orders",

        "orderList",

        "list",

        "rows",

        "records"
    ):

        if key not in response:

            continue

        value = response[key]

        if isinstance(value, list):

            return value

        if isinstance(value, dict):

            return unit_13_response_records(
                value
            )

    if (

        response.get("orderId")

        or response.get("clientOrderId")
    ):

        return [response]

    raise ValueError(
        "ORDER HISTORY RECORDS UNAVAILABLE"
    )


def unit_13_v4_history(
    symbol,
    context,
    page=0
):

    endpoints = unit_13_execution_endpoints(
        context
    )

    response = unit_13_v4_signed_request(

        "GET",

        endpoints["history"],

        {

            "symbol":
                symbol,

            "limit":
                500,

            "page":
                page,
        },

        context
    )

    return unit_13_response_records(
        response
    )


# ============================================================
# 13.59 EXACT HISTORY ORDER SELECTION
#
# NO FALLBACK TO UNRELATED ORDERS.
# ============================================================

def unit_13_find_history_order(
    order,
    history
):

    matches = []

    for record in history:

        if not isinstance(record, dict):

            continue

        try:

            details = (
                unit_13_response_details(
                    record
                )
            )

            if unit_13_order_identity_matches(

                order,

                details,

                require_identity=True
            ):

                matches.append(

                    (record, details)
                )

        except Exception:

            continue

    if not matches:

        return None

    exchange_ids = {

        str(
            details["exchange_order_id"]
        )

        for _, details in matches

        if details["exchange_order_id"]
    }

    if len(exchange_ids) > 1:

        raise ValueError(
            "MULTIPLE EXCHANGE ORDER IDENTITIES"
        )

    def priority(item):

        record, details = item

        terminal = int(

            details["status"]

            in UNIT_13_TERMINAL_STATES
        )

        timestamp = (

            record.get("updateTime")

            or record.get("updatedTime")

            or record.get("time")

            or 0
        )

        try:

            timestamp = int(timestamp)

        except Exception:

            timestamp = 0

        return (

            details["filled_quantity"],

            terminal,

            timestamp
        )

    matches.sort(

        key=priority,

        reverse=True
    )

    return matches[0][0]


# ============================================================
# 13.60 RECONCILE ONE PERSISTENT ORDER
#
# ACK_UNKNOWN REMAINS RECONCILABLE
# ACROSS SCANS AND RESTARTS.
# ============================================================

def unit_13_reconcile_order(
    config,
    order,
    context,
    history=None,
    contract=None
):

    if order["account_id"] != context[
        "account_id"
    ]:

        raise ValueError(
            "RECONCILIATION ACCOUNT CONFLICT"
        )

    if history is None:

        history = unit_13_v4_history(

            order["order_symbol"],

            context
        )

    record = unit_13_find_history_order(

        order,

        history
    )

    if record is None:

        return {

            "client_order_id":

                order["client_order_id"],

            "lot_id":
                order["lot_id"],

            "stage":
                order["stage"],

            "status":
                order["status"],

            "accounted_delta":
                Decimal("0"),

            "reason":
                "ORDER_NOT_YET_IN_HISTORY",

            "exchange_write":
                False,
        }

    result = unit_13_account_close_response(

        config,

        order["client_order_id"],

        record,

        contract,

        require_identity=True
    )

    result["exchange_write"] = False

    return result


# ============================================================
# 13.61 ACCOUNT-WIDE ORDER RECONCILIATION
#
# HISTORY FETCHED ONCE PER SYMBOL.
#
# FAILURE OF ONE SYMBOL DOES NOT
# TERMINATE OTHER SYMBOL MANAGEMENT.
# ============================================================

def unit_13_reconcile_pending_orders(
    config,
    context,
    contracts=None
):

    contracts = contracts or {}

    pending = unit_13_pending_orders(

        context["account_id"]
    )

    history_cache = {}

    history_errors = {}

    results = []

    errors = []

    for order in pending:

        symbol = order["order_symbol"]

        if symbol not in history_cache:

            if symbol not in history_errors:

                try:

                    history_cache[symbol] = (

                        unit_13_v4_history(

                            symbol,

                            context
                        )
                    )

                except Exception as exc:

                    history_errors[symbol] = (

                        str(exc)
                    )

        if symbol in history_errors:

            errors.append({

                "client_order_id":

                    order["client_order_id"],

                "symbol":
                    symbol,

                "error":

                    history_errors[symbol],
            })

            continue

        try:

            lot = unit_13_get_lot(

                order["lot_id"]
            )

            contract = (

                contracts.get(
                    lot["market_symbol"]
                )

                if lot is not None

                else None
            )

            result = unit_13_reconcile_order(

                config,

                order,

                context,

                history_cache[symbol],

                contract
            )

            results.append(result)

        except Exception as exc:

            errors.append({

                "client_order_id":

                    order["client_order_id"],

                "symbol":
                    symbol,

                "error":
                    str(exc),
            })

    return {

        "pending_order_count":
            len(pending),

        "reconciliation_results":
            results,

        "reconciliation_errors":
            errors,

        "history_errors":
            history_errors,

        "exchange_write":
            False,
    }


# ============================================================
# 13.62 EXISTING POSITION ADOPTION
#
# INDEPENDENT ACTIVE POSITION SELECTION.
#
# ADOPT ONLY EXPLICITLY IDENTIFIED
# EXISTING ORIGINAL POSITIONS.
#
# NEVER ADOPT AN OPPOSITE HEDGE
# AUTOMATICALLY AS A NEW E0.
# ============================================================

def unit_13_adopt_existing_position(
    config,
    context,
    position,
    market_symbol,
    ownership,
    contract=None
):

    if ownership.get(
        "position_type"
    ) != "E0":

        raise ValueError(
            "EXISTING E0 OWNERSHIP UNAVAILABLE"
        )

    if ownership.get(
        "ownership_confirmed"
    ) is not True:

        raise ValueError(
            "EXISTING POSITION OWNERSHIP UNKNOWN"
        )

    lot_id = ownership["lot_id"]

    symbol = (

        position.get("order_symbol")

        or position["symbol"]
    )

    direction = (

        position.get("direction")

        or position["side"]
    )

    existing = unit_13_get_lot(
        lot_id
    )

    if existing is not None:

        return existing

    active = unit_13_active_lots(

        context["account_id"],

        symbol,

        direction
    )

    owned_quantity = sum(

        (

            Decimal(
                lot["remaining_quantity"]
            )

            for lot in active
        ),

        Decimal("0")
    )

    exchange_quantity = unit_13_v4_D(

        position["size"]
    )

    adopt_quantity = unit_13_v4_D(

        ownership["owned_quantity"]
    )

    if adopt_quantity > (

        exchange_quantity - owned_quantity
    ):

        raise ValueError(
            "EXISTING POSITION ALREADY ACCOUNTED"
        )

    handover = {

        "lot_id":
            lot_id,

        "account_id":

            context["account_id"],

        "execution_environment":

            context["execution_environment"],

        "market_symbol":
            market_symbol,

        "order_symbol":
            symbol,

        "direction":
            direction,

        "position_type":
            "E0",

        "confirmed_quantity":
            adopt_quantity,

        "entry_price":

            ownership["entry_price"],

        "actual_leverage":

            position["leverage"],

        "exchange_position_id":

            position.get("position_id"),

        "fill_confirmed":
            True,

        "entry_order_terminal":
            True,

        "source":
            "EXISTING_POSITION_ADOPTION",
    }

    return unit_13_register_lot(

        config,

        handover,

        contract
    )


# ============================================================
# 13.63 EXISTING POSITION OWNERSHIP REPORT
#
# REPORT UNASSIGNED QUANTITIES.
#
# NO ARBITRARY ASSIGNMENT OF
# AGGREGATE EXCHANGE POSITION SIZE.
# ============================================================

def unit_13_position_ownership_report(
    context,
    position_snapshot
):

    if not position_snapshot.get(
        "positions_received"
    ):

        return {

            "positions_received":
                False,

            "ownership":
                [],

            "unassigned_positions":
                [],
        }

    ownership = []

    unassigned = []

    positions = position_snapshot.get(

        "open_positions",

        []
    )

    for position in positions:

        symbol = (

            position.get("order_symbol")

            or position.get("symbol")
        )

        direction = (

            position.get("direction")

            or position.get("side")
        )

        size = Decimal(

            str(position["size"])
        )

        lots = unit_13_active_lots(

            context["account_id"],

            symbol,

            direction
        )

        owned = sum(

            (

                Decimal(
                    lot["remaining_quantity"]
                )

                for lot in lots
            ),

            Decimal("0")
        )

        item = {

            "order_symbol":
                symbol,

            "direction":
                direction,

            "exchange_quantity":
                size,

            "unit13_owned_quantity":
                owned,

            "unassigned_quantity":

                max(

                    Decimal("0"),

                    size - owned
                ),

            "ownership_shortfall":

                max(

                    Decimal("0"),

                    owned - size
                ),

            "lot_ids":

                [

                    lot["lot_id"]

                    for lot in lots
                ],
        }

        ownership.append(item)

        if item["unassigned_quantity"] > 0:

            unassigned.append(item)

    return {

        "positions_received":
            True,

        "ownership":
            ownership,

        "unassigned_positions":
            unassigned,
    }


# ============================================================
# 13.64 IMPORT CONFIRMED MANAGEMENT HANDOVERS
#
# E0 FROM UNIT 12.
# B1-B5 FROM UNIT 14.
# HEDGE CLOSE AND RECOVERY OPEN
# FROM UNIT 14.
# ============================================================

def unit_13_import_management_handovers(
    config,
    context,
    entry_handovers=None,
    backup_handovers=None,
    external_movements=None,
    contracts=None
):

    contracts = contracts or {}

    imported = []

    movements = []

    errors = []

    for position_type, handovers in (

        ("E0", entry_handovers or []),

        ("BACKUP", backup_handovers or [])
    ):

        for handover in handovers:

            try:

                if handover["account_id"] != context[
                    "account_id"
                ]:

                    raise ValueError(
                        "HANDOVER ACCOUNT CONFLICT"
                    )

                if handover[
                    "execution_environment"
                ] != context[
                    "execution_environment"
                ]:

                    raise ValueError(
                        "HANDOVER ENVIRONMENT CONFLICT"
                    )

                contract = contracts.get(

                    handover["market_symbol"]
                )

                if position_type == "E0":

                    existing = unit_13_get_lot(

                        handover["lot_id"]
                    )

                    if (

                        existing is None

                        and handover.get(
                            "active_ownership_confirmed"
                        ) is not True
                    ):

                        raise ValueError(
                            "ENTRY ACTIVE OWNERSHIP UNKNOWN"
                        )

                    lot = unit_13_register_lot(

                        config,

                        handover,

                        contract
                    )

                else:

                    lot = (
                        unit_13_register_backup_fill(

                            config,

                            handover,

                            contract
                        )
                    )

                imported.append(lot)

            except Exception as exc:

                errors.append({

                    "lot_id":

                        handover.get("lot_id"),

                    "handover_type":
                        position_type,

                    "error":
                        str(exc),
                })

    for movement in external_movements or []:

        try:

            if movement.get(
                "fill_confirmed"
            ) is not True:

                raise ValueError(
                    "MOVEMENT FILL UNCONFIRMED"
                )

            lot = unit_13_get_lot(

                movement["lot_id"]
            )

            if lot is None:

                raise ValueError(
                    "MOVEMENT LOT NOT FOUND"
                )

            if lot["account_id"] != context[
                "account_id"
            ]:

                raise ValueError(
                    "MOVEMENT ACCOUNT CONFLICT"
                )

            updated = (
                unit_13_apply_external_movement(

                    movement["lot_id"],

                    movement["movement_id"],

                    movement["movement_type"],

                    movement["quantity"],

                    movement.get(
                        "execution_price"
                    ),

                    movement.get(
                        "source_transaction_id"
                    )
                )
            )

            movements.append(updated)

        except Exception as exc:

            errors.append({

                "lot_id":

                    movement.get("lot_id"),

                "movement_id":

                    movement.get("movement_id"),

                "error":
                    str(exc),
            })

    return {

        "imported_lots":
            imported,

        "applied_movements":
            movements,

        "handover_errors":
            errors,
    }


# ============================================================
# 13.65 FRESH PHYSICAL POSITION SNAPSHOT
#
# POSITION ENDPOINT ONLY.
#
# NO BALANCE DEPENDENCY.
# ============================================================

def unit_13_refresh_positions(context):

    return unit_8_account_positions(

        context
    )


# ============================================================
# 13.66 FRESH LOT MARKET PRICE
#
# REFRESH PRICE BETWEEN ACTUAL
# TP STAGE EXECUTIONS.
#
# RETAIN CURRENT DYNAMIC ATR
# FROM THE MARKET ANALYSIS SCAN.
# ============================================================

def unit_13_refresh_market_data(
    config,
    market_symbol,
    market_data
):

    snapshot = weex_mark_price(

        symbol=market_symbol,

        config=config
    )

    if not isinstance(snapshot, dict):

        raise ValueError(
            "FRESH MARK PRICE UNAVAILABLE"
        )

    reported_symbol = (

        snapshot.get("symbol")

        or snapshot.get("market_symbol")
    )

    if reported_symbol != market_symbol:

        raise ValueError(
            "FRESH MARKET SYMBOL CONFLICT"
        )

    mark = snapshot.get("price")

    if mark is None:

        mark = snapshot.get(
            "mark_price"
        )

    mark = unit_13_v4_D(mark)

    updated = dict(market_data)

    previous = dict(

        updated.get(market_symbol, {})
    )

    previous.update({

        "market_symbol":
            market_symbol,

        "symbol":
            market_symbol,

        "price":
            mark,

        "mark_price":
            mark,

        "live_mark_price":
            mark,

        "exchange_time_ms":

            snapshot.get(
                "exchange_time_ms"
            ),
    })

    updated[market_symbol] = previous

    return updated


# ============================================================
# 13.67 INDEPENDENT LOT EXECUTION LOOP
#
# TP1 CONFIRMED:
# REFRESH POSITION.
# REFRESH MARK.
# REASSESS TP2 IMMEDIATELY.
#
# NO ARTIFICIAL STAGE COOLDOWN.
# ============================================================

def unit_13_execute_lot(
    config,
    context,
    lot_id,
    market_data,
    position_snapshot,
    contract=None,
    external_pending_quantity=0
):

    actions = []

    executions = []

    errors = []

    current_market_data = market_data

    current_positions = position_snapshot

    for progression in range(

        UNIT_13_MAX_STAGE_PROGRESSIONS
    ):

        lot = unit_13_get_lot(lot_id)

        if lot is None:

            break

        if lot["status"] != "ACTIVE":

            break

        try:

            # Always refresh physical
            # closing capacity before POST.

            current_positions = (

                unit_13_refresh_positions(
                    context
                )
            )

            current_market_data = (

                unit_13_refresh_market_data(

                    config,

                    lot["market_symbol"],

                    current_market_data
                )
            )

            action = unit_13_select_tp_action(

                config,

                lot,

                current_market_data,

                current_positions,

                contract,

                external_pending_quantity
            )

            actions.append(action)

            if not action["action_ready"]:

                break

            result = unit_13_submit_close(

                config,

                action,

                context,

                contract
            )

            executions.append(result)

            client_id = result.get(
                "client_order_id"
            )

            if not client_id:

                break

            order = unit_13_get_order(
                client_id
            )

            if order is None:

                break

            # Attempt immediate reconciliation
            # of the original order identity.

            if order["status"] in (
                UNIT_13_PENDING_STATES
            ):

                try:

                    reconciled = (
                        unit_13_reconcile_order(

                            config,

                            order,

                            context,

                            contract=contract
                        )
                    )

                    executions.append(
                        reconciled
                    )

                except Exception as exc:

                    errors.append({

                        "client_order_id":
                            client_id,

                        "error":
                            str(exc),
                    })

                order = unit_13_get_order(
                    client_id
                )

            if order["status"] in (
                UNIT_13_PENDING_STATES
            ):

                break

            if order["status"] != "FILLED":

                break

            if Decimal(
                order["confirmed_quantity"]
            ) <= 0:

                break

            updated = unit_13_get_lot(
                lot_id
            )

            if updated["status"] == "CLOSED":

                break

            # TP1 and TP2 can progress
            # in the same scan after
            # confirmed actual fills.

            if order["stage"] not in (

                "TP1",

                "TP2"
            ):

                break

        except Exception as exc:

            errors.append({

                "lot_id":
                    lot_id,

                "progression":
                    progression,

                "error":
                    str(exc),
            })

            break

    return {

        "lot_id":
            lot_id,

        "actions":
            actions,

        "executions":
            executions,

        "errors":
            errors,

        "final_lot":

            unit_13_get_lot(lot_id),

        "exchange_write":

            any(

                item.get(
                    "exchange_write", False
                )

                for item in executions
            ),
    }


# ============================================================
# 13.68 COMPLETE ACCOUNT-WIDE MANAGEMENT
#
# EVERY ACTIVE LOT IS INDEPENDENT.
#
# LONG AND SHORT ARE INDEPENDENT.
#
# E0 AND B1-B5 ARE INDEPENDENT.
#
# NO ENTRY ELIGIBILITY DEPENDENCY.
# ============================================================

def unit_13_manage_active_lots(
    config,
    context,
    market_data,
    position_snapshot,
    contracts=None,
    external_pending=None
):

    contracts = contracts or {}

    external_pending = (

        external_pending or {}
    )

    lots = unit_13_active_lots(

        context["account_id"]
    )

    position_results = []

    errors = []

    for lot in lots:

        try:

            key = (

                lot["order_symbol"],

                lot["direction"]
            )

            result = unit_13_execute_lot(

                config,

                context,

                lot["lot_id"],

                market_data,

                position_snapshot,

                contracts.get(

                    lot["market_symbol"]
                ),

                external_pending.get(

                    key,

                    Decimal("0")
                )
            )

            position_results.append(result)

        except Exception as exc:

            errors.append({

                "lot_id":

                    lot["lot_id"],

                "order_symbol":

                    lot["order_symbol"],

                "direction":

                    lot["direction"],

                "error":
                    str(exc),
            })

    return {

        "active_lot_count":
            len(lots),

        "position_results":
            position_results,

        "management_errors":
            errors,

        "exchange_write":

            any(

                item["exchange_write"]

                for item in position_results
            ),

        "management_continues":
            True,
    }


# ============================================================
# 13.69 UNIT 14 INDEPENDENT LOT HANDOVER
#
# UNIT 14 RECEIVES ACTUAL REMAINING
# E0 QUANTITY AND TP1 COMPLETION.
#
# NO CUMULATIVE EXCHANGE POSITION
# SUBSTITUTION.
# ============================================================

def unit_13_protection_handover(
    account_id
):

    lots = unit_13_active_lots(
        account_id
    )

    original_positions = []

    backup_positions = []

    for lot in lots:

        item = {

            "lot_id":
                lot["lot_id"],

            "account_id":
                lot["account_id"],

            "execution_environment":

                lot["execution_environment"],

            "market_symbol":

                lot["market_symbol"],

            "order_symbol":

                lot["order_symbol"],

            "direction":
                lot["direction"],

            "position_type":

                lot["position_type"],

            "parent_cycle_id":

                lot["parent_cycle_id"],

            "original_entry":

                Decimal(
                    lot["entry_price"]
                ),

            "original_quantity":

                Decimal(
                    lot["original_quantity"]
                ),

            "remaining_quantity":

                Decimal(
                    lot["remaining_quantity"]
                ),

            "actual_leverage":

                Decimal(
                    lot["leverage"]
                ),

            "tp1_completed":

                bool(
                    lot["tp1_completed"]
                ),

            "tp2_completed":

                bool(
                    lot["tp2_completed"]
                ),

            "tp3_armed":

                bool(
                    lot["tp3_armed"]
                ),

            "status":
                lot["status"],
        }

        if lot["position_type"] == "E0":

            original_positions.append(item)

        else:

            backup_positions.append(item)

    return {

        "original_positions":
            original_positions,

        "backup_positions":
            backup_positions,

        "original_position_count":
            len(original_positions),

        "backup_position_count":
            len(backup_positions),

        "independent_positions":
            True,

        "source":
            UNIT_13_VERSION,
    }


# ============================================================
# 13.70 COMPLETE UNIT 13 REPORTING
# ============================================================

def unit_13_report(result):

    log("=" * 72)

    log(
        "WEEX UNIT 13 V11"
    )

    log(
        "INDEPENDENT TP EXECUTION"
    )

    for label, key in (

        ("ENVIRONMENT",
         "execution_environment"),

        ("ACTIVE LOTS",
         "active_lot_count"),

        ("PENDING ORDERS",
         "pending_order_count"),

        ("POSITION EXISTS",
         "active_position_exists"),

        ("TP EXECUTION ATTEMPTED",
         "tp_execution_attempted"),

        ("TP EXECUTION COMPLETED",
         "tp_execution_completed"),

        ("EXCHANGE WRITE",
         "exchange_write"),

        ("STATUS",
         "status"),

        ("REASON",
         "reason")
    ):

        log(

            "UNIT 13 "

            + label

            + " = "

            + str(result.get(key))
        )

    for item in result.get(

        "position_results",

        []
    ):

        lot = item.get("final_lot")

        if lot:

            unit_13_lot_report(lot)

        actions = item.get(
            "actions", []
        )

        if actions:

            unit_13_action_report(

                actions[-1]
            )

        for execution in item.get(

            "executions",

            []
        ):

            log(

                "UNIT 13 EXECUTION = "

                + unit_13_json(execution)
            )

        for error in item.get(

            "errors",

            []
        ):

            log(

                "UNIT 13 LOT ERROR = "

                + unit_13_json(error)
            )

    for error in result.get(

        "errors",

        []
    ):

        log(

            "UNIT 13 ERROR = "

            + unit_13_json(error)
        )

    log("=" * 72)


# ============================================================
# 13.71 COMPLETE UNIT 13 CONTROLLER
#
# SINGLE MANAGEMENT ENTRY POINT.
#
# UNIT 12 NEW ENTRY IS OPTIONAL.
#
# UNIT 14 HANDOVER IS OPTIONAL.
#
# EXISTING REGISTERED POSITIONS
# CONTINUE TO BE MANAGED.
# ============================================================

def fresh_reconstruction_unit_13(
    config=None,
    unit_12_result=None,
    market_data=None,
    position_snapshot=None,
    contracts=None,
    backup_handovers=None,
    external_movements=None,
    existing_position_handovers=None,
    external_pending=None,
    context=None,
    report=True
):

    global UNIT_13_LAST_RESULT

    if config is None:

        config = FRESH_RECONSTRUCTION_CONFIG

    unit_12_result = (

        unit_12_result or {}
    )

    market_data = market_data or {}

    contracts = contracts or {}

    errors = []

    if context is None:

        context = unit_8_account_context(
            config
        )

    account_id = context[
        "account_id"
    ]

    environment = context[
        "execution_environment"
    ]

    with UNIT_13_LOCK:

        # ----------------------------------------------------
        # 1. RECONCILE PREVIOUS CLOSE ORDERS.
        # ----------------------------------------------------

        reconciliation = (

            unit_13_reconcile_pending_orders(

                config,

                context,

                contracts
            )
        )

        errors.extend(

            reconciliation[
                "reconciliation_errors"
            ]
        )

        # ----------------------------------------------------
        # 2. IMPORT CONFIRMED E0 AND BACKUP FILLS.
        # ----------------------------------------------------

        entry_handovers = (

            unit_12_result.get(

                "confirmed_fill_handovers",

                []
            )

            or []
        )

        handovers = (

            unit_13_import_management_handovers(

                config,

                context,

                entry_handovers,

                backup_handovers,

                external_movements,

                contracts
            )
        )

        errors.extend(

            handovers["handover_errors"]
        )

        # ----------------------------------------------------
        # 3. READ CURRENT PHYSICAL POSITIONS.
        # ----------------------------------------------------

        try:

            position_snapshot = (

                unit_13_refresh_positions(
                    context
                )
            )

        except Exception as exc:

            position_snapshot = {

                "account_id":
                    account_id,

                "positions_received":
                    False,

                "open_positions":
                    [],
            }

            errors.append({

                "section":
                    "POSITION_REFRESH",

                "error":
                    str(exc),
            })

        # ----------------------------------------------------
        # 4. ADOPT IDENTIFIED EXISTING POSITIONS.
        # ----------------------------------------------------

        adopted = []

        for handover in (

            existing_position_handovers or []
        ):

            try:

                position = (

                    unit_13_select_active_position(

                        position_snapshot,

                        account_id,

                        handover["order_symbol"],

                        handover["direction"]
                    )
                )

                if position is None:

                    continue

                lot = (

                    unit_13_adopt_existing_position(

                        config,

                        context,

                        position,

                        handover["market_symbol"],

                        handover,

                        contracts.get(

                            handover["market_symbol"]
                        )
                    )
                )

                adopted.append(lot)

            except Exception as exc:

                errors.append({

                    "section":
                        "EXISTING_POSITION_ADOPTION",

                    "lot_id":

                        handover.get("lot_id"),

                    "error":
                        str(exc),
                })

        # ----------------------------------------------------
        # 5. MANAGE ALL INDEPENDENT LOTS.
        # ----------------------------------------------------

        management = (

            unit_13_manage_active_lots(

                config,

                context,

                market_data,

                position_snapshot,

                contracts,

                external_pending
            )
        )

        errors.extend(

            management["management_errors"]
        )

        # ----------------------------------------------------
        # 6. REFRESH POSITION OWNERSHIP.
        # ----------------------------------------------------

        try:

            position_snapshot = (

                unit_13_refresh_positions(
                    context
                )
            )

        except Exception as exc:

            position_snapshot = {

                "account_id":
                    account_id,

                "positions_received":
                    False,

                "open_positions":
                    [],
            }

            errors.append({

                "section":
                    "FINAL_POSITION_REFRESH",

                "error":
                    str(exc),
            })

        ownership = (

            unit_13_position_ownership_report(

                context,

                position_snapshot
            )
        )

        # ----------------------------------------------------
        # 7. PREPARE UNIT 14 HANDOVER.
        # ----------------------------------------------------

        protection = (

            unit_13_protection_handover(

                account_id
            )
        )

        # ----------------------------------------------------
        # 8. BUILD FINAL RESULT.
        # ----------------------------------------------------

        execution_results = []

        for item in management[
            "position_results"
        ]:

            execution_results.extend(

                item["executions"]
            )

            errors.extend(

                item["errors"]
            )

        pending = unit_13_pending_orders(

            account_id
        )

        active = unit_13_active_lots(

            account_id
        )

        all_confirmations = (

            reconciliation[
                "reconciliation_results"
            ]

            + execution_results
        )

        completed = any(

            Decimal(

                str(

                    item.get(

                        "accounted_delta",

                        0
                    )
                )

            ) > 0

            for item in all_confirmations
        )

        if errors:

            status = (
                "MANAGEMENT_WITH_ERRORS"
            )

            reason = (
                "INDEPENDENT_MANAGEMENT_CONTINUES"
            )

        elif pending:

            status = (
                "ORDER_RECONCILIATION"
            )

            reason = (
                "PERSISTENT_PENDING_CLOSE_ORDERS"
            )

        elif active:

            status = "MONITORING"

            reason = (
                "ACTIVE_INDEPENDENT_LOTS"
            )

        elif ownership[
            "unassigned_positions"
        ]:

            status = (
                "UNASSIGNED_POSITIONS"
            )

            reason = (
                "EXISTING_POSITION_OWNERSHIP_REQUIRED"
            )

        else:

            status = "IDLE"

            reason = "NO_REGISTERED_ACTIVE_LOTS"

        result = {

            "unit":
                13,

            "version":
                UNIT_13_VERSION,

            "account_id":
                account_id,

            "execution_environment":
                environment,

            "status":
                status,

            "reason":
                reason,

            "read_only":
                False,

            "unit_12_status":

                unit_12_result.get("status"),

            "active_position_exists":

                bool(

                    position_snapshot.get(
                        "open_positions"
                    )

                    or active
                ),

            "position_exists":

                bool(

                    position_snapshot.get(
                        "open_positions"
                    )

                    or active
                ),

            "positions_received":

                position_snapshot.get(
                    "positions_received"
                ),

            "active_position_count":

                len(

                    position_snapshot.get(

                        "open_positions",

                        []
                    )
                ),

            "active_lot_count":
                len(active),

            "active_lots":
                active,

            "position_results":

                management["position_results"],

            "tp_management_required":

                bool(active),

            "tp_execution_attempted":

                management["exchange_write"],

            "tp_execution_completed":
                completed,

            "tp_execution_results":
                execution_results,

            "pending_order_count":
                len(pending),

            "pending_orders":
                pending,

            "reconciliation":
                reconciliation,

            "handovers":
                handovers,

            "adopted_positions":
                adopted,

            "position_snapshot":
                position_snapshot,

            "ownership":
                ownership,

            "protection_handover":
                protection,

            "original_positions":

                protection[
                    "original_positions"
                ],

            "backup_positions":

                protection[
                    "backup_positions"
                ],

            "exchange_write":

                management["exchange_write"],

            "management_continues":
                True,

            "errors":
                errors,

            "completed_at":
                unit_13_now(),
        }

        UNIT_13_LAST_RESULT = result

    if report:

        unit_13_report(result)

    return result


# ============================================================
# 13.72 UNIT 13 LAST RESULT ACCESS
#
# UNIT 15 REPORTING INTERFACE.
#
# NO NEW EXCHANGE ORDER.
# ============================================================

def unit_13_last_result():

    return UNIT_13_LAST_RESULT


# ============================================================
# 13.73 PERSISTENT REPORTING SUMMARY
#
# UNIT 15 CAN READ THIS INDEPENDENTLY
# OF BOT_MODE AND ENTRY STATUS.
# ============================================================

def unit_13_reporting_summary(
    account_id,
    start_time=None,
    end_time=None
):

    conditions = [

        "account_id = ?"
    ]

    parameters = [
        account_id
    ]

    if start_time is not None:

        conditions.append(
            "updated_at >= ?"
        )

        parameters.append(
            start_time
        )

    if end_time is not None:

        conditions.append(
            "updated_at <= ?"
        )

        parameters.append(
            end_time
        )

    sql = (

        "SELECT * FROM unit13_orders WHERE "

        + " AND ".join(conditions)
    )

    db = unit_13_db()

    try:

        rows = db.execute(

            sql,

            parameters

        ).fetchall()

        orders = [

            dict(row)

            for row in rows
        ]

        counts = {}

        for order in orders:

            stage = order["stage"]

            counts.setdefault(

                stage,

                {

                    "orders":
                        0,

                    "filled_orders":
                        0,

                    "confirmed_quantity":
                        Decimal("0"),
                }
            )

            counts[stage]["orders"] += 1

            if order["status"] == "FILLED":

                counts[stage][
                    "filled_orders"
                ] += 1

            counts[stage][
                "confirmed_quantity"
            ] += Decimal(

                order["confirmed_quantity"]
            )

        active = unit_13_active_lots(
            account_id
        )

        return {

            "account_id":
                account_id,

            "order_count":
                len(orders),

            "stage_summary":
                counts,

            "active_lot_count":
                len(active),

            "active_lots":
                active,

            "start_time":
                start_time,

            "end_time":
                end_time,

            "time_basis":
                "ORDER_LAST_UPDATED",

            "source":
                UNIT_13_VERSION,
        }

    finally:

        db.close()


# ============================================================
# 13.74 UNIT 13 FOUNDATION INITIALIZATION
#
# SQLITE INITIALIZATION ONLY.
#
# NO AUTOMATIC ORDER SUBMISSION.
# NO SEPARATE BACKGROUND WORKER.
#
# CONTINUOUS SCAN OWNS EXECUTION.
# ============================================================

def unit_13_initialize():

    db = unit_13_db()

    db.close()

    return {

        "unit":
            13,

        "version":
            UNIT_13_VERSION,

        "database":
            UNIT_13_DB_PATH,

        "initialized":
            True,

        "independent_lots":
            True,

        "independent_backup_tp":
            True,

        "exchange_write":
            False,
    }


# ============================================================
# END COMPLETE UNIT 13 V11
# PART 3 OF 3
#
# INDEPENDENT ACTIVE POSITION SELECTION.
#
# INDEPENDENT E0 AND B1-B5 TP1-TP3.
#
# DYNAMIC BREAK EVEN.
#
# DYNAMIC ATR TRAILING PROFIT.
#
# DIRECT WEEX MARKET CLOSE EXECUTION.
#
# PERSISTENT CLIENT ORDER IDENTITIES.
#
# ACK_UNKNOWN RECONCILIATION.
#
# ATOMIC INCREMENTAL FILL ACCOUNTING.
#
# ACTUAL REMAINING QUANTITY MANAGEMENT.
#
# UNIT 14 PROTECTION HANDOVER.
#
# UNIT 15 REPORTING INTERFACE.
#
# NO AVAILABLE BALANCE DEPENDENCY.
#
# NO BOT_MODE MANAGEMENT RESTRICTION.
#
# NO NEW ENTRY QUALIFICATION DEPENDENCY.
#
# NO SEPARATE CONTINUOUS WORKER.
#
# END UNIT 13 V11
# ===========================================================


# ============================================================
# START UNIT 14 V9
# PART 1 OF 3
#
# INDEPENDENT HEDGE AND RECOVERY FOUNDATION
# DYNAMIC ATR PROTECTION
# PERSISTENT EXECUTION STATE
# INDEPENDENT LONG AND SHORT CYCLES
#
# ZERO INDENTATION
# ============================================================

UNIT_14_VERSION = "UNIT14_V9"

UNIT_14_DB_PATH = (
    "/var/data/unit14_execution_v9.sqlite3"
)

UNIT_14_LOCK = threading.RLock()

UNIT_14_LAST_RESULT = None

UNIT_14_DEFAULT_ATR = "1,2,-1,-2"

UNIT_14_HEDGE_STAGES = (
    "H1",
    "H2",
    "R1",
    "R2",
)

UNIT_14_BACKUP_STAGES = (
    "B1",
    "B2",
    "B3",
    "B4",
    "B5",
)

UNIT_14_PENDING_STATES = (
    "SUBMITTING",
    "ACK_UNKNOWN",
    "ACKNOWLEDGED",
    "PARTIALLY_FILLED",
)

UNIT_14_TERMINAL_STATES = (
    "FILLED",
    "REJECTED",
    "CANCELED",
    "EXPIRED",
)


# ============================================================
# 14.01 DECIMAL FOUNDATION
# ============================================================

def unit_14_v3_D(
    value,
    name="NUMBER",
    allow_zero=True,
    allow_negative=False
):

    if value is None or isinstance(value, bool):

        raise ValueError(
            name + " UNAVAILABLE"
        )

    number = Decimal(str(value))

    if not number.is_finite():

        raise ValueError(
            name + " INVALID"
        )

    if not allow_negative and number < 0:

        raise ValueError(
            name + " NEGATIVE"
        )

    if not allow_zero and number == 0:

        raise ValueError(
            name + " ZERO"
        )

    return number


def unit_14_amount(value):

    number = Decimal(str(value))

    if number == 0:

        return "0"

    return format(
        number.normalize(),
        "f"
    )


def unit_14_v3_floor(value, step):

    value = unit_14_v3_D(value)

    step = unit_14_v3_D(
        step,
        allow_zero=False
    )

    return (
        (value / step).to_integral_value(
            rounding=ROUND_DOWN
        )
        * step
    )


def unit_14_ceil(value, step):

    value = unit_14_v3_D(value)

    step = unit_14_v3_D(
        step,
        allow_zero=False
    )

    return (
        (value / step).to_integral_value(
            rounding=ROUND_UP
        )
        * step
    )


def unit_14_now():

    return time.time()


def unit_14_json(value):

    return json.dumps(
        value,
        default=str,
        separators=(",", ":"),
        ensure_ascii=False
    )


# ============================================================
# 14.02 INDEPENDENT DIRECTION
# ============================================================

def unit_14_opposite_side(side):

    side = str(side).upper()

    if side == "LONG":

        return "SHORT"

    if side == "SHORT":

        return "LONG"

    raise ValueError(
        "INVALID POSITION DIRECTION"
    )


# ============================================================
# 14.03 PERSISTENT EXECUTION DATABASE
#
# ONE DATABASE.
#
# SEPARATE TABLES FOR:
#
# PROTECTION CYCLES
# STAGE TARGETS
# EXCHANGE ORDERS
# CONFIRMED TRANSACTIONS
# INDEPENDENT BACKUPS
# UNIT 13 HANDOVERS
# EXECUTION EVENTS
# ============================================================

def unit_14_db():

    Path(
        UNIT_14_DB_PATH
    ).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    db = sqlite3.connect(
        UNIT_14_DB_PATH,
        timeout=30,
        isolation_level=None
    )

    db.row_factory = sqlite3.Row

    db.execute(
        "PRAGMA journal_mode=WAL"
    )

    db.execute(
        "PRAGMA foreign_keys=ON"
    )

    db.execute(
        "PRAGMA busy_timeout=30000"
    )

    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS
        unit14_cycles (

            cycle_id TEXT PRIMARY KEY,

            lot_id TEXT NOT NULL,

            account_id TEXT NOT NULL,

            execution_environment TEXT NOT NULL,

            market_symbol TEXT NOT NULL,

            order_symbol TEXT NOT NULL,

            direction TEXT NOT NULL,

            opposite_direction TEXT NOT NULL,

            original_entry TEXT NOT NULL,

            original_quantity TEXT NOT NULL,

            protection_quantity TEXT NOT NULL,

            quantity_step TEXT NOT NULL,

            minimum_quantity TEXT NOT NULL,

            price_step TEXT NOT NULL,

            contract_multiplier TEXT NOT NULL,

            original_leverage TEXT NOT NULL,

            adverse_peak TEXT NOT NULL,

            latest_mark TEXT,

            dynamic_atr TEXT,

            h1_quantity TEXT NOT NULL,

            h2_quantity TEXT NOT NULL,

            hedge_closed_quantity
                TEXT NOT NULL DEFAULT '0',

            hedge_opened_quantity
                TEXT NOT NULL DEFAULT '0',

            recovery_closed_quantity
                TEXT NOT NULL DEFAULT '0',

            recovery_opened_quantity
                TEXT NOT NULL DEFAULT '0',

            recovery_started
                INTEGER NOT NULL DEFAULT 0,

            recovery_complete
                INTEGER NOT NULL DEFAULT 0,

            tp1_completed
                INTEGER NOT NULL DEFAULT 0,

            backup_started
                INTEGER NOT NULL DEFAULT 0,

            status TEXT NOT NULL,

            active_stage TEXT,

            created_at REAL NOT NULL,

            updated_at REAL NOT NULL,

            closed_at REAL
        );


        CREATE TABLE IF NOT EXISTS
        unit14_stage_targets (

            cycle_id TEXT NOT NULL,

            stage TEXT NOT NULL,

            close_target TEXT NOT NULL DEFAULT '0',

            open_target TEXT NOT NULL DEFAULT '0',

            closed_quantity TEXT NOT NULL DEFAULT '0',

            opened_quantity TEXT NOT NULL DEFAULT '0',

            activated INTEGER NOT NULL DEFAULT 0,

            completed INTEGER NOT NULL DEFAULT 0,

            activated_at REAL,

            completed_at REAL,

            updated_at REAL NOT NULL,

            PRIMARY KEY (
                cycle_id,
                stage
            ),

            FOREIGN KEY (cycle_id)
                REFERENCES unit14_cycles(cycle_id)
        );


        CREATE TABLE IF NOT EXISTS
        unit14_orders (

            client_order_id TEXT PRIMARY KEY,

            cycle_id TEXT NOT NULL,

            account_id TEXT NOT NULL,

            execution_environment TEXT NOT NULL,

            order_symbol TEXT NOT NULL,

            stage TEXT NOT NULL,

            action TEXT NOT NULL,

            direction TEXT NOT NULL,

            requested_quantity TEXT NOT NULL,

            confirmed_quantity
                TEXT NOT NULL DEFAULT '0',

            accounted_quantity
                TEXT NOT NULL DEFAULT '0',

            average_fill_price TEXT,

            exchange_order_id TEXT,

            status TEXT NOT NULL,

            request_payload TEXT,

            exchange_response TEXT,

            last_error TEXT,

            created_at REAL NOT NULL,

            updated_at REAL NOT NULL,

            FOREIGN KEY (cycle_id)
                REFERENCES unit14_cycles(cycle_id)
        );


        CREATE TABLE IF NOT EXISTS
        unit14_transactions (

            transaction_id TEXT PRIMARY KEY,

            cycle_id TEXT NOT NULL,

            client_order_id TEXT NOT NULL,

            stage TEXT NOT NULL,

            action TEXT NOT NULL,

            direction TEXT NOT NULL,

            quantity TEXT NOT NULL,

            cumulative_quantity TEXT NOT NULL,

            execution_price TEXT,

            estimated_realized_pnl TEXT,

            confirmed_realized_pnl TEXT,

            created_at REAL NOT NULL
        );


        CREATE TABLE IF NOT EXISTS
        unit14_backups (

            backup_id TEXT PRIMARY KEY,

            cycle_id TEXT NOT NULL,

            stage TEXT NOT NULL,

            lot_id TEXT NOT NULL,

            target_margin TEXT,

            target_quantity TEXT,

            confirmed_quantity
                TEXT NOT NULL DEFAULT '0',

            average_entry_price TEXT,

            actual_leverage TEXT,

            liquidation_reference TEXT,

            trigger_price TEXT,

            status TEXT NOT NULL,

            created_at REAL NOT NULL,

            updated_at REAL NOT NULL,

            UNIQUE (
                cycle_id,
                stage
            )
        );


        CREATE TABLE IF NOT EXISTS
        unit14_handovers (

            handover_id TEXT PRIMARY KEY,

            cycle_id TEXT NOT NULL,

            handover_type TEXT NOT NULL,

            lot_id TEXT NOT NULL,

            payload TEXT NOT NULL,

            delivered INTEGER NOT NULL DEFAULT 0,

            created_at REAL NOT NULL,

            delivered_at REAL
        );


        CREATE TABLE IF NOT EXISTS
        unit14_events (

            event_id INTEGER PRIMARY KEY AUTOINCREMENT,

            cycle_id TEXT,

            event_type TEXT NOT NULL,

            payload TEXT NOT NULL,

            created_at REAL NOT NULL
        );


        CREATE INDEX IF NOT EXISTS
        unit14_cycles_account_index

        ON unit14_cycles (
            account_id,
            status
        );


        CREATE INDEX IF NOT EXISTS
        unit14_orders_status_index

        ON unit14_orders (
            account_id,
            status
        );


        CREATE INDEX IF NOT EXISTS
        unit14_handovers_delivery_index

        ON unit14_handovers (
            delivered,
            cycle_id
        );


        CREATE UNIQUE INDEX IF NOT EXISTS
        unit14_one_active_cycle_per_lot

        ON unit14_cycles (
            account_id,
            lot_id
        )

        WHERE status != 'CLOSED';
        """
    )

    return db


# ============================================================
# 14.04 PERSISTENT EXECUTION EVENT
# ============================================================

def unit_14_event(
    db,
    cycle_id,
    event_type,
    payload
):

    db.execute(
        """
        INSERT INTO unit14_events (

            cycle_id,
            event_type,
            payload,
            created_at
        )

        VALUES (?, ?, ?, ?)
        """,

        (
            cycle_id,
            event_type,
            unit_14_json(payload),
            unit_14_now()
        )
    )


# ============================================================
# 14.05 INDEPENDENT CYCLE ACCESS
# ============================================================

def unit_14_get_cycle(cycle_id):

    db = unit_14_db()

    try:

        row = db.execute(
            """
            SELECT *

            FROM unit14_cycles

            WHERE cycle_id = ?
            """,

            (cycle_id,)
        ).fetchone()

        return dict(row) if row else None

    finally:

        db.close()


def unit_14_active_cycles(
    account_id,
    order_symbol=None,
    direction=None
):

    conditions = [

        "account_id = ?",

        "status != 'CLOSED'"
    ]

    parameters = [
        account_id
    ]

    if order_symbol is not None:

        conditions.append(
            "order_symbol = ?"
        )

        parameters.append(
            order_symbol
        )

    if direction is not None:

        conditions.append(
            "direction = ?"
        )

        parameters.append(
            direction
        )

    db = unit_14_db()

    try:

        rows = db.execute(

            "SELECT * FROM unit14_cycles WHERE "

            + " AND ".join(conditions)

            + " ORDER BY created_at",

            parameters
        ).fetchall()

        return [
            dict(row)
            for row in rows
        ]

    finally:

        db.close()


# ============================================================
# 14.06 INDEPENDENT ACTIVE POSITION SELECTION
#
# NO CUMULATIVE LONG AND SHORT MERGING.
#
# ORIGINAL LOT QUANTITY IS SUPPLIED
# BY UNIT 13.
#
# EXCHANGE POSITION QUANTITY IS USED
# FOR PHYSICAL EXECUTION CAPACITY.
# ============================================================

def unit_14_select_active_position(
    position_snapshot,
    account_id,
    order_symbol,
    direction
):

    if not position_snapshot.get(
        "positions_received"
    ):

        return None

    if position_snapshot.get(
        "account_id"
    ) != account_id:

        raise ValueError(
            "POSITION ACCOUNT CONFLICT"
        )

    matches = []

    for position in position_snapshot.get(
        "open_positions",
        []
    ):

        symbol = (
            position.get("order_symbol")
            or position.get("symbol")
        )

        side = (
            position.get("direction")
            or position.get("side")
        )

        if symbol != order_symbol:

            continue

        if str(side).upper() != direction:

            continue

        quantity = unit_14_v3_D(
            position.get("size", 0)
        )

        if quantity > 0:

            matches.append(position)

    if not matches:

        return None

    if len(matches) != 1:

        raise ValueError(
            "MULTIPLE PHYSICAL POSITION RECORDS"
        )

    return matches[0]


# ============================================================
# 14.07 DYNAMIC CONTRACT DETAILS
#
# NO HARDCODED SYMBOL.
# NO HARDCODED QUANTITY PRECISION.
# ============================================================

def unit_14_contract_details(
    market_symbol,
    contract=None
):

    if contract is None:

        contract = (
            unit_8_contract_specifications(
                market_symbol
            )
        )

    symbol = (
        contract.get("market_symbol")
        or contract.get("symbol")
    )

    if symbol != market_symbol:

        raise ValueError(
            "CONTRACT SYMBOL CONFLICT"
        )

    return {

        "market_symbol":
            market_symbol,

        "quantity_step":

            unit_14_v3_D(
                contract["quantity_step"],
                allow_zero=False
            ),

        "minimum_quantity":

            unit_14_v3_D(
                contract["minimum_quantity"],
                allow_zero=False
            ),

        "price_step":

            unit_14_v3_D(
                contract["price_step"],
                allow_zero=False
            ),

        "contract_multiplier":

            unit_14_v3_D(
                contract["contract_multiplier"],
                allow_zero=False
            ),

        "minimum_notional":

            unit_14_v3_D(
                contract.get(
                    "minimum_notional", 0
                )
            ),
    }


# ============================================================
# 14.08 SYMMETRICAL HEDGE QUANTITIES
#
# EXAMPLE:
#
# 13 UNITS WITH STEP 0.1:
#
# H1 = 6.5
# H2 = 6.5
#
# 13 UNITS WITH STEP 1:
#
# H1 = 6
# H2 = 7
#
# NO INVALID FRACTIONAL ORDER.
# ============================================================

def unit_14_symmetrical_quantities(
    quantity,
    quantity_step,
    minimum_quantity
):

    quantity = unit_14_v3_D(
        quantity,
        allow_zero=False
    )

    step = unit_14_v3_D(
        quantity_step,
        allow_zero=False
    )

    minimum = unit_14_v3_D(
        minimum_quantity,
        allow_zero=False
    )

    executable = unit_14_v3_floor(
        quantity,
        step
    )

    first = unit_14_v3_floor(
        executable / Decimal("2"),
        step
    )

    second = executable - first

    if first < minimum or second < minimum:

        first = (
            executable
            if executable >= minimum
            else Decimal("0")
        )

        second = Decimal("0")

    return {

        "original_quantity":
            quantity,

        "executable_quantity":
            executable,

        "h1_quantity":
            first,

        "h2_quantity":
            second,

        "unallocated_quantity":
            quantity - first - second,

        "exact_symmetry":
            first == second,

        "single_stage":
            second == 0,
    }


# ============================================================
# 14.09 ACCEPTED ATR CONFIGURATION
#
# H1 = +1
# H2 = +2
# R1 = -1
# R2 = -2
#
# RECOVERY DISTANCES ARE POSITIVE
# MAGNITUDES INTERNALLY.
#
# NO DUPLICATE RENDER ACCEPTANCE
# OR TELEGRAM NOTIFICATION.
# ============================================================

def unit_14_parse_atr_thresholds(raw):

    if isinstance(raw, dict):

        values = [

            raw["h1"],

            raw["h2"],

            raw["r1"],

            raw["r2"]
        ]

    elif isinstance(raw, str):

        values = raw.split(",")

    else:

        values = list(raw)

    if len(values) != 4:

        raise ValueError(
            "FOUR ATR THRESHOLDS REQUIRED"
        )

    h1, h2, r1, r2 = [

        unit_14_v3_D(

            value,

            allow_zero=False,

            allow_negative=True
        )

        for value in values
    ]

    if not (
        h2 > h1 > 0
        and r2 < r1 < 0
    ):

        raise ValueError(
            "INVALID ATR THRESHOLD ORDER"
        )

    return {

        "h1":
            h1,

        "h2":
            h2,

        "r1":
            r1,

        "r2":
            r2,

        "h1_multiplier":
            h1,

        "h2_multiplier":
            h2,

        "r1_multiplier":
            abs(r1),

        "r2_multiplier":
            abs(r2),

        "render_value":

            ",".join(

                unit_14_amount(value)

                for value in (
                    h1, h2, r1, r2
                )
            ),
    }


def unit_14_atr_thresholds(
    config,
    context
):

    accepted = (
        unit_8_accepted_hedge_thresholds(
            context
        )
    )

    return unit_14_parse_atr_thresholds(
        accepted
    )


# ============================================================
# 14.10 DYNAMIC ADVERSE PEAK
#
# LONG:
# LOWEST OBSERVED PRICE.
#
# SHORT:
# HIGHEST OBSERVED PRICE.
#
# PERSISTED THROUGH RESTART.
# ============================================================

def unit_14_update_adverse_peak(
    direction,
    original_entry,
    previous_peak,
    mark_price
):

    entry = unit_14_v3_D(
        original_entry,
        allow_zero=False
    )

    mark = unit_14_v3_D(
        mark_price,
        allow_zero=False
    )

    peak = (

        unit_14_v3_D(
            previous_peak,
            allow_zero=False
        )

        if previous_peak is not None

        else entry
    )

    if direction == "LONG":

        return min(
            entry,
            peak,
            mark
        )

    if direction == "SHORT":

        return max(
            entry,
            peak,
            mark
        )

    raise ValueError(
        "INVALID ADVERSE PEAK DIRECTION"
    )


# ============================================================
# 14.11 DYNAMIC ATR PRICE REFERENCES
#
# HEDGE REFERENCE:
# ORIGINAL ENTRY.
#
# RECOVERY REFERENCE:
# ADVERSE PEAK.
# ============================================================

def unit_14_atr_references(
    direction,
    original_entry,
    adverse_peak,
    dynamic_atr,
    thresholds
):

    entry = unit_14_v3_D(
        original_entry,
        allow_zero=False
    )

    peak = unit_14_v3_D(
        adverse_peak,
        allow_zero=False
    )

    atr = unit_14_v3_D(
        dynamic_atr,
        allow_zero=False
    )

    h1 = thresholds["h1_multiplier"]

    h2 = thresholds["h2_multiplier"]

    r1 = thresholds["r1_multiplier"]

    r2 = thresholds["r2_multiplier"]

    if direction == "LONG":

        prices = {

            "H1":
                entry - atr * h1,

            "H2":
                entry - atr * h2,

            "R1":
                peak + atr * r1,

            "R2":
                peak + atr * r2,
        }

    elif direction == "SHORT":

        prices = {

            "H1":
                entry + atr * h1,

            "H2":
                entry + atr * h2,

            "R1":
                peak - atr * r1,

            "R2":
                peak - atr * r2,
        }

    else:

        raise ValueError(
            "INVALID ATR DIRECTION"
        )

    return {

        "direction":
            direction,

        "original_entry":
            entry,

        "adverse_peak":
            peak,

        "dynamic_atr":
            atr,

        "H1":
            prices["H1"],

        "H2":
            prices["H2"],

        "R1":
            prices["R1"],

        "R2":
            prices["R2"],
    }


# ============================================================
# 14.12 INCLUSIVE ATR TRIGGERS
#
# EXECUTE AT THRESHOLD OR BEYOND.
#
# NO EXACT CROSSING REQUIREMENT.
# ============================================================

def unit_14_atr_triggers(
    direction,
    mark_price,
    references
):

    mark = unit_14_v3_D(
        mark_price,
        allow_zero=False
    )

    entry = references["original_entry"]

    peak = references["adverse_peak"]

    atr = references["dynamic_atr"]

    if direction == "LONG":

        adverse_distance = max(
            Decimal("0"),
            entry - mark
        )

        recovery_distance = max(
            Decimal("0"),
            mark - peak
        )

        h1 = mark <= references["H1"]

        h2 = mark <= references["H2"]

        r1 = mark >= references["R1"]

        r2 = mark >= references["R2"]

    elif direction == "SHORT":

        adverse_distance = max(
            Decimal("0"),
            mark - entry
        )

        recovery_distance = max(
            Decimal("0"),
            peak - mark
        )

        h1 = mark >= references["H1"]

        h2 = mark >= references["H2"]

        r1 = mark <= references["R1"]

        r2 = mark <= references["R2"]

    else:

        raise ValueError(
            "INVALID ATR TRIGGER DIRECTION"
        )

    return {

        "H1":
            h1,

        "H2":
            h2,

        "R1":
            r1,

        "R2":
            r2,

        "adverse_atr_index":
            adverse_distance / atr,

        "recovery_atr_index":
            recovery_distance / atr,

        "combined_hedge":
            h1 and h2,

        "combined_recovery":
            r1 and r2,
    }


# ============================================================
# 14.13 INITIALIZE INDEPENDENT E0 CYCLE
#
# USE UNIT 13 LOT ID.
#
# DO NOT CREATE A NEW CYCLE FROM
# AN OPPOSITE HEDGE POSITION.
#
# DO NOT CREATE HEDGE AFTER TP1.
# ============================================================

def unit_14_initialize_position_cycle(
    original_position,
    contract=None
):

    if original_position[
        "position_type"
    ] != "E0":

        return None

    if original_position.get(
        "tp1_completed"
    ):

        return None

    account_id = original_position[
        "account_id"
    ]

    lot_id = original_position[
        "lot_id"
    ]

    market_symbol = original_position[
        "market_symbol"
    ]

    direction = original_position[
        "direction"
    ]

    quantity = unit_14_v3_D(
        original_position[
            "remaining_quantity"
        ]
    )

    if quantity <= 0:

        return None

    details = unit_14_contract_details(
        market_symbol,
        contract
    )

    distribution = (
        unit_14_symmetrical_quantities(

            quantity,

            details["quantity_step"],

            details["minimum_quantity"]
        )
    )

    cycle_id = (

        "U14-"

        + hashlib.sha256(

            (
                account_id
                + ":"
                + lot_id
            ).encode("utf-8")

        ).hexdigest()[:32]
    )

    db = unit_14_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        existing = db.execute(
            """
            SELECT *

            FROM unit14_cycles

            WHERE cycle_id = ?
            """,

            (cycle_id,)
        ).fetchone()

        if existing is not None:

            db.commit()

            return dict(existing)

        now = unit_14_now()

        entry = unit_14_amount(

            original_position[
                "original_entry"
            ]
        )

        values = {

            "cycle_id":
                cycle_id,

            "lot_id":
                lot_id,

            "account_id":
                account_id,

            "execution_environment":

                original_position[
                    "execution_environment"
                ],

            "market_symbol":
                market_symbol,

            "order_symbol":

                original_position[
                    "order_symbol"
                ],

            "direction":
                direction,

            "opposite_direction":

                unit_14_opposite_side(
                    direction
                ),

            "original_entry":
                entry,

            "original_quantity":

                unit_14_amount(

                    original_position[
                        "original_quantity"
                    ]
                ),

            "protection_quantity":

                unit_14_amount(
                    quantity
                ),

            "quantity_step":

                unit_14_amount(
                    details["quantity_step"]
                ),

            "minimum_quantity":

                unit_14_amount(
                    details["minimum_quantity"]
                ),

            "price_step":

                unit_14_amount(
                    details["price_step"]
                ),

            "contract_multiplier":

                unit_14_amount(
                    details["contract_multiplier"]
                ),

            "original_leverage":

                unit_14_amount(

                    original_position[
                        "actual_leverage"
                    ]
                ),

            "adverse_peak":
                entry,

            "h1_quantity":

                unit_14_amount(

                    distribution[
                        "h1_quantity"
                    ]
                ),

            "h2_quantity":

                unit_14_amount(

                    distribution[
                        "h2_quantity"
                    ]
                ),

            "status":
                "MONITORING",

            "created_at":
                now,

            "updated_at":
                now,
        }

        columns = ",".join(
            values.keys()
        )

        placeholders = ",".join(
            "?" for _ in values
        )

        db.execute(

            "INSERT INTO unit14_cycles ("

            + columns

            + ") VALUES ("

            + placeholders

            + ")",

            tuple(values.values())
        )

        for stage in UNIT_14_HEDGE_STAGES:

            target = Decimal("0")

            if stage == "H1":

                target = distribution[
                    "h1_quantity"
                ]

            elif stage == "H2":

                target = distribution[
                    "h2_quantity"
                ]

            db.execute(
                """
                INSERT INTO unit14_stage_targets (

                    cycle_id,
                    stage,
                    close_target,
                    open_target,
                    updated_at
                )

                VALUES (?, ?, ?, ?, ?)
                """,

                (

                    cycle_id,

                    stage,

                    unit_14_amount(target),

                    unit_14_amount(target),

                    now
                )
            )

        unit_14_event(

            db,

            cycle_id,

            "INDEPENDENT_CYCLE_CREATED",

            values
        )

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()

    return unit_14_get_cycle(
        cycle_id
    )


# ============================================================
# 14.14 PERSIST CURRENT MARKET STATE
#
# DYNAMIC ATR AND ADVERSE PEAK
# UPDATED DURING CONTINUOUS SCAN.
# ============================================================

def unit_14_update_market_state(
    cycle_id,
    mark_price,
    dynamic_atr
):

    mark = unit_14_v3_D(
        mark_price,
        allow_zero=False
    )

    atr = unit_14_v3_D(
        dynamic_atr,
        allow_zero=False
    )

    db = unit_14_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        row = db.execute(
            """
            SELECT *

            FROM unit14_cycles

            WHERE cycle_id = ?
            """,

            (cycle_id,)
        ).fetchone()

        if row is None:

            raise ValueError(
                "PROTECTION CYCLE NOT FOUND"
            )

        cycle = dict(row)

        peak = Decimal(
            cycle["adverse_peak"]
        )

        if not cycle["recovery_started"]:

            peak = (
                unit_14_update_adverse_peak(

                    cycle["direction"],

                    cycle["original_entry"],

                    peak,

                    mark
                )
            )

        db.execute(
            """
            UPDATE unit14_cycles

            SET

                adverse_peak = ?,

                latest_mark = ?,

                dynamic_atr = ?,

                updated_at = ?

            WHERE cycle_id = ?
            """,

            (

                unit_14_amount(peak),

                unit_14_amount(mark),

                unit_14_amount(atr),

                unit_14_now(),

                cycle_id
            )
        )

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()

    return unit_14_get_cycle(
        cycle_id
    )


# ============================================================
# 14.15 STAGE TARGET ACCESS
# ============================================================

def unit_14_stage_targets(
    cycle_id
):

    db = unit_14_db()

    try:

        rows = db.execute(
            """
            SELECT *

            FROM unit14_stage_targets

            WHERE cycle_id = ?
            """,

            (cycle_id,)
        ).fetchall()

        return {

            row["stage"]:
                dict(row)

            for row in rows
        }

    finally:

        db.close()


# ============================================================
# 14.16 ACTUAL STAGE COMPLETION
#
# BOTH LEGS MUST COMPLETE.
#
# REQUESTED QUANTITY IS NOT
# TREATED AS EXECUTED QUANTITY.
# ============================================================

def unit_14_stage_completion(
    stage
):

    close_target = Decimal(
        stage["close_target"]
    )

    open_target = Decimal(
        stage["open_target"]
    )

    closed = Decimal(
        stage["closed_quantity"]
    )

    opened = Decimal(
        stage["opened_quantity"]
    )

    close_complete = (
        closed >= close_target
    )

    open_complete = (
        opened >= open_target
    )

    return {

        "close_target":
            close_target,

        "open_target":
            open_target,

        "closed_quantity":
            closed,

        "opened_quantity":
            opened,

        "close_outstanding":

            max(
                Decimal("0"),
                close_target - closed
            ),

        "open_outstanding":

            max(
                Decimal("0"),
                open_target - opened
            ),

        "close_complete":
            close_complete,

        "open_complete":
            open_complete,

        "complete":

            bool(stage["activated"])

            and close_complete

            and open_complete,
    }


# ============================================================
# 14.17 ACTUAL HEDGE DISTRIBUTION
#
# SEPARATE ORIGINAL CLOSE QUANTITY
# FROM OPPOSITE OPEN QUANTITY.
#
# DO NOT ASSUME BOTH LEGS FILLED
# IDENTICALLY.
# ============================================================

def unit_14_cycle_distribution(
    cycle
):

    original_closed = Decimal(

        cycle["hedge_closed_quantity"]
    )

    opposite_opened = Decimal(

        cycle["hedge_opened_quantity"]
    )

    opposite_closed = Decimal(

        cycle["recovery_closed_quantity"]
    )

    original_restored = Decimal(

        cycle["recovery_opened_quantity"]
    )

    return {

        "original_closed":
            original_closed,

        "opposite_opened":
            opposite_opened,

        "opposite_closed":
            opposite_closed,

        "original_restored":
            original_restored,

        "remaining_opposite_quantity":

            max(

                Decimal("0"),

                opposite_opened
                - opposite_closed
            ),

        "remaining_original_deficit":

            max(

                Decimal("0"),

                original_closed
                - original_restored
            ),

        "hedge_leg_difference":

            opposite_opened
            - original_closed,

        "recovery_leg_difference":

            original_restored
            - opposite_closed,
    }


# ============================================================
# 14.18 PERSIST STAGE ACTIVATION
#
# ACTIVATION SURVIVES RESTART.
#
# NO PROCESSED-ON-CROSS BLOCKER.
# ============================================================

def unit_14_activate_stage(
    cycle_id,
    stage
):

    if stage not in UNIT_14_HEDGE_STAGES:

        raise ValueError(
            "INVALID PROTECTION STAGE"
        )

    db = unit_14_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        row = db.execute(
            """
            SELECT *

            FROM unit14_stage_targets

            WHERE cycle_id = ?

            AND stage = ?
            """,

            (
                cycle_id,
                stage
            )
        ).fetchone()

        if row is None:

            raise ValueError(
                "STAGE TARGET NOT FOUND"
            )

        if not row["activated"]:

            now = unit_14_now()

            db.execute(
                """
                UPDATE unit14_stage_targets

                SET

                    activated = 1,

                    activated_at = ?,

                    updated_at = ?

                WHERE cycle_id = ?

                AND stage = ?
                """,

                (
                    now,
                    now,
                    cycle_id,
                    stage
                )
            )

            db.execute(
                """
                UPDATE unit14_cycles

                SET

                    active_stage = ?,

                    status = ?,

                    updated_at = ?

                WHERE cycle_id = ?
                """,

                (

                    stage,

                    stage + "_IN_PROGRESS",

                    now,

                    cycle_id
                )
            )

            unit_14_event(

                db,

                cycle_id,

                "STAGE_ACTIVATED",

                {"stage": stage}
            )

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()

    return unit_14_stage_targets(
        cycle_id
    )[stage]


# ============================================================
# 14.19 PENDING EXCHANGE ORDERS
#
# PERSISTENT ORDER IDENTITIES.
#
# ACK_UNKNOWN REMAINS RECONCILABLE.
# ============================================================

def unit_14_pending_orders(
    account_id,
    cycle_id=None
):

    conditions = [

        "account_id = ?",

        """
        status IN (

            'SUBMITTING',

            'ACK_UNKNOWN',

            'ACKNOWLEDGED',

            'PARTIALLY_FILLED'
        )
        """
    ]

    parameters = [
        account_id
    ]

    if cycle_id is not None:

        conditions.append(
            "cycle_id = ?"
        )

        parameters.append(
            cycle_id
        )

    db = unit_14_db()

    try:

        rows = db.execute(

            "SELECT * FROM unit14_orders WHERE "

            + " AND ".join(conditions)

            + " ORDER BY created_at",

            parameters
        ).fetchall()

        return [

            dict(row)

            for row in rows
        ]

    finally:

        db.close()


# ============================================================
# 14.20 PREPARE ACTUAL RECOVERY TARGETS
#
# RECOVERY IS BASED ON ACTUAL
# CONFIRMED HEDGE MOVEMENTS.
#
# NOT THE ORIGINAL REQUESTED
# HEDGE QUANTITY.
#
# DIRECT R1 AFTER H1 SUPPORTED.
# ============================================================

def unit_14_prepare_recovery_targets(
    cycle_id
):

    db = unit_14_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        row = db.execute(
            """
            SELECT *

            FROM unit14_cycles

            WHERE cycle_id = ?
            """,

            (cycle_id,)
        ).fetchone()

        if row is None:

            raise ValueError(
                "RECOVERY CYCLE NOT FOUND"
            )

        cycle = dict(row)

        if cycle["recovery_started"]:

            db.commit()

            return cycle

        pending = db.execute(
            """
            SELECT client_order_id

            FROM unit14_orders

            WHERE cycle_id = ?

            AND stage IN ('H1', 'H2')

            AND status IN (

                'SUBMITTING',

                'ACK_UNKNOWN',

                'ACKNOWLEDGED',

                'PARTIALLY_FILLED'
            )
            """,

            (cycle_id,)
        ).fetchone()

        if pending:

            db.commit()

            return cycle

        rows = db.execute(
            """
            SELECT *

            FROM unit14_stage_targets

            WHERE cycle_id = ?

            AND stage IN ('H1', 'H2')
            """,

            (cycle_id,)
        ).fetchall()

        hedge = {

            row["stage"]:
                dict(row)

            for row in rows
        }

        total_closed = Decimal(

            cycle["hedge_closed_quantity"]
        )

        total_opened = Decimal(

            cycle["hedge_opened_quantity"]
        )

        if total_closed == 0 and total_opened == 0:

            db.commit()

            return cycle

        h1_closed = Decimal(

            hedge["H1"]["closed_quantity"]
        )

        h1_opened = Decimal(

            hedge["H1"]["opened_quantity"]
        )

        r1_close = min(
            total_opened,
            h1_opened
        )

        r1_open = min(
            total_closed,
            h1_closed
        )

        r2_close = total_opened - r1_close

        r2_open = total_closed - r1_open

        now = unit_14_now()

        for stage, close_target, open_target in (

            (
                "R1",
                r1_close,
                r1_open
            ),

            (
                "R2",
                r2_close,
                r2_open
            )
        ):

            db.execute(
                """
                UPDATE unit14_stage_targets

                SET

                    close_target = ?,

                    open_target = ?,

                    updated_at = ?

                WHERE cycle_id = ?

                AND stage = ?
                """,

                (

                    unit_14_amount(close_target),

                    unit_14_amount(open_target),

                    now,

                    cycle_id,

                    stage
                )
            )

        db.execute(
            """
            UPDATE unit14_cycles

            SET

                recovery_started = 1,

                status = 'RECOVERY_IN_PROGRESS',

                updated_at = ?

            WHERE cycle_id = ?
            """,

            (
                now,
                cycle_id
            )
        )

        unit_14_event(

            db,

            cycle_id,

            "ACTUAL_RECOVERY_TARGETS_CREATED",

            {

                "R1_CLOSE":
                    r1_close,

                "R1_OPEN":
                    r1_open,

                "R2_CLOSE":
                    r2_close,

                "R2_OPEN":
                    r2_open,
            }
        )

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()

    return unit_14_get_cycle(
        cycle_id
    )


# ============================================================
# 14.21 STAGE ACTION DIRECTIONS
#
# H1 / H2:
# CLOSE ORIGINAL.
# OPEN OPPOSITE.
#
# R1 / R2:
# CLOSE OPPOSITE.
# OPEN ORIGINAL.
# ============================================================

def unit_14_stage_sides(
    cycle,
    stage
):

    if stage in ("H1", "H2"):

        return {

            "close_direction":

                cycle["direction"],

            "open_direction":

                cycle["opposite_direction"],
        }

    if stage in ("R1", "R2"):

        return {

            "close_direction":

                cycle["opposite_direction"],

            "open_direction":

                cycle["direction"],
        }

    raise ValueError(
        "INVALID STAGE DIRECTION"
    )


# ============================================================
# 14.22 STAGE SELECTION
#
# RECOVERY PRIORITY AFTER HEDGE.
#
# DIRECT R1 AFTER H1.
#
# COMBINED H1 + H2.
#
# COMBINED R1 + R2.
#
# NO NEW HEDGE AFTER TP1.
# ============================================================

def unit_14_select_stages(
    cycle,
    triggers,
    stages
):

    result = {

        "stages":
            [],

        "combined":
            False,

        "start_recovery":
            False,

        "reason":
            "MONITORING",
    }

    if cycle["status"] == "CLOSED":

        result["reason"] = (
            "CYCLE_CLOSED"
        )

        return result

    distribution = (
        unit_14_cycle_distribution(
            cycle
        )
    )

    hedge_exists = (

        distribution["original_closed"] > 0

        or distribution["opposite_opened"] > 0
    )

    if cycle["recovery_complete"]:

        result["reason"] = (
            "BACKUP_MONITORING"
        )

        return result

    if cycle["recovery_started"]:

        r1 = unit_14_stage_completion(
            stages["R1"]
        )

        r2 = unit_14_stage_completion(
            stages["R2"]
        )

        if (

            not r1["complete"]

            and (

                triggers["R1"]

                or stages["R1"]["activated"]
            )
        ):

            result["stages"].append(
                "R1"
            )

        if (

            not r2["complete"]

            and (

                triggers["R2"]

                or stages["R2"]["activated"]
            )
        ):

            if (

                r1["complete"]

                or "R1" in result["stages"]
            ):

                result["stages"].append(
                    "R2"
                )

        result["combined"] = (
            len(result["stages"]) > 1
        )

        result["reason"] = (
            "RECOVERY_STAGE_SELECTION"
        )

        return result

    if hedge_exists and triggers["R1"]:

        result["start_recovery"] = True

        result["stages"] = ["R1"]

        if triggers["R2"]:

            result["stages"].append(
                "R2"
            )

        result["combined"] = (
            len(result["stages"]) > 1
        )

        result["reason"] = (
            "DIRECT_OR_COMBINED_RECOVERY"
        )

        return result

    if cycle["tp1_completed"]:

        result["reason"] = (
            "NO_NEW_HEDGE_AFTER_TP1"
        )

        return result

    if cycle["backup_started"]:

        result["reason"] = (
            "BACKUP_SEQUENCE_STARTED"
        )

        return result

    h1 = unit_14_stage_completion(
        stages["H1"]
    )

    h2 = unit_14_stage_completion(
        stages["H2"]
    )

    if (

        not h1["complete"]

        and (

            triggers["H1"]

            or stages["H1"]["activated"]
        )
    ):

        result["stages"].append(
            "H1"
        )

    if (

        not h2["complete"]

        and (

            triggers["H2"]

            or stages["H2"]["activated"]
        )
    ):

        if (

            h1["complete"]

            or "H1" in result["stages"]
        ):

            result["stages"].append(
                "H2"
            )

    result["combined"] = (
        len(result["stages"]) > 1
    )

    if result["stages"]:

        result["reason"] = (
            "HEDGE_STAGE_SELECTION"
        )

    return result


# ============================================================
# 14.23 INDEPENDENT MARKET DATA
#
# USE THE CYCLE'S OWN SYMBOL.
#
# NO CURRENT ENTRY SIGNAL DEPENDENCY.
# ============================================================

def unit_14_cycle_market_data(
    cycle,
    market_data
):

    symbol = cycle[
        "market_symbol"
    ]

    data = market_data.get(
        symbol
    )

    if not isinstance(data, dict):

        raise ValueError(
            "PROTECTION MARKET DATA UNAVAILABLE"
        )

    reported_symbol = (

        data.get("market_symbol")

        or data.get("symbol")

        or symbol
    )

    if reported_symbol != symbol:

        raise ValueError(
            "PROTECTION MARKET SYMBOL CONFLICT"
        )

    mark = data.get(
        "live_mark_price"
    )

    if mark is None:

        mark = data.get(
            "mark_price"
        )

    if mark is None:

        mark = data.get(
            "price"
        )

    atr = data.get(
        "dynamic_atr"
    )

    if atr is None:

        atr = data.get(
            "atr14"
        )

    return {

        "market_symbol":
            symbol,

        "mark_price":

            unit_14_v3_D(

                mark,

                allow_zero=False
            ),

        "dynamic_atr":

            unit_14_v3_D(

                atr,

                allow_zero=False
            ),
    }


# ============================================================
# 14.24 INDEPENDENT PROTECTION PLAN
#
# NO ORDER SUBMISSION IN PART 1.
#
# PART 2 EXECUTES THE SELECTED
# HEDGE AND RECOVERY LEGS.
# ============================================================

def unit_14_protection_plan(
    config,
    context,
    cycle,
    market_data
):

    market = (
        unit_14_cycle_market_data(

            cycle,

            market_data
        )
    )

    cycle = unit_14_update_market_state(

        cycle["cycle_id"],

        market["mark_price"],

        market["dynamic_atr"]
    )

    thresholds = unit_14_atr_thresholds(

        config,

        context
    )

    references = unit_14_atr_references(

        cycle["direction"],

        cycle["original_entry"],

        cycle["adverse_peak"],

        market["dynamic_atr"],

        thresholds
    )

    triggers = unit_14_atr_triggers(

        cycle["direction"],

        market["mark_price"],

        references
    )

    stages = unit_14_stage_targets(

        cycle["cycle_id"]
    )

    selection = unit_14_select_stages(

        cycle,

        triggers,

        stages
    )

    return {

        "cycle_id":
            cycle["cycle_id"],

        "lot_id":
            cycle["lot_id"],

        "market_symbol":
            cycle["market_symbol"],

        "order_symbol":
            cycle["order_symbol"],

        "direction":
            cycle["direction"],

        "mark_price":
            market["mark_price"],

        "dynamic_atr":
            market["dynamic_atr"],

        "thresholds":
            thresholds,

        "references":
            references,

        "triggers":
            triggers,

        "stage_targets":
            stages,

        "selected_stages":
            selection["stages"],

        "combined_execution":
            selection["combined"],

        "start_recovery":
            selection["start_recovery"],

        "reason":
            selection["reason"],

        "exchange_write":
            False,
    }


# ============================================================
# 14.25 OPTIONAL LOCAL CALCULATION TEST
#
# NO NETWORK.
# NO EXCHANGE ORDER.
# NO SQLITE MUTATION.
# ============================================================

def unit_14_part1_local_test():

    D = Decimal

    thresholds = (
        unit_14_parse_atr_thresholds(
            "1,2,-1,-2"
        )
    )

    long_refs = unit_14_atr_references(

        "LONG",

        "3.200",

        "3.140",

        "0.020",

        thresholds
    )

    short_refs = unit_14_atr_references(

        "SHORT",

        "3.200",

        "3.260",

        "0.020",

        thresholds
    )

    long_hedge = unit_14_atr_triggers(

        "LONG",

        "3.150",

        long_refs
    )

    short_hedge = unit_14_atr_triggers(

        "SHORT",

        "3.250",

        short_refs
    )

    long_recovery = unit_14_atr_triggers(

        "LONG",

        "3.180",

        long_refs
    )

    short_recovery = unit_14_atr_triggers(

        "SHORT",

        "3.220",

        short_refs
    )

    fractional = (
        unit_14_symmetrical_quantities(

            13,

            "0.1",

            "0.1"
        )
    )

    integer = (
        unit_14_symmetrical_quantities(

            13,

            1,

            1
        )
    )

    tests = {

        "LONG_H1":

            long_refs["H1"] == D("3.180"),

        "LONG_H2":

            long_refs["H2"] == D("3.160"),

        "SHORT_H1":

            short_refs["H1"] == D("3.220"),

        "SHORT_H2":

            short_refs["H2"] == D("3.240"),

        "LONG_COMBINED_HEDGE":

            long_hedge["combined_hedge"],

        "SHORT_COMBINED_HEDGE":

            short_hedge["combined_hedge"],

        "LONG_COMBINED_RECOVERY":

            long_recovery["combined_recovery"],

        "SHORT_COMBINED_RECOVERY":

            short_recovery["combined_recovery"],

        "FRACTIONAL_SYMMETRY":

            fractional["h1_quantity"] == D("6.5")

            and fractional["h2_quantity"] == D("6.5"),

        "INTEGER_QUANTITY_PRESERVED":

            integer["h1_quantity"]

            + integer["h2_quantity"]

            == D("13"),
    }

    return {

        "tests":
            tests,

        "passed":

            sum(
                bool(value)
                for value in tests.values()
            ),

        "total":
            len(tests),

        "all_pass":
            all(tests.values()),

        "exchange_write":
            False,
    }


# ============================================================
# END UNIT 14 V9
# PART 1 OF 3
#
# INDEPENDENT ORIGINAL POSITION CYCLES.
#
# DYNAMIC ATR REFERENCES.
#
# INCLUSIVE HEDGE AND RECOVERY TRIGGERS.
#
# ACTUAL RECOVERY TARGETS.
#
# COMBINED H1 + H2.
#
# COMBINED R1 + R2.
#
# DIRECT R1 AFTER H1.
#
# PERSISTENT EXECUTION FOUNDATION.
#
# PART 2 STARTS AT ZERO INDENTATION.
# ============================================================


# ============================================================
# START UNIT 14 V9
# PART 2 OF 3
#
# DIRECT H1 / H2 / R1 / R2 EXECUTION
# PROGRESSIVE QUANTITY TRANSFER
# PERSISTENT CONFIRMED TRANSACTIONS
# UNIT 13 MOVEMENT HANDOVER
#
# ZERO INDENTATION
# ============================================================

UNIT_14_DEMO_ORDER_ENDPOINT = "/capi/v3/sim/order"

UNIT_14_DEMO_HISTORY_ENDPOINT = "/capi/v3/sim/order/history"

UNIT_14_MAX_PROGRESSIONS = 12


# ============================================================
# 14.26 EXECUTION ENDPOINTS
# ============================================================

def unit_14_execution_endpoints(context):

    if context["execution_environment"] == "DEMO":

        return {
            "order": UNIT_14_DEMO_ORDER_ENDPOINT,
            "history": UNIT_14_DEMO_HISTORY_ENDPOINT,
        }

    endpoints = context.get(
        "execution_endpoints", {}
    )

    if not endpoints.get("order"):
        raise ValueError("CASH ORDER ENDPOINT UNAVAILABLE")

    if not endpoints.get("history"):
        raise ValueError("CASH HISTORY ENDPOINT UNAVAILABLE")

    return endpoints


# ============================================================
# 14.27 INDEPENDENT SIGNED REQUEST
#
# NO AUTOMATIC POST RETRY.
# ============================================================

def unit_14_v3_signed_request(
    method,
    path,
    payload=None,
    context=None
):

    if context is None:
        context = unit_8_account_context()

    method = str(method).upper()

    query = (
        urllib.parse.urlencode(payload)
        if method == "GET" and payload
        else ""
    )

    request_path = path + (
        "?" + query if query else ""
    )

    body = (
        unit_14_json(payload)
        if method == "POST" and payload is not None
        else ""
    )

    timestamp = str(int(time.time() * 1000))

    message = (
        timestamp
        + method
        + request_path
        + body
    )

    signature = base64.b64encode(
        hmac.new(
            context["api_secret"].encode("utf-8"),
            message.encode("utf-8"),
            hashlib.sha256
        ).digest()
    ).decode("utf-8")

    request = urllib.request.Request(
        context["base_url"].rstrip("/")
        + request_path,
        method=method,
        data=(
            body.encode("utf-8")
            if method == "POST"
            else None
        ),
        headers={
            "ACCESS-KEY": context["api_key"],
            "ACCESS-SIGN": signature,
            "ACCESS-TIMESTAMP": timestamp,
            "ACCESS-PASSPHRASE": context["api_passphrase"],
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
    )

    with urllib.request.urlopen(
        request,
        timeout=15
    ) as response:

        return json.loads(
            response.read().decode("utf-8")
        )


# ============================================================
# 14.28 UNIQUE CLIENT ORDER ID
# ============================================================

def unit_14_client_order_id(stage, action):

    suffix = "C" if action == "CLOSE" else "O"

    return (
        "U14"
        + stage
        + suffix
        + uuid.uuid4().hex[:22]
    )


# ============================================================
# 14.29 DIRECT MARKET ORDER PAYLOAD
#
# OPEN LONG  = BUY  / LONG
# CLOSE LONG = SELL / LONG
#
# OPEN SHORT  = SELL / SHORT
# CLOSE SHORT = BUY  / SHORT
# ============================================================

def unit_14_order_payload(
    order_symbol,
    direction,
    action,
    quantity,
    client_order_id
):

    direction = str(direction).upper()

    action = str(action).upper()

    if direction not in ("LONG", "SHORT"):
        raise ValueError("INVALID ORDER DIRECTION")

    if action not in ("OPEN", "CLOSE"):
        raise ValueError("INVALID ORDER ACTION")

    quantity = unit_14_v3_D(
        quantity,
        allow_zero=False
    )

    if action == "OPEN":

        side = (
            "BUY"
            if direction == "LONG"
            else "SELL"
        )

    else:

        side = (
            "SELL"
            if direction == "LONG"
            else "BUY"
        )

    return {
        "symbol": order_symbol,
        "side": side,
        "positionSide": direction,
        "type": "MARKET",
        "quantity": unit_14_amount(quantity),
        "newClientOrderId": client_order_id,
    }


# ============================================================
# 14.30 PERSISTENT ORDER ACCESS
# ============================================================

def unit_14_get_order(client_order_id):

    db = unit_14_db()

    try:

        row = db.execute(
            """
            SELECT *
            FROM unit14_orders
            WHERE client_order_id = ?
            """,
            (client_order_id,)
        ).fetchone()

        return dict(row) if row else None

    finally:

        db.close()


# ============================================================
# 14.31 MINIMUM EXECUTABLE QUANTITY
# ============================================================

def unit_14_minimum_order_quantity(
    cycle,
    mark_price,
    contract=None
):

    contract = contract or {}

    mark = unit_14_v3_D(
        mark_price,
        allow_zero=False
    )

    step = Decimal(cycle["quantity_step"])

    minimum = Decimal(cycle["minimum_quantity"])

    multiplier = Decimal(
        cycle["contract_multiplier"]
    )

    minimum_notional = unit_14_v3_D(
        contract.get("minimum_notional", 0)
    )

    if minimum_notional > 0:

        minimum = max(
            minimum,
            minimum_notional / (mark * multiplier)
        )

    return unit_14_ceil(
        minimum,
        step
    )


# ============================================================
# 14.32 PHYSICAL POSITION QUANTITY
# ============================================================

def unit_14_physical_quantity(
    cycle,
    direction,
    position_snapshot
):

    if not position_snapshot.get(
        "positions_received"
    ):

        return None

    position = unit_14_select_active_position(
        position_snapshot,
        cycle["account_id"],
        cycle["order_symbol"],
        direction
    )

    if position is None:

        return Decimal("0")

    return unit_14_v3_D(
        position["size"]
    )


# ============================================================
# 14.33 CONFIRMED OWNERSHIP MOVEMENTS
#
# INCLUDE UNDELIVERED UNIT 13 HANDOVERS
# WHEN CALCULATING CURRENT OWNERSHIP.
# ============================================================

def unit_14_undelivered_original_movement(
    cycle_id
):

    db = unit_14_db()

    try:

        rows = db.execute(
            """
            SELECT payload
            FROM unit14_handovers
            WHERE cycle_id = ?
            AND handover_type = 'EXTERNAL_MOVEMENT'
            AND delivered = 0
            """,
            (cycle_id,)
        ).fetchall()

        adjustment = Decimal("0")

        for row in rows:

            movement = json.loads(
                row["payload"]
            )

            quantity = Decimal(
                movement["quantity"]
            )

            if movement["movement_type"] == "HEDGE_CLOSE":

                adjustment -= quantity

            elif movement["movement_type"] == "RECOVERY_OPEN":

                adjustment += quantity

        return adjustment

    finally:

        db.close()


# ============================================================
# 14.34 ORIGINAL LOT OWNERSHIP
#
# UNIT 13 REMAINS THE ORIGINAL LOT
# ACCOUNTING AUTHORITY.
# ============================================================

def unit_14_original_owned_quantity(cycle):

    lot = unit_13_get_lot(
        cycle["lot_id"]
    )

    if lot is None:

        raise ValueError(
            "ORIGINAL LOT RECORD UNAVAILABLE"
        )

    if lot["account_id"] != cycle["account_id"]:

        raise ValueError(
            "ORIGINAL LOT ACCOUNT CONFLICT"
        )

    remaining = Decimal(
        lot["remaining_quantity"]
    )

    adjustment = (
        unit_14_undelivered_original_movement(
            cycle["cycle_id"]
        )
    )

    return max(
        Decimal("0"),
        remaining + adjustment
    )


# ============================================================
# 14.35 INDEPENDENT OPPOSITE HEDGE OWNERSHIP
#
# ONLY THIS CYCLE'S CONFIRMED HEDGE
# QUANTITY MAY BE CLOSED BY RECOVERY.
# ============================================================

def unit_14_opposite_owned_quantity(cycle):

    return max(
        Decimal("0"),
        Decimal(cycle["hedge_opened_quantity"])
        - Decimal(cycle["recovery_closed_quantity"])
    )


# ============================================================
# 14.36 PENDING CLOSE QUANTITIES
#
# ACCOUNT FOR OTHER UNRESOLVED CLOSES
# ON THE SAME PHYSICAL POSITION.
# ============================================================

def unit_14_pending_close_quantity(
    account_id,
    order_symbol,
    direction
):

    pending = unit_14_pending_orders(
        account_id
    )

    total = Decimal("0")

    for order in pending:

        if order["order_symbol"] != order_symbol:
            continue

        if order["direction"] != direction:
            continue

        if order["action"] != "CLOSE":
            continue

        total += max(
            Decimal("0"),
            Decimal(order["requested_quantity"])
            - Decimal(order["confirmed_quantity"])
        )

    unit13_pending = unit_13_pending_orders(
        account_id,
        order_symbol,
        direction
    )

    for order in unit13_pending:

        total += max(
            Decimal("0"),
            Decimal(order["requested_quantity"])
            - Decimal(order["confirmed_quantity"])
        )

    return total


# ============================================================
# 14.37 ACTUAL CLOSE CAPACITY
#
# NO AVAILABLE BALANCE REQUIREMENT.
# ============================================================

def unit_14_close_capacity(
    cycle,
    stage,
    position_snapshot
):

    sides = unit_14_stage_sides(
        cycle,
        stage
    )

    direction = sides["close_direction"]

    physical = unit_14_physical_quantity(
        cycle,
        direction,
        position_snapshot
    )

    if physical is None:

        return {
            "quantity": Decimal("0"),
            "reason": "PHYSICAL_POSITION_UNAVAILABLE",
        }

    if stage in ("H1", "H2"):

        owned = unit_14_original_owned_quantity(
            cycle
        )

    else:

        owned = unit_14_opposite_owned_quantity(
            cycle
        )

    pending = unit_14_pending_close_quantity(
        cycle["account_id"],
        cycle["order_symbol"],
        direction
    )

    available = max(
        Decimal("0"),
        physical - pending
    )

    quantity = unit_14_v3_floor(
        min(owned, available),
        Decimal(cycle["quantity_step"])
    )

    return {
        "quantity": quantity,
        "physical_quantity": physical,
        "owned_quantity": owned,
        "pending_close_quantity": pending,
        "direction": direction,
        "reason": (
            "CLOSE_CAPACITY_AVAILABLE"
            if quantity > 0
            else "NO_OWNED_CLOSE_CAPACITY"
        ),
    }


# ============================================================
# 14.38 DIRECTIONAL OPENING LEVERAGE
#
# USE ACTUAL EXISTING POSITION LEVERAGE
# WHEN AVAILABLE.
#
# OTHERWISE USE RENDER CONFIGURATION.
#
# NO AUTOMATIC LEVERAGE MODIFICATION.
# ============================================================

def unit_14_opening_leverage(
    config,
    cycle,
    direction,
    position_snapshot
):

    position = unit_14_select_active_position(
        position_snapshot,
        cycle["account_id"],
        cycle["order_symbol"],
        direction
    )

    if position is not None:

        leverage = position.get("leverage")

        if leverage is not None:

            return {
                "leverage": unit_14_v3_D(
                    leverage,
                    allow_zero=False
                ),
                "source": "EXISTING_POSITION",
            }

    settings = unit_8_render_leverages(
        config
    )

    key = (
        "long_leverage"
        if direction == "LONG"
        else "short_leverage"
    )

    return {
        "leverage": unit_14_v3_D(
            settings[key],
            allow_zero=False
        ),
        "source": "RENDER_CONFIGURATION",
    }


# ============================================================
# 14.39 AVAILABLE BALANCE
#
# USED ONLY FOR OPENING QUANTITY.
#
# BALANCE FAILURE DOES NOT PREVENT
# ORIGINAL OR OPPOSITE CLOSING.
# ============================================================

def unit_14_available_balance(context):

    try:

        balance = unit_8_account_balance(
            context
        )

        available = unit_14_v3_D(
            balance["available_balance"]
        )

        return {
            "available": available,
            "received": True,
            "reason": "BALANCE_RECEIVED",
        }

    except Exception as exc:

        return {
            "available": None,
            "received": False,
            "reason": str(exc),
        }


# ============================================================
# 14.40 PROGRESSIVE OPENING CAPACITY
#
# NO FIXED HEDGE MARGIN RESERVATION.
#
# USE AVAILABLE MARGIN PROGRESSIVELY.
# ============================================================

def unit_14_open_capacity(
    config,
    cycle,
    direction,
    mark_price,
    balance,
    position_snapshot,
    contract=None
):

    mark = unit_14_v3_D(
        mark_price,
        allow_zero=False
    )

    step = Decimal(
        cycle["quantity_step"]
    )

    multiplier = Decimal(
        cycle["contract_multiplier"]
    )

    leverage_result = (
        unit_14_opening_leverage(
            config,
            cycle,
            direction,
            position_snapshot
        )
    )

    leverage = leverage_result["leverage"]

    available = balance.get("available")

    if available is None:

        return {
            "quantity": None,
            "leverage": leverage,
            "balance_received": False,
            "reason": "OPEN_CAPACITY_UNKNOWN",
        }

    strategy = config.get("strategy", {})

    fee_rate = (
        unit_14_v3_D(
            strategy.get(
                "futures_taker_fee_percent",
                "0.08"
            )
        )
        / Decimal("100")
    )

    unit_notional = mark * multiplier

    unit_margin = unit_notional / leverage

    unit_fee = unit_notional * fee_rate

    estimated_unit_cost = (
        unit_margin + unit_fee
    )

    quantity = unit_14_v3_floor(
        available / estimated_unit_cost,
        step
    )

    if contract is not None:

        maximum = contract.get(
            "maximum_quantity"
        )

        if maximum is not None:

            quantity = min(
                quantity,
                unit_14_v3_floor(
                    maximum,
                    step
                )
            )

    return {
        "quantity": quantity,
        "available_balance": available,
        "leverage": leverage,
        "leverage_source": leverage_result["source"],
        "estimated_unit_margin": unit_margin,
        "estimated_unit_fee": unit_fee,
        "balance_received": True,
        "reason": "OPEN_CAPACITY_CALCULATED",
    }


# ============================================================
# 14.41 PROGRESSIVE STAGE ACTION
#
# IF FULL OPENING CAPACITY EXISTS:
# OPEN FIRST.
#
# OTHERWISE:
# CLOSE FIRST AND RELEASE MARGIN.
#
# AFTER EACH CONFIRMED FILL:
# RECALCULATE OUTSTANDING QUANTITIES.
# ============================================================

def unit_14_select_stage_action(
    config,
    cycle,
    stage,
    mark_price,
    position_snapshot,
    balance,
    contract=None
):

    stage_record = unit_14_stage_targets(
        cycle["cycle_id"]
    )[stage]

    state = unit_14_stage_completion(
        stage_record
    )

    sides = unit_14_stage_sides(
        cycle,
        stage
    )

    result = {
        "cycle_id": cycle["cycle_id"],
        "stage": stage,
        "action": None,
        "direction": None,
        "quantity": Decimal("0"),
        "action_ready": False,
        "reason": "NO_OUTSTANDING_ACTION",
        "stage_state": state,
    }

    if state["complete"]:

        result["reason"] = "STAGE_COMPLETE"

        return result

    if unit_14_pending_orders(
        cycle["account_id"],
        cycle["cycle_id"]
    ):

        result["reason"] = (
            "EXISTING_ORDER_RECONCILIATION"
        )

        return result

    minimum = unit_14_minimum_order_quantity(
        cycle,
        mark_price,
        contract
    )

    step = Decimal(
        cycle["quantity_step"]
    )

    close_outstanding = state[
        "close_outstanding"
    ]

    open_outstanding = state[
        "open_outstanding"
    ]

    close_capacity = unit_14_close_capacity(
        cycle,
        stage,
        position_snapshot
    )

    close_quantity = unit_14_v3_floor(
        min(
            close_outstanding,
            close_capacity["quantity"]
        ),
        step
    )

    try:

        open_capacity = unit_14_open_capacity(
            config,
            cycle,
            sides["open_direction"],
            mark_price,
            balance,
            position_snapshot,
            contract
        )

    except Exception as exc:

        open_capacity = {
            "quantity": None,
            "reason": str(exc),
        }

    available_open = open_capacity["quantity"]

    open_quantity = Decimal("0")

    if available_open is not None:

        open_quantity = unit_14_v3_floor(
            min(
                open_outstanding,
                available_open
            ),
            step
        )

    result["close_capacity"] = close_capacity

    result["open_capacity"] = open_capacity

    # --------------------------------------------------------
    # COMPLETE A PREVIOUSLY OPENED LEG.
    #
    # DO NOT KEEP ADDING OPPOSITE
    # EXPOSURE WHILE ITS CLOSE LEG
    # REMAINS OUTSTANDING.
    # --------------------------------------------------------

    opened = state["opened_quantity"]

    closed = state["closed_quantity"]

    if opened > closed and close_quantity >= minimum:

        result.update({
            "action": "CLOSE",
            "direction": sides["close_direction"],
            "quantity": close_quantity,
            "action_ready": True,
            "reason": "COMPLETE_PREVIOUS_OPEN_TRANSFER",
        })

        return result

    # --------------------------------------------------------
    # COMPLETE A PREVIOUSLY CLOSED LEG.
    # --------------------------------------------------------

    if closed > opened and open_quantity >= minimum:

        result.update({
            "action": "OPEN",
            "direction": sides["open_direction"],
            "quantity": open_quantity,
            "action_ready": True,
            "reason": "RESTORE_PREVIOUS_CLOSED_TRANSFER",
        })

        return result

    # --------------------------------------------------------
    # OPEN FIRST WHEN FULL REQUIRED
    # OPENING CAPACITY IS AVAILABLE.
    # --------------------------------------------------------

    if (
        open_outstanding > 0
        and open_quantity >= open_outstanding
        and open_quantity >= minimum
        and (
            close_outstanding == 0
            or close_quantity >= minimum
        )
    ):

        result.update({
            "action": "OPEN",
            "direction": sides["open_direction"],
            "quantity": open_quantity,
            "action_ready": True,
            "reason": "INDEPENDENT_OPEN_FIRST",
        })

        return result

    # --------------------------------------------------------
    # CLOSE FIRST TO RELEASE MARGIN.
    #
    # NO AVAILABLE BALANCE GATE.
    # --------------------------------------------------------

    if close_quantity >= minimum:

        result.update({
            "action": "CLOSE",
            "direction": sides["close_direction"],
            "quantity": close_quantity,
            "action_ready": True,
            "reason": "CLOSE_FIRST_RELEASE_MARGIN",
        })

        return result

    # --------------------------------------------------------
    # PROGRESSIVE OPENING.
    # --------------------------------------------------------

    if (
        open_quantity >= minimum
        and (
            closed > opened
            or close_outstanding == 0
        )
    ):

        result.update({
            "action": "OPEN",
            "direction": sides["open_direction"],
            "quantity": open_quantity,
            "action_ready": True,
            "reason": "PROGRESSIVE_OPENING",
        })

        return result

    # --------------------------------------------------------
    # BALANCE UNAVAILABLE:
    #
    # AFTER THE CLOSE LEG HAS FINISHED,
    # ALLOW THE EXCHANGE TO DECIDE
    # WHETHER THE OPENING IS EXECUTABLE.
    # --------------------------------------------------------

    if (
        available_open is None
        and close_outstanding == 0
        and open_outstanding >= minimum
    ):

        result.update({
            "action": "OPEN",
            "direction": sides["open_direction"],
            "quantity": unit_14_v3_floor(
                open_outstanding,
                step
            ),
            "action_ready": True,
            "reason": "DIRECT_OPEN_AFTER_CONFIRMED_CLOSE",
        })

        return result

    result["reason"] = (
        "OUTSTANDING_QUANTITY_NOT_CURRENTLY_EXECUTABLE"
    )

    return result


# ============================================================
# 14.42 RESERVE PERSISTENT STAGE ORDER
#
# PERSIST BEFORE POST.
# ============================================================

def unit_14_reserve_stage_order(
    cycle,
    action
):

    if not action["action_ready"]:

        raise ValueError(
            "STAGE ACTION NOT READY"
        )

    stage = action["stage"]

    order_action = action["action"]

    direction = action["direction"]

    quantity = unit_14_v3_D(
        action["quantity"],
        allow_zero=False
    )

    client_id = unit_14_client_order_id(
        stage,
        order_action
    )

    payload = unit_14_order_payload(
        cycle["order_symbol"],
        direction,
        order_action,
        quantity,
        client_id
    )

    db = unit_14_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        pending = db.execute(
            """
            SELECT client_order_id
            FROM unit14_orders
            WHERE cycle_id = ?
            AND status IN (
                'SUBMITTING',
                'ACK_UNKNOWN',
                'ACKNOWLEDGED',
                'PARTIALLY_FILLED'
            )
            """,
            (cycle["cycle_id"],)
        ).fetchone()

        if pending:

            db.commit()

            return {
                "created": False,
                "client_order_id": pending[
                    "client_order_id"
                ],
            }

        current = db.execute(
            """
            SELECT *
            FROM unit14_stage_targets
            WHERE cycle_id = ?
            AND stage = ?
            """,
            (
                cycle["cycle_id"],
                stage
            )
        ).fetchone()

        if current is None:

            raise ValueError(
                "STAGE TARGET UNAVAILABLE"
            )

        state = unit_14_stage_completion(
            dict(current)
        )

        outstanding = (
            state["close_outstanding"]
            if order_action == "CLOSE"
            else state["open_outstanding"]
        )

        if quantity > outstanding:

            raise ValueError(
                "ORDER EXCEEDS STAGE OUTSTANDING"
            )

        now = unit_14_now()

        db.execute(
            """
            INSERT INTO unit14_orders (
                client_order_id,
                cycle_id,
                account_id,
                execution_environment,
                order_symbol,
                stage,
                action,
                direction,
                requested_quantity,
                status,
                request_payload,
                created_at,
                updated_at
            )
            VALUES (
                ?, ?, ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?, ?
            )
            """,
            (
                client_id,
                cycle["cycle_id"],
                cycle["account_id"],
                cycle["execution_environment"],
                cycle["order_symbol"],
                stage,
                order_action,
                direction,
                unit_14_amount(quantity),
                "SUBMITTING",
                unit_14_json(payload),
                now,
                now
            )
        )

        unit_14_event(
            db,
            cycle["cycle_id"],
            "STAGE_ORDER_RESERVED",
            {
                "client_order_id": client_id,
                "stage": stage,
                "action": order_action,
                "quantity": quantity,
            }
        )

        db.commit()

    except Exception:

        db.rollback()
        raise

    finally:

        db.close()

    return {
        "created": True,
        "client_order_id": client_id,
        "payload": payload,
    }


# ============================================================
# 14.43 EXCHANGE RESPONSE NORMALIZATION
#
# ACKNOWLEDGMENT IS NOT EXECUTION.
# ============================================================

def unit_14_response_details(response):

    if not isinstance(response, dict):

        raise ValueError(
            "INVALID ORDER RESPONSE"
        )

    record = dict(response)

    if isinstance(
        response.get("data"),
        dict
    ):

        record.update(
            response["data"]
        )

    exchange_id = (
        record.get("orderId")
        or record.get("order_id")
    )

    client_id = (
        record.get("clientOrderId")
        or record.get("newClientOrderId")
    )

    raw_status = str(
        record.get("status")
        or record.get("orderStatus")
        or ""
    ).upper()

    if raw_status == "CANCELLED":

        raw_status = "CANCELED"

    raw_quantity = record.get(
        "executedQty"
    )

    if raw_quantity is None:

        raw_quantity = record.get(
            "filledQty"
        )

    quantity_reported = (
        raw_quantity is not None
    )

    filled = unit_14_v3_D(
        raw_quantity
        if quantity_reported
        else 0
    )

    average_price = None

    for key in (
        "avgPrice",
        "averagePrice",
        "avgFillPrice",
        "averageFillPrice"
    ):

        value = record.get(key)

        if value is not None:

            candidate = unit_14_v3_D(
                value
            )

            if candidate > 0:

                average_price = candidate
                break

    if average_price is None and filled > 0:

        for key in (
            "cumQuote",
            "cumQuoteQty",
            "executedQuoteQty"
        ):

            value = record.get(key)

            if value is not None:

                quote = unit_14_v3_D(
                    value
                )

                if quote > 0:

                    average_price = (
                        quote / filled
                    )

                    break

    if raw_status == "FILLED":

        status = (
            "FILLED"
            if filled > 0
            else "ACK_UNKNOWN"
        )

    elif raw_status in (
        "REJECTED",
        "CANCELED",
        "EXPIRED"
    ):

        status = (
            raw_status
            if quantity_reported
            else "ACK_UNKNOWN"
        )

    elif filled > 0:

        status = "PARTIALLY_FILLED"

    elif exchange_id:

        status = "ACKNOWLEDGED"

    else:

        status = "ACK_UNKNOWN"

    return {
        "exchange_order_id": exchange_id,
        "client_order_id": client_id,
        "status": status,
        "filled_quantity": filled,
        "quantity_reported": quantity_reported,
        "average_fill_price": average_price,
        "symbol": record.get("symbol"),
        "direction": record.get("positionSide"),
        "side": record.get("side"),
        "api_code": response.get("code"),
        "api_message": (
            response.get("msg")
            or response.get("message")
        ),
    }


# ============================================================
# 14.44 EXACT ORDER IDENTITY
# ============================================================

def unit_14_order_identity_matches(
    order,
    details,
    require_identity=True
):

    expected_client = str(
        order["client_order_id"]
    )

    actual_client = str(
        details.get("client_order_id")
        or ""
    )

    expected_exchange = str(
        order.get("exchange_order_id")
        or ""
    )

    actual_exchange = str(
        details.get("exchange_order_id")
        or ""
    )

    if (
        actual_client
        and actual_client != expected_client
    ):

        return False

    if (
        expected_exchange
        and actual_exchange
        and expected_exchange != actual_exchange
    ):

        return False

    if (
        details.get("symbol")
        and details["symbol"] != order["order_symbol"]
    ):

        return False

    if (
        details.get("direction")
        and str(details["direction"]).upper()
        != order["direction"]
    ):

        return False

    expected_side = (
        "BUY"
        if (
            order["direction"] == "LONG"
            and order["action"] == "OPEN"
        ) or (
            order["direction"] == "SHORT"
            and order["action"] == "CLOSE"
        )
        else "SELL"
    )

    if (
        details.get("side")
        and str(details["side"]).upper()
        != expected_side
    ):

        return False

    matched = (
        actual_client == expected_client
        or (
            bool(expected_exchange)
            and actual_exchange == expected_exchange
        )
    )

    return (
        bool(matched)
        if require_identity
        else True
    )


# ============================================================
# 14.45 ACK_UNKNOWN PERSISTENCE
# ============================================================

def unit_14_mark_ack_unknown(
    client_order_id,
    error
):

    db = unit_14_db()

    try:

        db.execute(
            """
            UPDATE unit14_orders
            SET
                status = 'ACK_UNKNOWN',
                last_error = ?,
                updated_at = ?
            WHERE client_order_id = ?
            AND status NOT IN (
                'FILLED',
                'REJECTED',
                'CANCELED',
                'EXPIRED'
            )
            """,
            (
                str(error)[:1000],
                unit_14_now(),
                client_order_id
            )
        )

    finally:

        db.close()

    return unit_14_get_order(
        client_order_id
    )


# ============================================================
# 14.46 INCREMENTAL FILL PRICE
# ============================================================

def unit_14_incremental_fill_price(
    previous_quantity,
    previous_average,
    cumulative_quantity,
    cumulative_average
):

    previous_quantity = Decimal(
        str(previous_quantity)
    )

    cumulative_quantity = Decimal(
        str(cumulative_quantity)
    )

    delta = (
        cumulative_quantity
        - previous_quantity
    )

    if delta <= 0:

        return None

    if cumulative_average is None:

        return None

    cumulative_average = Decimal(
        str(cumulative_average)
    )

    if previous_quantity == 0:

        return cumulative_average

    if previous_average is None:

        return None

    previous_average = Decimal(
        str(previous_average)
    )

    incremental_value = (
        cumulative_quantity * cumulative_average
        - previous_quantity * previous_average
    )

    if incremental_value <= 0:

        return None

    return incremental_value / delta


# ============================================================
# 14.47 PERSISTENT UNIT 13 MOVEMENT HANDOVER
#
# SAME DATABASE TRANSACTION AS
# CONFIRMED UNIT 14 FILL ACCOUNTING.
# ============================================================

def unit_14_create_movement_handover(
    db,
    cycle,
    transaction_id,
    movement_type,
    quantity,
    execution_price
):

    handover_id = (
        transaction_id + ":U13"
    )

    payload = {
        "movement_id": handover_id,
        "lot_id": cycle["lot_id"],
        "account_id": cycle["account_id"],
        "execution_environment": cycle[
            "execution_environment"
        ],
        "market_symbol": cycle["market_symbol"],
        "order_symbol": cycle["order_symbol"],
        "direction": cycle["direction"],
        "movement_type": movement_type,
        "quantity": unit_14_amount(quantity),
        "execution_price": (
            unit_14_amount(execution_price)
            if execution_price is not None
            else None
        ),
        "source_transaction_id": transaction_id,
        "fill_confirmed": True,
    }

    db.execute(
        """
        INSERT OR IGNORE INTO unit14_handovers (
            handover_id,
            cycle_id,
            handover_type,
            lot_id,
            payload,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            handover_id,
            cycle["cycle_id"],
            "EXTERNAL_MOVEMENT",
            cycle["lot_id"],
            unit_14_json(payload),
            unit_14_now()
        )
    )

    return payload


# ============================================================
# 14.48 STAGE COUNTER MAPPING
# ============================================================

def unit_14_cycle_counter(
    stage,
    action
):

    if stage in ("H1", "H2"):

        return (
            "hedge_closed_quantity"
            if action == "CLOSE"
            else "hedge_opened_quantity"
        )

    if stage in ("R1", "R2"):

        return (
            "recovery_closed_quantity"
            if action == "CLOSE"
            else "recovery_opened_quantity"
        )

    raise ValueError(
        "INVALID HEDGE COUNTER"
    )


# ============================================================
# 14.49 ATOMIC CONFIRMED FILL ACCOUNTING
#
# ACTUAL EXECUTED QUANTITY ONLY.
#
# ORDER, STAGE, CYCLE, TRANSACTION
# AND UNIT 13 HANDOVER UPDATED
# WITHIN THE SAME TRANSACTION.
# ============================================================

def unit_14_account_stage_response(
    client_order_id,
    response,
    require_identity=True
):

    details = unit_14_response_details(
        response
    )

    db = unit_14_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        row = db.execute(
            """
            SELECT *
            FROM unit14_orders
            WHERE client_order_id = ?
            """,
            (client_order_id,)
        ).fetchone()

        if row is None:

            raise ValueError(
                "PERSISTENT ORDER NOT FOUND"
            )

        order = dict(row)

        if order["stage"] not in UNIT_14_HEDGE_STAGES:

            raise ValueError(
                "NOT A HEDGE OR RECOVERY ORDER"
            )

        if not unit_14_order_identity_matches(
            order,
            details,
            require_identity
        ):

            raise ValueError(
                "ORDER IDENTITY CONFLICT"
            )

        cycle = dict(
            db.execute(
                """
                SELECT *
                FROM unit14_cycles
                WHERE cycle_id = ?
                """,
                (order["cycle_id"],)
            ).fetchone()
        )

        stage = dict(
            db.execute(
                """
                SELECT *
                FROM unit14_stage_targets
                WHERE cycle_id = ?
                AND stage = ?
                """,
                (
                    order["cycle_id"],
                    order["stage"]
                )
            ).fetchone()
        )

        previous_confirmed = Decimal(
            order["confirmed_quantity"]
        )

        previous_accounted = Decimal(
            order["accounted_quantity"]
        )

        requested = Decimal(
            order["requested_quantity"]
        )

        cumulative = (
            details["filled_quantity"]
            if details["quantity_reported"]
            else previous_confirmed
        )

        if cumulative < previous_confirmed:

            db.commit()

            return {
                "status": order["status"],
                "accounted_delta": Decimal("0"),
                "reason": "STALE_RESPONSE_IGNORED",
            }

        if cumulative > requested:

            raise ValueError(
                "EXCHANGE FILL EXCEEDS ORDER"
            )

        if order["status"] in UNIT_14_TERMINAL_STATES:

            if cumulative != previous_confirmed:

                raise ValueError(
                    "TERMINAL ORDER FILL CONFLICT"
                )

            db.commit()

            return {
                "status": order["status"],
                "accounted_delta": Decimal("0"),
                "reason": "ORDER_ALREADY_ACCOUNTED",
            }

        delta = (
            cumulative
            - previous_accounted
        )

        if delta < 0:

            raise ValueError(
                "NEGATIVE FILL DELTA"
            )

        average = details[
            "average_fill_price"
        ]

        incremental_price = (
            unit_14_incremental_fill_price(
                previous_accounted,
                order["average_fill_price"],
                cumulative,
                average
            )
        )

        transaction_id = None

        movement = None

        now = unit_14_now()

        if delta > 0:

            stage_column = (
                "closed_quantity"
                if order["action"] == "CLOSE"
                else "opened_quantity"
            )

            target_column = (
                "close_target"
                if order["action"] == "CLOSE"
                else "open_target"
            )

            new_stage_quantity = (
                Decimal(stage[stage_column])
                + delta
            )

            if new_stage_quantity > Decimal(
                stage[target_column]
            ):

                raise ValueError(
                    "CONFIRMED STAGE QUANTITY EXCEEDS TARGET"
                )

            counter = unit_14_cycle_counter(
                order["stage"],
                order["action"]
            )

            new_counter = (
                Decimal(cycle[counter])
                + delta
            )

            db.execute(
                "UPDATE unit14_cycles SET "
                + counter
                + " = ?, updated_at = ? "
                + "WHERE cycle_id = ?",
                (
                    unit_14_amount(new_counter),
                    now,
                    cycle["cycle_id"]
                )
            )

            stage[stage_column] = (
                unit_14_amount(
                    new_stage_quantity
                )
            )

            state = unit_14_stage_completion(
                stage
            )

            db.execute(
                "UPDATE unit14_stage_targets SET "
                + stage_column
                + " = ?, completed = ?, "
                + "completed_at = ?, updated_at = ? "
                + "WHERE cycle_id = ? AND stage = ?",
                (
                    unit_14_amount(
                        new_stage_quantity
                    ),
                    int(state["complete"]),
                    now if state["complete"] else None,
                    now,
                    cycle["cycle_id"],
                    order["stage"]
                )
            )

            transaction_id = (
                client_order_id
                + ":"
                + unit_14_amount(cumulative)
            )

            db.execute(
                """
                INSERT INTO unit14_transactions (
                    transaction_id,
                    cycle_id,
                    client_order_id,
                    stage,
                    action,
                    direction,
                    quantity,
                    cumulative_quantity,
                    execution_price,
                    created_at
                )
                VALUES (
                    ?, ?, ?, ?, ?, ?,
                    ?, ?, ?, ?
                )
                """,
                (
                    transaction_id,
                    cycle["cycle_id"],
                    client_order_id,
                    order["stage"],
                    order["action"],
                    order["direction"],
                    unit_14_amount(delta),
                    unit_14_amount(cumulative),
                    (
                        unit_14_amount(
                            incremental_price
                        )
                        if incremental_price is not None
                        else None
                    ),
                    now
                )
            )

            if (
                order["stage"] in ("H1", "H2")
                and order["action"] == "CLOSE"
            ):

                movement = (
                    unit_14_create_movement_handover(
                        db,
                        cycle,
                        transaction_id,
                        "HEDGE_CLOSE",
                        delta,
                        incremental_price
                    )
                )

            elif (
                order["stage"] in ("R1", "R2")
                and order["action"] == "OPEN"
            ):

                movement = (
                    unit_14_create_movement_handover(
                        db,
                        cycle,
                        transaction_id,
                        "RECOVERY_OPEN",
                        delta,
                        incremental_price
                    )
                )

            if state["complete"]:

                db.execute(
                    """
                    UPDATE unit14_cycles
                    SET
                        status = ?,
                        active_stage = NULL,
                        updated_at = ?
                    WHERE cycle_id = ?
                    """,
                    (
                        order["stage"] + "_COMPLETE",
                        now,
                        cycle["cycle_id"]
                    )
                )

            unit_14_event(
                db,
                cycle["cycle_id"],
                "CONFIRMED_STAGE_FILL",
                {
                    "transaction_id": transaction_id,
                    "stage": order["stage"],
                    "action": order["action"],
                    "quantity": delta,
                    "cumulative_quantity": cumulative,
                    "execution_price": incremental_price,
                    "stage_complete": state["complete"],
                }
            )

        status = details["status"]

        if status == "FILLED" and cumulative < requested:

            status = "ACK_UNKNOWN"

        if status == "ACKNOWLEDGED" and cumulative > 0:

            status = "PARTIALLY_FILLED"

        exchange_id = (
            details["exchange_order_id"]
            or order["exchange_order_id"]
        )

        if (
            average is None
            and cumulative == previous_confirmed
        ):

            average = order["average_fill_price"]

        db.execute(
            """
            UPDATE unit14_orders
            SET
                confirmed_quantity = ?,
                accounted_quantity = ?,
                average_fill_price = ?,
                exchange_order_id = ?,
                status = ?,
                exchange_response = ?,
                last_error = ?,
                updated_at = ?
            WHERE client_order_id = ?
            """,
            (
                unit_14_amount(cumulative),
                unit_14_amount(cumulative),
                (
                    unit_14_amount(average)
                    if average is not None
                    else None
                ),
                exchange_id,
                status,
                unit_14_json(response),
                (
                    "FILL_PRICE_UNAVAILABLE"
                    if cumulative > 0 and average is None
                    else None
                ),
                now,
                client_order_id
            )
        )

        db.commit()

    except Exception:

        db.rollback()
        raise

    finally:

        db.close()

    return {
        "client_order_id": client_order_id,
        "exchange_order_id": exchange_id,
        "cycle_id": order["cycle_id"],
        "stage": order["stage"],
        "action": order["action"],
        "status": status,
        "confirmed_quantity": cumulative,
        "accounted_delta": delta,
        "incremental_fill_price": incremental_price,
        "transaction_id": transaction_id,
        "unit13_movement": movement,
        "reason": "EXCHANGE_RESPONSE_ACCOUNTED",
    }


# ============================================================
# 14.50 DIRECT STAGE SUBMISSION
#
# NO SIGNAL QUALIFICATION.
# NO BOT_MODE RESTRICTION.
# NO ENTRY MARGIN REVALIDATION.
# ============================================================

def unit_14_submit_stage_order(
    cycle,
    action,
    context
):

    endpoints = unit_14_execution_endpoints(
        context
    )

    if cycle["account_id"] != context["account_id"]:

        raise ValueError(
            "EXECUTION ACCOUNT CONFLICT"
        )

    if (
        cycle["execution_environment"]
        != context["execution_environment"]
    ):

        raise ValueError(
            "EXECUTION ENVIRONMENT CONFLICT"
        )

    with UNIT_14_LOCK:

        reservation = (
            unit_14_reserve_stage_order(
                cycle,
                action
            )
        )

        client_id = reservation[
            "client_order_id"
        ]

        if not reservation["created"]:

            return {
                "client_order_id": client_id,
                "status": "ORDER_RECONCILIATION",
                "exchange_write": False,
            }

        payload = reservation["payload"]

        log(
            "UNIT 14 DIRECT ORDER = "
            + unit_14_json(payload)
        )

        try:

            response = unit_14_v3_signed_request(
                "POST",
                endpoints["order"],
                payload,
                context
            )

            result = (
                unit_14_account_stage_response(
                    client_id,
                    response,
                    require_identity=False
                )
            )

            result["exchange_write"] = True

            return result

        except Exception as exc:

            unit_14_mark_ack_unknown(
                client_id,
                str(exc)
            )

            return {
                "client_order_id": client_id,
                "cycle_id": cycle["cycle_id"],
                "stage": action["stage"],
                "action": action["action"],
                "status": "ACK_UNKNOWN",
                "accounted_delta": Decimal("0"),
                "exchange_write": True,
                "reason": str(exc),
            }


# ============================================================
# 14.51 ORDER HISTORY NORMALIZATION
# ============================================================

def unit_14_history_records(response):

    if isinstance(response, list):

        return response

    if not isinstance(response, dict):

        raise ValueError(
            "INVALID HISTORY RESPONSE"
        )

    if "code" in response:

        if str(response["code"]) not in (
            "0", "00000", "200"
        ):

            raise RuntimeError(
                "HISTORY API ERROR: "
                + str(response["code"])
            )

    for key in (
        "data",
        "orders",
        "orderList",
        "list",
        "rows",
        "records"
    ):

        if key not in response:
            continue

        value = response[key]

        if isinstance(value, list):

            return value

        if isinstance(value, dict):

            return unit_14_history_records(
                value
            )

    if (
        response.get("orderId")
        or response.get("clientOrderId")
    ):

        return [response]

    raise ValueError(
        "ORDER HISTORY RECORDS UNAVAILABLE"
    )


# ============================================================
# 14.52 DIRECT ORDER HISTORY
# ============================================================

def unit_14_v3_history(
    symbol,
    context,
    page=0,
    limit=100
):

    endpoints = unit_14_execution_endpoints(
        context
    )

    response = unit_14_v3_signed_request(
        "GET",
        endpoints["history"],
        {
            "symbol": symbol,
            "limit": limit,
            "page": page,
        },
        context
    )

    return unit_14_history_records(
        response
    )


# ============================================================
# 14.53 EXACT HISTORY SELECTION
#
# NEVER MATCH BY QUANTITY ALONE.
# ============================================================

def unit_14_find_history_order(
    order,
    history
):

    matches = []

    for record in history:

        if not isinstance(record, dict):
            continue

        try:

            details = unit_14_response_details(
                record
            )

            if unit_14_order_identity_matches(
                order,
                details,
                require_identity=True
            ):

                matches.append(
                    (record, details)
                )

        except Exception:

            continue

    if not matches:

        return None

    exchange_ids = {
        str(details["exchange_order_id"])
        for _, details in matches
        if details["exchange_order_id"]
    }

    if len(exchange_ids) > 1:

        raise ValueError(
            "MULTIPLE EXCHANGE ORDER IDENTITIES"
        )

    def priority(item):

        record, details = item

        timestamp = (
            record.get("updateTime")
            or record.get("updatedTime")
            or record.get("time")
            or 0
        )

        try:

            timestamp = int(timestamp)

        except Exception:

            timestamp = 0

        return (
            details["filled_quantity"],
            int(
                details["status"]
                in UNIT_14_TERMINAL_STATES
            ),
            timestamp
        )

    matches.sort(
        key=priority,
        reverse=True
    )

    return matches[0][0]


# ============================================================
# 14.54 PERSISTENT ORDER RECONCILIATION
#
# SEARCH ADDITIONAL HISTORY PAGES
# WHEN FIRST PAGE DOES NOT CONTAIN
# THE ORIGINAL ORDER.
# ============================================================

def unit_14_reconcile_stage_order(
    order,
    context,
    history=None,
    max_pages=5
):

    if order["account_id"] != context["account_id"]:

        raise ValueError(
            "RECONCILIATION ACCOUNT CONFLICT"
        )

    record = None

    if history is not None:

        record = unit_14_find_history_order(
            order,
            history
        )

    if record is None:

        start_page = (
            1 if history is not None else 0
        )

        for page in range(
            start_page,
            max_pages
        ):

            records = unit_14_v3_history(
                order["order_symbol"],
                context,
                page=page
            )

            record = unit_14_find_history_order(
                order,
                records
            )

            if record is not None:

                break

            if not records:

                break

    if record is None:

        return {
            "client_order_id": order["client_order_id"],
            "status": order["status"],
            "accounted_delta": Decimal("0"),
            "exchange_write": False,
            "reason": "ORDER_NOT_YET_LOCATED",
        }

    result = unit_14_account_stage_response(
        order["client_order_id"],
        record,
        require_identity=True
    )

    result["exchange_write"] = False

    return result


# ============================================================
# 14.55 ACCOUNT-WIDE HEDGE RECONCILIATION
#
# BACKUP ORDERS ARE HANDLED IN PART 3.
# ============================================================

def unit_14_reconcile_pending_hedges(
    context
):

    pending = unit_14_pending_orders(
        context["account_id"]
    )

    history_cache = {}

    results = []

    errors = []

    for order in pending:

        if order["stage"] not in UNIT_14_HEDGE_STAGES:

            continue

        symbol = order["order_symbol"]

        try:

            if symbol not in history_cache:

                history_cache[symbol] = (
                    unit_14_v3_history(
                        symbol,
                        context
                    )
                )

            result = (
                unit_14_reconcile_stage_order(
                    order,
                    context,
                    history_cache[symbol]
                )
            )

            results.append(result)

        except Exception as exc:

            errors.append({
                "client_order_id": order[
                    "client_order_id"
                ],
                "cycle_id": order["cycle_id"],
                "error": str(exc),
            })

    return {
        "reconciliation_results": results,
        "reconciliation_errors": errors,
        "exchange_write": False,
    }


# ============================================================
# 14.56 PENDING UNIT 13 HANDOVERS
# ============================================================

def unit_14_pending_handovers(
    account_id,
    handover_type=None
):

    conditions = [
        "c.account_id = ?",
        "h.delivered = 0",
    ]

    parameters = [
        account_id
    ]

    if handover_type is not None:

        conditions.append(
            "h.handover_type = ?"
        )

        parameters.append(
            handover_type
        )

    db = unit_14_db()

    try:

        rows = db.execute(
            """
            SELECT h.*
            FROM unit14_handovers h
            JOIN unit14_cycles c
            ON c.cycle_id = h.cycle_id
            WHERE
            """
            + " AND ".join(conditions)
            + " ORDER BY h.created_at",
            parameters
        ).fetchall()

        result = []

        for row in rows:

            item = dict(row)

            item["payload"] = json.loads(
                item["payload"]
            )

            result.append(item)

        return result

    finally:

        db.close()


# ============================================================
# 14.57 CONFIRMED HANDOVER DELIVERY
#
# MARK DELIVERED ONLY AFTER
# UNIT 13 SUCCESSFUL APPLICATION.
# ============================================================

def unit_14_mark_handover_delivered(
    handover_id
):

    db = unit_14_db()

    try:

        db.execute(
            """
            UPDATE unit14_handovers
            SET
                delivered = 1,
                delivered_at = ?
            WHERE handover_id = ?
            """,
            (
                unit_14_now(),
                handover_id
            )
        )

    finally:

        db.close()


# ============================================================
# 14.58 IMMEDIATE UNIT 13 MOVEMENT DELIVERY
#
# NO WAIT FOR NEXT ENTRY CYCLE.
#
# UNIT 13 MOVEMENT ID MUST BE
# IDEMPOTENT ACROSS RESTARTS.
# ============================================================

def unit_14_deliver_original_movements(
    account_id
):

    pending = unit_14_pending_handovers(
        account_id,
        "EXTERNAL_MOVEMENT"
    )

    delivered = []

    errors = []

    for handover in pending:

        movement = handover["payload"]

        try:

            lot = unit_13_get_lot(
                movement["lot_id"]
            )

            if lot is None:

                raise ValueError(
                    "UNIT 13 LOT UNAVAILABLE"
                )

            if lot["account_id"] != account_id:

                raise ValueError(
                    "MOVEMENT ACCOUNT CONFLICT"
                )

            result = (
                unit_13_apply_external_movement(
                    movement["lot_id"],
                    movement["movement_id"],
                    movement["movement_type"],
                    movement["quantity"],
                    movement.get("execution_price"),
                    movement.get(
                        "source_transaction_id"
                    )
                )
            )

            if result is None:

                raise RuntimeError(
                    "UNIT 13 MOVEMENT NOT CONFIRMED"
                )

            unit_14_mark_handover_delivered(
                handover["handover_id"]
            )

            delivered.append({
                "handover_id": handover["handover_id"],
                "movement": movement,
                "result": result,
            })

        except Exception as exc:

            errors.append({
                "handover_id": handover["handover_id"],
                "error": str(exc),
            })

            # Preserve chronological ordering
            # of outstanding movement records.

            break

    return {
        "delivered": delivered,
        "errors": errors,
    }


# ============================================================
# 14.59 SYNCHRONIZE TP1 COMPLETION
#
# NO NEW HEDGE AFTER TP1.
#
# EXISTING HEDGE RECOVERY CONTINUES.
# ============================================================

def unit_14_sync_original_lot(
    cycle_id
):

    cycle = unit_14_get_cycle(
        cycle_id
    )

    lot = unit_13_get_lot(
        cycle["lot_id"]
    )

    if lot is None:

        return cycle

    tp1_completed = int(
        bool(lot.get("tp1_completed"))
    )

    db = unit_14_db()

    try:

        db.execute(
            """
            UPDATE unit14_cycles
            SET
                tp1_completed = ?,
                updated_at = ?
            WHERE cycle_id = ?
            """,
            (
                tp1_completed,
                unit_14_now(),
                cycle_id
            )
        )

    finally:

        db.close()

    return unit_14_get_cycle(
        cycle_id
    )


# ============================================================
# 14.60 ZERO RECOVERY STAGE COMPLETION
#
# DIRECT R1 AFTER H1:
#
# R2 MAY HAVE ZERO ACTUAL TARGET.
#
# DO NOT WAIT FOR AN UNNECESSARY
# SECOND RECOVERY THRESHOLD.
# ============================================================

def unit_14_complete_zero_recovery_stages(
    cycle_id
):

    db = unit_14_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        cycle = db.execute(
            """
            SELECT *
            FROM unit14_cycles
            WHERE cycle_id = ?
            """,
            (cycle_id,)
        ).fetchone()

        if not cycle["recovery_started"]:

            db.commit()

            return

        rows = db.execute(
            """
            SELECT *
            FROM unit14_stage_targets
            WHERE cycle_id = ?
            AND stage IN ('R1', 'R2')
            """,
            (cycle_id,)
        ).fetchall()

        now = unit_14_now()

        for row in rows:

            if (
                Decimal(row["close_target"]) == 0
                and Decimal(row["open_target"]) == 0
            ):

                db.execute(
                    """
                    UPDATE unit14_stage_targets
                    SET
                        activated = 1,
                        completed = 1,
                        activated_at = COALESCE(
                            activated_at, ?
                        ),
                        completed_at = COALESCE(
                            completed_at, ?
                        ),
                        updated_at = ?
                    WHERE cycle_id = ?
                    AND stage = ?
                    """,
                    (
                        now,
                        now,
                        now,
                        cycle_id,
                        row["stage"]
                    )
                )

        db.commit()

    except Exception:

        db.rollback()
        raise

    finally:

        db.close()


# ============================================================
# 14.61 ACTUAL RECOVERY COMPLETION
#
# BOTH ORIGINAL DEFICIT AND
# REMAINING OPPOSITE QUANTITY
# MUST BE RESOLVED.
# ============================================================

def unit_14_refresh_recovery_completion(
    cycle_id
):

    unit_14_complete_zero_recovery_stages(
        cycle_id
    )

    db = unit_14_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        cycle = dict(
            db.execute(
                """
                SELECT *
                FROM unit14_cycles
                WHERE cycle_id = ?
                """,
                (cycle_id,)
            ).fetchone()
        )

        if not cycle["recovery_started"]:

            db.commit()

            return cycle

        stages = {
            row["stage"]: dict(row)
            for row in db.execute(
                """
                SELECT *
                FROM unit14_stage_targets
                WHERE cycle_id = ?
                AND stage IN ('R1', 'R2')
                """,
                (cycle_id,)
            ).fetchall()
        }

        distribution = (
            unit_14_cycle_distribution(
                cycle
            )
        )

        complete = (
            bool(stages["R1"]["completed"])
            and bool(stages["R2"]["completed"])
            and distribution[
                "remaining_opposite_quantity"
            ] == 0
            and distribution[
                "remaining_original_deficit"
            ] == 0
        )

        if complete and not cycle["recovery_complete"]:

            now = unit_14_now()

            db.execute(
                """
                UPDATE unit14_cycles
                SET
                    recovery_complete = 1,
                    status = 'RECOVERY_COMPLETE',
                    active_stage = NULL,
                    updated_at = ?
                WHERE cycle_id = ?
                """,
                (
                    now,
                    cycle_id
                )
            )

            unit_14_event(
                db,
                cycle_id,
                "ACTUAL_RECOVERY_COMPLETE",
                distribution
            )

        db.commit()

    except Exception:

        db.rollback()
        raise

    finally:

        db.close()

    return unit_14_get_cycle(
        cycle_id
    )


# ============================================================
# 14.62 FRESH MARKET PRICE
#
# DYNAMIC ATR IS SUPPLIED BY
# THE CURRENT MARKET ANALYSIS SCAN.
# ============================================================

def unit_14_refresh_market(
    config,
    cycle,
    market_data
):

    symbol = cycle["market_symbol"]

    existing = unit_14_cycle_market_data(
        cycle,
        market_data
    )

    snapshot = weex_mark_price(
        symbol=symbol,
        config=config
    )

    reported_symbol = (
        snapshot.get("symbol")
        or snapshot.get("market_symbol")
    )

    if reported_symbol != symbol:

        raise ValueError(
            "FRESH MARKET SYMBOL CONFLICT"
        )

    mark = snapshot.get("price")

    if mark is None:

        mark = snapshot.get("mark_price")

    return {
        symbol: {
            "market_symbol": symbol,
            "symbol": symbol,
            "mark_price": unit_14_v3_D(
                mark,
                allow_zero=False
            ),
            "dynamic_atr": existing["dynamic_atr"],
        }
    }


# ============================================================
# 14.63 FRESH PHYSICAL POSITIONS
#
# NO ACCOUNT BALANCE DEPENDENCY.
# ============================================================

def unit_14_refresh_positions(
    context
):

    return unit_8_account_positions(
        context
    )


# ============================================================
# 14.64 EXECUTE ONE PROTECTION STAGE
#
# REASSESS AFTER EVERY CONFIRMED LEG.
#
# NO ARTIFICIAL COOLDOWN.
# ============================================================

def unit_14_execute_stage(
    config,
    context,
    cycle_id,
    stage,
    market_data,
    contract=None
):

    executions = []

    actions = []

    errors = []

    unit_14_activate_stage(
        cycle_id,
        stage
    )

    for progression in range(
        UNIT_14_MAX_PROGRESSIONS
    ):

        cycle = unit_14_get_cycle(
            cycle_id
        )

        state = unit_14_stage_completion(
            unit_14_stage_targets(
                cycle_id
            )[stage]
        )

        if state["complete"]:

            break

        if unit_14_pending_orders(
            context["account_id"],
            cycle_id
        ):

            break

        try:

            positions = unit_14_refresh_positions(
                context
            )

            current_market = unit_14_refresh_market(
                config,
                cycle,
                market_data
            )

            market = unit_14_cycle_market_data(
                cycle,
                current_market
            )

            balance = unit_14_available_balance(
                context
            )

            action = unit_14_select_stage_action(
                config,
                cycle,
                stage,
                market["mark_price"],
                positions,
                balance,
                contract
            )

            actions.append(action)

            if not action["action_ready"]:

                break

            result = unit_14_submit_stage_order(
                cycle,
                action,
                context
            )

            executions.append(result)

            client_id = result.get(
                "client_order_id"
            )

            if not client_id:

                break

            order = unit_14_get_order(
                client_id
            )

            if order is None:

                break

            if order["status"] in UNIT_14_PENDING_STATES:

                try:

                    reconciliation = (
                        unit_14_reconcile_stage_order(
                            order,
                            context
                        )
                    )

                    executions.append(
                        reconciliation
                    )

                except Exception as exc:

                    errors.append({
                        "client_order_id": client_id,
                        "error": str(exc),
                    })

                order = unit_14_get_order(
                    client_id
                )

            delivery = (
                unit_14_deliver_original_movements(
                    context["account_id"]
                )
            )

            errors.extend(
                delivery["errors"]
            )

            if delivery["errors"]:

                break

            if order["status"] in UNIT_14_PENDING_STATES:

                break

            if order["status"] not in (
                "FILLED",
                "CANCELED",
                "EXPIRED"
            ):

                break

            if Decimal(
                order["confirmed_quantity"]
            ) <= 0:

                break

            # A terminal partial fill is
            # accounted and the remaining
            # stage quantity is recalculated.

        except Exception as exc:

            errors.append({
                "cycle_id": cycle_id,
                "stage": stage,
                "progression": progression,
                "error": str(exc),
            })

            break

    final_state = unit_14_stage_completion(
        unit_14_stage_targets(
            cycle_id
        )[stage]
    )

    if stage in ("R1", "R2"):

        unit_14_refresh_recovery_completion(
            cycle_id
        )

    return {
        "cycle_id": cycle_id,
        "stage": stage,
        "actions": actions,
        "executions": executions,
        "stage_state": final_state,
        "stage_complete": final_state["complete"],
        "errors": errors,
        "exchange_write": any(
            item.get("exchange_write", False)
            for item in executions
        ),
    }


# ============================================================
# 14.65 COMBINED HEDGE AND RECOVERY
#
# H1 + H2 IN THE SAME SCAN.
#
# R1 + R2 IN THE SAME SCAN.
#
# DIRECT R1 AFTER H1.
#
# DO NOT REOPEN COMPLETED STAGES.
# ============================================================

def unit_14_execute_protection_cycle(
    config,
    context,
    cycle_id,
    market_data,
    contract=None
):

    plans = []

    stage_results = []

    errors = []

    with UNIT_14_LOCK:

        cycle = unit_14_sync_original_lot(
            cycle_id
        )

        if unit_14_pending_orders(
            context["account_id"],
            cycle_id
        ):

            return {
                "cycle_id": cycle_id,
                "status": "ORDER_RECONCILIATION",
                "stage_results": [],
                "exchange_write": False,
            }

        for _ in range(4):

            cycle = unit_14_get_cycle(
                cycle_id
            )

            if cycle["recovery_complete"]:

                break

            current_market = unit_14_refresh_market(
                config,
                cycle,
                market_data
            )

            plan = unit_14_protection_plan(
                config,
                context,
                cycle,
                current_market
            )

            plans.append(plan)

            if plan["start_recovery"]:

                cycle = (
                    unit_14_prepare_recovery_targets(
                        cycle_id
                    )
                )

                if not cycle["recovery_started"]:

                    break

                unit_14_complete_zero_recovery_stages(
                    cycle_id
                )

            selected = plan["selected_stages"]

            if not selected:

                break

            stage = selected[0]

            stages = unit_14_stage_targets(
                cycle_id
            )

            state = unit_14_stage_completion(
                stages[stage]
            )

            if state["complete"]:

                if len(selected) > 1:

                    stage = selected[1]

                else:

                    break

            result = unit_14_execute_stage(
                config,
                context,
                cycle_id,
                stage,
                current_market,
                contract
            )

            stage_results.append(result)

            errors.extend(
                result["errors"]
            )

            if not result["stage_complete"]:

                break

            # Preserve the combined trigger
            # already observed in this scan.

            if len(selected) > 1:

                next_stage = selected[1]

                if next_stage != stage:

                    current_cycle = (
                        unit_14_get_cycle(
                            cycle_id
                        )
                    )

                    next_state = (
                        unit_14_stage_completion(
                            unit_14_stage_targets(
                                cycle_id
                            )[next_stage]
                        )
                    )

                    if (
                        not next_state["complete"]
                        and not current_cycle[
                            "recovery_complete"
                        ]
                    ):

                        if (
                            next_stage == "H2"
                            and current_cycle[
                                "tp1_completed"
                            ]
                        ):

                            break

                        combined_result = (
                            unit_14_execute_stage(
                                config,
                                context,
                                cycle_id,
                                next_stage,
                                current_market,
                                contract
                            )
                        )

                        stage_results.append(
                            combined_result
                        )

                        errors.extend(
                            combined_result["errors"]
                        )

                        if not combined_result[
                            "stage_complete"
                        ]:

                            break

        final_cycle = (
            unit_14_refresh_recovery_completion(
                cycle_id
            )
        )

    return {
        "cycle_id": cycle_id,
        "plans": plans,
        "stage_results": stage_results,
        "cycle": final_cycle,
        "status": final_cycle["status"],
        "recovery_complete": bool(
            final_cycle["recovery_complete"]
        ),
        "errors": errors,
        "exchange_write": any(
            item["exchange_write"]
            for item in stage_results
        ),
    }


# ============================================================
# 14.66 ACCOUNT-WIDE HEDGE MANAGEMENT
#
# LONG AND SHORT CYCLES INDEPENDENT.
#
# FAILURE OF ONE CYCLE DOES NOT
# TERMINATE OTHER CYCLES.
# ============================================================

def unit_14_manage_protection_cycles(
    config,
    context,
    market_data,
    contracts=None
):

    contracts = contracts or {}

    reconciliation = (
        unit_14_reconcile_pending_hedges(
            context
        )
    )

    delivery = (
        unit_14_deliver_original_movements(
            context["account_id"]
        )
    )

    cycles = unit_14_active_cycles(
        context["account_id"]
    )

    results = []

    errors = []

    errors.extend(
        reconciliation["reconciliation_errors"]
    )

    errors.extend(
        delivery["errors"]
    )

    for cycle in cycles:

        if cycle["recovery_complete"]:

            continue

        try:

            result = (
                unit_14_execute_protection_cycle(
                    config,
                    context,
                    cycle["cycle_id"],
                    market_data,
                    contracts.get(
                        cycle["market_symbol"]
                    )
                )
            )

            results.append(result)

            errors.extend(
                result.get("errors", [])
            )

        except Exception as exc:

            errors.append({
                "cycle_id": cycle["cycle_id"],
                "order_symbol": cycle["order_symbol"],
                "direction": cycle["direction"],
                "error": str(exc),
            })

    return {
        "active_cycle_count": len(cycles),
        "protection_results": results,
        "reconciliation": reconciliation,
        "movement_delivery": delivery,
        "errors": errors,
        "management_continues": True,
        "exchange_write": any(
            item.get("exchange_write", False)
            for item in results
        ),
    }


# ============================================================
# 14.67 PROTECTION EXECUTION REPORT
# ============================================================

def unit_14_protection_report(
    result
):

    log("=" * 72)

    log("WEEX UNIT 14 V9 PROTECTION EXECUTION")

    cycle = result.get("cycle") or {}

    for label, key in (
        ("CYCLE ID", "cycle_id"),
        ("SYMBOL", "order_symbol"),
        ("DIRECTION", "direction"),
        ("ORIGINAL ENTRY", "original_entry"),
        ("ADVERSE PEAK", "adverse_peak"),
        ("MARK PRICE", "latest_mark"),
        ("DYNAMIC ATR", "dynamic_atr"),
        ("HEDGE CLOSED", "hedge_closed_quantity"),
        ("HEDGE OPENED", "hedge_opened_quantity"),
        ("RECOVERY CLOSED", "recovery_closed_quantity"),
        ("RECOVERY OPENED", "recovery_opened_quantity"),
        ("RECOVERY COMPLETE", "recovery_complete"),
        ("STATUS", "status"),
    ):

        log(
            "UNIT 14 "
            + label
            + " = "
            + str(cycle.get(key))
        )

    plans = result.get(
        "plans", []
    )

    if plans:

        plan = plans[-1]

        for stage in UNIT_14_HEDGE_STAGES:

            log(
                "UNIT 14 "
                + stage
                + " PRICE = "
                + str(
                    plan["references"].get(stage)
                )
            )

            log(
                "UNIT 14 "
                + stage
                + " REACHED = "
                + str(
                    plan["triggers"].get(stage)
                )
            )

    cycle_id = cycle.get("cycle_id")

    if cycle_id:

        stages = unit_14_stage_targets(
            cycle_id
        )

        for stage in UNIT_14_HEDGE_STAGES:

            state = unit_14_stage_completion(
                stages[stage]
            )

            log(
                "UNIT 14 "
                + stage
                + " STATE = "
                + unit_14_json(state)
            )

    for stage_result in result.get(
        "stage_results", []
    ):

        for execution in stage_result.get(
            "executions", []
        ):

            log(
                "UNIT 14 EXECUTION = "
                + unit_14_json(execution)
            )

    for error in result.get(
        "errors", []
    ):

        log(
            "UNIT 14 ERROR = "
            + unit_14_json(error)
        )

    log("=" * 72)


# ============================================================
# 14.68 OPTIONAL LOCAL EXECUTION TESTS
#
# NO NETWORK.
# NO SQLITE MUTATION.
# NO EXCHANGE ORDER.
# ============================================================

def unit_14_part2_local_test():

    D = Decimal

    tests = {}

    cases = (
        ("LONG", "OPEN", "BUY"),
        ("LONG", "CLOSE", "SELL"),
        ("SHORT", "OPEN", "SELL"),
        ("SHORT", "CLOSE", "BUY"),
    )

    for direction, action, expected in cases:

        payload = unit_14_order_payload(
            "TESTSUSDT",
            direction,
            action,
            "6.5",
            "TEST-ORDER"
        )

        tests[
            direction + "_" + action
        ] = (
            payload["side"] == expected
            and payload["positionSide"] == direction
            and payload["quantity"] == "6.5"
        )

    incremental = (
        unit_14_incremental_fill_price(
            D("5"),
            D("3.200"),
            D("10"),
            D("3.250")
        )
    )

    tests["INCREMENTAL_FILL_PRICE"] = (
        incremental == D("3.300")
    )

    acknowledged = unit_14_response_details({
        "orderId": "123",
        "status": "NEW",
        "executedQty": "0",
    })

    tests["ACK_NOT_FILL"] = (
        acknowledged["status"] == "ACKNOWLEDGED"
        and acknowledged["filled_quantity"] == 0
    )

    partial = unit_14_response_details({
        "orderId": "123",
        "status": "PARTIALLY_FILLED",
        "executedQty": "3",
        "avgPrice": "3.200",
    })

    tests["PARTIAL_FILL"] = (
        partial["status"] == "PARTIALLY_FILLED"
        and partial["filled_quantity"] == D("3")
    )

    filled = unit_14_response_details({
        "orderId": "123",
        "status": "FILLED",
        "executedQty": "6",
        "avgPrice": "3.200",
    })

    tests["CONFIRMED_FILL"] = (
        filled["status"] == "FILLED"
        and filled["filled_quantity"] == D("6")
    )

    incomplete_stage = {
        "close_target": "6",
        "open_target": "6",
        "closed_quantity": "5",
        "opened_quantity": "6",
        "activated": 1,
    }

    state = unit_14_stage_completion(
        incomplete_stage
    )

    tests["UNEQUAL_LEGS_NOT_COMPLETE"] = (
        not state["complete"]
        and state["close_outstanding"] == D("1")
        and state["open_outstanding"] == D("0")
    )

    completed_stage = {
        **incomplete_stage,
        "closed_quantity": "6",
    }

    tests["BOTH_LEGS_COMPLETE"] = (
        unit_14_stage_completion(
            completed_stage
        )["complete"]
    )

    return {
        "tests": tests,
        "passed": sum(
            bool(value)
            for value in tests.values()
        ),
        "total": len(tests),
        "all_pass": all(tests.values()),
        "exchange_write": False,
    }


# ============================================================
# END UNIT 14 V9
# PART 2 OF 3
#
# DIRECT H1 / H2 / R1 / R2 EXECUTION.
#
# OPEN FIRST WHEN EXECUTABLE.
#
# CLOSE FIRST WHEN MARGIN IS LIMITED.
#
# PROGRESSIVE OPENING.
#
# CONFIRMED INCREMENTAL FILL ACCOUNTING.
#
# PERSISTENT ORDER RECONCILIATION.
#
# COMBINED HEDGE AND RECOVERY.
#
# DIRECT R1 AFTER H1.
#
# IMMEDIATE UNIT 13 MOVEMENT HANDOVER.
#
# NO BOT_MODE MANAGEMENT RESTRICTION.
#
# NO ENTRY QUALIFICATION DEPENDENCY.
#
# PART 3 STARTS AT ZERO INDENTATION.
# ============================================================


