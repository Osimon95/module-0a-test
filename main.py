# ============================================================
# WEEX BOT - COMPLETE LEAN UNIT 1
# SHARED RUNTIME FOUNDATION
# DEMO AND LIVE CASH COMPATIBLE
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
from datetime import datetime, timezone, timedelta
from decimal import (
    Decimal,
    InvalidOperation,
    ROUND_DOWN,
    ROUND_UP,
    ROUND_HALF_UP,
    ROUND_FLOOR,
    ROUND_CEILING,
)


# ============================================================
# SHARED LOGGER
# ============================================================

def log(message):

    print(
        datetime.now(timezone.utc).isoformat(),
        message,
        flush=True,
    )


# ============================================================
# RUNTIME INITIALIZATION
# ============================================================

def fresh_reconstruction_unit_1():

    log("WEEX LEAN UNIT 1 RUNTIME READY")

    return True


FRESH_RECONSTRUCTION_UNIT_1_READY = (
    fresh_reconstruction_unit_1()
)


# ============================================================
# END COMPLETE LEAN UNIT 1
# UNIT 2 FOLLOWS
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE LEAN UNIT 2
# CENTRAL CONFIGURATION
# DEMO AND LIVE CASH COMPATIBLE
# FIXED RENDER LEVERAGE
# UNIVERSAL SYMBOL SELECTOR
# ZERO INDENTATION
# ============================================================

import os
import sqlite3
import re
from decimal import Decimal, InvalidOperation


def render_bool(name, default):
    value = os.getenv(
        name, str(default)
    ).strip().lower()

    if value not in ("true", "false"):
        raise ValueError(
            name + " must be true or false"
        )

    return value == "true"


def read_render_controls():
    mode = os.getenv(
        "BOT_MODE", "PAUSE"
    ).strip().upper()

    if mode not in ("RUN", "PAUSE"):
        raise ValueError(
            "BOT_MODE must be RUN or PAUSE"
        )

    return dict(
        CASH_ENABLED=render_bool(
            "CASH_ENABLED", False
        ),
        DEMO_ENABLED=render_bool(
            "DEMO_ENABLED", True
        ),
        DEMO_API_CREDENTIALS_ENABLED=render_bool(
            "DEMO_API_CREDENTIALS_ENABLED", True
        ),
        BOT_MODE=mode
    )


def execution_environment():
    return (
        "LIVE"
        if read_render_controls()["CASH_ENABLED"]
        else "DEMO"
    )


def new_entry_allowed():
    return (
        read_render_controls()["BOT_MODE"]
        == "RUN"
    )


def render_leverage(side):
    side = side.upper()

    if side not in ("LONG", "SHORT"):
        raise ValueError("Invalid position side")

    return unit_2_v9_number(
        os.environ[
            "WEEX_DEMO_" + side + "_LEVERAGE"
        ],
        side + " leverage"
    )


def universal_symbol_selector(
    market_symbol,
    demo_enabled=None
):
    symbol = market_symbol.strip().upper()

    if not re.fullmatch(r"[A-Z0-9]+USDT", symbol):
        raise ValueError(
            "Expected USDT market symbol"
        )

    if demo_enabled is None:
        demo_enabled = read_render_controls()[
            "DEMO_ENABLED"
        ]

    return (
        symbol[:-4] + "SUSDT"
        if demo_enabled
        else symbol
    )


def selected_credentials():
    prefix = (
        "WEEX_DEMO_"
        if read_render_controls()[
            "DEMO_API_CREDENTIALS_ENABLED"
        ]
        else "WEEX_LIVE_"
    )

    return tuple(
        os.environ[prefix + field]
        for field in (
            "API_KEY",
            "API_SECRET",
            "API_PASSPHRASE"
        )
    )


def unit_2_active_symbol_pair():
    requested = os.getenv(
        "WEEX_SYMBOL", "BTCUSDT"
    ).strip().upper()

    active = requested
    source = "RENDER_INITIAL_REQUEST"

    path = "/var/data/weex_symbol_switch.sqlite3"

    if os.path.isfile(path):
        with sqlite3.connect(path) as db:
            exists = db.execute(
                "SELECT 1 FROM sqlite_master "
                "WHERE type='table' "
                "AND name='symbol_switch'"
            ).fetchone()

            row = db.execute(
                "SELECT active_market "
                "FROM symbol_switch WHERE id=1"
            ).fetchone() if exists else None

        if row and row[0]:
            active = str(row[0]).upper()
            source = "PERSISTED_ACTIVE_SYMBOL"

    return dict(
        market_symbol=active,
        demo_order_symbol=universal_symbol_selector(
            active
        ),
        order_symbol=universal_symbol_selector(
            active
        ),
        source=source,
        persisted_state_found=(
            source == "PERSISTED_ACTIVE_SYMBOL"
        )
    )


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


