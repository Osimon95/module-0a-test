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
