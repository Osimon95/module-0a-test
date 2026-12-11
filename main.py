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

def fresh_reconstruction_unit_4(
    config=None,
    market=None
):

    if config is None:
        config = FRESH_RECONSTRUCTION_CONFIG

    if market is None:
        market = fresh_reconstruction_unit_3()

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


# ============================================================
# WEEX BOT - COMPLETE LEAN UNIT 6
# FINAL ADJUSTABLE SIGNAL QUALIFICATION
# INDEPENDENT SCALP QUALITY AND FEE COVERAGE
# BREAKOUT / STRUCTURE / SCALP
# DEMO AND LIVE CASH COMPATIBLE
# ZERO INDENTATION
# ============================================================


# ============================================================
# 6.1 NUMERICAL HELPERS
# ============================================================

def unit_6_v9_number(value, label):

    if isinstance(value, bool):
        raise ValueError("UNIT 6 INVALID " + label)

    result = float(value)

    if not math.isfinite(result):
        raise ValueError("UNIT 6 NONFINITE " + label)

    return result


def unit_6_v9_bool(value, label):

    if type(value) is not bool:
        raise ValueError("UNIT 6 INVALID " + label)

    return value


def unit_6_v9_clamp(value, minimum, maximum):

    return max(minimum, min(maximum, value))


def unit_6_v9_side(value):

    return (
        "LONG" if value > 0
        else "SHORT" if value < 0
        else "NONE"
    )


# ============================================================
# 6.2 FINAL SIGNAL QUALIFICATION
# ============================================================

def fresh_reconstruction_unit_6(
    unit_2_config,
    unit_4_analysis,
    unit_5_candidate
):

    if not all(
        isinstance(item, dict)
        for item in (
            unit_2_config,
            unit_4_analysis,
            unit_5_candidate
        )
    ):
        raise ValueError(
            "UNIT 6 INPUT UNAVAILABLE"
        )

    analysis = dict(unit_4_analysis)
    candidate = dict(unit_5_candidate)

    strategy = dict(
        unit_2_config["strategy"]
    )

    qualification = unit_2_config["qualification"]

    common = dict(qualification["common"])
    scalp = dict(qualification["scalp"])

    symbol = unit_2_config["exchange"]["market_symbol"]

    if (
        analysis.get("symbol") != symbol
        or candidate.get("symbol") != symbol
    ):
        raise ValueError(
            "UNIT 6 SYMBOL MISMATCH"
        )

    def a(key):

        return unit_6_v9_number(
            analysis[key], key
        )

    def c(key):

        return unit_6_v9_number(
            candidate[key], key
        )

    def setting(key, default):

        return unit_6_v9_number(
            scalp.get(key, default), key
        )

    def flag(key):

        return unit_6_v9_bool(
            candidate.get(key, False), key
        )

    # --------------------------------------------------------
    # MARKET INPUTS
    # --------------------------------------------------------

    price = a("latest_close")
    live_price = a("live_mark_price")

    ema19 = a("ema19")
    ema50 = a("ema50")
    ema100 = a("ema100")
    ema200 = a("ema200")

    atr = a("atr14")

    if min(
        price,
        live_price,
        ema19,
        ema50,
        ema100,
        ema200,
        atr
    ) <= 0:

        raise ValueError(
            "UNIT 6 INVALID MARKET INDICATORS"
        )

    move_1m = a("move_1m_pct")
    move_5m = a("move_5m_pct")
    move_15m = a("move_15m_pct")

    atr_pct = atr / price * 100.0

    # --------------------------------------------------------
    # MARKET FRESHNESS AND SIGNAL EXPIRY
    # --------------------------------------------------------

    candle_age = c("candidate_age_seconds")

    market_age = (
        time.time() * 1000
        - a("exchange_time_ms")
    ) / 1000.0

    max_candle_age = unit_6_v9_number(
        common.get(
            "candle_age_seconds_max", 120
        ),
        "MAX CANDLE AGE"
    )

    max_market_age = unit_6_v9_number(
        common.get(
            "market_age_seconds_max", 120
        ),
        "MAX MARKET AGE"
    )

    signal_expiry = unit_6_v9_number(
        strategy.get(
            "signal_expiry_seconds", 120
        ),
        "SIGNAL EXPIRY"
    )

    if min(
        max_candle_age,
        max_market_age,
        signal_expiry
    ) <= 0:

        raise ValueError(
            "UNIT 6 INVALID FRESHNESS SETTINGS"
        )

    fresh = bool(
        candidate.get("candle_data_fresh") is True
        and 0 <= candle_age <= max_candle_age
        and -15 <= market_age <= max_market_age
        and market_age <= signal_expiry
    )

    # --------------------------------------------------------
    # EXCLUSIVE STRATEGY EVIDENCE
    # --------------------------------------------------------

    higher_developing = flag(
        "higher_mode_developing"
    )

    breakout_ready = flag("breakout_ready")
    structure_ready = flag("structure_ready")
    scalp_ready = flag("scalp_ready")

    conflicting_modes = (
        sum((
            breakout_ready,
            structure_ready,
            scalp_ready
        )) > 1
    )

    mode = str(
        candidate.get("candidate_mode", "NONE")
    ).upper()

    stage = str(
        candidate.get("candidate_stage", "NONE")
    ).upper()

    incoming_direction = str(
        candidate.get("direction", "NONE")
    ).upper()

    qualified = (
        candidate.get("qualified") is True
    )

    # ========================================================
    # 6.3 ADJUSTABLE FEE COVERAGE
    # ========================================================

    fee_coverage_enabled = unit_6_v9_bool(
        strategy.get(
            "signal_fee_coverage_enabled", True
        ),
        "FEE COVERAGE ENABLED"
    )

    estimated_fee = c(
        "estimated_round_trip_fee_pct"
    )

    fee_multiplier = setting(
        "minimum_fee_coverage_multiplier", 2
    )

    scalp_minimum = setting(
        "quality_threshold", 70
    )

    if (
        estimated_fee < 0
        or fee_multiplier < 1
        or not 0 <= scalp_minimum <= 100
    ):

        raise ValueError(
            "UNIT 6 INVALID QUALITY OR FEE SETTINGS"
        )

    fee_estimate_verified = bool(
        scalp.get("include_entry_fee") is True
        and scalp.get("include_exit_fee") is True
        and setting(
            "estimated_taker_fee_percent", 0
        ) > 0
        and estimated_fee > 0
    )

    required_move_pct = (
        estimated_fee * fee_multiplier
    )

    # ========================================================
    # 6.4 SCALP SIDEWAYS POLICY
    # ========================================================

    sideways = unit_6_v9_bool(
        analysis["sideways_candidate"],
        "SIDEWAYS EVIDENCE"
    )

    sideways_required = unit_6_v9_bool(
        scalp.get(
            "require_sideways_market", True
        ),
        "SIDEWAYS REQUIRED"
    )

    sideways_pass = (
        sideways or not sideways_required
    )

    # ========================================================
    # 6.5 SCALP DIRECTIONAL PERSISTENCE
    # ========================================================

    scalp_side = str(
        candidate.get(
            "scalp_direction_candidate", "NONE"
        )
    ).upper()

    if scalp_side not in (
        "LONG", "SHORT", "NONE"
    ):

        raise ValueError(
            "UNIT 6 INVALID SCALP DIRECTION"
        )

    direction_1m = unit_6_v9_side(move_1m)
    direction_5m = unit_6_v9_side(move_5m)
    direction_15m = unit_6_v9_side(move_15m)

    persistence_directions = (
        direction_1m,
        direction_5m,
        direction_15m,
    )

    persistence_window = 3
    persistence_required = 2

    persistence_confirmations = (
        sum(
            side == scalp_side
            for side in persistence_directions
        )
        if scalp_side != "NONE"
        else 0
    )

    persistence_pass = (
        persistence_confirmations
        >= persistence_required
    )

    fifteen_minute_support_pass = (
        direction_15m == scalp_side
    )

    momentum_conflict = bool(
        scalp_side != "NONE"
        and direction_5m not in (
            scalp_side, "NONE"
        )
    )

    # ========================================================
    # 6.6 EMA COMPRESSION AND PRICE EXTENSION
    # ========================================================

    compression_limit = setting(
        "ema_compression_atr_max", 0.70
    )

    compression_atr = a(
        "ema_compression_atr"
    )

    ema_compressed = (
        compression_atr <= compression_limit
    )

    extension_atr = (
        abs(price - ema19) / atr
    )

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

    late_impulse = (
        extreme_extension and extreme_spike
    )

    # ========================================================
    # 6.7 SCALP QUALITY SCORING
    #
    # PRICE ACTION              30 POINTS
    # DIRECTION PERSISTENCE     20 POINTS
    # EMA LOCATION              15 POINTS
    # EMA QUALITY               15 POINTS
    # VOLATILITY / EXHAUSTION   20 POINTS
    # TOTAL                    100 POINTS
    # ========================================================

    price_action_score = 0.0
    persistence_score = 0.0
    location_score = 0.0
    ema_score = 0.0
    volatility_score = 0.0

    if scalp_side != "NONE":

        price_action_score = (
            15 * int(direction_5m == scalp_side)
            + 10 * int(direction_1m == scalp_side)
            + 5 * int(
                abs(move_5m) >= setting(
                    "preliminary_move_5m_percent",
                    0.015
                )
            )
        )

        persistence_score = (
            20.0
            * persistence_confirmations
            / persistence_window
        )

        location_pass = (
            price >= ema19
            if scalp_side == "LONG"
            else price <= ema19
        )

        ema100_location_pass = (
            price >= ema100
            if scalp_side == "LONG"
            else price <= ema100
        )

        location_score = (
            10 * int(location_pass)
            + 5 * int(ema100_location_pass)
        )

        ema_alignment_pass = (
            ema19 >= ema50
            if scalp_side == "LONG"
            else ema19 <= ema50
        )

        ema_score = (
            10 * int(ema_compressed)
            + 5 * int(ema_alignment_pass)
        )

        volatility_score = (
            10 * int(not extreme_extension)
            + 5 * int(not extreme_spike)
            + 5 * int(not late_impulse)
        )

    quality_score = round(
        unit_6_v9_clamp(
            price_action_score
            + persistence_score
            + location_score
            + ema_score
            + volatility_score,
            0,
            100
        ),
        2
    )

    quality_pass = (
        quality_score >= scalp_minimum
    )

    # ========================================================
    # 6.8 STRATEGY-SPECIFIC FEE COVERAGE
    # ========================================================

    projected_move_pct = 0.0

    fee_coverage_method = "NOT_APPLICABLE"

    # --------------------------------------------------------
    # STRUCTURE AND BREAKOUT
    # --------------------------------------------------------

    if (
        stage == "QUALIFIED"
        and mode in ("STRUCTURE", "BREAKOUT")
        and incoming_direction in ("LONG", "SHORT")
    ):

        support = a("support20")
        resistance = a("resistance20")

        if 0 < support < resistance:

            if mode == "STRUCTURE":

                target_price = (
                    resistance
                    if incoming_direction == "LONG"
                    else support
                )

                fee_coverage_method = (
                    "STRUCTURE_SUPPORT_RESISTANCE"
                )

            else:

                measured_range = (
                    resistance - support
                )

                target_price = (
                    resistance + measured_range
                    if incoming_direction == "LONG"
                    else support - measured_range
                )

                fee_coverage_method = (
                    "BREAKOUT_MEASURED_RANGE"
                )

            target_distance = (
                target_price - price
                if incoming_direction == "LONG"
                else price - target_price
            )

            projected_move_pct = (
                max(0.0, target_distance)
                / price
                * 100.0
            )

    # --------------------------------------------------------
    # SCALP
    # --------------------------------------------------------

    elif (
        mode == "SCALP"
        and stage == "PENDING_UNIT_6"
    ):

        projected_move_pct = min(
            abs(move_5m),
            atr_pct
        )

        fee_coverage_method = (
            "SCALP_5M_ATR"
        )

    fee_coverage_pass = bool(
        fee_estimate_verified
        and projected_move_pct >= required_move_pct
    )

    effective_fee_pass = (
        not fee_coverage_enabled
        or fee_coverage_pass
    )

    # ========================================================
    # 6.9 FINAL EXCLUSIVE SIGNAL ADMISSION
    # ========================================================

    execution_intent = False

    active_mode = "NONE"
    direction = "NONE"

    admission_reason = str(
        candidate.get(
            "qualification_reason",
            "NO_ACCEPTABLE_CANDIDATE"
        )
    )

    if not fresh:

        admission_reason = (
            "MARKET_EVIDENCE_STALE"
        )

    elif conflicting_modes:

        admission_reason = (
            "CONFLICTING_READY_STRATEGIES"
        )

    # --------------------------------------------------------
    # BREAKOUT / STRUCTURE
    # --------------------------------------------------------

    elif stage == "QUALIFIED":

        valid_higher_mode = bool(
            qualified
            and incoming_direction in (
                "LONG", "SHORT"
            )
            and (
                (
                    mode == "BREAKOUT"
                    and breakout_ready
                    and flag(
                        "hybrid_breakout_qualified"
                    )
                )
                or
                (
                    mode == "STRUCTURE"
                    and structure_ready
                    and flag(
                        "hybrid_structure_qualified"
                    )
                )
            )
        )

        if not valid_higher_mode:

            admission_reason = (
                "QUALIFIED_STATE_INCONSISTENT"
            )

        elif (
            fee_coverage_enabled
            and not fee_estimate_verified
        ):

            admission_reason = (
                "QUALIFIED_MODE_FEES_NOT_VERIFIED"
            )

        elif not effective_fee_pass:

            admission_reason = (
                "QUALIFIED_MODE_FEE_COVERAGE_FAILED"
            )

        else:

            execution_intent = True

            active_mode = mode
            direction = incoming_direction

            admission_reason = (
                mode
                + "_QUALIFIED_FOR_NEXT_UNITS"
            )

    # --------------------------------------------------------
    # DEVELOPING HIGHER MODE
    # --------------------------------------------------------

    elif stage == "DEVELOPING":

        admission_reason = (
            "DEVELOPING_HIGHER_MODE_PROTECTED"
        )

    # --------------------------------------------------------
    # SCALP FINAL QUALIFICATION
    # --------------------------------------------------------

    elif (
        mode == "SCALP"
        and stage == "PENDING_UNIT_6"
    ):

        scalp_checks = (

            (
                not (
                    higher_developing
                    or breakout_ready
                    or structure_ready
                ),
                "SCALP_BLOCKED_HIGHER_MODE_DEVELOPING"
            ),

            (
                scalp_ready,
                "SCALP_NOT_READY"
            ),

            (
                scalp_side in ("LONG", "SHORT"),
                "SCALP_DIRECTION_MISSING"
            ),

            (
                sideways_pass,
                "SCALP_SIDEWAYS_REQUIREMENT_FAILED"
            ),

            (
                not momentum_conflict,
                "SCALP_MOMENTUM_CONFLICT"
            ),

            (
                persistence_pass,
                "SCALP_PERSISTENCE_INSUFFICIENT"
            ),

            (
                not late_impulse,
                "SCALP_LATE_IMPULSE_REJECTED"
            ),

            (
                quality_pass,
                "SCALP_QUALITY_BELOW_THRESHOLD"
            ),

            (
                not fee_coverage_enabled
                or fee_estimate_verified,
                "SCALP_FEES_NOT_VERIFIED"
            ),

            (
                effective_fee_pass,
                "SCALP_ESTIMATED_FEE_COVERAGE_FAILED"
            ),
        )

        failed_reason = next(
            (
                reason
                for passed, reason in scalp_checks
                if not passed
            ),
            None
        )

        if failed_reason is not None:

            admission_reason = failed_reason

        else:

            execution_intent = True

            active_mode = "SCALP"
            direction = scalp_side

            admission_reason = (
                "SCALP_QUALIFIED_FOR_NEXT_UNITS"
            )

    signal_qualified = execution_intent

    # ========================================================
    # 6.10 QUALITY DIAGNOSTICS
    # ========================================================

    quality_details = {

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

        "estimated_move_pct":
            projected_move_pct,

        "estimated_round_trip_fee_pct":
            estimated_fee,

        "required_move_pct":
            required_move_pct,

        "fee_coverage_pass":
            fee_coverage_pass,

        "fee_estimate_verified":
            fee_estimate_verified,

        "fee_coverage_enabled":
            fee_coverage_enabled,

        "effective_fee_coverage_pass":
            effective_fee_pass,

        "fee_coverage_method":
            fee_coverage_method,
    }

    # ========================================================
    # 6.11 COMPLETE UNIT 7 HANDOVER
    # ========================================================

    execution_candidate = {

        "symbol": symbol,

        "execution_intent":
            execution_intent,

        "active_mode":
            active_mode,

        "direction":
            direction,

        "signal_qualified":
            signal_qualified,

        "unit_5_reason":
            candidate.get(
                "qualification_reason", "UNKNOWN"
            ),

        "admission_reason":
            admission_reason,

        "leverage_target":
            None,

        "leverage_regime":
            "FIXED_RENDER_SETTING",

        "sideways_regime":
            sideways,

        "ema_compressed":
            ema_compressed,

        "compression_threshold_pct":
            compression_limit,

        "momentum_conflict":
            momentum_conflict,

        "persistence_window":
            persistence_window,

        "persistence_required":
            persistence_required,

        "persistence_confirmations":
            persistence_confirmations,

        "persistence_directions":
            persistence_directions,

        "persistence_pass":
            persistence_pass,

        "fifteen_minute_support_pass":
            fifteen_minute_support_pass,

        "scalp_quality_score":
            quality_score,

        "scalp_quality_minimum":
            scalp_minimum,

        "scalp_quality_pass":
            quality_pass,

        "scalp_quality_details":
            quality_details,

        "candidate_mode":
            mode,

        "candidate_stage":
            stage,

        "higher_mode_developing":
            higher_developing,

        "unit_5_evidence_version":
            candidate.get(
                "strategy_evidence_version"
            ),

        "unit_4_evidence_version":
            analysis.get(
                "strategy_evidence_version"
            ),

        "classification_version":
            "UNIT6_V9_ADJUSTABLE",

        "market_data_fresh":
            fresh,

        "market_age_seconds":
            market_age,

        "signal_expiry_seconds":
            signal_expiry,

        "signal_reference_time_ms":
            int(a("exchange_time_ms")),

        "position_sizing_performed":
            False,

        "order_payload_created":
            False,

        "exchange_write":
            False,

        "read_only":
            True,

        "trade_authorized":
            False,
    }

    # ========================================================
    # 6.12 CONCISE RENDER REPORT
    # ========================================================

    report = {

        "MARKET SYMBOL":
            symbol,

        "MARKET DATA FRESH":
            fresh,

        "INPUT CANDIDATE MODE":
            mode,

        "INPUT STAGE":
            stage,

        "HIGHER MODE DEVELOPING":
            higher_developing,

        "SIDEWAYS REGIME":
            sideways,

        "SCALP DIRECTION":
            scalp_side,

        "SCALP QUALITY SCORE":
            quality_score,

        "SCALP QUALITY MINIMUM":
            scalp_minimum,

        "SCALP QUALITY PASS":
            quality_pass,

        "SCALP PERSISTENCE":
            str(persistence_confirmations)
            + " / "
            + str(persistence_required),

        "SIGNAL FEE COVERAGE ENABLED":
            fee_coverage_enabled,

        "FEE COVERAGE ADMISSION GATE":
            "ENFORCED"
            if fee_coverage_enabled
            else "BYPASSED",

        "ESTIMATED PRICE MOVE %":
            round(projected_move_pct, 5),

        "ESTIMATED ROUND TRIP FEE %":
            round(estimated_fee, 5),

        "REQUIRED FEE COVERAGE MOVE %":
            round(required_move_pct, 5),

        "FEE COVERAGE PASS":
            fee_coverage_pass,

        "EFFECTIVE FEE COVERAGE PASS":
            effective_fee_pass,

        "FEE COVERAGE METHOD":
            fee_coverage_method,

        "ACTIVE MODE":
            active_mode,

        "DIRECTION":
            direction,

        "SIGNAL QUALIFIED":
            signal_qualified,

        "EXECUTION INTENT":
            execution_intent,

        "ADMISSION REASON":
            admission_reason,

        "LEVERAGE CONTROL":
            "FIXED RENDER",

        "EXCHANGE WRITE":
            "NONE",

        "STATUS":
            "READY",
    }

    for key, value in report.items():

        log(
            "UNIT 6 "
            + key
            + " = "
            + str(value)
        )

    return execution_candidate


# ============================================================
# 6.13 INDEPENDENT STARTUP EXECUTION
# ============================================================

FRESH_UNIT_6_VALIDATION_READY = False

FRESH_UNIT_6_OPTIMIZATION_READY = False

FRESH_RECONSTRUCTION_EXECUTION_CANDIDATE = None

try:

    FRESH_RECONSTRUCTION_EXECUTION_CANDIDATE = (
        fresh_reconstruction_unit_6(
            FRESH_RECONSTRUCTION_CONFIG,
            FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT,
            FRESH_RECONSTRUCTION_SIGNAL_CANDIDATE
        )
    )

    FRESH_UNIT_6_OPTIMIZATION_READY = True

    log("UNIT 6 INITIALIZATION = PASS")

except Exception as exc:

    log(
        "UNIT 6 INITIALIZATION ERROR = "
        + str(exc)
    )

    log("UNIT 6 STATUS = UNAVAILABLE")


# ============================================================
# END COMPLETE LEAN UNIT 6
# UNIT 7 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE LEAN UNIT 7
# DYNAMIC SIZING AND EXPOSURE POLICY
# FIXED RENDER LEVERAGE
# INDEPENDENT BACKUP SIZING FUNCTIONS
# DEMO AND LIVE CASH COMPATIBLE
# ZERO INDENTATION
# ============================================================

from decimal import Decimal, InvalidOperation
from decimal import ROUND_DOWN, ROUND_UP


# ============================================================
# 7.1 DECIMAL NUMERICAL FUNCTIONS
# ============================================================

def unit_7_v10_decimal(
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


def unit_7_round_down(value, step):

    value = unit_7_v10_decimal(
        value, "VALUE", True
    )

    step = unit_7_v10_decimal(
        step, "STEP"
    )

    return (
        (value / step).to_integral_value(
            rounding=ROUND_DOWN
        ) * step
    )


def unit_7_round_up(value, step):

    value = unit_7_v10_decimal(
        value, "VALUE", True
    )

    step = unit_7_v10_decimal(
        step, "STEP"
    )

    return (
        (value / step).to_integral_value(
            rounding=ROUND_UP
        ) * step
    )


# ============================================================
# 7.2 INDEPENDENT BACKUP MARGIN CALCULATION
# ============================================================

def unit_7_v10_backup_margin(
    available_balance,
    backup_percent
):

    balance = unit_7_v10_decimal(
        available_balance,
        "AVAILABLE BALANCE",
        True
    )

    percent = unit_7_v10_decimal(
        backup_percent,
        "BACKUP PERCENT"
    )

    if percent > Decimal("100"):

        raise ValueError(
            "UNIT 7 BACKUP PERCENT ABOVE 100"
        )

    return (
        balance * percent / Decimal("100")
    )


# ============================================================
# 7.3 INDEPENDENT LIQUIDATION TRIGGER
# ============================================================

def unit_7_v10_backup_trigger(
    liquidation_price,
    direction,
    buffer_percent
):

    liquidation = unit_7_v10_decimal(
        liquidation_price,
        "LIQUIDATION PRICE"
    )

    buffer = unit_7_v10_decimal(
        buffer_percent,
        "BUFFER PERCENT",
        True
    ) / Decimal("100")

    if buffer >= Decimal("1"):

        raise ValueError(
            "UNIT 7 INVALID LIQUIDATION BUFFER"
        )

    direction = str(direction).upper()

    if direction == "LONG":

        return liquidation * (
            Decimal("1") + buffer
        )

    if direction == "SHORT":

        return liquidation * (
            Decimal("1") - buffer
        )

    raise ValueError(
        "UNIT 7 INVALID POSITION DIRECTION"
    )


def unit_7_backup_trigger_reached(
    mark_price,
    trigger_price,
    direction
):

    mark = unit_7_v10_decimal(
        mark_price,
        "MARK PRICE"
    )

    trigger = unit_7_v10_decimal(
        trigger_price,
        "TRIGGER PRICE"
    )

    direction = str(direction).upper()

    if direction == "LONG":

        return mark <= trigger

    if direction == "SHORT":

        return mark >= trigger

    raise ValueError(
        "UNIT 7 INVALID BACKUP DIRECTION"
    )


# ============================================================
# 7.4 INDEPENDENT EXPOSURE CALCULATION
# ============================================================

def unit_7_v10_remaining_margin_capacity(
    account_equity,
    committed_margin,
    reserved_margin,
    exposure_cap_percent
):

    equity = unit_7_v10_decimal(
        account_equity,
        "ACCOUNT EQUITY",
        True
    )

    committed = unit_7_v10_decimal(
        committed_margin,
        "COMMITTED MARGIN",
        True
    )

    reserved = unit_7_v10_decimal(
        reserved_margin,
        "RESERVED MARGIN",
        True
    )

    cap = unit_7_v10_decimal(
        exposure_cap_percent,
        "EXPOSURE CAP"
    )

    if cap > Decimal("100"):

        raise ValueError(
            "UNIT 7 EXPOSURE CAP ABOVE 100"
        )

    maximum = (
        equity * cap / Decimal("100")
    )

    return max(
        Decimal("0"),
        maximum - committed - reserved
    )


# ============================================================
# 7.5 UNIVERSAL CONTRACT QUANTITY CALCULATION
#
# LINEAR USDT-MARGINED CONTRACTS
# ACTUAL CONTRACT SPECIFICATIONS REQUIRED
# NO HARDCODED SYMBOL PRECISION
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

    margin = unit_7_v10_decimal(
        margin_usdt,
        "MARGIN",
        True
    )

    lev = unit_7_v10_decimal(
        leverage,
        "LEVERAGE"
    )

    price = unit_7_v10_decimal(
        mark_price,
        "MARK PRICE"
    )

    step = unit_7_v10_decimal(
        quantity_step,
        "QUANTITY STEP"
    )

    minimum = unit_7_v10_decimal(
        minimum_quantity,
        "MINIMUM QUANTITY"
    )

    multiplier = unit_7_v10_decimal(
        contract_multiplier,
        "CONTRACT MULTIPLIER"
    )

    min_notional = unit_7_v10_decimal(
        minimum_notional,
        "MINIMUM NOTIONAL",
        True
    )

    contract_value = (
        price * multiplier
    )

    effective_step = (
        step * Decimal("2")
        if symmetrical
        else step
    )

    minimum_executable = max(
        minimum,
        min_notional / contract_value
    )

    if symmetrical:

        minimum_executable = max(
            minimum_executable,
            minimum * Decimal("2"),
            min_notional
            / contract_value
            * Decimal("2")
        )

    minimum_executable = unit_7_round_up(
        minimum_executable,
        effective_step
    )

    raw_quantity = (
        margin * lev / contract_value
    )

    quantity = unit_7_round_down(
        raw_quantity,
        effective_step
    )

    minimum_margin_required = (
        minimum_executable
        * contract_value
        / lev
    )

    minimum_quantity_pass = (
        quantity >= minimum_executable
    )

    return {

        "raw_quantity":
            raw_quantity,

        "quantity":
            quantity,

        "quantity_step":
            step,

        "effective_quantity_step":
            effective_step,

        "minimum_quantity":
            minimum_executable,

        "exchange_minimum_quantity":
            minimum,

        "minimum_margin_required":
            minimum_margin_required,

        "minimum_quantity_pass":
            minimum_quantity_pass,

        "notional_usdt":
            quantity * contract_value,

        "estimated_margin_usdt":
            quantity * contract_value / lev,

        "contract_multiplier":
            multiplier,

        "leverage":
            lev,

        "symmetrical":
            bool(symmetrical),

        "quantity_calculated":
            True,
    }


# ============================================================
# 7.6 INDEPENDENT SYMMETRICAL HEDGE QUANTITIES
# ============================================================

def unit_7_symmetrical_quantities(
    position_quantity,
    quantity_step,
    minimum_quantity
):

    quantity = unit_7_v10_decimal(
        position_quantity,
        "POSITION QUANTITY",
        True
    )

    step = unit_7_v10_decimal(
        quantity_step,
        "QUANTITY STEP"
    )

    minimum = unit_7_v10_decimal(
        minimum_quantity,
        "MINIMUM QUANTITY"
    )

    exact_half = (
        quantity / Decimal("2")
    )

    first = unit_7_round_down(
        exact_half,
        step
    )

    second = quantity - first

    position_aligned = (
        quantity % step == 0
    )

    exact_symmetry = (
        first == second
    )

    first_executable = bool(
        position_aligned
        and first >= minimum
        and first % step == 0
    )

    second_executable = bool(
        position_aligned
        and second >= minimum
        and second % step == 0
    )

    return {

        "original_quantity":
            quantity,

        "theoretical_half":
            exact_half,

        "h1_quantity":
            first,

        "h2_quantity":
            second,

        "combined_quantity":
            first + second,

        "symmetrical_step":
            step * Decimal("2"),

        "exact_symmetry":
            exact_symmetry,

        "position_quantity_aligned":
            position_aligned,

        "h1_executable":
            first_executable,

        "h2_executable":
            second_executable,

        "both_executable":
            first_executable
            and second_executable,
    }


# ============================================================
# 7.7 INDEPENDENT ATR REFERENCE CALCULATION
#
# H1 = ADVERSE ATR X 1
# H2 = ADVERSE ATR X 2
# R1 = RECOVERY ATR X 1 FROM PEAK
# R2 = RECOVERY ATR X 2 FROM PEAK
#
# UNIT 14 CONTROLS ACTUAL EXECUTION
# ============================================================

def unit_7_atr_references(
    entry_price,
    adverse_peak,
    dynamic_atr,
    direction,
    h1_multiplier=1,
    h2_multiplier=2,
    r1_multiplier=1,
    r2_multiplier=2
):

    entry = unit_7_v10_decimal(
        entry_price,
        "ORIGINAL ENTRY"
    )

    peak = unit_7_v10_decimal(
        adverse_peak,
        "ADVERSE PEAK"
    )

    atr = unit_7_v10_decimal(
        dynamic_atr,
        "DYNAMIC ATR"
    )

    h1 = unit_7_v10_decimal(
        h1_multiplier,
        "H1 MULTIPLIER"
    )

    h2 = unit_7_v10_decimal(
        h2_multiplier,
        "H2 MULTIPLIER"
    )

    r1 = unit_7_v10_decimal(
        r1_multiplier,
        "R1 MULTIPLIER"
    )

    r2 = unit_7_v10_decimal(
        r2_multiplier,
        "R2 MULTIPLIER"
    )

    if h2 < h1 or r2 < r1:

        raise ValueError(
            "UNIT 7 INVALID ATR STAGE ORDER"
        )

    direction = str(direction).upper()

    if direction == "LONG":

        return {

            "H1":
                entry - atr * h1,

            "H2":
                entry - atr * h2,

            "R1":
                peak + atr * r1,

            "R2":
                peak + atr * r2,
        }

    if direction == "SHORT":

        return {

            "H1":
                entry + atr * h1,

            "H2":
                entry + atr * h2,

            "R1":
                peak - atr * r1,

            "R2":
                peak - atr * r2,
        }

    raise ValueError(
        "UNIT 7 INVALID ATR DIRECTION"
    )


# ============================================================
# 7.8 INDEPENDENT BACKUP SIZING POLICY
#
# NO UNIT 6 QUALIFICATION REQUIRED
# NO FULL LADDER RESERVATION
# NO ORDER SUBMISSION
# ============================================================

def unit_7_backup_policy(
    available_balance,
    account_equity,
    committed_margin,
    reserved_margin,
    liquidation_price,
    direction,
    backup_percent,
    buffer_percent,
    exposure_cap_percent
):

    requested_margin = unit_7_v10_backup_margin(
        available_balance,
        backup_percent
    )

    remaining_capacity = (
        unit_7_v10_remaining_margin_capacity(
            account_equity,
            committed_margin,
            reserved_margin,
            exposure_cap_percent
        )
    )

    trigger = unit_7_v10_backup_trigger(
        liquidation_price,
        direction,
        buffer_percent
    )

    permitted_margin = min(
        requested_margin,
        remaining_capacity
    )

    return {

        "requested_margin_usdt":
            requested_margin,

        "remaining_exposure_capacity_usdt":
            remaining_capacity,

        "permitted_margin_usdt":
            permitted_margin,

        "trigger_price":
            trigger,

        "liquidation_price":
            unit_7_v10_decimal(
                liquidation_price,
                "LIQUIDATION PRICE"
            ),

        "direction":
            direction,

        "progressive_funding":
            True,

        "full_ladder_reservation":
            False,

        "exchange_write":
            False,
    }


# ============================================================
# 7.9 MAIN DYNAMIC SIZING HANDOVER
# ============================================================

def fresh_reconstruction_unit_7(
    unit_2_config,
    unit_6_candidate
):

    config = unit_2_config

    strategy = dict(
        config["strategy"]
    )

    exchange = dict(
        config["exchange"]
    )

    signal_available = isinstance(
        unit_6_candidate, dict
    )

    signal = (
        dict(unit_6_candidate)
        if signal_available
        else {}
    )

    market_symbol = exchange[
        "market_symbol"
    ]

    demo_symbol = exchange[
        "demo_order_symbol"
    ]

    order_symbol = exchange.get(
        "order_symbol",
        demo_symbol
        if config["execution_environment"] == "DEMO"
        else market_symbol
    )

    # --------------------------------------------------------
    # ADJUSTABLE FIXED ENTRY MARGIN
    # --------------------------------------------------------

    initial_margin = unit_7_v10_decimal(
        strategy["initial_fixed_usdt"],
        "INITIAL ENTRY MARGIN"
    )

    # --------------------------------------------------------
    # FIXED RENDER LEVERAGE
    # --------------------------------------------------------

    long_leverage = unit_7_v10_decimal(
        render_leverage("LONG"),
        "LONG LEVERAGE"
    )

    short_leverage = unit_7_v10_decimal(
        render_leverage("SHORT"),
        "SHORT LEVERAGE"
    )

    # --------------------------------------------------------
    # BACKUP CONFIGURATION
    # --------------------------------------------------------

    backup_count = int(
        strategy.get("max_backups", 5)
    )

    if backup_count != 5:

        raise ValueError(
            "UNIT 7 BACKUP COUNT MUST BE FIVE"
        )

    backup_percent = unit_7_v10_decimal(
        strategy["backup_margin_percent"],
        "BACKUP PERCENT"
    )

    buffer_percent = unit_7_v10_decimal(
        strategy["backup_buffer_percent"],
        "BUFFER PERCENT",
        True
    )

    exposure_cap = unit_7_v10_decimal(
        strategy["exposure_cap_percent"],
        "EXPOSURE CAP"
    )

    if backup_percent > Decimal("100"):

        raise ValueError(
            "UNIT 7 INVALID BACKUP PERCENT"
        )

    if buffer_percent >= Decimal("100"):

        raise ValueError(
            "UNIT 7 INVALID BACKUP BUFFER"
        )

    if exposure_cap > Decimal("100"):

        raise ValueError(
            "UNIT 7 INVALID EXPOSURE CAP"
        )

    long_factor = (
        Decimal("1")
        + buffer_percent / Decimal("100")
    )

    short_factor = (
        Decimal("1")
        - buffer_percent / Decimal("100")
    )

    # --------------------------------------------------------
    # ENTRY SIGNAL HANDOVER
    # --------------------------------------------------------

    mode = signal.get(
        "active_mode", "NONE"
    )

    direction = signal.get(
        "direction", "NONE"
    )

    admission = signal.get(
        "admission_reason",
        "UNIT_6_CANDIDATE_UNAVAILABLE"
    )

    symbol_match = (
        signal.get("symbol") == market_symbol
    )

    intent = bool(
        signal_available
        and symbol_match
        and signal.get(
            "execution_intent"
        ) is True
        and signal.get(
            "signal_qualified"
        ) is True
        and mode in (
            "BREAKOUT",
            "STRUCTURE",
            "SCALP"
        )
        and direction in (
            "LONG", "SHORT"
        )
    )

    if (
        signal_available
        and not symbol_match
    ):

        admission = (
            "UNIT_6_SYMBOL_MISMATCH"
        )

    selected_leverage = None

    if intent:

        selected_leverage = (
            long_leverage
            if direction == "LONG"
            else short_leverage
        )

    # --------------------------------------------------------
    # NO CONTRACT SPECIFICATIONS ASSUMED
    #
    # UNIT 8 WILL OBTAIN ACTUAL SPECIFICATIONS
    # FROM THE SELECTED EXCHANGE CONTRACT
    # --------------------------------------------------------

    quantity_step = None
    minimum_quantity = None
    price_step = None
    contract_multiplier = None

    # ========================================================
    # 7.10 COMPLETE UNIT 8 HANDOVER
    # ========================================================

    output = {

        "unit_7_version":
            "UNIT7_V10_DYNAMIC",

        "status":
            "READY_FOR_BALANCE"
            if intent
            else "IDLE",

        "skip_reason":
            None if intent else admission,

        "active_mode":
            mode if intent else "NONE",

        "direction":
            direction if intent else "NONE",

        "execution_intent":
            intent,

        "signal_qualified":
            intent,

        "unit_5_reason":
            signal.get("unit_5_reason"),

        "admission_reason":
            admission,

        "candidate_stage":
            signal.get(
                "candidate_stage", "NONE"
            ),

        "candidate_age_seconds":
            signal.get(
                "candidate_age_seconds"
            ),

        "signal_reference_time_ms":
            signal.get(
                "signal_reference_time_ms"
            ),

        "symbol":
            market_symbol,

        "demo_order_symbol":
            demo_symbol,

        "order_symbol":
            order_symbol,

        "execution_environment":
            config["execution_environment"],

        "initial_fixed_usdt":
            float(initial_margin),

        "initial_margin_percent":
            strategy.get(
                "initial_margin_percent"
            ),

        "entry_margin_mode":
            "FIXED_USDT",

        "entry_margin_status":
            "PENDING_UNIT_8_ACCEPTANCE",

        "max_backups":
            backup_count,

        "backup_stages":
            ("B1", "B2", "B3", "B4", "B5"),

        "backup_margin_percent":
            float(backup_percent),

        "backup_buffer_percent":
            float(buffer_percent),

        "backup_sizing_mode":
            "PERCENT_AVAILABLE_BALANCE",

        "backup_trigger_reference":
            "FRESH_WEEX_LIQUIDATION_PRICE",

        "backup_trigger_recalculation":
            "AFTER_PRECEDING_CONFIRMED_FILL",

        "backup_long_liquidation_factor":
            float(long_factor),

        "backup_short_liquidation_factor":
            float(short_factor),

        "backup_margin_usdt":
            None,

        "full_ladder_margin_usdt":
            None,

        "exposure_cap_percent":
            float(exposure_cap),

        "exposure_cap_max_percent":
            100.0,

        "exposure_cap_basis":
            "TRADING_ACCOUNT_EQUITY",

        "exposure_includes_initial":
            True,

        "exposure_includes_filled_backups":
            True,

        "exposure_includes_pending_margin":
            True,

        "progressive_backup_funding":
            True,

        "full_ladder_reservation_required":
            False,

        "backup_after_recovery_stage":
            "R2",

        "quantity_step":
            quantity_step,

        "minimum_quantity":
            minimum_quantity,

        "price_step":
            price_step,

        "contract_multiplier":
            contract_multiplier,

        "contract_specifications_source":
            "PENDING_EXCHANGE_DATA",

        "long_leverage":
            float(long_leverage),

        "short_leverage":
            float(short_leverage),

        "leverage_target":
            float(selected_leverage)
            if selected_leverage is not None
            else None,

        "leverage_source":
            "FIXED_RENDER_SETTING",

        "exchange_leverage_verified":
            False,

        "leverage_mutation_required":
            False,

        "account_balance_required":
            intent,

        "position_sizing_performed":
            False,

        "quantity_calculated":
            False,

        "proposed_quantity":
            None,

        "backup_margin_calculated":
            False,

        "backup_trigger_calculated":
            False,

        "trade_authorized":
            False,

        "order_payload_created":
            False,

        "exchange_write":
            False,

        "read_only":
            True,

        "source_unit_6":
            signal.get(
                "classification_version"
            ),
    }

    # ========================================================
    # 7.11 CONCISE RENDER REPORT
    # ========================================================

    report = {

        "MARKET SYMBOL":
            market_symbol,

        "DEMO ORDER SYMBOL":
            demo_symbol,

        "ACTIVE ORDER SYMBOL":
            order_symbol,

        "EXECUTION ENVIRONMENT":
            config["execution_environment"],

        "LONG LEVERAGE":
            long_leverage,

        "SHORT LEVERAGE":
            short_leverage,

        "LEVERAGE SOURCE":
            "FIXED RENDER",

        "ACTIVE MODE":
            output["active_mode"],

        "DIRECTION":
            output["direction"],

        "E0 INITIAL USDT":
            initial_margin,

        "ENTRY MARGIN STATUS":
            "PENDING UNIT 8 ACCEPTANCE",

        "MAX BACKUPS":
            backup_count,

        "BACKUP AVAILABLE BALANCE %":
            backup_percent,

        "BACKUP BUFFER %":
            buffer_percent,

        "BACKUP MULTIPLIERS":
            "NONE",

        "LONG TRIGGER FACTOR":
            long_factor,

        "SHORT TRIGGER FACTOR":
            short_factor,

        "EXPOSURE CAP %":
            exposure_cap,

        "PROGRESSIVE BACKUP FUNDING":
            True,

        "FULL LADDER RESERVATION":
            False,

        "BACKUP AFTER":
            "R2",

        "CONTRACT SPECIFICATIONS":
            "PENDING EXCHANGE DATA",

        "EXECUTION INTENT":
            intent,

        "SKIP REASON":
            output["skip_reason"],

        "EXCHANGE WRITE":
            "NONE",

        "STATUS":
            output["status"],
    }

    for key, value in report.items():

        log(
            "UNIT 7 "
            + key
            + " = "
            + str(value)
        )

    return output


# ============================================================
# 7.12 INDEPENDENT STARTUP EXECUTION
# ============================================================

FRESH_UNIT_7_VALIDATION_READY = False

FRESH_UNIT_7_OPTIMIZATION_READY = False

FRESH_RECONSTRUCTION_SIZING_CANDIDATE = None

try:

    FRESH_RECONSTRUCTION_SIZING_CANDIDATE = (
        fresh_reconstruction_unit_7(
            FRESH_RECONSTRUCTION_CONFIG,
            FRESH_RECONSTRUCTION_EXECUTION_CANDIDATE
        )
    )

    FRESH_UNIT_7_OPTIMIZATION_READY = True

    log("UNIT 7 INITIALIZATION = PASS")

except Exception as exc:

    log(
        "UNIT 7 INITIALIZATION ERROR = "
        + str(exc)
    )

    log("UNIT 7 STATUS = UNAVAILABLE")


# ============================================================
# END COMPLETE LEAN UNIT 7
# UNIT 8 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE LEAN UNIT 8
# AUTHENTICATED ACCOUNT AND CONTRACT INTEGRATION
# INDEPENDENT ACCOUNT AND POSITION DISCOVERY
# DYNAMIC CONTRACT PRECISION
# FIXED RENDER LEVERAGE
# DEMO AND LIVE CASH COMPATIBLE
# ZERO INDENTATION
# ============================================================


# ============================================================
# 8.1 ACCOUNT ENVIRONMENT
# ============================================================

def unit_8_account_context(config=None):

    config = (
        config
        if config is not None
        else FRESH_RECONSTRUCTION_CONFIG
    )

    environment = config[
        "execution_environment"
    ]

    if environment not in ("DEMO", "LIVE"):

        raise ValueError(
            "UNIT 8 INVALID EXECUTION ENVIRONMENT"
        )

    demo = environment == "DEMO"

    prefix = (
        "WEEX_DEMO_"
        if render_bool(
            "DEMO_API_CREDENTIALS_ENABLED", True
        )
        else "WEEX_LIVE_"
    )

    key = os.getenv(
        prefix + "API_KEY", ""
    ).strip()

    secret = os.getenv(
        prefix + "API_SECRET", ""
    ).strip()

    phrase = os.getenv(
        prefix + "API_PASSPHRASE", ""
    ).strip()

    if not all((key, secret, phrase)):

        raise RuntimeError(
            "UNIT 8 SELECTED API CREDENTIALS MISSING"
        )

    fingerprint = hashlib.sha256(
        key.encode("utf-8")
    ).hexdigest()[:24]

    return {

        "environment":
            environment,

        "credential_source":
            prefix.rstrip("_"),

        "account_id":
            environment + ":" + fingerprint,

        "api_key":
            key,

        "api_secret":
            secret,

        "api_passphrase":
            phrase,

        "base_url":
            config["exchange"][
                "contract_base_url"
            ],

        "asset":
            "SUSDT" if demo else "USDT",

        "balance_endpoint":
            "/capi/v3/sim/balance"
            if demo
            else "/capi/v3/account/balance",

        "position_endpoint":
            "/capi/v3/sim/position/allPosition"
            if demo
            else "/capi/v3/account/position/allPosition",
    }


# ============================================================
# 8.2 REUSABLE AUTHENTICATED GET TRANSPORT
#
# NO ORDER SUBMISSION
# NO AUTOMATIC CREDENTIAL FALLBACK
# ============================================================

def unit_8_v6_signed_get(
    path,
    params=None,
    context=None
):

    context = (
        context
        if context is not None
        else unit_8_account_context()
    )

    query = urllib.parse.urlencode(
        params or {}
    )

    target = path + (
        "?" + query if query else ""
    )

    timestamp = str(
        int(time.time() * 1000)
    )

    message = (
        timestamp + "GET" + target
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

        url=context["base_url"] + target,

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
            timeout=15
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

    except Exception as exc:

        raise RuntimeError(
            "UNIT 8 REQUEST FAILED: "
            + type(exc).__name__
        ) from exc

    if isinstance(payload, dict):

        code = payload.get("code")

        if (
            code is not None
            and str(code) not in (
                "0", "200", "00000"
            )
        ):

            raise RuntimeError(
                "UNIT 8 WEEX API CODE "
                + str(code)
            )

        if "data" in payload:

            return payload["data"]

    return payload


# ============================================================
# 8.3 INDEPENDENT ACCOUNT BALANCE
#
# CALLABLE WITHOUT UNIT 6 OR UNIT 7
# ============================================================

def unit_8_account_balance(context=None):

    context = (
        context
        if context is not None
        else unit_8_account_context()
    )

    payload = unit_8_v6_signed_get(
        context["balance_endpoint"],
        context=context
    )

    if isinstance(payload, dict):

        payload = [payload]

    if not isinstance(payload, list):

        raise ValueError(
            "UNIT 8 INVALID BALANCE RESPONSE"
        )

    asset = next(

        (
            row
            for row in payload

            if isinstance(row, dict)

            and str(
                row.get("asset", "")
            ).upper() == context["asset"]
        ),

        None
    )

    if asset is None:

        raise RuntimeError(
            "UNIT 8 ACCOUNT ASSET NOT FOUND"
        )

    available = unit_7_v10_decimal(
        asset["availableBalance"],
        "AVAILABLE BALANCE",
        True
    )

    equity = None
    equity_source = "UNAVAILABLE"

    if asset.get("equity") is not None:

        equity = unit_7_v10_decimal(
            asset["equity"],
            "ACCOUNT EQUITY",
            True
        )

        equity_source = (
            "WEEX_REPORTED_EQUITY"
        )

    elif (
        asset.get("balance") is not None
        and asset.get("unrealizePnl")
            is not None
    ):

        balance = Decimal(
            str(asset["balance"])
        )

        pnl = Decimal(
            str(asset["unrealizePnl"])
        )

        if (
            balance.is_finite()
            and pnl.is_finite()
            and balance + pnl >= 0
        ):

            equity = balance + pnl

            equity_source = (
                "BALANCE_PLUS_UNREALIZED_PNL"
            )

    return {

        "account_id":
            context["account_id"],

        "environment":
            context["environment"],

        "asset":
            context["asset"],

        "available_balance":
            available,

        "account_equity":
            equity,

        "account_equity_source":
            equity_source,

        "balance_verified":
            True,

        "received_time_ms":
            int(time.time() * 1000),

        "raw_balance":
            dict(asset),
    }


# ============================================================
# 8.4 INDEPENDENT ACTIVE POSITION DISCOVERY
#
# ACTUAL CURRENT SIZE ONLY
# NO CUMULATIVE OPEN SIZE SUBSTITUTION
# ============================================================

def unit_8_account_positions(context=None):

    context = (
        context
        if context is not None
        else unit_8_account_context()
    )

    payload = unit_8_v6_signed_get(
        context["position_endpoint"],
        context=context
    )

    if isinstance(payload, dict):

        payload = [payload]

    if not isinstance(payload, list):

        raise ValueError(
            "UNIT 8 INVALID POSITION RESPONSE"
        )

    positions = []

    for row in payload:

        if not isinstance(row, dict):

            raise ValueError(
                "UNIT 8 INVALID POSITION RECORD"
            )

        size = Decimal(
            str(row["size"])
        )

        if not size.is_finite():

            raise ValueError(
                "UNIT 8 INVALID POSITION SIZE"
            )

        if size == 0:

            continue

        symbol = str(
            row.get("symbol", "")
        ).strip().upper()

        side = str(
            row.get("side", "")
        ).strip().upper()

        if (
            not symbol
            or side not in ("LONG", "SHORT")
        ):

            raise ValueError(
                "UNIT 8 INVALID POSITION IDENTITY"
            )

        position = dict(row)

        position.update({

            "symbol":
                symbol,

            "side":
                side,

            "current_size":
                str(abs(size)),

            "account_id":
                context["account_id"],

            "execution_environment":
                context["environment"],
        })

        positions.append(position)

    return {

        "account_id":
            context["account_id"],

        "positions_verified":
            True,

        "open_positions":
            positions,

        "open_position_count":
            len(positions),

        "open_position_symbols":
            sorted({
                item["symbol"]
                for item in positions
            }),

        "position_flat":
            len(positions) == 0,

        "received_time_ms":
            int(time.time() * 1000),
    }


# ============================================================
# 8.5 INDEPENDENT ACTIVE POSITION SELECTION
#
# NO DEPENDENCY ON CURRENT ENTRY SYMBOL
# ============================================================

def unit_8_select_active_positions(
    positions,
    symbol=None,
    side=None,
    position_id=None,
    account_id=None
):

    selected = []

    for position in positions:

        if (
            symbol is not None
            and position["symbol"]
                != str(symbol).upper()
        ):

            continue

        if (
            side is not None
            and position["side"]
                != str(side).upper()
        ):

            continue

        if (
            position_id is not None
            and str(position.get("id"))
                != str(position_id)
        ):

            continue

        if (
            account_id is not None
            and position["account_id"]
                != account_id
        ):

            continue

        if Decimal(
            position["current_size"]
        ) <= 0:

            continue

        selected.append(
            dict(position)
        )

    return selected


# ============================================================
# 8.6 UNIVERSAL CONTRACT SPECIFICATIONS
#
# WEEX V3 ORDER SIZE IN BASE ASSET UNITS
# CONTRACTVAL RETAINED SEPARATELY
# ============================================================

def unit_8_contract_specifications(
    market_symbol
):

    symbol = str(
        market_symbol
    ).strip().upper()

    payload = weex_public_request(

        "/capi/v3/market/exchangeInfo",

        {"symbol": symbol}
    )

    if not isinstance(payload, dict):

        raise ValueError(
            "UNIT 8 INVALID CONTRACT RESPONSE"
        )

    contracts = payload.get("symbols")

    if not isinstance(contracts, list):

        raise ValueError(
            "UNIT 8 CONTRACT LIST MISSING"
        )

    contract = next(

        (
            row
            for row in contracts

            if isinstance(row, dict)

            and str(
                row.get("symbol", "")
            ).upper() == symbol
        ),

        None
    )

    if contract is None:

        raise RuntimeError(
            "UNIT 8 MARKET CONTRACT NOT FOUND"
        )

    quantity_precision = int(
        contract["quantityPrecision"]
    )

    price_precision = int(
        contract["pricePrecision"]
    )

    if min(
        quantity_precision,
        price_precision
    ) < 0:

        raise ValueError(
            "UNIT 8 INVALID CONTRACT PRECISION"
        )

    quantity_step = unit_7_v10_decimal(

        contract.get(
            "stepSize",
            Decimal("1").scaleb(
                -quantity_precision
            )
        ),

        "QUANTITY STEP"
    )

    price_step = unit_7_v10_decimal(

        contract.get(
            "tickSize",
            Decimal("1").scaleb(
                -price_precision
            )
        ),

        "PRICE STEP"
    )

    minimum_quantity = unit_7_v10_decimal(

        contract["minOrderSize"],

        "MINIMUM ORDER SIZE"
    )

    contract_value = unit_7_v10_decimal(

        contract["contractVal"],

        "CONTRACT VALUE"
    )

    minimum_notional = unit_7_v10_decimal(

        contract.get("minNotional", 0),

        "MINIMUM NOTIONAL",

        True
    )

    fee_rate = contract.get(
        "apiTakerFeeRate"
    )

    if fee_rate is None:

        fee_rate = contract.get(
            "takerFeeRate"
        )

    if fee_rate is not None:

        fee_rate = unit_7_v10_decimal(
            fee_rate,
            "TAKER FEE RATE",
            True
        )

    return {

        "market_symbol":
            symbol,

        "quantity_precision":
            quantity_precision,

        "price_precision":
            price_precision,

        "quantity_step":
            quantity_step,

        "price_step":
            price_step,

        "minimum_quantity":
            minimum_quantity,

        "minimum_notional":
            minimum_notional,

        "contract_value":
            contract_value,

        "contract_multiplier":
            Decimal("1"),

        "quantity_unit":
            "BASE_ASSET",

        "taker_fee_rate":
            fee_rate,

        "source":
            "WEEX_V3_EXCHANGE_INFO",

        "raw_contract":
            dict(contract),
    }


# ============================================================
# 8.7 FIXED RENDER LEVERAGE
#
# NO EXCHANGE LEVERAGE MODIFICATION
# ============================================================

def unit_8_v6_render_leverage():

    return (

        unit_7_v10_decimal(
            render_leverage("LONG"),
            "LONG LEVERAGE"
        ),

        unit_7_v10_decimal(
            render_leverage("SHORT"),
            "SHORT LEVERAGE"
        ),
    )


# ============================================================
# 8.8 PERSISTENT CONFIGURATION DATABASE
#
# SEPARATE FROM EXECUTION HISTORY
# ============================================================

def unit_8_configuration_db():

    path = (
        "/var/data/"
        "unit8_configuration.sqlite3"
    )

    os.makedirs(
        os.path.dirname(path),
        exist_ok=True
    )

    db = sqlite3.connect(
        path,
        timeout=30
    )

    db.execute(
        "PRAGMA busy_timeout=30000"
    )

    db.execute("""

        CREATE TABLE IF NOT EXISTS
        entry_margin_configuration (

            account_id TEXT NOT NULL,

            symbol TEXT NOT NULL,

            accepted_margin TEXT,

            last_request TEXT,

            last_status TEXT,

            last_reason TEXT,

            queued_margin TEXT,

            updated_at INTEGER NOT NULL,

            PRIMARY KEY (
                account_id,
                symbol
            )
        )

    """)

    db.execute("""

        CREATE TABLE IF NOT EXISTS
        configuration_events (

            event_id INTEGER PRIMARY KEY
                AUTOINCREMENT,

            account_id TEXT NOT NULL,

            symbol TEXT NOT NULL,

            event_type TEXT NOT NULL,

            message TEXT NOT NULL,

            delivered INTEGER NOT NULL
                DEFAULT 0,

            created_at INTEGER NOT NULL
        )

    """)

    db.commit()

    return db


# ============================================================
# 8.9 MINIMUM EXECUTABLE ENTRY MARGIN
#
# SYMMETRICAL QUANTITY
# TP1 / TP2 / TP3 ALLOCATION
# ============================================================

def unit_8_minimum_entry_margin(
    specifications,
    mark_price,
    leverage,
    strategy
):

    price = unit_7_v10_decimal(
        mark_price,
        "MARK PRICE"
    )

    lev = unit_7_v10_decimal(
        leverage,
        "LEVERAGE"
    )

    step = specifications[
        "quantity_step"
    ]

    minimum = specifications[
        "minimum_quantity"
    ]

    minimum_notional = specifications[
        "minimum_notional"
    ]

    multiplier = specifications[
        "contract_multiplier"
    ]

    contract_price = (
        price * multiplier
    )

    minimum_leg = unit_7_round_up(

        max(

            minimum,

            minimum_notional
            / contract_price
        ),

        step
    )

    allocations = [

        unit_7_v10_decimal(

            strategy[
                "tp1_allocation_percent"
            ],

            "TP1 ALLOCATION"
        ),

        unit_7_v10_decimal(

            strategy[
                "tp2_allocation_percent"
            ],

            "TP2 ALLOCATION"
        ),

        unit_7_v10_decimal(

            strategy[
                "tp3_allocation_percent"
            ],

            "TP3 ALLOCATION"
        ),
    ]

    if sum(allocations) != Decimal("100"):

        raise ValueError(
            "UNIT 8 INVALID TP ALLOCATION"
        )

    minimum_total = max(

        minimum_leg * Decimal("2"),

        *(
            minimum_leg
            * Decimal("100")
            / allocation

            for allocation in allocations
        )
    )

    minimum_total = unit_7_round_up(

        minimum_total,

        step * Decimal("2")
    )

    margin = (
        minimum_total
        * contract_price
        / lev
    )

    return {

        "minimum_entry_quantity":
            minimum_total,

        "minimum_leg_quantity":
            minimum_leg,

        "minimum_required_margin":
            margin,

        "suggested_margin":
            unit_7_round_up(
                margin,
                Decimal("0.01")
            ),
    }


# ============================================================
# 8.10 ENTRY MARGIN ACCEPTANCE
#
# RECEIVE -> CHECK -> DECIDE -> PERSIST
# -> QUEUE NOTIFICATION
# ============================================================

def unit_8_entry_margin_decision(
    account_id,
    symbol,
    requested_margin,
    minimum_margin,
    position_flat
):

    requested = unit_7_v10_decimal(
        requested_margin,
        "REQUESTED ENTRY MARGIN"
    )

    minimum = unit_7_v10_decimal(
        minimum_margin,
        "MINIMUM ENTRY MARGIN"
    )

    db = unit_8_configuration_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        previous = db.execute("""

            SELECT

                accepted_margin,

                last_request,

                last_status,

                last_reason,

                queued_margin

            FROM entry_margin_configuration

            WHERE account_id = ?
            AND symbol = ?

        """, (

            account_id,
            symbol

        )).fetchone()

        accepted = (

            Decimal(previous[0])

            if previous
            and previous[0] is not None

            else None
        )

        requested_text = format(
            requested.normalize(), "f"
        )

        queued = None

        if (
            previous
            and previous[1] == requested_text
            and previous[2] == "ACCEPTED"
            and accepted == requested
        ):

            status = "ACCEPTED"

            reason = "PREVIOUSLY_ACCEPTED"

            message = None

        elif not position_flat:

            status = "QUEUED"

            reason = "EXISTING_POSITION"

            queued = requested

            message = (
                symbol
                + " $"
                + requested_text
                + " entry queued, position exists."
            )

        elif requested < minimum:

            status = "REJECTED"

            reason = "BELOW_EXECUTABLE_MINIMUM"

            suggested = unit_7_round_up(
                minimum,
                Decimal("0.01")
            )

            message = (
                symbol
                + " entry rejected. "
                + "Suggested acceptable minimum: $"
                + str(suggested)
            )

        else:

            status = "ACCEPTED"

            reason = "EXECUTABLE_MINIMUM_MET"

            accepted = requested

            message = (
                symbol
                + " entry accepted, $"
                + requested_text
                + " entry enabled."
            )

        duplicate_decision = bool(

            previous

            and previous[1] == requested_text

            and previous[2] == status
        )

        db.execute("""

            INSERT INTO
                entry_margin_configuration (

                account_id,
                symbol,
                accepted_margin,
                last_request,
                last_status,
                last_reason,
                queued_margin,
                updated_at
            )

            VALUES (?, ?, ?, ?, ?, ?, ?, ?)

            ON CONFLICT (
                account_id,
                symbol
            )

            DO UPDATE SET

                accepted_margin =
                    excluded.accepted_margin,

                last_request =
                    excluded.last_request,

                last_status =
                    excluded.last_status,

                last_reason =
                    excluded.last_reason,

                queued_margin =
                    excluded.queued_margin,

                updated_at =
                    excluded.updated_at

        """, (

            account_id,

            symbol,

            str(accepted)
            if accepted is not None
            else None,

            requested_text,

            status,

            reason,

            str(queued)
            if queued is not None
            else None,

            int(time.time())
        ))

        if message and not duplicate_decision:

            db.execute("""

                INSERT INTO
                    configuration_events (

                    account_id,
                    symbol,
                    event_type,
                    message,
                    created_at
                )

                VALUES (?, ?, ?, ?, ?)

            """, (

                account_id,

                symbol,

                status,

                message,

                int(time.time())
            ))

            log(
                "UNIT 8 CONFIGURATION EVENT = "
                + message
            )

        db.commit()

        return {

            "requested_margin":
                requested,

            "accepted_margin":
                accepted,

            "queued_margin":
                queued,

            "entry_margin_status":
                status,

            "entry_margin_reason":
                reason,

            "minimum_required_margin":
                minimum,

            "notification_queued":
                bool(
                    message
                    and not duplicate_decision
                ),
        }

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()


# ============================================================
# 8.11 PERSISTENT SYMBOL SWITCHING
#
# NO DEMO DIRECTORY VERIFICATION
# NO SWITCH WHILE SELECTED ACCOUNT HAS POSITIONS
# ============================================================

def unit_8_symbol_switch_db():

    path = (
        "/var/data/"
        "weex_symbol_switch.sqlite3"
    )

    os.makedirs(
        os.path.dirname(path),
        exist_ok=True
    )

    db = sqlite3.connect(
        path,
        timeout=30
    )

    db.execute("""

        CREATE TABLE IF NOT EXISTS
        symbol_switch (

            id INTEGER PRIMARY KEY
                CHECK (id = 1),

            active_market TEXT NOT NULL,

            active_demo TEXT NOT NULL,

            queued_market TEXT,

            queued_demo TEXT,

            updated_at TEXT NOT NULL
        )

    """)

    db.execute("""

        CREATE TABLE IF NOT EXISTS
        symbol_events (

            event_id INTEGER PRIMARY KEY
                AUTOINCREMENT,

            event_type TEXT NOT NULL,

            message TEXT NOT NULL,

            delivered INTEGER NOT NULL
                DEFAULT 0
        )

    """)

    db.commit()

    return db


def unit_8_demo_symbol(market_symbol):

    symbol = str(
        market_symbol
    ).strip().upper()

    if not re.fullmatch(
        r"[A-Z0-9]+USDT",
        symbol
    ):

        raise ValueError(
            "UNIT 8 INVALID MARKET SYMBOL"
        )

    return symbol[:-4] + "SUSDT"


def unit_8_symbol_switch(
    active_market,
    requested_market,
    position_flat
):

    active_market = str(
        active_market
    ).strip().upper()

    requested_market = str(
        requested_market
    ).strip().upper()

    requested_demo = unit_8_demo_symbol(
        requested_market
    )

    db = unit_8_symbol_switch_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        previous = db.execute("""

            SELECT

                active_market,

                active_demo,

                queued_market,

                queued_demo

            FROM symbol_switch

            WHERE id = 1

        """).fetchone()

        if previous:

            active_market = previous[0]

        queued_market = None
        queued_demo = None

        message = None
        status = "UNCHANGED"

        if requested_market != active_market:

            if position_flat:

                active_market = requested_market

                status = "APPLIED"

                message = (
                    requested_market
                    + " symbol enabled."
                )

            else:

                queued_market = requested_market

                queued_demo = requested_demo

                status = "QUEUED"

                if (
                    previous is None
                    or previous[2]
                        != requested_market
                ):

                    message = (
                        requested_market
                        + " symbol queued, "
                        + "position exists."
                    )

        active_demo = unit_8_demo_symbol(
            active_market
        )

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

            ON CONFLICT(id)

            DO UPDATE SET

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

            active_market,

            active_demo,

            queued_market,

            queued_demo,

            datetime.now(
                timezone.utc
            ).isoformat()
        ))

        if message:

            db.execute("""

                INSERT INTO symbol_events (

                    event_type,

                    message
                )

                VALUES (?, ?)

            """, (

                status,

                message
            ))

            log(
                "UNIT 8 SYMBOL EVENT = "
                + message
            )

        db.commit()

        return {

            "status":
                status,

            "active_market":
                active_market,

            "active_demo":
                active_demo,

            "queued_market":
                queued_market,

            "queued_demo":
                queued_demo,

            "symbol_changed":
                status == "APPLIED",
        }

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()


# ============================================================
# 8.12 INDEPENDENT ACCOUNT SNAPSHOT
#
# BALANCE FAILURE DOES NOT PREVENT
# POSITION DISCOVERY
# ============================================================

def unit_8_account_snapshot(config=None):

    context = unit_8_account_context(
        config
    )

    result = {

        "account_id":
            context["account_id"],

        "execution_environment":
            context["environment"],

        "credential_source":
            context["credential_source"],

        "asset":
            context["asset"],

        "balance_verified":
            False,

        "positions_verified":
            False,

        "available_balance":
            None,

        "account_equity":
            None,

        "open_positions":
            None,

        "open_position_count":
            None,

        "open_position_symbols":
            None,

        "position_flat":
            None,

        "balance_error":
            None,

        "position_error":
            None,
    }

    try:

        result.update(
            unit_8_account_balance(
                context
            )
        )

    except Exception as exc:

        result["balance_error"] = str(exc)

        log(
            "UNIT 8 BALANCE ERROR = "
            + str(exc)
        )

    try:

        result.update(
            unit_8_account_positions(
                context
            )
        )

    except Exception as exc:

        result["position_error"] = str(exc)

        log(
            "UNIT 8 POSITION ERROR = "
            + str(exc)
        )

    return result


# ============================================================
# 8.13 MAIN ACCOUNT AND ENTRY PREPARATION
# ============================================================

def fresh_reconstruction_unit_8(
    config,
    unit_7_result=None,
    market_snapshot=None
):

    exchange = config["exchange"]

    strategy = dict(
        config["strategy"]
    )

    sizing = (

        dict(unit_7_result)

        if isinstance(
            unit_7_result, dict
        )

        else {}
    )

    market_symbol = exchange[
        "market_symbol"
    ]

    demo_symbol = exchange[
        "demo_order_symbol"
    ]

    order_symbol = exchange[
        "order_symbol"
    ]

    output = {

        "unit_8_version":
            "UNIT8_V7_UNIVERSAL",

        "status":
            "IDLE",

        "active_mode":
            sizing.get(
                "active_mode", "NONE"
            ),

        "direction":
            sizing.get(
                "direction", "NONE"
            ),

        "signal_qualified":
            sizing.get(
                "signal_qualified"
            ) is True,

        "execution_intent":
            False,

        "trade_plan_ready":
            False,

        "trade_plan":
            None,

        "skip_reason":
            "NONE",

        "read_only":
            True,

        "symbol":
            market_symbol,

        "demo_symbol":
            demo_symbol,

        "order_symbol":
            order_symbol,

        "execution_environment":
            config["execution_environment"],

        "entry_margin_status":
            "PENDING",

        "minimum_required_margin":
            None,

        "contract_specifications":
            None,

        "symbol_switch_result":
            None,

        "exchange_write":
            False,

        "trade_authorized":
            False,

        "order_payload_created":
            False,
    }

    def finish(status, reason):

        output["status"] = status

        output["skip_reason"] = reason

        report = {

            "MARKET SYMBOL":
                market_symbol,

            "DEMO ORDER SYMBOL":
                demo_symbol,

            "ACTIVE ORDER SYMBOL":
                order_symbol,

            "EXECUTION ENVIRONMENT":
                output[
                    "execution_environment"
                ],

            "CREDENTIAL SOURCE":
                output.get(
                    "credential_source"
                ),

            "RENDER LONG LEVERAGE":
                output.get(
                    "long_leverage"
                ),

            "RENDER SHORT LEVERAGE":
                output.get(
                    "short_leverage"
                ),

            "BALANCE VERIFIED":
                output.get(
                    "balance_verified"
                ),

            "AVAILABLE "
            + str(
                output.get("asset", "")
            ):
                output.get(
                    "available_balance"
                ),

            "ACCOUNT EQUITY":
                output.get(
                    "account_equity"
                ),

            "ACCOUNT-WIDE OPEN POSITIONS":
                output.get(
                    "open_position_count"
                ),

            "OPEN POSITION SYMBOLS":
                output.get(
                    "open_position_symbols"
                ),

            "POSITION FLAT":
                output.get(
                    "position_flat"
                ),

            "ENTRY MARGIN STATUS":
                output.get(
                    "entry_margin_status"
                ),

            "MINIMUM REQUIRED MARGIN":
                output.get(
                    "minimum_required_margin"
                ),

            "TRADE PLAN READY":
                output[
                    "trade_plan_ready"
                ],

            "STATUS":
                status,

            "REASON":
                reason,
        }

        for key, value in report.items():

            log(
                "UNIT 8 "
                + key
                + " = "
                + str(value)
            )

        return output

    # --------------------------------------------------------
    # ACCOUNT DISCOVERY ALWAYS FIRST
    # --------------------------------------------------------

    try:

        account = unit_8_account_snapshot(
            config
        )

        output.update(account)

    except Exception as exc:

        return finish(

            "UNAVAILABLE",

            "ACCOUNT_CONTEXT_ERROR: "
            + str(exc)
        )

    # --------------------------------------------------------
    # FIXED LEVERAGE
    # --------------------------------------------------------

    try:

        long_leverage, short_leverage = (
            unit_8_v6_render_leverage()
        )

        output["long_leverage"] = float(
            long_leverage
        )

        output["short_leverage"] = float(
            short_leverage
        )

        output[
            "weex_demo_long_leverage"
        ] = float(long_leverage)

        output[
            "weex_demo_short_leverage"
        ] = float(short_leverage)

    except Exception as exc:

        return finish(

            "IDLE",

            "RENDER_LEVERAGE_ERROR: "
            + str(exc)
        )

    # --------------------------------------------------------
    # SYMBOL SWITCHING
    # --------------------------------------------------------

    if account["positions_verified"]:

        requested_market = os.getenv(

            "WEEX_SYMBOL",

            market_symbol

        ).strip().upper()

        try:

            switch = unit_8_symbol_switch(

                market_symbol,

                requested_market,

                account["position_flat"]
            )

            output[
                "symbol_switch_result"
            ] = switch

            if (
                switch["active_market"]
                != market_symbol
            ):

                return finish(

                    "IDLE",

                    "SYMBOL_SWITCH_REQUIRES_NEW_SCAN"
                )

        except Exception as exc:

            return finish(

                "IDLE",

                "SYMBOL_SWITCH_ERROR: "
                + str(exc)
            )

    # --------------------------------------------------------
    # DYNAMIC CONTRACT SPECIFICATIONS
    # --------------------------------------------------------

    try:

        specifications = (
            unit_8_contract_specifications(
                market_symbol
            )
        )

        output[
            "contract_specifications"
        ] = specifications

    except Exception as exc:

        return finish(

            "IDLE",

            "CONTRACT_SPECIFICATION_ERROR: "
            + str(exc)
        )

    # --------------------------------------------------------
    # CURRENT MARK PRICE
    # --------------------------------------------------------

    try:

        snapshot = market_snapshot

        if (

            not isinstance(snapshot, dict)

            or snapshot.get("symbol")
                != market_symbol

            or abs(

                time.time() * 1000

                - int(
                    snapshot.get(
                        "exchange_time_ms", 0
                    )
                )

            ) > 15000
        ):

            snapshot = weex_mark_price(
                market_symbol
            )

        price = unit_7_v10_decimal(

            snapshot["price"],

            "MARK PRICE"
        )

        output["live_mark_price"] = float(
            price
        )

    except Exception as exc:

        return finish(

            "IDLE",

            "MARK_PRICE_ERROR: "
            + str(exc)
        )

    # --------------------------------------------------------
    # ENTRY MARGIN ACCEPTANCE
    #
    # BOTH DIRECTIONS CONSIDERED
    # --------------------------------------------------------

    try:

        long_minimum = (
            unit_8_minimum_entry_margin(

                specifications,

                price,

                long_leverage,

                strategy
            )
        )

        short_minimum = (
            unit_8_minimum_entry_margin(

                specifications,

                price,

                short_leverage,

                strategy
            )
        )

        minimum_margin = max(

            long_minimum[
                "minimum_required_margin"
            ],

            short_minimum[
                "minimum_required_margin"
            ]
        )

        output[
            "minimum_required_margin"
        ] = float(minimum_margin)

        if not account[
            "positions_verified"
        ]:

            return finish(

                "IDLE",

                "POSITION_STATE_UNAVAILABLE"
            )

        requested_margin = os.getenv(

            "INITIAL_ENTRY_MARGIN_USDT",

            str(
                strategy["initial_fixed_usdt"]
            )
        )

        decision = (
            unit_8_entry_margin_decision(

                account["account_id"],

                market_symbol,

                requested_margin,

                minimum_margin,

                account["position_flat"]
            )
        )

        output.update(decision)

    except Exception as exc:

        return finish(

            "IDLE",

            "ENTRY_MARGIN_ERROR: "
            + str(exc)
        )

    # --------------------------------------------------------
    # NEW E0 ENTRY REQUIREMENTS ONLY
    #
    # NONE OF THESE RETURNS DISABLE
    # EXISTING POSITION MANAGEMENT
    # --------------------------------------------------------

    if not account["position_flat"]:

        return finish(

            "IDLE",

            "EXISTING_POSITION"
        )

    if decision[
        "entry_margin_status"
    ] != "ACCEPTED":

        return finish(

            "IDLE",

            "ENTRY_MARGIN_"
            + decision[
                "entry_margin_status"
            ]
        )

    if sizing.get(
        "execution_intent"
    ) is not True:

        return finish(

            "IDLE",

            "NO_QUALIFIED_ENTRY_SIGNAL"
        )

    if sizing.get(
        "symbol"
    ) != market_symbol:

        return finish(

            "IDLE",

            "SIGNAL_SYMBOL_MISMATCH"
        )

    direction = sizing.get(
        "direction"
    )

    if direction not in (
        "LONG", "SHORT"
    ):

        return finish(

            "IDLE",

            "ENTRY_DIRECTION_UNAVAILABLE"
        )

    if not account["balance_verified"]:

        return finish(

            "IDLE",

            "ENTRY_BALANCE_UNAVAILABLE"
        )

    available = account[
        "available_balance"
    ]

    equity = account[
        "account_equity"
    ]

    if equity is None:

        return finish(

            "IDLE",

            "ENTRY_EQUITY_UNAVAILABLE"
        )

    margin = decision[
        "accepted_margin"
    ]

    if margin is None:

        return finish(

            "IDLE",

            "ACCEPTED_MARGIN_UNAVAILABLE"
        )

    if margin < minimum_margin:

        return finish(

            "IDLE",

            "ACCEPTED_MARGIN_BELOW_CURRENT_MINIMUM"
        )

    leverage = (

        long_leverage

        if direction == "LONG"

        else short_leverage
    )

    cap = unit_7_v10_decimal(

        strategy["exposure_cap_percent"],

        "EXPOSURE CAP"
    )

    exposure_budget = (
        equity * cap / Decimal("100")
    )

    if margin > exposure_budget:

        return finish(

            "IDLE",

            "ENTRY_EXCEEDS_EXPOSURE_CAP"
        )

    if margin > available:

        return finish(

            "IDLE",

            "INSUFFICIENT_ENTRY_FUNDS"
        )

    # --------------------------------------------------------
    # SYMMETRICAL EXECUTABLE QUANTITY
    # --------------------------------------------------------

    quantity_result = (
        unit_7_calculate_quantity(

            margin_usdt=margin,

            leverage=leverage,

            mark_price=price,

            quantity_step=specifications[
                "quantity_step"
            ],

            minimum_quantity=specifications[
                "minimum_quantity"
            ],

            contract_multiplier=specifications[
                "contract_multiplier"
            ],

            minimum_notional=specifications[
                "minimum_notional"
            ],

            symmetrical=True
        )
    )

    quantity = quantity_result[
        "quantity"
    ]

    selected_minimum = (

        long_minimum

        if direction == "LONG"

        else short_minimum
    )

    if (

        not quantity_result[
            "minimum_quantity_pass"
        ]

        or quantity < selected_minimum[
            "minimum_entry_quantity"
        ]
    ):

        return finish(

            "IDLE",

            "ENTRY_QUANTITY_BELOW_MINIMUM"
        )

    estimated_margin = quantity_result[
        "estimated_margin_usdt"
    ]

    if estimated_margin > margin:

        return finish(

            "IDLE",

            "QUANTITY_EXCEEDS_ACCEPTED_MARGIN"
        )

    # --------------------------------------------------------
    # ESTIMATED ENTRY FEE
    # --------------------------------------------------------

    fee_rate = specifications[
        "taker_fee_rate"
    ]

    if fee_rate is None:

        fee_rate = Decimal(

            str(

                config["qualification"]["scalp"][
                    "estimated_taker_fee_percent"
                ]
            )

        ) / Decimal("100")

    estimated_entry_fee = (

        quantity_result["notional_usdt"]

        * fee_rate
    )

    if (
        estimated_margin
        + estimated_entry_fee
        > available
    ):

        return finish(

            "IDLE",

            "ENTRY_MARGIN_AND_FEE_EXCEED_BALANCE"
        )

    # ========================================================
    # 8.14 COMPLETE UNIT 9 TRADE PLAN
    # ========================================================

    position_sizing = {

        "asset":
            account["asset"],

        "available_balance":
            float(available),

        "account_equity":
            float(equity),

        "initial_margin_percent":
            sizing.get(
                "initial_margin_percent"
            ),

        "margin_allocation":
            float(margin),

        "estimated_margin":
            float(estimated_margin),

        "estimated_entry_fee":
            float(estimated_entry_fee),

        "leverage_target":
            float(leverage),

        "live_mark_price":
            float(price),

        "raw_quantity":
            float(
                quantity_result[
                    "raw_quantity"
                ]
            ),

        "quantity":
            float(quantity),

        "quantity_text":
            format(quantity, "f"),

        "quantity_step":
            float(
                specifications[
                    "quantity_step"
                ]
            ),

        "minimum_quantity":
            float(
                specifications[
                    "minimum_quantity"
                ]
            ),

        "price_step":
            float(
                specifications[
                    "price_step"
                ]
            ),

        "quantity_precision":
            specifications[
                "quantity_precision"
            ],

        "price_precision":
            specifications[
                "price_precision"
            ],

        "contract_multiplier":
            float(
                specifications[
                    "contract_multiplier"
                ]
            ),

        "contract_value":
            float(
                specifications[
                    "contract_value"
                ]
            ),

        "position_sizing_performed":
            True,

        "quantity_calculated":
            True,

        "symmetrical":
            True,

        "leverage_source":
            "FIXED_RENDER_SETTING",

        "long_leverage":
            float(long_leverage),

        "short_leverage":
            float(short_leverage),

        "exposure_cap_percent":
            float(cap),

        "exposure_budget":
            float(exposure_budget),

        "max_backups":
            5,

        "backup_margin_percent":
            strategy[
                "backup_margin_percent"
            ],

        "backup_sizing_mode":
            "PERCENT_AVAILABLE_BALANCE",

        "backup_margin_reserved":
            False,

        "read_only":
            True,
    }

    trade_plan = {

        "account_id":
            account["account_id"],

        "symbol":
            market_symbol,

        "order_symbol":
            order_symbol,

        "active_mode":
            sizing["active_mode"],

        "direction":
            direction,

        "quantity":
            float(quantity),

        "quantity_text":
            format(quantity, "f"),

        "position_sizing":
            position_sizing,

        "execution_environment":
            config["execution_environment"],

        "signal_reference_time_ms":
            sizing.get(
                "signal_reference_time_ms"
            ),
    }

    output.update({

        "execution_intent":
            True,

        "trade_plan_ready":
            True,

        "trade_plan":
            trade_plan,
    })

    return finish(

        "READY",

        "TRADE_PLAN_PREPARED"
    )


# ============================================================
# 8.15 INDEPENDENT STARTUP EXECUTION
# ============================================================

FRESH_UNIT_8_VALIDATION_READY = False

FRESH_UNIT_8_OPTIMIZATION_READY = False

FRESH_RECONSTRUCTION_ACCOUNT_CANDIDATE = None

FRESH_RECONSTRUCTION_UNIT_8_RESULT = None

FRESH_RECONSTRUCTION_SYMBOL_SWITCH_RESULT = None

try:

    FRESH_RECONSTRUCTION_ACCOUNT_CANDIDATE = (

        fresh_reconstruction_unit_8(

            FRESH_RECONSTRUCTION_CONFIG,

            FRESH_RECONSTRUCTION_SIZING_CANDIDATE,

            FRESH_RECONSTRUCTION_MARKET_SNAPSHOT
        )
    )

    FRESH_RECONSTRUCTION_UNIT_8_RESULT = (

        FRESH_RECONSTRUCTION_ACCOUNT_CANDIDATE
    )

    FRESH_RECONSTRUCTION_SYMBOL_SWITCH_RESULT = (

        FRESH_RECONSTRUCTION_ACCOUNT_CANDIDATE.get(
            "symbol_switch_result"
        )
    )

    FRESH_UNIT_8_OPTIMIZATION_READY = (

        FRESH_RECONSTRUCTION_ACCOUNT_CANDIDATE.get(
            "positions_verified"
        ) is True
    )

    log(

        "UNIT 8 INITIALIZATION = "

        + (

            "PASS"

            if FRESH_UNIT_8_OPTIMIZATION_READY

            else "ACCOUNT DATA UNAVAILABLE"
        )
    )

except Exception as exc:

    log(
        "UNIT 8 INITIALIZATION ERROR = "
        + str(exc)
    )

    log(
        "UNIT 8 STATUS = UNAVAILABLE"
    )


# ============================================================
# END COMPLETE LEAN UNIT 8
# UNIT 9 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE LEAN UNIT 9
# UNIVERSAL ENTRY PREPARATION
# ACCEPTED ENTRY MARGIN HANDOVER
# CONSECUTIVE SIGNAL CONFIRMATION
# FIXED RENDER LEVERAGE
# DEMO AND LIVE CASH COMPATIBLE
# ZERO INDENTATION
# ============================================================


# ============================================================
# 9.1 INDEPENDENT SIGNAL CONFIRMATION STATE
#
# NEW ENTRY SIGNALS ONLY
# NO EXISTING POSITION MANAGEMENT DEPENDENCY
# ============================================================

UNIT_9_CONFIRMATION_STATE = {}

UNIT_9_CONFIRMATION_LOCK = threading.RLock()


def unit_9_reset_confirmations(account_id=None):

    with UNIT_9_CONFIRMATION_LOCK:

        if account_id is None:

            UNIT_9_CONFIRMATION_STATE.clear()

        else:

            UNIT_9_CONFIRMATION_STATE.pop(
                account_id, None
            )


# ============================================================
# 9.2 CONSECUTIVE SIGNAL CONFIRMATION
#
# SAME ACCOUNT
# SAME ENVIRONMENT
# SAME SYMBOL
# SAME STRATEGY
# SAME DIRECTION
#
# REPEATED SNAPSHOT DOES NOT INCREASE COUNT
# ============================================================

def unit_9_confirm_signal(
    account_id,
    environment,
    symbol,
    mode,
    direction,
    reference_time_ms,
    required_confirmations,
    expiry_seconds
):

    now_ms = int(time.time() * 1000)

    reference_time_ms = int(
        reference_time_ms
    )

    required = int(
        required_confirmations
    )

    expiry_ms = int(
        float(expiry_seconds) * 1000
    )

    if required < 1 or expiry_ms <= 0:

        raise ValueError(
            "UNIT 9 INVALID CONFIRMATION SETTINGS"
        )

    identity = (

        environment,

        symbol,

        mode,

        direction,
    )

    with UNIT_9_CONFIRMATION_LOCK:

        if not (
            -15000
            <= now_ms - reference_time_ms
            <= expiry_ms
        ):

            UNIT_9_CONFIRMATION_STATE.pop(
                account_id, None
            )

            return {

                "confirmations": 0,

                "required_confirmations":
                    required,

                "confirmation_pass": False,

                "reason":
                    "SIGNAL_EXPIRED",
            }

        previous = (
            UNIT_9_CONFIRMATION_STATE.get(
                account_id
            )
        )

        reset_required = (

            previous is None

            or previous["identity"] != identity

            or now_ms
                - previous["last_seen_ms"]
                > expiry_ms

            or reference_time_ms
                < previous["reference_time_ms"]
        )

        if reset_required:

            state = {

                "identity":
                    identity,

                "confirmations":
                    1,

                "reference_time_ms":
                    reference_time_ms,

                "first_seen_ms":
                    now_ms,

                "last_seen_ms":
                    now_ms,
            }

        else:

            state = dict(previous)

            if (
                reference_time_ms
                > previous["reference_time_ms"]
            ):

                state["confirmations"] = min(

                    previous["confirmations"] + 1,

                    required
                )

                state["reference_time_ms"] = (
                    reference_time_ms
                )

                state["last_seen_ms"] = now_ms

        UNIT_9_CONFIRMATION_STATE[
            account_id
        ] = state

        passed = (
            state["confirmations"] >= required
        )

        return {

            "confirmations":
                state["confirmations"],

            "required_confirmations":
                required,

            "confirmation_pass":
                passed,

            "reference_time_ms":
                reference_time_ms,

            "first_seen_ms":
                state["first_seen_ms"],

            "reason":
                "CONFIRMATIONS_COMPLETE"
                if passed
                else "AWAITING_CONFIRMATIONS",
        }


# ============================================================
# 9.3 ACCEPTED ENTRY MARGIN
#
# UNIT 8 IS THE CONFIGURATION AUTHORITY
# NO SECOND RENDER ACCEPTANCE DECISION
# ============================================================

def unit_9_accepted_entry_margin(
    unit_8_result
):

    accepted = unit_8_result.get(
        "accepted_margin"
    )

    if accepted is None:

        return None

    return unit_7_v10_decimal(

        accepted,

        "ACCEPTED ENTRY MARGIN"
    )


# ============================================================
# 9.4 MAIN ENTRY PREPARATION
# ============================================================

def fresh_reconstruction_unit_9(
    config,
    unit_8_result
):

    exchange = config["exchange"]

    strategy = dict(
        config["strategy"]
    )

    common = dict(
        config["qualification"]["common"]
    )

    market_symbol = exchange[
        "market_symbol"
    ]

    order_symbol = exchange[
        "order_symbol"
    ]

    environment = config[
        "execution_environment"
    ]

    upstream = (

        dict(unit_8_result)

        if isinstance(
            unit_8_result, dict
        )

        else {}
    )

    account_id = upstream.get(
        "account_id"
    )

    mode = upstream.get(
        "active_mode", "NONE"
    )

    direction = upstream.get(
        "direction", "NONE"
    )

    qualified = (

        upstream.get(
            "signal_qualified"
        ) is True
    )

    # --------------------------------------------------------
    # CONFIRMATION CONFIGURATION
    # --------------------------------------------------------

    confirmation_setting = strategy.get(

        "mode_confirmations",

        common.get(
            "mode_confirmations", 3
        )
    )

    required_confirmations = int(
        confirmation_setting
    )

    signal_expiry = float(

        strategy.get(

            "signal_expiry_seconds",

            common.get(
                "candidate_expiry_seconds",
                120
            )
        )
    )

    # ========================================================
    # 9.5 ORIGINAL UNIT 10 HANDOVER CONTRACT
    # ========================================================

    result = {

        "unit_9_version":
            "UNIT9_V5_UNIVERSAL",

        "status":
            "IDLE",

        "symbol":
            market_symbol,

        "order_symbol":
            order_symbol,

        "account_id":
            account_id,

        "execution_environment":
            environment,

        "active_mode":
            mode,

        "direction":
            direction,

        "signal_qualified":
            qualified,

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

        "skip_reason":
            "NONE",

        "order_payload_created":
            False,

        "tp_execution_requested":
            False,

        "sl_execution_requested":
            False,

        "entry_margin_usdt":
            None,

        "entry_margin_source":
            "UNIT8_ACCEPTED_CONFIGURATION",

        "entry_margin_status":
            upstream.get(
                "entry_margin_status",
                "UNAVAILABLE"
            ),

        "entry_margin_verified":
            False,

        "minimum_required_margin":
            upstream.get(
                "minimum_required_margin"
            ),

        "quantity":
            None,

        "quantity_text":
            None,

        "selected_leverage":
            None,

        "leverage_source":
            "FIXED_RENDER_SETTING",

        "exchange_leverage_verified":
            False,

        "confirmation_count":
            0,

        "confirmations_required":
            required_confirmations,

        "confirmation_pass":
            False,

        "signal_expiry_seconds":
            signal_expiry,

        "signal_reference_time_ms":
            None,

        "margin_budget_prechecked":
            False,

        "margin_budget_fresh_verified":
            False,

        "position_flat":
            upstream.get(
                "position_flat"
            ),

        "max_backups":
            5,

        "backup_sizing_mode":
            "PERCENT_AVAILABLE_BALANCE",

        "backup_margin_reserved":
            False,

        "trade_authorized":
            False,

        "exchange_write":
            False,

        "read_only":
            True,
    }

    # ========================================================
    # 9.6 CONCISE REPORTING
    # ========================================================

    def finish(
        status,
        reason,
        reset=False
    ):

        if reset and account_id:

            unit_9_reset_confirmations(
                account_id
            )

        result["status"] = status

        result["skip_reason"] = str(
            reason
        )

        report = {

            "MARKET SYMBOL":
                market_symbol,

            "ACTIVE ORDER SYMBOL":
                order_symbol,

            "EXECUTION ENVIRONMENT":
                environment,

            "ACTIVE MODE":
                result["active_mode"],

            "DIRECTION":
                result["direction"],

            "ENTRY MARGIN":
                result["entry_margin_usdt"],

            "ENTRY MARGIN SOURCE":
                result["entry_margin_source"],

            "ENTRY MARGIN STATUS":
                result["entry_margin_status"],

            "MINIMUM REQUIRED MARGIN":
                result["minimum_required_margin"],

            "QUANTITY":
                result["quantity_text"],

            "RENDER LEVERAGE":
                result["selected_leverage"],

            "SIGNAL CONFIRMATIONS":
                str(
                    result["confirmation_count"]
                )
                + " / "
                + str(
                    required_confirmations
                ),

            "CONFIRMATION PASS":
                result["confirmation_pass"],

            "MAX BACKUPS":
                5,

            "BACKUP MULTIPLIERS":
                "NONE",

            "BACKUP MARGIN RESERVED":
                False,

            "EXECUTION READY":
                result["execution_ready"],

            "TRADE AUTHORIZED":
                False,

            "ORDER PAYLOAD CREATED":
                False,

            "EXCHANGE WRITE":
                "NONE",

            "STATUS":
                status,

            "SKIP REASON":
                reason,
        }

        for key, value in report.items():

            log(

                "UNIT 9 "

                + key

                + " = "

                + str(value)
            )

        return result

    # ========================================================
    # 9.7 RETAIN ACCEPTED ENTRY CONFIGURATION
    # EVEN WHEN NO NEW SIGNAL EXISTS
    # ========================================================

    try:

        accepted_margin = (
            unit_9_accepted_entry_margin(
                upstream
            )
        )

        if accepted_margin is not None:

            result[
                "entry_margin_usdt"
            ] = str(accepted_margin)

    except Exception as exc:

        return finish(

            "IDLE",

            "ACCEPTED_MARGIN_INVALID: "
            + str(exc),

            reset=True
        )

    # ========================================================
    # 9.8 NORMAL IDLE HANDOVER
    #
    # NO UNIT 8 VERSION RESTRICTION
    # NO DEMO-ONLY RESTRICTION
    # ========================================================

    if not upstream:

        return finish(

            "IDLE",

            "UNIT_8_RESULT_UNAVAILABLE",

            reset=True
        )

    if upstream.get("status") != "READY":

        return finish(

            "IDLE",

            upstream.get(
                "skip_reason",
                "UNIT_8_NOT_READY"
            ),

            reset=True
        )

    if (

        upstream.get(
            "execution_intent"
        ) is not True

        or upstream.get(
            "trade_plan_ready"
        ) is not True

        or not qualified
    ):

        return finish(

            "IDLE",

            "NO_PREPARED_ENTRY_SIGNAL",

            reset=True
        )

    # ========================================================
    # 9.9 ENTRY PLAN HANDOVER
    # ========================================================

    plan = upstream.get(
        "trade_plan"
    )

    if not isinstance(plan, dict):

        return finish(

            "IDLE",

            "TRADE_PLAN_UNAVAILABLE",

            reset=True
        )

    sizing = plan.get(
        "position_sizing"
    )

    if not isinstance(sizing, dict):

        return finish(

            "IDLE",

            "POSITION_SIZING_UNAVAILABLE",

            reset=True
        )

    # --------------------------------------------------------
    # ESSENTIAL ENTRY IDENTITY
    # NOT AN EXCHANGE VERIFICATION GATE
    # --------------------------------------------------------

    if (

        not account_id

        or plan.get("account_id")
            != account_id

        or plan.get("symbol")
            != market_symbol

        or plan.get("order_symbol")
            != order_symbol

        or plan.get("execution_environment")
            != environment

        or plan.get("active_mode")
            != mode

        or plan.get("direction")
            != direction

        or mode not in (
            "BREAKOUT",
            "STRUCTURE",
            "SCALP"
        )

        or direction not in (
            "LONG",
            "SHORT"
        )
    ):

        return finish(

            "IDLE",

            "ENTRY_PLAN_IDENTITY_MISMATCH",

            reset=True
        )

    # ========================================================
    # 9.10 PRESERVE EXACT UNIT 8 QUANTITY
    #
    # NO RESIZING
    # NO FIXED QUANTITY PRECISION
    # NO FIXED CONTRACT MULTIPLIER
    # NO HARDCODED SYMBOL
    # ========================================================

    try:

        quantity = unit_7_v10_decimal(

            plan.get("quantity_text"),

            "ENTRY QUANTITY"
        )

        leverage = unit_7_v10_decimal(

            sizing.get("leverage_target"),

            "SELECTED LEVERAGE"
        )

        if accepted_margin is None:

            raise ValueError(
                "ACCEPTED_MARGIN_UNAVAILABLE"
            )

    except Exception as exc:

        return finish(

            "IDLE",

            "ENTRY_PLAN_NUMERIC_ERROR: "
            + str(exc),

            reset=True
        )

    result.update({

        "entry_margin_verified":
            True,

        "quantity":
            float(quantity),

        "quantity_text":
            format(quantity, "f"),

        "selected_leverage":
            float(leverage),

        "margin_budget_prechecked":
            True,
    })

    # ========================================================
    # 9.11 CONSECUTIVE SIGNAL CONFIRMATIONS
    #
    # COUNT FRESH MARKET SNAPSHOTS ONLY
    # ========================================================

    reference_time = plan.get(
        "signal_reference_time_ms"
    )

    if reference_time is None:

        return finish(

            "IDLE",

            "SIGNAL_REFERENCE_UNAVAILABLE",

            reset=True
        )

    try:

        confirmation = unit_9_confirm_signal(

            account_id=account_id,

            environment=environment,

            symbol=market_symbol,

            mode=mode,

            direction=direction,

            reference_time_ms=reference_time,

            required_confirmations=(
                required_confirmations
            ),

            expiry_seconds=signal_expiry
        )

    except Exception as exc:

        return finish(

            "IDLE",

            "CONFIRMATION_ERROR: "
            + str(exc),

            reset=True
        )

    result.update({

        "confirmation_count":

            confirmation[
                "confirmations"
            ],

        "confirmations_required":

            confirmation[
                "required_confirmations"
            ],

        "confirmation_pass":

            confirmation[
                "confirmation_pass"
            ],

        "signal_reference_time_ms":

            int(reference_time),
    })

    if not confirmation[
        "confirmation_pass"
    ]:

        return finish(

            "IDLE",

            confirmation["reason"]
        )

    # ========================================================
    # 9.12 COMPLETE UNIT 10 EXECUTION CANDIDATE
    #
    # NO ORDER SUBMISSION
    # NO BOT_MODE ADMISSION HERE
    # NO BACKUP EXECUTION HERE
    # ========================================================

    execution_candidate = {

        "account_id":
            account_id,

        "symbol":
            market_symbol,

        "order_symbol":
            order_symbol,

        "active_mode":
            mode,

        "direction":
            direction,

        "trade_plan":
            plan,

        "execution_environment":
            environment,

        "quantity_text":
            format(quantity, "f"),

        "entry_margin_usdt":
            str(accepted_margin),

        "selected_leverage":
            float(leverage),

        "confirmation_count":

            confirmation[
                "confirmations"
            ],

        "confirmations_required":

            confirmation[
                "required_confirmations"
            ],

        "signal_reference_time_ms":
            int(reference_time),

        "signal_expiry_seconds":
            signal_expiry,
    }

    result.update({

        "status":
            "READY",

        "active_mode":
            mode,

        "direction":
            direction,

        "signal_qualified":
            True,

        "execution_intent":
            True,

        "trade_plan_ready":
            True,

        "trade_plan":
            plan,

        "execution_ready":
            True,

        "execution_candidate":
            execution_candidate,

        "skip_reason":
            "NONE",

        "trade_authorized":
            False,

        "exchange_write":
            False,
    })

    return finish(

        "READY",

        "NONE"
    )


# ============================================================
# 9.13 INDEPENDENT STARTUP EXECUTION
# ============================================================

FRESH_UNIT_9_VALIDATION_READY = False

FRESH_UNIT_9_OPTIMIZATION_READY = False

FRESH_RECONSTRUCTION_UNIT_9_RESULT = None

try:

    FRESH_RECONSTRUCTION_UNIT_9_RESULT = (

        fresh_reconstruction_unit_9(

            FRESH_RECONSTRUCTION_CONFIG,

            FRESH_RECONSTRUCTION_UNIT_8_RESULT
        )
    )

    FRESH_UNIT_9_OPTIMIZATION_READY = True

    log(
        "UNIT 9 INITIALIZATION = PASS"
    )

except Exception as exc:

    log(

        "UNIT 9 INITIALIZATION ERROR = "

        + str(exc)
    )

    log(
        "UNIT 9 STATUS = UNAVAILABLE"
    )


# ============================================================
# END COMPLETE LEAN UNIT 9
# UNIT 10 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE LEAN UNIT 10
# UNIVERSAL EXECUTION BOUNDARY
# UNIT 9 -> UNIT 10 -> UNIT 11
# DEMO AND LIVE CASH COMPATIBLE
# ORIGINAL 19-FIELD HANDOVER PRESERVED
# ZERO INDENTATION
# ============================================================


# ============================================================
# 10.1 MAIN EXECUTION BOUNDARY
# ============================================================

def fresh_reconstruction_unit_10(
    config,
    unit_9_result
):

    exchange = config["exchange"]

    market_symbol = exchange["market_symbol"]

    demo_symbol = exchange["demo_order_symbol"]

    order_symbol = exchange["order_symbol"]

    environment = config["execution_environment"]

    upstream = (
        unit_9_result
        if isinstance(unit_9_result, dict)
        else {}
    )

    mode = upstream.get(
        "active_mode", "NONE"
    )

    direction = upstream.get(
        "direction", "NONE"
    )

    qualified = (
        upstream.get("signal_qualified") is True
    )

    # ========================================================
    # 10.2 ORIGINAL 19-FIELD UNIT 11 HANDOVER
    #
    # LEGACY DEMO FIELD NAMES RETAINED
    # FOR DOWNSTREAM INTERFACE COMPATIBILITY
    # ========================================================

    result = {

        "status":
            "IDLE",

        "active_mode":
            mode,

        "direction":
            direction,

        "signal_qualified":
            qualified,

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
    }

    # ========================================================
    # 10.3 UNIVERSAL ENVIRONMENT HANDOVER
    # ========================================================

    result.update({

        "unit_10_version":
            "UNIT10_V4_UNIVERSAL",

        "symbol":
            market_symbol,

        "demo_order_symbol":
            demo_symbol,

        "order_symbol":
            order_symbol,

        "execution_environment":
            environment,

        "account_id":
            upstream.get("account_id"),

        "execution_boundary_ready":
            False,

        "submission_instruction":
            None,

        "trade_authorized":
            False,

        "exchange_write":
            False,
    })

    # ========================================================
    # 10.4 CONCISE RENDER REPORT
    # ========================================================

    def finish(status, reason):

        result["status"] = status

        result["skip_reason"] = str(reason)

        report = {

            "MARKET SYMBOL":
                market_symbol,

            "DEMO ORDER SYMBOL":
                demo_symbol,

            "ACTIVE ORDER SYMBOL":
                order_symbol,

            "EXECUTION ENVIRONMENT":
                environment,

            "ACTIVE MODE":
                result["active_mode"],

            "DIRECTION":
                result["direction"],

            "SIGNAL QUALIFIED":
                result["signal_qualified"],

            "ENTRY MARGIN PRESERVED":
                upstream.get(
                    "entry_margin_usdt"
                ),

            "ENTRY MARGIN SOURCE":
                upstream.get(
                    "entry_margin_source"
                ),

            "LEVERAGE PRESERVED":
                upstream.get(
                    "selected_leverage"
                ),

            "QUANTITY PRESERVED":
                upstream.get(
                    "quantity_text"
                ),

            "SIGNAL CONFIRMATIONS":
                str(
                    upstream.get(
                        "confirmation_count", 0
                    )
                )
                + " / "
                + str(
                    upstream.get(
                        "confirmations_required", 3
                    )
                ),

            "EXECUTION READY":
                result["execution_ready"],

            "EXECUTION BOUNDARY READY":
                result["execution_boundary_ready"],

            "DEMO BOUNDARY READY":
                result["demo_boundary_ready"],

            "ORDER PAYLOAD CREATED":
                False,

            "DEMO SUBMISSION REQUESTED":
                False,

            "REAL SUBMISSION REQUESTED":
                False,

            "TRADE AUTHORIZED":
                False,

            "EXCHANGE WRITE":
                "NONE",

            "STATUS":
                status,

            "SKIP REASON":
                reason,
        }

        for key, value in report.items():

            log(
                "UNIT 10 "
                + key
                + " = "
                + str(value)
            )

        return result

    # ========================================================
    # 10.5 NORMAL IDLE HANDOVER
    #
    # NO EXCEPTION FOR ABSENCE OF ENTRY SIGNAL
    # NO UNIT 9 VERSION RESTRICTION
    # ========================================================

    if not upstream:

        return finish(
            "IDLE",
            "UNIT_9_RESULT_UNAVAILABLE"
        )

    if upstream.get("status") != "READY":

        return finish(

            "IDLE",

            upstream.get(
                "skip_reason",
                "UNIT_9_NOT_READY"
            )
        )

    if upstream.get("execution_ready") is not True:

        return finish(
            "IDLE",
            "ENTRY_PREPARATION_NOT_READY"
        )

    # ========================================================
    # 10.6 DIRECT UNIT 9 HANDOVER
    #
    # PRESERVE ORIGINAL PLAN AND CANDIDATE
    # NO QUANTITY RECALCULATION
    # NO ENTRY MARGIN RECALCULATION
    # NO LEVERAGE RECALCULATION
    # ========================================================

    plan = upstream.get("trade_plan")

    candidate = upstream.get(
        "execution_candidate"
    )

    if not isinstance(plan, dict):

        return finish(
            "IDLE",
            "TRADE_PLAN_UNAVAILABLE"
        )

    if not isinstance(candidate, dict):

        return finish(
            "IDLE",
            "EXECUTION_CANDIDATE_UNAVAILABLE"
        )

    # --------------------------------------------------------
    # ESSENTIAL ORDER IDENTITY
    #
    # PREVENT CROSS-SYMBOL OR CROSS-ACCOUNT HANDOVER
    # NO EXCHANGE DIRECTORY VERIFICATION
    # --------------------------------------------------------

    account_id = upstream.get("account_id")

    if (

        not account_id

        or plan.get("account_id")
            != account_id

        or candidate.get("account_id")
            != account_id

        or plan.get("symbol")
            != market_symbol

        or candidate.get("symbol")
            != market_symbol

        or plan.get("order_symbol")
            != order_symbol

        or candidate.get("order_symbol")
            != order_symbol

        or plan.get("execution_environment")
            != environment

        or candidate.get("execution_environment")
            != environment

        or plan.get("direction")
            != direction

        or candidate.get("direction")
            != direction

        or plan.get("active_mode")
            != mode

        or candidate.get("active_mode")
            != mode
    ):

        return finish(
            "IDLE",
            "ENTRY_IDENTITY_MISMATCH"
        )

    # ========================================================
    # 10.7 UNIVERSAL SUBMISSION INSTRUCTION
    #
    # INTERNAL HANDOVER ONLY
    # NOT AN EXCHANGE ORDER PAYLOAD
    # NO HARDCODED MARKET SYMBOL
    # NO HARDCODED DEMO SYMBOL
    # ========================================================

    instruction = {

        "exchange":
            exchange.get("name", "WEEX"),

        "api_version":
            exchange.get("api_version", "V3"),

        "execution_environment":
            environment,

        "market_symbol":
            market_symbol,

        "demo_order_symbol":
            demo_symbol,

        "order_symbol":
            order_symbol,

        "account_id":
            account_id,

        "active_mode":
            mode,

        "direction":
            direction,

        "trade_plan":
            plan,

        "execution_candidate":
            candidate,

        "quantity_text":
            candidate.get("quantity_text"),

        "entry_margin_usdt":
            candidate.get("entry_margin_usdt"),

        "selected_leverage":
            candidate.get("selected_leverage"),

        "signal_reference_time_ms":
            candidate.get(
                "signal_reference_time_ms"
            ),

        "signal_expiry_seconds":
            candidate.get(
                "signal_expiry_seconds", 120
            ),

        "confirmation_count":
            candidate.get(
                "confirmation_count", 0
            ),

        "confirmations_required":
            candidate.get(
                "confirmations_required", 3
            ),

        "anti_duplicate_required":
            True,

        "one_direction_only_required":
            True,

        "active_trade_mode_lock_required":
            True,

        "payload_creation_allowed":
            False,

        "submission_allowed":
            False,

        "read_only":
            True,
    }

    # ========================================================
    # 10.8 FINAL READY HANDOVER
    #
    # UNIT 11 CREATES ORDER PAYLOAD
    # UNIT 12 CONTROLS ACTUAL E0 SUBMISSION
    # ========================================================

    result.update({

        "status":
            "READY",

        "signal_qualified":
            True,

        "execution_intent":
            True,

        "trade_plan_ready":
            True,

        "trade_plan":
            plan,

        "execution_ready":
            True,

        "execution_candidate":
            candidate,

        "execution_boundary_ready":
            True,

        "submission_instruction":
            instruction,

        "demo_boundary_ready":
            environment == "DEMO",

        "demo_submission_instruction":
            instruction
            if environment == "DEMO"
            else None,

        "skip_reason":
            "NONE",

        "trade_authorized":
            False,

        "exchange_write":
            False,
    })

    return finish(
        "READY",
        "NONE"
    )


# ============================================================
# 10.9 ORIGINAL HYBRID ADAPTER INTERFACE
#
# NO DUPLICATE VALIDATION
# NO DUPLICATE EXECUTION
# ============================================================

def fresh_unit_10_hybrid_adapter(
    execution_config,
    unit_9_result
):

    return fresh_reconstruction_unit_10(

        execution_config,

        unit_9_result
    )


# ============================================================
# 10.10 INDEPENDENT STARTUP EXECUTION
# ============================================================

FRESH_UNIT_10_VALIDATION_READY = False

FRESH_UNIT_10_OPTIMIZATION_READY = False

FRESH_RECONSTRUCTION_UNIT_10_RESULT = None

try:

    FRESH_RECONSTRUCTION_UNIT_10_RESULT = (

        fresh_unit_10_hybrid_adapter(

            FRESH_RECONSTRUCTION_CONFIG,

            FRESH_RECONSTRUCTION_UNIT_9_RESULT
        )
    )

    FRESH_UNIT_10_OPTIMIZATION_READY = True

    log(
        "UNIT 10 INITIALIZATION = PASS"
    )

except Exception as exc:

    log(

        "UNIT 10 INITIALIZATION ERROR = "

        + str(exc)
    )

    log(
        "UNIT 10 STATUS = UNAVAILABLE"
    )


# ============================================================
# END COMPLETE LEAN UNIT 10
# UNIT 11 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE LEAN UNIT 11
# UNIVERSAL WEEX V3 ORDER PAYLOAD
# UNIT 10 -> UNIT 11 -> UNIT 12
# DEMO AND LIVE CASH COMPATIBLE
# DETERMINISTIC CLIENT ORDER ID
# ORIGINAL SIX-FIELD ORDER PAYLOAD
# ZERO INDENTATION
# ============================================================


# ============================================================
# 11.1 UNIVERSAL CLIENT ORDER ID
#
# SAME ENTRY CANDIDATE = SAME CLIENT ORDER ID
# NO RANDOM ID REGENERATION FOR THE SAME SIGNAL
# ============================================================

def unit_11_client_order_id(
    account_id,
    environment,
    order_symbol,
    mode,
    direction,
    reference_time_ms
):

    identity = json.dumps(

        [

            str(account_id),

            str(environment),

            str(order_symbol),

            str(mode),

            str(direction),

            int(reference_time_ms),
        ],

        separators=(",", ":")
    )

    digest = hashlib.sha256(

        identity.encode("utf-8")

    ).hexdigest()[:26]

    environment_code = (

        "D"

        if environment == "DEMO"

        else "L"
    )

    direction_code = (

        "L"

        if direction == "LONG"

        else "S"
    )

    return (

        "E0"

        + environment_code

        + direction_code

        + digest
    )


# ============================================================
# 11.2 UNIVERSAL SIX-FIELD ORDER PAYLOAD
#
# NO NETWORK REQUEST
# NO EXCHANGE WRITE
# NO QUANTITY RECALCULATION
# ============================================================

def unit_11_create_entry_payload(
    order_symbol,
    direction,
    quantity_text,
    client_order_id
):

    symbol = str(
        order_symbol
    ).strip().upper()

    if not symbol:

        raise ValueError(
            "UNIT 11 ORDER SYMBOL MISSING"
        )

    direction = str(
        direction
    ).strip().upper()

    if direction == "LONG":

        side = "BUY"

        position_side = "LONG"

    elif direction == "SHORT":

        side = "SELL"

        position_side = "SHORT"

    else:

        raise ValueError(
            "UNIT 11 INVALID ENTRY DIRECTION"
        )

    quantity = unit_7_v10_decimal(

        quantity_text,

        "ENTRY QUANTITY"
    )

    if not re.fullmatch(

        r"[.A-Za-z0-9_:/-]{1,36}",

        str(client_order_id)
    ):

        raise ValueError(
            "UNIT 11 INVALID CLIENT ORDER ID"
        )

    return {

        "symbol":
            symbol,

        "side":
            side,

        "positionSide":
            position_side,

        "type":
            "MARKET",

        "quantity":
            format(quantity, "f"),

        "newClientOrderId":
            client_order_id,
    }


# ============================================================
# 11.3 MAIN UNIVERSAL PAYLOAD CONSTRUCTION
# ============================================================

def fresh_reconstruction_unit_11(
    config,
    unit_10_result
):

    exchange = config["exchange"]

    market_symbol = exchange[
        "market_symbol"
    ]

    demo_symbol = exchange[
        "demo_order_symbol"
    ]

    order_symbol = exchange[
        "order_symbol"
    ]

    environment = config[
        "execution_environment"
    ]

    upstream = (

        unit_10_result

        if isinstance(
            unit_10_result, dict
        )

        else {}
    )

    mode = upstream.get(

        "active_mode",

        "NONE"
    )

    direction = upstream.get(

        "direction",

        "NONE"
    )

    account_id = upstream.get(
        "account_id"
    )

    # ========================================================
    # 11.4 ORIGINAL 21-FIELD UNIT 12 HANDOVER
    # ========================================================

    result = {

        "status":
            "IDLE",

        "active_mode":
            mode,

        "direction":
            direction,

        "signal_qualified":
            upstream.get(
                "signal_qualified"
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
    }

    # ========================================================
    # 11.5 UNIVERSAL EXECUTION EXTENSIONS
    # ========================================================

    result.update({

        "unit_11_version":
            "UNIT11_V4_UNIVERSAL",

        "symbol":
            market_symbol,

        "market_symbol":
            market_symbol,

        "demo_order_symbol":
            demo_symbol,

        "order_symbol":
            order_symbol,

        "account_id":
            account_id,

        "execution_environment":
            environment,

        "execution_boundary_ready":
            False,

        "submission_instruction":
            None,

        "client_order_id":
            None,

        "entry_margin_usdt":
            None,

        "selected_leverage":
            None,

        "quantity_text":
            None,

        "signal_reference_time_ms":
            None,

        "signal_expiry_seconds":
            None,

        "trade_authorized":
            False,

        "exchange_write":
            False,
    })

    # ========================================================
    # 11.6 CONCISE RENDER REPORTING
    # ========================================================

    def finish(status, reason):

        result["status"] = status

        result["skip_reason"] = str(
            reason
        )

        payload = (
            result["order_payload"] or {}
        )

        report = {

            "MARKET SYMBOL":
                market_symbol,

            "DEMO ORDER SYMBOL":
                demo_symbol,

            "ACTIVE ORDER SYMBOL":
                order_symbol,

            "EXECUTION ENVIRONMENT":
                environment,

            "ACTIVE MODE":
                result["active_mode"],

            "DIRECTION":
                result["direction"],

            "ENTRY MARGIN PRESERVED":
                result["entry_margin_usdt"],

            "LEVERAGE PRESERVED":
                result["selected_leverage"],

            "QUANTITY":
                result["quantity_text"],

            "ORDER SIDE":
                payload.get("side"),

            "POSITION SIDE":
                payload.get("positionSide"),

            "ORDER TYPE":
                payload.get("type"),

            "CLIENT ORDER ID":
                result["client_order_id"],

            "PAYLOAD READY":
                result["payload_ready"],

            "ORDER PAYLOAD CREATED":
                result["order_payload_created"],

            "DEMO SUBMISSION REQUESTED":
                False,

            "REAL SUBMISSION REQUESTED":
                False,

            "TRADE AUTHORIZED":
                False,

            "EXCHANGE WRITE":
                "NONE",

            "STATUS":
                status,

            "SKIP REASON":
                reason,
        }

        for key, value in report.items():

            log(

                "UNIT 11 "

                + key

                + " = "

                + str(value)
            )

        return result

    # ========================================================
    # 11.7 NORMAL IDLE HANDOVER
    #
    # NO UNIT 10 VERSION RESTRICTION
    # NO DEMO-ONLY RESTRICTION
    # ========================================================

    if not upstream:

        return finish(

            "IDLE",

            "UNIT_10_RESULT_UNAVAILABLE"
        )

    if upstream.get("status") != "READY":

        return finish(

            "IDLE",

            upstream.get(

                "skip_reason",

                "UNIT_10_NOT_READY"
            )
        )

    if upstream.get(
        "execution_boundary_ready"
    ) is not True:

        return finish(

            "IDLE",

            "EXECUTION_BOUNDARY_NOT_READY"
        )

    # ========================================================
    # 11.8 DIRECT UNIVERSAL HANDOVER
    #
    # NO DEPENDENCY ON LEGACY DEMO BOUNDARY
    # ========================================================

    plan = upstream.get(
        "trade_plan"
    )

    candidate = upstream.get(
        "execution_candidate"
    )

    instruction = upstream.get(
        "submission_instruction"
    )

    if not all(

        isinstance(item, dict)

        for item in (

            plan,

            candidate,

            instruction
        )
    ):

        return finish(

            "IDLE",

            "ENTRY_HANDOVER_UNAVAILABLE"
        )

    # ========================================================
    # 11.9 ESSENTIAL ORDER IDENTITY
    #
    # NO EXCHANGE SYMBOL DIRECTORY VERIFICATION
    # NO CONTRACT SPECIFICATION REQUEST
    # ========================================================

    if (

        not account_id

        or environment not in (
            "DEMO", "LIVE"
        )

        or instruction.get(
            "account_id"
        ) != account_id

        or instruction.get(
            "market_symbol"
        ) != market_symbol

        or instruction.get(
            "order_symbol"
        ) != order_symbol

        or instruction.get(
            "execution_environment"
        ) != environment

        or instruction.get(
            "direction"
        ) != direction

        or instruction.get(
            "active_mode"
        ) != mode

        or direction not in (
            "LONG", "SHORT"
        )

        or mode not in (

            "BREAKOUT",

            "STRUCTURE",

            "SCALP"
        )
    ):

        return finish(

            "IDLE",

            "ORDER_IDENTITY_MISMATCH"
        )

    # ========================================================
    # 11.10 EXACT QUANTITY PRESERVATION
    #
    # USE DECIMAL TEXT FROM UNIT 8
    # NO FLOAT-BASED QUANTITY RECALCULATION
    # NO HARDCODED PRECISION
    # ========================================================

    try:

        quantity = unit_7_v10_decimal(

            instruction.get(
                "quantity_text"
            ),

            "INSTRUCTION QUANTITY"
        )

        plan_quantity = unit_7_v10_decimal(

            plan.get(
                "quantity_text"
            ),

            "PLAN QUANTITY"
        )

        candidate_quantity = (
            unit_7_v10_decimal(

                candidate.get(
                    "quantity_text"
                ),

                "CANDIDATE QUANTITY"
            )
        )

        if not (

            quantity

            == plan_quantity

            == candidate_quantity
        ):

            return finish(

                "IDLE",

                "ENTRY_QUANTITY_CHANGED"
            )

        quantity_text = format(
            quantity, "f"
        )

        reference_time_ms = int(

            instruction[
                "signal_reference_time_ms"
            ]
        )

        expiry_seconds = float(

            instruction.get(

                "signal_expiry_seconds",

                120
            )
        )

        if (

            reference_time_ms <= 0

            or not math.isfinite(
                expiry_seconds
            )

            or expiry_seconds <= 0
        ):

            raise ValueError(
                "INVALID SIGNAL REFERENCE"
            )

    except Exception as exc:

        return finish(

            "IDLE",

            "ENTRY_PAYLOAD_INPUT_ERROR: "

            + str(exc)
        )

    # ========================================================
    # 11.11 DETERMINISTIC E0 CLIENT ORDER ID
    # ========================================================

    client_order_id = (
        unit_11_client_order_id(

            account_id=account_id,

            environment=environment,

            order_symbol=order_symbol,

            mode=mode,

            direction=direction,

            reference_time_ms=(
                reference_time_ms
            )
        )
    )

    # ========================================================
    # 11.12 CONSTRUCT ORIGINAL SIX-FIELD PAYLOAD
    # ========================================================

    try:

        payload = (
            unit_11_create_entry_payload(

                order_symbol=order_symbol,

                direction=direction,

                quantity_text=quantity_text,

                client_order_id=(
                    client_order_id
                )
            )
        )

    except Exception as exc:

        return finish(

            "IDLE",

            "PAYLOAD_CONSTRUCTION_ERROR: "

            + str(exc)
        )

    # ========================================================
    # 11.13 COMPLETE UNIT 12 HANDOVER
    #
    # NO ORDER SUBMISSION
    # BOT_MODE REMAINS EXCLUSIVE TO UNIT 12
    # ========================================================

    result.update({

        "status":
            "READY",

        "signal_qualified":
            True,

        "execution_intent":
            True,

        "trade_plan_ready":
            True,

        "trade_plan":
            plan,

        "execution_ready":
            True,

        "execution_candidate":
            candidate,

        "execution_boundary_ready":
            True,

        "submission_instruction":
            instruction,

        "demo_boundary_ready":
            environment == "DEMO",

        "demo_submission_instruction":
            instruction
            if environment == "DEMO"
            else None,

        "payload_ready":
            True,

        "order_payload":
            payload,

        "order_payload_created":
            True,

        "client_order_id":
            client_order_id,

        "entry_margin_usdt":
            instruction.get(
                "entry_margin_usdt"
            ),

        "selected_leverage":
            instruction.get(
                "selected_leverage"
            ),

        "quantity_text":
            quantity_text,

        "signal_reference_time_ms":
            reference_time_ms,

        "signal_expiry_seconds":
            expiry_seconds,

        "skip_reason":
            "NONE",

        "trade_authorized":
            False,

        "exchange_write":
            False,
    })

    return finish(

        "READY",

        "NONE"
    )


# ============================================================
# 11.14 ORIGINAL HYBRID ADAPTER INTERFACE
#
# NO DUPLICATE PAYLOAD CONSTRUCTION
# NO MANDATORY VERSION VERIFICATION
# ============================================================

def fresh_unit_11_hybrid_adapter(
    execution_config,
    unit_10_result
):

    return fresh_reconstruction_unit_11(

        execution_config,

        unit_10_result
    )


# ============================================================
# 11.15 INDEPENDENT STARTUP EXECUTION
# ============================================================

FRESH_UNIT_11_VALIDATION_READY = False

FRESH_UNIT_11_OPTIMIZATION_READY = False

FRESH_RECONSTRUCTION_UNIT_11_RESULT = None

try:

    FRESH_RECONSTRUCTION_UNIT_11_RESULT = (

        fresh_unit_11_hybrid_adapter(

            FRESH_RECONSTRUCTION_CONFIG,

            FRESH_RECONSTRUCTION_UNIT_10_RESULT
        )
    )

    FRESH_UNIT_11_OPTIMIZATION_READY = True

    log(
        "UNIT 11 INITIALIZATION = PASS"
    )

except Exception as exc:

    log(

        "UNIT 11 INITIALIZATION ERROR = "

        + str(exc)
    )

    log(
        "UNIT 11 STATUS = UNAVAILABLE"
    )


# ============================================================
# END COMPLETE LEAN UNIT 11
# UNIT 12 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE LEAN UNIT 12
# DIRECT E0 EXECUTION
# PERSISTENT ORDER RECONCILIATION
# INDEPENDENT AUTHENTICATED ORDER TRANSPORT
# BOT_MODE RUN / PAUSE
# DEMO AND LIVE CASH ARCHITECTURE
# ZERO INDENTATION
# ============================================================


# ============================================================
# 12.1 EXECUTION DATABASE
# ============================================================

UNIT_12_DB_PATH = (
    "/var/data/unit12_execution.sqlite3"
)

UNIT_12_EXECUTION_LOCK = threading.RLock()


def unit_12_execution_db():

    os.makedirs(
        os.path.dirname(UNIT_12_DB_PATH),
        exist_ok=True
    )

    db = sqlite3.connect(
        UNIT_12_DB_PATH,
        timeout=30
    )

    db.row_factory = sqlite3.Row

    db.execute(
        "PRAGMA busy_timeout=30000"
    )

    db.execute("""
        CREATE TABLE IF NOT EXISTS
        unit12_orders (

            client_id TEXT PRIMARY KEY,

            account_id TEXT NOT NULL,

            environment TEXT NOT NULL,

            market_symbol TEXT NOT NULL,

            order_symbol TEXT NOT NULL,

            direction TEXT NOT NULL,

            active_mode TEXT NOT NULL,

            requested_qty TEXT NOT NULL,

            requested_margin TEXT,

            leverage TEXT,

            payload TEXT NOT NULL,

            exchange_order_id TEXT,

            status TEXT NOT NULL,

            filled_qty TEXT NOT NULL
                DEFAULT '0',

            average_fill_price TEXT,

            exchange_response TEXT,

            reason TEXT,

            created_at INTEGER NOT NULL,

            updated_at INTEGER NOT NULL
        )
    """)

    db.execute("""
        CREATE INDEX IF NOT EXISTS
        unit12_account_status_idx

        ON unit12_orders (
            account_id,
            status
        )
    """)

    db.commit()

    return db


# ============================================================
# 12.2 UNIVERSAL ORDER ENDPOINTS
# ============================================================

def unit_12_order_endpoints(context):

    environment = context["environment"]

    if environment == "DEMO":

        return {

            "order":
                "/capi/v3/sim/order",

            "history":
                "/capi/v3/sim/order/history",
        }

    if environment == "LIVE":

        return {

            "order":
                "/capi/v3/order",

            "history":
                "/capi/v3/order/history",
        }

    raise ValueError(
        "UNIT 12 INVALID ENVIRONMENT"
    )


# ============================================================
# 12.3 SHARED AUTHENTICATED ORDER TRANSPORT
#
# INDEPENDENT OF BOT_MODE
# INDEPENDENT OF ENTRY QUALIFICATION
# INDEPENDENT OF AVAILABLE BALANCE
#
# UNIT 13 AND UNIT 14 CAN REUSE THIS FUNCTION
# ============================================================

def unit_12_signed_request(
    method,
    path,
    payload=None,
    params=None,
    context=None
):

    context = (
        context
        if context is not None
        else unit_8_account_context()
    )

    method = str(method).upper()

    query = urllib.parse.urlencode(
        params or {}
    )

    target = path + (
        "?" + query if query else ""
    )

    body = (

        json.dumps(
            payload,
            separators=(",", ":"),
            ensure_ascii=False
        )

        if payload is not None

        else ""
    )

    timestamp = str(
        int(time.time() * 1000)
    )

    message = (
        timestamp
        + method
        + target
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

        context["base_url"] + target,

        data=(
            body.encode("utf-8")
            if payload is not None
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

    try:

        data = json.loads(raw)

    except ValueError:

        data = {

            "invalid_response":
                True
        }

    return http_status, data


# ============================================================
# 12.4 INDEPENDENT DIRECT ORDER SUBMISSION
#
# NO BOT_MODE CHECK
# NO UNIT 6 SIGNAL CHECK
# NO ENTRY MARGIN CHECK
# NO AVAILABLE BALANCE CHECK
#
# CALLER OWNS ITS EXECUTION STATE
# ============================================================

def unit_12_submit_order(
    payload,
    context=None
):

    context = (
        context
        if context is not None
        else unit_8_account_context()
    )

    endpoints = unit_12_order_endpoints(
        context
    )

    return unit_12_signed_request(

        "POST",

        endpoints["order"],

        payload=payload,

        context=context
    )


# ============================================================
# 12.5 RESPONSE RECORD EXTRACTION
# ============================================================

def unit_12_response_records(payload):

    if isinstance(payload, list):

        return [

            row

            for row in payload

            if isinstance(row, dict)
        ]

    if not isinstance(payload, dict):

        return []

    for key in (

        "data",

        "rows",

        "list",

        "orders",

        "records",

        "orderList"
    ):

        if key in payload:

            value = payload[key]

            if isinstance(
                value, (dict, list)
            ):

                return (
                    unit_12_response_records(
                        value
                    )
                )

    if (

        payload.get("orderId")

        or payload.get("clientOrderId")

        or payload.get("newClientOrderId")
    ):

        return [payload]

    return []


# ============================================================
# 12.6 ORDER RESPONSE CLASSIFICATION
#
# ACKNOWLEDGEMENT IS NOT A CONFIRMED FILL
# ============================================================

def unit_12_response_details(
    http_status,
    response
):

    result = {

        "status":
            "ACK_UNKNOWN",

        "exchange_order_id":
            None,

        "reason":
            "UNRECOGNIZED_RESPONSE",
    }

    if not isinstance(response, dict):

        return result

    if (

        http_status >= 500

        or http_status in (
            408, 425, 429
        )

        or response.get(
            "invalid_response"
        ) is True
    ):

        result["reason"] = (
            "EXCHANGE_RESPONSE_UNCERTAIN"
        )

        return result

    records = unit_12_response_records(
        response
    )

    record = (
        records[0]
        if records
        else response
    )

    order_id = (

        record.get("orderId")

        or response.get("orderId")
    )

    if (

        200 <= http_status < 300

        and order_id

        and response.get("success")
            is not False
    ):

        result.update({

            "status":
                "ACKNOWLEDGED",

            "exchange_order_id":
                str(order_id),

            "reason":
                "ORDER_ID_RECEIVED",
        })

        return result

    # Explicit exchange rejection.
    # Duplicate client ID responses remain
    # uncertain until history reconciliation.

    code = (

        response.get("code")

        or response.get("errorCode")
    )

    message = str(

        response.get("msg")

        or response.get("errorMessage")

        or response.get("message")

        or ""
    )

    lower_message = message.lower()

    uncertain_words = (

        "duplicate",

        "already exists",

        "timeout",

        "unknown",

        "processing",

        "system busy",
    )

    if any(

        word in lower_message

        for word in uncertain_words
    ):

        result["reason"] = (
            "RECONCILIATION_REQUIRED"
        )

        return result

    if (

        response.get("success") is False

        and code is not None

        and message

        and not order_id
    ):

        result.update({

            "status":
                "REJECTED",

            "reason":
                str(code)
                + ": "
                + message[:200],
        })

    return result


# ============================================================
# 12.7 PERSISTENT ORDER LOOKUP
# ============================================================

def unit_12_get_order(client_id):

    db = unit_12_execution_db()

    try:

        row = db.execute("""

            SELECT *

            FROM unit12_orders

            WHERE client_id = ?

        """, (

            client_id,

        )).fetchone()

        return dict(row) if row else None

    finally:

        db.close()


# ============================================================
# 12.8 PERSISTENT ORDER STATE UPDATE
# ============================================================

def unit_12_update_order(
    client_id,
    status,
    reason=None,
    exchange_order_id=None,
    filled_qty=None,
    average_fill_price=None,
    response=None
):

    db = unit_12_execution_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        previous = db.execute("""

            SELECT *

            FROM unit12_orders

            WHERE client_id = ?

        """, (

            client_id,

        )).fetchone()

        if previous is None:

            raise RuntimeError(
                "UNIT 12 ORDER RECORD MISSING"
            )

        old_fill = Decimal(
            previous["filled_qty"]
        )

        new_fill = (

            old_fill

            if filled_qty is None

            else unit_7_v10_decimal(

                filled_qty,

                "CONFIRMED FILL",

                True
            )
        )

        if new_fill < old_fill:

            new_fill = old_fill

            average_fill_price = None

        if previous["status"] == "FILLED":

            status = "FILLED"

        db.execute("""

            UPDATE unit12_orders

            SET

                status = ?,

                reason = ?,

                exchange_order_id =
                    COALESCE(
                        ?,
                        exchange_order_id
                    ),

                filled_qty = ?,

                average_fill_price =
                    COALESCE(
                        ?,
                        average_fill_price
                    ),

                exchange_response =
                    COALESCE(
                        ?,
                        exchange_response
                    ),

                updated_at = ?

            WHERE client_id = ?

        """, (

            status,

            reason,

            str(exchange_order_id)
            if exchange_order_id
            else None,

            format(new_fill, "f"),

            str(average_fill_price)
            if average_fill_price
                is not None
            else None,

            json.dumps(
                response,
                default=str
            )
            if response is not None
            else None,

            int(time.time()),

            client_id
        ))

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()

    return unit_12_get_order(
        client_id
    )


# ============================================================
# 12.9 UNRESOLVED E0 ORDERS
#
# ACCOUNT-SPECIFIC
# PERSISTENT ACROSS RENDER RESTARTS
# ============================================================

def unit_12_unresolved_orders(
    account_id
):

    db = unit_12_execution_db()

    try:

        rows = db.execute("""

            SELECT *

            FROM unit12_orders

            WHERE account_id = ?

            AND (

                status IN (

                    'SUBMITTING',

                    'ACK_UNKNOWN',

                    'ACKNOWLEDGED',

                    'PARTIALLY_FILLED'
                )

                OR (

                    CAST(
                        filled_qty AS REAL
                    ) > 0

                    AND average_fill_price
                        IS NULL
                )
            )

            ORDER BY created_at

        """, (

            account_id,

        )).fetchall()

        return [

            dict(row)

            for row in rows
        ]

    finally:

        db.close()


# ============================================================
# 12.10 CLAIM E0 BEFORE EXCHANGE SUBMISSION
#
# ATOMIC SQLITE CLAIM
# NO DUPLICATE E0 POST AFTER RESTART
# ============================================================

def unit_12_claim_order(
    context,
    unit_11_result
):

    payload = unit_11_result[
        "order_payload"
    ]

    client_id = payload[
        "newClientOrderId"
    ]

    db = unit_12_execution_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        existing = db.execute("""

            SELECT client_id

            FROM unit12_orders

            WHERE client_id = ?

        """, (

            client_id,

        )).fetchone()

        if existing:

            db.rollback()

            return False, (
                "CLIENT_ORDER_ALREADY_RECORDED"
            )

        unresolved = db.execute("""

            SELECT client_id

            FROM unit12_orders

            WHERE account_id = ?

            AND (

                status IN (

                    'SUBMITTING',

                    'ACK_UNKNOWN',

                    'ACKNOWLEDGED',

                    'PARTIALLY_FILLED'
                )

                OR (

                    CAST(
                        filled_qty AS REAL
                    ) > 0

                    AND average_fill_price
                        IS NULL
                )
            )

            LIMIT 1

        """, (

            context["account_id"],

        )).fetchone()

        if unresolved:

            db.rollback()

            return False, (
                "PREVIOUS_E0_UNRESOLVED"
            )

        now = int(time.time())

        db.execute("""

            INSERT INTO unit12_orders (

                client_id,

                account_id,

                environment,

                market_symbol,

                order_symbol,

                direction,

                active_mode,

                requested_qty,

                requested_margin,

                leverage,

                payload,

                status,

                created_at,

                updated_at
            )

            VALUES (

                ?, ?, ?, ?, ?, ?, ?,

                ?, ?, ?, ?, ?, ?, ?
            )

        """, (

            client_id,

            context["account_id"],

            context["environment"],

            unit_11_result[
                "market_symbol"
            ],

            payload["symbol"],

            unit_11_result[
                "direction"
            ],

            unit_11_result[
                "active_mode"
            ],

            str(payload["quantity"]),

            str(
                unit_11_result.get(
                    "entry_margin_usdt"
                )
            ),

            str(
                unit_11_result.get(
                    "selected_leverage"
                )
            ),

            json.dumps(
                payload,
                separators=(",", ":")
            ),

            "SUBMITTING",

            now,

            now
        ))

        db.commit()

        return True, "CLAIMED"

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()


# ============================================================
# 12.11 INDEPENDENT ORDER HISTORY
#
# USE ORIGINAL ORDER SYMBOL
# NOT CURRENT MARKET SYMBOL
# ============================================================

def unit_12_order_history(
    order_symbol,
    context=None
):

    context = (

        context

        if context is not None

        else unit_8_account_context()
    )

    endpoints = unit_12_order_endpoints(
        context
    )

    http_status, response = (
        unit_12_signed_request(

            "GET",

            endpoints["history"],

            params={

                "symbol":
                    order_symbol
            },

            context=context
        )
    )

    if not 200 <= http_status < 300:

        raise RuntimeError(

            "UNIT 12 HISTORY HTTP "

            + str(http_status)
        )

    if isinstance(response, dict):

        if (

            response.get("success")
                is False

            or response.get(
                "invalid_response"
            ) is True
        ):

            raise RuntimeError(
                "UNIT 12 HISTORY UNAVAILABLE"
            )

    return unit_12_response_records(
        response
    )


# ============================================================
# 12.12 FIND EXACT E0 EXCHANGE TRANSACTION
#
# NO CUMULATIVE POSITION SIZE SUBSTITUTION
# NO SYMBOL-ONLY ORDER MATCHING
# ============================================================

def unit_12_find_history_order(
    order,
    history
):

    client_id = str(
        order["client_id"]
    )

    exchange_id = str(

        order.get(
            "exchange_order_id"
        ) or ""
    )

    matches = []

    for record in history:

        if not isinstance(record, dict):

            continue

        if str(

            record.get("symbol", "")

        ).upper() != order["order_symbol"]:

            continue

        record_client = str(

            record.get("clientOrderId")

            or record.get(
                "newClientOrderId"
            )

            or ""
        )

        record_id = str(

            record.get("orderId")

            or ""
        )

        matched = (

            record_client == client_id

            or (

                bool(exchange_id)

                and record_id == exchange_id
            )
        )

        if not matched:

            continue

        if (

            record_client

            and record_client != client_id
        ):

            continue

        if (

            exchange_id

            and record_id

            and record_id != exchange_id
        ):

            continue

        matches.append(record)

    if not matches:

        return None

    def rank(record):

        try:

            filled = Decimal(

                str(

                    record.get(
                        "executedQty"
                    )

                    or record.get(
                        "filledQty"
                    )

                    or "0"
                )
            )

        except Exception:

            filled = Decimal("0")

        terminal = str(

            record.get("status", "")

        ).upper() in (

            "FILLED",

            "CANCELED",

            "CANCELLED",

            "EXPIRED",

            "REJECTED"
        )

        return filled, int(terminal)

    return max(
        matches,
        key=rank
    )


# ============================================================
# 12.13 ACTUAL FILLED QUANTITY AND PRICE
# ============================================================

def unit_12_fill_details(record):

    filled = unit_7_v10_decimal(

        record.get("executedQty")

        or record.get("filledQty")

        or record.get("filledSize")

        or "0",

        "EXECUTED QUANTITY",

        True
    )

    average = (

        record.get("avgPrice")

        or record.get("averagePrice")

        or record.get("avgFillPrice")
    )

    average_price = None

    if average is not None:

        value = unit_7_v10_decimal(

            average,

            "AVERAGE FILL PRICE",

            True
        )

        if value > 0:

            average_price = value

    if average_price is None and filled > 0:

        quote = (

            record.get("cumQuote")

            or record.get(
                "executedQuoteQty"
            )
        )

        if quote is not None:

            quote = unit_7_v10_decimal(

                quote,

                "EXECUTED QUOTE",

                True
            )

            if quote > 0:

                average_price = (
                    quote / filled
                )

    return filled, average_price


# ============================================================
# 12.14 RECONCILE ONE E0 ORDER
#
# NO AUTOMATIC RESUBMISSION
# NO FALSE FILL CONFIRMATION
# ============================================================

def unit_12_reconcile_order(
    order,
    context=None,
    history=None
):

    context = (

        context

        if context is not None

        else unit_8_account_context()
    )

    if (

        order["account_id"]
            != context["account_id"]

        or order["environment"]
            != context["environment"]
    ):

        raise RuntimeError(
            "UNIT 12 RECONCILIATION ACCOUNT MISMATCH"
        )

    if history is None:

        history = unit_12_order_history(

            order["order_symbol"],

            context
        )

    record = unit_12_find_history_order(

        order,

        history
    )

    if record is None:

        if order["status"] == "SUBMITTING":

            return unit_12_update_order(

                order["client_id"],

                "ACK_UNKNOWN",

                reason=(
                    "ORDER_NOT_YET_FOUND"
                )
            )

        return order

    filled, average = (
        unit_12_fill_details(record)
    )

    exchange_status = str(

        record.get("status", "")

    ).upper()

    requested = Decimal(
        order["requested_qty"]
    )

    if (

        exchange_status == "FILLED"

        and filled >= requested

        and average is not None
    ):

        status = "FILLED"

    elif exchange_status in (

        "CANCELED",

        "CANCELLED",

        "EXPIRED"
    ):

        status = "CANCELED"

    elif (

        exchange_status == "REJECTED"

        and filled == 0
    ):

        status = "REJECTED"

    elif filled > 0:

        status = "PARTIALLY_FILLED"

    else:

        status = "ACKNOWLEDGED"

    return unit_12_update_order(

        client_id=order["client_id"],

        status=status,

        reason=(
            "EXCHANGE_HISTORY_"
            + exchange_status
        ),

        exchange_order_id=(
            record.get("orderId")
        ),

        filled_qty=filled,

        average_fill_price=average,

        response=record
    )


# ============================================================
# 12.15 CONTINUOUS INDEPENDENT RECONCILIATION
#
# OPERATES DURING BOT_MODE PAUSE
# OPERATES WITHOUT A NEW ENTRY SIGNAL
# ============================================================

def unit_12_reconcile_pending(
    context=None
):

    context = (

        context

        if context is not None

        else unit_8_account_context()
    )

    pending = unit_12_unresolved_orders(

        context["account_id"]
    )

    histories = {}

    results = []

    for order in pending:

        symbol = order["order_symbol"]

        try:

            if symbol not in histories:

                histories[symbol] = (
                    unit_12_order_history(

                        symbol,

                        context
                    )
                )

            updated = (
                unit_12_reconcile_order(

                    order,

                    context,

                    histories[symbol]
                )
            )

            results.append(updated)

            log(

                "UNIT 12 RECONCILED "

                + updated["client_id"]

                + " = "

                + updated["status"]
            )

        except Exception as exc:

            results.append(order)

            log(

                "UNIT 12 RECONCILIATION ERROR = "

                + str(exc)
            )

    return results


# ============================================================
# 12.16 CONFIRMED E0 TRANSACTION HANDOVER
#
# ACTUAL ORDER FILLS ONLY
# INDEPENDENT VIRTUAL POSITION IDENTITY
# NO CUMULATIVE OPEN SIZE
# ============================================================

def unit_12_confirmed_transactions(
    account_id,
    order_symbol=None
):

    db = unit_12_execution_db()

    try:

        query = """

            SELECT *

            FROM unit12_orders

            WHERE account_id = ?

            AND CAST(
                filled_qty AS REAL
            ) > 0

            AND average_fill_price
                IS NOT NULL
        """

        parameters = [account_id]

        if order_symbol is not None:

            query += """
                AND order_symbol = ?
            """

            parameters.append(
                order_symbol
            )

        query += """
            ORDER BY created_at
        """

        rows = db.execute(

            query,

            parameters

        ).fetchall()

        transactions = []

        for row in rows:

            transactions.append({

                "virtual_position_id":
                    row["client_id"],

                "entry_type":
                    "E0",

                "account_id":
                    row["account_id"],

                "execution_environment":
                    row["environment"],

                "market_symbol":
                    row["market_symbol"],

                "order_symbol":
                    row["order_symbol"],

                "direction":
                    row["direction"],

                "active_mode":
                    row["active_mode"],

                "client_order_id":
                    row["client_id"],

                "exchange_order_id":
                    row["exchange_order_id"],

                "requested_quantity":
                    row["requested_qty"],

                "confirmed_quantity":
                    row["filled_qty"],

                "entry_price":
                    row["average_fill_price"],

                "leverage":
                    row["leverage"],

                "status":
                    row["status"],

                "created_at":
                    row["created_at"],

                "updated_at":
                    row["updated_at"],

                "source":
                    "UNIT12_CONFIRMED_FILL",
            })

        return transactions

    finally:

        db.close()


# ============================================================
# 12.17 ENTRY COOLDOWN
#
# APPLIES TO NEW E0 ONLY
# ============================================================

def unit_12_entry_cooldown(
    account_id,
    cooldown_seconds
):

    cooldown = max(

        0,

        int(cooldown_seconds)
    )

    db = unit_12_execution_db()

    try:

        row = db.execute("""

            SELECT MAX(created_at)

            FROM unit12_orders

            WHERE account_id = ?

        """, (

            account_id,

        )).fetchone()

        last_attempt = (

            int(row[0])

            if row and row[0]
                is not None

            else 0
        )

        remaining = max(

            0,

            cooldown
            - (
                int(time.time())
                - last_attempt
            )
        )

        return remaining

    finally:

        db.close()


# ============================================================
# 12.18 MAIN E0 EXECUTION
# ============================================================

def fresh_reconstruction_unit_12(
    config,
    unit_11_result
):

    exchange = config["exchange"]

    strategy = config["strategy"]

    environment = config[
        "execution_environment"
    ]

    upstream = (

        unit_11_result

        if isinstance(
            unit_11_result, dict
        )

        else {}
    )

    bot_mode = os.getenv(

        "BOT_MODE",

        "PAUSE"

    ).strip().upper()

    result = {

        "unit_12_version":
            "UNIT12_V6_DIRECT",

        "status":
            "IDLE",

        "skip_reason":
            "NONE",

        "bot_mode":
            bot_mode,

        "symbol":
            exchange["market_symbol"],

        "order_symbol":
            exchange["order_symbol"],

        "execution_environment":
            environment,

        "account_id":
            None,

        "unit_11_status":
            upstream.get("status"),

        "active_mode":
            upstream.get(
                "active_mode", "NONE"
            ),

        "direction":
            upstream.get(
                "direction", "NONE"
            ),

        "payload_ready":
            upstream.get(
                "payload_ready"
            ) is True,

        "initial_entry_permitted":
            False,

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

        "client_order_id":
            None,

        "order_id":
            None,

        "filled_quantity":
            "0",

        "average_fill_price":
            None,

        "http_status":
            None,

        "request_payload":
            None,

        "weex_response":
            None,

        "exchange_write":
            False,

        "trade_authorized":
            False,

        "confirmed_transactions":
            [],
    }

    def finish(status, reason):

        result["status"] = status

        result["skip_reason"] = reason

        for key in (

            "bot_mode",

            "symbol",

            "order_symbol",

            "execution_environment",

            "active_mode",

            "direction",

            "payload_ready",

            "initial_entry_permitted",

            "submission_attempted",

            "client_order_id",

            "order_id",

            "order_acknowledged",

            "order_fill_confirmed",

            "filled_quantity",

            "average_fill_price",

            "exchange_write",

            "status",

            "skip_reason"
        ):

            log(

                "UNIT 12 "

                + key.upper().replace(
                    "_", " "
                )

                + " = "

                + str(result[key])
            )

        return result

    # ========================================================
    # 12.19 ACCOUNT CONTEXT AND RECONCILIATION
    #
    # ALWAYS BEFORE BOT_MODE ADMISSION
    # ========================================================

    with UNIT_12_EXECUTION_LOCK:

        try:

            context = (
                unit_8_account_context(
                    config
                )
            )

            result["account_id"] = (
                context["account_id"]
            )

            unit_12_reconcile_pending(
                context
            )

            result[
                "confirmed_transactions"
            ] = unit_12_confirmed_transactions(

                context["account_id"]
            )

        except Exception as exc:

            return finish(

                "IDLE",

                "ACCOUNT_RECONCILIATION_ERROR: "

                + str(exc)
            )

        # ====================================================
        # 12.20 BOT_MODE CONTROLS NEW E0 ONLY
        # ====================================================

        if bot_mode not in (
            "RUN", "PAUSE"
        ):

            return finish(

                "IDLE",

                "BOT_MODE_INVALID"
            )

        if bot_mode == "PAUSE":

            return finish(

                "IDLE",

                "BOT_MODE_PAUSE"
            )

        # ====================================================
        # 12.21 DIRECT UNIT 11 PAYLOAD HANDOVER
        # ====================================================

        if (

            upstream.get("status")
                != "READY"

            or upstream.get(
                "payload_ready"
            ) is not True
        ):

            return finish(

                "IDLE",

                upstream.get(

                    "skip_reason",

                    "NO_READY_PAYLOAD"
                )
            )

        payload = upstream.get(
            "order_payload"
        )

        if not isinstance(payload, dict):

            return finish(

                "IDLE",

                "PAYLOAD_UNAVAILABLE"
            )

        result["request_payload"] = (
            dict(payload)
        )

        client_id = payload.get(
            "newClientOrderId"
        )

        result["client_order_id"] = (
            client_id
        )

        # ====================================================
        # 12.22 ESSENTIAL ACCOUNT AND ORDER IDENTITY
        # ====================================================

        direction = upstream.get(
            "direction"
        )

        expected_side = {

            "LONG": "BUY",

            "SHORT": "SELL",

        }.get(direction)

        if (

            not client_id

            or expected_side is None

            or upstream.get("account_id")
                != context["account_id"]

            or upstream.get(
                "execution_environment"
            ) != context["environment"]

            or payload.get("symbol")
                != exchange["order_symbol"]

            or payload.get("positionSide")
                != direction

            or payload.get("side")
                != expected_side

            or payload.get("type")
                != "MARKET"
        ):

            return finish(

                "IDLE",

                "ORDER_IDENTITY_MISMATCH"
            )

        # ====================================================
        # 12.23 SIGNAL EXPIRY
        #
        # CHECK AT ACTUAL SUBMISSION
        # ====================================================

        try:

            reference_ms = int(

                upstream[
                    "signal_reference_time_ms"
                ]
            )

            expiry_ms = int(

                float(

                    upstream[
                        "signal_expiry_seconds"
                    ]
                ) * 1000
            )

            age_ms = (

                int(time.time() * 1000)

                - reference_ms
            )

            if not (

                expiry_ms > 0

                and -15000 <= age_ms
                    <= expiry_ms
            ):

                return finish(

                    "IDLE",

                    "SIGNAL_EXPIRED"
                )

            unit_7_v10_decimal(

                payload["quantity"],

                "ORDER QUANTITY"
            )

        except Exception as exc:

            return finish(

                "IDLE",

                "ENTRY_INPUT_ERROR: "

                + str(exc)
            )

        # ====================================================
        # 12.24 PERSISTENT DUPLICATE PREVENTION
        # ====================================================

        existing = unit_12_get_order(
            client_id
        )

        if existing:

            return finish(

                "IDLE",

                "E0_ALREADY_RECORDED_"

                + existing["status"]
            )

        unresolved = (
            unit_12_unresolved_orders(

                context["account_id"]
            )
        )

        if unresolved:

            return finish(

                "IDLE",

                "PREVIOUS_E0_RECONCILIATION_PENDING"
            )

        # ====================================================
        # 12.25 FRESH ACCOUNT-WIDE POSITION DISCOVERY
        #
        # NEW E0 ONLY
        # DOES NOT RESTRICT TP / HEDGE / BACKUPS
        # ====================================================

        try:

            positions = (
                unit_8_account_positions(
                    context
                )
            )

        except Exception as exc:

            return finish(

                "IDLE",

                "POSITION_DISCOVERY_ERROR: "

                + str(exc)
            )

        if positions.get(
            "position_flat"
        ) is not True:

            return finish(

                "IDLE",

                "EXISTING_POSITION"
            )

        # ====================================================
        # 12.26 CONFIGURED ENTRY COOLDOWN
        # ====================================================

        cooldown = unit_12_entry_cooldown(

            context["account_id"],

            strategy.get(
                "cooldown_seconds", 300
            )
        )

        if cooldown > 0:

            return finish(

                "IDLE",

                "ENTRY_COOLDOWN_"

                + str(cooldown)
            )

        # ====================================================
        # 12.27 CLAIM BEFORE POST
        # ====================================================

        claimed, reason = (
            unit_12_claim_order(

                context,

                upstream
            )
        )

        if not claimed:

            return finish(

                "IDLE",

                reason
            )

        result.update({

            "initial_entry_permitted":
                True,

            "trade_authorized":
                True,
        })

        # ====================================================
        # 12.28 FINAL BOT_MODE AND EXPIRY CHECK
        # ====================================================

        final_mode = os.getenv(

            "BOT_MODE",

            "PAUSE"

        ).strip().upper()

        final_age_ms = (

            int(time.time() * 1000)

            - reference_ms
        )

        if (

            final_mode != "RUN"

            or not (
                -15000 <= final_age_ms
                <= expiry_ms
            )
        ):

            unit_12_update_order(

                client_id,

                "CANCELED",

                reason=(
                    "CANCELED_BEFORE_POST"
                )
            )

            result[
                "initial_entry_permitted"
            ] = False

            result["trade_authorized"] = (
                False
            )

            return finish(

                "IDLE",

                "CANCELED_BEFORE_POST"
            )

        # ====================================================
        # 12.29 ACTUAL DIRECT E0 SUBMISSION
        #
        # NO SECOND PAYLOAD CONSTRUCTION
        # NO AUTOMATIC POST RETRY
        # ====================================================

        result.update({

            "submission_attempted":
                True,

            "demo_submission_attempted":
                environment == "DEMO",

            "real_submission_attempted":
                environment == "LIVE",

            "exchange_write":
                "ATTEMPTED",
        })

        log(

            "UNIT 12 DIRECT E0 ORDER = "

            + json.dumps(payload)
        )

        try:

            http_status, response = (
                unit_12_submit_order(

                    payload,

                    context
                )
            )

            result["http_status"] = (
                http_status
            )

            result["weex_response"] = (
                response
            )

            details = (
                unit_12_response_details(

                    http_status,

                    response
                )
            )

            order = unit_12_update_order(

                client_id,

                details["status"],

                reason=details["reason"],

                exchange_order_id=(
                    details[
                        "exchange_order_id"
                    ]
                ),

                response=response
            )

        except Exception as exc:

            order = unit_12_update_order(

                client_id,

                "ACK_UNKNOWN",

                reason=(

                    "POST_OUTCOME_UNCERTAIN: "

                    + type(exc).__name__
                )
            )

        # ====================================================
        # 12.30 RESET ENTRY CONFIRMATION STATE
        #
        # AFTER EVERY ACTUAL SUBMISSION ATTEMPT
        # ====================================================

        unit_9_reset_confirmations(

            context["account_id"]
        )

        # ====================================================
        # 12.31 IMMEDIATE RECONCILIATION ATTEMPT
        #
        # NO SLEEP
        # NO BLOCKING RETRY LOOP
        # ====================================================

        if order["status"] != "REJECTED":

            try:

                order = (
                    unit_12_reconcile_order(

                        order,

                        context
                    )
                )

            except Exception as exc:

                log(

                    "UNIT 12 IMMEDIATE "

                    "RECONCILIATION ERROR = "

                    + str(exc)
                )

        # ====================================================
        # 12.32 ACTUAL EXECUTION HANDOVER
        # ====================================================

        order_status = order["status"]

        acknowledged = bool(

            order.get(
                "exchange_order_id"
            )
        )

        filled = Decimal(

            order.get(
                "filled_qty", "0"
            )
        )

        fill_confirmed = (

            filled > 0

            and order.get(
                "average_fill_price"
            ) is not None
        )

        result.update({

            "order_id":
                order.get(
                    "exchange_order_id"
                ),

            "order_acknowledged":
                acknowledged,

            "order_fill_confirmed":
                fill_confirmed,

            "filled_quantity":
                str(filled),

            "average_fill_price":
                order.get(
                    "average_fill_price"
                ),

            "demo_submission_completed":
                environment == "DEMO"
                and acknowledged,

            "real_submission_completed":
                environment == "LIVE"
                and acknowledged,

            "exchange_write":

                True

                if acknowledged
                    or fill_confirmed

                else (

                    "REJECTED"

                    if order_status
                        == "REJECTED"

                    else "UNCERTAIN"
                ),

            "confirmed_transactions":
                unit_12_confirmed_transactions(

                    context["account_id"]
                ),
        })

        return finish(

            order_status,

            order.get("reason")
            or "NONE"
        )


# ============================================================
# 12.33 UNIVERSAL HYBRID EXECUTION ADAPTER
#
# NO LEGACY DEMO-ONLY RESULT RESTRICTION
# ============================================================

def fresh_unit_12_hybrid_execution_adapter(
    execution_config,
    unit_11_result
):

    return fresh_reconstruction_unit_12(

        execution_config,

        unit_11_result
    )


# ============================================================
# 12.34 INDEPENDENT STARTUP INITIALIZATION
#
# STARTUP DOES NOT AUTOMATICALLY SUBMIT E0
# CONTINUOUS SCAN OWNS EXECUTION
# ============================================================

FRESH_UNIT_12_VALIDATION_READY = False

FRESH_UNIT_12_OPTIMIZATION_READY = False

FRESH_RECONSTRUCTION_UNIT_12_RESULT = None

try:

    _unit12_db = unit_12_execution_db()

    _unit12_db.close()

    FRESH_UNIT_12_OPTIMIZATION_READY = True

    FRESH_RECONSTRUCTION_UNIT_12_RESULT = {

        "status":
            "INITIALIZED",

        "skip_reason":
            "AWAITING_CONTINUOUS_SCAN",

        "submission_attempted":
            False,

        "demo_submission_attempted":
            False,

        "real_submission_attempted":
            False,

        "exchange_write":
            False,
    }

    log(
        "UNIT 12 SQLITE EXECUTION = ENABLED"
    )

    log(
        "UNIT 12 DIRECT EXECUTOR = READY"
    )

    log(
        "UNIT 12 INITIALIZATION = PASS"
    )

except Exception as exc:

    log(

        "UNIT 12 INITIALIZATION ERROR = "

        + str(exc)
    )

    log(
        "UNIT 12 STATUS = UNAVAILABLE"
    )


# ============================================================
# END COMPLETE LEAN UNIT 12
# UNIT 13 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE LEAN UNIT 13
# INDEPENDENT VIRTUAL POSITION MANAGEMENT
# E0 / B1 / B2 / B3 / B4 / B5
# INDEPENDENT TP1 / TP2 / TP3
# DIRECT MARKET CLOSE EXECUTION
# PERSISTENT TRANSACTION RECONCILIATION
# ZERO INDENTATION
# ============================================================

from contextlib import contextmanager


UNIT13_VERSION = "V11_LEAN_INDEPENDENT"

UNIT13_DB_PATH = (
    "/var/data/unit13_independent_v11.sqlite3"
)

UNIT13_LOCK = threading.RLock()

UNIT13_ZERO = Decimal("0")

UNIT13_HUNDRED = Decimal("100")

UNIT13_ENTRY_TYPES = (
    "E0", "B1", "B2", "B3", "B4", "B5"
)

UNIT13_PENDING_STATUSES = (
    "SUBMITTING",
    "ACK_UNKNOWN",
    "ACKNOWLEDGED",
    "PARTIALLY_FILLED",
)


# ============================================================
# 13.1 DECIMAL FOUNDATION
# ============================================================

def unit_13_D(value):

    number = Decimal(str(value))

    if not number.is_finite():

        raise ValueError(
            "UNIT 13 NONFINITE NUMBER"
        )

    return number


def unit_13_positive(value):

    number = unit_13_D(value)

    if number <= 0:

        raise ValueError(
            "UNIT 13 NONPOSITIVE NUMBER"
        )

    return number


def unit_13_amount(value):

    return format(
        unit_13_D(value), "f"
    )


def unit_13_floor(quantity, step):

    quantity = unit_13_D(quantity)

    step = unit_13_positive(step)

    return (

        quantity / step

    ).to_integral_value(

        rounding=ROUND_DOWN

    ) * step


def unit_13_ceil(quantity, step):

    quantity = unit_13_D(quantity)

    step = unit_13_positive(step)

    return (

        quantity / step

    ).to_integral_value(

        rounding=ROUND_UP

    ) * step


# ============================================================
# 13.2 INDEPENDENT SQLITE FOUNDATION
# ============================================================

@contextmanager
def unit_13_db():

    os.makedirs(

        os.path.dirname(
            UNIT13_DB_PATH
        ),

        exist_ok=True
    )

    db = sqlite3.connect(

        UNIT13_DB_PATH,

        timeout=30
    )

    db.row_factory = sqlite3.Row

    db.execute(
        "PRAGMA busy_timeout=30000"
    )

    db.execute(
        "PRAGMA foreign_keys=ON"
    )

    try:

        yield db

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()


def unit_13_initialize_database():

    with unit_13_db() as db:

        db.executescript("""

        CREATE TABLE IF NOT EXISTS lots (

            lot_id TEXT PRIMARY KEY,

            account_id TEXT NOT NULL,

            environment TEXT NOT NULL,

            market_symbol TEXT NOT NULL,

            order_symbol TEXT NOT NULL,

            entry_type TEXT NOT NULL,

            direction TEXT NOT NULL,

            entry_price TEXT NOT NULL,

            leverage TEXT NOT NULL,

            opening_quantity TEXT NOT NULL,

            quantity_step TEXT NOT NULL,

            minimum_quantity TEXT NOT NULL,

            price_step TEXT NOT NULL,

            contract_multiplier TEXT NOT NULL,

            tp1_quantity TEXT NOT NULL,

            tp2_quantity TEXT NOT NULL,

            tp3_quantity TEXT NOT NULL,

            favorable_peak TEXT,

            trailing_stop TEXT,

            exit_stage TEXT,

            created_at INTEGER NOT NULL,

            updated_at INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS
        close_orders (

            client_id TEXT PRIMARY KEY,

            lot_id TEXT NOT NULL,

            account_id TEXT NOT NULL,

            environment TEXT NOT NULL,

            order_symbol TEXT NOT NULL,

            direction TEXT NOT NULL,

            stage TEXT NOT NULL,

            requested_qty TEXT NOT NULL,

            filled_qty TEXT NOT NULL
                DEFAULT '0',

            average_fill_price TEXT,

            exchange_order_id TEXT,

            status TEXT NOT NULL,

            reason TEXT,

            response TEXT,

            created_at INTEGER NOT NULL,

            updated_at INTEGER NOT NULL,

            FOREIGN KEY(lot_id)
                REFERENCES lots(lot_id)
        );

        CREATE TABLE IF NOT EXISTS
        external_adjustments (

            transaction_id TEXT PRIMARY KEY,

            lot_id TEXT NOT NULL,

            action TEXT NOT NULL,

            quantity TEXT NOT NULL,

            fill_price TEXT,

            created_at INTEGER NOT NULL,

            FOREIGN KEY(lot_id)
                REFERENCES lots(lot_id)
        );

        CREATE INDEX IF NOT EXISTS
        unit13_lot_account_idx

        ON lots (
            account_id,
            order_symbol,
            direction
        );

        CREATE INDEX IF NOT EXISTS
        unit13_close_lot_idx

        ON close_orders (
            lot_id,
            status
        );

        """)


# ============================================================
# 13.3 EXCHANGE-EXECUTABLE TP ALLOCATION
#
# PRESERVE ORIGINAL ALLOCATION PRINCIPLE
# NO HARDCODED CONTRACT QUANTITY
# ============================================================

def unit_13_v4_allocation(

    total,

    step,

    pct1=10,

    pct2=20,

    minimum=None
):

    total = unit_13_positive(total)

    step = unit_13_positive(step)

    minimum = unit_13_positive(

        minimum
        if minimum is not None
        else step
    )

    pct1 = unit_13_positive(pct1)

    pct2 = unit_13_positive(pct2)

    if pct1 + pct2 >= 100:

        raise ValueError(
            "UNIT 13 INVALID TP ALLOCATION"
        )

    total_steps = int(

        total / step
    )

    minimum_steps = int(

        (minimum / step).to_integral_value(

            rounding=ROUND_UP
        )
    )

    q1 = 0

    q2 = 0

    q3 = 0

    if total_steps >= 3 * minimum_steps:

        q1 = max(

            minimum_steps,

            int(

                Decimal(total_steps)
                * pct1 / 100
            )
        )

        q1 = min(

            q1,

            total_steps
            - 2 * minimum_steps
        )

        q2 = max(

            minimum_steps,

            int(

                Decimal(total_steps)
                * pct2 / 100
            )
        )

        q2 = min(

            q2,

            total_steps
            - q1
            - minimum_steps
        )

        q3 = total_steps - q1 - q2

    elif total_steps >= 2 * minimum_steps:

        q1 = minimum_steps

        q2 = total_steps - q1

    elif total_steps >= minimum_steps:

        q1 = total_steps

    return (

        Decimal(q1) * step,

        Decimal(q2) * step,

        Decimal(q3) * step,
    )


# ============================================================
# 13.4 FEE-ADJUSTED NET ROI TARGETS
#
# ENTRY AND EXIT NOTIONAL FEES
# LONG / SHORT SYMMETRY
# ============================================================

def unit_13_net_roi_target(

    entry,

    leverage,

    direction,

    roi_percent,

    fee_percent,

    price_step
):

    entry = unit_13_positive(entry)

    leverage = unit_13_positive(leverage)

    step = unit_13_positive(price_step)

    fee = unit_13_D(

        fee_percent

    ) / 100

    roi = unit_13_D(

        roi_percent

    ) / (

        leverage * 100
    )

    if fee < 0 or fee >= 1:

        raise ValueError(
            "UNIT 13 INVALID FEE"
        )

    if direction == "LONG":

        raw = entry * (

            1 + fee + roi

        ) / (

            1 - fee
        )

        target = unit_13_ceil(

            raw, step
        )

    elif direction == "SHORT":

        raw = entry * (

            1 - fee - roi

        ) / (

            1 + fee
        )

        target = unit_13_floor(

            raw, step
        )

    else:

        raise ValueError(
            "UNIT 13 INVALID DIRECTION"
        )

    if target <= 0:

        raise ValueError(
            "UNIT 13 INVALID TP TARGET"
        )

    return target


def unit_13_target_reached(

    direction,

    mark,

    target
):

    mark = unit_13_positive(mark)

    target = unit_13_positive(target)

    if direction == "LONG":

        return mark >= target

    return mark <= target


def unit_13_stop_reached(

    direction,

    mark,

    stop
):

    mark = unit_13_positive(mark)

    stop = unit_13_positive(stop)

    if direction == "LONG":

        return mark <= stop

    return mark >= stop


# ============================================================
# 13.5 INDEPENDENT POSITION REGISTRATION
#
# E0 AND EACH BACKUP HAVE SEPARATE IDENTITIES
# ONLY CONFIRMED OPENING QUANTITIES
# ============================================================

def unit_13_register_position(

    transaction,

    contract,

    config
):

    lot_id = str(

        transaction["virtual_position_id"]
    )

    entry_type = transaction["entry_type"]

    direction = transaction["direction"]

    if entry_type not in UNIT13_ENTRY_TYPES:

        raise ValueError(
            "UNIT 13 INVALID ENTRY TYPE"
        )

    if direction not in ("LONG", "SHORT"):

        raise ValueError(
            "UNIT 13 INVALID POSITION SIDE"
        )

    quantity = unit_13_positive(

        transaction["confirmed_quantity"]
    )

    entry = unit_13_positive(

        transaction["entry_price"]
    )

    leverage = unit_13_positive(

        transaction["leverage"]
    )

    step = unit_13_positive(

        contract["quantity_step"]
    )

    minimum = unit_13_positive(

        contract["minimum_quantity"]
    )

    price_step = unit_13_positive(

        contract["price_step"]
    )

    multiplier = unit_13_positive(

        contract["contract_multiplier"]
    )

    strategy = config["strategy"]

    q1, q2, q3 = unit_13_v4_allocation(

        quantity,

        step,

        strategy.get(
            "tp1_allocation_percent", 10
        ),

        strategy.get(
            "tp2_allocation_percent", 20
        ),

        minimum
    )

    now = int(time.time())

    with UNIT13_LOCK:

        with unit_13_db() as db:

            db.execute("BEGIN IMMEDIATE")

            existing = db.execute("""

                SELECT *

                FROM lots

                WHERE lot_id = ?

            """, (lot_id,)).fetchone()

            if existing:

                identity = (

                    transaction["account_id"],

                    transaction[
                        "execution_environment"
                    ],

                    transaction["order_symbol"],

                    direction,

                    entry_type,
                )

                previous_identity = (

                    existing["account_id"],

                    existing["environment"],

                    existing["order_symbol"],

                    existing["direction"],

                    existing["entry_type"],
                )

                if identity != previous_identity:

                    raise RuntimeError(
                        "UNIT 13 LOT IDENTITY CONFLICT"
                    )

                old_quantity = unit_13_D(

                    existing["opening_quantity"]
                )

                if quantity <= old_quantity:

                    return lot_id

                activity = db.execute("""

                    SELECT 1

                    FROM close_orders

                    WHERE lot_id = ?

                    UNION ALL

                    SELECT 1

                    FROM external_adjustments

                    WHERE lot_id = ?

                    LIMIT 1

                """, (

                    lot_id,

                    lot_id

                )).fetchone()

                if activity:

                    raise RuntimeError(

                        "UNIT 13 LATE OPENING FILL "

                        "REQUIRES ATTRIBUTION"
                    )

                db.execute("""

                    UPDATE lots

                    SET

                        opening_quantity = ?,

                        entry_price = ?,

                        tp1_quantity = ?,

                        tp2_quantity = ?,

                        tp3_quantity = ?,

                        updated_at = ?

                    WHERE lot_id = ?

                """, (

                    str(quantity),

                    str(entry),

                    str(q1),

                    str(q2),

                    str(q3),

                    now,

                    lot_id
                ))

                return lot_id

            db.execute("""

                INSERT INTO lots (

                    lot_id,

                    account_id,

                    environment,

                    market_symbol,

                    order_symbol,

                    entry_type,

                    direction,

                    entry_price,

                    leverage,

                    opening_quantity,

                    quantity_step,

                    minimum_quantity,

                    price_step,

                    contract_multiplier,

                    tp1_quantity,

                    tp2_quantity,

                    tp3_quantity,

                    created_at,

                    updated_at
                )

                VALUES (

                    ?, ?, ?, ?, ?, ?,

                    ?, ?, ?, ?, ?, ?,

                    ?, ?, ?, ?, ?, ?,

                    ?
                )

            """, (

                lot_id,

                transaction["account_id"],

                transaction[
                    "execution_environment"
                ],

                transaction["market_symbol"],

                transaction["order_symbol"],

                entry_type,

                direction,

                str(entry),

                str(leverage),

                str(quantity),

                str(step),

                str(minimum),

                str(price_step),

                str(multiplier),

                str(q1),

                str(q2),

                str(q3),

                int(

                    transaction.get(
                        "created_at", now
                    )
                ),

                now
            ))

    log(

        "UNIT 13 REGISTERED "

        + entry_type

        + " LOT = "

        + lot_id

        + " QUANTITY = "

        + str(quantity)
    )

    return lot_id


# ============================================================
# 13.6 INDEPENDENT LOT DISCOVERY
# ============================================================

def unit_13_get_lot(lot_id):

    with unit_13_db() as db:

        row = db.execute("""

            SELECT *

            FROM lots

            WHERE lot_id = ?

        """, (lot_id,)).fetchone()

        return dict(row) if row else None


def unit_13_account_lots(account_id):

    with unit_13_db() as db:

        rows = db.execute("""

            SELECT *

            FROM lots

            WHERE account_id = ?

            ORDER BY created_at, lot_id

        """, (account_id,)).fetchall()

        return [

            dict(row)

            for row in rows
        ]


# ============================================================
# 13.7 INDEPENDENT ACTIVE POSITION ACCOUNTING
#
# ORIGINAL OPENING FILL
# MINUS CONFIRMED CLOSES
# MINUS HEDGE CLOSES
# PLUS CONFIRMED RECOVERY QUANTITIES
# ============================================================

def unit_13_lot_accounting(lot_id):

    with unit_13_db() as db:

        lot = db.execute("""

            SELECT *

            FROM lots

            WHERE lot_id = ?

        """, (lot_id,)).fetchone()

        if lot is None:

            raise ValueError(
                "UNIT 13 LOT NOT FOUND"
            )

        orders = db.execute("""

            SELECT *

            FROM close_orders

            WHERE lot_id = ?

        """, (lot_id,)).fetchall()

        adjustments = db.execute("""

            SELECT *

            FROM external_adjustments

            WHERE lot_id = ?

        """, (lot_id,)).fetchall()

    opened = unit_13_D(

        lot["opening_quantity"]
    )

    closed = UNIT13_ZERO

    hedge_closed = UNIT13_ZERO

    recovered = UNIT13_ZERO

    stage_fills = {}

    pending = []

    for row in orders:

        filled = unit_13_D(

            row["filled_qty"]
        )

        closed += filled

        stage = row["stage"]

        stage_fills[stage] = (

            stage_fills.get(

                stage,

                UNIT13_ZERO
            )

            + filled
        )

        if row["status"] in (

            UNIT13_PENDING_STATUSES
        ):

            pending.append(dict(row))

    for row in adjustments:

        quantity = unit_13_D(

            row["quantity"]
        )

        if row["action"] == "CLOSE":

            hedge_closed += quantity

        elif row["action"] == "RECOVER":

            recovered += quantity

    remaining = (

        opened

        + recovered

        - hedge_closed

        - closed
    )

    if remaining < 0:

        raise RuntimeError(

            "UNIT 13 NEGATIVE LOT REMAINING"
        )

    return {

        "lot_id":
            lot_id,

        "opening_quantity":
            opened,

        "tp_closed_quantity":
            closed,

        "hedge_closed_quantity":
            hedge_closed,

        "recovered_quantity":
            recovered,

        "remaining_quantity":
            remaining,

        "stage_fills":
            stage_fills,

        "pending_orders":
            pending,

        "closed":
            remaining == 0,
    }


# ============================================================
# 13.8 CONFIRMED HEDGE / RECOVERY HANDOVER
#
# UNIT 14 MUST SUPPLY THE EXACT LOT ID
# NO AGGREGATE POSITION SIZE ATTRIBUTION
# ============================================================

def unit_13_record_external_adjustment(

    transaction_id,

    lot_id,

    action,

    confirmed_quantity,

    fill_price=None
):

    if action not in (

        "CLOSE", "RECOVER"
    ):

        raise ValueError(
            "UNIT 13 INVALID ADJUSTMENT"
        )

    quantity = unit_13_positive(

        confirmed_quantity
    )

    with UNIT13_LOCK:

        accounting = (

            unit_13_lot_accounting(
                lot_id
            )
        )

        with unit_13_db() as db:

            db.execute("BEGIN IMMEDIATE")

            existing = db.execute("""

                SELECT *

                FROM external_adjustments

                WHERE transaction_id = ?

            """, (

                transaction_id,

            )).fetchone()

            previous = UNIT13_ZERO

            if existing:

                if (

                    existing["lot_id"] != lot_id

                    or existing["action"] != action
                ):

                    raise RuntimeError(

                        "UNIT 13 ADJUSTMENT "

                        "IDENTITY CONFLICT"
                    )

                previous = unit_13_D(

                    existing["quantity"]
                )

                if quantity <= previous:

                    return accounting

            delta = quantity - previous

            if (

                action == "CLOSE"

                and delta > accounting[
                    "remaining_quantity"
                ]
            ):

                raise RuntimeError(

                    "UNIT 13 EXTERNAL CLOSE "

                    "EXCEEDS LOT QUANTITY"
                )

            if action == "RECOVER":

                outstanding = (

                    accounting[
                        "hedge_closed_quantity"
                    ]

                    - accounting[
                        "recovered_quantity"
                    ]
                )

                if delta > outstanding:

                    raise RuntimeError(

                        "UNIT 13 RECOVERY "

                        "EXCEEDS HEDGE CLOSES"
                    )

            db.execute("""

                INSERT INTO external_adjustments (

                    transaction_id,

                    lot_id,

                    action,

                    quantity,

                    fill_price,

                    created_at
                )

                VALUES (?, ?, ?, ?, ?, ?)

                ON CONFLICT(transaction_id)

                DO UPDATE SET

                    quantity =
                        excluded.quantity,

                    fill_price =
                        excluded.fill_price

            """, (

                transaction_id,

                lot_id,

                action,

                str(quantity),

                str(fill_price)
                if fill_price is not None
                else None,

                int(time.time())
            ))

        return unit_13_lot_accounting(
            lot_id
        )


# ============================================================
# 13.9 IMPORT CONFIRMED E0 TRANSACTIONS
#
# TERMINAL OPENING ORDERS ONLY
# AVOID REPLANNING PARTIALLY OPENED LOTS
# ============================================================

def unit_13_import_e0(

    context,

    config,

    contracts
):

    transactions = (

        unit_12_confirmed_transactions(

            context["account_id"]
        )
    )

    imported = []

    for transaction in transactions:

        if transaction["status"] not in (

            "FILLED",

            "CANCELED",

            "REJECTED"
        ):

            continue

        if transaction[
            "execution_environment"
        ] != context["environment"]:

            continue

        symbol = transaction[
            "order_symbol"
        ]

        contract = contracts.get(symbol)

        if contract is None:

            log(

                "UNIT 13 CONTRACT "

                "UNAVAILABLE = "

                + symbol
            )

            continue

        try:

            lot_id = (

                unit_13_register_position(

                    transaction,

                    contract,

                    config
                )
            )

            imported.append(lot_id)

        except Exception as exc:

            log(

                "UNIT 13 E0 IMPORT ERROR = "

                + str(exc)
            )

    return imported


# ============================================================
# 13.10 DIRECT TP CLOSE PAYLOAD
#
# SAME WORKING SIX-FIELD WEEX FORMAT
# ============================================================

def unit_13_close_payload(

    lot,

    quantity,

    client_id
):

    direction = lot["direction"]

    return {

        "symbol":
            lot["order_symbol"],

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
            client_id,
    }


# ============================================================
# 13.11 PERSISTENT CLOSE ORDER CLAIM
#
# PREVENT DUPLICATE CLOSE ORDERS
# ============================================================

def unit_13_claim_close(

    lot,

    stage,

    quantity
):

    lot_id = lot["lot_id"]

    quantity = unit_13_positive(

        quantity
    )

    with UNIT13_LOCK:

        accounting = (

            unit_13_lot_accounting(
                lot_id
            )
        )

        if accounting["pending_orders"]:

            return None

        if quantity > accounting[
            "remaining_quantity"
        ]:

            return None

        with unit_13_db() as db:

            db.execute("BEGIN IMMEDIATE")

            pending = db.execute("""

                SELECT client_id

                FROM close_orders

                WHERE account_id = ?

                AND order_symbol = ?

                AND direction = ?

                AND status IN (

                    'SUBMITTING',

                    'ACK_UNKNOWN',

                    'ACKNOWLEDGED',

                    'PARTIALLY_FILLED'
                )

                LIMIT 1

            """, (

                lot["account_id"],

                lot["order_symbol"],

                lot["direction"]

            )).fetchone()

            if pending:

                return None

            attempt = db.execute("""

                SELECT COUNT(*)

                FROM close_orders

                WHERE lot_id = ?

                AND stage = ?

            """, (

                lot_id,

                stage

            )).fetchone()[0] + 1

            identity = json.dumps([

                lot_id,

                stage,

                attempt
            ])

            client_id = (

                "U13"

                + hashlib.sha256(

                    identity.encode("utf-8")

                ).hexdigest()[:29]
            )

            now = int(time.time())

            db.execute("""

                INSERT INTO close_orders (

                    client_id,

                    lot_id,

                    account_id,

                    environment,

                    order_symbol,

                    direction,

                    stage,

                    requested_qty,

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

                lot_id,

                lot["account_id"],

                lot["environment"],

                lot["order_symbol"],

                lot["direction"],

                stage,

                str(quantity),

                "SUBMITTING",

                now,

                now
            ))

            return client_id


# ============================================================
# 13.12 CLOSE TRANSACTION LOOKUP
# ============================================================

def unit_13_get_close(client_id):

    with unit_13_db() as db:

        row = db.execute("""

            SELECT *

            FROM close_orders

            WHERE client_id = ?

        """, (client_id,)).fetchone()

        return dict(row) if row else None


# ============================================================
# 13.13 CLOSE TRANSACTION UPDATE
#
# CONFIRMED QUANTITY IS CUMULATIVE
# PER INDIVIDUAL CLOSE ORDER
# ============================================================

def unit_13_update_close(

    client_id,

    status,

    filled=None,

    average_price=None,

    exchange_order_id=None,

    reason=None,

    response=None
):

    with UNIT13_LOCK:

        with unit_13_db() as db:

            db.execute("BEGIN IMMEDIATE")

            old = db.execute("""

                SELECT *

                FROM close_orders

                WHERE client_id = ?

            """, (client_id,)).fetchone()

            if old is None:

                raise RuntimeError(
                    "UNIT 13 CLOSE NOT FOUND"
                )

            previous = unit_13_D(

                old["filled_qty"]
            )

            quantity = (

                previous

                if filled is None

                else unit_13_D(filled)
            )

            if quantity < previous:

                quantity = previous

                average_price = None

            if quantity > unit_13_D(

                old["requested_qty"]
            ):

                raise RuntimeError(

                    "UNIT 13 FILL EXCEEDS "

                    "REQUESTED CLOSE"
                )

            if old["status"] == "FILLED":

                status = "FILLED"

            db.execute("""

                UPDATE close_orders

                SET

                    status = ?,

                    filled_qty = ?,

                    average_fill_price =
                        COALESCE(
                            ?,
                            average_fill_price
                        ),

                    exchange_order_id =
                        COALESCE(
                            ?,
                            exchange_order_id
                        ),

                    reason = ?,

                    response =
                        COALESCE(
                            ?,
                            response
                        ),

                    updated_at = ?

                WHERE client_id = ?

            """, (

                status,

                str(quantity),

                str(average_price)
                if average_price is not None
                else None,

                str(exchange_order_id)
                if exchange_order_id
                else None,

                reason,

                json.dumps(

                    response,

                    default=str

                )
                if response is not None
                else None,

                int(time.time()),

                client_id
            ))

    return unit_13_get_close(client_id)


# ============================================================
# 13.14 EXACT CLOSE ORDER RECONCILIATION
# ============================================================

def unit_13_reconcile_close(

    order,

    context,

    history=None
):

    if (

        order["account_id"]

        != context["account_id"]

        or order["environment"]

        != context["environment"]
    ):

        raise RuntimeError(

            "UNIT 13 ACCOUNT MISMATCH"
        )

    if history is None:

        history = unit_12_order_history(

            order["order_symbol"],

            context
        )

    record = unit_12_find_history_order(

        order,

        history
    )

    if record is None:

        if order["status"] == "SUBMITTING":

            return unit_13_update_close(

                order["client_id"],

                "ACK_UNKNOWN",

                reason="AWAITING_HISTORY"
            )

        return order

    filled, average = (

        unit_12_fill_details(record)
    )

    exchange_status = str(

        record.get("status", "")

    ).upper()

    requested = unit_13_D(

        order["requested_qty"]
    )

    if (

        exchange_status == "FILLED"

        and filled >= requested
    ):

        status = "FILLED"

    elif exchange_status in (

        "CANCELED",

        "CANCELLED",

        "EXPIRED"
    ):

        status = "CANCELED"

    elif (

        exchange_status == "REJECTED"

        and filled == 0
    ):

        status = "REJECTED"

    elif filled > 0:

        status = "PARTIALLY_FILLED"

    else:

        status = "ACKNOWLEDGED"

    return unit_13_update_close(

        client_id=order["client_id"],

        status=status,

        filled=filled,

        average_price=average,

        exchange_order_id=record.get(

            "orderId"
        ),

        reason=exchange_status,

        response=record
    )


# ============================================================
# 13.15 INDEPENDENT PENDING CLOSE RECONCILIATION
#
# RUN EVEN WITHOUT A NEW ENTRY SIGNAL
# ============================================================

def unit_13_reconcile_pending(context):

    with unit_13_db() as db:

        rows = db.execute("""

            SELECT *

            FROM close_orders

            WHERE account_id = ?

            AND (

                status IN (

                    'SUBMITTING',

                    'ACK_UNKNOWN',

                    'ACKNOWLEDGED',

                    'PARTIALLY_FILLED'
                )

                OR (

                    CAST(filled_qty AS REAL) > 0

                    AND average_fill_price
                        IS NULL
                )
            )

            ORDER BY created_at

        """, (

            context["account_id"],

        )).fetchall()

    histories = {}

    results = []

    for row in rows:

        order = dict(row)

        symbol = order["order_symbol"]

        try:

            if symbol not in histories:

                histories[symbol] = (

                    unit_12_order_history(

                        symbol,

                        context
                    )
                )

            updated = (

                unit_13_reconcile_close(

                    order,

                    context,

                    histories[symbol]
                )
            )

            results.append(updated)

        except Exception as exc:

            log(

                "UNIT 13 RECONCILIATION ERROR = "

                + str(exc)
            )

    return results


# ============================================================
# 13.16 DIRECT TP EXECUTOR
#
# NO AVAILABLE FUNDS CHECK
# NO BOT_MODE CHECK
# NO NEW ENTRY QUALIFICATION
# ============================================================

def unit_13_execute_close(

    lot,

    stage,

    requested,

    exchange_active_size,

    context
):

    if (

        lot["account_id"]

        != context["account_id"]

        or lot["environment"]

        != context["environment"]
    ):

        raise RuntimeError(

            "UNIT 13 EXECUTION ACCOUNT MISMATCH"
        )

    accounting = (

        unit_13_lot_accounting(

            lot["lot_id"]
        )
    )

    remaining = accounting[

        "remaining_quantity"
    ]

    step = unit_13_positive(

        lot["quantity_step"]
    )

    minimum = unit_13_positive(

        lot["minimum_quantity"]
    )

    quantity = unit_13_floor(

        min(

            unit_13_D(requested),

            remaining,

            unit_13_D(
                exchange_active_size
            )
        ),

        step
    )

    if quantity < minimum:

        return {

            "status":
                "BELOW_EXECUTABLE_QUANTITY",

            "quantity":
                str(quantity),
        }

    client_id = unit_13_claim_close(

        lot,

        stage,

        quantity
    )

    if client_id is None:

        return {

            "status":
                "CLOSE_RECONCILIATION_PENDING"
        }

    payload = unit_13_close_payload(

        lot,

        quantity,

        client_id
    )

    log(

        "UNIT 13 DIRECT "

        + lot["entry_type"]

        + " "

        + stage

        + " PAYLOAD = "

        + json.dumps(payload)
    )

    try:

        http_status, response = (

            unit_12_submit_order(

                payload,

                context
            )
        )

        details = (

            unit_12_response_details(

                http_status,

                response
            )
        )

        order = unit_13_update_close(

            client_id,

            details["status"],

            exchange_order_id=details[

                "exchange_order_id"
            ],

            reason=details["reason"],

            response=response
        )

    except Exception as exc:

        order = unit_13_update_close(

            client_id,

            "ACK_UNKNOWN",

            reason=type(exc).__name__
        )

    if order["status"] != "REJECTED":

        try:

            order = (

                unit_13_reconcile_close(

                    order,

                    context
                )
            )

        except Exception as exc:

            log(

                "UNIT 13 IMMEDIATE "

                "RECONCILIATION ERROR = "

                + str(exc)
            )

    return order


# ============================================================
# 13.17 TP STAGE COMPLETION
# ============================================================

def unit_13_stage_completed(

    lot,

    accounting,

    stage
):

    key = {

        "TP1": "tp1_quantity",

        "TP2": "tp2_quantity",

        "TP3": "tp3_quantity",

    }[stage]

    planned = unit_13_D(

        lot[key]
    )

    filled = accounting[

        "stage_fills"

    ].get(

        stage,

        UNIT13_ZERO
    )

    return (

        planned == 0

        or filled >= planned
    )


# ============================================================
# 13.18 PERSISTENT TRAILING PROFIT
#
# FAVORABLE PEAK ONLY MOVES FAVORABLY
# TRAILING STOP NEVER LOOSENS
# ============================================================

def unit_13_update_trailing(

    lot,

    mark,

    break_even,

    trailing_percent
):

    mark = unit_13_positive(mark)

    break_even = unit_13_positive(

        break_even
    )

    fraction = unit_13_positive(

        trailing_percent

    ) / 100

    direction = lot["direction"]

    with unit_13_db() as db:

        db.execute("BEGIN IMMEDIATE")

        row = db.execute("""

            SELECT

                favorable_peak,

                trailing_stop

            FROM lots

            WHERE lot_id = ?

        """, (

            lot["lot_id"],

        )).fetchone()

        old_peak = (

            unit_13_D(
                row["favorable_peak"]
            )

            if row["favorable_peak"]
                is not None

            else mark
        )

        old_stop = (

            unit_13_D(
                row["trailing_stop"]
            )

            if row["trailing_stop"]
                is not None

            else None
        )

        if direction == "LONG":

            peak = max(

                mark, old_peak
            )

            stop = max(

                break_even,

                peak * (1 - fraction)
            )

            if old_stop is not None:

                stop = max(

                    stop, old_stop
                )

        else:

            peak = min(

                mark, old_peak
            )

            stop = min(

                break_even,

                peak * (1 + fraction)
            )

            if old_stop is not None:

                stop = min(

                    stop, old_stop
                )

        db.execute("""

            UPDATE lots

            SET

                favorable_peak = ?,

                trailing_stop = ?,

                updated_at = ?

            WHERE lot_id = ?

        """, (

            str(peak),

            str(stop),

            int(time.time()),

            lot["lot_id"]
        ))

    return peak, stop


# ============================================================
# 13.19 PERSISTENT EXIT INTENT
#
# ONCE BREAK-EVEN OR TP3 TRIGGERS,
# COMPLETE THE REMAINING EXECUTABLE CLOSE
# ============================================================

def unit_13_set_exit_stage(

    lot_id,

    stage
):

    with unit_13_db() as db:

        db.execute("""

            UPDATE lots

            SET

                exit_stage = COALESCE(

                    exit_stage,

                    ?
                ),

                updated_at = ?

            WHERE lot_id = ?

        """, (

            stage,

            int(time.time()),

            lot_id
        ))


# ============================================================
# 13.20 INDEPENDENT TP POSITION MANAGEMENT
# ============================================================

def unit_13_manage_position(

    lot,

    mark,

    exchange_active_size,

    config,

    context,

    dynamic_atr=None
):

    strategy = config["strategy"]

    lot_id = lot["lot_id"]

    mark = unit_13_positive(mark)

    direction = lot["direction"]

    entry = unit_13_positive(

        lot["entry_price"]
    )

    leverage = unit_13_positive(

        lot["leverage"]
    )

    step = unit_13_positive(

        lot["price_step"]
    )

    fee = unit_13_D(

        strategy.get(

            "futures_taker_fee_percent",

            "0.08"
        )
    )

    floor1 = unit_13_D(

        strategy.get(

            "tp1_net_roi_floor_percent",

            20
        )
    )

    floor2 = unit_13_D(

        strategy.get(

            "tp2_net_roi_floor_percent",

            40
        )
    )

    target1 = unit_13_net_roi_target(

        entry,

        leverage,

        direction,

        floor1,

        fee,

        step
    )

    target2 = unit_13_net_roi_target(

        entry,

        leverage,

        direction,

        floor2,

        fee,

        step
    )

    if direction == "LONG":

        target2 = max(

            target2,

            target1 + step
        )

    else:

        target2 = min(

            target2,

            target1 - step
        )

    break_even = (

        unit_13_net_roi_target(

            entry,

            leverage,

            direction,

            0,

            fee,

            step
        )
    )

    accounting = (

        unit_13_lot_accounting(
            lot_id
        )
    )

    remaining = accounting[

        "remaining_quantity"
    ]

    tp1_done = unit_13_stage_completed(

        lot,

        accounting,

        "TP1"
    )

    tp2_done = unit_13_stage_completed(

        lot,

        accounting,

        "TP2"
    )

    result = {

        "lot_id":
            lot_id,

        "entry_type":
            lot["entry_type"],

        "symbol":
            lot["order_symbol"],

        "direction":
            direction,

        "entry":
            str(entry),

        "mark":
            str(mark),

        "leverage":
            str(leverage),

        "remaining":
            str(remaining),

        "tp1_target":
            str(target1),

        "tp2_target":
            str(target2),

        "tp1_quantity":
            lot["tp1_quantity"],

        "tp2_quantity":
            lot["tp2_quantity"],

        "tp3_quantity":
            lot["tp3_quantity"],

        "tp1_completed":
            tp1_done,

        "tp2_completed":
            tp2_done,

        "break_even":
            str(break_even),

        "tp3_armed":
            False,

        "trailing_stop":
            None,

        "action":
            "NONE",

        "status":
            "MONITORING",
    }

    def finish(status, action="NONE"):

        result["status"] = status

        result["action"] = action

        log(

            "UNIT 13 "

            + lot["entry_type"]

            + " "

            + direction

            + " "

            + json.dumps(

                result,

                default=str
            )
        )

        return result

    if remaining <= 0:

        return finish("NO_ACTIVE_QUANTITY")

    if accounting["pending_orders"]:

        return finish(

            "CLOSE_RECONCILIATION_PENDING"
        )

    if unit_13_D(

        exchange_active_size

    ) <= 0:

        return finish(

            "NO_EXCHANGE_ACTIVE_QUANTITY"
        )

    # --------------------------------------------------------
    # CONTINUE PREVIOUSLY TRIGGERED FULL EXIT
    # --------------------------------------------------------

    if lot.get("exit_stage"):

        stage = lot["exit_stage"]

        order = unit_13_execute_close(

            lot,

            stage,

            remaining,

            exchange_active_size,

            context
        )

        result["order"] = order

        return finish(

            order["status"],

            stage
        )

    # --------------------------------------------------------
    # TP1 DIRECT EXECUTION
    # --------------------------------------------------------

    if not tp1_done:

        if unit_13_target_reached(

            direction,

            mark,

            target1
        ):

            filled = accounting[

                "stage_fills"

            ].get(

                "TP1",

                UNIT13_ZERO
            )

            outstanding = (

                unit_13_D(
                    lot["tp1_quantity"]
                )

                - filled
            )

            order = unit_13_execute_close(

                lot,

                "TP1",

                outstanding,

                exchange_active_size,

                context
            )

            result["order"] = order

            return finish(

                order["status"],

                "TP1"
            )

        return finish(

            "AWAITING_TP1"
        )

    # --------------------------------------------------------
    # TP2 DIRECT EXECUTION
    # --------------------------------------------------------

    if not tp2_done:

        if unit_13_target_reached(

            direction,

            mark,

            target2
        ):

            filled = accounting[

                "stage_fills"

            ].get(

                "TP2",

                UNIT13_ZERO
            )

            outstanding = (

                unit_13_D(
                    lot["tp2_quantity"]
                )

                - filled
            )

            order = unit_13_execute_close(

                lot,

                "TP2",

                outstanding,

                exchange_active_size,

                context
            )

            result["order"] = order

            return finish(

                order["status"],

                "TP2"
            )

        # ----------------------------------------------------
        # POST-TP1 BREAK-EVEN
        # ----------------------------------------------------

        if (

            unit_13_D(

                lot["tp1_quantity"]

            ) > 0

            and unit_13_stop_reached(

                direction,

                mark,

                break_even
            )
        ):

            unit_13_set_exit_stage(

                lot_id,

                "BE"
            )

            order = unit_13_execute_close(

                lot,

                "BE",

                remaining,

                exchange_active_size,

                context
            )

            result["order"] = order

            return finish(

                order["status"],

                "BE"
            )

        return finish(

            "TP1_COMPLETE_AWAITING_TP2"
        )

    # --------------------------------------------------------
    # TP3 TRAILING PROFIT
    # --------------------------------------------------------

    if unit_13_D(

        lot["tp3_quantity"]

    ) <= 0:

        return finish(

            "TP_ALLOCATION_EXHAUSTED"
        )

    trail_reference = unit_13_positive(

        strategy.get(

            "tp3_trailing_reference_percent",

            "0.20"
        )
    )

    trail_minimum = unit_13_positive(

        strategy.get(

            "tp3_trailing_min_percent",

            "0.10"
        )
    )

    trail_maximum = unit_13_positive(

        strategy.get(

            "tp3_trailing_max_percent",

            "0.40"
        )
    )

    trail_percent = trail_reference

    if dynamic_atr is not None:

        atr = unit_13_positive(

            dynamic_atr
        )

        trail_percent = (

            atr / mark * 100
        )

    trail_percent = max(

        trail_minimum,

        min(

            trail_maximum,

            trail_percent
        )
    )

    peak, stop = unit_13_update_trailing(

        lot,

        mark,

        break_even,

        trail_percent
    )

    result.update({

        "tp3_armed":
            True,

        "favorable_peak":
            str(peak),

        "trailing_stop":
            str(stop),

        "trailing_percent":
            str(trail_percent),
    })

    if unit_13_stop_reached(

        direction,

        mark,

        stop
    ):

        unit_13_set_exit_stage(

            lot_id,

            "TP3"
        )

        order = unit_13_execute_close(

            lot,

            "TP3",

            remaining,

            exchange_active_size,

            context
        )

        result["order"] = order

        return finish(

            order["status"],

            "TP3"
        )

    return finish("TP3_ARMED")


# ============================================================
# 13.21 EXCHANGE POSITION SIZE DISCOVERY
#
# LONG AND SHORT ACCOUNTED SEPARATELY
# NO CUMULATIVE OPEN SIZE
# ============================================================

def unit_13_position_sizes(

    positions
):

    sizes = {}

    for position in positions:

        symbol = str(

            position.get("symbol", "")

        ).upper()

        direction = str(

            position.get("side")

            or position.get(
                "positionSide"
            )

            or ""

        ).upper()

        if direction not in (

            "LONG", "SHORT"
        ):

            continue

        size = unit_13_D(

            position.get("size") or 0
        )

        if size <= 0:

            continue

        key = (

            symbol,

            direction
        )

        sizes[key] = (

            sizes.get(

                key,

                UNIT13_ZERO
            )

            + size
        )

    return sizes


# ============================================================
# 13.22 INDEPENDENT TRANSACTION HANDOVER
#
# AVAILABLE TO UNIT 14 AND UNIT 15
# ============================================================

def unit_13_confirmed_transactions(

    account_id,

    lot_id=None
):

    with unit_13_db() as db:

        query = """

            SELECT

                c.*,

                l.entry_type,

                l.market_symbol,

                l.entry_price,

                l.leverage,

                l.contract_multiplier

            FROM close_orders c

            JOIN lots l

                ON l.lot_id = c.lot_id

            WHERE c.account_id = ?

            AND CAST(
                c.filled_qty AS REAL
            ) > 0
        """

        parameters = [account_id]

        if lot_id is not None:

            query += """

                AND c.lot_id = ?
            """

            parameters.append(lot_id)

        query += """

            ORDER BY c.created_at
        """

        rows = db.execute(

            query,

            parameters

        ).fetchall()

        return [

            dict(row)

            for row in rows
        ]


def unit_13_transaction_handover(

    account_id
):

    lots = unit_13_account_lots(

        account_id
    )

    result = []

    for lot in lots:

        accounting = (

            unit_13_lot_accounting(

                lot["lot_id"]
            )
        )

        result.append({

            **lot,

            "accounting":
                accounting,

            "tp1_completed":

                unit_13_stage_completed(

                    lot,

                    accounting,

                    "TP1"
                ),

            "tp2_completed":

                unit_13_stage_completed(

                    lot,

                    accounting,

                    "TP2"
                ),
        })

    return result


# ============================================================
# 13.23 INDEPENDENT UNIT 13 SCAN
#
# DOES NOT REQUIRE UNIT 6 - UNIT 12 ENTRY READY
#
# CONTRACTS:
# DICTIONARY KEYED BY ACTUAL ORDER SYMBOL
#
# POSITIONS:
# FRESH EXCHANGE POSITION RECORDS
#
# MARKS:
# DICTIONARY KEYED BY MARKET SYMBOL
# ============================================================

def fresh_reconstruction_unit_13(

    config,

    context,

    positions,

    contracts,

    marks=None,

    atr_values=None
):

    marks = dict(marks or {})

    atr_values = dict(

        atr_values or {}
    )

    account_id = context["account_id"]

    result = {

        "version":
            UNIT13_VERSION,

        "account_id":
            account_id,

        "status":
            "MONITORING",

        "managed_positions":
            [],

        "unattributed_positions":
            [],

        "confirmed_transactions":
            [],

        "errors":
            [],
    }

    with UNIT13_LOCK:

        # ----------------------------------------------------
        # RECONCILE OLD CLOSE ORDERS FIRST
        # ----------------------------------------------------

        reconciled = (

            unit_13_reconcile_pending(

                context
            )
        )

        # A fresh position snapshot is required
        # after newly reconciled closing fills.

        if reconciled:

            result["status"] = (

                "POSITION_REFRESH_REQUIRED"
            )

            result["confirmed_transactions"] = (

                unit_13_confirmed_transactions(

                    account_id
                )
            )

            return result

        # ----------------------------------------------------
        # IMPORT E0 CONFIRMED OPENING TRANSACTIONS
        # ----------------------------------------------------

        unit_13_import_e0(

            context,

            config,

            contracts
        )

        sizes = unit_13_position_sizes(

            positions
        )

        lots = unit_13_account_lots(

            account_id
        )

        active_lots = []

        attributed = {}

        for lot in lots:

            if lot["environment"] != (

                context["environment"]
            ):

                continue

            try:

                accounting = (

                    unit_13_lot_accounting(

                        lot["lot_id"]
                    )
                )

                remaining = accounting[

                    "remaining_quantity"
                ]

                if remaining <= 0:

                    continue

                key = (

                    lot["order_symbol"],

                    lot["direction"]
                )

                attributed[key] = (

                    attributed.get(

                        key,

                        UNIT13_ZERO
                    )

                    + remaining
                )

                active_lots.append(lot)

            except Exception as exc:

                result["errors"].append(

                    str(exc)
                )

        # ----------------------------------------------------
        # IDENTIFY EXISTING UNATTRIBUTED POSITIONS
        #
        # DO NOT INVENT OPENING TRANSACTIONS
        # ----------------------------------------------------

        for key, size in sizes.items():

            known = attributed.get(

                key,

                UNIT13_ZERO
            )

            if size > known:

                result[

                    "unattributed_positions"

                ].append({

                    "symbol":
                        key[0],

                    "direction":
                        key[1],

                    "exchange_size":
                        str(size),

                    "attributed_size":
                        str(known),

                    "unattributed_size":
                        str(size - known),
                })

        # ----------------------------------------------------
        # MANAGE EACH INDEPENDENT VIRTUAL POSITION
        # ----------------------------------------------------

        submitted_keys = set()

        for lot in active_lots:

            key = (

                lot["order_symbol"],

                lot["direction"]
            )

            if key in submitted_keys:

                continue

            active_size = sizes.get(

                key,

                UNIT13_ZERO
            )

            if active_size < attributed[key]:

                result["errors"].append(

                    "POSITION_ATTRIBUTION_MISMATCH: "

                    + str(key)
                )

                continue

            market_symbol = lot[

                "market_symbol"
            ]

            try:

                if market_symbol not in marks:

                    snapshot = weex_mark_price(

                        market_symbol
                    )

                    marks[market_symbol] = (

                        snapshot["price"]
                    )

                managed = (

                    unit_13_manage_position(

                        lot,

                        marks[market_symbol],

                        active_size,

                        config,

                        context,

                        atr_values.get(

                            market_symbol
                        )
                    )
                )

                result[

                    "managed_positions"

                ].append(managed)

                if managed.get("order"):

                    submitted_keys.add(key)

            except Exception as exc:

                result["errors"].append(

                    lot["lot_id"]

                    + ": "

                    + str(exc)
                )

                log(

                    "UNIT 13 LOT ERROR = "

                    + str(exc)
                )

        result["confirmed_transactions"] = (

            unit_13_confirmed_transactions(

                account_id
            )
        )

        log(

            "UNIT 13 ACTIVE LOTS = "

            + str(len(active_lots))
        )

        log(

            "UNIT 13 UNATTRIBUTED POSITIONS = "

            + str(

                len(

                    result[
                        "unattributed_positions"
                    ]
                )
            )
        )

        log(

            "UNIT 13 STATUS = "

            + result["status"]
        )

        return result


# ============================================================
# 13.24 UNIVERSAL HYBRID ADAPTER
#
# INDEPENDENT OF NEW ENTRY PIPELINE
# ============================================================

def fresh_unit_13_hybrid_adapter(

    execution_config,

    account_context,

    positions,

    contracts,

    marks=None,

    atr_values=None
):

    return fresh_reconstruction_unit_13(

        execution_config,

        account_context,

        positions,

        contracts,

        marks,

        atr_values
    )


# ============================================================
# 13.25 INDEPENDENT STARTUP INITIALIZATION
# ============================================================

FRESH_UNIT_13_VALIDATION_READY = False

FRESH_UNIT_13_OPTIMIZATION_READY = False

FRESH_RECONSTRUCTION_UNIT_13_RESULT = None

try:

    unit_13_initialize_database()

    FRESH_UNIT_13_OPTIMIZATION_READY = True

    FRESH_RECONSTRUCTION_UNIT_13_RESULT = {

        "version":
            UNIT13_VERSION,

        "status":
            "INITIALIZED",

        "reason":
            "AWAITING_CONTINUOUS_SCAN",

        "exchange_write":
            False,
    }

    log(

        "UNIT 13 VERSION = "

        + UNIT13_VERSION
    )

    log(

        "UNIT 13 SQLITE = ENABLED"
    )

    log(

        "UNIT 13 INDEPENDENT LOTS = ENABLED"
    )

    log(

        "UNIT 13 TP1 TP2 TP3 = ENABLED"
    )

    log(

        "UNIT 13 BREAK EVEN = ENABLED"
    )

    log(

        "UNIT 13 TRAILING PROFIT = ENABLED"
    )

    log(

        "UNIT 13 INITIALIZATION = PASS"
    )

except Exception as exc:

    log(

        "UNIT 13 INITIALIZATION ERROR = "

        + str(exc)
    )

    log(

        "UNIT 13 STATUS = UNAVAILABLE"
    )


# ============================================================
# END COMPLETE LEAN UNIT 13
# UNIT 14 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE RECONSTRUCTED UNIT 14
# VERSION V8 LEAN INDEPENDENT EXECUTION
# PART 1 OF 4
# PERSISTENT HEDGE AND BACKUP FOUNDATION
# ZERO INDENTATION
# ============================================================

UNIT14_VERSION = "V8_LEAN_INDEPENDENT"

UNIT14_DB_PATH = "/var/data/unit14_execution_v8.sqlite3"

UNIT14_LOCK = UNIT13_LOCK

UNIT14_ZERO = Decimal("0")

UNIT14_ONE = Decimal("1")

UNIT14_PENDING = (
    "SUBMITTING",
    "ACK_UNKNOWN",
    "ACKNOWLEDGED",
    "PARTIALLY_FILLED",
)

UNIT14_TERMINAL = (
    "FILLED",
    "CANCELED",
    "REJECTED",
)

UNIT14_HEDGE_STAGES = (
    "H1",
    "H2",
    "R1",
    "R2",
)

UNIT14_BACKUP_STAGES = (
    "B1",
    "B2",
    "B3",
    "B4",
    "B5",
)


# ============================================================
# 14.1 DECIMAL FOUNDATION
# ============================================================

def unit_14_D(value):

    return unit_13_D(value)


def unit_14_positive(value):

    return unit_13_positive(value)


def unit_14_floor(value, step):

    return unit_13_floor(value, step)


def unit_14_ceil(value, step):

    return unit_13_ceil(value, step)


def unit_14_amount(value):

    return format(unit_14_D(value), "f")


def unit_14_opposite(direction):

    if direction == "LONG":
        return "SHORT"

    if direction == "SHORT":
        return "LONG"

    raise ValueError(
        "UNIT 14 INVALID DIRECTION"
    )


# ============================================================
# 14.2 PERSISTENT DATABASE CONNECTION
# ============================================================

@contextmanager
def unit_14_db():

    os.makedirs(
        os.path.dirname(UNIT14_DB_PATH),
        exist_ok=True
    )

    db = sqlite3.connect(
        UNIT14_DB_PATH,
        timeout=30
    )

    db.row_factory = sqlite3.Row

    db.execute(
        "PRAGMA busy_timeout=30000"
    )

    db.execute(
        "PRAGMA foreign_keys=ON"
    )

    try:

        yield db

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()


# ============================================================
# 14.3 DATABASE INITIALIZATION
# ============================================================

def unit_14_initialize_database():

    with unit_14_db() as db:

        db.executescript("""

        CREATE TABLE IF NOT EXISTS hedge_cycles (

            cycle_id TEXT PRIMARY KEY,

            lot_id TEXT NOT NULL UNIQUE,

            account_id TEXT NOT NULL,

            environment TEXT NOT NULL,

            market_symbol TEXT NOT NULL,

            order_symbol TEXT NOT NULL,

            direction TEXT NOT NULL,

            original_entry TEXT NOT NULL,

            original_quantity TEXT NOT NULL,

            quantity_step TEXT NOT NULL,

            minimum_quantity TEXT NOT NULL,

            contract_multiplier TEXT NOT NULL,

            leverage TEXT NOT NULL,

            adverse_peak TEXT NOT NULL,

            h1_quantity TEXT NOT NULL,

            h2_quantity TEXT NOT NULL,

            hedge_target TEXT NOT NULL DEFAULT '0',

            recovery_target TEXT NOT NULL DEFAULT '0',

            recovery_started INTEGER NOT NULL DEFAULT 0,

            recovery_completed INTEGER NOT NULL DEFAULT 0,

            phase TEXT NOT NULL DEFAULT 'MONITORING',

            created_at INTEGER NOT NULL,

            updated_at INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS hedge_orders (

            client_id TEXT PRIMARY KEY,

            cycle_id TEXT NOT NULL,

            lot_id TEXT NOT NULL,

            account_id TEXT NOT NULL,

            environment TEXT NOT NULL,

            order_symbol TEXT NOT NULL,

            stage TEXT NOT NULL,

            leg TEXT NOT NULL,

            direction TEXT NOT NULL,

            action TEXT NOT NULL,

            requested_qty TEXT NOT NULL,

            filled_qty TEXT NOT NULL DEFAULT '0',

            average_fill_price TEXT,

            exchange_order_id TEXT,

            status TEXT NOT NULL,

            reason TEXT,

            response TEXT,

            created_at INTEGER NOT NULL,

            updated_at INTEGER NOT NULL,

            FOREIGN KEY(cycle_id)

                REFERENCES hedge_cycles(cycle_id)
        );

        CREATE TABLE IF NOT EXISTS backup_stages (

            cycle_id TEXT NOT NULL,

            stage TEXT NOT NULL,

            requested_margin TEXT,

            requested_quantity TEXT,

            liquidation_reference TEXT,

            trigger_price TEXT,

            status TEXT NOT NULL DEFAULT 'WAITING',

            created_at INTEGER NOT NULL,

            updated_at INTEGER NOT NULL,

            PRIMARY KEY(cycle_id, stage),

            FOREIGN KEY(cycle_id)

                REFERENCES hedge_cycles(cycle_id)
        );

        CREATE TABLE IF NOT EXISTS backup_orders (

            client_id TEXT PRIMARY KEY,

            cycle_id TEXT NOT NULL,

            lot_id TEXT NOT NULL,

            account_id TEXT NOT NULL,

            environment TEXT NOT NULL,

            order_symbol TEXT NOT NULL,

            direction TEXT NOT NULL,

            stage TEXT NOT NULL,

            requested_qty TEXT NOT NULL,

            filled_qty TEXT NOT NULL DEFAULT '0',

            average_fill_price TEXT,

            exchange_order_id TEXT,

            status TEXT NOT NULL,

            reason TEXT,

            response TEXT,

            registered_lot_id TEXT,

            created_at INTEGER NOT NULL,

            updated_at INTEGER NOT NULL,

            FOREIGN KEY(cycle_id)

                REFERENCES hedge_cycles(cycle_id)
        );

        CREATE INDEX IF NOT EXISTS
        unit14_cycle_account_idx

        ON hedge_cycles (

            account_id,

            environment,

            order_symbol,

            direction
        );

        CREATE INDEX IF NOT EXISTS
        unit14_hedge_order_idx

        ON hedge_orders (

            cycle_id,

            stage,

            leg,

            status
        );

        CREATE INDEX IF NOT EXISTS
        unit14_backup_order_idx

        ON backup_orders (

            cycle_id,

            stage,

            status
        );

        """)


# ============================================================
# 14.4 EXCHANGE-EXECUTABLE SYMMETRICAL QUANTITIES
#
# NO HARDCODED QUANTITY PRECISION
# ============================================================

def unit_14_symmetrical_quantities(

    quantity,

    quantity_step,

    minimum_quantity
):

    quantity = unit_14_positive(quantity)

    step = unit_14_positive(quantity_step)

    minimum = unit_14_ceil(

        minimum_quantity,

        step
    )

    aligned = unit_14_floor(

        quantity,

        step
    )

    first = unit_14_floor(

        aligned / 2,

        step
    )

    second = aligned - first

    if first < minimum:

        first = UNIT14_ZERO

        second = aligned

    if second < minimum:

        first = aligned

        second = UNIT14_ZERO

    if aligned < minimum:

        first = UNIT14_ZERO

        second = UNIT14_ZERO

    return {

        "original_quantity":
            quantity,

        "aligned_quantity":
            aligned,

        "theoretical_half":
            quantity / 2,

        "h1_quantity":
            first,

        "h2_quantity":
            second,

        "combined_quantity":
            first + second,

        "quantity_step":
            step,

        "minimum_quantity":
            minimum,

        "exact_symmetry":
            first == second,

        "unallocated_quantity":
            quantity - first - second,

        "h1_executable":
            first >= minimum,

        "h2_executable":
            second >= minimum,
    }


# ============================================================
# 14.5 DYNAMIC ATR REFERENCES
#
# H1 = ADVERSE ATR x 1
# H2 = ADVERSE ATR x 2
#
# R1 = RECOVERY ATR x 1 FROM PEAK
# R2 = RECOVERY ATR x 2 FROM PEAK
# ============================================================

def unit_14_atr_references(

    original_entry,

    adverse_peak,

    dynamic_atr,

    direction
):

    entry = unit_14_positive(

        original_entry
    )

    peak = unit_14_positive(

        adverse_peak
    )

    atr = unit_14_positive(

        dynamic_atr
    )

    if direction == "LONG":

        return {

            "H1": entry - atr,

            "H2": entry - 2 * atr,

            "R1": peak + atr,

            "R2": peak + 2 * atr,
        }

    if direction == "SHORT":

        return {

            "H1": entry + atr,

            "H2": entry + 2 * atr,

            "R1": peak - atr,

            "R2": peak - 2 * atr,
        }

    raise ValueError(

        "UNIT 14 INVALID ATR DIRECTION"
    )


# ============================================================
# 14.6 INCLUSIVE ATR TRIGGER CONDITIONS
#
# EXECUTE AT OR BEYOND THE THRESHOLD
# NO FRESH CROSSING REQUIREMENT
# ============================================================

def unit_14_trigger_reached(

    stage,

    direction,

    mark_price,

    trigger_price
):

    mark = unit_14_positive(mark_price)

    trigger = unit_14_D(trigger_price)

    if direction not in ("LONG", "SHORT"):

        raise ValueError(

            "UNIT 14 INVALID TRIGGER DIRECTION"
        )

    if stage in ("H1", "H2"):

        if direction == "LONG":

            return mark <= trigger

        return mark >= trigger

    if stage in ("R1", "R2"):

        if direction == "LONG":

            return mark >= trigger

        return mark <= trigger

    raise ValueError(

        "UNIT 14 INVALID TRIGGER STAGE"
    )


# ============================================================
# 14.7 DYNAMIC ADVERSE PEAK
# ============================================================

def unit_14_update_adverse_peak(

    direction,

    previous_peak,

    mark_price
):

    previous = unit_14_positive(

        previous_peak
    )

    mark = unit_14_positive(

        mark_price
    )

    if direction == "LONG":

        return min(previous, mark)

    if direction == "SHORT":

        return max(previous, mark)

    raise ValueError(

        "UNIT 14 INVALID PEAK DIRECTION"
    )


# ============================================================
# 14.8 ADVERSE AND RECOVERY ATR INDEX
# ============================================================

def unit_14_atr_indices(

    original_entry,

    adverse_peak,

    mark_price,

    dynamic_atr,

    direction
):

    entry = unit_14_positive(

        original_entry
    )

    peak = unit_14_positive(

        adverse_peak
    )

    mark = unit_14_positive(

        mark_price
    )

    atr = unit_14_positive(

        dynamic_atr
    )

    if direction == "LONG":

        adverse = (

            entry - mark

        ) / atr

        recovery = (

            mark - peak

        ) / atr

    elif direction == "SHORT":

        adverse = (

            mark - entry

        ) / atr

        recovery = (

            peak - mark

        ) / atr

    else:

        raise ValueError(

            "UNIT 14 INVALID ATR INDEX DIRECTION"
        )

    return {

        "adverse_atr_index":
            max(UNIT14_ZERO, adverse),

        "recovery_atr_index":
            max(UNIT14_ZERO, recovery),
    }


# ============================================================
# 14.9 INDEPENDENT HEDGE CYCLE IDENTITY
# ============================================================

def unit_14_cycle_id(lot):

    identity = json.dumps([

        lot["account_id"],

        lot["environment"],

        lot["order_symbol"],

        lot["direction"],

        lot["lot_id"],

    ], separators=(",", ":"))

    return (

        "HC"

        + hashlib.sha256(

            identity.encode("utf-8")

        ).hexdigest()[:30]
    )


# ============================================================
# 14.10 PERSISTENT CYCLE DISCOVERY
# ============================================================

def unit_14_get_cycle(cycle_id):

    with unit_14_db() as db:

        row = db.execute("""

            SELECT *

            FROM hedge_cycles

            WHERE cycle_id = ?

        """, (cycle_id,)).fetchone()

        return dict(row) if row else None


def unit_14_get_lot_cycle(lot_id):

    with unit_14_db() as db:

        row = db.execute("""

            SELECT *

            FROM hedge_cycles

            WHERE lot_id = ?

        """, (lot_id,)).fetchone()

        return dict(row) if row else None


def unit_14_account_cycles(context):

    with unit_14_db() as db:

        rows = db.execute("""

            SELECT *

            FROM hedge_cycles

            WHERE account_id = ?

            AND environment = ?

            ORDER BY created_at, cycle_id

        """, (

            context["account_id"],

            context["environment"]

        )).fetchall()

        return [

            dict(row)

            for row in rows
        ]


# ============================================================
# 14.11 REGISTER INDEPENDENT E0 HEDGE CYCLE
#
# BACKUPS RETAIN INDEPENDENT TP MANAGEMENT
# NO RECURSIVE BACKUP HEDGE LADDER
# ============================================================

def unit_14_register_cycle(lot):

    lot_id = lot["lot_id"]

    with UNIT14_LOCK:

        existing = unit_14_get_lot_cycle(

            lot_id
        )

        if existing is not None:

            return existing

        if lot["entry_type"] != "E0":

            return None

        accounting = unit_13_lot_accounting(

            lot_id
        )

        remaining = accounting[

            "remaining_quantity"
        ]

        if remaining <= 0:

            return None

        tp1_filled = accounting[

            "stage_fills"

        ].get(

            "TP1",

            UNIT14_ZERO
        )

        # Do not initiate a new hedge after
        # confirmed TP1 execution.

        if tp1_filled > 0:

            return None

        if lot.get("exit_stage"):

            return None

        split = unit_14_symmetrical_quantities(

            remaining,

            lot["quantity_step"],

            lot["minimum_quantity"]
        )

        cycle_id = unit_14_cycle_id(lot)

        now = int(time.time())

        with unit_14_db() as db:

            db.execute("BEGIN IMMEDIATE")

            db.execute("""

                INSERT OR IGNORE INTO hedge_cycles (

                    cycle_id,

                    lot_id,

                    account_id,

                    environment,

                    market_symbol,

                    order_symbol,

                    direction,

                    original_entry,

                    original_quantity,

                    quantity_step,

                    minimum_quantity,

                    contract_multiplier,

                    leverage,

                    adverse_peak,

                    h1_quantity,

                    h2_quantity,

                    phase,

                    created_at,

                    updated_at
                )

                VALUES (

                    ?, ?, ?, ?, ?, ?,

                    ?, ?, ?, ?, ?, ?,

                    ?, ?, ?, ?, ?, ?,

                    ?
                )

            """, (

                cycle_id,

                lot_id,

                lot["account_id"],

                lot["environment"],

                lot["market_symbol"],

                lot["order_symbol"],

                lot["direction"],

                lot["entry_price"],

                unit_14_amount(remaining),

                lot["quantity_step"],

                lot["minimum_quantity"],

                lot["contract_multiplier"],

                lot["leverage"],

                lot["entry_price"],

                unit_14_amount(

                    split["h1_quantity"]
                ),

                unit_14_amount(

                    split["h2_quantity"]
                ),

                "MONITORING",

                now,

                now
            ))

            for stage in UNIT14_BACKUP_STAGES:

                db.execute("""

                    INSERT OR IGNORE INTO backup_stages (

                        cycle_id,

                        stage,

                        status,

                        created_at,

                        updated_at
                    )

                    VALUES (?, ?, ?, ?, ?)

                """, (

                    cycle_id,

                    stage,

                    "WAITING",

                    now,

                    now
                ))

    log(

        "UNIT 14 REGISTERED CYCLE = "

        + cycle_id
    )

    log(

        "UNIT 14 ORIGINAL QUANTITY = "

        + str(remaining)
    )

    log(

        "UNIT 14 H1 QUANTITY = "

        + str(split["h1_quantity"])
    )

    log(

        "UNIT 14 H2 QUANTITY = "

        + str(split["h2_quantity"])
    )

    return unit_14_get_cycle(cycle_id)


# ============================================================
# 14.12 PERSISTENT CYCLE STATE UPDATE
#
# HEDGE TARGETS NEVER REGRESS
# RECOVERY TARGETS NEVER REGRESS
# ============================================================

def unit_14_update_cycle(

    cycle_id,

    phase=None,

    adverse_peak=None,

    hedge_target=None,

    recovery_target=None,

    recovery_started=None,

    recovery_completed=None
):

    with UNIT14_LOCK:

        with unit_14_db() as db:

            db.execute("BEGIN IMMEDIATE")

            old = db.execute("""

                SELECT *

                FROM hedge_cycles

                WHERE cycle_id = ?

            """, (cycle_id,)).fetchone()

            if old is None:

                raise RuntimeError(

                    "UNIT 14 CYCLE NOT FOUND"
                )

            previous_hedge = unit_14_D(

                old["hedge_target"]
            )

            previous_recovery = unit_14_D(

                old["recovery_target"]
            )

            new_hedge = previous_hedge

            new_recovery = previous_recovery

            if hedge_target is not None:

                new_hedge = max(

                    previous_hedge,

                    unit_14_D(hedge_target)
                )

            if recovery_target is not None:

                new_recovery = max(

                    previous_recovery,

                    unit_14_D(recovery_target)
                )

            original = unit_14_D(

                old["original_quantity"]
            )

            if new_hedge > original:

                raise RuntimeError(

                    "UNIT 14 HEDGE TARGET EXCESS"
                )

            if new_recovery > new_hedge:

                raise RuntimeError(

                    "UNIT 14 RECOVERY TARGET EXCESS"
                )

            started = max(

                int(old["recovery_started"]),

                int(bool(recovery_started))
            )

            completed = max(

                int(old["recovery_completed"]),

                int(bool(recovery_completed))
            )

            if completed:

                started = 1

            peak = unit_14_D(

                old["adverse_peak"]
            )

            if adverse_peak is not None:

                peak = unit_14_update_adverse_peak(

                    old["direction"],

                    peak,

                    adverse_peak
                )

            db.execute("""

                UPDATE hedge_cycles

                SET

                    phase = ?,

                    adverse_peak = ?,

                    hedge_target = ?,

                    recovery_target = ?,

                    recovery_started = ?,

                    recovery_completed = ?,

                    updated_at = ?

                WHERE cycle_id = ?

            """, (

                phase

                if phase is not None

                else old["phase"],

                unit_14_amount(peak),

                unit_14_amount(new_hedge),

                unit_14_amount(new_recovery),

                started,

                completed,

                int(time.time()),

                cycle_id
            ))

    return unit_14_get_cycle(cycle_id)


# ============================================================
# 14.13 HEDGE ORDER RECORD DISCOVERY
# ============================================================

def unit_14_get_hedge_order(client_id):

    with unit_14_db() as db:

        row = db.execute("""

            SELECT *

            FROM hedge_orders

            WHERE client_id = ?

        """, (client_id,)).fetchone()

        return dict(row) if row else None


def unit_14_cycle_orders(cycle_id):

    with unit_14_db() as db:

        rows = db.execute("""

            SELECT *

            FROM hedge_orders

            WHERE cycle_id = ?

            ORDER BY created_at, client_id

        """, (cycle_id,)).fetchall()

        return [

            dict(row)

            for row in rows
        ]


# ============================================================
# 14.14 SEPARATE HEDGE AND RECOVERY LEGS
#
# HC = ORIGINAL POSITION CLOSE
# HO = OPPOSITE HEDGE OPEN
#
# RC = OPPOSITE HEDGE CLOSE
# RO = ORIGINAL POSITION RECOVERY OPEN
# ============================================================

def unit_14_cycle_accounting(cycle_id):

    cycle = unit_14_get_cycle(cycle_id)

    if cycle is None:

        raise RuntimeError(

            "UNIT 14 ACCOUNTING CYCLE NOT FOUND"
        )

    orders = unit_14_cycle_orders(

        cycle_id
    )

    totals = {

        "HC": UNIT14_ZERO,

        "HO": UNIT14_ZERO,

        "RC": UNIT14_ZERO,

        "RO": UNIT14_ZERO,
    }

    stage_totals = {}

    pending = []

    for order in orders:

        leg = order["leg"]

        filled = unit_14_D(

            order["filled_qty"]
        )

        if leg not in totals:

            raise RuntimeError(

                "UNIT 14 UNKNOWN EXECUTION LEG"
            )

        totals[leg] += filled

        stage_key = (

            order["stage"],

            leg
        )

        stage_totals[stage_key] = (

            stage_totals.get(

                stage_key,

                UNIT14_ZERO
            )

            + filled
        )

        if order["status"] in UNIT14_PENDING:

            pending.append(order)

    original = unit_14_D(

        cycle["original_quantity"]
    )

    hedge_target = unit_14_D(

        cycle["hedge_target"]
    )

    recovery_target = unit_14_D(

        cycle["recovery_target"]
    )

    original_remaining = (

        original

        - totals["HC"]

        + totals["RO"]
    )

    opposite_remaining = (

        totals["HO"]

        - totals["RC"]
    )

    if (

        original_remaining < 0

        or opposite_remaining < 0
    ):

        raise RuntimeError(

            "UNIT 14 NEGATIVE LEG ACCOUNTING"
        )

    return {

        "cycle_id":
            cycle_id,

        "lot_id":
            cycle["lot_id"],

        "original_quantity":
            original,

        "hedge_target":
            hedge_target,

        "recovery_target":
            recovery_target,

        "hedge_closed":
            totals["HC"],

        "hedge_opened":
            totals["HO"],

        "recovery_closed":
            totals["RC"],

        "recovery_opened":
            totals["RO"],

        "original_remaining":
            original_remaining,

        "opposite_remaining":
            opposite_remaining,

        "hedge_close_outstanding":

            max(

                UNIT14_ZERO,

                hedge_target - totals["HC"]
            ),

        "hedge_open_outstanding":

            max(

                UNIT14_ZERO,

                hedge_target - totals["HO"]
            ),

        "recovery_close_outstanding":

            max(

                UNIT14_ZERO,

                recovery_target - totals["RC"]
            ),

        "recovery_open_outstanding":

            max(

                UNIT14_ZERO,

                recovery_target - totals["RO"]
            ),

        "hedge_complete":

            hedge_target > 0

            and totals["HC"] >= hedge_target

            and totals["HO"] >= hedge_target,

        "recovery_complete":

            recovery_target > 0

            and totals["RC"] >= recovery_target

            and totals["RO"] >= recovery_target,

        "pending_orders":
            pending,

        "stage_totals":
            stage_totals,
    }


# ============================================================
# 14.15 BACKUP STAGE DISCOVERY
# ============================================================

def unit_14_get_backup_stage(

    cycle_id,

    stage
):

    with unit_14_db() as db:

        row = db.execute("""

            SELECT *

            FROM backup_stages

            WHERE cycle_id = ?

            AND stage = ?

        """, (

            cycle_id,

            stage

        )).fetchone()

        return dict(row) if row else None


def unit_14_backup_stages(cycle_id):

    with unit_14_db() as db:

        rows = db.execute("""

            SELECT *

            FROM backup_stages

            WHERE cycle_id = ?

            ORDER BY stage

        """, (cycle_id,)).fetchall()

        return [

            dict(row)

            for row in rows
        ]


# ============================================================
# 14.16 BACKUP ORDER DISCOVERY
# ============================================================

def unit_14_get_backup_order(client_id):

    with unit_14_db() as db:

        row = db.execute("""

            SELECT *

            FROM backup_orders

            WHERE client_id = ?

        """, (client_id,)).fetchone()

        return dict(row) if row else None


def unit_14_backup_orders(

    cycle_id,

    stage=None
):

    with unit_14_db() as db:

        query = """

            SELECT *

            FROM backup_orders

            WHERE cycle_id = ?
        """

        parameters = [cycle_id]

        if stage is not None:

            query += """

                AND stage = ?
            """

            parameters.append(stage)

        query += """

            ORDER BY created_at, client_id
        """

        rows = db.execute(

            query,

            parameters

        ).fetchall()

        return [

            dict(row)

            for row in rows
        ]


# ============================================================
# 14.17 BACKUP STAGE ACCOUNTING
# ============================================================

def unit_14_backup_accounting(

    cycle_id,

    stage
):

    state = unit_14_get_backup_stage(

        cycle_id,

        stage
    )

    if state is None:

        raise RuntimeError(

            "UNIT 14 BACKUP STAGE NOT FOUND"
        )

    orders = unit_14_backup_orders(

        cycle_id,

        stage
    )

    confirmed = UNIT14_ZERO

    weighted_value = UNIT14_ZERO

    pending = []

    registered = []

    unpriced_quantity = UNIT14_ZERO

    for order in orders:

        filled = unit_14_D(

            order["filled_qty"]
        )

        confirmed += filled

        price = order.get(

            "average_fill_price"
        )

        if filled > 0:

            if price is None:

                unpriced_quantity += filled

            else:

                weighted_value += (

                    filled

                    * unit_14_D(price)
                )

        if order["status"] in UNIT14_PENDING:

            pending.append(order)

        if order.get("registered_lot_id"):

            registered.append(

                order["registered_lot_id"]
            )

    requested = unit_14_D(

        state.get("requested_quantity")

        or "0"
    )

    average_price = None

    if (

        confirmed > 0

        and unpriced_quantity == 0
    ):

        average_price = (

            weighted_value / confirmed
        )

    return {

        "cycle_id":
            cycle_id,

        "stage":
            stage,

        "status":
            state["status"],

        "requested_quantity":
            requested,

        "confirmed_quantity":
            confirmed,

        "average_fill_price":
            average_price,

        "unpriced_quantity":
            unpriced_quantity,

        "outstanding_quantity":

            max(

                UNIT14_ZERO,

                requested - confirmed
            ),

        "pending_orders":
            pending,

        "registered_lots":
            registered,

        "quantity_complete":

            requested > 0

            and confirmed >= requested,
    }


# ============================================================
# 14.18 BACKUP STAGE PERSISTENT UPDATE
# ============================================================

def unit_14_update_backup_stage(

    cycle_id,

    stage,

    status=None,

    requested_margin=None,

    requested_quantity=None,

    liquidation_reference=None,

    trigger_price=None
):

    if stage not in UNIT14_BACKUP_STAGES:

        raise ValueError(

            "UNIT 14 INVALID BACKUP STAGE"
        )

    with unit_14_db() as db:

        db.execute("""

            UPDATE backup_stages

            SET

                status =
                    COALESCE(?, status),

                requested_margin =
                    COALESCE(?, requested_margin),

                requested_quantity =
                    COALESCE(?, requested_quantity),

                liquidation_reference =
                    COALESCE(?, liquidation_reference),

                trigger_price =
                    COALESCE(?, trigger_price),

                updated_at = ?

            WHERE cycle_id = ?

            AND stage = ?

        """, (

            status,

            unit_14_amount(requested_margin)

            if requested_margin is not None

            else None,

            unit_14_amount(requested_quantity)

            if requested_quantity is not None

            else None,

            unit_14_amount(liquidation_reference)

            if liquidation_reference is not None

            else None,

            unit_14_amount(trigger_price)

            if trigger_price is not None

            else None,

            int(time.time()),

            cycle_id,

            stage
        ))

    return unit_14_get_backup_stage(

        cycle_id,

        stage
    )


# ============================================================
# END UNIT 14 PART 1 OF 4
# PART 2 FOLLOWS DIRECTLY
# DO NOT INITIALIZE OR DEPLOY YET
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE RECONSTRUCTED UNIT 14
# VERSION V8 LEAN INDEPENDENT EXECUTION
# PART 2 OF 4
# DIRECT EXECUTION AND RECONCILIATION
# ZERO INDENTATION
# ============================================================


# ============================================================
# 14.19 DIRECT WEEX ORDER PAYLOAD
#
# OPEN LONG   = BUY  LONG
# CLOSE LONG  = SELL LONG
# OPEN SHORT  = SELL SHORT
# CLOSE SHORT = BUY  SHORT
# ============================================================

def unit_14_order_payload(
    symbol,
    direction,
    action,
    quantity,
    client_id
):

    direction = str(direction).upper()

    action = str(action).upper()

    if direction not in ("LONG", "SHORT"):

        raise ValueError(
            "UNIT 14 INVALID ORDER DIRECTION"
        )

    if action not in ("OPEN", "CLOSE"):

        raise ValueError(
            "UNIT 14 INVALID ORDER ACTION"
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

        "symbol":
            str(symbol).upper(),

        "side":
            side,

        "positionSide":
            direction,

        "type":
            "MARKET",

        "quantity":
            unit_14_amount(
                unit_14_positive(quantity)
            ),

        "newClientOrderId":
            client_id,
    }


# ============================================================
# 14.20 EXECUTION LEG DIRECTION
# ============================================================

def unit_14_leg_details(cycle, leg):

    original = cycle["direction"]

    opposite = unit_14_opposite(original)

    details = {

        "HC": (original, "CLOSE"),

        "HO": (opposite, "OPEN"),

        "RC": (opposite, "CLOSE"),

        "RO": (original, "OPEN"),
    }

    if leg not in details:

        raise ValueError(
            "UNIT 14 INVALID EXECUTION LEG"
        )

    direction, action = details[leg]

    return {

        "direction": direction,

        "action": action,
    }


# ============================================================
# 14.21 FRESH EXCHANGE POSITION DISCOVERY
#
# CURRENT SIZE ONLY
# NEVER cumOpenSize
# ============================================================

def unit_14_fresh_positions(context):

    snapshot = unit_8_account_positions(
        context
    )

    if snapshot.get(
        "positions_verified"
    ) is not True:

        raise RuntimeError(
            "UNIT 14 POSITION READ FAILED"
        )

    return snapshot.get(
        "open_positions", []
    )


def unit_14_position_direction(position):

    direction = str(

        position.get("positionSide")

        or position.get("side")

        or ""

    ).upper()

    return direction


def unit_14_position_size(position):

    size = position.get(
        "current_size"
    )

    if size is None:

        size = position.get(
            "size", "0"
        )

    return abs(
        unit_14_D(size)
    )


def unit_14_active_position(
    positions,
    symbol,
    direction
):

    selected = []

    for position in positions:

        if str(

            position.get("symbol", "")

        ).upper() != str(symbol).upper():

            continue

        if unit_14_position_direction(

            position

        ) != direction:

            continue

        if unit_14_position_size(

            position

        ) <= 0:

            continue

        selected.append(
            dict(position)
        )

    return selected


def unit_14_active_size(
    positions,
    symbol,
    direction
):

    selected = unit_14_active_position(

        positions,

        symbol,

        direction
    )

    return sum(

        (

            unit_14_position_size(position)

            for position in selected
        ),

        UNIT14_ZERO
    )


# ============================================================
# 14.22 INDEPENDENT LIQUIDATION PRICE DISCOVERY
#
# FRESH POSITION RECORDS
# NO ESTIMATED LIQUIDATION PRICE
# ============================================================

def unit_14_liquidation_price(
    positions,
    symbol,
    direction
):

    selected = unit_14_active_position(

        positions,

        symbol,

        direction
    )

    prices = []

    for position in selected:

        value = (

            position.get("liquidationPrice")

            or position.get("liqPrice")

            or position.get("liquidatePrice")
        )

        if value is None:

            continue

        try:

            price = unit_14_D(value)

            if price > 0:

                prices.append(price)

        except Exception:

            continue

    if not prices:

        return None

    if direction == "LONG":

        return max(prices)

    return min(prices)


# ============================================================
# 14.23 ACCOUNT AND SYMBOL ORDER DISCOVERY
# ============================================================

def unit_14_pending_orders(
    context,
    symbol=None
):

    result = []

    with unit_14_db() as db:

        for table in (

            "hedge_orders",

            "backup_orders"
        ):

            query = f"""

                SELECT *

                FROM {table}

                WHERE account_id = ?

                AND environment = ?

                AND status IN (

                    'SUBMITTING',

                    'ACK_UNKNOWN',

                    'ACKNOWLEDGED',

                    'PARTIALLY_FILLED'
                )
            """

            parameters = [

                context["account_id"],

                context["environment"],
            ]

            if symbol is not None:

                query += """

                    AND order_symbol = ?
                """

                parameters.append(symbol)

            rows = db.execute(

                query,

                parameters

            ).fetchall()

            for row in rows:

                record = dict(row)

                record["order_table"] = table

                result.append(record)

    return result


# ============================================================
# 14.24 UNIT 13 PENDING CLOSE DISCOVERY
#
# PREVENT SIMULTANEOUS CONSUMPTION
# OF THE SAME EXCHANGE POSITION
# ============================================================

def unit_14_unit13_pending_closes(
    account_id,
    symbol,
    direction=None
):

    with unit_13_db() as db:

        query = """

            SELECT *

            FROM close_orders

            WHERE account_id = ?

            AND order_symbol = ?

            AND status IN (

                'SUBMITTING',

                'ACK_UNKNOWN',

                'ACKNOWLEDGED',

                'PARTIALLY_FILLED'
            )
        """

        parameters = [

            account_id,

            symbol,
        ]

        if direction is not None:

            query += """

                AND direction = ?
            """

            parameters.append(direction)

        rows = db.execute(

            query,

            parameters

        ).fetchall()

        return [

            dict(row)

            for row in rows
        ]


# ============================================================
# 14.25 CROSS-UNIT EXECUTION DISCOVERY
#
# NOT A STRATEGY QUALIFICATION RESTRICTION
# ONLY UNRESOLVED TRANSACTION COORDINATION
# ============================================================

def unit_14_execution_pending(
    context,
    symbol
):

    hedge_pending = unit_14_pending_orders(

        context,

        symbol
    )

    tp_pending = unit_14_unit13_pending_closes(

        context["account_id"],

        symbol
    )

    return {

        "unit14_pending":
            hedge_pending,

        "unit13_pending":
            tp_pending,

        "pending":

            bool(hedge_pending)

            or bool(tp_pending),
    }


# ============================================================
# 14.26 INDEPENDENT CLIENT ORDER ID
# ============================================================

def unit_14_client_order_id(
    cycle_id,
    stage,
    leg,
    attempt
):

    identity = json.dumps([

        cycle_id,

        stage,

        leg,

        int(attempt),

    ], separators=(",", ":"))

    return (

        "U14"

        + hashlib.sha256(

            identity.encode("utf-8")

        ).hexdigest()[:29]
    )


# ============================================================
# 14.27 PERSISTENT HEDGE ORDER CLAIM
#
# RECORD BEFORE ACTUAL POST
# ============================================================

def unit_14_claim_hedge_order(
    cycle,
    stage,
    leg,
    quantity,
    context
):

    quantity = unit_14_positive(
        quantity
    )

    if stage not in (

        "H1",

        "H2",

        "H1H2",

        "R1",

        "R2",

        "R1R2"
    ):

        raise ValueError(
            "UNIT 14 INVALID HEDGE STAGE"
        )

    details = unit_14_leg_details(

        cycle,

        leg
    )

    if (

        cycle["account_id"]

        != context["account_id"]

        or cycle["environment"]

        != context["environment"]
    ):

        raise RuntimeError(
            "UNIT 14 ACCOUNT MISMATCH"
        )

    with UNIT14_LOCK:

        coordination = (

            unit_14_execution_pending(

                context,

                cycle["order_symbol"]
            )
        )

        if coordination["pending"]:

            return None

        with unit_14_db() as db:

            db.execute("BEGIN IMMEDIATE")

            attempt = db.execute("""

                SELECT COUNT(*)

                FROM hedge_orders

                WHERE cycle_id = ?

                AND stage = ?

                AND leg = ?

            """, (

                cycle["cycle_id"],

                stage,

                leg

            )).fetchone()[0] + 1

            client_id = unit_14_client_order_id(

                cycle["cycle_id"],

                stage,

                leg,

                attempt
            )

            now = int(time.time())

            db.execute("""

                INSERT INTO hedge_orders (

                    client_id,

                    cycle_id,

                    lot_id,

                    account_id,

                    environment,

                    order_symbol,

                    stage,

                    leg,

                    direction,

                    action,

                    requested_qty,

                    status,

                    created_at,

                    updated_at
                )

                VALUES (

                    ?, ?, ?, ?, ?, ?, ?,

                    ?, ?, ?, ?, ?, ?, ?
                )

            """, (

                client_id,

                cycle["cycle_id"],

                cycle["lot_id"],

                cycle["account_id"],

                cycle["environment"],

                cycle["order_symbol"],

                stage,

                leg,

                details["direction"],

                details["action"],

                unit_14_amount(quantity),

                "SUBMITTING",

                now,

                now
            ))

    return client_id


# ============================================================
# 14.28 PERSISTENT BACKUP ORDER CLAIM
#
# EACH BACKUP HAS ITS OWN TRANSACTION ID
# ============================================================

def unit_14_claim_backup_order(
    cycle,
    stage,
    quantity,
    context
):

    if stage not in UNIT14_BACKUP_STAGES:

        raise ValueError(
            "UNIT 14 INVALID BACKUP STAGE"
        )

    quantity = unit_14_positive(
        quantity
    )

    if (

        cycle["account_id"]

        != context["account_id"]

        or cycle["environment"]

        != context["environment"]
    ):

        raise RuntimeError(
            "UNIT 14 BACKUP ACCOUNT MISMATCH"
        )

    with UNIT14_LOCK:

        coordination = (

            unit_14_execution_pending(

                context,

                cycle["order_symbol"]
            )
        )

        if coordination["pending"]:

            return None

        accounting = unit_14_backup_accounting(

            cycle["cycle_id"],

            stage
        )

        if quantity > accounting[

            "outstanding_quantity"
        ]:

            raise RuntimeError(

                "UNIT 14 BACKUP QUANTITY "

                "EXCEEDS OUTSTANDING TARGET"
            )

        with unit_14_db() as db:

            db.execute("BEGIN IMMEDIATE")

            attempt = db.execute("""

                SELECT COUNT(*)

                FROM backup_orders

                WHERE cycle_id = ?

                AND stage = ?

            """, (

                cycle["cycle_id"],

                stage

            )).fetchone()[0] + 1

            client_id = unit_14_client_order_id(

                cycle["cycle_id"],

                stage,

                "BACKUP",

                attempt
            )

            now = int(time.time())

            db.execute("""

                INSERT INTO backup_orders (

                    client_id,

                    cycle_id,

                    lot_id,

                    account_id,

                    environment,

                    order_symbol,

                    direction,

                    stage,

                    requested_qty,

                    status,

                    created_at,

                    updated_at
                )

                VALUES (

                    ?, ?, ?, ?, ?, ?,

                    ?, ?, ?, ?, ?, ?
                )

            """, (

                client_id,

                cycle["cycle_id"],

                cycle["lot_id"],

                cycle["account_id"],

                cycle["environment"],

                cycle["order_symbol"],

                cycle["direction"],

                stage,

                unit_14_amount(quantity),

                "SUBMITTING",

                now,

                now
            ))

    return client_id


# ============================================================
# 14.29 UNIVERSAL UNIT 14 ORDER LOOKUP
# ============================================================

def unit_14_get_execution_order(
    table,
    client_id
):

    if table == "hedge_orders":

        return unit_14_get_hedge_order(

            client_id
        )

    if table == "backup_orders":

        return unit_14_get_backup_order(

            client_id
        )

    raise ValueError(
        "UNIT 14 INVALID ORDER TABLE"
    )


# ============================================================
# 14.30 PERSISTENT CONFIRMED FILL UPDATE
#
# ACTUAL EXECUTED QUANTITY
# NEVER REQUESTED QUANTITY SUBSTITUTION
# ============================================================

def unit_14_update_execution_order(
    table,
    client_id,
    status,
    filled=None,
    average_price=None,
    exchange_order_id=None,
    reason=None,
    response=None
):

    if table not in (

        "hedge_orders",

        "backup_orders"
    ):

        raise ValueError(
            "UNIT 14 INVALID ORDER TABLE"
        )

    with UNIT14_LOCK:

        with unit_14_db() as db:

            db.execute("BEGIN IMMEDIATE")

            old = db.execute(f"""

                SELECT *

                FROM {table}

                WHERE client_id = ?

            """, (client_id,)).fetchone()

            if old is None:

                raise RuntimeError(
                    "UNIT 14 ORDER NOT FOUND"
                )

            previous = unit_14_D(

                old["filled_qty"]
            )

            quantity = (

                previous

                if filled is None

                else unit_14_D(filled)
            )

            if quantity < 0:

                raise RuntimeError(
                    "UNIT 14 NEGATIVE FILL"
                )

            if quantity < previous:

                quantity = previous

                average_price = None

            requested = unit_14_D(

                old["requested_qty"]
            )

            if quantity > requested:

                raise RuntimeError(

                    "UNIT 14 FILL EXCEEDS "

                    "REQUESTED QUANTITY"
                )

            if average_price is not None:

                average_price = (

                    unit_14_positive(

                        average_price
                    )
                )

            if old["status"] == "FILLED":

                status = "FILLED"

            if (

                old["status"] in UNIT14_TERMINAL

                and status in UNIT14_PENDING

                and quantity == previous
            ):

                status = old["status"]

            if (

                status == "FILLED"

                and quantity < requested
            ):

                status = "PARTIALLY_FILLED"

            db.execute(f"""

                UPDATE {table}

                SET

                    status = ?,

                    filled_qty = ?,

                    average_fill_price =
                        COALESCE(
                            ?,
                            average_fill_price
                        ),

                    exchange_order_id =
                        COALESCE(
                            ?,
                            exchange_order_id
                        ),

                    reason = ?,

                    response =
                        COALESCE(?, response),

                    updated_at = ?

                WHERE client_id = ?

            """, (

                status,

                unit_14_amount(quantity),

                unit_14_amount(average_price)

                if average_price is not None

                else None,

                str(exchange_order_id)

                if exchange_order_id

                else None,

                reason,

                json.dumps(

                    response,

                    default=str

                )

                if response is not None

                else None,

                int(time.time()),

                client_id
            ))

    return unit_14_get_execution_order(

        table,

        client_id
    )


# ============================================================
# 14.31 EXACT EXCHANGE ORDER RECONCILIATION
#
# MATCH CLIENT ORDER ID OR EXCHANGE ORDER ID
# NEVER MATCH BY SYMBOL ALONE
# ============================================================

def unit_14_reconcile_execution_order(
    table,
    order,
    context,
    history=None
):

    if (

        order["account_id"]

        != context["account_id"]

        or order["environment"]

        != context["environment"]
    ):

        raise RuntimeError(
            "UNIT 14 RECONCILIATION ACCOUNT MISMATCH"
        )

    if history is None:

        history = unit_12_order_history(

            order["order_symbol"],

            context
        )

    record = unit_12_find_history_order(

        order,

        history
    )

    if record is None:

        if order["status"] == "SUBMITTING":

            return unit_14_update_execution_order(

                table,

                order["client_id"],

                "ACK_UNKNOWN",

                reason="ORDER_NOT_YET_FOUND"
            )

        return order

    filled, average = (

        unit_12_fill_details(record)
    )

    requested = unit_14_D(

        order["requested_qty"]
    )

    exchange_status = str(

        record.get("status", "")

    ).upper()

    if (

        exchange_status == "FILLED"

        and filled >= requested
    ):

        status = "FILLED"

    elif exchange_status in (

        "CANCELED",

        "CANCELLED",

        "EXPIRED"
    ):

        status = "CANCELED"

    elif (

        exchange_status == "REJECTED"

        and filled == 0
    ):

        status = "REJECTED"

    elif filled > 0:

        status = "PARTIALLY_FILLED"

    else:

        status = "ACKNOWLEDGED"

    return unit_14_update_execution_order(

        table=table,

        client_id=order["client_id"],

        status=status,

        filled=filled,

        average_price=average,

        exchange_order_id=record.get(

            "orderId"
        ),

        reason=(

            "EXCHANGE_HISTORY_"

            + exchange_status
        ),

        response=record
    )


# ============================================================
# 14.32 UNIT 13 CONFIRMED QUANTITY SYNCHRONIZATION
#
# HC = CONFIRMED ORIGINAL POSITION CLOSE
# RO = CONFIRMED ORIGINAL POSITION RECOVERY
#
# HO AND RC BELONG TO THE OPPOSITE HEDGE
# ============================================================

def unit_14_sync_hedge_transaction(order):

    filled = unit_14_D(

        order["filled_qty"]
    )

    if filled <= 0:

        return False

    leg = order["leg"]

    if leg == "HC":

        action = "CLOSE"

    elif leg == "RO":

        action = "RECOVER"

    else:

        return True

    unit_13_record_external_adjustment(

        transaction_id=(

            "U14:"

            + order["client_id"]
        ),

        lot_id=order["lot_id"],

        action=action,

        confirmed_quantity=filled,

        fill_price=order.get(

            "average_fill_price"
        )
    )

    return True


# ============================================================
# 14.33 REPLAY CONFIRMED HEDGE TRANSACTIONS
#
# RESTART-SAFE
# IDEMPOTENT UNIT 13 HANDOVER
# ============================================================

def unit_14_sync_confirmed_hedges(context):

    with unit_14_db() as db:

        rows = db.execute("""

            SELECT *

            FROM hedge_orders

            WHERE account_id = ?

            AND environment = ?

            AND leg IN ('HC', 'RO')

            AND CAST(filled_qty AS REAL) > 0

            ORDER BY

                CASE

                    WHEN leg = 'HC' THEN 0

                    ELSE 1

                END,

                created_at,

                client_id

        """, (

            context["account_id"],

            context["environment"]

        )).fetchall()

    synchronized = []

    errors = []

    for row in rows:

        order = dict(row)

        try:

            unit_14_sync_hedge_transaction(

                order
            )

            synchronized.append(

                order["client_id"]
            )

        except Exception as exc:

            errors.append({

                "client_id":
                    order["client_id"],

                "symbol":
                    order["order_symbol"],

                "error":
                    str(exc),
            })

            log(

                "UNIT 14 HEDGE SYNC ERROR = "

                + str(exc)
            )

    return {

        "synchronized":
            synchronized,

        "errors":
            errors,
    }


# ============================================================
# 14.34 INDEPENDENT PENDING RECONCILIATION
#
# RUNS WITHOUT BOT_MODE OR ENTRY SIGNAL
# ============================================================

def unit_14_reconcile_pending(context):

    histories = {}

    reconciled = []

    changed_symbols = set()

    errors = []

    with UNIT14_LOCK:

        for table in (

            "hedge_orders",

            "backup_orders"
        ):

            with unit_14_db() as db:

                rows = db.execute(f"""

                    SELECT *

                    FROM {table}

                    WHERE account_id = ?

                    AND environment = ?

                    AND (

                        status IN (

                            'SUBMITTING',

                            'ACK_UNKNOWN',

                            'ACKNOWLEDGED',

                            'PARTIALLY_FILLED'
                        )

                        OR (

                            CAST(

                                filled_qty AS REAL

                            ) > 0

                            AND average_fill_price
                                IS NULL
                        )
                    )

                    ORDER BY created_at, client_id

                """, (

                    context["account_id"],

                    context["environment"]

                )).fetchall()

            for row in rows:

                order = dict(row)

                symbol = order["order_symbol"]

                try:

                    if symbol not in histories:

                        histories[symbol] = (

                            unit_12_order_history(

                                symbol,

                                context
                            )
                        )

                    updated = (

                        unit_14_reconcile_execution_order(

                            table,

                            order,

                            context,

                            histories[symbol]
                        )
                    )

                    old_fill = unit_14_D(

                        order["filled_qty"]
                    )

                    new_fill = unit_14_D(

                        updated["filled_qty"]
                    )

                    if new_fill > old_fill:

                        changed_symbols.add(

                            symbol
                        )

                    if table == "hedge_orders":

                        unit_14_sync_hedge_transaction(

                            updated
                        )

                    reconciled.append({

                        "table":
                            table,

                        "order":
                            updated,
                    })

                    log(

                        "UNIT 14 RECONCILED "

                        + updated["client_id"]

                        + " STATUS = "

                        + updated["status"]

                        + " FILLED = "

                        + updated["filled_qty"]
                    )

                except Exception as exc:

                    errors.append({

                        "table":
                            table,

                        "client_id":
                            order["client_id"],

                        "symbol":
                            symbol,

                        "error":
                            str(exc),
                    })

                    log(

                        "UNIT 14 RECONCILIATION ERROR = "

                        + str(exc)
                    )

        synchronization = (

            unit_14_sync_confirmed_hedges(

                context
            )
        )

    return {

        "reconciled":
            reconciled,

        "changed_symbols":
            sorted(changed_symbols),

        "synchronization":
            synchronization,

        "errors":
            errors,
    }


# ============================================================
# 14.35 SHARED DIRECT EXECUTION TRANSPORT
#
# NO AUTOMATIC POST RETRY
# NO AVAILABLE FUNDS CHECK
# NO BOT_MODE CHECK
# ============================================================

def unit_14_submit_claimed_order(
    table,
    client_id,
    payload,
    context
):

    order = unit_14_get_execution_order(

        table,

        client_id
    )

    if order is None:

        raise RuntimeError(
            "UNIT 14 CLAIMED ORDER MISSING"
        )

    if order["status"] != "SUBMITTING":

        return order

    log(

        "UNIT 14 DIRECT ORDER = "

        + json.dumps(payload)
    )

    try:

        http_status, response = (

            unit_12_submit_order(

                payload,

                context
            )
        )

        details = unit_12_response_details(

            http_status,

            response
        )

        updated = unit_14_update_execution_order(

            table,

            client_id,

            details["status"],

            exchange_order_id=details[

                "exchange_order_id"
            ],

            reason=details["reason"],

            response=response
        )

    except Exception as exc:

        updated = unit_14_update_execution_order(

            table,

            client_id,

            "ACK_UNKNOWN",

            reason=(

                "POST_OUTCOME_UNCERTAIN: "

                + type(exc).__name__
            )
        )

    if updated["status"] != "REJECTED":

        try:

            updated = (

                unit_14_reconcile_execution_order(

                    table,

                    updated,

                    context
                )
            )

        except Exception as exc:

            log(

                "UNIT 14 IMMEDIATE "

                "RECONCILIATION ERROR = "

                + str(exc)
            )

    if table == "hedge_orders":

        unit_14_sync_hedge_transaction(

            updated
        )

    log(

        "UNIT 14 ORDER STATUS = "

        + updated["status"]
    )

    log(

        "UNIT 14 CONFIRMED QUANTITY = "

        + updated["filled_qty"]
    )

    return updated


# ============================================================
# 14.36 DIRECT HEDGE / RECOVERY CLOSING QUANTITY
#
# AVAILABLE ACCOUNT BALANCE IS NOT REQUIRED
# ============================================================

def unit_14_closing_quantity(
    cycle,
    leg,
    requested,
    positions
):

    if leg not in ("HC", "RC"):

        raise ValueError(
            "UNIT 14 INVALID CLOSING LEG"
        )

    details = unit_14_leg_details(

        cycle,

        leg
    )

    exchange_size = unit_14_active_size(

        positions,

        cycle["order_symbol"],

        details["direction"]
    )

    accounting = unit_14_cycle_accounting(

        cycle["cycle_id"]
    )

    if leg == "HC":

        lot_accounting = (

            unit_13_lot_accounting(

                cycle["lot_id"]
            )
        )

        attributable = lot_accounting[

            "remaining_quantity"
        ]

        outstanding = accounting[

            "hedge_close_outstanding"
        ]

    else:

        attributable = accounting[

            "opposite_remaining"
        ]

        outstanding = accounting[

            "recovery_close_outstanding"
        ]

    quantity = unit_14_floor(

        min(

            unit_14_D(requested),

            exchange_size,

            attributable,

            outstanding
        ),

        cycle["quantity_step"]
    )

    return max(

        UNIT14_ZERO,

        quantity
    )


# ============================================================
# 14.37 DIRECT OPENING QUANTITY
#
# OPEN ONLY AGAINST CONFIRMED CLOSING QUANTITY
# NO FULL LADDER FUND RESERVATION
# ============================================================

def unit_14_opening_quantity(
    cycle,
    leg,
    requested
):

    accounting = unit_14_cycle_accounting(

        cycle["cycle_id"]
    )

    if leg == "HO":

        confirmed_capacity = (

            accounting["hedge_closed"]

            - accounting["hedge_opened"]
        )

        outstanding = accounting[

            "hedge_open_outstanding"
        ]

    elif leg == "RO":

        confirmed_capacity = (

            accounting["recovery_closed"]

            - accounting["recovery_opened"]
        )

        outstanding = accounting[

            "recovery_open_outstanding"
        ]

    else:

        raise ValueError(
            "UNIT 14 INVALID OPENING LEG"
        )

    quantity = unit_14_floor(

        min(

            unit_14_D(requested),

            max(

                UNIT14_ZERO,

                confirmed_capacity
            ),

            outstanding
        ),

        cycle["quantity_step"]
    )

    return max(

        UNIT14_ZERO,

        quantity
    )


# ============================================================
# 14.38 PROGRESSIVE AFFORDABLE OPENING QUANTITY
#
# USED FOR OPENING ONLY
# NEVER FOR CLOSING
# ============================================================

def unit_14_affordable_quantity(
    requested_quantity,
    available_balance,
    mark_price,
    leverage,
    quantity_step,
    contract_multiplier,
    fee_percent="0.08"
):

    requested = unit_14_positive(

        requested_quantity
    )

    available = max(

        UNIT14_ZERO,

        unit_14_D(available_balance)
    )

    mark = unit_14_positive(

        mark_price
    )

    leverage = unit_14_positive(

        leverage
    )

    multiplier = unit_14_positive(

        contract_multiplier
    )

    step = unit_14_positive(

        quantity_step
    )

    fee = unit_14_D(

        fee_percent

    ) / 100

    if fee < 0:

        raise ValueError(
            "UNIT 14 INVALID FEE"
        )

    margin_per_quantity = (

        mark

        * multiplier

        / leverage
    )

    fee_per_quantity = (

        mark

        * multiplier

        * fee
    )

    required_per_quantity = (

        margin_per_quantity

        + fee_per_quantity
    )

    affordable = (

        available

        / required_per_quantity
    )

    quantity = unit_14_floor(

        min(

            requested,

            affordable
        ),

        step
    )

    return max(

        UNIT14_ZERO,

        quantity
    )


# ============================================================
# 14.39 DIRECT HEDGE / RECOVERY LEG EXECUTOR
#
# HC / RC CLOSE WITHOUT BALANCE CHECK
# HO / RO OPEN AGAINST CONFIRMED CLOSES
# ============================================================

def unit_14_execute_hedge_leg(
    cycle,
    stage,
    leg,
    requested_quantity,
    context,
    opening_quantity_limit=None
):

    with UNIT14_LOCK:

        requested = unit_14_D(

            requested_quantity
        )

        if requested <= 0:

            return {

                "status":
                    "NO_OUTSTANDING_QUANTITY",

                "leg":
                    leg,
            }

        minimum = unit_14_positive(

            cycle["minimum_quantity"]
        )

        details = unit_14_leg_details(

            cycle,

            leg
        )

        if details["action"] == "CLOSE":

            positions = unit_14_fresh_positions(

                context
            )

            quantity = unit_14_closing_quantity(

                cycle,

                leg,

                requested,

                positions
            )

        else:

            quantity = unit_14_opening_quantity(

                cycle,

                leg,

                requested
            )

            if opening_quantity_limit is not None:

                quantity = unit_14_floor(

                    min(

                        quantity,

                        unit_14_D(

                            opening_quantity_limit
                        )
                    ),

                    cycle["quantity_step"]
                )

        if quantity < minimum:

            return {

                "status":
                    "BELOW_EXECUTABLE_QUANTITY",

                "leg":
                    leg,

                "quantity":
                    unit_14_amount(quantity),

                "minimum_quantity":
                    unit_14_amount(minimum),
            }

        client_id = unit_14_claim_hedge_order(

            cycle,

            stage,

            leg,

            quantity,

            context
        )

        if client_id is None:

            return {

                "status":
                    "TRANSACTION_RECONCILIATION_PENDING",

                "leg":
                    leg,
            }

        payload = unit_14_order_payload(

            cycle["order_symbol"],

            details["direction"],

            details["action"],

            quantity,

            client_id
        )

        log(

            "UNIT 14 "

            + stage

            + " "

            + leg

            + " REQUESTED = "

            + unit_14_amount(quantity)
        )

        return unit_14_submit_claimed_order(

            "hedge_orders",

            client_id,

            payload,

            context
        )


# ============================================================
# 14.40 DIRECT BACKUP OPENING EXECUTOR
#
# EACH ORDER HAS AN INDEPENDENT CLIENT ID
# ============================================================

def unit_14_execute_backup_order(
    cycle,
    stage,
    requested_quantity,
    context,
    opening_quantity_limit=None
):

    with UNIT14_LOCK:

        accounting = unit_14_backup_accounting(

            cycle["cycle_id"],

            stage
        )

        quantity = min(

            unit_14_D(requested_quantity),

            accounting["outstanding_quantity"]
        )

        if opening_quantity_limit is not None:

            quantity = min(

                quantity,

                unit_14_D(

                    opening_quantity_limit
                )
            )

        quantity = unit_14_floor(

            quantity,

            cycle["quantity_step"]
        )

        minimum = unit_14_positive(

            cycle["minimum_quantity"]
        )

        if quantity < minimum:

            return {

                "status":
                    "BELOW_EXECUTABLE_QUANTITY",

                "stage":
                    stage,

                "quantity":
                    unit_14_amount(quantity),
            }

        client_id = unit_14_claim_backup_order(

            cycle,

            stage,

            quantity,

            context
        )

        if client_id is None:

            return {

                "status":
                    "TRANSACTION_RECONCILIATION_PENDING",

                "stage":
                    stage,
            }

        payload = unit_14_order_payload(

            cycle["order_symbol"],

            cycle["direction"],

            "OPEN",

            quantity,

            client_id
        )

        return unit_14_submit_claimed_order(

            "backup_orders",

            client_id,

            payload,

            context
        )


# ============================================================
# 14.41 CONFIRMED HEDGE TRANSACTION HANDOVER
#
# AVAILABLE TO UNIT 15 REPORTING
# ============================================================

def unit_14_confirmed_hedge_transactions(
    account_id,
    cycle_id=None
):

    with unit_14_db() as db:

        query = """

            SELECT

                h.*,

                c.market_symbol,

                c.original_entry,

                c.leverage,

                c.contract_multiplier

            FROM hedge_orders h

            JOIN hedge_cycles c

                ON c.cycle_id = h.cycle_id

            WHERE h.account_id = ?

            AND CAST(

                h.filled_qty AS REAL

            ) > 0
        """

        parameters = [account_id]

        if cycle_id is not None:

            query += """

                AND h.cycle_id = ?
            """

            parameters.append(cycle_id)

        query += """

            ORDER BY h.created_at, h.client_id
        """

        rows = db.execute(

            query,

            parameters

        ).fetchall()

        return [

            dict(row)

            for row in rows
        ]


# ============================================================
# 14.42 CONFIRMED BACKUP TRANSACTION HANDOVER
# ============================================================

def unit_14_confirmed_backup_transactions(
    account_id,
    cycle_id=None
):

    with unit_14_db() as db:

        query = """

            SELECT

                b.*,

                c.market_symbol,

                c.leverage,

                c.contract_multiplier

            FROM backup_orders b

            JOIN hedge_cycles c

                ON c.cycle_id = b.cycle_id

            WHERE b.account_id = ?

            AND CAST(

                b.filled_qty AS REAL

            ) > 0
        """

        parameters = [account_id]

        if cycle_id is not None:

            query += """

                AND b.cycle_id = ?
            """

            parameters.append(cycle_id)

        query += """

            ORDER BY b.created_at, b.client_id
        """

        rows = db.execute(

            query,

            parameters

        ).fetchall()

        return [

            dict(row)

            for row in rows
        ]


# ============================================================
# 14.43 UNIT 14 COMBINED TRANSACTION HANDOVER
# ============================================================

def unit_14_transaction_handover(
    account_id
):

    return {

        "hedge_transactions":

            unit_14_confirmed_hedge_transactions(

                account_id
            ),

        "backup_transactions":

            unit_14_confirmed_backup_transactions(

                account_id
            ),
    }


# ============================================================
# END UNIT 14 PART 2 OF 4
# PART 3 FOLLOWS DIRECTLY
# DO NOT INITIALIZE OR DEPLOY YET
# ============================================================

# ============================================================
# WEEX BOT - COMPLETE RECONSTRUCTED UNIT 14
# VERSION V8 LEAN INDEPENDENT EXECUTION
# PART 3 OF 4
# DYNAMIC HEDGE AND RECOVERY DISPATCHER
# ZERO INDENTATION
# ============================================================


# ============================================================
# 14.44 INDEPENDENT DYNAMIC ATR DISCOVERY
#
# NO DEPENDENCY ON UNIT 5 OR UNIT 6
# NO NEW ENTRY QUALIFICATION
# ============================================================

def unit_14_current_atr(
    market_symbol,
    atr_values=None
):

    atr_values = atr_values or {}

    supplied = atr_values.get(
        market_symbol
    )

    if supplied is not None:

        return unit_14_positive(
            supplied
        )

    snapshot = weex_mark_price(
        market_symbol
    )

    rows = weex_mark_candles(
        market_symbol
    )

    if isinstance(rows, dict):

        rows = rows.get(
            "data", []
        )

    if (

        rows

        and isinstance(rows[0], dict)
    ):

        candles = rows

    else:

        candles = (
            unit_4_v5_normalize_candles(

                rows,

                snapshot["exchange_time_ms"]
            )
        )

    atr = unit_4_dynamic_atr(
        candles,
        14
    )

    return unit_14_positive(
        atr
    )


# ============================================================
# 14.45 INDEPENDENT MARK PRICE DISCOVERY
# ============================================================

def unit_14_current_mark(
    market_symbol,
    marks=None
):

    marks = marks or {}

    supplied = marks.get(
        market_symbol
    )

    if supplied is not None:

        if isinstance(supplied, dict):

            supplied = supplied["price"]

        return unit_14_positive(
            supplied
        )

    snapshot = weex_mark_price(
        market_symbol
    )

    return unit_14_positive(

        snapshot["price"]
    )


# ============================================================
# 14.46 CONFIRMED TP1 DISCOVERY
#
# H1 MUST NOT START AFTER TP1
# EXISTING HEDGE RECOVERY REMAINS ACTIVE
# ============================================================

def unit_14_tp1_executed(lot_id):

    accounting = unit_13_lot_accounting(
        lot_id
    )

    filled = accounting[

        "stage_fills"

    ].get(

        "TP1",

        UNIT14_ZERO
    )

    return filled > 0


# ============================================================
# 14.47 INDEPENDENT HEDGE ACTIVITY DISCOVERY
# ============================================================

def unit_14_hedge_activity(cycle):

    accounting = unit_14_cycle_accounting(

        cycle["cycle_id"]
    )

    started = (

        accounting["hedge_closed"] > 0

        or accounting["hedge_opened"] > 0

        or accounting["hedge_target"] > 0
    )

    recovered = (

        bool(cycle["recovery_completed"])

        and accounting["opposite_remaining"] == 0

        and accounting["hedge_closed"]
            == accounting["recovery_opened"]
    )

    return {

        "hedge_started":
            started,

        "recovery_completed":
            recovered,

        "opposite_active_quantity":

            accounting["opposite_remaining"],

        "original_active_quantity":

            accounting["original_remaining"],

        "accounting":
            accounting,
    }


# ============================================================
# 14.48 PERSISTENT HEDGE TARGET SELECTION
#
# H1 OR MORE
# H2 OR MORE
# COMBINED H1 + H2 OR MORE
# ============================================================

def unit_14_select_hedge_target(
    cycle,
    mark,
    references
):

    if cycle["recovery_started"]:

        return cycle

    if cycle["recovery_completed"]:

        return cycle

    h1 = unit_14_D(

        cycle["h1_quantity"]
    )

    h2 = unit_14_D(

        cycle["h2_quantity"]
    )

    current = unit_14_D(

        cycle["hedge_target"]
    )

    direction = cycle["direction"]

    reached_h1 = unit_14_trigger_reached(

        "H1",

        direction,

        mark,

        references["H1"]
    )

    reached_h2 = unit_14_trigger_reached(

        "H2",

        direction,

        mark,

        references["H2"]
    )

    target = current

    phase = cycle["phase"]

    if reached_h2:

        target = max(

            current,

            h1 + h2
        )

        if target > current:

            if current == 0:

                phase = "H1H2_TRIGGERED"

            else:

                phase = "H2_TRIGGERED"

    elif reached_h1:

        target = max(

            current,

            h1
        )

        if target > current:

            phase = "H1_TRIGGERED"

    if target == current:

        return cycle

    updated = unit_14_update_cycle(

        cycle["cycle_id"],

        phase=phase,

        hedge_target=target
    )

    log(

        "UNIT 14 HEDGE TARGET = "

        + str(target)
    )

    log(

        "UNIT 14 HEDGE PHASE = "

        + phase
    )

    return updated


# ============================================================
# 14.49 HEDGE EXECUTION STAGE IDENTIFICATION
# ============================================================

def unit_14_hedge_stage(
    cycle,
    accounting
):

    h1 = unit_14_D(

        cycle["h1_quantity"]
    )

    target = accounting["hedge_target"]

    closed = accounting["hedge_closed"]

    opened = accounting["hedge_opened"]

    if target <= h1:

        return "H1"

    if (

        closed >= h1

        and opened >= h1

        and h1 > 0
    ):

        return "H2"

    if h1 == 0:

        return "H2"

    return "H1H2"


# ============================================================
# 14.50 RECOVERY EXECUTION STAGE IDENTIFICATION
# ============================================================

def unit_14_recovery_stage(
    cycle,
    accounting
):

    h1 = unit_14_D(

        cycle["h1_quantity"]
    )

    target = accounting["recovery_target"]

    closed = accounting["recovery_closed"]

    opened = accounting["recovery_opened"]

    if target <= h1:

        return "R1"

    if (

        closed >= h1

        and opened >= h1

        and h1 > 0
    ):

        return "R2"

    if h1 == 0:

        return "R2"

    return "R1R2"


# ============================================================
# 14.51 PERSISTENT RECOVERY TARGET SELECTION
#
# DIRECT R1 AFTER H1
# NO MANDATORY H2 BEFORE R1
#
# R1 OR MORE
# R2 OR MORE
# COMBINED R1 + R2 OR MORE
# ============================================================

def unit_14_select_recovery_target(
    cycle,
    accounting,
    mark,
    references
):

    if cycle["recovery_completed"]:

        return cycle

    if accounting["hedge_opened"] <= 0:

        return cycle

    # Finish any confirmed outstanding hedge
    # conversion before normal recovery.

    if not accounting["hedge_complete"]:

        return cycle

    direction = cycle["direction"]

    h1 = unit_14_D(

        cycle["h1_quantity"]
    )

    hedged = accounting["hedge_opened"]

    current = accounting["recovery_target"]

    reached_r1 = unit_14_trigger_reached(

        "R1",

        direction,

        mark,

        references["R1"]
    )

    reached_r2 = unit_14_trigger_reached(

        "R2",

        direction,

        mark,

        references["R2"]
    )

    target = current

    phase = cycle["phase"]

    if reached_r2:

        target = max(

            current,

            hedged
        )

        if target > current:

            if hedged <= h1:

                phase = "DIRECT_R1_TRIGGERED"

            elif current == 0:

                phase = "R1R2_TRIGGERED"

            else:

                phase = "R2_TRIGGERED"

    elif reached_r1:

        first_recovery = min(

            h1,

            hedged
        )

        target = max(

            current,

            first_recovery
        )

        if target > current:

            if hedged <= h1:

                phase = "DIRECT_R1_TRIGGERED"

            else:

                phase = "R1_TRIGGERED"

    if target <= current:

        return cycle

    updated = unit_14_update_cycle(

        cycle["cycle_id"],

        phase=phase,

        recovery_target=target,

        recovery_started=True
    )

    log(

        "UNIT 14 RECOVERY TARGET = "

        + str(target)
    )

    log(

        "UNIT 14 RECOVERY PHASE = "

        + phase
    )

    return updated


# ============================================================
# 14.52 PROGRESSIVE OPENING CAPACITY
#
# ACTUAL AVAILABLE BALANCE
# ACTUAL ORDER DIRECTION LEVERAGE
#
# NO FULL HEDGE RESERVATION
# NO BALANCE CHECK FOR CLOSING
# ============================================================

def unit_14_opening_capacity(
    cycle,
    leg,
    requested_quantity,
    mark,
    context,
    config
):

    requested = unit_14_D(

        requested_quantity
    )

    if requested <= 0:

        return UNIT14_ZERO

    details = unit_14_leg_details(

        cycle,

        leg
    )

    if details["action"] != "OPEN":

        return requested

    direction = details["direction"]

    leverage = unit_14_positive(

        render_leverage(direction)
    )

    strategy = config.get(

        "strategy", {}
    )

    fee = strategy.get(

        "futures_taker_fee_percent",

        "0.08"
    )

    try:

        balance = unit_8_account_balance(

            context
        )

        available = balance.get(

            "available_balance"
        )

        if available is None:

            raise RuntimeError(

                "AVAILABLE BALANCE MISSING"
            )

        quantity = unit_14_affordable_quantity(

            requested_quantity=requested,

            available_balance=available,

            mark_price=mark,

            leverage=leverage,

            quantity_step=cycle["quantity_step"],

            contract_multiplier=cycle[
                "contract_multiplier"
            ],

            fee_percent=fee
        )

        log(

            "UNIT 14 OPENING AVAILABLE = "

            + str(available)
        )

        log(

            "UNIT 14 OPENING REQUESTED = "

            + str(requested)
        )

        log(

            "UNIT 14 OPENING AFFORDABLE = "

            + str(quantity)
        )

        return quantity

    except Exception as exc:

        # A failed balance read must not
        # be interpreted as confirmed zero funds.
        #
        # Submit the outstanding executable
        # quantity and let WEEX accept or reject.

        log(

            "UNIT 14 BALANCE READ ERROR = "

            + str(exc)
        )

        return unit_14_floor(

            requested,

            cycle["quantity_step"]
        )


# ============================================================
# 14.53 DIRECT PROGRESSIVE OPENING EXECUTOR
# ============================================================

def unit_14_execute_progressive_open(
    cycle,
    stage,
    leg,
    requested,
    mark,
    context,
    config
):

    if leg not in ("HO", "RO"):

        raise ValueError(

            "UNIT 14 INVALID OPENING LEG"
        )

    requested = unit_14_D(

        requested
    )

    if requested <= 0:

        return {

            "status":
                "NO_OUTSTANDING_QUANTITY",

            "leg":
                leg,
        }

    capacity = unit_14_opening_capacity(

        cycle,

        leg,

        requested,

        mark,

        context,

        config
    )

    minimum = unit_14_positive(

        cycle["minimum_quantity"]
    )

    if capacity < minimum:

        return {

            "status":
                "OPENING_QUANTITY_PENDING",

            "leg":
                leg,

            "requested":
                str(requested),

            "affordable":
                str(capacity),

            "minimum":
                str(minimum),
        }

    return unit_14_execute_hedge_leg(

        cycle=cycle,

        stage=stage,

        leg=leg,

        requested_quantity=requested,

        context=context,

        opening_quantity_limit=capacity
    )


# ============================================================
# 14.54 EXECUTION RESULT DISCOVERY
# ============================================================

def unit_14_order_confirmed(result):

    if not isinstance(result, dict):

        return False

    filled = unit_14_D(

        result.get("filled_qty") or "0"
    )

    return (

        filled > 0

        and result.get("status")

            in UNIT14_TERMINAL
    )


def unit_14_order_pending(result):

    if not isinstance(result, dict):

        return False

    return result.get(

        "status"

    ) in UNIT14_PENDING


# ============================================================
# 14.55 PROGRESSIVE HEDGE CONVERSION
#
# HC = ORIGINAL CLOSE
# HO = OPPOSITE OPEN
#
# OPEN AGAINST CONFIRMED CLOSES FIRST
# THEN CONTINUE OUTSTANDING CLOSES
# ============================================================

def unit_14_execute_hedge_conversion(
    cycle,
    mark,
    context,
    config
):

    cycle_id = cycle["cycle_id"]

    accounting = unit_14_cycle_accounting(

        cycle_id
    )

    stage = unit_14_hedge_stage(

        cycle,

        accounting
    )

    result = {

        "stage":
            stage,

        "status":
            stage + "_IN_PROGRESS",

        "orders":
            [],

        "accounting":
            accounting,
    }

    if accounting["pending_orders"]:

        result["status"] = (

            stage + "_RECONCILIATION_PENDING"
        )

        return result

    # --------------------------------------------------------
    # FIRST COMPLETE PREVIOUSLY RELEASED QUANTITY
    # --------------------------------------------------------

    open_capacity = (

        accounting["hedge_closed"]

        - accounting["hedge_opened"]
    )

    if open_capacity > 0:

        requested = min(

            open_capacity,

            accounting["hedge_open_outstanding"]
        )

        order = unit_14_execute_progressive_open(

            cycle,

            stage,

            "HO",

            requested,

            mark,

            context,

            config
        )

        result["orders"].append(order)

        accounting = unit_14_cycle_accounting(

            cycle_id
        )

        result["accounting"] = accounting

        if unit_14_order_pending(order):

            return result

    # --------------------------------------------------------
    # CLOSE OUTSTANDING ORIGINAL QUANTITY
    # NO AVAILABLE FUNDS REQUIREMENT
    # --------------------------------------------------------

    outstanding_close = accounting[

        "hedge_close_outstanding"
    ]

    if outstanding_close > 0:

        order = unit_14_execute_hedge_leg(

            cycle=cycle,

            stage=stage,

            leg="HC",

            requested_quantity=outstanding_close,

            context=context
        )

        result["orders"].append(order)

        accounting = unit_14_cycle_accounting(

            cycle_id
        )

        result["accounting"] = accounting

        if unit_14_order_pending(order):

            return result

        if not unit_14_order_confirmed(order):

            return result

    # --------------------------------------------------------
    # OPEN OPPOSITE QUANTITY FROM CONFIRMED CLOSE
    # --------------------------------------------------------

    available_to_open = (

        accounting["hedge_closed"]

        - accounting["hedge_opened"]
    )

    outstanding_open = min(

        available_to_open,

        accounting["hedge_open_outstanding"]
    )

    if outstanding_open > 0:

        order = unit_14_execute_progressive_open(

            cycle,

            stage,

            "HO",

            outstanding_open,

            mark,

            context,

            config
        )

        result["orders"].append(order)

    accounting = unit_14_cycle_accounting(

        cycle_id
    )

    result["accounting"] = accounting

    if accounting["hedge_complete"]:

        h1 = unit_14_D(

            cycle["h1_quantity"]
        )

        target = accounting["hedge_target"]

        if target <= h1:

            phase = "H1_COMPLETE"

        else:

            phase = "H2_COMPLETE"

        unit_14_update_cycle(

            cycle_id,

            phase=phase
        )

        result["status"] = phase

    else:

        unit_14_update_cycle(

            cycle_id,

            phase=stage + "_IN_PROGRESS"
        )

    return result


# ============================================================
# 14.56 PROGRESSIVE RECOVERY CONVERSION
#
# RC = OPPOSITE CLOSE
# RO = ORIGINAL RECOVERY OPEN
#
# NO AVAILABLE FUNDS CHECK FOR RC
# ============================================================

def unit_14_execute_recovery_conversion(
    cycle,
    mark,
    context,
    config
):

    cycle_id = cycle["cycle_id"]

    accounting = unit_14_cycle_accounting(

        cycle_id
    )

    stage = unit_14_recovery_stage(

        cycle,

        accounting
    )

    result = {

        "stage":
            stage,

        "status":
            stage + "_IN_PROGRESS",

        "orders":
            [],

        "accounting":
            accounting,
    }

    if accounting["pending_orders"]:

        result["status"] = (

            stage + "_RECONCILIATION_PENDING"
        )

        return result

    # --------------------------------------------------------
    # COMPLETE PREVIOUSLY RELEASED RECOVERY QUANTITY
    # --------------------------------------------------------

    open_capacity = (

        accounting["recovery_closed"]

        - accounting["recovery_opened"]
    )

    if open_capacity > 0:

        requested = min(

            open_capacity,

            accounting["recovery_open_outstanding"]
        )

        order = unit_14_execute_progressive_open(

            cycle,

            stage,

            "RO",

            requested,

            mark,

            context,

            config
        )

        result["orders"].append(order)

        accounting = unit_14_cycle_accounting(

            cycle_id
        )

        result["accounting"] = accounting

        if unit_14_order_pending(order):

            return result

    # --------------------------------------------------------
    # CLOSE OUTSTANDING OPPOSITE HEDGE
    # --------------------------------------------------------

    outstanding_close = accounting[

        "recovery_close_outstanding"
    ]

    if outstanding_close > 0:

        order = unit_14_execute_hedge_leg(

            cycle=cycle,

            stage=stage,

            leg="RC",

            requested_quantity=outstanding_close,

            context=context
        )

        result["orders"].append(order)

        accounting = unit_14_cycle_accounting(

            cycle_id
        )

        result["accounting"] = accounting

        if unit_14_order_pending(order):

            return result

        if not unit_14_order_confirmed(order):

            return result

    # --------------------------------------------------------
    # RESTORE ORIGINAL POSITION QUANTITY
    # --------------------------------------------------------

    available_to_restore = (

        accounting["recovery_closed"]

        - accounting["recovery_opened"]
    )

    outstanding_open = min(

        available_to_restore,

        accounting["recovery_open_outstanding"]
    )

    if outstanding_open > 0:

        order = unit_14_execute_progressive_open(

            cycle,

            stage,

            "RO",

            outstanding_open,

            mark,

            context,

            config
        )

        result["orders"].append(order)

    accounting = unit_14_cycle_accounting(

        cycle_id
    )

    result["accounting"] = accounting

    # --------------------------------------------------------
    # COMPLETE ENTIRE RECOVERY SEQUENCE
    #
    # DIRECT R1 CAN COMPLETE A HALF HEDGE
    # R2 COMPLETES A FULL HEDGE
    # --------------------------------------------------------

    fully_restored = (

        accounting["recovery_complete"]

        and accounting["opposite_remaining"] == 0

        and accounting["recovery_opened"]

            == accounting["hedge_closed"]

        and accounting["recovery_closed"]

            == accounting["hedge_opened"]

        and not accounting["pending_orders"]
    )

    if fully_restored:

        unit_14_update_cycle(

            cycle_id,

            phase="RECOVERY_COMPLETE",

            recovery_started=True,

            recovery_completed=True
        )

        result["status"] = "RECOVERY_COMPLETE"

        result["backup_eligible"] = True

        return result

    if accounting["recovery_complete"]:

        unit_14_update_cycle(

            cycle_id,

            phase="R1_COMPLETE",

            recovery_started=True
        )

        result["status"] = "R1_COMPLETE"

    else:

        unit_14_update_cycle(

            cycle_id,

            phase=stage + "_IN_PROGRESS",

            recovery_started=True
        )

    result["backup_eligible"] = False

    return result


# ============================================================
# 14.57 ACTIVE HEDGE OWNERSHIP DISCOVERY
#
# RETAIN CYCLE EVEN WHEN ORIGINAL
# POSITION QUANTITY BECOMES ZERO
# ============================================================

def unit_14_cycle_requires_management(
    cycle
):

    accounting = unit_14_cycle_accounting(

        cycle["cycle_id"]
    )

    if accounting["pending_orders"]:

        return True

    if accounting["opposite_remaining"] > 0:

        return True

    if (

        accounting["hedge_closed"]

        > accounting["recovery_opened"]
    ):

        return True

    if (

        accounting["hedge_target"] > 0

        and not cycle["recovery_completed"]
    ):

        return True

    lot_accounting = unit_13_lot_accounting(

        cycle["lot_id"]
    )

    return (

        lot_accounting["remaining_quantity"] > 0
    )


# ============================================================
# 14.58 UNIT 13 / UNIT 14 MANAGEMENT OWNERSHIP
#
# AVAILABLE TO CONTINUOUS SCAN
#
# PREVENT TP AND HEDGE EXECUTORS
# FROM CONSUMING THE SAME QUANTITY
# ============================================================

def unit_14_managed_lot_ids(context):

    managed = set()

    cycles = unit_14_account_cycles(

        context
    )

    for cycle in cycles:

        accounting = unit_14_cycle_accounting(

            cycle["cycle_id"]
        )

        active_conversion = (

            bool(accounting["pending_orders"])

            or (

                accounting["hedge_target"] > 0

                and not cycle["recovery_completed"]
            )

            or accounting["opposite_remaining"] > 0
        )

        if active_conversion:

            managed.add(

                cycle["lot_id"]
            )

    return managed


# ============================================================
# 14.59 INDEPENDENT HEDGE STATUS REPORT
# ============================================================

def unit_14_cycle_status(
    cycle,
    mark,
    atr,
    references,
    indices
):

    accounting = unit_14_cycle_accounting(

        cycle["cycle_id"]
    )

    result = {

        "cycle_id":
            cycle["cycle_id"],

        "lot_id":
            cycle["lot_id"],

        "symbol":
            cycle["order_symbol"],

        "direction":
            cycle["direction"],

        "mark":
            str(mark),

        "dynamic_atr":
            str(atr),

        "original_entry":
            cycle["original_entry"],

        "original_quantity":
            cycle["original_quantity"],

        "adverse_peak":
            cycle["adverse_peak"],

        "adverse_atr_index":

            str(indices["adverse_atr_index"]),

        "recovery_atr_index":

            str(indices["recovery_atr_index"]),

        "h1_trigger":
            str(references["H1"]),

        "h2_trigger":
            str(references["H2"]),

        "r1_trigger":
            str(references["R1"]),

        "r2_trigger":
            str(references["R2"]),

        "h1_quantity":
            cycle["h1_quantity"],

        "h2_quantity":
            cycle["h2_quantity"],

        "hedge_target":

            str(accounting["hedge_target"]),

        "hedge_closed":

            str(accounting["hedge_closed"]),

        "hedge_opened":

            str(accounting["hedge_opened"]),

        "recovery_target":

            str(accounting["recovery_target"]),

        "recovery_closed":

            str(accounting["recovery_closed"]),

        "recovery_opened":

            str(accounting["recovery_opened"]),

        "opposite_remaining":

            str(accounting["opposite_remaining"]),

        "recovery_started":

            bool(cycle["recovery_started"]),

        "recovery_completed":

            bool(cycle["recovery_completed"]),

        "status":
            cycle["phase"],
    }

    for stage in UNIT14_HEDGE_STAGES:

        result[

            stage.lower() + "_trigger_reached"

        ] = unit_14_trigger_reached(

            stage,

            cycle["direction"],

            mark,

            references[stage]
        )

    return result


# ============================================================
# 14.60 COMPLETE HEDGE AND RECOVERY DISPATCHER
#
# H1 / H2 / H1H2
# R1 / R2 / R1R2
# DIRECT R1
#
# NO NEW ENTRY SIGNAL REQUIREMENT
# ============================================================

def unit_14_manage_hedge_cycle(
    cycle,
    mark,
    dynamic_atr,
    context,
    config
):

    with UNIT14_LOCK:

        cycle_id = cycle["cycle_id"]

        cycle = unit_14_get_cycle(

            cycle_id
        )

        if cycle is None:

            raise RuntimeError(

                "UNIT 14 CYCLE NOT FOUND"
            )

        if (

            cycle["account_id"]

            != context["account_id"]

            or cycle["environment"]

            != context["environment"]
        ):

            raise RuntimeError(

                "UNIT 14 CYCLE ACCOUNT MISMATCH"
            )

        mark = unit_14_positive(mark)

        atr = unit_14_positive(

            dynamic_atr
        )

        direction = cycle["direction"]

        # ----------------------------------------------------
        # UPDATE ADVERSE PEAK
        # ----------------------------------------------------

        if not cycle["recovery_completed"]:

            peak = unit_14_update_adverse_peak(

                direction,

                cycle["adverse_peak"],

                mark
            )

            cycle = unit_14_update_cycle(

                cycle_id,

                adverse_peak=peak
            )

        references = unit_14_atr_references(

            cycle["original_entry"],

            cycle["adverse_peak"],

            atr,

            direction
        )

        indices = unit_14_atr_indices(

            cycle["original_entry"],

            cycle["adverse_peak"],

            mark,

            atr,

            direction
        )

        accounting = unit_14_cycle_accounting(

            cycle_id
        )

        def finish(
            status,
            execution=None,
            backup_eligible=False
        ):

            current = unit_14_get_cycle(

                cycle_id
            )

            result = unit_14_cycle_status(

                current,

                mark,

                atr,

                references,

                indices
            )

            result["status"] = status

            result["execution"] = execution

            result["backup_eligible"] = (

                backup_eligible
            )

            log(

                "UNIT 14 "

                + direction

                + " STATUS = "

                + status
            )

            log(

                "UNIT 14 DYNAMIC ATR = "

                + str(atr)
            )

            log(

                "UNIT 14 ADVERSE ATR INDEX = "

                + str(

                    indices["adverse_atr_index"]
                )
            )

            log(

                "UNIT 14 RECOVERY ATR INDEX = "

                + str(

                    indices["recovery_atr_index"]
                )
            )

            log(

                "UNIT 14 HEDGE CLOSED = "

                + result["hedge_closed"]
            )

            log(

                "UNIT 14 HEDGE OPENED = "

                + result["hedge_opened"]
            )

            log(

                "UNIT 14 RECOVERY CLOSED = "

                + result["recovery_closed"]
            )

            log(

                "UNIT 14 RECOVERY OPENED = "

                + result["recovery_opened"]
            )

            return result

        # ----------------------------------------------------
        # COMPLETED RECOVERY HANDOVER TO BACKUPS
        # ----------------------------------------------------

        if cycle["recovery_completed"]:

            return finish(

                "RECOVERY_COMPLETE",

                backup_eligible=True
            )

        # ----------------------------------------------------
        # RECONCILE OUTSTANDING ORDERS
        # ----------------------------------------------------

        if accounting["pending_orders"]:

            return finish(

                "TRANSACTION_RECONCILIATION_PENDING"
            )

        # ----------------------------------------------------
        # EXISTING TP1 AND CLOSED POSITION DISCOVERY
        #
        # ONLY APPLIES BEFORE HEDGE INITIATION
        # ----------------------------------------------------

        if accounting["hedge_target"] == 0:

            lot = unit_13_get_lot(

                cycle["lot_id"]
            )

            if lot is None:

                return finish(

                    "ORIGINAL_LOT_UNAVAILABLE"
                )

            lot_accounting = (

                unit_13_lot_accounting(

                    cycle["lot_id"]
                )
            )

            if lot_accounting[

                "remaining_quantity"

            ] <= 0:

                return finish(

                    "ORIGINAL_POSITION_CLOSED"
                )

            if unit_14_tp1_executed(

                cycle["lot_id"]
            ):

                return finish(

                    "TP1_ALREADY_EXECUTED"
                )

            if lot.get("exit_stage"):

                return finish(

                    "UNIT13_EXIT_IN_PROGRESS"
                )

        # ----------------------------------------------------
        # RECOVERY PRIORITY
        #
        # IF H1 IS COMPLETE AND MARKET RECOVERS,
        # DIRECT R1 IS PERMITTED BEFORE H2.
        # ----------------------------------------------------

        if accounting["hedge_complete"]:

            cycle = unit_14_select_recovery_target(

                cycle,

                accounting,

                mark,

                references
            )

            accounting = unit_14_cycle_accounting(

                cycle_id
            )

        # ----------------------------------------------------
        # EXECUTE OR CONTINUE RECOVERY
        # ----------------------------------------------------

        if cycle["recovery_started"]:

            if (

                accounting["recovery_target"] > 0

                and not accounting["recovery_complete"]
            ):

                execution = (

                    unit_14_execute_recovery_conversion(

                        cycle,

                        mark,

                        context,

                        config
                    )
                )

                return finish(

                    execution["status"],

                    execution,

                    execution.get(

                        "backup_eligible",

                        False
                    )
                )

            # R1 completed, but an opposite
            # hedge quantity still exists.

            if accounting["opposite_remaining"] > 0:

                return finish(

                    "R1_COMPLETE_AWAITING_R2"
                )

            # Restore completion state after
            # a restart between confirmed fill
            # and persistent cycle update.

            if (

                accounting["hedge_closed"] > 0

                and accounting["recovery_opened"]

                    == accounting["hedge_closed"]

                and accounting["recovery_closed"]

                    == accounting["hedge_opened"]

                and accounting["opposite_remaining"] == 0
            ):

                unit_14_update_cycle(

                    cycle_id,

                    phase="RECOVERY_COMPLETE",

                    recovery_started=True,

                    recovery_completed=True
                )

                return finish(

                    "RECOVERY_COMPLETE",

                    backup_eligible=True
                )

            return finish(

                "RECOVERY_QUANTITY_PENDING"
            )

        # ----------------------------------------------------
        # H1 / H2 / COMBINED H1H2 TARGET SELECTION
        # ----------------------------------------------------

        cycle = unit_14_select_hedge_target(

            cycle,

            mark,

            references
        )

        accounting = unit_14_cycle_accounting(

            cycle_id
        )

        # ----------------------------------------------------
        # EXECUTE OR CONTINUE OUTSTANDING HEDGE
        # ----------------------------------------------------

        if (

            accounting["hedge_target"] > 0

            and not accounting["hedge_complete"]
        ):

            execution = (

                unit_14_execute_hedge_conversion(

                    cycle,

                    mark,

                    context,

                    config
                )
            )

            return finish(

                execution["status"],

                execution
            )

        # ----------------------------------------------------
        # MONITOR COMPLETED HEDGE
        # ----------------------------------------------------

        if accounting["hedge_complete"]:

            h1 = unit_14_D(

                cycle["h1_quantity"]
            )

            if accounting["hedge_target"] <= h1:

                return finish(

                    "H1_COMPLETE_AWAITING_H2_OR_R1"
                )

            return finish(

                "H2_COMPLETE_AWAITING_RECOVERY"
            )

        return finish(

            "MONITORING_H1"
        )


# ============================================================
# 14.61 DISCOVER NEW AND EXISTING REGISTERED E0 LOTS
#
# INDEPENDENT OF UNIT 12 NEW ENTRY RESULT
# ============================================================

def unit_14_discover_cycles(context):

    lots = unit_13_account_lots(

        context["account_id"]
    )

    registered = []

    errors = []

    for lot in lots:

        if lot["environment"] != (

            context["environment"]
        ):

            continue

        if lot["entry_type"] != "E0":

            continue

        try:

            cycle = unit_14_register_cycle(

                lot
            )

            if cycle is not None:

                registered.append(

                    cycle["cycle_id"]
                )

        except Exception as exc:

            errors.append({

                "lot_id":
                    lot["lot_id"],

                "error":
                    str(exc),
            })

            log(

                "UNIT 14 CYCLE DISCOVERY ERROR = "

                + str(exc)
            )

    return {

        "registered":
            registered,

        "errors":
            errors,
    }


# ============================================================
# 14.62 INDEPENDENT HEDGE SCAN
#
# EXISTING CYCLES ARE READ DIRECTLY
# NOT ONLY FROM CURRENT OPEN ORIGINAL POSITIONS
# ============================================================

def unit_14_scan_hedges(
    config,
    context,
    marks=None,
    atr_values=None
):

    marks = dict(marks or {})

    atr_values = dict(

        atr_values or {}
    )

    result = {

        "version":
            UNIT14_VERSION,

        "account_id":
            context["account_id"],

        "environment":
            context["environment"],

        "status":
            "MONITORING",

        "cycles":
            [],

        "backup_eligible_cycles":
            [],

        "managed_lot_ids":
            [],

        "errors":
            [],
    }

    with UNIT14_LOCK:

        reconciliation = (

            unit_14_reconcile_pending(

                context
            )
        )

        result["reconciliation"] = (

            reconciliation
        )

        result["errors"].extend(

            reconciliation["errors"]
        )

        sync_errors = reconciliation[

            "synchronization"

        ]["errors"]

        result["errors"].extend(

            sync_errors
        )

        sync_error_symbols = {

            item["symbol"]

            for item in sync_errors

            if item.get("symbol")
        }

        discovery = unit_14_discover_cycles(

            context
        )

        result["discovery"] = discovery

        result["errors"].extend(

            discovery["errors"]
        )

        cycles = unit_14_account_cycles(

            context
        )

        submitted_symbols = set()

        for cycle in cycles:

            cycle_id = cycle["cycle_id"]

            order_symbol = cycle["order_symbol"]

            market_symbol = cycle["market_symbol"]

            try:

                if order_symbol in sync_error_symbols:

                    continue

                if not unit_14_cycle_requires_management(

                    cycle
                ):

                    continue

                if order_symbol in submitted_symbols:

                    continue

                if cycle["recovery_completed"]:

                    result[

                        "backup_eligible_cycles"

                    ].append(cycle_id)

                    continue

                if market_symbol not in marks:

                    marks[market_symbol] = (

                        unit_14_current_mark(

                            market_symbol
                        )
                    )

                if market_symbol not in atr_values:

                    atr_values[market_symbol] = (

                        unit_14_current_atr(

                            market_symbol
                        )
                    )

                managed = unit_14_manage_hedge_cycle(

                    cycle=cycle,

                    mark=marks[market_symbol],

                    dynamic_atr=atr_values[market_symbol],

                    context=context,

                    config=config
                )

                result["cycles"].append(

                    managed
                )

                if managed.get(

                    "backup_eligible"
                ):

                    result[

                        "backup_eligible_cycles"

                    ].append(cycle_id)

                execution = managed.get(

                    "execution"
                )

                if isinstance(execution, dict):

                    orders = execution.get(

                        "orders", []
                    )

                    if any(

                        order.get("client_id")

                        for order in orders

                        if isinstance(order, dict)
                    ):

                        submitted_symbols.add(

                            order_symbol
                        )

            except Exception as exc:

                result["errors"].append({

                    "cycle_id":
                        cycle_id,

                    "symbol":
                        order_symbol,

                    "error":
                        str(exc),
                })

                log(

                    "UNIT 14 CYCLE EXECUTION ERROR = "

                    + str(exc)
                )

        result["managed_lot_ids"] = sorted(

            unit_14_managed_lot_ids(

                context
            )
        )

        result["submitted_symbols"] = sorted(

            submitted_symbols
        )

        result["marks"] = marks

        result["atr_values"] = atr_values

        if result["errors"]:

            result["status"] = (

                "MONITORING_WITH_ERRORS"
            )

        log(

            "UNIT 14 ACTIVE CYCLES = "

            + str(len(result["cycles"]))
        )

        log(

            "UNIT 14 BACKUP ELIGIBLE CYCLES = "

            + str(

                len(

                    result["backup_eligible_cycles"]
                )
            )
        )

    return result


# ============================================================
# END UNIT 14 PART 3 OF 4
# PART 4 FOLLOWS DIRECTLY
#
# B1 - B5 PROGRESSIVE BACKUP EXECUTION
# INDEPENDENT BACKUP TP HANDOVER
# FINAL UNIT 14 ADAPTER
# DATABASE INITIALIZATION
#
# DO NOT DEPLOY YET
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE RECONSTRUCTED UNIT 14
# VERSION V8 LEAN INDEPENDENT EXECUTION
# PART 4 OF 4
# PROGRESSIVE BACKUPS AND FINAL EXECUTION ADAPTER
# ZERO INDENTATION
# ============================================================


# ============================================================
# 14.63 BACKUP CONFIGURATION
#
# REUSE EXISTING UNIT 2 CONFIGURATION
# NO NEW RENDER ENVIRONMENT VARIABLES
# ============================================================

def unit_14_backup_configuration(config):

    strategy = config.get("strategy", {})

    enabled = strategy.get(
        "backup_enabled",
        True
    )

    if isinstance(enabled, str):

        enabled = enabled.strip().lower() in (
            "true",
            "1",
            "yes",
            "on"
        )

    percent = unit_14_D(

        strategy.get(
            "backup_margin_percent",
            "0.5"
        )
    )

    buffer = unit_14_D(

        strategy.get(
            "backup_buffer_percent",
            "0.3"
        )
    )

    exposure_cap = unit_14_D(

        strategy.get(
            "exposure_cap_percent",
            "100"
        )
    )

    maximum = int(

        strategy.get(
            "max_backups",
            5
        )
    )

    return {

        "enabled":
            bool(enabled),

        "backup_percent":
            max(UNIT14_ZERO, percent),

        "buffer_percent":
            max(UNIT14_ZERO, buffer),

        "exposure_cap_percent":

            min(
                Decimal("100"),
                max(
                    UNIT14_ZERO,
                    exposure_cap
                )
            ),

        "max_backups":
            max(0, min(5, maximum)),

        "progressive_funding":
            True,

        "full_ladder_reservation":
            False,

        "independent_tp_management":
            True,

        "recursive_hedging":
            False,
    }


# ============================================================
# 14.64 FRESH BACKUP LIQUIDATION TRIGGER
#
# LONG  = LQ + BUFFER
# SHORT = LQ - BUFFER
#
# TRIGGER BEFORE LIQUIDATION
# ============================================================

def unit_14_backup_trigger(
    liquidation_price,
    direction,
    buffer_percent
):

    liquidation = unit_14_positive(
        liquidation_price
    )

    buffer = unit_14_D(
        buffer_percent
    ) / 100

    if direction == "LONG":

        return liquidation * (
            UNIT14_ONE + buffer
        )

    if direction == "SHORT":

        return liquidation * (
            UNIT14_ONE - buffer
        )

    raise ValueError(
        "UNIT 14 INVALID BACKUP DIRECTION"
    )


def unit_14_backup_trigger_reached(
    mark_price,
    trigger_price,
    direction
):

    mark = unit_14_positive(
        mark_price
    )

    trigger = unit_14_positive(
        trigger_price
    )

    if direction == "LONG":

        return mark <= trigger

    if direction == "SHORT":

        return mark >= trigger

    raise ValueError(
        "UNIT 14 INVALID BACKUP DIRECTION"
    )


# ============================================================
# 14.65 ACCOUNT-WIDE COMMITTED MARGIN
#
# USE EXCHANGE POSITION MARGIN WHERE AVAILABLE
# ============================================================

def unit_14_committed_margin(positions):

    total = UNIT14_ZERO

    for position in positions:

        margin = None

        for field in (

            "initialMargin",

            "positionMargin",

            "isolatedMargin",

            "margin"
        ):

            value = position.get(field)

            if value is None:

                continue

            try:

                candidate = unit_14_D(value)

                if candidate >= 0:

                    margin = candidate

                    break

            except Exception:

                continue

        if margin is None:

            size = unit_14_position_size(
                position
            )

            entry = (

                position.get("entryPrice")

                or position.get("averageOpenPrice")

                or position.get("avgPrice")
            )

            leverage = position.get(
                "leverage"
            )

            if (

                size > 0

                and entry is not None

                and leverage is not None
            ):

                margin = (

                    size

                    * unit_14_positive(entry)

                    / unit_14_positive(leverage)
                )

        if margin is None:

            raise RuntimeError(

                "UNIT 14 POSITION MARGIN UNAVAILABLE"
            )

        total += margin

    return total


# ============================================================
# 14.66 OUTSTANDING BACKUP MARGIN RESERVATION
#
# RESERVE ONLY SUBMITTED UNFILLED QUANTITY
# NEVER RESERVE ALL FIVE BACKUPS
# ============================================================

def unit_14_reserved_backup_margin(context):

    with unit_14_db() as db:

        rows = db.execute("""

            SELECT

                b.requested_qty,

                b.filled_qty,

                s.requested_margin,

                s.requested_quantity

            FROM backup_orders b

            JOIN backup_stages s

                ON s.cycle_id = b.cycle_id

                AND s.stage = b.stage

            WHERE b.account_id = ?

            AND b.environment = ?

            AND b.status IN (

                'SUBMITTING',

                'ACK_UNKNOWN',

                'ACKNOWLEDGED',

                'PARTIALLY_FILLED'
            )

        """, (

            context["account_id"],

            context["environment"]

        )).fetchall()

    total = UNIT14_ZERO

    for row in rows:

        requested = unit_14_D(

            row["requested_qty"]
        )

        filled = unit_14_D(

            row["filled_qty"]
        )

        stage_quantity = unit_14_D(

            row["requested_quantity"] or "0"
        )

        stage_margin = unit_14_D(

            row["requested_margin"] or "0"
        )

        if stage_quantity <= 0:

            continue

        outstanding = max(

            UNIT14_ZERO,

            requested - filled
        )

        total += (

            outstanding

            * stage_margin

            / stage_quantity
        )

    return total


# ============================================================
# 14.67 PROGRESSIVE BACKUP MARGIN
#
# B1 - B5 EACH USE FRESH AVAILABLE BALANCE
# ============================================================

def unit_14_backup_margin(
    balance,
    positions,
    context,
    policy
):

    available = max(

        UNIT14_ZERO,

        unit_14_D(
            balance["available_balance"]
        )
    )

    requested = (

        available

        * policy["backup_percent"]

        / 100
    )

    equity = balance.get(
        "account_equity"
    )

    if equity is None:

        return {

            "status":
                "ACCOUNT_EQUITY_UNAVAILABLE",

            "requested_margin":
                requested,

            "permitted_margin":
                UNIT14_ZERO,
        }

    equity = max(

        UNIT14_ZERO,

        unit_14_D(equity)
    )

    committed = unit_14_committed_margin(

        positions
    )

    reserved = unit_14_reserved_backup_margin(

        context
    )

    maximum_exposure = (

        equity

        * policy["exposure_cap_percent"]

        / 100
    )

    remaining_capacity = max(

        UNIT14_ZERO,

        maximum_exposure

        - committed

        - reserved
    )

    permitted = min(

        requested,

        available,

        remaining_capacity
    )

    return {

        "status":
            "CALCULATED",

        "available_balance":
            available,

        "account_equity":
            equity,

        "requested_margin":
            requested,

        "committed_margin":
            committed,

        "reserved_margin":
            reserved,

        "maximum_exposure":
            maximum_exposure,

        "remaining_capacity":
            remaining_capacity,

        "permitted_margin":
            permitted,
    }


# ============================================================
# 14.68 BACKUP CONTRACT DISCOVERY
# ============================================================

def unit_14_backup_contract(
    cycle,
    contracts=None
):

    contracts = contracts or {}

    contract = contracts.get(

        cycle["order_symbol"]
    )

    if contract is None:

        contract = contracts.get(

            cycle["market_symbol"]
        )

    if contract is None:

        contract = (

            unit_8_contract_specifications(

                cycle["market_symbol"]
            )
        )

    return contract


# ============================================================
# 14.69 BACKUP EXECUTABLE QUANTITY
#
# REUSE UNIT 7 SIZING
# NO HARDCODED CONTRACT PRECISION
# ============================================================

def unit_14_backup_quantity(
    cycle,
    margin,
    mark,
    contract
):

    leverage = unit_14_positive(

        render_leverage(

            cycle["direction"]
        )
    )

    sizing = unit_7_calculate_quantity(

        margin_usdt=margin,

        leverage=leverage,

        mark_price=mark,

        quantity_step=contract[
            "quantity_step"
        ],

        minimum_quantity=contract[
            "minimum_quantity"
        ],

        contract_multiplier=contract.get(
            "contract_multiplier",
            "1"
        ),

        minimum_notional=contract.get(
            "minimum_notional",
            "0"
        ),

        symmetrical=False
    )

    quantity = unit_14_D(

        sizing.get("quantity") or "0"
    )

    return {

        "quantity":
            quantity,

        "leverage":
            leverage,

        "sizing":
            sizing,

        "executable":

            quantity >= unit_14_D(

                contract["minimum_quantity"]
            )

            and bool(

                sizing.get(
                    "minimum_quantity_pass"
                )
            ),
    }


# ============================================================
# 14.70 INDEPENDENT BACKUP LOT IDENTITY
#
# ONE VIRTUAL POSITION PER CONFIRMED
# BACKUP ORDER
# ============================================================

def unit_14_backup_lot_id(order):

    return order["client_id"]


# ============================================================
# 14.71 REGISTER CONFIRMED BACKUP WITH UNIT 13
#
# USE ACTUAL FILLED QUANTITY
# USE ACTUAL AVERAGE FILL PRICE
#
# NEVER USE REQUESTED QUANTITY OR MARK PRICE
# AS CONFIRMED EXECUTION DATA
# ============================================================

def unit_14_register_confirmed_backup(
    order,
    cycle,
    contract,
    config
):

    if order["status"] not in UNIT14_TERMINAL:

        return None

    filled = unit_14_D(

        order["filled_qty"]
    )

    if filled <= 0:

        return None

    average = order.get(

        "average_fill_price"
    )

    if average is None:

        return None

    average = unit_14_positive(

        average
    )

    lot_id = unit_14_backup_lot_id(

        order
    )

    leverage = order.get(

        "execution_leverage"
    )

    if leverage is None:

        raise RuntimeError(

            "UNIT 14 BACKUP EXECUTION LEVERAGE MISSING"
        )

    transaction = {

        "virtual_position_id":
            lot_id,

        "entry_type":
            order["stage"],

        "account_id":
            order["account_id"],

        "execution_environment":
            order["environment"],

        "market_symbol":
            cycle["market_symbol"],

        "order_symbol":
            order["order_symbol"],

        "direction":
            order["direction"],

        "confirmed_quantity":
            filled,

        "entry_price":
            average,

        "leverage":
            unit_14_positive(leverage),

        "client_order_id":
            order["client_id"],

        "exchange_order_id":
            order.get("exchange_order_id"),

        "created_at":
            order["created_at"],

        "source":
            "UNIT14_CONFIRMED_BACKUP",
    }

    unit_13_register_position(

        transaction,

        contract,

        config
    )

    with unit_14_db() as db:

        db.execute("""

            UPDATE backup_orders

            SET

                registered_lot_id = ?,

                updated_at = ?

            WHERE client_id = ?

        """, (

            lot_id,

            int(time.time()),

            order["client_id"]
        ))

    log(

        "UNIT 14 "

        + order["stage"]

        + " INDEPENDENT LOT = "

        + lot_id
    )

    log(

        "UNIT 14 BACKUP CONFIRMED SIZE = "

        + str(filled)
    )

    log(

        "UNIT 14 BACKUP ENTRY PRICE = "

        + str(average)
    )

    return lot_id


# ============================================================
# 14.72 BACKUP REGISTRATION REPLAY
#
# RECOVER HANDOVER AFTER PROCESS RESTART
# ============================================================

def unit_14_sync_confirmed_backups(
    config,
    context,
    contracts=None
):

    with unit_14_db() as db:

        rows = db.execute("""

            SELECT *

            FROM backup_orders

            WHERE account_id = ?

            AND environment = ?

            AND status IN (

                'FILLED',

                'CANCELED',

                'REJECTED'
            )

            AND CAST(filled_qty AS REAL) > 0

            AND average_fill_price IS NOT NULL

            AND registered_lot_id IS NULL

            ORDER BY created_at, client_id

        """, (

            context["account_id"],

            context["environment"]

        )).fetchall()

    registered = []

    errors = []

    for row in rows:

        order = dict(row)

        try:

            cycle = unit_14_get_cycle(

                order["cycle_id"]
            )

            if cycle is None:

                raise RuntimeError(

                    "BACKUP PARENT CYCLE MISSING"
                )

            contract = unit_14_backup_contract(

                cycle,

                contracts
            )

            lot_id = (

                unit_14_register_confirmed_backup(

                    order,

                    cycle,

                    contract,

                    config
                )
            )

            if lot_id is not None:

                registered.append(lot_id)

        except Exception as exc:

            errors.append({

                "client_id":
                    order["client_id"],

                "symbol":
                    order["order_symbol"],

                "error":
                    str(exc),
            })

            log(

                "UNIT 14 BACKUP HANDOVER ERROR = "

                + str(exc)
            )

    return {

        "registered_lots":
            registered,

        "errors":
            errors,
    }


# ============================================================
# 14.73 PERSIST BACKUP EXECUTION LEVERAGE
#
# SAVE BEFORE ORDER SUBMISSION
# ============================================================

def unit_14_save_backup_leverage(
    client_id,
    leverage
):

    leverage = unit_14_positive(

        leverage
    )

    with unit_14_db() as db:

        db.execute("""

            UPDATE backup_orders

            SET execution_leverage = ?

            WHERE client_id = ?

        """, (

            unit_14_amount(leverage),

            client_id
        ))


# ============================================================
# 14.74 BACKUP STAGE COMPLETION
#
# COMPLETION REQUIRES CONFIRMED FILLS
# AND INDEPENDENT UNIT 13 REGISTRATION
# ============================================================

def unit_14_finalize_backup_stage(
    cycle_id,
    stage
):

    accounting = unit_14_backup_accounting(

        cycle_id,

        stage
    )

    orders = unit_14_backup_orders(

        cycle_id,

        stage
    )

    if accounting["pending_orders"]:

        return unit_14_update_backup_stage(

            cycle_id,

            stage,

            status="RECONCILIATION_PENDING"
        )

    if accounting["confirmed_quantity"] <= 0:

        return unit_14_get_backup_stage(

            cycle_id,

            stage
        )

    all_registered = all(

        bool(order.get("registered_lot_id"))

        for order in orders

        if unit_14_D(

            order["filled_qty"]

        ) > 0
    )

    if not all_registered:

        return unit_14_update_backup_stage(

            cycle_id,

            stage,

            status="TP_HANDOVER_PENDING"
        )

    if accounting["quantity_complete"]:

        return unit_14_update_backup_stage(

            cycle_id,

            stage,

            status="COMPLETE"
        )

    return unit_14_update_backup_stage(

        cycle_id,

        stage,

        status="PARTIALLY_COMPLETE"
    )


# ============================================================
# 14.75 NEXT INDEPENDENT BACKUP STAGE
#
# B1 BEFORE B2
# B2 BEFORE B3
# B3 BEFORE B4
# B4 BEFORE B5
# ============================================================

def unit_14_next_backup_stage(
    cycle_id,
    maximum=5
):

    stages = unit_14_backup_stages(

        cycle_id
    )

    allowed = UNIT14_BACKUP_STAGES[

        :maximum
    ]

    for state in stages:

        if state["stage"] not in allowed:

            continue

        if state["status"] == "COMPLETE":

            continue

        return state

    return None


# ============================================================
# 14.76 ACTIVE BACKUP FAMILY DISCOVERY
#
# ORIGINAL E0 OR ANY REGISTERED BACKUP
# MUST STILL HAVE ACTIVE QUANTITY
# ============================================================

def unit_14_backup_family_active(cycle):

    original = unit_13_lot_accounting(

        cycle["lot_id"]
    )

    if original["remaining_quantity"] > 0:

        return True

    orders = unit_14_backup_orders(

        cycle["cycle_id"]
    )

    for order in orders:

        if order["status"] in UNIT14_PENDING:

            return True

        lot_id = order.get(

            "registered_lot_id"
        )

        if not lot_id:

            continue

        accounting = unit_13_lot_accounting(

            lot_id
        )

        if accounting["remaining_quantity"] > 0:

            return True

    return False


# ============================================================
# 14.77 DIRECT BACKUP SUBMISSION WITH
# PERSISTENT EXECUTION LEVERAGE
# ============================================================

def unit_14_submit_backup(
    cycle,
    stage,
    quantity,
    leverage,
    context
):

    with UNIT14_LOCK:

        accounting = unit_14_backup_accounting(

            cycle["cycle_id"],

            stage
        )

        quantity = unit_14_floor(

            min(

                unit_14_D(quantity),

                accounting["outstanding_quantity"]
            ),

            cycle["quantity_step"]
        )

        minimum = unit_14_positive(

            cycle["minimum_quantity"]
        )

        if quantity < minimum:

            return {

                "status":
                    "BELOW_EXECUTABLE_QUANTITY",

                "quantity":
                    str(quantity),
            }

        client_id = unit_14_claim_backup_order(

            cycle,

            stage,

            quantity,

            context
        )

        if client_id is None:

            return {

                "status":
                    "TRANSACTION_RECONCILIATION_PENDING"
            }

        unit_14_save_backup_leverage(

            client_id,

            leverage
        )

        payload = unit_14_order_payload(

            cycle["order_symbol"],

            cycle["direction"],

            "OPEN",

            quantity,

            client_id
        )

        return unit_14_submit_claimed_order(

            "backup_orders",

            client_id,

            payload,

            context
        )


# ============================================================
# 14.78 COMPLETE PROGRESSIVE BACKUP DISPATCHER
# ============================================================

def unit_14_manage_backup_cycle(
    cycle,
    mark,
    config,
    context,
    contracts=None
):

    with UNIT14_LOCK:

        cycle_id = cycle["cycle_id"]

        cycle = unit_14_get_cycle(

            cycle_id
        )

        policy = unit_14_backup_configuration(

            config
        )

        result = {

            "cycle_id":
                cycle_id,

            "symbol":
                cycle["order_symbol"],

            "direction":
                cycle["direction"],

            "status":
                "MONITORING_BACKUPS",

            "stage":
                None,

            "order":
                None,
        }

        # ----------------------------------------------------
        # BACKUPS ONLY AFTER COMPLETED RECOVERY
        # ----------------------------------------------------

        if not cycle["recovery_completed"]:

            result["status"] = (

                "AWAITING_HEDGE_RECOVERY"
            )

            return result

        if not policy["enabled"]:

            result["status"] = (

                "BACKUPS_DISABLED"
            )

            return result

        if not unit_14_backup_family_active(

            cycle
        ):

            result["status"] = (

                "BACKUP_FAMILY_CLOSED"
            )

            return result

        # ----------------------------------------------------
        # FINALIZE PREVIOUSLY CONFIRMED BACKUPS
        # ----------------------------------------------------

        for stage in UNIT14_BACKUP_STAGES:

            unit_14_finalize_backup_stage(

                cycle_id,

                stage
            )

        state = unit_14_next_backup_stage(

            cycle_id,

            policy["max_backups"]
        )

        if state is None:

            result["status"] = (

                "BACKUP_LADDER_COMPLETE"
            )

            return result

        stage = state["stage"]

        result["stage"] = stage

        accounting = unit_14_backup_accounting(

            cycle_id,

            stage
        )

        if accounting["pending_orders"]:

            result["status"] = (

                stage + "_RECONCILIATION_PENDING"
            )

            return result

        if state["status"] == "TP_HANDOVER_PENDING":

            result["status"] = (

                stage + "_TP_HANDOVER_PENDING"
            )

            return result

        # ----------------------------------------------------
        # FRESH ACTIVE EXCHANGE POSITION
        # ----------------------------------------------------

        positions = unit_14_fresh_positions(

            context
        )

        active_size = unit_14_active_size(

            positions,

            cycle["order_symbol"],

            cycle["direction"]
        )

        if active_size <= 0:

            result["status"] = (

                "NO_ACTIVE_ORIGINAL_DIRECTION"
            )

            return result

        liquidation = unit_14_liquidation_price(

            positions,

            cycle["order_symbol"],

            cycle["direction"]
        )

        mark = unit_14_positive(mark)

        contract = unit_14_backup_contract(

            cycle,

            contracts
        )

        # ----------------------------------------------------
        # INITIAL BACKUP TRIGGER
        #
        # AFTER TRIGGERING, RETAIN THE TARGET
        # UNTIL THE STAGE IS COMPLETED
        # ----------------------------------------------------

        target = accounting["requested_quantity"]

        if target <= 0:

            if liquidation is None:

                result["status"] = (

                    stage + "_LIQUIDATION_PRICE_UNAVAILABLE"
                )

                return result

            trigger = unit_14_backup_trigger(

                liquidation,

                cycle["direction"],

                policy["buffer_percent"]
            )

            reached = unit_14_backup_trigger_reached(

                mark,

                trigger,

                cycle["direction"]
            )

            unit_14_update_backup_stage(

                cycle_id,

                stage,

                liquidation_reference=liquidation,

                trigger_price=trigger
            )

            result["liquidation_price"] = (

                str(liquidation)
            )

            result["trigger_price"] = str(

                trigger
            )

            result["trigger_reached"] = reached

            log(

                "UNIT 14 "

                + stage

                + " LIQUIDATION REFERENCE = "

                + str(liquidation)
            )

            log(

                "UNIT 14 "

                + stage

                + " TRIGGER PRICE = "

                + str(trigger)
            )

            if not reached:

                result["status"] = (

                    stage + "_MONITORING"
                )

                return result

        # ----------------------------------------------------
        # FRESH PROGRESSIVE FUNDING
        # ----------------------------------------------------

        balance = unit_8_account_balance(

            context
        )

        funding = unit_14_backup_margin(

            balance,

            positions,

            context,

            policy
        )

        permitted = funding["permitted_margin"]

        result["funding"] = funding

        if permitted <= 0:

            result["status"] = (

                stage + "_NO_EXECUTABLE_MARGIN"
            )

            return result

        sizing = unit_14_backup_quantity(

            cycle,

            permitted,

            mark,

            contract
        )

        if not sizing["executable"]:

            result["status"] = (

                stage + "_BELOW_EXCHANGE_MINIMUM"
            )

            result["sizing"] = sizing

            return result

        # ----------------------------------------------------
        # PERSIST INITIAL BACKUP TARGET
        # ----------------------------------------------------

        if target <= 0:

            target = sizing["quantity"]

            unit_14_update_backup_stage(

                cycle_id,

                stage,

                status="TRIGGERED",

                requested_margin=permitted,

                requested_quantity=target
            )

        accounting = unit_14_backup_accounting(

            cycle_id,

            stage
        )

        quantity = min(

            accounting["outstanding_quantity"],

            sizing["quantity"]
        )

        # ----------------------------------------------------
        # DIRECT EXCHANGE EXECUTION
        # ----------------------------------------------------

        order = unit_14_submit_backup(

            cycle,

            stage,

            quantity,

            sizing["leverage"],

            context
        )

        result["order"] = order

        # ----------------------------------------------------
        # CONFIRMED BACKUP TP HANDOVER
        # ----------------------------------------------------

        if order.get("client_id"):

            updated = unit_14_get_backup_order(

                order["client_id"]
            )

            if updated is not None:

                lot_id = (

                    unit_14_register_confirmed_backup(

                        updated,

                        cycle,

                        contract,

                        config
                    )
                )

                result["registered_lot_id"] = (

                    lot_id
                )

        state = unit_14_finalize_backup_stage(

            cycle_id,

            stage
        )

        result["status"] = (

            stage

            + "_"

            + state["status"]
        )

        result["accounting"] = (

            unit_14_backup_accounting(

                cycle_id,

                stage
            )
        )

        return result


# ============================================================
# 14.79 INDEPENDENT BACKUP SCAN
# ============================================================

def unit_14_scan_backups(
    config,
    context,
    cycle_ids,
    marks=None,
    contracts=None,
    submitted_symbols=None
):

    marks = marks or {}

    contracts = contracts or {}

    submitted_symbols = set(

        submitted_symbols or []
    )

    result = {

        "status":
            "MONITORING",

        "backups":
            [],

        "errors":
            [],

        "registered_lots":
            [],
    }

    with UNIT14_LOCK:

        synchronization = (

            unit_14_sync_confirmed_backups(

                config,

                context,

                contracts
            )
        )

        result["registered_lots"].extend(

            synchronization["registered_lots"]
        )

        result["errors"].extend(

            synchronization["errors"]
        )

        blocked_symbols = {

            error["symbol"]

            for error in synchronization["errors"]

            if error.get("symbol")
        }

        for cycle_id in dict.fromkeys(cycle_ids):

            try:

                cycle = unit_14_get_cycle(

                    cycle_id
                )

                if cycle is None:

                    continue

                symbol = cycle["order_symbol"]

                if symbol in blocked_symbols:

                    continue

                if symbol in submitted_symbols:

                    continue

                mark = unit_14_current_mark(

                    cycle["market_symbol"],

                    marks
                )

                managed = unit_14_manage_backup_cycle(

                    cycle,

                    mark,

                    config,

                    context,

                    contracts
                )

                result["backups"].append(

                    managed
                )

                if managed.get(

                    "registered_lot_id"
                ):

                    result["registered_lots"].append(

                        managed["registered_lot_id"]
                    )

                order = managed.get("order")

                if (

                    isinstance(order, dict)

                    and order.get("client_id")
                ):

                    submitted_symbols.add(

                        symbol
                    )

                log(

                    "UNIT 14 BACKUP STATUS = "

                    + managed["status"]
                )

            except Exception as exc:

                result["errors"].append({

                    "cycle_id":
                        cycle_id,

                    "error":
                        str(exc),
                })

                log(

                    "UNIT 14 BACKUP SCAN ERROR = "

                    + str(exc)
                )

    result["submitted_symbols"] = sorted(

        submitted_symbols
    )

    if result["errors"]:

        result["status"] = (

            "MONITORING_WITH_ERRORS"
        )

    return result


# ============================================================
# 14.80 UNIT 13 EXECUTION COORDINATION
#
# USE EXISTING UNIT 13 EXECUTOR
# NO RECONSTRUCTION OF TP STRATEGY
# ============================================================

UNIT14_ORIGINAL_UNIT13_MANAGER = (

    unit_13_manage_position
)


def unit_14_coordinated_unit13_manager(

    lot,

    mark,

    exchange_active_size,

    config,

    context,

    dynamic_atr=None
):

    with UNIT14_LOCK:

        managed = unit_14_managed_lot_ids(

            context
        )

        if lot["lot_id"] in managed:

            return {

                "lot_id":
                    lot["lot_id"],

                "status":
                    "UNIT14_ACTIVE_CONVERSION",

                "exchange_write":
                    False,
            }

        pending = unit_14_pending_orders(

            context,

            lot["order_symbol"]
        )

        if pending:

            return {

                "lot_id":
                    lot["lot_id"],

                "status":
                    "UNIT14_TRANSACTION_PENDING",

                "exchange_write":
                    False,
            }

        return UNIT14_ORIGINAL_UNIT13_MANAGER(

            lot,

            mark,

            exchange_active_size,

            config,

            context,

            dynamic_atr
        )


def unit_14_install_unit13_coordination():

    global unit_13_manage_position

    unit_13_manage_position = (

        unit_14_coordinated_unit13_manager
    )


# ============================================================
# 14.81 BACKUP DATABASE SCHEMA COMPLETION
#
# PRESERVE EXECUTION LEVERAGE
# NO EXISTING RECORD DELETION
# ============================================================

def unit_14_complete_database_schema():

    with unit_14_db() as db:

        columns = {

            row["name"]

            for row in db.execute(

                "PRAGMA table_info(backup_orders)"

            ).fetchall()
        }

        if "execution_leverage" not in columns:

            db.execute("""

                ALTER TABLE backup_orders

                ADD COLUMN execution_leverage TEXT

            """)


# ============================================================
# 14.82 FINAL INDEPENDENT UNIT 14 EXECUTION
#
# RECONCILE
# DISCOVER
# EXECUTE HEDGE / RECOVERY
# EXECUTE BACKUPS
# HAND OVER CONFIRMED TRANSACTIONS
# ============================================================

def fresh_reconstruction_unit_14(
    config,
    context=None,
    positions=None,
    contracts=None,
    marks=None,
    atr_values=None
):

    global FRESH_RECONSTRUCTION_UNIT_14_RESULT

    if context is None:

        context = unit_8_account_context(

            config
        )

    contracts = contracts or {}

    marks = marks or {}

    atr_values = atr_values or {}

    result = {

        "version":
            UNIT14_VERSION,

        "account_id":
            context["account_id"],

        "environment":
            context["environment"],

        "status":
            "RUNNING",

        "hedge_result":
            None,

        "backup_result":
            None,

        "managed_lot_ids":
            [],

        "confirmed_transactions":
            {},

        "errors":
            [],

        "bot_mode_dependency":
            False,

        "entry_signal_dependency":
            False,
    }

    with UNIT14_LOCK:

        try:

            # ------------------------------------------------
            # IMPORT CONFIRMED E0 TRANSACTIONS
            # ------------------------------------------------

            unit_13_import_e0(

                context,

                config,

                contracts
            )

            # ------------------------------------------------
            # HEDGE AND RECOVERY EXECUTION
            # ------------------------------------------------

            hedge_result = unit_14_scan_hedges(

                config,

                context,

                marks,

                atr_values
            )

            result["hedge_result"] = (

                hedge_result
            )

            result["errors"].extend(

                hedge_result["errors"]
            )

            # ------------------------------------------------
            # DISCOVER ALL RECOVERED ACTIVE FAMILIES
            # ------------------------------------------------

            backup_cycles = list(

                hedge_result[
                    "backup_eligible_cycles"
                ]
            )

            for cycle in unit_14_account_cycles(

                context
            ):

                if not cycle["recovery_completed"]:

                    continue

                if unit_14_backup_family_active(

                    cycle
                ):

                    backup_cycles.append(

                        cycle["cycle_id"]
                    )

            # ------------------------------------------------
            # PROGRESSIVE B1 - B5 EXECUTION
            # ------------------------------------------------

            backup_result = unit_14_scan_backups(

                config=config,

                context=context,

                cycle_ids=backup_cycles,

                marks=hedge_result.get(

                    "marks",

                    marks
                ),

                contracts=contracts,

                submitted_symbols=hedge_result.get(

                    "submitted_symbols",

                    []
                )
            )

            result["backup_result"] = (

                backup_result
            )

            result["errors"].extend(

                backup_result["errors"]
            )

            # ------------------------------------------------
            # FINAL EXECUTION OWNERSHIP
            # ------------------------------------------------

            result["managed_lot_ids"] = sorted(

                unit_14_managed_lot_ids(

                    context
                )
            )

            # ------------------------------------------------
            # CONFIRMED TRANSACTION HANDOVER
            # ------------------------------------------------

            result["confirmed_transactions"] = (

                unit_14_transaction_handover(

                    context["account_id"]
                )
            )

            result["status"] = (

                "MONITORING_WITH_ERRORS"

                if result["errors"]

                else "MONITORING"
            )

        except Exception as exc:

            result["status"] = "EXECUTION_ERROR"

            result["errors"].append({

                "error":
                    str(exc)
            })

            log(

                "UNIT 14 EXECUTION ERROR = "

                + str(exc)
            )

    FRESH_RECONSTRUCTION_UNIT_14_RESULT = (

        result
    )

    log(

        "UNIT 14 VERSION = "

        + UNIT14_VERSION
    )

    log(

        "UNIT 14 FINAL STATUS = "

        + result["status"]
    )

    log(

        "UNIT 14 MANAGED LOTS = "

        + str(

            result["managed_lot_ids"]
        )
    )

    return result


# ============================================================
# 14.83 CONTINUOUS SCAN HYBRID ADAPTER
#
# SAME EXECUTION PATH FOR EXISTING
# AND NEWLY CONFIRMED POSITIONS
# ============================================================

def fresh_unit_14_hybrid_adapter(

    execution_config,

    account_context,

    positions=None,

    contracts=None,

    marks=None,

    atr_values=None
):

    return fresh_reconstruction_unit_14(

        config=execution_config,

        context=account_context,

        positions=positions,

        contracts=contracts,

        marks=marks,

        atr_values=atr_values
    )


# ============================================================
# 14.84 STARTUP INITIALIZATION
#
# INITIALIZE DATABASE ONLY
# NO AUTOMATIC STARTUP ORDER
# ============================================================

FRESH_UNIT_14_VALIDATION_READY = False

FRESH_UNIT_14_OPTIMIZATION_READY = False

FRESH_RECONSTRUCTION_UNIT_14_RESULT = {

    "version":
        UNIT14_VERSION,

    "status":
        "NOT_INITIALIZED",
}


try:

    unit_14_initialize_database()

    unit_14_complete_database_schema()

    unit_14_install_unit13_coordination()

    FRESH_UNIT_14_OPTIMIZATION_READY = True

    FRESH_RECONSTRUCTION_UNIT_14_RESULT = {

        "version":
            UNIT14_VERSION,

        "status":
            "INITIALIZED_AWAITING_CONTINUOUS_SCAN",

        "database":
            UNIT14_DB_PATH,

        "hedge_execution":
            True,

        "recovery_execution":
            True,

        "combined_hedge_execution":
            True,

        "combined_recovery_execution":
            True,

        "direct_r1":
            True,

        "progressive_backups":
            True,

        "independent_backup_tp":
            True,

        "bot_mode_dependency":
            False,

        "exchange_write":
            False,
    }

    log(

        "UNIT 14 VERSION = "

        + UNIT14_VERSION
    )

    log(

        "UNIT 14 DATABASE = "

        + UNIT14_DB_PATH
    )

    log(

        "UNIT 14 H1-H2 EXECUTOR = INITIALIZED"
    )

    log(

        "UNIT 14 R1-R2 EXECUTOR = INITIALIZED"
    )

    log(

        "UNIT 14 COMBINED EXECUTION = ENABLED"
    )

    log(

        "UNIT 14 DIRECT R1 = ENABLED"
    )

    log(

        "UNIT 14 B1-B5 EXECUTOR = INITIALIZED"
    )

    log(

        "UNIT 14 INDEPENDENT BACKUP TP = ENABLED"
    )

    log(

        "UNIT 14 UNIT13 COORDINATION = ENABLED"
    )

    log(

        "UNIT 14 BOT_MODE DEPENDENCY = FALSE"
    )

    log(

        "UNIT 14 STATUS = "

        "INITIALIZED_AWAITING_CONTINUOUS_SCAN"
    )

except Exception as exc:

    FRESH_UNIT_14_OPTIMIZATION_READY = False

    FRESH_RECONSTRUCTION_UNIT_14_RESULT = {

        "version":
            UNIT14_VERSION,

        "status":
            "INITIALIZATION_ERROR",

        "error":
            str(exc),
    }

    log(

        "UNIT 14 INITIALIZATION ERROR = "

        + str(exc)
    )


# ============================================================
# END UNIT 14 PART 4 OF 4
# END COMPLETE RECONSTRUCTED UNIT 14 V8
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE RECONSTRUCTED UNIT 15
# VERSION V8 LEAN INDEPENDENT REPORTING
# PART 1 OF 3
# ZERO INDENTATION
# ============================================================

UNIT15_VERSION = "V8_LEAN_INDEPENDENT"

UNIT15_DB_PATH = "/var/data/unit15_reporting_v8.sqlite3"

UNIT15_LOCK = threading.RLock()

UNIT15_ZERO = Decimal("0")

UNIT15_WAT = timezone(
    timedelta(hours=1)
)

UNIT15_REPORT_HOURS = (
    5,
    13,
    21
)

UNIT15_COMMANDS = {
    "/report": 0,
    "/report1h": 1,
    "/report8h": 8,
    "/report24h": 24,
}

UNIT15_STARTUP_TIME = int(
    time.time()
)

UNIT15_WORKER_STARTED = False

UNIT15_STOP_EVENT = threading.Event()

UNIT15_WORKER_THREAD = None


# ============================================================
# 15.1 DECIMAL FOUNDATION
# ============================================================

def unit15_decimal(value):

    result = Decimal(str(value))

    if not result.is_finite():

        raise ValueError(
            "UNIT 15 INVALID NUMBER"
        )

    return result


def unit15_amount(value):

    return format(
        unit15_decimal(value),
        "f"
    )


def unit15_optional_amount(value):

    if value is None:

        return None

    return unit15_amount(value)


# ============================================================
# 15.2 REPORTING TIME
# ============================================================

def unit15_now():

    return int(time.time())


def unit15_wat_time(timestamp=None):

    if timestamp is None:

        timestamp = unit15_now()

    return datetime.fromtimestamp(
        timestamp,
        UNIT15_WAT
    )


def unit15_time_text(timestamp=None):

    return unit15_wat_time(
        timestamp
    ).strftime(
        "%Y-%m-%d %H:%M:%S WAT"
    )


def unit15_report_window(
    hours,
    end_time=None
):

    if end_time is None:

        end_time = unit15_now()

    hours = int(hours)

    if hours not in (1, 8, 24):

        raise ValueError(
            "UNIT 15 INVALID REPORT HOURS"
        )

    return {
        "hours": hours,
        "start_time": end_time - hours * 3600,
        "end_time": end_time,
    }


# ============================================================
# 15.3 INDEPENDENT SQLITE CONNECTION
# ============================================================

@contextmanager
def unit15_db():

    os.makedirs(
        os.path.dirname(UNIT15_DB_PATH),
        exist_ok=True
    )

    db = sqlite3.connect(
        UNIT15_DB_PATH,
        timeout=30
    )

    db.row_factory = sqlite3.Row

    db.execute(
        "PRAGMA busy_timeout=30000"
    )

    try:

        yield db

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()


# ============================================================
# 15.4 REPORTING DATABASE INITIALIZATION
#
# REPORTING DATABASE DOES NOT CONTROL
# EXECUTION DATABASES
# ============================================================

def unit15_initialize_database():

    with unit15_db() as db:

        db.executescript("""

        CREATE TABLE IF NOT EXISTS transactions (

            transaction_id TEXT PRIMARY KEY,

            account_id TEXT NOT NULL,

            environment TEXT NOT NULL,

            market_symbol TEXT,

            order_symbol TEXT NOT NULL,

            lot_id TEXT,

            cycle_id TEXT,

            entry_type TEXT,

            direction TEXT NOT NULL,

            stage TEXT NOT NULL,

            action TEXT NOT NULL,

            quantity TEXT NOT NULL,

            average_price TEXT,

            leverage TEXT,

            contract_multiplier TEXT,

            exchange_order_id TEXT,

            status TEXT NOT NULL,

            source TEXT NOT NULL,

            created_at INTEGER NOT NULL,

            updated_at INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS equity_snapshots (

            account_id TEXT NOT NULL,

            environment TEXT NOT NULL,

            snapshot_time INTEGER NOT NULL,

            available_balance TEXT,

            account_equity TEXT,

            open_positions INTEGER,

            PRIMARY KEY (

                account_id,

                environment,

                snapshot_time
            )
        );

        CREATE TABLE IF NOT EXISTS position_snapshots (

            account_id TEXT NOT NULL,

            environment TEXT NOT NULL,

            order_symbol TEXT NOT NULL,

            direction TEXT NOT NULL,

            quantity TEXT NOT NULL,

            entry_price TEXT,

            mark_price TEXT,

            unrealized_pnl TEXT,

            liquidation_price TEXT,

            updated_at INTEGER NOT NULL,

            PRIMARY KEY (

                account_id,

                environment,

                order_symbol,

                direction
            )
        );

        CREATE TABLE IF NOT EXISTS report_deliveries (

            delivery_id TEXT PRIMARY KEY,

            account_id TEXT NOT NULL,

            environment TEXT NOT NULL,

            report_type TEXT NOT NULL,

            window_start INTEGER,

            window_end INTEGER,

            message TEXT,

            status TEXT NOT NULL,

            telegram_message_id TEXT,

            attempts INTEGER NOT NULL DEFAULT 0,

            created_at INTEGER NOT NULL,

            updated_at INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS telegram_commands (

            update_id INTEGER PRIMARY KEY,

            chat_id TEXT NOT NULL,

            command TEXT NOT NULL,

            status TEXT NOT NULL,

            created_at INTEGER NOT NULL,

            updated_at INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS reporting_state (

            state_key TEXT PRIMARY KEY,

            state_value TEXT,

            updated_at INTEGER NOT NULL
        );

        CREATE INDEX IF NOT EXISTS
        unit15_transaction_account_time_idx

        ON transactions (

            account_id,

            environment,

            updated_at
        );

        CREATE INDEX IF NOT EXISTS
        unit15_transaction_lot_idx

        ON transactions (

            account_id,

            lot_id
        );

        CREATE INDEX IF NOT EXISTS
        unit15_equity_time_idx

        ON equity_snapshots (

            account_id,

            environment,

            snapshot_time
        );

        """)


# ============================================================
# 15.5 PERSISTENT REPORTING STATE
# ============================================================

def unit15_get_state(
    key,
    default=None
):

    with unit15_db() as db:

        row = db.execute("""

            SELECT state_value

            FROM reporting_state

            WHERE state_key = ?

        """, (key,)).fetchone()

    if row is None:

        return default

    return row["state_value"]


def unit15_set_state(
    key,
    value
):

    with unit15_db() as db:

        db.execute("""

            INSERT INTO reporting_state (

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

            str(value),

            unit15_now()
        ))


# ============================================================
# 15.6 INDEPENDENT TRANSACTION STORAGE
#
# CUMULATIVE CONFIRMED FILLS
# ONE RECORD PER EXCHANGE ORDER
# ============================================================

def unit15_store_transaction(record):

    quantity = unit15_decimal(
        record["quantity"]
    )

    if quantity <= 0:

        return False

    transaction_id = record[
        "transaction_id"
    ]

    with UNIT15_LOCK:

        with unit15_db() as db:

            db.execute(
                "BEGIN IMMEDIATE"
            )

            previous = db.execute("""

                SELECT *

                FROM transactions

                WHERE transaction_id = ?

            """, (
                transaction_id,
            )).fetchone()

            if previous is not None:

                if (

                    previous["account_id"]

                    != record["account_id"]

                    or previous["environment"]

                    != record["environment"]
                ):

                    raise RuntimeError(

                        "UNIT 15 TRANSACTION "

                        "IDENTITY MISMATCH"
                    )

                old_quantity = unit15_decimal(

                    previous["quantity"]
                )

                if quantity < old_quantity:

                    return False

                if (

                    quantity == old_quantity

                    and record.get("average_price")
                        is None

                    and previous["average_price"]
                        is not None
                ):

                    record = dict(record)

                    record["average_price"] = (

                        previous["average_price"]
                    )

            db.execute("""

                INSERT INTO transactions (

                    transaction_id,

                    account_id,

                    environment,

                    market_symbol,

                    order_symbol,

                    lot_id,

                    cycle_id,

                    entry_type,

                    direction,

                    stage,

                    action,

                    quantity,

                    average_price,

                    leverage,

                    contract_multiplier,

                    exchange_order_id,

                    status,

                    source,

                    created_at,

                    updated_at
                )

                VALUES (

                    ?, ?, ?, ?, ?,

                    ?, ?, ?, ?, ?,

                    ?, ?, ?, ?, ?,

                    ?, ?, ?, ?, ?
                )

                ON CONFLICT(transaction_id)

                DO UPDATE SET

                    quantity =
                        excluded.quantity,

                    average_price =
                        excluded.average_price,

                    exchange_order_id =
                        COALESCE(

                            excluded.exchange_order_id,

                            transactions.exchange_order_id
                        ),

                    status =
                        excluded.status,

                    updated_at =
                        excluded.updated_at

            """, (

                transaction_id,

                record["account_id"],

                record["environment"],

                record.get("market_symbol"),

                record["order_symbol"],

                record.get("lot_id"),

                record.get("cycle_id"),

                record.get("entry_type"),

                record["direction"],

                record["stage"],

                record["action"],

                unit15_amount(quantity),

                unit15_optional_amount(
                    record.get("average_price")
                ),

                unit15_optional_amount(
                    record.get("leverage")
                ),

                unit15_optional_amount(
                    record.get("contract_multiplier")
                ),

                record.get("exchange_order_id"),

                record["status"],

                record["source"],

                int(record["created_at"]),

                int(record["updated_at"])
            ))

    return True


# ============================================================
# 15.7 UNIT 12 CONFIRMED E0 COLLECTION
#
# READ CONFIRMED EXECUTION RECORDS
# NEVER SUBMIT AN ENTRY ORDER
# ============================================================

def unit15_collect_entries(context):

    transactions = (
        unit_12_confirmed_transactions(
            context["account_id"]
        )
    )

    collected = 0

    for item in transactions:

        if item["execution_environment"] != (

            context["environment"]
        ):

            continue

        lot = unit_13_get_lot(

            item["virtual_position_id"]
        )

        multiplier = None

        if lot is not None:

            multiplier = lot.get(
                "contract_multiplier"
            )

        record = {

            "transaction_id":

                "E0:" + item["client_order_id"],

            "account_id":
                item["account_id"],

            "environment":
                item["execution_environment"],

            "market_symbol":
                item["market_symbol"],

            "order_symbol":
                item["order_symbol"],

            "lot_id":
                item["virtual_position_id"],

            "entry_type":
                "E0",

            "direction":
                item["direction"],

            "stage":
                "E0",

            "action":
                "OPEN",

            "quantity":
                item["confirmed_quantity"],

            "average_price":
                item["entry_price"],

            "leverage":
                item["leverage"],

            "contract_multiplier":
                multiplier,

            "exchange_order_id":
                item.get("exchange_order_id"),

            "status":
                item["status"],

            "source":
                "UNIT12",

            "created_at":
                item["created_at"],

            "updated_at":
                item["updated_at"],
        }

        if unit15_store_transaction(record):

            collected += 1

    return collected


# ============================================================
# 15.8 UNIT 13 CONFIRMED TP COLLECTION
#
# E0 AND B1 - B5 INDEPENDENT TP RECORDS
# ============================================================

def unit15_collect_take_profits(context):

    transactions = (

        unit_13_confirmed_transactions(

            context["account_id"]
        )
    )

    collected = 0

    for item in transactions:

        lot = unit_13_get_lot(

            item["lot_id"]
        )

        if lot is None:

            continue

        if lot["environment"] != (

            context["environment"]
        ):

            continue

        record = {

            "transaction_id":

                "TP:" + item["client_id"],

            "account_id":
                lot["account_id"],

            "environment":
                lot["environment"],

            "market_symbol":
                lot["market_symbol"],

            "order_symbol":
                lot["order_symbol"],

            "lot_id":
                lot["lot_id"],

            "entry_type":
                lot["entry_type"],

            "direction":
                lot["direction"],

            "stage":
                item["stage"],

            "action":
                "CLOSE",

            "quantity":
                item["filled_qty"],

            "average_price":
                item.get("average_fill_price"),

            "leverage":
                lot["leverage"],

            "contract_multiplier":
                lot["contract_multiplier"],

            "exchange_order_id":
                item.get("exchange_order_id"),

            "status":
                item["status"],

            "source":
                "UNIT13",

            "created_at":
                item["created_at"],

            "updated_at":
                item["updated_at"],
        }

        if unit15_store_transaction(record):

            collected += 1

    return collected


# ============================================================
# 15.9 UNIT 14 CONFIRMED HEDGE COLLECTION
#
# HC = ORIGINAL CLOSE
# HO = OPPOSITE OPEN
# RC = OPPOSITE CLOSE
# RO = ORIGINAL RECOVERY OPEN
# ============================================================

def unit15_collect_hedges(context):

    transactions = (

        unit_14_confirmed_hedge_transactions(

            context["account_id"]
        )
    )

    collected = 0

    for item in transactions:

        if item["environment"] != (

            context["environment"]
        ):

            continue

        record = {

            "transaction_id":

                "HR:" + item["client_id"],

            "account_id":
                item["account_id"],

            "environment":
                item["environment"],

            "market_symbol":
                item["market_symbol"],

            "order_symbol":
                item["order_symbol"],

            "lot_id":
                item["lot_id"],

            "cycle_id":
                item["cycle_id"],

            "entry_type":
                "E0",

            "direction":
                item["direction"],

            "stage":

                item["stage"]

                + "_"

                + item["leg"],

            "action":
                item["action"],

            "quantity":
                item["filled_qty"],

            "average_price":
                item.get("average_fill_price"),

            "leverage":
                item.get("leverage"),

            "contract_multiplier":
                item.get("contract_multiplier"),

            "exchange_order_id":
                item.get("exchange_order_id"),

            "status":
                item["status"],

            "source":
                "UNIT14_HEDGE",

            "created_at":
                item["created_at"],

            "updated_at":
                item["updated_at"],
        }

        if unit15_store_transaction(record):

            collected += 1

    return collected


# ============================================================
# 15.10 UNIT 14 CONFIRMED BACKUP COLLECTION
#
# INDEPENDENT B1 - B5 OPENING RECORDS
# ============================================================

def unit15_collect_backups(context):

    transactions = (

        unit_14_confirmed_backup_transactions(

            context["account_id"]
        )
    )

    collected = 0

    for item in transactions:

        if item["environment"] != (

            context["environment"]
        ):

            continue

        record = {

            "transaction_id":

                "BK:" + item["client_id"],

            "account_id":
                item["account_id"],

            "environment":
                item["environment"],

            "market_symbol":
                item["market_symbol"],

            "order_symbol":
                item["order_symbol"],

            "lot_id":

                item.get("registered_lot_id")

                or item["client_id"],

            "cycle_id":
                item["cycle_id"],

            "entry_type":
                item["stage"],

            "direction":
                item["direction"],

            "stage":
                item["stage"],

            "action":
                "OPEN",

            "quantity":
                item["filled_qty"],

            "average_price":
                item.get("average_fill_price"),

            "leverage":
                item.get("execution_leverage"),

            "contract_multiplier":
                item.get("contract_multiplier"),

            "exchange_order_id":
                item.get("exchange_order_id"),

            "status":
                item["status"],

            "source":
                "UNIT14_BACKUP",

            "created_at":
                item["created_at"],

            "updated_at":
                item["updated_at"],
        }

        if unit15_store_transaction(record):

            collected += 1

    return collected


# ============================================================
# 15.11 COMPLETE TRANSACTION COLLECTION
#
# FAILURE IN ONE SOURCE DOES NOT
# PREVENT COLLECTION FROM OTHER SOURCES
# ============================================================

def unit15_collect_transactions(context):

    result = {

        "E0": 0,

        "TP": 0,

        "HEDGE": 0,

        "BACKUP": 0,

        "errors": [],
    }

    collectors = (

        ("E0", unit15_collect_entries),

        ("TP", unit15_collect_take_profits),

        ("HEDGE", unit15_collect_hedges),

        ("BACKUP", unit15_collect_backups),
    )

    for name, collector in collectors:

        try:

            result[name] = collector(
                context
            )

        except Exception as exc:

            result["errors"].append({

                "source":
                    name,

                "error":
                    str(exc),
            })

            log(

                "UNIT 15 COLLECTION ERROR = "

                + name

                + ": "

                + str(exc)
            )

    result["status"] = (

        "COLLECTED_WITH_ERRORS"

        if result["errors"]

        else "COLLECTED"
    )

    return result


# ============================================================
# 15.12 EQUITY SNAPSHOT STORAGE
#
# NO ASSUMPTION THAT AVAILABLE BALANCE
# EQUALS TOTAL ACCOUNT EQUITY
# ============================================================

def unit15_store_equity_snapshot(
    context,
    balance,
    positions=None
):

    now = unit15_now()

    available = balance.get(

        "available_balance"
    )

    equity = balance.get(

        "account_equity"
    )

    if available is None and equity is None:

        return False

    position_count = None

    if positions is not None:

        position_count = len(positions)

    with unit15_db() as db:

        db.execute("""

            INSERT INTO equity_snapshots (

                account_id,

                environment,

                snapshot_time,

                available_balance,

                account_equity,

                open_positions
            )

            VALUES (?, ?, ?, ?, ?, ?)

            ON CONFLICT (

                account_id,

                environment,

                snapshot_time
            )

            DO UPDATE SET

                available_balance =
                    excluded.available_balance,

                account_equity =
                    excluded.account_equity,

                open_positions =
                    excluded.open_positions

        """, (

            context["account_id"],

            context["environment"],

            now,

            unit15_optional_amount(available),

            unit15_optional_amount(equity),

            position_count
        ))

    return True


# ============================================================
# 15.13 CURRENT POSITION SNAPSHOT
#
# ACTUAL EXCHANGE POSITION SIZE
# NEVER CUMULATIVE OPEN SIZE
# ============================================================

def unit15_store_position_snapshot(
    context,
    positions
):

    grouped = {}

    for position in positions:

        symbol = str(

            position["symbol"]

        ).upper()

        direction = str(

            position.get("positionSide")

            or position.get("side")

            or ""

        ).upper()

        if direction not in (

            "LONG",

            "SHORT"
        ):

            continue

        quantity = abs(

            unit15_decimal(

                position.get("current_size")

                or position.get("size")

                or "0"
            )
        )

        if quantity <= 0:

            continue

        key = (symbol, direction)

        entry = (

            position.get("entryPrice")

            or position.get("averageOpenPrice")

            or position.get("avgPrice")
        )

        mark = position.get(

            "markPrice"
        )

        pnl = position.get(

            "unrealizedPnl"
        )

        if pnl is None:

            pnl = position.get(

                "unrealizePnl"
            )

        liquidation = (

            position.get("liquidationPrice")

            or position.get("liqPrice")
        )

        if key not in grouped:

            grouped[key] = {

                "quantity":
                    UNIT15_ZERO,

                "entry_value":
                    UNIT15_ZERO,

                "entry_quantity":
                    UNIT15_ZERO,

                "mark_price":
                    mark,

                "unrealized_pnl":
                    UNIT15_ZERO,

                "pnl_complete":
                    True,

                "liquidation_price":
                    liquidation,
            }

        item = grouped[key]

        item["quantity"] += quantity

        if entry is not None:

            item["entry_value"] += (

                quantity

                * unit15_decimal(entry)
            )

            item["entry_quantity"] += quantity

        if pnl is None:

            item["pnl_complete"] = False

        else:

            item["unrealized_pnl"] += (

                unit15_decimal(pnl)
            )

        if mark is not None:

            item["mark_price"] = mark

        if liquidation is not None:

            current = item[
                "liquidation_price"
            ]

            candidate = unit15_decimal(

                liquidation
            )

            if candidate > 0:

                if current is None:

                    item["liquidation_price"] = (

                        candidate
                    )

                else:

                    current = unit15_decimal(

                        current
                    )

                    if current <= 0:

                        item["liquidation_price"] = (

                            candidate
                        )

                    elif direction == "LONG":

                        item["liquidation_price"] = max(

                            current,

                            candidate
                        )

                    else:

                        item["liquidation_price"] = min(

                            current,

                            candidate
                        )

    now = unit15_now()

    with UNIT15_LOCK:

        with unit15_db() as db:

            db.execute(
                "BEGIN IMMEDIATE"
            )

            db.execute("""

                DELETE FROM position_snapshots

                WHERE account_id = ?

                AND environment = ?

            """, (

                context["account_id"],

                context["environment"]
            ))

            for key, item in grouped.items():

                symbol, direction = key

                entry = None

                if (

                    item["entry_quantity"]

                    == item["quantity"]

                    and item["quantity"] > 0
                ):

                    entry = (

                        item["entry_value"]

                        / item["quantity"]
                    )

                pnl = None

                if item["pnl_complete"]:

                    pnl = item[
                        "unrealized_pnl"
                    ]

                db.execute("""

                    INSERT INTO position_snapshots (

                        account_id,

                        environment,

                        order_symbol,

                        direction,

                        quantity,

                        entry_price,

                        mark_price,

                        unrealized_pnl,

                        liquidation_price,

                        updated_at
                    )

                    VALUES (

                        ?, ?, ?, ?, ?,

                        ?, ?, ?, ?, ?
                    )

                """, (

                    context["account_id"],

                    context["environment"],

                    symbol,

                    direction,

                    unit15_amount(
                        item["quantity"]
                    ),

                    unit15_optional_amount(entry),

                    unit15_optional_amount(
                        item["mark_price"]
                    ),

                    unit15_optional_amount(pnl),

                    unit15_optional_amount(
                        item["liquidation_price"]
                    ),

                    now
                ))

    return len(grouped)


# ============================================================
# 15.14 INDEPENDENT ACCOUNT COLLECTION
#
# READ ONLY
# BALANCE AND POSITION READS ARE INDEPENDENT
# ============================================================

def unit15_collect_account(context):

    result = {

        "balance":
            None,

        "positions":
            None,

        "errors":
            [],
    }

    try:

        result["balance"] = (

            unit_8_account_balance(

                context
            )
        )

    except Exception as exc:

        result["errors"].append({

            "source":
                "BALANCE",

            "error":
                str(exc),
        })

    try:

        snapshot = unit_8_account_positions(

            context
        )

        if snapshot.get(

            "positions_verified"

        ) is not True:

            raise RuntimeError(

                "POSITION SNAPSHOT UNAVAILABLE"
            )

        result["positions"] = snapshot.get(

            "open_positions",

            []
        )

        unit15_store_position_snapshot(

            context,

            result["positions"]
        )

    except Exception as exc:

        result["errors"].append({

            "source":
                "POSITIONS",

            "error":
                str(exc),
        })

    if result["balance"] is not None:

        unit15_store_equity_snapshot(

            context,

            result["balance"],

            result["positions"]
        )

    return result


# ============================================================
# 15.15 REPORTING TRANSACTION DISCOVERY
# ============================================================

def unit15_transactions(
    context,
    start_time=None,
    end_time=None
):

    query = """

        SELECT *

        FROM transactions

        WHERE account_id = ?

        AND environment = ?
    """

    parameters = [

        context["account_id"],

        context["environment"],
    ]

    if start_time is not None:

        query += """

            AND updated_at >= ?
        """

        parameters.append(

            int(start_time)
        )

    if end_time is not None:

        query += """

            AND updated_at < ?
        """

        parameters.append(

            int(end_time)
        )

    query += """

        ORDER BY created_at, transaction_id
    """

    with unit15_db() as db:

        rows = db.execute(

            query,

            parameters

        ).fetchall()

    return [

        dict(row)

        for row in rows
    ]


# ============================================================
# 15.16 LATEST ACCOUNT EQUITY DISCOVERY
# ============================================================

def unit15_latest_equity(context):

    with unit15_db() as db:

        row = db.execute("""

            SELECT *

            FROM equity_snapshots

            WHERE account_id = ?

            AND environment = ?

            ORDER BY snapshot_time DESC

            LIMIT 1

        """, (

            context["account_id"],

            context["environment"]

        )).fetchone()

    return dict(row) if row else None


# ============================================================
# 15.17 HISTORICAL EQUITY DISCOVERY
#
# SNAPSHOT AT OR BEFORE REQUESTED TIME
# ============================================================

def unit15_equity_at(
    context,
    timestamp
):

    with unit15_db() as db:

        row = db.execute("""

            SELECT *

            FROM equity_snapshots

            WHERE account_id = ?

            AND environment = ?

            AND snapshot_time <= ?

            AND account_equity IS NOT NULL

            ORDER BY snapshot_time DESC

            LIMIT 1

        """, (

            context["account_id"],

            context["environment"],

            int(timestamp)

        )).fetchone()

    return dict(row) if row else None


# ============================================================
# 15.18 CURRENT STORED POSITIONS
# ============================================================

def unit15_current_positions(context):

    with unit15_db() as db:

        rows = db.execute("""

            SELECT *

            FROM position_snapshots

            WHERE account_id = ?

            AND environment = ?

            ORDER BY order_symbol, direction

        """, (

            context["account_id"],

            context["environment"]

        )).fetchall()

    return [

        dict(row)

        for row in rows
    ]


# ============================================================
# 15.19 COMPLETE REPORTING COLLECTION
#
# INDEPENDENT OF BOT_MODE
# INDEPENDENT OF ENTRY QUALIFICATION
# ============================================================

def unit15_collect_reporting_data(
    config,
    context=None
):

    if context is None:

        context = unit_8_account_context(

            config
        )

    result = {

        "version":
            UNIT15_VERSION,

        "account_id":
            context["account_id"],

        "environment":
            context["environment"],

        "transactions":
            None,

        "account":
            None,

        "errors":
            [],

        "exchange_write":
            False,
    }

    with UNIT15_LOCK:

        try:

            transactions = (

                unit15_collect_transactions(

                    context
                )
            )

            result["transactions"] = (

                transactions
            )

            result["errors"].extend(

                transactions["errors"]
            )

        except Exception as exc:

            result["errors"].append({

                "source":
                    "TRANSACTIONS",

                "error":
                    str(exc),
            })

        try:

            account = unit15_collect_account(

                context
            )

            result["account"] = account

            result["errors"].extend(

                account["errors"]
            )

        except Exception as exc:

            result["errors"].append({

                "source":
                    "ACCOUNT",

                "error":
                    str(exc),
            })

    result["status"] = (

        "COLLECTED_WITH_ERRORS"

        if result["errors"]

        else "COLLECTED"
    )

    return result


# ============================================================
# END UNIT 15 PART 1 OF 3
# PART 2 FOLLOWS DIRECTLY
# DO NOT START REPORTING WORKER YET
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE RECONSTRUCTED UNIT 15
# VERSION V8 LEAN INDEPENDENT REPORTING
# PART 2 OF 3
# PROFIT AND LOSS ACCOUNTING
# REPORT GENERATION
# ZERO INDENTATION
# ============================================================


# ============================================================
# 15.20 REPORTING FEE CONFIGURATION
#
# REUSE EXISTING STRATEGY CONFIGURATION
# DEFAULT TAKER FEE = 0.08% PER SIDE
# ============================================================

def unit15_fee_rate(config):

    strategy = config.get("strategy", {})

    fee = unit15_decimal(

        strategy.get(

            "futures_taker_fee_percent",

            "0.08"
        )
    )

    if fee < 0:

        raise ValueError(

            "UNIT 15 INVALID FEE RATE"
        )

    return fee / 100


# ============================================================
# 15.21 REPORTING NUMBER FORMAT
# ============================================================

def unit15_format_number(
    value,
    places=4
):

    if value is None:

        return "N/A"

    return format(

        unit15_decimal(value),

        f",.{places}f"
    )


def unit15_format_signed(
    value,
    places=4
):

    if value is None:

        return "N/A"

    return format(

        unit15_decimal(value),

        f"+,.{places}f"
    )


# ============================================================
# 15.22 REPORTING ACCOUNT ASSET
# ============================================================

def unit15_account_asset(context):

    return context.get(

        "asset",

        "SUSDT"

        if context["environment"] == "DEMO"

        else "USDT"
    )


# ============================================================
# 15.23 INDEPENDENT ECONOMIC POSITION IDENTITY
#
# E0 ORIGINAL DIRECTION
# OPPOSITE HEDGE DIRECTION
# B1 - B5 INDEPENDENT VIRTUAL POSITIONS
#
# RECOVERY OPENINGS RETURN TO ORIGINAL E0
# ============================================================

def unit15_position_key(transaction):

    source = transaction["source"]

    stage = transaction["stage"]

    lot_id = transaction.get("lot_id")

    if source == "UNIT14_HEDGE":

        if stage.endswith("_HO"):

            identity = (

                "HEDGE:"

                + transaction["cycle_id"]
            )

        elif stage.endswith("_RC"):

            identity = (

                "HEDGE:"

                + transaction["cycle_id"]
            )

        else:

            identity = lot_id

    else:

        identity = lot_id

    if not identity:

        raise RuntimeError(

            "UNIT 15 ECONOMIC POSITION ID MISSING"
        )

    return (

        transaction["account_id"],

        transaction["environment"],

        transaction["order_symbol"],

        transaction["direction"],

        identity
    )


# ============================================================
# 15.24 INDEPENDENT ECONOMIC POSITION STATE
# ============================================================

def unit15_new_position_state(transaction):

    return {

        "position_key":

            unit15_position_key(transaction),

        "lot_id":

            transaction.get("lot_id"),

        "cycle_id":

            transaction.get("cycle_id"),

        "entry_type":

            transaction.get("entry_type"),

        "symbol":

            transaction["order_symbol"],

        "direction":

            transaction["direction"],

        "opened_quantity":

            UNIT15_ZERO,

        "closed_quantity":

            UNIT15_ZERO,

        "remaining_quantity":

            UNIT15_ZERO,

        "remaining_cost":

            UNIT15_ZERO,

        "remaining_entry_fees":

            UNIT15_ZERO,

        "gross_realized_pnl":

            UNIT15_ZERO,

        "realized_entry_fees":

            UNIT15_ZERO,

        "realized_exit_fees":

            UNIT15_ZERO,

        "net_realized_pnl":

            UNIT15_ZERO,

        "total_opening_fees":

            UNIT15_ZERO,

        "total_closing_fees":

            UNIT15_ZERO,

        "first_open_time":

            None,

        "last_close_time":

            None,

        "opening_orders":

            0,

        "closing_orders":

            0,

        "accounting_complete":

            True,
    }


# ============================================================
# 15.25 CONFIRMED TRANSACTION NOTIONAL
#
# QUANTITY x PRICE x CONTRACT MULTIPLIER
# LEVERAGE DOES NOT MULTIPLY REALIZED PNL
# ============================================================

def unit15_transaction_notional(transaction):

    quantity = unit15_decimal(

        transaction["quantity"]
    )

    price = transaction.get(

        "average_price"
    )

    multiplier = transaction.get(

        "contract_multiplier"
    )

    if price is None:

        raise RuntimeError(

            "UNIT 15 CONFIRMED FILL PRICE MISSING"
        )

    if multiplier is None:

        raise RuntimeError(

            "UNIT 15 CONTRACT MULTIPLIER MISSING"
        )

    price = unit15_decimal(price)

    multiplier = unit15_decimal(multiplier)

    if (

        quantity <= 0

        or price <= 0

        or multiplier <= 0
    ):

        raise RuntimeError(

            "UNIT 15 INVALID TRANSACTION VALUES"
        )

    return quantity * price * multiplier


# ============================================================
# 15.26 ESTIMATED TRANSACTION FEE
# ============================================================

def unit15_transaction_fee(
    transaction,
    fee_rate
):

    notional = unit15_transaction_notional(

        transaction
    )

    return notional * fee_rate


# ============================================================
# 15.27 CONFIRMED OPENING ACCOUNTING
#
# E0 / HO / RO / B1 - B5
#
# RECOVERY OPENINGS ESTABLISH NEW
# ECONOMIC COST BASIS
# ============================================================

def unit15_apply_open(
    state,
    transaction,
    fee_rate
):

    quantity = unit15_decimal(

        transaction["quantity"]
    )

    notional = unit15_transaction_notional(

        transaction
    )

    fee = notional * fee_rate

    state["opened_quantity"] += quantity

    state["remaining_quantity"] += quantity

    state["remaining_cost"] += notional

    state["remaining_entry_fees"] += fee

    state["total_opening_fees"] += fee

    state["opening_orders"] += 1

    timestamp = int(

        transaction["updated_at"]
    )

    if state["first_open_time"] is None:

        state["first_open_time"] = timestamp

    else:

        state["first_open_time"] = min(

            state["first_open_time"],

            timestamp
        )

    return {

        "transaction_id":

            transaction["transaction_id"],

        "position_key":

            state["position_key"],

        "lot_id":

            transaction.get("lot_id"),

        "cycle_id":

            transaction.get("cycle_id"),

        "entry_type":

            transaction.get("entry_type"),

        "symbol":

            transaction["order_symbol"],

        "direction":

            transaction["direction"],

        "stage":

            transaction["stage"],

        "action":

            "OPEN",

        "quantity":

            quantity,

        "price":

            unit15_decimal(

                transaction["average_price"]
            ),

        "notional":

            notional,

        "gross_pnl":

            UNIT15_ZERO,

        "allocated_entry_fee":

            UNIT15_ZERO,

        "exit_fee":

            UNIT15_ZERO,

        "execution_fee":

            fee,

        "net_realized_pnl":

            UNIT15_ZERO,

        "timestamp":

            timestamp,
    }


# ============================================================
# 15.28 CONFIRMED CLOSING ACCOUNTING
#
# WEIGHTED AVERAGE ECONOMIC COST BASIS
#
# LONG  = EXIT VALUE - ENTRY COST
# SHORT = ENTRY COST - EXIT VALUE
#
# ALLOCATE OPENING FEES PROPORTIONATELY
# ============================================================

def unit15_apply_close(
    state,
    transaction,
    fee_rate
):

    quantity = unit15_decimal(

        transaction["quantity"]
    )

    remaining = state[

        "remaining_quantity"
    ]

    if remaining <= 0:

        raise RuntimeError(

            "UNIT 15 CLOSE WITHOUT OPENING HISTORY"
        )

    if quantity > remaining:

        raise RuntimeError(

            "UNIT 15 CLOSE EXCEEDS "

            "ATTRIBUTED OPEN QUANTITY"
        )

    exit_notional = (

        unit15_transaction_notional(

            transaction
        )
    )

    fraction = quantity / remaining

    if quantity == remaining:

        allocated_cost = state[

            "remaining_cost"
        ]

        allocated_entry_fee = state[

            "remaining_entry_fees"
        ]

    else:

        allocated_cost = (

            state["remaining_cost"]

            * fraction
        )

        allocated_entry_fee = (

            state["remaining_entry_fees"]

            * fraction
        )

    exit_fee = exit_notional * fee_rate

    if state["direction"] == "LONG":

        gross = (

            exit_notional

            - allocated_cost
        )

    elif state["direction"] == "SHORT":

        gross = (

            allocated_cost

            - exit_notional
        )

    else:

        raise RuntimeError(

            "UNIT 15 INVALID PNL DIRECTION"
        )

    net = (

        gross

        - allocated_entry_fee

        - exit_fee
    )

    state["closed_quantity"] += quantity

    state["remaining_quantity"] -= quantity

    state["remaining_cost"] -= allocated_cost

    state["remaining_entry_fees"] -= (

        allocated_entry_fee
    )

    state["gross_realized_pnl"] += gross

    state["realized_entry_fees"] += (

        allocated_entry_fee
    )

    state["realized_exit_fees"] += exit_fee

    state["net_realized_pnl"] += net

    state["total_closing_fees"] += exit_fee

    state["closing_orders"] += 1

    timestamp = int(

        transaction["updated_at"]
    )

    state["last_close_time"] = timestamp

    if state["remaining_quantity"] == 0:

        state["remaining_cost"] = UNIT15_ZERO

        state["remaining_entry_fees"] = (

            UNIT15_ZERO
        )

    return {

        "transaction_id":

            transaction["transaction_id"],

        "position_key":

            state["position_key"],

        "lot_id":

            transaction.get("lot_id"),

        "cycle_id":

            transaction.get("cycle_id"),

        "entry_type":

            transaction.get("entry_type"),

        "symbol":

            transaction["order_symbol"],

        "direction":

            transaction["direction"],

        "stage":

            transaction["stage"],

        "action":

            "CLOSE",

        "quantity":

            quantity,

        "price":

            unit15_decimal(

                transaction["average_price"]
            ),

        "notional":

            exit_notional,

        "allocated_entry_cost":

            allocated_cost,

        "gross_pnl":

            gross,

        "allocated_entry_fee":

            allocated_entry_fee,

        "exit_fee":

            exit_fee,

        "execution_fee":

            exit_fee,

        "net_realized_pnl":

            net,

        "timestamp":

            timestamp,
    }


# ============================================================
# 15.29 COMPLETE ECONOMIC TRANSACTION REPLAY
#
# REPLAY ALL AVAILABLE HISTORY BEFORE
# CALCULATING A REPORT WINDOW
#
# DO NOT RESET COST BASIS AT 1H / 8H / 24H
# ============================================================

def unit15_replay_transactions(
    config,
    context,
    end_time=None
):

    fee_rate = unit15_fee_rate(config)

    transactions = unit15_transactions(

        context,

        end_time=end_time
    )

    transactions.sort(

        key=lambda item: (

            int(item["updated_at"]),

            int(item["created_at"]),

            0 if item["action"] == "OPEN" else 1,

            item["transaction_id"]
        )
    )

    positions = {}

    events = []

    errors = []

    for transaction in transactions:

        key = None

        try:

            key = unit15_position_key(

                transaction
            )

            if key not in positions:

                positions[key] = (

                    unit15_new_position_state(

                        transaction
                    )
                )

            state = positions[key]

            if not state["accounting_complete"]:

                raise RuntimeError(

                    "EARLIER POSITION ACCOUNTING "

                    "IS INCOMPLETE"
                )

            if transaction["action"] == "OPEN":

                event = unit15_apply_open(

                    state,

                    transaction,

                    fee_rate
                )

            elif transaction["action"] == "CLOSE":

                event = unit15_apply_close(

                    state,

                    transaction,

                    fee_rate
                )

            else:

                raise RuntimeError(

                    "UNKNOWN TRANSACTION ACTION"
                )

            events.append(event)

        except Exception as exc:

            if key is not None:

                if key in positions:

                    positions[key][

                        "accounting_complete"

                    ] = False

            errors.append({

                "transaction_id":

                    transaction["transaction_id"],

                "lot_id":

                    transaction.get("lot_id"),

                "symbol":

                    transaction["order_symbol"],

                "stage":

                    transaction["stage"],

                "timestamp":

                    transaction["updated_at"],

                "error":

                    str(exc),
            })

    return {

        "positions":

            positions,

        "events":

            events,

        "errors":

            errors,

        "fee_rate":

            fee_rate,

        "transaction_count":

            len(transactions),

        "accounting_complete":

            not bool(errors),

        "pnl_source":

            "INTERNAL_CONFIRMED_ORDER_ESTIMATE",

        "fee_source":

            "CONFIGURED_TAKER_FEE_ESTIMATE",
    }


# ============================================================
# 15.30 REPORT WINDOW EVENT SELECTION
# ============================================================

def unit15_window_events(
    events,
    start_time,
    end_time
):

    return [

        event

        for event in events

        if start_time <= event["timestamp"] < end_time
    ]


# ============================================================
# 15.31 INDEPENDENT STAGE STATISTICS
# ============================================================

def unit15_stage_statistics(events):

    stages = {}

    for event in events:

        stage = event["stage"]

        if stage not in stages:

            stages[stage] = {

                "orders":

                    0,

                "opening_orders":

                    0,

                "closing_orders":

                    0,

                "opened_quantity":

                    UNIT15_ZERO,

                "closed_quantity":

                    UNIT15_ZERO,

                "gross_pnl":

                    UNIT15_ZERO,

                "execution_fees":

                    UNIT15_ZERO,

                "net_realized_pnl":

                    UNIT15_ZERO,
            }

        item = stages[stage]

        item["orders"] += 1

        item["execution_fees"] += (

            event["execution_fee"]
        )

        if event["action"] == "OPEN":

            item["opening_orders"] += 1

            item["opened_quantity"] += (

                event["quantity"]
            )

        else:

            item["closing_orders"] += 1

            item["closed_quantity"] += (

                event["quantity"]
            )

            item["gross_pnl"] += (

                event["gross_pnl"]
            )

            item["net_realized_pnl"] += (

                event["net_realized_pnl"]
            )

    return stages


# ============================================================
# 15.32 ECONOMIC PROFIT CATEGORY
#
# E0 TP
# HEDGE / RECOVERY
# INDEPENDENT BACKUP TP
# ============================================================

def unit15_profit_category(event):

    stage = event["stage"]

    entry_type = event.get("entry_type")

    if stage.endswith((

        "_HC",

        "_RC"
    )):

        return "HEDGE_RECOVERY"

    if entry_type in (

        "B1",

        "B2",

        "B3",

        "B4",

        "B5"
    ):

        return entry_type

    return "E0"


# ============================================================
# 15.33 INDEPENDENT PROFIT BREAKDOWN
# ============================================================

def unit15_profit_breakdown(events):

    categories = {

        name: {

            "gross_pnl":

                UNIT15_ZERO,

            "allocated_entry_fees":

                UNIT15_ZERO,

            "exit_fees":

                UNIT15_ZERO,

            "net_realized_pnl":

                UNIT15_ZERO,

            "closing_orders":

                0,
        }

        for name in (

            "E0",

            "HEDGE_RECOVERY",

            "B1",

            "B2",

            "B3",

            "B4",

            "B5"
        )
    }

    for event in events:

        if event["action"] != "CLOSE":

            continue

        category = unit15_profit_category(

            event
        )

        item = categories[category]

        item["gross_pnl"] += (

            event["gross_pnl"]
        )

        item["allocated_entry_fees"] += (

            event["allocated_entry_fee"]
        )

        item["exit_fees"] += (

            event["exit_fee"]
        )

        item["net_realized_pnl"] += (

            event["net_realized_pnl"]
        )

        item["closing_orders"] += 1

    return categories


# ============================================================
# 15.34 PERSISTENT FAMILY IDENTITY
#
# E0 + HEDGE + RECOVERY + B1 - B5
# COUNT AS ONE COMPLETE TRADING FAMILY
#
# TP1 AND TP2 ARE NOT SEPARATE CYCLES
# ============================================================

def unit15_family_mapping(context):

    mapping = {}

    cycles = unit_14_account_cycles(

        context
    )

    for cycle in cycles:

        parent = cycle["lot_id"]

        mapping[parent] = parent

        mapping[

            "HEDGE:" + cycle["cycle_id"]

        ] = parent

        orders = unit_14_backup_orders(

            cycle["cycle_id"]
        )

        for order in orders:

            backup_id = (

                order.get("registered_lot_id")

                or order["client_id"]
            )

            mapping[backup_id] = parent

    return mapping


# ============================================================
# 15.35 HEDGE AND BACKUP FAMILY STATUS
#
# DO NOT COUNT A FULLY HEDGED E0
# AS A COMPLETED TRADING CYCLE
# ============================================================

def unit15_family_pending(context):

    pending_families = set()

    cycles = unit_14_account_cycles(

        context
    )

    for cycle in cycles:

        accounting = unit_14_cycle_accounting(

            cycle["cycle_id"]
        )

        if (

            accounting["pending_orders"]

            or accounting["opposite_remaining"] > 0

            or accounting["hedge_closed"]

                > accounting["recovery_opened"]

            or (

                accounting["hedge_target"] > 0

                and not cycle["recovery_completed"]
            )
        ):

            pending_families.add(

                cycle["lot_id"]
            )

        orders = unit_14_backup_orders(

            cycle["cycle_id"]
        )

        if any(

            order["status"] in UNIT14_PENDING

            for order in orders
        ):

            pending_families.add(

                cycle["lot_id"]
            )

    return pending_families


# ============================================================
# 15.36 UNIT 13 PENDING TP FAMILY DISCOVERY
# ============================================================

def unit15_pending_tp_families(
    context,
    mapping
):

    pending = set()

    with unit_13_db() as db:

        rows = db.execute("""

            SELECT DISTINCT lot_id

            FROM close_orders

            WHERE account_id = ?

            AND environment = ?

            AND status IN (

                'SUBMITTING',

                'ACK_UNKNOWN',

                'ACKNOWLEDGED',

                'PARTIALLY_FILLED'
            )

        """, (

            context["account_id"],

            context["environment"]

        )).fetchall()

    for row in rows:

        lot_id = row["lot_id"]

        pending.add(

            mapping.get(

                lot_id,

                lot_id
            )
        )

    return pending


# ============================================================
# 15.37 COMPLETE TRADING FAMILY ACCOUNTING
#
# WIN / LOSS BASED ON TOTAL FAMILY PNL
# INCLUDING HEDGE AND RECOVERY LOSSES
# ============================================================

def unit15_trading_families(
    replay,
    context
):

    mapping = unit15_family_mapping(

        context
    )

    pending = unit15_family_pending(

        context
    )

    pending.update(

        unit15_pending_tp_families(

            context,

            mapping
        )
    )

    families = {}

    for key, state in replay["positions"].items():

        identity = key[-1]

        family_id = mapping.get(

            identity,

            identity
        )

        if family_id not in families:

            families[family_id] = {

                "family_id":

                    family_id,

                "symbol":

                    state["symbol"],

                "positions":

                    0,

                "opening_orders":

                    0,

                "closing_orders":

                    0,

                "active_positions":

                    0,

                "gross_realized_pnl":

                    UNIT15_ZERO,

                "realized_entry_fees":

                    UNIT15_ZERO,

                "realized_exit_fees":

                    UNIT15_ZERO,

                "net_realized_pnl":

                    UNIT15_ZERO,

                "first_open_time":

                    None,

                "last_close_time":

                    None,

                "accounting_complete":

                    True,

                "pending":

                    family_id in pending,

                "completed":

                    False,
            }

        family = families[family_id]

        family["positions"] += 1

        family["opening_orders"] += (

            state["opening_orders"]
        )

        family["closing_orders"] += (

            state["closing_orders"]
        )

        if state["remaining_quantity"] > 0:

            family["active_positions"] += 1

        family["gross_realized_pnl"] += (

            state["gross_realized_pnl"]
        )

        family["realized_entry_fees"] += (

            state["realized_entry_fees"]
        )

        family["realized_exit_fees"] += (

            state["realized_exit_fees"]
        )

        family["net_realized_pnl"] += (

            state["net_realized_pnl"]
        )

        if not state["accounting_complete"]:

            family["accounting_complete"] = False

        opened = state["first_open_time"]

        closed = state["last_close_time"]

        if opened is not None:

            previous = family["first_open_time"]

            family["first_open_time"] = (

                opened

                if previous is None

                else min(previous, opened)
            )

        if closed is not None:

            previous = family["last_close_time"]

            family["last_close_time"] = (

                closed

                if previous is None

                else max(previous, closed)
            )

    for family in families.values():

        family["completed"] = (

            family["accounting_complete"]

            and not family["pending"]

            and family["opening_orders"] > 0

            and family["closing_orders"] > 0

            and family["active_positions"] == 0

            and family["last_close_time"] is not None
        )

    return families


# ============================================================
# 15.38 COMPLETED CYCLE STATISTICS
#
# FAMILY COMPLETION TIME DETERMINES
# WHICH REPORT WINDOW COUNTS THE CYCLE
# ============================================================

def unit15_cycle_statistics(
    families,
    start_time,
    end_time
):

    completed = []

    wins = 0

    losses = 0

    breakeven = 0

    gross_winning = UNIT15_ZERO

    gross_losing = UNIT15_ZERO

    completed_pnl = UNIT15_ZERO

    for family in families.values():

        if not family["completed"]:

            continue

        timestamp = family["last_close_time"]

        if not (

            start_time <= timestamp < end_time
        ):

            continue

        completed.append(family)

        pnl = family["net_realized_pnl"]

        completed_pnl += pnl

        if pnl > 0:

            wins += 1

            gross_winning += pnl

        elif pnl < 0:

            losses += 1

            gross_losing += abs(pnl)

        else:

            breakeven += 1

    count = len(completed)

    win_rate = None

    if count > 0:

        win_rate = (

            Decimal(wins)

            / Decimal(count)

            * 100
        )

    profit_factor = None

    if gross_losing > 0:

        profit_factor = (

            gross_winning

            / gross_losing
        )

    return {

        "completed_cycles":

            count,

        "wins":

            wins,

        "losses":

            losses,

        "breakeven":

            breakeven,

        "win_rate":

            win_rate,

        "winning_cycle_profit":

            gross_winning,

        "losing_cycle_loss":

            gross_losing,

        "profit_factor":

            profit_factor,

        "completed_cycle_pnl":

            completed_pnl,

        "average_cycle_pnl":

            completed_pnl / Decimal(count)

            if count > 0

            else None,

        "completed_families":

            completed,
    }


# ============================================================
# 15.39 REPORT WINDOW REALIZED PNL
#
# PERIOD PNL IS SEPARATE FROM
# LIFETIME PNL OF COMPLETED CYCLES
# ============================================================

def unit15_window_profit(events):

    gross = UNIT15_ZERO

    allocated_entry_fees = UNIT15_ZERO

    exit_fees = UNIT15_ZERO

    execution_fees = UNIT15_ZERO

    net = UNIT15_ZERO

    openings = 0

    closings = 0

    for event in events:

        execution_fees += (

            event["execution_fee"]
        )

        if event["action"] == "OPEN":

            openings += 1

            continue

        closings += 1

        gross += event["gross_pnl"]

        allocated_entry_fees += (

            event["allocated_entry_fee"]
        )

        exit_fees += event["exit_fee"]

        net += event["net_realized_pnl"]

    return {

        "gross_realized_pnl":

            gross,

        "allocated_entry_fees":

            allocated_entry_fees,

        "exit_fees":

            exit_fees,

        "realized_fees":

            allocated_entry_fees + exit_fees,

        "execution_fees_in_window":

            execution_fees,

        "net_realized_pnl":

            net,

        "opening_orders":

            openings,

        "closing_orders":

            closings,

        "confirmed_orders":

            openings + closings,
    }


# ============================================================
# 15.40 ACCOUNT EQUITY CHANGE
#
# EQUITY CHANGE IS NOT REALIZED PNL
# ============================================================

def unit15_equity_change(
    context,
    start_time,
    end_time
):

    start = unit15_equity_at(

        context,

        start_time
    )

    end = unit15_equity_at(

        context,

        end_time
    )

    result = {

        "starting_equity":

            None,

        "ending_equity":

            None,

        "equity_change":

            None,

        "equity_change_percent":

            None,

        "starting_snapshot_time":

            None,

        "ending_snapshot_time":

            None,

        "status":

            "INSUFFICIENT_HISTORY",
    }

    if start is not None:

        result["starting_equity"] = (

            unit15_decimal(

                start["account_equity"]
            )
        )

        result["starting_snapshot_time"] = (

            start["snapshot_time"]
        )

    if end is not None:

        result["ending_equity"] = (

            unit15_decimal(

                end["account_equity"]
            )
        )

        result["ending_snapshot_time"] = (

            end["snapshot_time"]
        )

    if start is None or end is None:

        return result

    if (

        start["snapshot_time"]

        == end["snapshot_time"]
    ):

        return result

    change = (

        result["ending_equity"]

        - result["starting_equity"]
    )

    result["equity_change"] = change

    if result["starting_equity"] > 0:

        result["equity_change_percent"] = (

            change

            / result["starting_equity"]

            * 100
        )

    result["status"] = "CALCULATED"

    return result


# ============================================================
# 15.41 CURRENT ACCOUNT SUMMARY
#
# ACTUAL EXCHANGE UNREALIZED PNL
# NO SYNTHETIC ZERO FOR MISSING VALUES
# ============================================================

def unit15_account_summary(context):

    equity = unit15_latest_equity(

        context
    )

    positions = unit15_current_positions(

        context
    )

    unrealized = UNIT15_ZERO

    complete = True

    for position in positions:

        pnl = position.get(

            "unrealized_pnl"
        )

        if pnl is None:

            complete = False

        else:

            unrealized += unit15_decimal(pnl)

    if equity is None:

        complete = False

    elif equity.get("open_positions") is None:

        complete = False

    elif (

        equity["open_positions"] > 0

        and not positions
    ):

        complete = False

    return {

        "available_balance":

            equity.get("available_balance")

            if equity else None,

        "account_equity":

            equity.get("account_equity")

            if equity else None,

        "snapshot_time":

            equity.get("snapshot_time")

            if equity else None,

        "open_positions":

            positions,

        "open_position_count":

            len(positions)

            if equity is not None

            and equity.get("open_positions") is not None

            else None,

        "unrealized_pnl":

            unrealized

            if complete

            else None,
    }


# ============================================================
# 15.42 INDEPENDENT BACKUP PERFORMANCE
# ============================================================

def unit15_backup_statistics(
    events,
    replay
):

    result = {}

    for stage in (

        "B1",

        "B2",

        "B3",

        "B4",

        "B5"
    ):

        stage_events = [

            event

            for event in events

            if event.get("entry_type") == stage
        ]

        opened = [

            event

            for event in stage_events

            if event["action"] == "OPEN"
        ]

        closed = [

            event

            for event in stage_events

            if event["action"] == "CLOSE"
        ]

        active = [

            state

            for state in replay["positions"].values()

            if state.get("entry_type") == stage

            and state["remaining_quantity"] > 0
        ]

        result[stage] = {

            "opening_orders":

                len(opened),

            "closing_orders":

                len(closed),

            "active_lots":

                len(active),

            "net_realized_pnl":

                sum(

                    (

                        event["net_realized_pnl"]

                        for event in closed
                    ),

                    UNIT15_ZERO
                ),
        }

    return result


# ============================================================
# 15.43 COMPLETE PERIOD REPORT DATA
# ============================================================

def unit15_build_period_report(
    config,
    context,
    hours,
    end_time=None
):

    window = unit15_report_window(

        hours,

        end_time
    )

    replay = unit15_replay_transactions(

        config,

        context,

        window["end_time"]
    )

    events = unit15_window_events(

        replay["events"],

        window["start_time"],

        window["end_time"]
    )

    families = unit15_trading_families(

        replay,

        context
    )

    cycles = unit15_cycle_statistics(

        families,

        window["start_time"],

        window["end_time"]
    )

    profit = unit15_window_profit(

        events
    )

    equity = unit15_equity_change(

        context,

        window["start_time"],

        window["end_time"]
    )

    return {

        "version":

            UNIT15_VERSION,

        "report_type":

            "PERIOD",

        "account_id":

            context["account_id"],

        "environment":

            context["environment"],

        "asset":

            unit15_account_asset(context),

        "window":

            window,

        "profit":

            profit,

        "cycles":

            cycles,

        "stages":

            unit15_stage_statistics(events),

        "profit_breakdown":

            unit15_profit_breakdown(events),

        "backups":

            unit15_backup_statistics(

                events,

                replay
            ),

        "equity":

            equity,

        "account":

            unit15_account_summary(context),

        "active_families":

            sum(

                1

                for family in families.values()

                if not family["completed"]
            ),

        "fee_rate_percent":

            replay["fee_rate"] * 100,

        "accounting_complete":

            replay["accounting_complete"],

        "accounting_errors":

            replay["errors"],

        "pnl_source":

            replay["pnl_source"],

        "fee_source":

            replay["fee_source"],

        "funding_fees_included":

            False,

        "external_trades_included":

            False,

        "exact_fill_timestamps":

            False,
    }


# ============================================================
# 15.44 CURRENT STATUS REPORT DATA
#
# /report
# ============================================================

def unit15_build_current_report(
    config,
    context
):

    replay = unit15_replay_transactions(

        config,

        context
    )

    families = unit15_trading_families(

        replay,

        context
    )

    active = [

        family

        for family in families.values()

        if not family["completed"]
    ]

    return {

        "version":

            UNIT15_VERSION,

        "report_type":

            "CURRENT",

        "environment":

            context["environment"],

        "asset":

            unit15_account_asset(context),

        "generated_at":

            unit15_now(),

        "account":

            unit15_account_summary(context),

        "active_families":

            len(active),

        "active_family_details":

            active,

        "pending_hedge_orders":

            len(

                unit_14_pending_orders(

                    context
                )
            ),

        "accounting_complete":

            replay["accounting_complete"],

        "accounting_errors":

            replay["errors"],
    }


# ============================================================
# 15.45 REPORT HEADER
# ============================================================

def unit15_report_header(
    environment,
    description
):

    return [

        "WEEX " + environment + " REPORT",

        description,

        "--------------------------------",

    ]


# ============================================================
# 15.46 ACCOUNT SUMMARY FORMAT
# ============================================================

def unit15_format_account(
    account,
    asset
):

    lines = [

        "ACCOUNT STATUS",

        "Available: "

        + unit15_format_number(

            account["available_balance"]
        )

        + " " + asset,

        "Equity: "

        + unit15_format_number(

            account["account_equity"]
        )

        + " " + asset,

        "Unrealized P&L: "

        + unit15_format_signed(

            account["unrealized_pnl"]
        )

        + " " + asset,

        "Open positions: "

        + str(

            account["open_position_count"]

            if account["open_position_count"] is not None

            else "N/A"
        ),
    ]

    timestamp = account.get(

        "snapshot_time"
    )

    if timestamp is not None:

        lines.append(

            "Account snapshot: "

            + unit15_time_text(timestamp)
        )

        age = max(

            0,

            unit15_now() - timestamp
        )

        if age > 120:

            lines.append(

                "WARNING: Account snapshot "

                "is more than 120 seconds old."
            )

    return lines


# ============================================================
# 15.47 CURRENT POSITION FORMAT
# ============================================================

def unit15_format_positions(
    positions,
    asset
):

    lines = []

    for position in positions:

        lines.extend([

            "",

            position["order_symbol"]

            + " "

            + position["direction"],

            "Size: "

            + unit15_format_number(

                position["quantity"]
            ),

            "Entry: "

            + unit15_format_number(

                position["entry_price"],

                8
            ),

            "Mark: "

            + unit15_format_number(

                position["mark_price"],

                8
            ),

            "Liquidation: "

            + unit15_format_number(

                position["liquidation_price"],

                8
            ),

            "Unrealized: "

            + unit15_format_signed(

                position["unrealized_pnl"]
            )

            + " " + asset,

            "Position snapshot: "

            + unit15_time_text(

                position["updated_at"]
            ),
        ])

    return lines


# ============================================================
# 15.48 CURRENT STATUS MESSAGE
# ============================================================

def unit15_format_current_report(report):

    lines = unit15_report_header(

        report["environment"],

        "CURRENT TRADING STATUS"
    )

    lines.append(

        unit15_time_text(

            report["generated_at"]
        )
    )

    lines.append("")

    lines.extend(

        unit15_format_account(

            report["account"],

            report["asset"]
        )
    )

    lines.extend([

        "",

        "Active trading families: "

        + str(report["active_families"]),

        "Pending Unit 14 orders: "

        + str(report["pending_hedge_orders"]),
    ])

    lines.extend(

        unit15_format_positions(

            report["account"]["open_positions"],

            report["asset"]
        )
    )

    if not report["accounting_complete"]:

        lines.extend([

            "",

            "WARNING: Internal transaction "

            "accounting is incomplete.",

            "Accounting errors: "

            + str(

                len(report["accounting_errors"])
            ),
        ])

    return "\n".join(lines)


# ============================================================
# 15.49 PERIOD PROFIT MESSAGE
# ============================================================

def unit15_format_period_profit(report):

    profit = report["profit"]

    asset = report["asset"]

    return [

        "PERIOD TRADING P&L (ESTIMATED)",

        "Gross realized: "

        + unit15_format_signed(

            profit["gross_realized_pnl"]
        )

        + " " + asset,

        "Allocated entry fees: "

        + unit15_format_number(

            profit["allocated_entry_fees"]
        ),

        "Closing fees: "

        + unit15_format_number(

            profit["exit_fees"]
        ),

        "Net realized: "

        + unit15_format_signed(

            profit["net_realized_pnl"]
        )

        + " " + asset,

        "Execution fees in period: "

        + unit15_format_number(

            profit["execution_fees_in_window"]
        ),

        "Confirmed opening orders: "

        + str(profit["opening_orders"]),

        "Confirmed closing orders: "

        + str(profit["closing_orders"]),
    ]


# ============================================================
# 15.50 COMPLETED CYCLE MESSAGE
# ============================================================

def unit15_format_cycle_statistics(report):

    cycles = report["cycles"]

    asset = report["asset"]

    win_rate = cycles["win_rate"]

    factor = cycles["profit_factor"]

    if (

        factor is None

        and cycles["winning_cycle_profit"] > 0

        and cycles["losing_cycle_loss"] == 0
    ):

        factor_text = "No losing cycles"

    else:

        factor_text = unit15_format_number(

            factor,

            2
        )

    return [

        "COMPLETED TRADING CYCLES",

        "Cycles: "

        + str(cycles["completed_cycles"]),

        "Wins: "

        + str(cycles["wins"]),

        "Losses: "

        + str(cycles["losses"]),

        "Break-even: "

        + str(cycles["breakeven"]),

        "Win rate: "

        + (

            unit15_format_number(win_rate, 2) + "%"

            if win_rate is not None

            else "N/A"
        ),

        "Profit factor: "

        + factor_text,

        "Completed-cycle lifetime P&L: "

        + unit15_format_signed(

            cycles["completed_cycle_pnl"]
        )

        + " " + asset,

        "Active families: "

        + str(report["active_families"]),
    ]


# ============================================================
# 15.51 HEDGE AND BACKUP PROFIT MESSAGE
# ============================================================

def unit15_format_profit_breakdown(report):

    breakdown = report["profit_breakdown"]

    lines = [

        "INDEPENDENT PROFIT BREAKDOWN",

        "E0 exits: "

        + unit15_format_signed(

            breakdown["E0"]["net_realized_pnl"]
        ),

        "Hedge/recovery: "

        + unit15_format_signed(

            breakdown["HEDGE_RECOVERY"][

                "net_realized_pnl"
            ]
        ),
    ]

    for stage in (

        "B1",

        "B2",

        "B3",

        "B4",

        "B5"
    ):

        backup = report["backups"][stage]

        lines.append(

            stage

            + ": "

            + unit15_format_signed(

                backup["net_realized_pnl"]
            )

            + " | Open orders: "

            + str(backup["opening_orders"])

            + " | Close orders: "

            + str(backup["closing_orders"])

            + " | Active lots: "

            + str(backup["active_lots"])
        )

    return lines


# ============================================================
# 15.52 EXECUTION STAGE MESSAGE
# ============================================================

def unit15_format_stage_statistics(report):

    stages = report["stages"]

    lines = [

        "CONFIRMED EXECUTION STAGES"
    ]

    preferred = (

        "E0",

        "TP1",

        "TP2",

        "TP3",

        "BE",

        "H1_HC",

        "H1_HO",

        "H2_HC",

        "H2_HO",

        "H1H2_HC",

        "H1H2_HO",

        "R1_RC",

        "R1_RO",

        "R2_RC",

        "R2_RO",

        "R1R2_RC",

        "R1R2_RO",

        "B1",

        "B2",

        "B3",

        "B4",

        "B5"
    )

    ordered = list(preferred)

    ordered.extend(

        sorted(

            set(stages) - set(preferred)
        )
    )

    for stage in ordered:

        item = stages.get(stage)

        if item is None:

            continue

        lines.append(

            stage

            + ": "

            + str(item["orders"])

            + " order(s)"
        )

    if len(lines) == 1:

        lines.append(

            "No confirmed transactions in period."
        )

    return lines


# ============================================================
# 15.53 ACCOUNT EQUITY MESSAGE
# ============================================================

def unit15_format_equity_change(report):

    equity = report["equity"]

    asset = report["asset"]

    lines = [

        "ACCOUNT EQUITY MOVEMENT",

        "Starting equity: "

        + unit15_format_number(

            equity["starting_equity"]
        )

        + " " + asset,

        "Ending equity: "

        + unit15_format_number(

            equity["ending_equity"]
        )

        + " " + asset,

        "Equity change: "

        + unit15_format_signed(

            equity["equity_change"]
        )

        + " " + asset,
    ]

    percent = equity["equity_change_percent"]

    if percent is not None:

        lines.append(

            "Equity change %: "

            + unit15_format_signed(

                percent,

                4
            )

            + "%"
        )

    if equity["status"] != "CALCULATED":

        lines.append(

            "Insufficient historical equity snapshots."
        )

    if equity["starting_snapshot_time"] is not None:

        lines.append(

            "Start snapshot: "

            + unit15_time_text(

                equity["starting_snapshot_time"]
            )
        )

    if equity["ending_snapshot_time"] is not None:

        lines.append(

            "End snapshot: "

            + unit15_time_text(

                equity["ending_snapshot_time"]
            )
        )

    return lines


# ============================================================
# 15.54 COMPLETE PERIOD REPORT MESSAGE
# ============================================================

def unit15_format_period_report(report):

    window = report["window"]

    lines = unit15_report_header(

        report["environment"],

        str(window["hours"]) + "-HOUR REPORT"
    )

    lines.extend([

        "From: "

        + unit15_time_text(

            window["start_time"]
        ),

        "To: "

        + unit15_time_text(

            window["end_time"]
        ),

        "",
    ])

    sections = (

        unit15_format_period_profit(report),

        unit15_format_cycle_statistics(report),

        unit15_format_profit_breakdown(report),

        unit15_format_stage_statistics(report),

        unit15_format_equity_change(report),

        unit15_format_account(

            report["account"],

            report["asset"]
        ),
    )

    for section in sections:

        lines.extend(section)

        lines.append("")

    lines.extend([

        "ACCOUNTING BASIS",

        "Confirmed internal order records.",

        "Estimated taker fee per side: "

        + unit15_format_number(

            report["fee_rate_percent"],

            4
        )

        + "%.",

        "Period attribution uses order update times.",

        "Funding fees and external trades excluded.",

        "Equity movement is not realized trading P&L.",
    ])

    if not report["accounting_complete"]:

        lines.extend([

            "",

            "WARNING: PARTIAL ACCOUNTING ONLY.",

            "Some transactions could not be valued.",

            "Accounting errors: "

            + str(

                len(report["accounting_errors"])
            ),
        ])

    return "\n".join(lines)


# ============================================================
# 15.55 UNIVERSAL REPORT GENERATOR
#
# /report
# /report1h
# /report8h
# /report24h
#
# SCHEDULED REPORTS USE SAME ENGINE
# ============================================================

def unit15_generate_report(
    config,
    context,
    command="/report",
    end_time=None,
    refresh=True
):

    command = str(command).strip().lower()

    if command not in UNIT15_COMMANDS:

        raise ValueError(

            "UNIT 15 UNKNOWN REPORT COMMAND"
        )

    with UNIT15_LOCK:

        collection = None

        if refresh:

            collection = (

                unit15_collect_reporting_data(

                    config,

                    context
                )
            )

        hours = UNIT15_COMMANDS[command]

        if hours == 0:

            report = unit15_build_current_report(

                config,

                context
            )

            message = unit15_format_current_report(

                report
            )

        else:

            report = unit15_build_period_report(

                config,

                context,

                hours,

                end_time
            )

            message = unit15_format_period_report(

                report
            )

        collection_errors = []

        if collection is not None:

            collection_errors = collection.get(

                "errors",

                []
            )

        if collection_errors:

            message += (

                "\n\nWARNING: Latest data collection "

                "was incomplete."

                "\nCollection errors: "

                + str(len(collection_errors))
            )

        return {

            "command":

                command,

            "report":

                report,

            "message":

                message,

            "collection":

                collection,

            "status":

                "GENERATED_WITH_ERRORS"

                if (

                    collection_errors

                    or not report["accounting_complete"]
                )

                else "GENERATED",

            "exchange_write":

                False,
        }


# ============================================================
# END UNIT 15 PART 2 OF 3
#
# PART 3 FOLLOWS DIRECTLY
#
# TELEGRAM COMMANDS
# SCHEDULED REPORTS
# PERSISTENT DELIVERY TRACKING
# SINGLE REPORTING WORKER
# CONTINUOUS SCAN ADAPTER
# STARTUP INITIALIZATION
#
# DO NOT START REPORTING WORKER YET
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE RECONSTRUCTED UNIT 15
# VERSION V8 LEAN INDEPENDENT REPORTING
# PART 3 OF 3
# TELEGRAM / SCHEDULE / CONTINUOUS SCAN ADAPTER
# ZERO INDENTATION
# ============================================================


# ============================================================
# 15.56 REPORTING WORKER RUNTIME
# ============================================================

UNIT15_RUNTIME_LOCK = threading.RLock()

UNIT15_RUNTIME_CONFIG = None

UNIT15_RUNTIME_CONTEXT = None

UNIT15_COLLECTION_INTERVAL = 60

UNIT15_POLL_INTERVAL = 3

UNIT15_TELEGRAM_TIMEOUT = 15

UNIT15_LAST_COLLECTION = 0

UNIT15_LAST_RESULT = {}

UNIT15_STARTUP_SENT = False

UNIT15_SCHEDULE_GRACE_SECONDS = 900

UNIT15_MAX_DELIVERY_ATTEMPTS = 3


# ============================================================
# 15.57 EXISTING TELEGRAM CREDENTIALS
#
# NO ADDITIONAL RENDER VARIABLES REQUIRED
# SUPPORT EXISTING COMMON VARIABLE NAMES
# ============================================================

def unit15_telegram_credentials():

    token = (

        os.getenv("TELEGRAM_BOT_TOKEN")

        or os.getenv("TELEGRAM_TOKEN")

        or os.getenv("BOT_TOKEN")
    )

    chat_id = (

        os.getenv("TELEGRAM_CHAT_ID")

        or os.getenv("TELEGRAM_USER_ID")

        or os.getenv("CHAT_ID")
    )

    if not token or not chat_id:

        raise RuntimeError(

            "UNIT 15 TELEGRAM CREDENTIALS MISSING"
        )

    return {

        "token": str(token).strip(),

        "chat_id": str(chat_id).strip(),
    }


# ============================================================
# 15.58 TELEGRAM BOT IDENTITY
#
# SEPARATE COMMAND OFFSETS FOR DIFFERENT BOTS
# NEVER STORE OR LOG RAW TELEGRAM TOKEN
# ============================================================

def unit15_telegram_identity():

    credentials = unit15_telegram_credentials()

    return hashlib.sha256(

        credentials["token"].encode("utf-8")

    ).hexdigest()[:24]


# ============================================================
# 15.59 TELEGRAM HTTP REQUEST
#
# INDEPENDENT OF WEEX API
# NEVER LOG TOKEN OR REQUEST URL
# ============================================================

def unit15_telegram_request(
    method,
    payload=None
):

    credentials = unit15_telegram_credentials()

    url = (

        "https://api.telegram.org/bot"

        + credentials["token"]

        + "/"

        + method
    )

    body = json.dumps(

        payload or {}

    ).encode("utf-8")

    request = urllib.request.Request(

        url,

        data=body,

        headers={

            "Content-Type":
                "application/json"
        },

        method="POST"
    )

    try:

        with urllib.request.urlopen(

            request,

            timeout=UNIT15_TELEGRAM_TIMEOUT

        ) as response:

            result = json.loads(

                response.read().decode("utf-8")
            )

    except urllib.error.HTTPError as exc:

        try:

            result = json.loads(

                exc.read().decode("utf-8")
            )

        except Exception:

            result = {}

        return {

            "ok": False,

            "delivery_uncertain":
                exc.code >= 500,

            "error_code":
                exc.code,

            "description":
                result.get(

                    "description",

                    "TELEGRAM HTTP ERROR"
                ),

            "parameters":
                result.get("parameters", {}),
        }

    except Exception as exc:

        return {

            "ok": False,

            "delivery_uncertain": True,

            "description":

                "TELEGRAM TRANSPORT ERROR: "

                + type(exc).__name__,
        }

    return result


# ============================================================
# 15.60 TELEGRAM MESSAGE SPLITTING
#
# KEEP BELOW TELEGRAM MESSAGE SIZE LIMIT
# ============================================================

def unit15_split_message(
    message,
    maximum=3500
):

    message = str(message)

    chunks = []

    current = ""

    for line in message.splitlines():

        while len(line) > maximum:

            if current:

                chunks.append(current)

                current = ""

            chunks.append(

                line[:maximum]
            )

            line = line[maximum:]

        candidate = (

            current + "\n" + line

            if current

            else line
        )

        if len(candidate) > maximum:

            chunks.append(current)

            current = line

        else:

            current = candidate

    if current:

        chunks.append(current)

    return chunks or ["Empty report."]


# ============================================================
# 15.61 DIRECT TELEGRAM MESSAGE
# ============================================================

def unit15_send_message(
    message,
    chat_id=None
):

    credentials = unit15_telegram_credentials()

    destination = str(

        chat_id or credentials["chat_id"]
    )

    if destination != credentials["chat_id"]:

        return {

            "ok": False,

            "delivery_uncertain": False,

            "description":
                "UNAUTHORIZED TELEGRAM CHAT",
        }

    return unit15_telegram_request(

        "sendMessage",

        {

            "chat_id":
                destination,

            "text":
                str(message),

            "disable_web_page_preview":
                True,
        }
    )


# ============================================================
# 15.62 PERSISTENT DELIVERY IDENTITY
#
# SAME ACCOUNT / ENVIRONMENT / REPORT WINDOW
# SAME DELIVERY ID AFTER RESTART
# ============================================================

def unit15_delivery_id(
    context,
    report_type,
    reference
):

    identity = "|".join([

        context["account_id"],

        context["environment"],

        unit15_telegram_identity(),

        str(report_type),

        str(reference),
    ])

    return hashlib.sha256(

        identity.encode("utf-8")

    ).hexdigest()


# ============================================================
# 15.63 DELIVERY DATABASE DISCOVERY
# ============================================================

def unit15_get_delivery(delivery_id):

    with unit15_db() as db:

        row = db.execute("""

            SELECT *

            FROM report_deliveries

            WHERE delivery_id = ?

        """, (

            delivery_id,

        )).fetchone()

    return dict(row) if row else None


# ============================================================
# 15.64 PERSIST REPORT BEFORE TRANSMISSION
#
# KEEP ORIGINAL MESSAGE FOR RETRY
# ============================================================

def unit15_register_delivery(
    delivery_id,
    context,
    report_type,
    message,
    window_start=None,
    window_end=None
):

    now = unit15_now()

    with unit15_db() as db:

        db.execute("""

            INSERT OR IGNORE INTO report_deliveries (

                delivery_id,

                account_id,

                environment,

                report_type,

                window_start,

                window_end,

                message,

                status,

                attempts,

                created_at,

                updated_at
            )

            VALUES (

                ?, ?, ?, ?, ?, ?,

                ?, 'READY', 0, ?, ?
            )

        """, (

            delivery_id,

            context["account_id"],

            context["environment"],

            report_type,

            window_start,

            window_end,

            message,

            now,

            now
        ))

    return unit15_get_delivery(

        delivery_id
    )


# ============================================================
# 15.65 ATOMIC DELIVERY CLAIM
#
# PREVENT TWO WORKERS SENDING SAME REPORT
# ============================================================

def unit15_claim_delivery(delivery_id):

    with unit15_db() as db:

        db.execute(

            "BEGIN IMMEDIATE"
        )

        row = db.execute("""

            SELECT *

            FROM report_deliveries

            WHERE delivery_id = ?

        """, (

            delivery_id,

        )).fetchone()

        if row is None:

            return False

        if row["status"] not in (

            "READY",

            "RETRY"
        ):

            return False

        if row["attempts"] >= (

            UNIT15_MAX_DELIVERY_ATTEMPTS
        ):

            return False

        cursor = db.execute("""

            UPDATE report_deliveries

            SET

                status = 'SENDING',

                attempts = attempts + 1,

                updated_at = ?

            WHERE delivery_id = ?

        """, (

            unit15_now(),

            delivery_id
        ))

        return cursor.rowcount == 1


# ============================================================
# 15.66 DELIVERY STATUS UPDATE
# ============================================================

def unit15_update_delivery(
    delivery_id,
    status,
    telegram_message_id=None
):

    with unit15_db() as db:

        db.execute("""

            UPDATE report_deliveries

            SET

                status = ?,

                telegram_message_id = COALESCE(

                    ?,

                    telegram_message_id
                ),

                updated_at = ?

            WHERE delivery_id = ?

        """, (

            status,

            str(telegram_message_id)

            if telegram_message_id is not None

            else None,

            unit15_now(),

            delivery_id
        ))

    return unit15_get_delivery(

        delivery_id
    )


# ============================================================
# 15.67 INTERRUPTED DELIVERY RECOVERY
#
# TELEGRAM DOES NOT PROVIDE GENERAL
# SENDMESSAGE IDEMPOTENCY KEYS
#
# DO NOT AUTOMATICALLY RESEND UNCERTAIN
# TRANSMISSIONS AFTER RESTART
# ============================================================

def unit15_recover_interrupted_deliveries():

    with unit15_db() as db:

        cursor = db.execute("""

            UPDATE report_deliveries

            SET

                status = 'DELIVERY_UNKNOWN',

                updated_at = ?

            WHERE status = 'SENDING'

        """, (

            unit15_now(),

        ))

        return cursor.rowcount


# ============================================================
# 15.68 PERSISTENT REPORT TRANSMISSION
#
# EACH MESSAGE CHUNK HAS ITS OWN DELIVERY ID
# ============================================================

def unit15_transmit_delivery(
    delivery_id,
    chat_id=None
):

    delivery = unit15_get_delivery(

        delivery_id
    )

    if delivery is None:

        return {

            "status":
                "DELIVERY_NOT_FOUND"
        }

    if delivery["status"] == "SENT":

        return {

            "status":
                "ALREADY_SENT"
        }

    if not unit15_claim_delivery(

        delivery_id
    ):

        return {

            "status":

                delivery["status"]
        }

    response = unit15_send_message(

        delivery["message"],

        chat_id
    )

    if response.get("ok") is True:

        message_id = response.get(

            "result",

            {}

        ).get("message_id")

        unit15_update_delivery(

            delivery_id,

            "SENT",

            message_id
        )

        return {

            "status":
                "SENT",

            "telegram_message_id":
                message_id,
        }

    if response.get("delivery_uncertain"):

        status = "DELIVERY_UNKNOWN"

    else:

        code = response.get("error_code")

        latest = unit15_get_delivery(

            delivery_id
        )

        if (

            code == 429

            and latest["attempts"]

                < UNIT15_MAX_DELIVERY_ATTEMPTS
        ):

            status = "RETRY"

            retry_after = response.get(

                "parameters",

                {}

            ).get("retry_after", 60)

            unit15_set_state(

                "retry_after:" + delivery_id,

                unit15_now() + int(retry_after)
            )

        else:

            status = "FAILED"

    unit15_update_delivery(

        delivery_id,

        status
    )

    log(

        "UNIT 15 TELEGRAM DELIVERY STATUS = "

        + status
    )

    return {

        "status":
            status,

        "error":

            response.get("description"),
    }


# ============================================================
# 15.69 COMPLETE REPORT DELIVERY
#
# STORE ALL CHUNKS BEFORE SENDING
# ============================================================

def unit15_deliver_report(
    context,
    report_type,
    reference,
    message,
    window_start=None,
    window_end=None,
    chat_id=None
):

    chunks = unit15_split_message(

        message
    )

    deliveries = []

    for index, chunk in enumerate(chunks):

        if len(chunks) > 1:

            chunk = (

                f"Part {index + 1}/{len(chunks)}\n"

                + chunk
            )

        delivery_id = unit15_delivery_id(

            context,

            report_type,

            str(reference)

            + ":"

            + str(index)
        )

        unit15_register_delivery(

            delivery_id,

            context,

            report_type,

            chunk,

            window_start,

            window_end
        )

        deliveries.append(

            delivery_id
        )

    results = []

    for delivery_id in deliveries:

        retry_after = int(

            unit15_get_state(

                "retry_after:" + delivery_id,

                "0"
            )
        )

        if retry_after > unit15_now():

            results.append({

                "status":
                    "RETRY_WAIT"
            })

            break

        result = unit15_transmit_delivery(

            delivery_id,

            chat_id
        )

        results.append(result)

        if result["status"] not in (

            "SENT",

            "ALREADY_SENT"
        ):

            break

    complete = (

        len(results) == len(deliveries)

        and all(

            item["status"] in (

                "SENT",

                "ALREADY_SENT"
            )

            for item in results
        )
    )

    return {

        "status":

            "SENT"

            if complete

            else "INCOMPLETE",

        "delivery_ids":

            deliveries,

        "results":

            results,
    }


# ============================================================
# 15.70 RETRY PERSISTED REPORT DELIVERIES
#
# RETRY ONLY DEFINITIVELY UNSENT MESSAGES
# ============================================================

def unit15_retry_deliveries(context):

    with unit15_db() as db:

        rows = db.execute("""

            SELECT delivery_id

            FROM report_deliveries

            WHERE account_id = ?

            AND environment = ?

            AND status IN (

                'READY',

                'RETRY'
            )

            AND attempts < ?

            ORDER BY created_at, rowid

            LIMIT 10

        """, (

            context["account_id"],

            context["environment"],

            UNIT15_MAX_DELIVERY_ATTEMPTS

        )).fetchall()

    results = []

    for row in rows:

        delivery_id = row["delivery_id"]

        retry_after = int(

            unit15_get_state(

                "retry_after:" + delivery_id,

                "0"
            )
        )

        if retry_after > unit15_now():

            continue

        results.append(

            unit15_transmit_delivery(

                delivery_id
            )
        )

    return results


# ============================================================
# 15.71 TELEGRAM COMMAND OFFSET
#
# PERSIST OFFSET ACROSS PROCESS RESTART
# ============================================================

def unit15_command_offset_key():

    return (

        "telegram_offset:"

        + unit15_telegram_identity()
    )


def unit15_get_command_offset():

    return int(

        unit15_get_state(

            unit15_command_offset_key(),

            "0"
        )
    )


def unit15_set_command_offset(offset):

    previous = unit15_get_command_offset()

    offset = max(

        previous,

        int(offset)
    )

    unit15_set_state(

        unit15_command_offset_key(),

        offset
    )


# ============================================================
# 15.72 TELEGRAM UPDATE COLLECTION
#
# NON-LONG-POLLING REQUEST
# ONLY ONE TELEGRAM UPDATE CONSUMER
# ============================================================

def unit15_get_telegram_updates():

    response = unit15_telegram_request(

        "getUpdates",

        {

            "offset":

                unit15_get_command_offset(),

            "limit":
                20,

            "timeout":
                0,

            "allowed_updates":

                ["message"],
        }
    )

    if response.get("ok") is not True:

        return {

            "status":
                "POLL_ERROR",

            "updates":
                [],

            "error":

                response.get("description"),
        }

    updates = response.get(

        "result",

        []
    )

    updates.sort(

        key=lambda item: int(

            item["update_id"]
        )
    )

    return {

        "status":
            "COLLECTED",

        "updates":
            updates,
    }


# ============================================================
# 15.73 TELEGRAM COMMAND NORMALIZATION
#
# SUPPORT /report AND /report@botname
# ============================================================

def unit15_normalize_command(text):

    text = str(text or "").strip()

    if not text:

        return ""

    command = text.split()[0]

    command = command.split("@")[0]

    return command.lower()


# ============================================================
# 15.74 COMMAND PERSISTENCE
# ============================================================

def unit15_get_command(update_id):

    with unit15_db() as db:

        row = db.execute("""

            SELECT *

            FROM telegram_commands

            WHERE update_id = ?

        """, (

            int(update_id),

        )).fetchone()

    return dict(row) if row else None


def unit15_register_command(
    update_id,
    chat_id,
    command
):

    now = unit15_now()

    with unit15_db() as db:

        db.execute("""

            INSERT OR IGNORE INTO telegram_commands (

                update_id,

                chat_id,

                command,

                status,

                created_at,

                updated_at
            )

            VALUES (

                ?, ?, ?, 'RECEIVED', ?, ?
            )

        """, (

            int(update_id),

            str(chat_id),

            command,

            now,

            now
        ))

    return unit15_get_command(

        update_id
    )


def unit15_update_command(
    update_id,
    status
):

    with unit15_db() as db:

        db.execute("""

            UPDATE telegram_commands

            SET

                status = ?,

                updated_at = ?

            WHERE update_id = ?

        """, (

            status,

            unit15_now(),

            int(update_id)
        ))


# ============================================================
# 15.75 PROCESS REPORT COMMAND
#
# AUTHORIZED CHAT ONLY
# NO TRADING ACTION
# ============================================================

def unit15_process_command(
    update,
    config,
    context
):

    update_id = int(

        update["update_id"]
    )

    message = update.get(

        "message",

        {}
    )

    chat_id = str(

        message.get(

            "chat",

            {}

        ).get("id", "")
    )

    credentials = unit15_telegram_credentials()

    if chat_id != credentials["chat_id"]:

        return {

            "status":
                "IGNORED_UNAUTHORIZED_CHAT"
        }

    command = unit15_normalize_command(

        message.get("text")
    )

    if command not in UNIT15_COMMANDS:

        return {

            "status":
                "IGNORED_NON_REPORT_COMMAND",

            "command":
                command,
        }

    state = unit15_register_command(

        update_id,

        chat_id,

        command
    )

    if state["status"] in (

        "COMPLETED",

        "DELIVERY_RECORDED"
    ):

        return {

            "status":
                "ALREADY_PROCESSED"
        }

    try:

        reference = str(update_id)

        first_delivery_id = unit15_delivery_id(

            context,

            "COMMAND",

            reference + ":0"
        )

        previous = unit15_get_delivery(

            first_delivery_id
        )

        if previous is not None:

            unit15_update_command(

                update_id,

                "DELIVERY_RECORDED"
            )

            return {

                "status":
                    "DELIVERY_ALREADY_RECORDED"
            }

        generated = unit15_generate_report(

            config,

            context,

            command,

            refresh=True
        )

        report = generated["report"]

        window = report.get(

            "window",

            {}
        )

        delivered = unit15_deliver_report(

            context=context,

            report_type="COMMAND",

            reference=reference,

            message=generated["message"],

            window_start=window.get(

                "start_time"
            ),

            window_end=window.get(

                "end_time"
            ),

            chat_id=chat_id
        )

        status = (

            "COMPLETED"

            if delivered["status"] == "SENT"

            else "DELIVERY_RECORDED"
        )

        unit15_update_command(

            update_id,

            status
        )

        return {

            "status":
                status,

            "command":
                command,

            "delivery":
                delivered,
        }

    except Exception as exc:

        unit15_update_command(

            update_id,

            "GENERATION_ERROR"
        )

        log(

            "UNIT 15 COMMAND ERROR = "

            + type(exc).__name__

            + ": "

            + str(exc)
        )

        return {

            "status":
                "GENERATION_ERROR",

            "command":
                command,

            "error":
                str(exc),
        }


# ============================================================
# 15.76 COMPLETE TELEGRAM REPORT COMMAND SCAN
# ============================================================

def unit15_scan_commands(
    config,
    context
):

    collected = unit15_get_telegram_updates()

    result = {

        "status":
            collected["status"],

        "processed":
            0,

        "commands":
            [],

        "errors":
            [],
    }

    if collected["status"] != "COLLECTED":

        result["errors"].append(

            collected.get("error")
        )

        return result

    for update in collected["updates"]:

        update_id = int(

            update["update_id"]
        )

        processed = unit15_process_command(

            update,

            config,

            context
        )

        result["commands"].append(

            processed
        )

        if processed["status"] == (

            "GENERATION_ERROR"
        ):

            result["errors"].append(

                processed.get("error")
            )

            break

        unit15_set_command_offset(

            update_id + 1
        )

        result["processed"] += 1

    if result["errors"]:

        result["status"] = (

            "COMMAND_ERRORS"
        )

    return result


# ============================================================
# 15.77 WAT SCHEDULE DISCOVERY
#
# 05:00 / 13:00 / 21:00
#
# ACCEPT LATEST SLOT WITHIN 15 MINUTES
# DO NOT FLOOD TELEGRAM WITH OLD REPORTS
# ============================================================

def unit15_latest_schedule_slot(
    timestamp=None
):

    if timestamp is None:

        timestamp = unit15_now()

    now = unit15_wat_time(

        timestamp
    )

    candidates = []

    for day_offset in (0, 1):

        day = now - timedelta(

            days=day_offset
        )

        for hour in UNIT15_REPORT_HOURS:

            slot = day.replace(

                hour=hour,

                minute=0,

                second=0,

                microsecond=0
            )

            slot_timestamp = int(

                slot.timestamp()
            )

            if slot_timestamp <= timestamp:

                candidates.append(

                    slot_timestamp
                )

    return max(candidates)

    # All three configured report hours
    # are represented in the candidates.


# ============================================================
# 15.78 NEXT SCHEDULED REPORT
# ============================================================

def unit15_next_schedule_slot(
    timestamp=None
):

    if timestamp is None:

        timestamp = unit15_now()

    now = unit15_wat_time(

        timestamp
    )

    candidates = []

    for day_offset in (0, 1):

        day = now + timedelta(

            days=day_offset
        )

        for hour in UNIT15_REPORT_HOURS:

            slot = day.replace(

                hour=hour,

                minute=0,

                second=0,

                microsecond=0
            )

            slot_timestamp = int(

                slot.timestamp()
            )

            if slot_timestamp > timestamp:

                candidates.append(

                    slot_timestamp
                )

    return min(candidates)


# ============================================================
# 15.79 AUTOMATIC SCHEDULED REPORT
#
# REPORT EXACT PRECEDING EIGHT-HOUR WINDOW
#
# 21:00 -> 05:00
# 05:00 -> 13:00
# 13:00 -> 21:00
# ============================================================

def unit15_scan_schedule(
    config,
    context,
    timestamp=None
):

    if timestamp is None:

        timestamp = unit15_now()

    slot = unit15_latest_schedule_slot(

        timestamp
    )

    elapsed = timestamp - slot

    result = {

        "status":
            "WAITING_FOR_SCHEDULE",

        "latest_slot":
            unit15_time_text(slot),

        "next_slot":

            unit15_time_text(

                unit15_next_schedule_slot(

                    timestamp
                )
            ),
    }

    if elapsed > UNIT15_SCHEDULE_GRACE_SECONDS:

        return result

    reference = str(slot)

    first_delivery_id = unit15_delivery_id(

        context,

        "SCHEDULED_8H",

        reference + ":0"
    )

    existing = unit15_get_delivery(

        first_delivery_id
    )

    if existing is not None:

        result["status"] = (

            "SCHEDULE_ALREADY_RECORDED"
        )

        return result

    generated = unit15_generate_report(

        config,

        context,

        command="/report8h",

        end_time=slot,

        refresh=True
    )

    message = (

        "AUTOMATIC SCHEDULED REPORT\n\n"

        + generated["message"]
    )

    delivered = unit15_deliver_report(

        context=context,

        report_type="SCHEDULED_8H",

        reference=reference,

        message=message,

        window_start=slot - 8 * 3600,

        window_end=slot
    )

    result["status"] = (

        delivered["status"]
    )

    result["delivery"] = delivered

    log(

        "UNIT 15 SCHEDULED REPORT = "

        + unit15_time_text(slot)

        + " | "

        + result["status"]
    )

    return result


# ============================================================
# 15.80 STARTUP NOTIFICATION
#
# SEND ONCE PER PROCESS WORKER STARTUP
# NEVER SEND ON EVERY CONTINUOUS SCAN
# ============================================================

def unit15_startup_message(
    config,
    context
):

    market_symbol = config.get(

        "market_symbol",

        "N/A"
    )

    order_symbol = config.get(

        "order_symbol"

    ) or config.get(

        "demo_order_symbol",

        "N/A"
    )

    return "\n".join([

        "WEEX "

        + context["environment"]

        + " UNIT 15 V8",

        "Reporting worker started.",

        "",

        "Market symbol: "

        + str(market_symbol),

        "Order symbol: "

        + str(order_symbol),

        "Schedule: 05:00 / 13:00 / 21:00 WAT",

        "Commands:",

        "/report",

        "/report1h",

        "/report8h",

        "/report24h",

        "",

        "SQLite reporting: ENABLED",

        "Reporting independent of BOT_MODE.",

        "Exchange order execution: NONE",

        "Startup time: "

        + unit15_time_text(

            UNIT15_STARTUP_TIME
        ),
    ])


def unit15_send_startup_once(
    config,
    context
):

    global UNIT15_STARTUP_SENT

    with UNIT15_RUNTIME_LOCK:

        if UNIT15_STARTUP_SENT:

            return {

                "status":
                    "ALREADY_PROCESSED"
            }

        UNIT15_STARTUP_SENT = True

    message = unit15_startup_message(

        config,

        context
    )

    return unit15_deliver_report(

        context=context,

        report_type="STARTUP",

        reference=str(

            UNIT15_STARTUP_TIME
        ),

        message=message
    )


# ============================================================
# 15.81 UPDATE REPORTING RUNTIME
#
# CONTINUOUS SCAN SUPPLIES LATEST
# CONFIGURATION AND ACCOUNT CONTEXT
# ============================================================

def unit15_update_runtime(
    config,
    context
):

    global UNIT15_RUNTIME_CONFIG

    global UNIT15_RUNTIME_CONTEXT

    with UNIT15_RUNTIME_LOCK:

        UNIT15_RUNTIME_CONFIG = dict(

            config
        )

        UNIT15_RUNTIME_CONFIG["strategy"] = dict(

            config.get("strategy", {})
        )

        UNIT15_RUNTIME_CONTEXT = dict(

            context
        )


def unit15_runtime_snapshot():

    with UNIT15_RUNTIME_LOCK:

        if UNIT15_RUNTIME_CONFIG is None:

            return None, None

        if UNIT15_RUNTIME_CONTEXT is None:

            return None, None

        return (

            dict(UNIT15_RUNTIME_CONFIG),

            dict(UNIT15_RUNTIME_CONTEXT)
        )


# ============================================================
# 15.82 INDEPENDENT PERIODIC DATA COLLECTION
#
# NO NEED TO COLLECT REPORTING HISTORY
# DURING EVERY TRADING SCAN
# ============================================================

def unit15_periodic_collection(
    config,
    context,
    force=False
):

    global UNIT15_LAST_COLLECTION

    identity = (

        context["account_id"]

        + ":"

        + context["environment"]
    )

    state_key = (

        "last_collection:"

        + identity
    )

    previous = int(

        unit15_get_state(

            state_key,

            "0"
        )
    )

    now = unit15_now()

    if (

        not force

        and now - previous

            < UNIT15_COLLECTION_INTERVAL
    ):

        return {

            "status":
                "COLLECTION_NOT_DUE"
        }

    result = unit15_collect_reporting_data(

        config,

        context
    )

    UNIT15_LAST_COLLECTION = now

    unit15_set_state(

        state_key,

        now
    )

    return result


# ============================================================
# 15.83 INDEPENDENT REPORTING TASK EXECUTION
#
# ONE FAILED REPORTING TASK MUST NOT
# TERMINATE THE ENTIRE REPORTING WORKER
# ============================================================

def unit15_run_task(
    name,
    function,
    *args
):

    try:

        return function(*args)

    except Exception as exc:

        log(

            "UNIT 15 "

            + name

            + " ERROR = "

            + type(exc).__name__

            + ": "

            + str(exc)
        )

        return {

            "status":
                "TASK_ERROR",

            "task":
                name,

            "error":
                str(exc),
        }


# ============================================================
# 15.84 SINGLE REPORTING ITERATION
# ============================================================

def unit15_worker_iteration(
    config,
    context
):

    result = {

        "version":
            UNIT15_VERSION,

        "account_id":
            context["account_id"],

        "environment":
            context["environment"],

        "status":
            "RUNNING",

        "collection":
            None,

        "commands":
            None,

        "schedule":
            None,

        "delivery_retries":
            None,

        "exchange_write":
            False,
    }

    result["collection"] = unit15_run_task(

        "COLLECTION",

        unit15_periodic_collection,

        config,

        context
    )

    result["commands"] = unit15_run_task(

        "COMMANDS",

        unit15_scan_commands,

        config,

        context
    )

    result["schedule"] = unit15_run_task(

        "SCHEDULE",

        unit15_scan_schedule,

        config,

        context
    )

    result["delivery_retries"] = unit15_run_task(

        "DELIVERY_RETRIES",

        unit15_retry_deliveries,

        context
    )

    result["updated_at"] = unit15_now()

    return result


# ============================================================
# 15.85 INDEPENDENT REPORTING WORKER
#
# NEVER EXECUTE WEEX ORDERS
# NEVER CHANGE BOT_MODE
# NEVER CHANGE TRADING SYMBOL
# NEVER CHANGE ENTRY CONFIGURATION
# ============================================================

def unit15_reporting_worker():

    global UNIT15_WORKER_STARTED

    global UNIT15_LAST_RESULT

    global FRESH_RECONSTRUCTION_UNIT_15_RESULT

    log(

        "UNIT 15 REPORTING WORKER = RUNNING"
    )

    try:

        while not UNIT15_STOP_EVENT.is_set():

            config, context = (

                unit15_runtime_snapshot()
            )

            if config is None or context is None:

                UNIT15_STOP_EVENT.wait(

                    UNIT15_POLL_INTERVAL
                )

                continue

            unit15_run_task(

                "STARTUP_NOTIFICATION",

                unit15_send_startup_once,

                config,

                context
            )

            result = unit15_run_task(

                "REPORTING_ITERATION",

                unit15_worker_iteration,

                config,

                context
            )

            with UNIT15_RUNTIME_LOCK:

                UNIT15_LAST_RESULT = result

                FRESH_RECONSTRUCTION_UNIT_15_RESULT = (

                    result
                )

            UNIT15_STOP_EVENT.wait(

                UNIT15_POLL_INTERVAL
            )

    finally:

        with UNIT15_RUNTIME_LOCK:

            UNIT15_WORKER_STARTED = False

        log(

            "UNIT 15 REPORTING WORKER = STOPPED"
        )


# ============================================================
# 15.86 SINGLE REPORTING WORKER STARTER
#
# REPEATED CALLS UPDATE RUNTIME ONLY
# DO NOT CREATE ADDITIONAL THREADS
# ============================================================

def unit15_start_worker(
    config,
    context=None
):

    global UNIT15_WORKER_STARTED

    global UNIT15_WORKER_THREAD

    if context is None:

        context = unit_8_account_context(

            config
        )

    unit15_update_runtime(

        config,

        context
    )

    with UNIT15_RUNTIME_LOCK:

        if (

            UNIT15_WORKER_THREAD is not None

            and UNIT15_WORKER_THREAD.is_alive()
        ):

            return {

                "status":
                    "ALREADY_RUNNING",

                "worker_started":
                    True,

                "exchange_write":
                    False,
            }

        UNIT15_STOP_EVENT.clear()

        UNIT15_WORKER_THREAD = threading.Thread(

            target=unit15_reporting_worker,

            name="WEEX-UNIT15-REPORTING",

            daemon=True
        )

        UNIT15_WORKER_STARTED = True

        try:

            UNIT15_WORKER_THREAD.start()

        except Exception:

            UNIT15_WORKER_STARTED = False

            UNIT15_WORKER_THREAD = None

            raise

        return {

            "status":
                "WORKER_STARTED",

            "worker_started":
                True,

            "exchange_write":
                False,
        }


# ============================================================
# 15.87 REPORTING WORKER STOP
#
# DOES NOT STOP TRADING EXECUTION
# ============================================================

def unit15_stop_worker():

    UNIT15_STOP_EVENT.set()

    with UNIT15_RUNTIME_LOCK:

        worker = UNIT15_WORKER_THREAD

    if (

        worker is not None

        and worker.is_alive()

        and worker is not threading.current_thread()
    ):

        worker.join(

            timeout=20
        )

    return {

        "status":

            "STOPPING"

            if worker is not None

            and worker.is_alive()

            else "STOPPED",

        "trading_execution_affected":
            False,
    }


# ============================================================
# 15.88 REPORTING WORKER STATUS
#
# READ ONLY
# NO TELEGRAM NOTIFICATION
# ============================================================

def unit15_worker_status():

    with UNIT15_RUNTIME_LOCK:

        running = (

            UNIT15_WORKER_THREAD is not None

            and UNIT15_WORKER_THREAD.is_alive()
        )

        return {

            "version":
                UNIT15_VERSION,

            "status":

                "RUNNING"

                if running

                else "STOPPED",

            "worker_started":
                running,

            "last_collection":
                UNIT15_LAST_COLLECTION,

            "last_result":

                dict(UNIT15_LAST_RESULT),

            "next_scheduled_report":

                unit15_time_text(

                    unit15_next_schedule_slot()
                ),

            "bot_mode_dependency":
                False,

            "exchange_write":
                False,
        }


# ============================================================
# 15.89 COMPLETE UNIT 15 ENTRY POINT
#
# NON-BLOCKING
# CONTINUOUS SCAN MAY CALL REPEATEDLY
# ============================================================

def fresh_reconstruction_unit_15(
    config,
    context=None
):

    global FRESH_RECONSTRUCTION_UNIT_15_RESULT

    try:

        if context is None:

            context = unit_8_account_context(

                config
            )

        started = unit15_start_worker(

            config,

            context
        )

        result = {

            "version":
                UNIT15_VERSION,

            "account_id":
                context["account_id"],

            "environment":
                context["environment"],

            "status":
                started["status"],

            "reporting_worker":
                True,

            "sqlite_reporting":
                True,

            "telegram_commands":

                list(UNIT15_COMMANDS),

            "schedule":

                "05:00 / 13:00 / 21:00 WAT",

            "bot_mode_dependency":
                False,

            "entry_signal_dependency":
                False,

            "exchange_write":
                False,
        }

    except Exception as exc:

        result = {

            "version":
                UNIT15_VERSION,

            "status":
                "REPORTING_START_ERROR",

            "error":
                str(exc),

            "exchange_write":
                False,
        }

        log(

            "UNIT 15 START ERROR = "

            + str(exc)
        )

    with UNIT15_RUNTIME_LOCK:

        FRESH_RECONSTRUCTION_UNIT_15_RESULT = (

            result
        )

    return result


# ============================================================
# 15.90 CONTINUOUS SCAN HYBRID ADAPTER
#
# NO WAITING FOR REPORT GENERATION
# NO WAITING FOR TELEGRAM RESPONSE
# ============================================================

def fresh_unit_15_hybrid_adapter(

    execution_config,

    account_context=None,

    *args,

    **kwargs
):

    return fresh_reconstruction_unit_15(

        config=execution_config,

        context=account_context
    )


# ============================================================
# 15.91 DIRECT REPORT REQUEST ADAPTER
#
# AVAILABLE TO A CENTRAL TELEGRAM CONTROLLER
# IF TELEGRAM POLLING IS CENTRALIZED LATER
# ============================================================

def fresh_unit_15_report_command(

    command,

    execution_config,

    account_context=None
):

    if account_context is None:

        account_context = unit_8_account_context(

            execution_config
        )

    return unit15_generate_report(

        config=execution_config,

        context=account_context,

        command=command,

        refresh=True
    )


# ============================================================
# 15.92 FINAL DATABASE INITIALIZATION
#
# INITIALIZE REPORTING STORAGE ONLY
#
# CONTINUOUS SCAN STARTS THE WORKER
# DO NOT CREATE TWO STARTUP WORKERS
# ============================================================

FRESH_UNIT_15_VALIDATION_READY = False

FRESH_UNIT_15_OPTIMIZATION_READY = False

FRESH_RECONSTRUCTION_UNIT_15_RESULT = {

    "version":
        UNIT15_VERSION,

    "status":
        "NOT_INITIALIZED",
}


try:

    unit15_initialize_database()

    interrupted = (

        unit15_recover_interrupted_deliveries()
    )

    FRESH_UNIT_15_OPTIMIZATION_READY = True

    FRESH_RECONSTRUCTION_UNIT_15_RESULT = {

        "version":
            UNIT15_VERSION,

        "status":

            "INITIALIZED_AWAITING_CONTINUOUS_SCAN",

        "database":
            UNIT15_DB_PATH,

        "reporting_worker_started":
            False,

        "interrupted_deliveries":
            interrupted,

        "sqlite_reporting":
            True,

        "automatic_reporting":
            True,

        "telegram_commands":
            True,

        "independent_profit_accounting":
            True,

        "independent_backup_reporting":
            True,

        "hedge_recovery_accounting":
            True,

        "bot_mode_dependency":
            False,

        "exchange_write":
            False,
    }

    log(

        "UNIT 15 VERSION = "

        + UNIT15_VERSION
    )

    log(

        "UNIT 15 DATABASE = "

        + UNIT15_DB_PATH
    )

    log(

        "UNIT 15 SQLITE REPORTING = ENABLED"
    )

    log(

        "UNIT 15 REPORT SCHEDULE = "

        "05:00 / 13:00 / 21:00 WAT"
    )

    log(

        "UNIT 15 REPORT COMMANDS = "

        "/report /report1h /report8h /report24h"
    )

    log(

        "UNIT 15 INDEPENDENT PNL = ENABLED"
    )

    log(

        "UNIT 15 BACKUP REPORTING = ENABLED"
    )

    log(

        "UNIT 15 HEDGE ACCOUNTING = ENABLED"
    )

    log(

        "UNIT 15 BOT_MODE DEPENDENCY = FALSE"
    )

    log(

        "UNIT 15 EXCHANGE WRITE = FALSE"
    )

    log(

        "UNIT 15 STATUS = "

        "INITIALIZED_AWAITING_CONTINUOUS_SCAN"
    )

except Exception as exc:

    FRESH_UNIT_15_OPTIMIZATION_READY = False

    FRESH_RECONSTRUCTION_UNIT_15_RESULT = {

        "version":
            UNIT15_VERSION,

        "status":
            "INITIALIZATION_ERROR",

        "error":
            str(exc),
    }

    log(

        "UNIT 15 INITIALIZATION ERROR = "

        + str(exc)
    )


# ============================================================
# END UNIT 15 PART 3 OF 3
# END COMPLETE RECONSTRUCTED UNIT 15 V8
# ============================================================
#
# NEXT:
#
# COMPLETE CONTINUOUS SCAN RECONSTRUCTION
#
# THEN:
#
# INDEPENDENT MANUAL DEMO CONTROLLER
#
# ============================================================


# ============================================================
# WEEX BOT - CONTINUOUS SCAN CONTROLLER
# VERSION V9 LEAN INDEPENDENT
# COMPLETE REPLACEMENT
# ZERO INDENTATION
# ============================================================

import traceback

SCAN_VERSION = "V9_LEAN_INDEPENDENT"

SCAN_INTERVAL_SECONDS = 3

SCAN_LOCK = threading.RLock()

SCAN_STOP_EVENT = threading.Event()

SCAN_RUNNING = False

SCAN_SEQUENCE = 0

SCAN_LAST_RESULT = {}

SCAN_LAST_MESSAGES = {}

SCAN_MARK_CACHE = {}

SCAN_ATR_CACHE = {}

SCAN_CONTRACT_CACHE = {}

SCAN_ATR_REFRESH_SECONDS = 60

SCAN_CONTRACT_REFRESH_SECONDS = 300


# ============================================================
# SCAN 01 - COMMON LOGGING
# ============================================================

def scan_log(message):

    log("SCAN " + str(message))


def scan_log_change(key, value):

    text = str(value)

    if SCAN_LAST_MESSAGES.get(key) == text:

        return

    SCAN_LAST_MESSAGES[key] = text

    scan_log(key + " = " + text)


# ============================================================
# SCAN 02 - INDEPENDENT UNIT EXECUTION
#
# FAILURE OF ONE UNIT DOES NOT TERMINATE
# THE CONTINUOUS SCAN SUPERVISOR
# ============================================================

def scan_call(name, function, *args, **kwargs):

    try:

        result = function(*args, **kwargs)

        return {
            "ok": True,
            "unit": name,
            "result": result,
            "error": None,
        }

    except Exception as exc:

        error = (
            f"{type(exc).__name__}: {exc}"
        )

        log(
            f"SCAN {name} ERROR = {error}"
        )

        return {
            "ok": False,
            "unit": name,
            "result": None,
            "error": error,
        }

# ============================================================
# SCAN 03 - RESULT RESOLUTION
#
# SUPPORT UNITS THAT PUBLISH GLOBAL RESULTS
# ============================================================

def scan_resolve_result(call, global_name=None):

    if not call["ok"]:

        return None

    result = call["result"]

    if isinstance(result, dict):

        return result

    if result is False:

        return None

    if global_name:

        published = globals().get(global_name)

        if isinstance(published, dict):

            return published

    return None


# ============================================================
# SCAN 04 - CURRENT RENDER CONFIGURATION
# ============================================================

# ============================================================
# SCAN 04 - CURRENT RENDER CONFIGURATION
# UNIFIED SYMBOL HANDOVER
# ============================================================

def scan_configuration():

    result = scan_call(
        "UNIT 2",
        fresh_reconstruction_unit_2
    )

    config = scan_resolve_result(
        result,
        "FRESH_RECONSTRUCTION_CONFIG"
    )

    if config is None:

        raise RuntimeError(
            "CURRENT CONFIGURATION UNAVAILABLE"
        )

    config = dict(config)

    exchange = dict(config["exchange"])

    market_symbol = str(
        exchange["market_symbol"]
    ).strip().upper()

    controls = config.get("controls", {})

    demo_enabled = controls.get(
        "DEMO_ENABLED",
        render_bool("DEMO_ENABLED", True)
    )

    order_symbol = universal_symbol_selector(
        market_symbol,
        demo_enabled
    )

    demo_order_symbol = universal_symbol_selector(
        market_symbol,
        True
    )

    config["market_symbol"] = market_symbol

    config["order_symbol"] = order_symbol

    config["active_market_symbol"] = market_symbol

    config["active_order_symbol"] = order_symbol

    config["demo_order_symbol"] = demo_order_symbol

    exchange["market_symbol"] = market_symbol

    exchange["order_symbol"] = order_symbol

    exchange["active_order_symbol"] = order_symbol

    config["exchange"] = exchange

    return config

# ============================================================
# SCAN 05 - BOT MODE
#
# BOT_MODE CONTROLS NEW E0 ENTRIES ONLY
# ============================================================

def scan_bot_mode(config):

    controls = config.get("controls", {})

    mode = controls.get(
        "BOT_MODE",
        controls.get(
            "bot_mode",
            os.getenv("BOT_MODE", "PAUSE")
        )
    )

    return str(mode).strip().upper()


def scan_entry_enabled(config):

    return scan_bot_mode(config) == "RUN"


# ============================================================
# SCAN 06 - ACCOUNT CONTEXT
# ============================================================

def scan_account_context(config):

    context = unit_8_account_context(config)

    scan_log_change(
        "ACCOUNT ID",
        context["account_id"]
    )

    scan_log_change(
        "EXECUTION ENVIRONMENT",
        context["environment"]
    )

    return context


# ============================================================
# SCAN 07 - FRESH EXCHANGE POSITIONS
#
# NEVER SUBSTITUTE AN EMPTY POSITION LIST
# FOR A FAILED ACCOUNT REQUEST
# ============================================================

def scan_positions(context):

    snapshot = unit_8_account_positions(context)

    if snapshot.get("positions_verified") is not True:

        raise RuntimeError(
            "EXCHANGE POSITION DATA UNAVAILABLE"
        )

    positions = snapshot["open_positions"]

    scan_log_change(
        "OPEN POSITION COUNT",
        len(positions)
    )

    scan_log_change(
        "POSITION FLAT",
        not bool(positions)
    )

    return positions


# ============================================================
# SCAN 08 - FRESH ACCOUNT BALANCE
# ============================================================

def scan_balance(context):

    balance = unit_8_account_balance(context)

    scan_log_change(
        "AVAILABLE BALANCE",
        balance.get("available_balance")
    )

    scan_log_change(
        "ACCOUNT EQUITY",
        balance.get("account_equity")
    )

    return balance


# ============================================================
# SCAN 09 - SYMBOL MAPPING
#
# NO HARDCODED BTC / NEAR / LINK SYMBOLS
# ============================================================

def scan_market_symbol(order_symbol, context):

    symbol = str(order_symbol).upper()

    if (
        context["environment"] == "DEMO"
        and symbol.endswith("SUSDT")
    ):

        return symbol[:-5] + "USDT"

    return symbol


def scan_active_symbol(config):

    return str(
        config["market_symbol"]
    ).upper()


# ============================================================
# SCAN 10 - INDEPENDENT POSITION SYMBOL DISCOVERY
#
# INCLUDE CURRENT POSITIONS AND UNFINISHED
# HEDGE / RECOVERY CYCLES
# ============================================================

def scan_required_symbols(
    config,
    context,
    positions
):

    symbols = {}

    active_market = scan_active_symbol(config)

    active_order = config.get(
        "order_symbol"
    ) or config.get(
        "demo_order_symbol"
    ) or active_market

    symbols[active_order] = active_market

    for position in positions:

        order_symbol = str(
            position["symbol"]
        ).upper()

        symbols[order_symbol] = (
            scan_market_symbol(
                order_symbol,
                context
            )
        )

    for lot in unit_13_account_lots(
        context["account_id"]
    ):

        if lot["environment"] != context["environment"]:

            continue

        accounting = unit_13_lot_accounting(
            lot["lot_id"]
        )

        if (
            accounting["remaining_quantity"] > 0
            or accounting["pending_orders"]
        ):

            symbols[lot["order_symbol"]] = (
                lot["market_symbol"]
            )

    for cycle in unit_14_account_cycles(context):

        accounting = unit_14_cycle_accounting(
            cycle["cycle_id"]
        )

        unfinished = (
            accounting["pending_orders"]
            or accounting["opposite_remaining"] > 0
            or (
                accounting["hedge_closed"]
                > accounting["recovery_opened"]
            )
            or (
                accounting["hedge_target"] > 0
                and not cycle["recovery_completed"]
            )
        )

        if unfinished:

            symbols[cycle["order_symbol"]] = (
                cycle["market_symbol"]
            )

    return symbols


# ============================================================
# SCAN 11 - FRESH MARK PRICE
#
# NO STALE MARK PRICE FALLBACK FOR EXECUTION
# ============================================================

def scan_mark_price(market_symbol):

    snapshot = weex_mark_price(
        market_symbol
    )

    price = Decimal(
        str(snapshot["price"])
    )

    if not price.is_finite() or price <= 0:

        raise ValueError(
            "INVALID MARK PRICE"
        )

    SCAN_MARK_CACHE[market_symbol] = {
        "price": price,
        "received_at": time.time(),
        "snapshot": snapshot,
    }

    return price


# ============================================================
# SCAN 12 - DYNAMIC ATR
#
# INDEPENDENT OF SIGNAL QUALIFICATION
# INDEPENDENT OF BOT_MODE
# ============================================================

def scan_dynamic_atr(
    market_symbol,
    force=False
):

    now = time.time()

    previous = SCAN_ATR_CACHE.get(
        market_symbol
    )

    if previous is not None and not force:

        age = now - previous["received_at"]

        if age < SCAN_ATR_REFRESH_SECONDS:

            return previous["atr"]

    mark = weex_mark_price(
        market_symbol
    )

    rows = weex_mark_candles(
        market_symbol,
        limit=300
    )

    candles = unit_4_v5_normalize_candles(
        rows,
        mark["exchange_time_ms"]
    )

    atr = Decimal(
        str(
            unit_4_dynamic_atr(
                candles,
                period=14
            )
        )
    )

    if not atr.is_finite() or atr <= 0:

        raise ValueError(
            "INVALID DYNAMIC ATR"
        )

    SCAN_ATR_CACHE[market_symbol] = {
        "atr": atr,
        "received_at": now,
    }

    scan_log_change(
        market_symbol + " DYNAMIC ATR",
        atr
    )

    return atr


# ============================================================
# SCAN 13 - EXCHANGE CONTRACT SPECIFICATIONS
#
# REUSE UNIT 8 CONTRACT FOUNDATION
# ============================================================

def scan_contract(
    market_symbol,
    force=False
):

    now = time.time()

    previous = SCAN_CONTRACT_CACHE.get(
        market_symbol
    )

    if previous is not None and not force:

        age = now - previous["received_at"]

        if age < SCAN_CONTRACT_REFRESH_SECONDS:

            return previous["contract"]

    contract = unit_8_contract_specifications(
        market_symbol
    )

    SCAN_CONTRACT_CACHE[market_symbol] = {
        "contract": contract,
        "received_at": now,
    }

    return contract


# ============================================================
# SCAN 14 - MULTI-SYMBOL MARKET COLLECTION
#
# FAILURE OF ONE SYMBOL DOES NOT STOP
# MANAGEMENT OF OTHER SYMBOLS
# ============================================================

def scan_market_inputs(symbols):

    marks = {}

    atr_values = {}

    contracts = {}

    errors = []

    for order_symbol, market_symbol in symbols.items():

        mark_result = scan_call(
            market_symbol + " MARK",
            scan_mark_price,
            market_symbol
        )

        if mark_result["ok"]:

            marks[market_symbol] = (
                mark_result["result"]
            )

            marks[order_symbol] = (
                mark_result["result"]
            )

        else:

            errors.append(mark_result)

        atr_result = scan_call(
            market_symbol + " ATR",
            scan_dynamic_atr,
            market_symbol
        )

        if atr_result["ok"]:

            atr_values[market_symbol] = (
                atr_result["result"]
            )

            atr_values[order_symbol] = (
                atr_result["result"]
            )

        else:

            errors.append(atr_result)

        contract_result = scan_call(
            market_symbol + " CONTRACT",
            scan_contract,
            market_symbol
        )

        if contract_result["ok"]:

            contracts[order_symbol] = (
                contract_result["result"]
            )

        else:

            errors.append(contract_result)

    return {
        "marks": marks,
        "atr_values": atr_values,
        "contracts": contracts,
        "errors": errors,
    }


# ============================================================
# SCAN 15 - CONFIRMED E0 RECONCILIATION
#
# CONTINUES EVEN WHEN BOT_MODE = PAUSE
# ============================================================

def scan_reconcile_entries(context):

    return scan_call(
        "UNIT 12 RECONCILIATION",
        unit_12_reconcile_pending,
        context
    )


# ============================================================
# SCAN 16 - CONFIRMED E0 HANDOVER
#
# IMPORT CONFIRMED ENTRY TRANSACTIONS
# BEFORE POSITION MANAGEMENT
# ============================================================

def scan_import_entries(
    config,
    context,
    contracts
):

    return scan_call(
        "UNIT 13 E0 HANDOVER",
        unit_13_import_e0,
        context,
        config,
        contracts
    )


# ============================================================
# SCAN 17 - ACTIVE HEDGE OWNERSHIP
#
# PREVENT UNIT 13 FROM CLOSING AN E0
# WHILE UNIT 14 IS TRANSFERRING IT
#
# BACKUP LOTS RETAIN INDEPENDENT TP MANAGEMENT
# ============================================================

def scan_hedge_owned_lots(context):

    owned = set()

    for cycle in unit_14_account_cycles(context):

        accounting = unit_14_cycle_accounting(
            cycle["cycle_id"]
        )

        active_transfer = (
            bool(accounting["pending_orders"])
            or accounting["opposite_remaining"] > 0
            or (
                accounting["hedge_closed"]
                > accounting["recovery_opened"]
            )
            or (
                accounting["hedge_target"] > 0
                and not cycle["recovery_completed"]
            )
        )

        if active_transfer:

            owned.add(cycle["lot_id"])

    return owned


# ============================================================
# SCAN 18 - PENDING HEDGE POSITION IDENTITIES
#
# SERIALIZE UNRESOLVED ORDERS ON THE
# SAME EXCHANGE SYMBOL AND SIDE
# ============================================================

def scan_pending_hedge_sides(context):

    pending = set()

    for cycle in unit_14_account_cycles(context):

        orders = unit_14_cycle_orders(
            cycle["cycle_id"]
        )

        for order in orders:

            if order["status"] in UNIT14_PENDING:

                pending.add((
                    order["order_symbol"],
                    order["direction"]
                ))

        backups = unit_14_backup_orders(
            cycle["cycle_id"]
        )

        for order in backups:

            if order["status"] in UNIT14_PENDING:

                pending.add((
                    order["order_symbol"],
                    order["direction"]
                ))

    return pending


# ============================================================
# SCAN 19 - PENDING TP POSITION IDENTITIES
# ============================================================

def scan_pending_tp_sides(context):

    with unit_13_db() as db:

        rows = db.execute("""

            SELECT DISTINCT
                order_symbol,
                direction

            FROM close_orders

            WHERE account_id = ?

            AND environment = ?

            AND status IN (
                'SUBMITTING',
                'ACK_UNKNOWN',
                'ACKNOWLEDGED',
                'PARTIALLY_FILLED'
            )

        """, (
            context["account_id"],
            context["environment"]
        )).fetchall()

    return {
        (
            row["order_symbol"],
            row["direction"]
        )
        for row in rows
    }


# ============================================================
# SCAN 20 - INDEPENDENT UNIT 13 TP DISPATCH
#
# DIRECT PER-LOT MANAGEMENT
#
# AVOID GLOBAL STALL FROM UNCHANGED
# RECONCILIATION RECORDS
# ============================================================

def scan_manage_take_profits(
    config,
    context,
    positions,
    market_inputs
):

    result = {
        "status": "MONITORING",
        "managed": [],
        "errors": [],
    }

    with UNIT13_LOCK:

        reconciliation = scan_call(
            "UNIT 13 RECONCILIATION",
            unit_13_reconcile_pending,
            context
        )

        if not reconciliation["ok"]:

            result["errors"].append(
                reconciliation
            )

            return result

        # Re-read actual positions after reconciliation.

        positions = scan_positions(context)

        owned = scan_hedge_owned_lots(
            context
        )

        blocked_sides = (
            scan_pending_hedge_sides(context)
            | scan_pending_tp_sides(context)
        )

        sizes = unit_13_position_sizes(
            positions
        )

        lots = unit_13_account_lots(
            context["account_id"]
        )

        attributed = {}

        for lot in lots:

            if lot["environment"] != context["environment"]:

                continue

            accounting = unit_13_lot_accounting(
                lot["lot_id"]
            )

            key = (
                lot["order_symbol"],
                lot["direction"]
            )

            attributed[key] = (
                attributed.get(
                    key,
                    Decimal("0")
                )
                + accounting["remaining_quantity"]
            )

        submitted_sides = set()

        for lot in lots:

            if lot["environment"] != context["environment"]:

                continue

            lot_id = lot["lot_id"]

            key = (
                lot["order_symbol"],
                lot["direction"]
            )

            if lot_id in owned:

                continue

            if key in blocked_sides:

                continue

            if key in submitted_sides:

                continue

            accounting = unit_13_lot_accounting(
                lot_id
            )

            remaining = accounting[
                "remaining_quantity"
            ]

            if remaining <= 0:

                continue

            actual_size = sizes.get(
                key,
                Decimal("0")
            )

            if actual_size < attributed[key]:

                result["errors"].append({
                    "lot_id": lot_id,
                    "reason": "POSITION_ATTRIBUTION_MISMATCH",
                    "exchange_size": str(actual_size),
                    "attributed_size": str(attributed[key]),
                })

                continue

            mark = market_inputs["marks"].get(
                lot["market_symbol"]
            )

            if mark is None:

                continue

            atr = market_inputs["atr_values"].get(
                lot["market_symbol"]
            )

            managed = scan_call(
                "UNIT 13 LOT " + lot_id,
                unit_13_manage_position,
                lot,
                mark,
                min(actual_size, remaining),
                config,
                context,
                dynamic_atr=atr
            )

            result["managed"].append(
                managed
            )

            # Conservative same-side serialization:
            # refresh before managing another lot
            # on this exchange symbol and side.

            submitted_sides.add(key)

    return result


# ============================================================
# SCAN 21 - UNIT 14 DIRECT MANAGEMENT
#
# H1 / H2 / R1 / R2 / B1 - B5
#
# USE RECONSTRUCTED UNIT 14 ADAPTER
# ============================================================

def scan_manage_hedges(
    config,
    context,
    positions,
    market_inputs,
    balance
):

    pending_tp = scan_pending_tp_sides(
        context
    )

    # Do not transfer a position while its
    # existing TP order remains unresolved.

    affected_symbols = {
        symbol
        for symbol, direction in pending_tp
    }

    eligible_positions = [

        position

        for position in positions

        if position["symbol"] not in affected_symbols
    ]

        with UNIT13_LOCK:

        hedge_result = scan_call(
            "UNIT 14 MANAGEMENT",
            fresh_unit_14_hybrid_adapter,
            execution_config=config,
            account_context=context,
            positions=eligible_positions,
            contracts=market_inputs["contracts"],
            marks=market_inputs["marks"],
            atr_values=market_inputs["atr_values"]
        )

        monitoring_result = scan_call(
            "UNIT14_MONITORING",
            scan_unit14_monitoring,
            context,
            market_inputs["marks"],
            market_inputs["atr_values"]
        )

        hedge_result["monitoring"] = monitoring_result

        return hedge_result


# ============================================================
# SCAN 22 - UNIT 15 REPORTING HANDOVER
#
# NON-BLOCKING
# INDEPENDENT OF ENTRY SIGNAL
# ============================================================

def scan_reporting(config, context):

    return scan_call(
        "UNIT 15 REPORTING",
        fresh_unit_15_hybrid_adapter,
        config,
        context
    )


# ============================================================
# SCAN 23 - ACTIVE MARKET ANALYSIS
#
# UNITS 3 AND 4
# ============================================================

def scan_entry_market_analysis(config=None):

    global FRESH_RECONSTRUCTION_MARKET_SNAPSHOT
    global FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT

    if config is None:
        config = FRESH_RECONSTRUCTION_CONFIG

    market_call = scan_call(
        "UNIT 3",
        fresh_reconstruction_unit_3
    )

    if not market_call.get("ok"):
        return None, None

    market = market_call.get("result")

    if not isinstance(market, dict):
        return None, None

    FRESH_RECONSTRUCTION_MARKET_SNAPSHOT = market

    analysis_call = scan_call(
        "UNIT 4",
        fresh_reconstruction_unit_4,
        config,
        market
    )

    if not analysis_call.get("ok"):
        return market, None

    analysis = analysis_call.get("result")

    if not isinstance(analysis, dict):
        return market, None

    FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT = analysis

    return market, analysis


# ============================================================
# SCAN 24 - UNIT 5 REGIME CLASSIFICATION
# ============================================================

def scan_unit_5(config, analysis):

    call = scan_call(
        "UNIT 5",
        fresh_reconstruction_unit_5,
        config,
        analysis
    )

    return scan_resolve_result(
        call,
        "FRESH_RECONSTRUCTION_SIGNAL_CANDIDATE"
    )


# ============================================================
# SCAN 25 - UNIT 6 EXECUTION QUALIFICATION
# ============================================================

def scan_unit_6(
    config,
    analysis,
    candidate
):

    call = scan_call(
        "UNIT 6",
        fresh_reconstruction_unit_6,
        config,
        analysis,
        candidate
    )

    return scan_resolve_result(
        call,
        "FRESH_RECONSTRUCTION_EXECUTION_CANDIDATE"
    )


# ============================================================
# SCAN 26 - UNIT 7 POSITION SIZING
# ============================================================

def scan_unit_7(config, candidate):

    call = scan_call(
        "UNIT 7",
        fresh_reconstruction_unit_7,
        config,
        candidate
    )

    return scan_resolve_result(
        call,
        "FRESH_RECONSTRUCTION_SIZING_CANDIDATE"
    )


# ============================================================
# SCAN 27 - UNIT 8 ACCOUNT / CONFIGURATION
#
# RETAIN ENTRY MARGIN ACCEPTANCE
# RETAIN SYMBOL SWITCHING
# RETAIN EXISTING CONFIGURATION CONTROLLERS
# ============================================================

def scan_unit_8(
    config,
    sizing=None,
    market=None
):

    call = scan_call(
        "UNIT 8",
        fresh_reconstruction_unit_8,
        config,
        sizing,
        market
    )

    return scan_resolve_result(
        call,
        "FRESH_RECONSTRUCTION_UNIT_8_RESULT"
    )


# ============================================================
# SCAN 28 - UNIT 9 ENTRY CONFIRMATION
# ============================================================

def scan_unit_9(config, account):

    call = scan_call(
        "UNIT 9",
        fresh_reconstruction_unit_9,
        config,
        account
    )

    return scan_resolve_result(
        call,
        "FRESH_RECONSTRUCTION_UNIT_9_RESULT"
    )


# ============================================================
# SCAN 29 - UNIT 10 EXECUTION READINESS
# ============================================================

def scan_unit_10(config, candidate):

    call = scan_call(
        "UNIT 10",
        fresh_reconstruction_unit_10,
        config,
        candidate
    )

    return scan_resolve_result(
        call,
        "FRESH_RECONSTRUCTION_UNIT_10_RESULT"
    )


# ============================================================
# SCAN 30 - UNIT 11 ORDER PAYLOAD
# ============================================================

def scan_unit_11(config, instruction):

    call = scan_call(
        "UNIT 11",
        fresh_reconstruction_unit_11,
        config,
        instruction
    )

    return scan_resolve_result(
        call,
        "FRESH_RECONSTRUCTION_UNIT_11_RESULT"
    )


# ============================================================
# SCAN 31 - UNFINISHED TRADING FAMILY
#
# AN EXCHANGE ACCOUNT MAY BE TEMPORARILY FLAT
# DURING A HEDGE OR RECOVERY TRANSFER
#
# DO NOT MISTAKE THIS FOR A NEW E0 OPPORTUNITY
# ============================================================

def scan_unfinished_family(context):

    for cycle in unit_14_account_cycles(context):

        accounting = unit_14_cycle_accounting(
            cycle["cycle_id"]
        )

        if accounting["pending_orders"]:

            return True

        if accounting["opposite_remaining"] > 0:

            return True

        if (
            accounting["hedge_closed"]
            > accounting["recovery_opened"]
        ):

            return True

        if (
            accounting["hedge_target"] > 0
            and not cycle["recovery_completed"]
        ):

            return True

        for order in unit_14_backup_orders(
            cycle["cycle_id"]
        ):

            if order["status"] in UNIT14_PENDING:

                return True

    for lot in unit_13_account_lots(
        context["account_id"]
    ):

        if lot["environment"] != context["environment"]:

            continue

        accounting = unit_13_lot_accounting(
            lot["lot_id"]
        )

        if (
            accounting["remaining_quantity"] > 0
            or accounting["pending_orders"]
        ):

            return True

    return False


# ============================================================
# SCAN 32 - NEW E0 EXECUTION PIPELINE
#
# THIS IS THE ONLY SCAN SECTION CONTROLLED
# BY BOT_MODE RUN / PAUSE
# ============================================================

def scan_new_entry(
    config,
    context
):

    result = {
        "status": "MONITORING",
        "unit_5": None,
        "unit_6": None,
        "unit_7": None,
        "unit_8": None,
        "unit_9": None,
        "unit_10": None,
        "unit_11": None,
        "unit_12": None,
    }

    market, analysis = scan_entry_market_analysis(config)

    if market is None or analysis is None:

        result["status"] = (
            "MARKET_ANALYSIS_UNAVAILABLE"
        )

        return result

    candidate = scan_unit_5(
        config,
        analysis
    )

    result["unit_5"] = candidate

    if candidate is None:

        result["status"] = "UNIT_5_UNAVAILABLE"

        return result

    qualified = scan_unit_6(
        config,
        analysis,
        candidate
    )

    result["unit_6"] = qualified

    if qualified is None:

        result["status"] = "UNIT_6_UNAVAILABLE"

        return result

    sizing = scan_unit_7(
        config,
        qualified
    )

    result["unit_7"] = sizing

    if sizing is None:

        result["status"] = "UNIT_7_UNAVAILABLE"

        return result

    account = scan_unit_8(
        config,
        sizing,
        market
    )

    result["unit_8"] = account

    if account is None:

        result["status"] = "UNIT_8_UNAVAILABLE"

        return result

    if not scan_entry_enabled(config):

        result["status"] = "NEW_ENTRY_PAUSED"

        return result

    positions = scan_positions(context)

    if positions:

        result["status"] = (
            "EXISTING_POSITION_MANAGEMENT"
        )

        return result

    if scan_unfinished_family(context):

        result["status"] = (
            "EXISTING_TRADING_FAMILY"
        )

        return result

    confirmation = scan_unit_9(
        config,
        account
    )

    result["unit_9"] = confirmation

    if confirmation is None:

        result["status"] = "UNIT_9_UNAVAILABLE"

        return result

    instruction = scan_unit_10(
        config,
        confirmation
    )

    result["unit_10"] = instruction

    if instruction is None:

        result["status"] = "UNIT_10_UNAVAILABLE"

        return result

    payload = scan_unit_11(
        config,
        instruction
    )

    result["unit_11"] = payload

    if payload is None:

        result["status"] = "UNIT_11_UNAVAILABLE"

        return result

    # Unit 12 remains the sole automated
    # E0 order executor.

    execution = scan_call(
        "UNIT 12 EXECUTION",
        fresh_reconstruction_unit_12,
        config,
        payload
    )

    result["unit_12"] = execution

    if execution["ok"]:

        value = execution["result"]

        if isinstance(value, dict):

            result["status"] = value.get(
                "status",
                "ENTRY_PIPELINE_COMPLETED"
            )

        else:

            result["status"] = (
                "ENTRY_PIPELINE_COMPLETED"
            )

    else:

        result["status"] = "ENTRY_EXECUTION_ERROR"

    return result


# ============================================================
# SCAN 33 - POSITION MANAGEMENT PIPELINE
#
# DOES NOT REQUIRE:
#
# QUALIFIED SIGNAL
# STRUCTURE MODE
# SCALP MODE
# BREAKOUT MODE
# BOT_MODE RUN
# NEW ENTRY MARGIN ACCEPTANCE
# ============================================================

def scan_existing_positions(
    config,
    context
):

    result = {
        "status": "MONITORING",
        "positions": None,
        "market_inputs": None,
        "unit_13": None,
        "unit_14": None,
        "errors": [],
    }

    positions = scan_positions(context)

    result["positions"] = positions

    symbols = scan_required_symbols(
        config,
        context,
        positions
    )

    market_inputs = scan_market_inputs(
        symbols
    )

    result["market_inputs"] = market_inputs

    result["errors"].extend(
        market_inputs["errors"]
    )

    handover = scan_import_entries(
        config,
        context,
        market_inputs["contracts"]
    )

    if not handover["ok"]:

        result["errors"].append(handover)

    # --------------------------------------------------------
    # UNIT 13: TP1 / TP2 / TP3
    # --------------------------------------------------------

    tp_result = scan_call(
        "UNIT 13 MANAGEMENT",
        scan_manage_take_profits,
        config,
        context,
        positions,
        market_inputs
    )

    result["unit_13"] = tp_result

    if not tp_result["ok"]:

        result["errors"].append(tp_result)

    # --------------------------------------------------------
    # REFRESH EXCHANGE POSITIONS AFTER TP MANAGEMENT
    # --------------------------------------------------------

    positions = scan_positions(context)

    # --------------------------------------------------------
    # BALANCE READ IS INDEPENDENT
    #
    # FAILED BALANCE READ DOES NOT AUTOMATICALLY
    # BLOCK CLOSING EXISTING POSITIONS
    # --------------------------------------------------------

    balance_call = scan_call(
        "BALANCE",
        scan_balance,
        context
    )

    balance = (
        balance_call["result"]
        if balance_call["ok"]
        else None
    )

    # --------------------------------------------------------
    # UNIT 14: HEDGE / RECOVERY / BACKUPS
    # --------------------------------------------------------

    hedge_result = scan_manage_hedges(
        config,
        context,
        positions,
        market_inputs,
        balance
    )

    result["unit_14"] = hedge_result

    if not hedge_result["ok"]:

        result["errors"].append(hedge_result)

    result["status"] = (
        "MANAGEMENT_WITH_ERRORS"
        if result["errors"]
        else "MANAGEMENT_COMPLETED"
    )

    return result


# ============================================================
# SCAN 34 - ONE COMPLETE CONTINUOUS SCAN
# ============================================================

# ============================================================
# CONTINUOUS SCAN DIAGNOSTICS
# UNIT 14 MONITORING AND ERROR PROPAGATION
# ============================================================


def scan_collect_errors(result, path="SCAN"):

    errors = []

    if isinstance(result, dict):

        if result.get("ok") is False:

            errors.append({
                "location": path,
                "error": str(
                    result.get("error")
                    or "EXECUTION_FAILED"
                ),
            })

        for key, value in result.items():

            location = f"{path}.{key}"

            if key == "errors" and value:

                errors.append({
                    "location": location,
                    "error": str(value),
                })

            elif key == "error" and value:

                errors.append({
                    "location": location,
                    "error": str(value),
                })

            elif isinstance(value, (dict, list, tuple)):

                errors.extend(
                    scan_collect_errors(
                        value,
                        location,
                    )
                )

    elif isinstance(result, (list, tuple)):

        for index, value in enumerate(result):

            errors.extend(
                scan_collect_errors(
                    value,
                    f"{path}[{index}]",
                )
            )

    unique = {}

    for item in errors:

        identity = (
            item["location"],
            item["error"],
        )

        unique[identity] = item

    return list(unique.values())


def scan_completion_status(result):

    errors = scan_collect_errors(result)

    if result.get("ok") is False:

        status = "FAILED"

    elif errors:

        status = "COMPLETED_WITH_ERRORS"

    else:

        status = "COMPLETED"

    return status, errors


def scan_unit14_monitoring(
    context,
    marks=None,
    atr_values=None,
):

    cycles = unit_14_account_cycles(context)

    active_cycles = 0

    for cycle in cycles:

        if not unit_14_cycle_requires_management(
            cycle
        ):
            continue

        active_cycles += 1

        cycle_id = cycle["cycle_id"]

        symbol = cycle["market_symbol"]

        direction = cycle["direction"]

        mark = unit_14_current_mark(
            symbol,
            marks,
        )

        atr = unit_14_current_atr(
            symbol,
            atr_values,
        )

        references = unit_14_atr_references(
            cycle["original_entry"],
            cycle["adverse_peak"],
            atr,
            direction,
        )

        accounting = unit_14_cycle_accounting(
            cycle_id
        )

        log(
            "UNIT 14 CYCLE ID = "
            f"{cycle_id}"
        )

        log(
            "UNIT 14 MARKET SYMBOL = "
            f"{symbol}"
        )

        log(
            "UNIT 14 DIRECTION = "
            f"{direction}"
        )

        log(
            "UNIT 14 ORIGINAL ENTRY = "
            f"{cycle['original_entry']}"
        )

        log(
            f"UNIT 14 MARK PRICE = {mark}"
        )

        log(
            f"UNIT 14 DYNAMIC ATR = {atr}"
        )

        log(
            "UNIT 14 ADVERSE PEAK = "
            f"{cycle['adverse_peak']}"
        )

        for stage in ("H1", "H2", "R1", "R2"):

            trigger = references.get(stage)

            if trigger is None:

                trigger = references.get(
                    f"{stage.lower()}_trigger"
                )

            if trigger is None:

                log(
                    f"UNIT 14 {stage} "
                    "TRIGGER = UNAVAILABLE"
                )

                continue

            reached = unit_14_trigger_reached(
                stage,
                direction,
                mark,
                trigger,
            )

            log(
                f"UNIT 14 {stage} "
                f"TRIGGER = {trigger}"
            )

            log(
                f"UNIT 14 {stage} "
                f"REACHED = {reached}"
            )

        for key in (
            "hedge_closed",
            "hedge_opened",
            "recovery_closed",
            "recovery_opened",
            "original_remaining",
            "opposite_remaining",
            "hedge_complete",
            "recovery_complete",
        ):

            log(
                f"UNIT 14 {key.upper()} = "
                f"{accounting.get(key)}"
            )

        log(
            "UNIT 14 PHASE = "
            f"{cycle.get('phase')}"
        )

        log(
            "UNIT 14 STATUS = MONITORING"
        )

    log(
        "UNIT 14 ACTIVE CYCLES = "
        f"{active_cycles}"
    )

    return {
        "active_cycles": active_cycles,
        "status": (
            "MONITORING"
            if active_cycles
            else "NO_ACTIVE_HEDGE_CYCLE"
        ),
    }
def scan_one_cycle():

    global SCAN_SEQUENCE

    global SCAN_LAST_RESULT

    started = time.monotonic()

    with SCAN_LOCK:

        SCAN_SEQUENCE += 1

        result = {
            "version": SCAN_VERSION,
            "sequence": SCAN_SEQUENCE,
            "status": "RUNNING",
            "configuration": None,
            "management": None,
            "entry": None,
            "reporting": None,
            "errors": [],
        }

        # ----------------------------------------------------
        # CONFIGURATION
        # ----------------------------------------------------

        config = scan_configuration()

        result["configuration"] = {
            "market_symbol": config.get("market_symbol"),
            "order_symbol": config.get("order_symbol"),
            "bot_mode": scan_bot_mode(config),
            "environment": config.get(
                "execution_environment"
            ),
        }

        scan_log_change(
            "BOT_MODE",
            scan_bot_mode(config)
        )

        scan_log_change(
            "ACTIVE MARKET SYMBOL",
            config.get("market_symbol")
        )

        scan_log_change(
            "ACTIVE ORDER SYMBOL",
            config.get("order_symbol")
        )

        context = scan_account_context(
            config
        )

        # ----------------------------------------------------
        # REPORTING STARTS INDEPENDENTLY
        # ----------------------------------------------------

        result["reporting"] = scan_reporting(
            config,
            context
        )

        # ----------------------------------------------------
        # RECONCILE CONFIRMED ENTRY ORDERS
        # ----------------------------------------------------

        reconciliation = scan_reconcile_entries(
            context
        )

        if not reconciliation["ok"]:

            result["errors"].append(
                reconciliation
            )

        # ----------------------------------------------------
        # EXISTING POSITION MANAGEMENT FIRST
        # ----------------------------------------------------

        management = scan_call(
            "POSITION MANAGEMENT",
            scan_existing_positions,
            config,
            context
        )

        result["management"] = management

        if not management["ok"]:

            result["errors"].append(
                management
            )

        # ----------------------------------------------------
        # NEW ENTRY PIPELINE
        #
        # CONFIGURATION PROCESSING REMAINS ACTIVE
        # EVEN IF BOT_MODE = PAUSE
        # ----------------------------------------------------

        if management["ok"] and reconciliation["ok"]:

            entry = scan_call(
                "ENTRY PIPELINE",
                scan_new_entry,
                config,
                context
            )

            result["entry"] = entry

            if not entry["ok"]:

                result["errors"].append(
                    entry
                )

        else:

            result["entry"] = {
                "ok": False,
                "status": "ACCOUNT_MANAGEMENT_UNRESOLVED",
            }
                final_status, execution_errors = (
            scan_completion_status(result)
        )

        result["status"] = final_status

        result["execution_errors"] = (
            execution_errors
        )

        result["execution_error_count"] = (
            len(execution_errors)
        )

        for item in execution_errors:

            log(
                "SCAN EXECUTION ERROR LOCATION = "
                f"{item['location']}"
            )

            log(
                "SCAN EXECUTION ERROR DETAILS = "
                f"{item['error']}"
            )
        # ----------------------------------------------------
        # FINAL SCAN STATUS
        # ----------------------------------------------------

        result["elapsed_seconds"] = round(
            time.monotonic() - started,
            3
        )

        result["status"] = (
            "COMPLETED_WITH_ERRORS"
            if result["errors"]
            else "COMPLETED"
        )

        result["continues"] = True

        SCAN_LAST_RESULT = result

        scan_log(
            "SEQUENCE = " + str(SCAN_SEQUENCE)
        )

        scan_log(
            "FINAL STATUS = " + result["status"]
        )

        scan_log(
            "ELAPSED SECONDS = "
            + str(result["elapsed_seconds"])
        )

        scan_log(
            "CONTINUES = TRUE"
        )

        return result


# ============================================================
# SCAN 35 - CONTINUOUS SUPERVISOR
#
# NO GLOBAL VALIDATION PASS REQUIRED
# NO STARTUP TEST CONTROLS TRADING
# ============================================================

def scan_forever():

    global SCAN_RUNNING

    with SCAN_LOCK:

        if SCAN_RUNNING:

            return

        SCAN_RUNNING = True

        SCAN_STOP_EVENT.clear()

    scan_log(
        "CONTINUOUS CONTROLLER " + SCAN_VERSION
    )

    scan_log(
        "INTERVAL SECONDS = "
        + str(SCAN_INTERVAL_SECONDS)
    )

    scan_log(
        "INDEPENDENT POSITION MANAGEMENT = ENABLED"
    )

    scan_log(
        "UNIT 13 TP1 TP2 TP3 = CONNECTED"
    )

    scan_log(
        "UNIT 14 H1 H2 R1 R2 = CONNECTED"
    )

    scan_log(
        "UNIT 14 B1 B2 B3 B4 B5 = CONNECTED"
    )

    scan_log(
        "UNIT 15 REPORTING = CONNECTED"
    )

    scan_log(
        "MANAGEMENT INDEPENDENT OF BOT_MODE"
    )

    try:

        while not SCAN_STOP_EVENT.is_set():

            started = time.monotonic()

            try:

                scan_one_cycle()

            except Exception as exc:

                scan_log(
                    "SUPERVISOR ERROR = "
                    + type(exc).__name__
                    + ": "
                    + str(exc)
                )

                traceback.print_exc()

            elapsed = (
                time.monotonic() - started
            )

            delay = max(
                0.25,
                SCAN_INTERVAL_SECONDS - elapsed
            )

            SCAN_STOP_EVENT.wait(delay)

    finally:

        SCAN_RUNNING = False

        scan_log(
            "CONTINUOUS CONTROLLER STOPPED"
        )


# ============================================================
# SCAN 36 - CONTROLLED SHUTDOWN
# ============================================================

def scan_stop():

    SCAN_STOP_EVENT.set()

    return {
        "status": "STOP_REQUESTED"
    }


# ============================================================
# SCAN 37 - READ ONLY SUPERVISOR STATUS
# ============================================================

def scan_status():

    return {
        "version": SCAN_VERSION,
        "running": SCAN_RUNNING,
        "sequence": SCAN_SEQUENCE,
        "interval_seconds": SCAN_INTERVAL_SECONDS,
        "last_result": SCAN_LAST_RESULT,
    }


# ============================================================
# SCAN 38 - FINAL CONTINUOUS SCAN INITIALIZATION
#
# DO NOT START THE BLOCKING LOOP BEFORE
# THE MANUAL DEMO CONTROLLER IS DEFINED
# ============================================================

FRESH_CONTINUOUS_SCAN_READY = True

FRESH_CONTINUOUS_SCAN_RESULT = {
    "version": SCAN_VERSION,
    "status": "INITIALIZED",
    "supervisor_running": False,
    "unit_13_connected": True,
    "unit_14_connected": True,
    "unit_15_connected": True,
    "management_independent_of_bot_mode": True,
}

scan_log(
    "CONTINUOUS SCAN INITIALIZED"
)

scan_log(
    "AWAITING FINAL APPLICATION STARTUP"
)


# ============================================================
# END COMPLETE CONTINUOUS SCAN V9
# ============================================================


# ============================================================
# WEEX MANUAL DEMO POSITION CONTROLLER
# VERSION V3 LEAN INDEPENDENT
# COMPLETE REPLACEMENT
# ZERO INDENTATION
# ============================================================

DPC_VERSION = "V3_LEAN_INDEPENDENT"

DPC_DB_PATH = "/var/data/manual_demo_v3.sqlite3"

DPC_LOCK = UNIT13_LOCK

DPC_LAST_RESULT = {}

DPC_LAST_LOG = None

DPC_PENDING = (
    "SUBMITTING",
    "ACK_UNKNOWN",
    "ACKNOWLEDGED",
    "PARTIALLY_FILLED",
)

DPC_COMMANDS = (
    "OFF",
    "INSPECT",
    "STATUS",
    "OPEN_LONG",
    "OPEN_SHORT",
    "CLOSE_LONG",
    "CLOSE_SHORT",
    "CLOSE_ALL",
)


# ============================================================
# DPC 01 - SETTINGS
# ============================================================

def dpc_setting(name, default=""):

    return str(
        os.getenv(name, default)
    ).strip()


def dpc_settings():

    return {
        "command": dpc_setting(
            "DEMO_POSITION_CONTROL",
            "OFF"
        ).upper(),

        "armed": dpc_setting(
            "DEMO_CONTROL_ARM",
            "NO"
        ).upper() == "YES",

        "command_id": dpc_setting(
            "DEMO_CONTROL_COMMAND_ID",
            ""
        ),

        "margin": dpc_setting(
            "DEMO_CONTROL_MARGIN_USDT",
            ""
        ),

        "quantity": dpc_setting(
            "DEMO_CONTROL_QUANTITY",
            ""
        ),
    }


# ============================================================
# DPC 02 - DATABASE
# ============================================================

@contextmanager
def dpc_db():

    os.makedirs(
        os.path.dirname(DPC_DB_PATH),
        exist_ok=True
    )

    db = sqlite3.connect(
        DPC_DB_PATH,
        timeout=30
    )

    db.row_factory = sqlite3.Row

    db.execute(
        "PRAGMA busy_timeout = 30000"
    )

    try:

        yield db

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()


def dpc_initialize_database():

    with dpc_db() as db:

        db.execute("""

            CREATE TABLE IF NOT EXISTS manual_orders (

                client_id TEXT PRIMARY KEY,

                command_id TEXT NOT NULL,

                account_id TEXT NOT NULL,

                environment TEXT NOT NULL,

                market_symbol TEXT NOT NULL,

                order_symbol TEXT NOT NULL,

                direction TEXT NOT NULL,

                action TEXT NOT NULL,

                requested_qty TEXT NOT NULL,

                filled_qty TEXT NOT NULL DEFAULT '0',

                average_fill_price TEXT,

                leverage TEXT NOT NULL,

                exchange_order_id TEXT,

                status TEXT NOT NULL,

                reason TEXT,

                response TEXT,

                registered_lot_id TEXT,

                created_at INTEGER NOT NULL,

                updated_at INTEGER NOT NULL,

                UNIQUE (
                    account_id,
                    command_id,
                    direction
                )
            )

        """)

        db.execute("""

            CREATE INDEX IF NOT EXISTS
                dpc_account_status

            ON manual_orders (
                account_id,
                status
            )

        """)


# ============================================================
# DPC 03 - DECIMAL FOUNDATION
# ============================================================

def dpc_decimal(value):

    result = Decimal(str(value))

    if not result.is_finite():

        raise ValueError(
            "INVALID MANUAL DECIMAL"
        )

    return result


def dpc_amount(value):

    return format(
        dpc_decimal(value),
        "f"
    )


# ============================================================
# DPC 04 - DEMO ACCOUNT CONTEXT
#
# MANUAL DEMO CONTROLLER NEVER USES
# LIVE ORDER ENDPOINTS
# ============================================================

def dpc_context(config):

    context = unit_8_account_context(
        config
    )

    if context["environment"] != "DEMO":

        raise RuntimeError(
            "MANUAL DEMO REQUIRES DEMO ENVIRONMENT"
        )

    if not render_bool(
        "DEMO_API_CREDENTIALS_ENABLED",
        True
    ):

        raise RuntimeError(
            "MANUAL DEMO REQUIRES DEMO CREDENTIALS"
        )

    return context


# ============================================================
# DPC 05 - ACTIVE SYMBOL
# ============================================================

def dpc_symbol_pair(config):

    market_symbol = str(
        config["market_symbol"]
    ).upper()

    order_symbol = (
        config.get("order_symbol")
        or config.get("demo_order_symbol")
    )

    if not order_symbol:

        raise RuntimeError(
            "ACTIVE DEMO ORDER SYMBOL MISSING"
        )

    return {
        "market_symbol": market_symbol,
        "order_symbol": str(order_symbol).upper(),
    }


# ============================================================
# DPC 06 - DETERMINISTIC CLIENT ORDER ID
#
# SAME COMMAND ID CANNOT REPEATEDLY
# OPEN OR CLOSE POSITIONS
# ============================================================

def dpc_client_id(
    context,
    command_id,
    direction
):

    identity = json.dumps(
        [
            context["account_id"],
            str(command_id),
            direction,
        ],
        separators=(",", ":")
    )

    return "DPC" + hashlib.sha256(
        identity.encode("utf-8")
    ).hexdigest()[:29]


# ============================================================
# DPC 07 - MANUAL ORDER DISCOVERY
# ============================================================

def dpc_get_order(client_id):

    with dpc_db() as db:

        row = db.execute("""

            SELECT *

            FROM manual_orders

            WHERE client_id = ?

        """, (
            client_id,
        )).fetchone()

    return dict(row) if row else None


def dpc_account_orders(context):

    with dpc_db() as db:

        rows = db.execute("""

            SELECT *

            FROM manual_orders

            WHERE account_id = ?

            AND environment = ?

            ORDER BY created_at, rowid

        """, (
            context["account_id"],
            context["environment"]
        )).fetchall()

    return [
        dict(row)
        for row in rows
    ]


def dpc_pending_orders(context):

    return [

        order

        for order in dpc_account_orders(context)

        if order["status"] in DPC_PENDING
    ]


# ============================================================
# DPC 08 - CLAIM MANUAL ORDER
# ============================================================

def dpc_claim_order(
    context,
    pair,
    command_id,
    direction,
    action,
    quantity,
    leverage
):

    client_id = dpc_client_id(
        context,
        command_id,
        direction
    )

    now = int(time.time())

    with dpc_db() as db:

        cursor = db.execute("""

            INSERT OR IGNORE INTO manual_orders (

                client_id,
                command_id,
                account_id,
                environment,
                market_symbol,
                order_symbol,
                direction,
                action,
                requested_qty,
                leverage,
                status,
                created_at,
                updated_at

            )

            VALUES (

                ?, ?, ?, ?, ?, ?, ?, ?,
                ?, ?, 'SUBMITTING', ?, ?

            )

        """, (

            client_id,

            command_id,

            context["account_id"],

            context["environment"],

            pair["market_symbol"],

            pair["order_symbol"],

            direction,

            action,

            dpc_amount(quantity),

            dpc_amount(leverage),

            now,

            now
        ))

        created = cursor.rowcount == 1

    return client_id, created


# ============================================================
# DPC 09 - PERSIST EXCHANGE RESULT
# ============================================================

def dpc_update_order(
    client_id,
    status,
    filled=None,
    average_price=None,
    exchange_order_id=None,
    reason=None,
    response=None
):

    with dpc_db() as db:

        row = db.execute("""

            SELECT *

            FROM manual_orders

            WHERE client_id = ?

        """, (
            client_id,
        )).fetchone()

        if row is None:

            raise RuntimeError(
                "MANUAL ORDER NOT FOUND"
            )

        previous = dpc_decimal(
            row["filled_qty"]
        )

        quantity = previous

        if filled is not None:

            quantity = max(
                previous,
                dpc_decimal(filled)
            )

        requested = dpc_decimal(
            row["requested_qty"]
        )

        if quantity > requested:

            raise RuntimeError(
                "MANUAL FILL EXCEEDS REQUEST"
            )

        price = row["average_fill_price"]

        if quantity > previous:

            price = (
                dpc_amount(average_price)
                if average_price is not None
                else None
            )

        elif average_price is not None:

            price = dpc_amount(
                average_price
            )

        if row["status"] == "FILLED":

            status = "FILLED"

        db.execute("""

            UPDATE manual_orders

            SET

                status = ?,

                filled_qty = ?,

                average_fill_price = ?,

                exchange_order_id = COALESCE(
                    ?,
                    exchange_order_id
                ),

                reason = ?,

                response = COALESCE(
                    ?,
                    response
                ),

                updated_at = ?

            WHERE client_id = ?

        """, (

            status,

            dpc_amount(quantity),

            price,

            exchange_order_id,

            reason,

            json.dumps(
                response,
                default=str
            ) if response is not None else None,

            int(time.time()),

            client_id
        ))

    return dpc_get_order(client_id)


# ============================================================
# DPC 10 - DIRECT ORDER PAYLOAD
# ============================================================

def dpc_payload(order):

    direction = order["direction"]

    action = order["action"]

    if direction == "LONG":

        side = (
            "BUY"
            if action == "OPEN"
            else "SELL"
        )

    else:

        side = (
            "SELL"
            if action == "OPEN"
            else "BUY"
        )

    return {
        "symbol": order["order_symbol"],
        "side": side,
        "positionSide": direction,
        "type": "MARKET",
        "quantity": order["requested_qty"],
        "newClientOrderId": order["client_id"],
    }


# ============================================================
# DPC 11 - FRESH EXCHANGE POSITIONS
# ============================================================

def dpc_positions(context):

    result = unit_8_account_positions(
        context
    )

    if not result.get("positions_verified"):

        raise RuntimeError(
            "MANUAL POSITION DATA UNAVAILABLE"
        )

    return result["open_positions"]


def dpc_position_size(
    positions,
    symbol,
    direction
):

    total = Decimal("0")

    for position in positions:

        side = str(
            position.get("positionSide")
            or position.get("side")
            or ""
        ).upper()

        if position["symbol"] != symbol:

            continue

        if side != direction:

            continue

        total += abs(
            dpc_decimal(
                position.get(
                    "current_size",
                    position.get("size", "0")
                )
            )
        )

    return total


# ============================================================
# DPC 12 - MANUAL POSITION INSPECTION
# ============================================================

def dpc_inspect(config, context):

    pair = dpc_symbol_pair(config)

    positions = dpc_positions(context)

    balance = unit_8_account_balance(
        context
    )

    result = {
        "status": "INSPECTED",

        "market_symbol":
            pair["market_symbol"],

        "order_symbol":
            pair["order_symbol"],

        "available_balance":
            str(balance["available_balance"]),

        "long_quantity":
            dpc_amount(
                dpc_position_size(
                    positions,
                    pair["order_symbol"],
                    "LONG"
                )
            ),

        "short_quantity":
            dpc_amount(
                dpc_position_size(
                    positions,
                    pair["order_symbol"],
                    "SHORT"
                )
            ),

        "long_leverage":
            str(render_leverage("LONG")),

        "short_leverage":
            str(render_leverage("SHORT")),

        "account_position_count":
            len(positions),

        "pending_manual_orders":
            len(dpc_pending_orders(context)),
    }

    return result


# ============================================================
# DPC 13 - MANUAL OPENING QUANTITY
#
# REUSE UNIT 7 SIZING
# REUSE UNIT 8 CONTRACT SPECIFICATIONS
# ============================================================

def dpc_open_quantity(
    config,
    context,
    pair,
    direction,
    settings
):

    contract = unit_8_contract_specifications(
        pair["market_symbol"]
    )

    mark = dpc_decimal(
        weex_mark_price(
            pair["market_symbol"]
        )["price"]
    )

    leverage = render_leverage(
        direction
    )

    strategy = config.get(
        "strategy",
        {}
    )

    margin_text = (
        settings["margin"]
        or strategy.get("initial_fixed_usdt")
        or "0"
    )

    margin = dpc_decimal(
        margin_text
    )

    if settings["quantity"]:

        quantity = unit_13_floor(

            dpc_decimal(
                settings["quantity"]
            ),

            contract["quantity_step"]
        )

    else:

        if margin <= 0:

            raise ValueError(
                "MANUAL ENTRY MARGIN REQUIRED"
            )

        sizing = unit_7_calculate_quantity(

            margin_usdt=margin,

            leverage=leverage,

            mark_price=mark,

            quantity_step=contract["quantity_step"],

            minimum_quantity=contract["minimum_quantity"],

            contract_multiplier=contract["contract_multiplier"],

            minimum_notional=contract.get(
                "minimum_notional",
                0
            ),

            symmetrical=True
        )

        quantity = dpc_decimal(
            sizing["quantity"]
        )

    if quantity < dpc_decimal(
        contract["minimum_quantity"]
    ):

        raise ValueError(
            "MANUAL QUANTITY BELOW EXCHANGE MINIMUM"
        )

    return quantity, leverage


# ============================================================
# DPC 14 - MANUAL CLOSING QUANTITY
#
# NEVER CLOSE MORE THAN CURRENT
# EXCHANGE POSITION SIZE
# ============================================================

def dpc_close_quantity(
    pair,
    context,
    direction,
    settings
):

    positions = dpc_positions(context)

    available = dpc_position_size(
        positions,
        pair["order_symbol"],
        direction
    )

    if available <= 0:

        return Decimal("0")

    contract = unit_8_contract_specifications(
        pair["market_symbol"]
    )

    requested = available

    if settings["quantity"]:

        requested = min(

            available,

            dpc_decimal(
                settings["quantity"]
            )
        )

    return unit_13_floor(

        requested,

        contract["quantity_step"]
    )


# ============================================================
# DPC 15 - ORDER RECONCILIATION
#
# NEVER ASSUME HTTP ACKNOWLEDGEMENT
# MEANS ORDER FILLED
# ============================================================

def dpc_reconcile_order(
    order,
    context
):

    history = unit_12_order_history(
        order["order_symbol"],
        context
    )

    record = unit_12_find_history_order(
        order,
        history
    )

    if record is None:

        if order["status"] == "SUBMITTING":

            return dpc_update_order(
                order["client_id"],
                "ACK_UNKNOWN"
            )

        return order

    details = unit_12_fill_details(
        record
    )

    # Unit 12 fill interface:
    # confirmed quantity and average price.

    if isinstance(details, dict):

        filled = details.get(
            "filled_qty",
            details.get("filled_quantity", "0")
        )

        average = details.get(
            "average_fill_price",
            details.get("average_price")
        )

    else:

        filled, average = details

    filled = dpc_decimal(filled)

    exchange_status = str(
        record.get("status", "")
    ).upper()

    requested = dpc_decimal(
        order["requested_qty"]
    )

    if filled >= requested:

        status = "FILLED"

    elif exchange_status in (
        "CANCELED",
        "CANCELLED",
        "EXPIRED",
        "FILLED"
    ):

        status = "CANCELED"

    elif exchange_status == "REJECTED":

        status = (
            "CANCELED"
            if filled > 0
            else "REJECTED"
        )

    elif filled > 0:

        status = "PARTIALLY_FILLED"

    else:

        status = "ACKNOWLEDGED"

    return dpc_update_order(

        order["client_id"],

        status,

        filled=filled,

        average_price=average,

        exchange_order_id=record.get(
            "orderId"
        ),

        response=record
    )


# ============================================================
# DPC 16 - DIRECT MANUAL ORDER SUBMISSION
#
# USE UNIT 12 EXCHANGE EXECUTION FOUNDATION
# ============================================================

def dpc_submit_order(
    client_id,
    context
):

    if context["environment"] != "DEMO":

        raise RuntimeError(
            "MANUAL DEMO ENVIRONMENT REQUIRED"
        )

    order = dpc_get_order(
        client_id
    )

    if order["status"] != "SUBMITTING":

        return order

    payload = dpc_payload(order)

    try:

        http_status, response = (
            unit_12_submit_order(
                payload,
                context
            )
        )

        details = unit_12_response_details(
            http_status,
            response
        )

        order = dpc_update_order(

            client_id,

            details["status"],

            exchange_order_id=details.get(
                "exchange_order_id"
            ),

            reason=details.get("reason"),

            response=response
        )

    except Exception as exc:

        order = dpc_update_order(

            client_id,

            "ACK_UNKNOWN",

            reason=str(exc)
        )

    if order["status"] != "REJECTED":

        try:

            order = dpc_reconcile_order(
                order,
                context
            )

        except Exception as exc:

            log(
                "DPC RECONCILIATION ERROR = "
                + str(exc)
            )

    return order


# ============================================================
# DPC 17 - INDEPENDENT MANUAL E0 HANDOVER
#
# CONFIRMED MANUAL OPENING BECOMES
# A NORMAL UNIT 13 E0 VIRTUAL POSITION
# ============================================================

def dpc_register_opening(
    order,
    config
):

    if order["action"] != "OPEN":

        return None

    if order["status"] not in (
        "FILLED",
        "CANCELED"
    ):

        return None

    if dpc_decimal(
        order["filled_qty"]
    ) <= 0:

        return None

    if not order["average_fill_price"]:

        return None

    contract = unit_8_contract_specifications(
        order["market_symbol"]
    )

    transaction = {
        "virtual_position_id":
            order["client_id"],

        "entry_type":
            "E0",

        "account_id":
            order["account_id"],

        "execution_environment":
            order["environment"],

        "market_symbol":
            order["market_symbol"],

        "order_symbol":
            order["order_symbol"],

        "direction":
            order["direction"],

        "confirmed_quantity":
            order["filled_qty"],

        "entry_price":
            order["average_fill_price"],

        "leverage":
            order["leverage"],

        "created_at":
            order["created_at"],

        "source":
            "MANUAL_DEMO",
    }

    unit_13_register_position(

        transaction,

        contract,

        config
    )

    with dpc_db() as db:

        db.execute("""

            UPDATE manual_orders

            SET

                registered_lot_id = ?,

                updated_at = ?

            WHERE client_id = ?

        """, (

            order["client_id"],

            int(time.time()),

            order["client_id"]
        ))

    return order["client_id"]


# ============================================================
# DPC 18 - MANUAL CLOSE OWNERSHIP
#
# INITIAL IMPLEMENTATION:
# MANUAL DIRECT CLOSE IS FOR UNMANAGED
# EXCHANGE POSITIONS ONLY
#
# MANAGED POSITIONS REQUIRE ACCOUNTING
# HANDOVER TO UNITS 13 AND 14
# ============================================================

def dpc_managed_quantity(
    context,
    symbol,
    direction
):

    total = Decimal("0")

    for lot in unit_13_account_lots(
        context["account_id"]
    ):

        if lot["environment"] != context["environment"]:

            continue

        if lot["order_symbol"] != symbol:

            continue

        if lot["direction"] != direction:

            continue

        accounting = unit_13_lot_accounting(
            lot["lot_id"]
        )

        total += accounting["remaining_quantity"]

    for cycle in unit_14_account_cycles(
        context
    ):

        if cycle["order_symbol"] != symbol:

            continue

        opposite = (
            "SHORT"
            if cycle["direction"] == "LONG"
            else "LONG"
        )

        if opposite != direction:

            continue

        accounting = unit_14_cycle_accounting(
            cycle["cycle_id"]
        )

        total += accounting["opposite_remaining"]

    return total


# ============================================================
# DPC 19 - RECONCILE ALL MANUAL TRANSACTIONS
#
# RUN EVEN WHEN MANUAL CONTROL IS OFF
# ============================================================

def dpc_reconcile_pending(
    config,
    context
):

    results = []

    for order in dpc_account_orders(
        context
    ):

        needs_reconciliation = (

            order["status"] in DPC_PENDING

            or (
                dpc_decimal(order["filled_qty"]) > 0
                and not order["average_fill_price"]
            )
        )

        try:

            if needs_reconciliation:

                order = dpc_reconcile_order(
                    order,
                    context
                )

            if (
                order["action"] == "OPEN"
                and not order["registered_lot_id"]
            ):

                dpc_register_opening(
                    order,
                    config
                )

            results.append(order)

        except Exception as exc:

            results.append({
                "client_id": order["client_id"],
                "status": "RECONCILIATION_ERROR",
                "error": str(exc),
            })

    return results


# ============================================================
# DPC 20 - EXECUTE MANUAL COMMAND
# ============================================================

def dpc_execute(
    config,
    context,
    settings,
    direction,
    action
):

    pair = dpc_symbol_pair(config)

    command_id = settings["command_id"]

    client_id = dpc_client_id(
        context,
        command_id,
        direction
    )

    previous = dpc_get_order(
        client_id
    )

    if previous is not None:

        return previous

    if dpc_pending_orders(context):

        return {
            "status": "MANUAL_ORDER_PENDING"
        }

    if action == "OPEN":

        if dpc_positions(context):

            return {
                "status": "EXISTING_POSITION"
            }

        if scan_unfinished_family(context):

            return {
                "status": "EXISTING_TRADING_FAMILY"
            }

        if unit_12_unresolved_orders(
            context["account_id"]
        ):

            return {
                "status": "ENTRY_ORDER_PENDING"
            }

        quantity, leverage = (
            dpc_open_quantity(
                config,
                context,
                pair,
                direction,
                settings
            )
        )

    else:

        quantity = dpc_close_quantity(

            pair,

            context,

            direction,

            settings
        )

        if quantity <= 0:

            return {
                "status": "NO_POSITION"
            }

        managed = dpc_managed_quantity(

            context,

            pair["order_symbol"],

            direction
        )

        if managed > 0:

            return {
                "status": "MANAGED_CLOSE_HANDOVER_REQUIRED",
                "managed_quantity": str(managed),
            }

        leverage = render_leverage(
            direction
        )

    client_id, created = dpc_claim_order(

        context,

        pair,

        command_id,

        direction,

        action,

        quantity,

        leverage
    )

    if not created:

        return dpc_get_order(
            client_id
        )

    result = dpc_submit_order(
        client_id,
        context
    )

    if action == "OPEN":

        dpc_register_opening(
            result,
            config
        )

    return result


# ============================================================
# DPC 21 - MAIN MANUAL COMMAND PROCESSOR
# ============================================================

def dpc_process(
    config=None,
    context=None
):

    global DPC_LAST_RESULT

    global DPC_LAST_LOG

    if config is None:

        config = scan_configuration()

    settings = dpc_settings()

    command = settings["command"]

    if config.get(
        "execution_environment"
    ) != "DEMO":

        return {
            "status": "DEMO_CONTROLLER_INACTIVE"
        }

    context = dpc_context(
        config
    )

    with DPC_LOCK:

        dpc_reconcile_pending(
            config,
            context
        )

        if command == "OFF":

            result = {
                "status": "OFF"
            }

        elif command in (
            "INSPECT",
            "STATUS"
        ):

            result = dpc_inspect(
                config,
                context
            )

        elif command not in DPC_COMMANDS:

            result = {
                "status": "UNKNOWN_COMMAND"
            }

        elif not settings["armed"]:

            result = {
                "status": "NOT_ARMED"
            }

        elif not settings["command_id"]:

            result = {
                "status": "COMMAND_ID_REQUIRED"
            }

        elif command == "CLOSE_ALL":

            result = {
                "status": "CLOSE_ALL_PROCESSED",

                "LONG": dpc_execute(
                    config,
                    context,
                    settings,
                    "LONG",
                    "CLOSE"
                ),

                "SHORT": dpc_execute(
                    config,
                    context,
                    settings,
                    "SHORT",
                    "CLOSE"
                ),
            }

        else:

            action, direction = command.split(
                "_",
                1
            )

            result = dpc_execute(

                config,

                context,

                settings,

                direction,

                action
            )

        DPC_LAST_RESULT = result

        message = json.dumps(
            result,
            default=str,
            sort_keys=True
        )

        if message != DPC_LAST_LOG:

            DPC_LAST_LOG = message

            log(
                "DEMO CONTROL RESULT = "
                + message
            )

        return result


# ============================================================
# DPC 22 - CONTINUOUS SCAN INTEGRATION
#
# PRESERVE ORIGINAL V9 SCAN
# ADD MANUAL COMMAND PROCESSING BEFORE
# AUTOMATED POSITION MANAGEMENT
# ============================================================

DPC_ORIGINAL_SCAN_ONE_CYCLE = scan_one_cycle


def scan_one_cycle():

    with SCAN_LOCK:

        config = scan_configuration()

        manual_result = scan_call(

            "MANUAL DEMO CONTROLLER",

            dpc_process,

            config
        )

        result = DPC_ORIGINAL_SCAN_ONE_CYCLE()

        result["manual_demo"] = manual_result

        return result


# ============================================================
# DPC 23 - MANUAL CONTROLLER STATUS
# ============================================================

def dpc_status():

    return {
        "version": DPC_VERSION,

        "command":
            dpc_setting(
                "DEMO_POSITION_CONTROL",
                "OFF"
            ),

        "last_result":
            DPC_LAST_RESULT,

        "demo_only":
            True,

        "bot_mode_dependency":
            False,
    }


# ============================================================
# DPC 24 - INITIALIZATION
# ============================================================

FRESH_MANUAL_DEMO_CONTROLLER_READY = False

try:

    dpc_initialize_database()

    FRESH_MANUAL_DEMO_CONTROLLER_READY = True

    log(
        "DEMO CONTROLLER VERSION = "
        + DPC_VERSION
    )

    log(
        "DEMO CONTROLLER DATABASE = "
        + DPC_DB_PATH
    )

    log(
        "DEMO CONTROLLER INITIALIZED"
    )

except Exception as exc:

    log(
        "DEMO CONTROLLER INITIALIZATION ERROR = "
        + str(exc)
    )


# ============================================================
# END COMPLETE MANUAL DEMO CONTROLLER V3
# ============================================================


# ============================================================
# FINAL APPLICATION STARTUP
#
# ALL 15 UNITS DEFINED
# CONTINUOUS SCAN DEFINED
# MANUAL DEMO CONTROLLER DEFINED
# SINGLE SUPERVISOR ACTIVATION
# ============================================================

def main():

    log(
        "WEEX RECONSTRUCTED APPLICATION STARTING"
    )

    log(
        "CONTINUOUS SCAN VERSION = "
        + SCAN_VERSION
    )

    log(
        "MANUAL CONTROLLER VERSION = "
        + DPC_VERSION
    )

    try:

        scan_forever()

    except KeyboardInterrupt:

        log(
            "APPLICATION SHUTDOWN REQUESTED"
        )

    finally:

        scan_stop()

        try:

            unit15_stop_worker()

        except Exception as exc:

            log(
                "REPORTING SHUTDOWN ERROR = "
                + str(exc)
            )


if __name__ == "__main__":

    main()


# ============================================================
# END COMPLETE RECONSTRUCTED MAIN.PY
# ============================================================