def fresh_reconstruction_unit_2():

    if FRESH_RECONSTRUCTION_UNIT_1_READY is not True:
        raise RuntimeError(
            "UNIT 2 BLOCKED: UNIT 1 NOT READY"
        )

    def setting(name, default):
        return unit_2_v9_number(
            os.getenv(name, str(default)),
            name
        )

    e0_margin = setting(
        "INITIAL_ENTRY_MARGIN_USDT", "0.5"
    )

    backup_percent = setting(
        "BACKUP_MARGIN_PERCENT", "0.5"
    )

    buffer_percent = setting(
        "BACKUP_BUFFER_PERCENT", "0.3"
    )

    cap_percent = setting(
        "EXPOSURE_CAP_PERCENT", "35.0"
    )

    allocation_text = os.getenv(
        "TP_ALLOCATION_PERCENT",
        "TP1:10,TP2:20,TP3:70"
    )

    try:
        allocation_parts = {}

        for item in allocation_text.split(","):
            key, value = item.strip().split(":", 1)
            key = key.strip().upper()

            if key in allocation_parts:
                raise ValueError("Duplicate TP key")

            allocation_parts[key] = unit_2_v9_number(
                value.strip(), key
            )

        if set(allocation_parts) != {
            "TP1", "TP2", "TP3"
        }:
            raise ValueError(
                "TP1, TP2 and TP3 required"
            )

        if sum(allocation_parts.values()) != Decimal("100"):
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

    import sqlite3

    tp_roi_requested = os.getenv(
        "TP_NET_ROI_FLOOR_PERCENT",
        "TP1:20,TP2:40"
    ).strip()

    tp1_roi = Decimal("20")
    tp2_roi = Decimal("40")

    stage_path = "/var/data/unit14_stages.sqlite3"

    roi_db_path = os.path.join(
        os.path.dirname(stage_path),
        "weex_symbol_switch.sqlite3"
    )

    if os.path.isfile(roi_db_path):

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

    fee_mode = os.getenv(
        "SIGNAL_FEE_COVERAGE_ENABLED", "true"
    ).strip().lower()

    if fee_mode not in ("true", "false"):
        raise RuntimeError(
            "SIGNAL_FEE_COVERAGE_ENABLED "
            "MUST BE true OR false"
        )

    fee_coverage_enabled = fee_mode == "true"

    if tp1_roi <= 0 or tp2_roi <= tp1_roi:
        raise RuntimeError(
            "UNIT 2 TP ROI REJECTED: "
            "TP1 must be positive and TP2 must exceed TP1"
        )

    if backup_percent > 100:
        raise RuntimeError(
            "UNIT 2 BACKUP PERCENT EXCEEDS 100"
        )

    if buffer_percent >= 100:
        raise RuntimeError(
            "UNIT 2 INVALID LIQUIDATION BUFFER"
        )

    if cap_percent > 100:
        raise RuntimeError(
            "UNIT 2 EXPOSURE CAP EXCEEDS 100"
        )

    active_symbol_pair = unit_2_active_symbol_pair()

    exchange = {
        "name": "WEEX",
        "api_version": "V3",
        "contract_base_url":
            "https://api-contract.weex.com",

        "market_symbol":
            active_symbol_pair["market_symbol"],

        "demo_order_symbol":
            active_symbol_pair["demo_order_symbol"],

        "requested_market_symbol":
            os.getenv(
                "WEEX_SYMBOL", "BTCUSDT"
            ).strip().upper(),

        "requested_demo_symbol":
            universal_symbol_selector(
                os.getenv("WEEX_SYMBOL", "BTCUSDT"),
                True
            ),

        "active_symbol_source":
            active_symbol_pair["source"],

        "symbol_switch_deferred_until_flat": True,
    }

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

    strategy = {
        "initial_fixed_usdt": float(e0_margin),
        "initial_margin_percent": 5.0,
        "backup_margin_percent": float(backup_percent),
        "backup_buffer_percent": float(buffer_percent),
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

        "exposure_cap_percent": float(cap_percent),
        "exposure_cap_max_percent": 100.0,
        "exposure_cap_basis": "TRADING_ACCOUNT_EQUITY",

        "exposure_includes_initial": True,
        "exposure_includes_filled_backups": True,
        "exposure_includes_pending_margin": True,

        "progressive_backup_funding": True,
        "full_ladder_reservation_required": False,

        "tp1_allocation_percent":
            float(allocation_parts["TP1"]),

        "tp2_allocation_percent":
            float(allocation_parts["TP2"]),

        "tp3_allocation_percent":
            float(allocation_parts["TP3"]),

        "tp1_net_roi_floor_percent": float(tp1_roi),
        "tp2_net_roi_floor_percent": float(tp2_roi),

        "tp1_tp2_min_roi_separation_percent":
            float(tp2_roi - tp1_roi),

        "tp3_trailing_reference_percent": 0.20,
        "tp3_trailing_min_percent": 0.10,
        "tp3_trailing_max_percent": 0.40,

        "signal_expiry_seconds": 120,
        "loss_cooldown_seconds": 300,

        "one_direction_only": True,
        "anti_duplicate_orders": True,
        "active_trade_mode_lock": True,
        "exclusive_mode": True,
        "mode_confirmations_required": 3,

        "signal_fee_coverage_enabled":
            fee_coverage_enabled,
    }

    market_precision = {
        "quantity_step": 0.0001,
        "minimum_quantity": 0.0001,
        "price_step": 0.1,
        "contract_multiplier": 1.0,
        "symbol_specifications_confirmed": False,
    }

    qualification = {
        "common": {
            "mode_priority": (
                "BREAKOUT", "STRUCTURE", "SCALP"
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

    config = {
        "exchange": exchange,
        "execution_environment":
            execution_environment(),
        "safety": safety,
        "strategy": strategy,
        "market_precision": market_precision,
        "qualification": qualification,
    }

    def require(condition, message):
        if not condition:
            raise RuntimeError(
                "UNIT 2 CONFIG INVALID: " + message
            )

    require(
        exchange["name"] == "WEEX",
        "EXCHANGE"
    )

    require(
        exchange["api_version"] == "V3",
        "API VERSION"
    )

    require(
        e0_margin > 0,
        "E0 MARGIN"
    )

    require(
        0 < backup_percent <= 100,
        "BACKUP BALANCE PERCENT"
    )

    require(
        0 < buffer_percent < 100,
        "LIQUIDATION BUFFER"
    )

    require(
        strategy["max_backups"] == 5,
        "BACKUP COUNT"
    )

    require(
        Decimal("0") < cap_percent <= Decimal("100"),
        "EXPOSURE CAP"
    )

    require(
        "backup_multipliers" not in strategy,
        "OBSOLETE BACKUP MULTIPLIERS"
    )

    require(
        "leverage_target" not in strategy,
        "HARDCODED LEVERAGE"
    )

    for key in (
        "one_direction_only",
        "anti_duplicate_orders",
        "active_trade_mode_lock",
        "exclusive_mode",
        "progressive_backup_funding",
        "exposure_includes_initial",
        "exposure_includes_filled_backups",
        "exposure_includes_pending_margin",
    ):
        require(
            strategy.get(key) is True,
            key
        )

    require(
        strategy["full_ladder_reservation_required"]
        is False,
        "FULL LADDER RESERVATION"
    )

    for key in (
        "real_order_submission_enabled",
        "demo_order_submission_enabled",
        "exchange_mutation_enabled",
        "leverage_mutation_enabled",
        "margin_mode_mutation_enabled",
        "position_mode_mutation_enabled",
    ):
        require(
            safety[key] is False,
            "UNIT 2 WRITE SAFETY " + key
        )

    require(
        sum(
            strategy[key]
            for key in (
                "tp1_allocation_percent",
                "tp2_allocation_percent",
                "tp3_allocation_percent",
            )
        ) == 100.0,
        "TAKE PROFIT ALLOCATION"
    )

    require(
        strategy["tp1_net_roi_floor_percent"] > 0,
        "TP1 ROI FLOOR"
    )

    require(
        strategy["tp2_net_roi_floor_percent"]
        > strategy["tp1_net_roi_floor_percent"],
        "TP2 ROI FLOOR"
    )

    require(
        0 < strategy["tp3_trailing_min_percent"]
        <= strategy["tp3_trailing_reference_percent"]
        <= strategy["tp3_trailing_max_percent"],
        "TP3 TRAILING RANGE"
    )

    for key in (
        "quantity_step",
        "minimum_quantity",
        "price_step",
    ):
        require(
            market_precision[key] > 0,
            "MARKET PRECISION " + key
        )

    require(
        qualification["common"]["mode_priority"]
        == ("BREAKOUT", "STRUCTURE", "SCALP"),
        "STRATEGY PRIORITY"
    )

    require(
        qualification["scalp"]["quality_threshold"]
        == 70.0,
        "SCALP QUALITY"
    )

    config["exchange"].update(active_symbol_pair)

    config["exchange"]["requested_demo_symbol"] = (
        universal_symbol_selector(
            config["exchange"]["requested_market_symbol"],
            True
        )
    )

    config["controls"] = read_render_controls()

    log(
        "UNIT 2 CONFIGURATION READY: "
        + config["execution_environment"]
    )

    return config


FRESH_RECONSTRUCTION_CONFIG = (
    fresh_reconstruction_unit_2()
)

FRESH_UNIT_2_OPTIMIZATION_READY = True


# ============================================================
# END COMPLETE LEAN UNIT 2
# UNIT 3 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE LEAN UNIT 3
# UNIVERSAL PUBLIC MARKET DATA
# DEMO AND LIVE CASH COMPATIBLE
# SHARED PUBLIC API TRANSPORT
# ZERO INDENTATION
# ============================================================


# ============================================================
# UNIT 3.1 - SHARED PUBLIC API REQUEST
# ============================================================

def weex_public_request(
    endpoint,
    params=None,
    timeout=15
):
    base_url = (
        FRESH_RECONSTRUCTION_CONFIG
        ["exchange"]["contract_base_url"]
    )

    query = urllib.parse.urlencode(
        params or {}
    )

    url = base_url + endpoint

    if query:
        url += "?" + query

    request = urllib.request.Request(
        url=url,
        method="GET",
        headers={
            "Accept": "application/json",
            "User-Agent": "WEEX-Lean-Bot"
        }
    )

    try:
        with urllib.request.urlopen(
            request,
            timeout=timeout
        ) as response:

            return json.loads(
                response.read().decode("utf-8")
            )

    except urllib.error.HTTPError as exc:

        body = exc.read().decode(
            "utf-8",
            errors="replace"
        )

        raise RuntimeError(
            "WEEX PUBLIC HTTP ERROR "
            + str(exc.code)
            + ": "
            + body[:500]
        ) from exc

    except urllib.error.URLError as exc:

        raise RuntimeError(
            "WEEX PUBLIC CONNECTION ERROR: "
            + str(exc.reason)
        ) from exc


# ============================================================
# UNIT 3.2 - ACTIVE MARKET SYMBOL
# ============================================================

def active_market_symbol():

    return (
        FRESH_RECONSTRUCTION_CONFIG
        ["exchange"]["market_symbol"]
        .strip().upper()
    )


# ============================================================
# UNIT 3.3 - MARK PRICE VALIDATION
# ============================================================

def unit_3_validate_mark_payload(
    payload,
    expected_symbol,
    received_time_ms,
    max_age_ms=120000,
    future_tolerance_ms=15000
):

    if not isinstance(payload, dict):
        raise RuntimeError(
            "UNIT 3 INVALID RESPONSE TYPE"
        )

    if payload.get("symbol") != expected_symbol:
        raise RuntimeError(
            "UNIT 3 RESPONSE SYMBOL MISMATCH"
        )

    try:
        price = float(payload.get("price"))

    except (
        TypeError,
        ValueError,
        OverflowError
    ) as exc:

        raise RuntimeError(
            "UNIT 3 INVALID MARKET PRICE"
        ) from exc

    if not math.isfinite(price) or price <= 0:
        raise RuntimeError(
            "UNIT 3 NON-FINITE OR NON-POSITIVE PRICE"
        )

    timestamp = payload.get("time")

    if (
        not isinstance(timestamp, int)
        or isinstance(timestamp, bool)
        or timestamp <= 0
    ):
        raise RuntimeError(
            "UNIT 3 INVALID MARKET TIMESTAMP"
        )

    age_ms = int(received_time_ms) - timestamp

    if age_ms < -future_tolerance_ms:
        raise RuntimeError(
            "UNIT 3 MARKET TIMESTAMP TOO FAR IN FUTURE"
        )

    if age_ms > max_age_ms:
        raise RuntimeError(
            "UNIT 3 STALE MARKET DATA"
        )

    return {
        "price": price,
        "exchange_time_ms": timestamp,
        "market_age_ms": age_ms
    }


# ============================================================
# UNIT 3.4 - SHARED LIVE MARK PRICE
# ============================================================

def weex_mark_price(market_symbol=None):

    symbol = (
        market_symbol or active_market_symbol()
    ).strip().upper()

    payload = weex_public_request(
        "/capi/v3/market/symbolPrice",
        {
            "symbol": symbol,
            "priceType": "MARK"
        }
    )

    return unit_3_validate_mark_payload(
        payload=payload,
        expected_symbol=symbol,
        received_time_ms=int(time.time() * 1000)
    )


# ============================================================
# UNIT 3.5 - MARKET SNAPSHOT
# ============================================================

def fresh_reconstruction_unit_3():

    symbol = active_market_symbol()

    result = weex_mark_price(symbol)

    snapshot = {
        "exchange": "WEEX",
        "api_version": "V3",
        "symbol": symbol,
        "price": result["price"],
        "price_type": "MARK",
        "exchange_time_ms":
            result["exchange_time_ms"],
        "source": "WEEX_V3_PUBLIC_MARK_PRICE",
        "read_only": True
    }

    log(
        "UNIT 3 MARKET SYMBOL = "
        + symbol
    )

    log(
        "UNIT 3 MARK PRICE = "
        + str(result["price"])
    )

    log(
        "UNIT 3 MARKET AGE MS = "
        + str(result["market_age_ms"])
    )

    log("UNIT 3 STATUS = READY")

    return snapshot


# ============================================================
# UNIT 3.6 - STARTUP EXECUTION
# ============================================================

FRESH_UNIT_3_OPTIMIZATION_READY = False

FRESH_RECONSTRUCTION_MARKET_SNAPSHOT = (
    fresh_reconstruction_unit_3()
)

FRESH_UNIT_3_OPTIMIZATION_READY = True


# ============================================================
# END COMPLETE LEAN UNIT 3
# UNIT 4 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE LEAN UNIT 4
# UNIVERSAL MARKET ANALYSIS
# EMA19 / EMA50 / EMA100 / EMA200 / DYNAMIC ATR14
# ADJUSTABLE BREAKOUT / STRUCTURE / SCALP
# DEMO AND LIVE CASH COMPATIBLE
# ZERO INDENTATION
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
        "preliminary_move_5m_percent": 0.03,
        "quality_threshold": 70.0,
        "minimum_fee_coverage_multiplier": 2.0,
    },
}


# ============================================================
# 4.1 SHARED NUMERICAL FUNCTIONS
# ============================================================

def unit_4_v5_number(value, name):

    if isinstance(value, bool):
        raise ValueError("UNIT 4 INVALID " + name)

    result = float(value)

    if not math.isfinite(result):
        raise ValueError("UNIT 4 NONFINITE " + name)

    return result


def unit_4_v5_positive(value, name, allow_zero=True):

    result = unit_4_v5_number(value, name)

    if result < 0 or (result == 0 and not allow_zero):
        raise ValueError("UNIT 4 INVALID RANGE " + name)

    return result


def unit_4_v5_integer(value, name, minimum, maximum):

    result = unit_4_v5_number(value, name)

    if not result.is_integer() or not minimum <= result <= maximum:
        raise ValueError("UNIT 4 INVALID INTEGER " + name)

    return int(result)


def unit_4_v5_ema(prices, period):

    if len(prices) < period:
        raise ValueError("UNIT 4 INSUFFICIENT EMA HISTORY")

    ema = sum(prices[:period]) / period
    alpha = 2.0 / (period + 1.0)

    for price in prices[period:]:
        ema += alpha * (price - ema)

    return ema


def unit_4_v5_same_direction(move, direction):

    return (
        (direction == "LONG" and move > 0)
        or
        (direction == "SHORT" and move < 0)
    )


def unit_4_direction(value):

    return (
        "LONG" if value > 0
        else "SHORT" if value < 0
        else "NONE"
    )


# ============================================================
# 4.2 UNIVERSAL CLOSED CANDLE ACQUISITION
# ============================================================

def unit_4_v5_normalize_candles(rows, market_time_ms):

    if not isinstance(rows, list):
        raise ValueError("UNIT 4 INVALID KLINE RESPONSE")

    candles = []

    for row in rows:

        if not isinstance(row, (list, tuple)) or len(row) < 7:
            raise ValueError("UNIT 4 INVALID KLINE ROW")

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
            raise ValueError("UNIT 4 INVALID OHLC")

        if (
            candle["volume"] < 0
            or candle["close_time_ms"] <= candle["open_time_ms"]
        ):
            raise ValueError("UNIT 4 INVALID CANDLE")

        candles.append(candle)

    candles.sort(key=lambda c: c["open_time_ms"])

    closed = [
        c for c in candles
        if c["close_time_ms"] <= market_time_ms
    ]

    if len(closed) < 200:
        raise ValueError("UNIT 4 INSUFFICIENT CLOSED CANDLES")

    for previous, current in zip(closed, closed[1:]):

        if current["open_time_ms"] - previous["open_time_ms"] != 60000:
            raise ValueError("UNIT 4 CANDLE GAP OR DUPLICATE")

    return candles, closed


def weex_mark_candles(symbol=None, limit=300):

    return weex_public_request(
        "/capi/v3/market/markPriceKlines",
        {
            "symbol": symbol or active_market_symbol(),
            "interval": "1m",
            "limit": limit,
        }
    )


# ============================================================
# 4.3 DYNAMIC ATR
# ============================================================

def unit_4_dynamic_atr(candles, period=14):

    if len(candles) < period + 1:
        raise ValueError("UNIT 4 INSUFFICIENT ATR HISTORY")

    ranges = [
        max(
            current["high"] - current["low"],
            abs(current["high"] - previous["close"]),
            abs(current["low"] - previous["close"])
        )
        for previous, current in zip(
            candles[-period - 1:-1],
            candles[-period:]
        )
    ]

    return sum(ranges) / period


# ============================================================
# 4.4 CENTRAL STRATEGY PARAMETER HANDOVER
# ============================================================

def unit_4_publish_tuning(config):

    q = config["qualification"]
    t = UNIT_4_V5_TUNING

    b = t["breakout"]
    s = t["structure"]
    p = t["scalp"]

    q["common"].update(t["common"])

    q["breakout"].update(b)
    q["breakout"].update({
        "support_resistance_lookback": b["lookback_candles"],
        "developing_proximity_atr": b["proximity_atr"],
        "confirmation_distance_atr": b["confirmation_atr"],
        "max_price_extension_atr": b["maximum_extension_atr"],
    })

    q["structure"].update(s)
    q["structure"].update({
        "max_price_extension_atr": s["maximum_extension_atr"],
    })

    q["scalp"].update(p)
    q["scalp"].update({
        "range20_atr_max": p["range_atr_max"],
        "momentum15_atr_multiplier_max": p["momentum_atr_max"],
    })


# ============================================================
# 4.5 COMPLETE MARKET ANALYSIS
# ============================================================

def fresh_reconstruction_unit_4():

    config = FRESH_RECONSTRUCTION_CONFIG
    market = FRESH_RECONSTRUCTION_MARKET_SNAPSHOT

    t = UNIT_4_V5_TUNING

    b = t["breakout"]
    s = t["structure"]
    p = t["scalp"]
    c = t["common"]

    symbol = active_market_symbol()

    if market["symbol"] != symbol:
        raise ValueError("UNIT 4 MARKET SYMBOL MISMATCH")

    market_time_ms = int(market["exchange_time_ms"])
    live_mark = float(market["price"])

    age_ms = int(time.time() * 1000) - market_time_ms

    if not -15000 <= age_ms <= c["market_age_seconds_max"] * 1000:
        raise ValueError("UNIT 4 STALE MARK PRICE")

    rows = weex_mark_candles(symbol)

    candles, closed = unit_4_v5_normalize_candles(
        rows,
        market_time_ms
    )

    latest = closed[-1]
    previous = closed[-2]

    candle_age = (
        market_time_ms - latest["close_time_ms"]
    ) / 1000.0

    if not 0 <= candle_age <= c["candle_age_seconds_max"]:
        raise ValueError("UNIT 4 STALE CLOSED CANDLE")

    prices = [item["close"] for item in closed]

    latest_close = latest["close"]
    previous_close = previous["close"]

    # --------------------------------------------------------
    # EMA19 / EMA50 / EMA100 / EMA200
    # --------------------------------------------------------

    ema19, ema50, ema100, ema200 = (
        unit_4_v5_ema(prices, period)
        for period in (19, 50, 100, 200)
    )

    separation = abs(ema19 - ema50) / ema50 * 100.0

    ema_structure = (
        "BULLISH" if ema19 > ema50 > ema200
        else "BEARISH" if ema19 < ema50 < ema200
        else "MIXED"
    )

    # --------------------------------------------------------
    # MOMENTUM
    # --------------------------------------------------------

    moves = {
        period: (
            latest_close - prices[-period - 1]
        ) / prices[-period - 1] * 100.0

        for period in (1, 5, 15, 30, 60, 120)
    }

    def momentum(period):

        period = unit_4_v5_integer(
            period, "MOMENTUM PERIOD", 1, 120
        )

        return (
            latest_close - prices[-period - 1]
        ) / prices[-period - 1] * 100.0

    # --------------------------------------------------------
    # DYNAMIC ATR14
    # --------------------------------------------------------

    atr14 = unit_4_dynamic_atr(closed)

    if atr14 <= 0:
        raise ValueError("UNIT 4 INVALID ATR14")

    atr_percent = atr14 / latest_close * 100.0

    # --------------------------------------------------------
    # THREE DIRECTIONAL VOTES
    # --------------------------------------------------------

    votes = (
        unit_4_direction(ema19 - ema50),
        unit_4_direction(moves[5] + moves[15]),
        unit_4_direction(latest_close - ema19),
    )

    long_votes = votes.count("LONG")
    short_votes = votes.count("SHORT")

    required = unit_4_v5_integer(
        c["direction_votes_required"],
        "DIRECTION VOTES",
        1, 3
    )

    direction = (
        "LONG"
        if long_votes >= required and long_votes > short_votes
        else "SHORT"
        if short_votes >= required and short_votes > long_votes
        else "NONE"
    )

    def votes_sufficient(side, minimum):

        minimum = unit_4_v5_integer(
            minimum, "STRATEGY VOTES", 1, 3
        )

        return votes.count(side) >= minimum

    def momentum_confirmed(settings, side):

        return (
            (
                not settings["require_fast_momentum"]
                or unit_4_v5_same_direction(
                    momentum(settings["fast_momentum_minutes"]),
                    side
                )
            )
            and
            (
                not settings["require_slow_momentum"]
                or unit_4_v5_same_direction(
                    momentum(settings["slow_momentum_minutes"]),
                    side
                )
            )
        )

    # --------------------------------------------------------
    # BREAKOUT SUPPORT AND RESISTANCE
    # --------------------------------------------------------

    breakout_lookback = unit_4_v5_integer(
        b["lookback_candles"], "BREAKOUT LOOKBACK", 2, 45
    )

    reference = closed[-breakout_lookback - 1:-1]

    support = min(item["low"] for item in reference)
    resistance = max(item["high"] for item in reference)

    proximity = b["proximity_atr"]
    confirmation = b["confirmation_atr"]

    breakout_max_extension = b["maximum_extension_atr"]

    def breakout_eligible(side):

        return bool(
            b["enabled"]
            and direction == side
            and votes_sufficient(
                side, b["direction_votes_required"]
            )
            and momentum_confirmed(b, side)
            and atr_percent >= b["minimum_atr_percent"]
        )

    breakout_long_distance = (
        latest_close - resistance
    ) / atr14

    breakout_short_distance = (
        support - latest_close
    ) / atr14

    def breakout_confirmed(side, distance):

        return bool(
            breakout_eligible(side)
            and confirmation < distance <= breakout_max_extension
        )

    def breakout_developing(side, distance):

        return bool(
            b["developing_candidate_enabled"]
            and breakout_eligible(side)
            and -proximity <= distance <= confirmation
        )

    breakout_confirmed_long = breakout_confirmed(
        "LONG", breakout_long_distance
    )

    breakout_confirmed_short = breakout_confirmed(
        "SHORT", breakout_short_distance
    )

    breakout_developing_long = breakout_developing(
        "LONG", breakout_long_distance
    )

    breakout_developing_short = breakout_developing(
        "SHORT", breakout_short_distance
    )

    # --------------------------------------------------------
    # STRUCTURE: EARLY OR STRICT
    # --------------------------------------------------------

    alignment = s["ema_alignment_mode"].upper()

    if alignment == "STRICT":

        structure_side = (
            "LONG" if ema19 > ema50 > ema200
            else "SHORT" if ema19 < ema50 < ema200
            else "NONE"
        )

    elif alignment == "EARLY":

        structure_side = unit_4_direction(ema19 - ema50)

    else:
        raise ValueError("UNIT 4 INVALID STRUCTURE ALIGNMENT")

    structure_pullback = s["pullback_tolerance_atr"]
    structure_max_extension = s["maximum_extension_atr"]

    def structure_eligible(side):

        signed_distance = (
            latest_close - ema19
            if side == "LONG"
            else ema19 - latest_close
        ) / atr14

        pullback_ok = (
            abs(signed_distance) <= structure_pullback
        )

        continuation_ok = (
            s["allow_continuation_entry"]
            and 0 <= signed_distance <= structure_max_extension
        )

        return bool(
            s["enabled"]
            and structure_side == side
            and direction == side
            and votes_sufficient(
                side, s["direction_votes_required"]
            )
            and momentum_confirmed(s, side)
            and separation >= s["minimum_ema_separation_percent"]
            and abs(signed_distance) <= structure_max_extension
            and (pullback_ok or continuation_ok)
        )

    structure_developing_long = structure_eligible("LONG")
    structure_developing_short = structure_eligible("SHORT")

    structure_fast_confirmed = unit_4_v5_same_direction(
        momentum(s["fast_momentum_minutes"]),
        structure_side
    )

    structure_slow_confirmed = unit_4_v5_same_direction(
        momentum(s["slow_momentum_minutes"]),
        structure_side
    )

    # --------------------------------------------------------
    # SCALP AND SIDEWAYS MARKET
    # --------------------------------------------------------

    scalp_lookback = unit_4_v5_integer(
        p["range_lookback_candles"], "SCALP LOOKBACK", 2, 45
    )

    scalp_history = closed[-scalp_lookback - 1:-1]

    scalp_high = max(item["high"] for item in scalp_history)
    scalp_low = min(item["low"] for item in scalp_history)

    emas = (ema19, ema50, ema100, ema200)

    ema_cluster = max(emas) - min(emas)

    compression_atr = ema_cluster / atr14

    scalp_range_atr = (
        scalp_high - scalp_low
    ) / atr14

    momentum15_atr = abs(
        latest_close - prices[-16]
    ) / atr14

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
        and compression_atr <= p["ema_compression_atr_max"]
        and scalp_range_atr <= p["range_atr_max"]
        and momentum15_atr <= p["momentum_atr_max"]
        and not higher_mode_developing
    )

    price_extension_atr = abs(
        latest_close - ema19
    ) / atr14

    price_overextended = (
        price_extension_atr > structure_max_extension
    )

    # --------------------------------------------------------
    # PUBLISH PARAMETERS TO UNITS 5 AND 6
    # --------------------------------------------------------

    unit_4_publish_tuning(config)

    # --------------------------------------------------------
    # COMPLETE DOWNSTREAM ANALYSIS SNAPSHOT
    # --------------------------------------------------------

    snapshot = {
        "exchange": "WEEX",
        "api_version": "V3",
        "symbol": symbol,
        "interval": "1m",
        "price_type": "MARK",

        "live_mark_price": live_mark,
        "previous_close": previous_close,
        "latest_close": latest_close,

        "latest_open_time_ms": latest["open_time_ms"],
        "latest_close_time_ms": latest["close_time_ms"],
        "exchange_time_ms": market_time_ms,

        "ema19": ema19,
        "ema50": ema50,
        "ema100": ema100,
        "ema200": ema200,

        "ema19_50_separation_pct": separation,
        "ema_structure": ema_structure,

        "short_term_move_pct": moves[1],

        "recent_closed_klines": [
            dict(item) for item in closed[-60:]
        ],

        "candle_count": len(candles),
        "closed_candle_count": len(closed),

        "newest_returned_candle_closed": (
            candles[-1]["close_time_ms"] <= market_time_ms
        ),

        "source": "WEEX_V3_PUBLIC_MARK_PRICE_KLINES",

        "atr14": atr14,
        "atr_percent": atr_percent,

        "support20": support,
        "resistance20": resistance,

        "range20_atr_ratio": (
            resistance - support
        ) / atr14,

        "near_resistance": (
            latest_close >= resistance - proximity * atr14
        ),

        "near_support": (
            latest_close <= support + proximity * atr14
        ),

        "breakout_confirmed_long": breakout_confirmed_long,
        "breakout_confirmed_short": breakout_confirmed_short,
        "breakout_developing_long": breakout_developing_long,
        "breakout_developing_short": breakout_developing_short,

        "structure_developing_long": structure_developing_long,
        "structure_developing_short": structure_developing_short,

        "structure_trend_direction": structure_side,
        "structure_ema_alignment_mode": alignment,

        "structure_momentum_fast_confirmed": structure_fast_confirmed,
        "structure_momentum_slow_confirmed": structure_slow_confirmed,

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

        "price_extension_cluster": price_extension_atr,
        "price_overextended": price_overextended,

        "strategy_evidence_version": "U4_HYBRID_V2",

        "qualification_tuning_revision":
            "UNIT4_V5_FULLY_INTEGRATED",

        "qualification_settings": {
            "breakout_lookback": breakout_lookback,
            "breakout_proximity_atr": proximity,
            "breakout_confirmation_atr": confirmation,

            "structure_pullback_atr": structure_pullback,
            "structure_max_extension_atr": structure_max_extension,
            "structure_ema_alignment_mode": alignment,

            "scalp_compression_atr": p["ema_compression_atr_max"],
            "scalp_range_atr": p["range_atr_max"],
            "scalp_momentum_atr": p["momentum_atr_max"],
        },

        "read_only": True,
        "trade_authorized": False,
        "order_payload_created": False,
    }

    snapshot.update({
        "move_" + str(period) + "m_pct": value
        for period, value in moves.items()
    })

    # --------------------------------------------------------
    # CONCISE MARKET ANALYSIS REPORT
    # --------------------------------------------------------

    report = {
        "MARKET SYMBOL": symbol,
        "LIVE MARK PRICE": live_mark,
        "CLOSED CANDLES": len(closed),
        "CANDLE AGE SECONDS": candle_age,

        "EMA19": ema19,
        "EMA50": ema50,
        "EMA100": ema100,
        "EMA200": ema200,

        "EMA STRUCTURE": ema_structure,
        "EMA SEPARATION PERCENT": separation,

        "DYNAMIC ATR14": atr14,
        "ATR PERCENT": atr_percent,

        "MOMENTUM 1M": moves[1],
        "MOMENTUM 5M": moves[5],
        "MOMENTUM 15M": moves[15],

        "SUPPORT": support,
        "RESISTANCE": resistance,

        "LONG VOTES": long_votes,
        "SHORT VOTES": short_votes,
        "DIRECTION": direction,

        "BREAKOUT CONFIRMED LONG": breakout_confirmed_long,
        "BREAKOUT CONFIRMED SHORT": breakout_confirmed_short,

        "BREAKOUT DEVELOPING LONG": breakout_developing_long,
        "BREAKOUT DEVELOPING SHORT": breakout_developing_short,

        "STRUCTURE ALIGNMENT": alignment,
        "STRUCTURE DEVELOPING LONG": structure_developing_long,
        "STRUCTURE DEVELOPING SHORT": structure_developing_short,

        "SCALP EMA COMPRESSION ATR": compression_atr,
        "SCALP RANGE ATR": scalp_range_atr,
        "SCALP MOMENTUM ATR": momentum15_atr,

        "SIDEWAYS CANDIDATE": sideways_candidate,
        "PRICE OVEREXTENDED": price_overextended,

        "STATUS": "READY",
    }

    for key, value in report.items():
        log("UNIT 4 " + key + " = " + str(value))

    return snapshot


# ============================================================
# 4.6 SINGLE STARTUP EXECUTION
# ============================================================

FRESH_UNIT_4_OPTIMIZATION_READY = False

FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT = (
    fresh_reconstruction_unit_4()
)

FRESH_UNIT_4_OPTIMIZATION_READY = True


# ============================================================
# END COMPLETE LEAN UNIT 4
# UNIT 5 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE LEAN UNIT 5
# EXCLUSIVE MARKET REGIME CLASSIFICATION
# BREAKOUT / STRUCTURE / SCALP
# INDEPENDENT CLASSIFICATION STATE
# DEMO AND LIVE CASH COMPATIBLE
# ZERO INDENTATION
# ============================================================


# ============================================================
# 5.1 NUMERICAL AND DIRECTIONAL HELPERS
# ============================================================

def unit_5_v8_number(value, name):

    if isinstance(value, bool):
        raise ValueError("UNIT 5 INVALID " + name)

    result = float(value)

    if not math.isfinite(result):
        raise ValueError("UNIT 5 NONFINITE " + name)

    return result


def unit_5_v8_direction(value):

    return (
        "LONG" if value > 0
        else "SHORT" if value < 0
        else "NONE"
    )


def unit_5_v8_side_matches(value, side):

    return (
        (side == "LONG" and value > 0)
        or
        (side == "SHORT" and value < 0)
    )


def unit_5_v8_settings(config, group):

    return dict(config["qualification"][group])


# ============================================================
# 5.2 INDEPENDENT MARKET CLASSIFICATION
# ============================================================

def fresh_reconstruction_unit_5(
    unit_2_config,
    unit_4_snapshot
):

    analysis = dict(unit_4_snapshot)

    common = unit_5_v8_settings(
        unit_2_config, "common"
    )

    b = unit_5_v8_settings(
        unit_2_config, "breakout"
    )

    s = unit_5_v8_settings(
        unit_2_config, "structure"
    )

    p = unit_5_v8_settings(
        unit_2_config, "scalp"
    )

    def n(key):

        return unit_5_v8_number(
            analysis[key], key
        )

    def flag(key):

        value = analysis[key]

        if type(value) is not bool:
            raise ValueError(
                "UNIT 5 INVALID FLAG " + key
            )

        return value

    def setting_number(section, key, default):

        return unit_5_v8_number(
            section.get(key, default), key
        )

    def setting_bool(section, key, default):

        value = section.get(key, default)

        if type(value) is not bool:
            raise ValueError(
                "UNIT 5 INVALID SETTING " + key
            )

        return value

    # --------------------------------------------------------
    # MARKET INPUTS
    # --------------------------------------------------------

    symbol = analysis["symbol"]

    live_price = n("live_mark_price")
    previous_close = n("previous_close")
    latest_close = n("latest_close")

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
            "UNIT 5 INVALID MARKET INDICATORS"
        )

    candle_age = (
        n("exchange_time_ms")
        - n("latest_close_time_ms")
    ) / 1000.0

    max_age = setting_number(
        common,
        "candle_age_seconds_max",
        120.0
    )

    market_age = (
        time.time() * 1000
        - n("exchange_time_ms")
    ) / 1000.0

    market_max_age = setting_number(
        common,
        "market_age_seconds_max",
        120.0
    )

    if not (
        0 <= candle_age <= max_age
        and -15 <= market_age <= market_max_age
    ):

        raise ValueError(
            "UNIT 5 STALE MARKET EVIDENCE"
        )

    periods = (1, 5, 15, 30, 60, 120)

    moves = {
        period: n("move_%dm_pct" % period)
        for period in periods
    }

    directions = {
        period: unit_5_v8_direction(moves[period])
        for period in periods
    }

    short_move = n("short_term_move_pct")

    ema_structure = analysis["ema_structure"]

    ema_direction = (
        "LONG" if ema19 > ema50 > ema200
        else "SHORT" if ema19 < ema50 < ema200
        else "NONE"
    )

    direction_evidence = analysis[
        "direction_evidence"
    ]

    long_votes = n("direction_long_votes")
    short_votes = n("direction_short_votes")

    if (
        long_votes < 0
        or short_votes < 0
        or long_votes + short_votes > 3
        or not long_votes.is_integer()
        or not short_votes.is_integer()
    ):

        raise ValueError(
            "UNIT 5 INVALID DIRECTION VOTES"
        )

    def vote_count(side):

        return (
            long_votes if side == "LONG"
            else short_votes if side == "SHORT"
            else 0
        )

    def votes_pass(side, section):

        required = setting_number(
            section,
            "direction_votes_required",
            common.get(
                "direction_votes_required", 2
            )
        )

        if (
            required != int(required)
            or not 1 <= required <= 3
        ):

            raise ValueError(
                "UNIT 5 INVALID VOTE THRESHOLD"
            )

        return (
            side in ("LONG", "SHORT")
            and vote_count(side) >= required
        )

    def momentum_pass(side, section):

        if side not in ("LONG", "SHORT"):
            return False

        fast = setting_number(
            section, "fast_momentum_minutes", 5
        )

        slow = setting_number(
            section, "slow_momentum_minutes", 15
        )

        if fast not in moves or slow not in moves:

            raise ValueError(
                "UNIT 5 UNSUPPORTED MOMENTUM WINDOW"
            )

        return (
            (
                not setting_bool(
                    section,
                    "require_fast_momentum",
                    True
                )
                or unit_5_v8_side_matches(
                    moves[fast], side
                )
            )
            and
            (
                not setting_bool(
                    section,
                    "require_slow_momentum",
                    True
                )
                or unit_5_v8_side_matches(
                    moves[slow], side
                )
            )
        )

    def evidence_side(long_key, short_key):

        long_signal = flag(long_key)
        short_signal = flag(short_key)

        if long_signal and short_signal:

            raise ValueError(
                "UNIT 5 CONFLICTING DIRECTION EVIDENCE"
            )

        return (
            "LONG" if long_signal
            else "SHORT" if short_signal
            else "NONE"
        )

    # --------------------------------------------------------
    # UNIT 4 STRATEGY EVIDENCE
    # --------------------------------------------------------

    breakout_side = evidence_side(
        "breakout_confirmed_long",
        "breakout_confirmed_short"
    )

    developing_breakout_direction = evidence_side(
        "breakout_developing_long",
        "breakout_developing_short"
    )

    developing_structure_direction = evidence_side(
        "structure_developing_long",
        "structure_developing_short"
    )

    structure_trend = analysis[
        "structure_trend_direction"
    ]

    structure_ema_mode = analysis[
        "structure_ema_alignment_mode"
    ]

    sideways_evidence = flag(
        "sideways_candidate"
    )

    overextended = flag(
        "price_overextended"
    )

    # --------------------------------------------------------
    # ORIGINAL DIRECTIONAL DIAGNOSTICS
    # --------------------------------------------------------

    scalp_direction = (
        "LONG"
        if ema19 > ema50 and moves[5] > 0
        else "SHORT"
        if ema19 < ema50 and moves[5] < 0
        else "NONE"
    )

    scalp_move = abs(moves[5])

    scalp_1m_support = (
        scalp_direction != "NONE"
        and directions[1] == scalp_direction
    )

    structure_direction = (
        ema_direction
        if ema_direction != "NONE"
        and directions[15] == ema_direction
        else "NONE"
    )

    structure_move = abs(moves[15])

    breakout_primary = directions[30]

    breakout_fast_support = (
        breakout_primary != "NONE"
        and breakout_primary in (
            directions[5], directions[15]
        )
    )

    breakout_direction = "NONE"

    if breakout_fast_support:

        if (
            breakout_primary == "LONG"
            and ema19 > ema50
            and latest_close > ema19
            and latest_close > ema200
        ):

            breakout_direction = "LONG"

        elif (
            breakout_primary == "SHORT"
            and ema19 < ema50
            and latest_close < ema19
            and latest_close < ema200
        ):

            breakout_direction = "SHORT"

    breakout_move = abs(moves[30])

    # ========================================================
    # 5.3 BREAKOUT CLASSIFICATION
    # ========================================================

    breakout_enabled = setting_bool(
        b, "enabled", True
    )

    breakout_votes_ok = votes_pass(
        breakout_side, b
    )

    breakout_momentum_ok = momentum_pass(
        breakout_side, b
    )

    breakout_qualified = bool(
        breakout_enabled
        and breakout_side != "NONE"
        and breakout_side == direction_evidence
        and breakout_votes_ok
        and breakout_momentum_ok
    )

    # STRUCTURE overextension is not applied
    # to confirmed BREAKOUT evidence.

    breakout_developing = bool(
        developing_breakout_direction != "NONE"
    )

    # ========================================================
    # 5.4 STRUCTURE CLASSIFICATION
    # ========================================================

    structure_enabled = setting_bool(
        s, "enabled", True
    )

    structure_side = structure_trend

    structure_votes_ok = votes_pass(
        structure_side, s
    )

    structure_momentum_ok = momentum_pass(
        structure_side, s
    )

    extension_atr = (
        abs(latest_close - ema19) / atr14
    )

    max_structure_extension = setting_number(
        s, "max_price_extension_atr", 2.0
    )

    structure_extension_ok = (
        extension_atr <= max_structure_extension
    )

    structure_qualified = bool(
        structure_enabled
        and structure_side != "NONE"
        and direction_evidence == structure_side
        and developing_structure_direction == structure_side
        and structure_votes_ok
        and structure_momentum_ok
        and structure_extension_ok
        and not overextended
    )

    structure_developing = bool(
        developing_structure_direction != "NONE"
    )

    # ========================================================
    # 5.5 SCALP PRELIMINARY CLASSIFICATION
    # ========================================================

    scalp_enabled = setting_bool(
        p, "enabled", True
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

    if min(scalp_ema_min, scalp_move_min) < 0:

        raise ValueError(
            "UNIT 5 INVALID SCALP THRESHOLD"
        )

    original_scalp_signal = bool(
        scalp_direction != "NONE"
        and separation >= scalp_ema_min
        and scalp_move >= scalp_move_min
    )

    price_first_scalp_signal = bool(
        directions[5] != "NONE"
        and scalp_move >= scalp_move_min
        and directions[1] == directions[5]
    )

    scalp_direction_candidate = scalp_direction

    if (
        scalp_direction_candidate == "NONE"
        and price_first_scalp_signal
    ):

        scalp_direction_candidate = directions[5]

    scalp_preliminary = bool(
        scalp_enabled
        and (
            original_scalp_signal
            or price_first_scalp_signal
        )
        and scalp_direction_candidate != "NONE"
    )

    scalp_require_sideways = setting_bool(
        p, "require_sideways_market", True
    )

    scalp_sideways_ok = (
        sideways_evidence
        or not scalp_require_sideways
    )

    scalp_quality_minimum = setting_number(
        p, "quality_threshold", 70.0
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

    fee_sides = (
        int(p.get("include_entry_fee") is True)
        + int(p.get("include_exit_fee") is True)
    )

    round_trip_fee = (
        setting_number(
            p, "estimated_taker_fee_percent", 0.08
        ) * fee_sides
        + setting_number(
            p, "estimated_slippage_percent", 0.0
        )
    )

    # ========================================================
    # 5.6 EXCLUSIVE REGIME ARBITRATION
    # ========================================================

    higher_mode_developing = bool(
        breakout_developing
        or structure_developing
    )

    qualified = False

    active_mode = "NONE"
    direction = "NONE"

    candidate_mode = "NONE"
    candidate_stage = "NONE"

    breakout_ready = False
    structure_ready = False
    scalp_ready = False

    reason = "NO_ACCEPTABLE_CANDIDATE"

    # PRIORITY 1: CONFIRMED BREAKOUT

    if breakout_qualified:

        qualified = True

        active_mode = "BREAKOUT"
        direction = breakout_side

        candidate_mode = "BREAKOUT"
        candidate_stage = "QUALIFIED"

        breakout_ready = True

        reason = "HYBRID_BREAKOUT_CONFIRMED"

    # PRIORITY 2: QUALIFIED STRUCTURE

    elif structure_qualified:

        qualified = True

        active_mode = "STRUCTURE"
        direction = structure_side

        candidate_mode = "STRUCTURE"
        candidate_stage = "QUALIFIED"

        structure_ready = True

        reason = "HYBRID_STRUCTURE_QUALIFIED"

    # PROTECT DEVELOPING BREAKOUT

    elif breakout_developing:

        candidate_mode = "BREAKOUT"
        candidate_stage = "DEVELOPING"

        reason = "BREAKOUT_DEVELOPING_PROTECTED"

    # PROTECT DEVELOPING STRUCTURE

    elif structure_developing:

        candidate_mode = "STRUCTURE"
        candidate_stage = "DEVELOPING"

        reason = "STRUCTURE_DEVELOPING_PROTECTED"

    # PRIORITY 3: SCALP

    elif scalp_preliminary and scalp_sideways_ok:

        candidate_mode = "SCALP"
        candidate_stage = "PENDING_UNIT_6"

        scalp_ready = True

        reason = "SCALP_PENDING_UNIT_6_QUALITY"

    elif scalp_preliminary:

        candidate_stage = "REJECTED"

        reason = "SCALP_NOT_SIDEWAYS_MARKET"

    # ========================================================
    # 5.7 CLASSIFICATION DIAGNOSTICS
    # ========================================================

    breakout_rejection_reason = "NOT_CONFIRMED"

    if breakout_qualified:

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
                "ADMISSION_FAILED_OTHER"
            )

    elif breakout_developing:

        breakout_rejection_reason = "DEVELOPING"

    structure_rejection_reason = (
        "NONE" if structure_qualified
        else "DEVELOPING" if structure_developing
        else "NOT_QUALIFIED"
    )

    scalp_rejection_reason = (
        "PRELIMINARY_FAILED"
        if not scalp_preliminary
        else "NOT_SIDEWAYS_MARKET"
        if not scalp_sideways_ok
        else "PENDING_UNIT_6"
    )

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
    # 5.8 ORIGINAL 42-FIELD HANDOVER
    # ========================================================

    candidate = {

        "symbol": symbol,

        "qualified": qualified,
        "active_mode": active_mode,
        "direction": direction,
        "qualification_reason": reason,

        "live_mark_price": live_price,

        "ema19": ema19,
        "ema50": ema50,
        "ema200": ema200,

        "ema19_50_separation_pct": separation,

        "ema_structure": ema_structure,
        "ema_direction": ema_direction,

        "momentum_direction": directions[1],

        "direction_agreement": (
            structure_direction != "NONE"
        ),

        "short_term_move_pct": short_move,

        "absolute_short_term_move_pct":
            abs(short_move),

        "previous_close": previous_close,
        "latest_close": latest_close,

        "price_above_ema19": live_price > ema19,
        "price_above_ema50": live_price > ema50,
        "price_above_ema200": live_price > ema200,

        "latest_close_above_previous": (
            latest_close > previous_close
        ),

        "scalp_direction": scalp_direction,
        "scalp_move_pct": scalp_move,
        "scalp_1m_support": scalp_1m_support,

        "structure_direction": structure_direction,
        "structure_move_pct": structure_move,

        "breakout_direction": breakout_direction,
        "breakout_move_pct": breakout_move,

        "breakout_fast_support":
            breakout_fast_support,
    }

    candidate.update({

        "move_%dm_pct" % period: moves[period]

        for period in periods
    })

    candidate.update({

        "momentum_%dm_direction" % period:
            directions[period]

        for period in periods
    })

    # ========================================================
    # 5.9 EXTENDED UNIT 6 HANDOVER
    # ========================================================

    candidate.update({

        "candidate_mode": candidate_mode,
        "candidate_stage": candidate_stage,

        "higher_mode_developing":
            higher_mode_developing,

        "breakout_candidate": bool(
            breakout_qualified
            or breakout_developing
        ),

        "structure_candidate": bool(
            structure_qualified
            or structure_developing
        ),

        "breakout_ready": breakout_ready,
        "structure_ready": structure_ready,
        "scalp_ready": scalp_ready,

        "sideways_context": sideways_evidence,

        "direction_evidence":
            direction_evidence,

        "scalp_quality_minimum":
            scalp_quality_minimum,

        "scalp_price_weight_percent":
            setting_number(
                p,
                "price_action_weight_percent",
                50
            ),

        "estimated_round_trip_fee_pct":
            round_trip_fee,

        "scalp_minimum_fee_coverage":
            fee_multiplier,

        "candle_data_fresh": True,

        "read_only": True,

        "trade_authorized": False,
        "order_payload_created": False,

        "strategy_evidence_version":
            "U5_HYBRID_ADJUSTABLE_V3",

        "unit_4_evidence_version":
            "U4_HYBRID_V2",

        "classification_revision": "V3.1",

        "candidate_protected": (
            candidate_stage == "DEVELOPING"
        ),

        "candidate_age_seconds": candle_age,

        "classification_source":
            "UNIT5_V8_ADJUSTABLE",

        "original_unit5_qualified": (
            breakout_qualified
            or structure_qualified
            or scalp_preliminary
        ),

        "original_unit5_mode": (
            "BREAKOUT" if breakout_qualified
            else "STRUCTURE" if structure_qualified
            else "SCALP" if scalp_preliminary
            else "NONE"
        ),

        "original_unit5_direction": (
            breakout_side if breakout_qualified
            else structure_side if structure_qualified
            else scalp_direction_candidate
            if scalp_preliminary
            else "NONE"
        ),

        "original_unit5_reason":
            "INTEGRATED_V8_CLASSIFIER",

        "original_hybrid_conflict": False,

        "optimization_version": "UNIT5_V8",

        "hybrid_structure_qualified":
            structure_qualified,

        "hybrid_breakout_qualified":
            breakout_qualified,

        "structure_direction_votes":
            vote_count(structure_side),

        "structure_extension_atr":
            extension_atr,

        "structure_extension_pass":
            structure_extension_ok,

        "structure_momentum_agreement":
            structure_momentum_ok,

        "breakout_confirmation_votes":
            vote_count(breakout_side),

        "developing_breakout_direction":
            developing_breakout_direction,

        "developing_structure_direction":
            developing_structure_direction,

        "scalp_preliminary":
            scalp_preliminary,

        "qualification_tuning_revision":
            "UNIT5_V8_FULLY_ADJUSTABLE",

        "structure_ema_alignment_mode":
            structure_ema_mode,

        "structure_trend_direction":
            structure_trend,

        "structure_votes_pass":
            structure_votes_ok,

        "structure_momentum_pass":
            structure_momentum_ok,

        "breakout_votes_pass":
            breakout_votes_ok,

        "breakout_momentum_pass":
            breakout_momentum_ok,

        "scalp_preliminary_ema_min_pct":
            scalp_ema_min,

        "scalp_preliminary_move_min_pct":
            scalp_move_min,

        "scalp_sideways_required":
            scalp_require_sideways,

        "scalp_sideways_pass":
            scalp_sideways_ok,

        "scalp_direction_candidate":
            scalp_direction_candidate,

        "scalp_quality_pending_unit6":
            scalp_ready,
    })

    # ========================================================
    # 5.10 CONCISE CLASSIFICATION REPORT
    # ========================================================

    report = {

        "MARKET SYMBOL": symbol,

        "BREAKOUT CONFIRMED":
            breakout_side != "NONE",

        "BREAKOUT VOTES PASS":
            breakout_votes_ok,

        "BREAKOUT MOMENTUM PASS":
            breakout_momentum_ok,

        "BREAKOUT ADMISSION":
            breakout_qualified,

        "BREAKOUT DEVELOPING":
            breakout_developing,

        "BREAKOUT REJECTION":
            breakout_rejection_reason,

        "STRUCTURE EMA MODE":
            structure_ema_mode,

        "STRUCTURE TREND":
            structure_trend,

        "STRUCTURE VOTES PASS":
            structure_votes_ok,

        "STRUCTURE MOMENTUM PASS":
            structure_momentum_ok,

        "STRUCTURE EXTENSION ATR":
            extension_atr,

        "STRUCTURE ADMISSION":
            structure_qualified,

        "STRUCTURE DEVELOPING":
            structure_developing,

        "STRUCTURE REJECTION":
            structure_rejection_reason,

        "SCALP PRELIMINARY":
            scalp_preliminary,

        "SCALP DIRECTION":
            scalp_direction_candidate,

        "SCALP SIDEWAYS PASS":
            scalp_sideways_ok,

        "SCALP REJECTION":
            scalp_rejection_reason,

        "SCALP QUALITY MINIMUM":
            scalp_quality_minimum,

        "ESTIMATED ROUND TRIP FEE PERCENT":
            round_trip_fee,

        "HIGHER MODE DEVELOPING":
            higher_mode_developing,

        "CANDIDATE MODE":
            candidate_mode,

        "CANDIDATE STAGE":
            candidate_stage,

        "ACTIVE MODE":
            active_mode,

        "DIRECTION":
            direction,

        "QUALIFIED":
            qualified,

        "REASON":
            reason,

        "STATUS":
            "READY",
    }

    for key, value in report.items():

        log(
            "UNIT 5 "
            + key
            + " = "
            + str(value)
        )

    return candidate


# ============================================================
# 5.11 STARTUP CLASSIFICATION
# ============================================================

FRESH_UNIT_5_VALIDATION_READY = False

FRESH_UNIT_5_OPTIMIZATION_READY = False

FRESH_RECONSTRUCTION_SIGNAL_CANDIDATE = None

try:

    FRESH_RECONSTRUCTION_SIGNAL_CANDIDATE = (
        fresh_reconstruction_unit_5(
            FRESH_RECONSTRUCTION_CONFIG,
            FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT
        )
    )

    FRESH_UNIT_5_OPTIMIZATION_READY = True

    log("UNIT 5 INITIALIZATION = PASS")

except Exception as exc:

    log(
        "UNIT 5 INITIALIZATION ERROR = "
        + str(exc)
    )

    log("UNIT 5 STATUS = UNAVAILABLE")


# ============================================================
# END COMPLETE LEAN UNIT 5
# UNIT 6 FOLLOWS
# ZERO INDENTATION
# ============================================================
