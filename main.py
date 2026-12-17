
# ============================================================
# WEEX BOT - COMPLETE UNIT 1
# LEAN RECONSTRUCTION - 37278 MODEL BASELINE
# RUNTIME FOUNDATION
# CHECKLIST: F84, F89, F92, F93, F94, F95, F96
# ============================================================

import json
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone


# ============================================================
# SHARED LOGGER
# ============================================================

def log(message):
    print(message, flush=True)


# ============================================================
# RUNTIME FOUNDATION
# ============================================================

def fresh_reconstruction_unit_1():
    log("WEEX BOT - UNIT 1 RUNTIME READY")
    return True


# ============================================================
# RUN UNIT 1
# ============================================================

FRESH_RECONSTRUCTION_UNIT_1_READY = fresh_reconstruction_unit_1()


# ============================================================
# END COMPLETE UNIT 1
# UNIT 2 TO FOLLOW
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE UNIT 2
# LEAN RECONSTRUCTION - 37278 MODEL BASELINE
# CENTRAL CONFIGURATION AND QUALIFICATION
# ============================================================

import os
import math
import sqlite3

from decimal import Decimal, InvalidOperation


# ============================================================
# CONFIGURATION DATABASE
# ============================================================

UNIT_2_CONFIG_DB = "/var/data/weex_symbol_switch.sqlite3"


# ============================================================
# RENDER CONFIGURATION READERS
# ============================================================

def unit_2_v9_number(value, name, allow_zero=False):
    number = Decimal(str(value))
    if not number.is_finite():
        raise ValueError(name)
    return number


def unit_2_setting(name, default):
    return float(
        unit_2_v9_number(
            os.getenv(name, str(default)),
            name,
            True
        )
    )


def unit_2_enabled(name, default=True):
    return os.getenv(
        name,
        "true" if default else "false"
    ).strip().lower() in (
        "true", "1", "yes", "on", "enabled"
    )


# ============================================================
# UNIVERSAL SYMBOL MAPPING
# ============================================================

def unit_2_market_symbol(symbol):
    symbol = str(symbol or "").strip().upper()

    if symbol.endswith("SUSDT"):
        return symbol[:-5] + "USDT"

    return symbol


def unit_2_demo_symbol(symbol):
    symbol = unit_2_market_symbol(symbol)

    if symbol.endswith("USDT"):
        return symbol[:-4] + "SUSDT"

    return symbol


def unit_2_active_symbol_pair():

    requested_market = unit_2_market_symbol(
        os.getenv("WEEX_SYMBOL", "")
    )

    requested_demo = unit_2_demo_symbol(
        requested_market
    )

    result = {
        "market_symbol": requested_market,
        "demo_order_symbol": requested_demo,
        "source": "RENDER_INITIAL_REQUEST",
        "persisted_state_found": False,
    }

    if not os.path.isfile(UNIT_2_CONFIG_DB):
        return result

    connection = None

    try:
        connection = sqlite3.connect(
            UNIT_2_CONFIG_DB,
            timeout=10
        )

        row = connection.execute(
            """
            SELECT active_market, active_demo
            FROM symbol_switch
            WHERE id = 1
            """
        ).fetchone()

        if row and row[0]:

            active_market = unit_2_market_symbol(
                row[0]
            )

            result.update({
                "market_symbol": active_market,
                "demo_order_symbol":
                    unit_2_demo_symbol(active_market),
                "source": "PERSISTED_ACTIVE_SYMBOL",
                "persisted_state_found": True,
            })

    except sqlite3.Error as exc:
        log(
            "UNIT 2 SYMBOL STATE READ: " + str(exc)
        )

    finally:
        if connection is not None:
            connection.close()

    return result


# ============================================================
# RESTORE ACCEPTED TP ROI
# ============================================================

def unit_2_restore_tp_roi():

    tp1 = Decimal("20")
    tp2 = Decimal("40")

    if not os.path.isfile(UNIT_2_CONFIG_DB):
        return tp1, tp2

    connection = None

    try:
        connection = sqlite3.connect(
            UNIT_2_CONFIG_DB,
            timeout=10
        )

        row = connection.execute(
            """
            SELECT accepted_tp1, accepted_tp2
            FROM tp_net_roi_state
            WHERE id = 1
            """
        ).fetchone()

        if row:
            saved_tp1 = Decimal(str(row[0]))
            saved_tp2 = Decimal(str(row[1]))

            if (
                saved_tp1.is_finite()
                and saved_tp2.is_finite()
                and 0 < saved_tp1 < saved_tp2
            ):
                tp1 = saved_tp1
                tp2 = saved_tp2

    except (
        sqlite3.Error,
        InvalidOperation,
        TypeError,
        ValueError
    ) as exc:

        log(
            "UNIT 2 TP ROI STATE READ: " + str(exc)
        )

    finally:
        if connection is not None:
            connection.close()

    return tp1, tp2


# ============================================================
# TP CONFIGURATION PARSER
# ============================================================

def unit_2_tp_values(value):

    return {
        key.strip().upper(): Decimal(amount.strip())
        for key, amount in (
            item.split(":", 1)
            for item in value.split(",")
        )
    }


# ============================================================
# CENTRAL CONFIGURATION
# ============================================================

def fresh_reconstruction_unit_2():

    # --------------------------------------------------------
    # BOT OPERATING MODE
    # --------------------------------------------------------

    bot_mode = os.getenv(
        "BOT_MODE", "RUN"
    ).strip().upper()

    # --------------------------------------------------------
    # INDEPENDENT SYMBOL MAPPING
    # --------------------------------------------------------

    demo_mapping_enabled = unit_2_enabled(
        "DEMO_ENABLED", True
    )

    # --------------------------------------------------------
    # INDEPENDENT API CREDENTIAL SELECTION
    # --------------------------------------------------------

    demo_credentials_enabled = unit_2_enabled(
        "DEMO_API_CREDENTIALS_ENABLED", True
    )

    execution_environment = (
        "DEMO"
        if demo_credentials_enabled
        else "LIVE"
    )

    credential_source = (
        "WEEX_DEMO"
        if demo_credentials_enabled
        else "WEEX_LIVE"
    )

    # --------------------------------------------------------
    # ACTIVE SYMBOL
    # --------------------------------------------------------

    active_pair = unit_2_active_symbol_pair()

    requested_market = unit_2_market_symbol(
        os.getenv("WEEX_SYMBOL", "")
    )

    requested_demo = unit_2_demo_symbol(
        requested_market
    )

    market_symbol = active_pair["market_symbol"]

    demo_order_symbol = active_pair[
        "demo_order_symbol"
    ]

    active_order_symbol = (
        demo_order_symbol
        if demo_mapping_enabled
        else market_symbol
    )

    exchange = {
        "name": "WEEX",
        "api_version": "V3",
        "contract_base_url":
            "https://api-contract.weex.com",

        "market_symbol": market_symbol,
        "demo_order_symbol": demo_order_symbol,
        "order_symbol": active_order_symbol,
        "active_order_symbol": active_order_symbol,

        "requested_market_symbol": requested_market,
        "requested_demo_symbol": requested_demo,

        "requested_order_symbol": (
            requested_demo
            if demo_mapping_enabled
            else requested_market
        ),

        "active_symbol_source": active_pair["source"],
        "symbol_switch_deferred_until_flat": True,

        "automatic_symbol_selection": True,
        "demo_mapping_enabled": demo_mapping_enabled,

        "demo_credentials_enabled":
            demo_credentials_enabled,

        "credential_source": credential_source,
        "execution_environment": execution_environment,
    }

    # --------------------------------------------------------
    # RENDER ENTRY MARGIN
    # --------------------------------------------------------

    e0_margin = float(
        os.getenv(
            "INITIAL_USDT",
            os.getenv(
                "INITIAL_ENTRY_MARGIN_USDT", "0.5"
            )
        )
    )

    # --------------------------------------------------------
    # RENDER LEVERAGE
    # EXCHANGE LEVERAGE RESOLVED BY EXECUTION UNIT
    # --------------------------------------------------------

    leverage_long = float(
        os.getenv(
            "WEEX_DEMO_LONG_LEVERAGE",
            os.getenv(
                "WEEX_DEMO_LEVERAGE_LONG", "5"
            )
        )
    )

    leverage_short = float(
        os.getenv(
            "WEEX_DEMO_SHORT_LEVERAGE",
            os.getenv(
                "WEEX_DEMO_LEVERAGE_SHORT", "5"
            )
        )
    )

    leverage = {
        "long": leverage_long,
        "short": leverage_short,
        "leverage_long": leverage_long,
        "leverage_short": leverage_short,
        "source": "RENDER",
        "execution_source": "CURRENT_EXCHANGE_LEVERAGE",
    }

    # --------------------------------------------------------
    # H1 H2 R1 R2 ATR CONFIGURATION
    # --------------------------------------------------------

    h1_atr = unit_2_setting(
        "H1_ATR_MULTIPLIER", 1.0
    )

    h2_atr = unit_2_setting(
        "H2_ATR_MULTIPLIER", 2.0
    )

    r1_atr = unit_2_setting(
        "R1_ATR_MULTIPLIER", -1.0
    )

    r2_atr = unit_2_setting(
        "R2_ATR_MULTIPLIER", -2.0
    )

    hedge = {
        "h1_atr_multiplier": h1_atr,
        "h2_atr_multiplier": h2_atr,
        "r1_atr_multiplier": r1_atr,
        "r2_atr_multiplier": r2_atr,

        "dynamic_atr": True,
        "recovery_reference": "ADVERSE_PEAK",
        "backup_sequence": "AFTER_R2",
    }

    # --------------------------------------------------------
    # BACKUP CONFIGURATION
    # --------------------------------------------------------

    backup_enabled = unit_2_enabled(
        "BACKUP_EXECUTION_ENABLED", True
    )

    max_backups = int(
        unit_2_setting("MAX_BACKUPS", 5)
    )

    backup_percent = unit_2_setting(
        "BACKUP_MARGIN_PERCENT", 0.5
    )

    buffer_percent = unit_2_setting(
        "BACKUP_BUFFER_PERCENT", 0.3
    )

    cap_percent = unit_2_setting(
        "EXPOSURE_CAP_PERCENT", 35.0
    )

    hedge["liquidation_buffer_percent"] = (
        buffer_percent
    )

    # --------------------------------------------------------
    # TP ALLOCATION
    # --------------------------------------------------------

    allocation_text = os.getenv(
        "TP_ALLOCATION_PERCENT",
        "TP1:10,TP2:20,TP3:70"
    )

    try:
        allocation = unit_2_tp_values(
            allocation_text
        )

        if (
            set(allocation) != {"TP1", "TP2", "TP3"}
            or sum(allocation.values()) != Decimal("100")
            or any(
                value <= 0
                for value in allocation.values()
            )
        ):
            raise ValueError("Invalid TP allocation")

    except (
        ValueError,
        InvalidOperation,
        TypeError
    ):

        log(
            "UNIT 2 INVALID TP ALLOCATION; "
            "BASELINE ALLOCATION RETAINED"
        )

        allocation = {
            "TP1": Decimal("10"),
            "TP2": Decimal("20"),
            "TP3": Decimal("70"),
        }

    # --------------------------------------------------------
    # TP NET ROI REQUEST AND ACCEPTED VALUES
    # --------------------------------------------------------

    tp_roi_requested = os.getenv(
        "TP_NET_ROI_FLOOR_PERCENT",
        "TP1:20,TP2:40"
    ).strip()

    tp1_roi, tp2_roi = unit_2_restore_tp_roi()

    # Requested ROI remains separate from accepted ROI.
    # Exchange executable minimum handled by Unit 8.

    fee_coverage_enabled = unit_2_enabled(
        "SIGNAL_FEE_COVERAGE_ENABLED", True
    )

    # --------------------------------------------------------
    # CENTRAL STRATEGY
    # --------------------------------------------------------

    strategy = {
        "bot_mode": bot_mode,

        "initial_fixed_usdt": e0_margin,
        "initial_usdt": e0_margin,
        "initial_margin_percent": 5.0,

        "leverage_long": leverage_long,
        "leverage_short": leverage_short,
        "leverage_source": "RENDER",

        "backup_execution_enabled": backup_enabled,
        "backup_margin_percent": backup_percent,
        "backup_buffer_percent": buffer_percent,
        "max_backups": max_backups,

        "backup_sizing_mode":
            "PERCENT_AVAILABLE_BALANCE",

        "backup_trigger_reference":
            "FRESH_WEEX_LIQUIDATION_PRICE",

        "backup_trigger_recalculation":
            "AFTER_PRECEDING_CONFIRMED_FILL",

        "backup_long_liquidation_factor":
            1.0 + buffer_percent / 100.0,

        "backup_short_liquidation_factor":
            1.0 - buffer_percent / 100.0,

        "backup_sequence": "AFTER_R2",

        "independent_backup_tp": True,

        "exposure_cap_percent": cap_percent,
        "exposure_cap_max_percent": 100.0,

        "exposure_cap_basis":
            "TRADING_ACCOUNT_EQUITY",

        "exposure_includes_initial": True,
        "exposure_includes_filled_backups": True,
        "exposure_includes_pending_margin": True,

        "progressive_backup_funding": True,
        "full_ladder_reservation_required": False,

        "h1_atr_multiplier": h1_atr,
        "h2_atr_multiplier": h2_atr,
        "r1_atr_multiplier": r1_atr,
        "r2_atr_multiplier": r2_atr,

        "tp1_allocation_percent":
            float(allocation["TP1"]),

        "tp2_allocation_percent":
            float(allocation["TP2"]),

        "tp3_allocation_percent":
            float(allocation["TP3"]),

        "tp_net_roi_requested": tp_roi_requested,

        "tp1_net_roi_floor_percent":
            float(tp1_roi),

        "tp2_net_roi_floor_percent":
            float(tp2_roi),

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

    # --------------------------------------------------------
    # EXISTING CAPABILITY INTERFACE
    # NOT USED AS UNIT 2 EXECUTION GATES
    # --------------------------------------------------------

    safety = {
        "public_market_data_read_enabled": True,
        "demo_account_balance_read_enabled": True,
        "authenticated_api_enabled": True,
        "account_access_enabled": True,
        "position_access_enabled": True,
        "order_endpoint_access_enabled": True,

        "demo_order_submission_enabled":
            execution_environment == "DEMO",

        "real_order_submission_enabled":
            execution_environment == "LIVE",

        "exchange_mutation_enabled": True,
        "leverage_mutation_enabled": False,
        "margin_mode_mutation_enabled": False,
        "position_mode_mutation_enabled": False,
    }

    # --------------------------------------------------------
    # MARKET PRECISION INTERFACE
    # ACTUAL VALUES LOADED FROM EXCHANGE
    # --------------------------------------------------------

    market_precision = {
        "quantity_step": 0.0001,
        "minimum_quantity": 0.0001,
        "price_step": 0.1,
        "contract_multiplier": 1.0,
        "symbol_specifications_confirmed": False,
    }

    # --------------------------------------------------------
    # ORIGINAL HYBRID QUALIFICATION CONTRACT
    # --------------------------------------------------------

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

    # --------------------------------------------------------
    # CONSOLIDATED CONFIGURATION
    # --------------------------------------------------------

    config = {
        "exchange": exchange,
        "execution_environment": execution_environment,
        "credential_source": credential_source,

        "bot_mode": bot_mode,
        "new_entries_enabled": bot_mode == "RUN",

        "market_symbol": market_symbol,
        "active_market_symbol": market_symbol,
        "demo_order_symbol": demo_order_symbol,
        "order_symbol": active_order_symbol,
        "active_order_symbol": active_order_symbol,

        "demo_mapping_enabled": demo_mapping_enabled,
        "demo_credentials_enabled":
            demo_credentials_enabled,

        "initial_usdt": e0_margin,
        "leverage": leverage,
        "hedge": hedge,

        "safety": safety,
        "strategy": strategy,
        "market_precision": market_precision,
        "qualification": qualification,
    }

    # --------------------------------------------------------
    # COMPACT STARTUP REPORT
    # --------------------------------------------------------

    report = {
        "BOT MODE": bot_mode,
        "EXECUTION ENVIRONMENT": execution_environment,
        "CREDENTIAL SOURCE": credential_source,
        "AUTOMATIC SYMBOL SELECTION": True,
        "DEMO MAPPING ENABLED": demo_mapping_enabled,
        "DEMO CREDENTIALS ENABLED":
            demo_credentials_enabled,

        "REQUESTED MARKET SYMBOL": requested_market,
        "ACTIVE MARKET SYMBOL": market_symbol,
        "ACTIVE DEMO SYMBOL": demo_order_symbol,
        "ACTIVE ORDER SYMBOL": active_order_symbol,
        "ACTIVE SYMBOL SOURCE": active_pair["source"],

        "INITIAL USDT REQUESTED": e0_margin,

        "RENDER LONG LEVERAGE": leverage_long,
        "RENDER SHORT LEVERAGE": leverage_short,
        "EXECUTION LEVERAGE SOURCE":
            "CURRENT EXCHANGE LEVERAGE",

        "H1 ATR MULTIPLIER": h1_atr,
        "H2 ATR MULTIPLIER": h2_atr,
        "R1 ATR MULTIPLIER": r1_atr,
        "R2 ATR MULTIPLIER": r2_atr,

        "BACKUP EXECUTION ENABLED": backup_enabled,
        "MAX BACKUPS": max_backups,
        "BACKUP MARGIN PERCENT": backup_percent,
        "LIQUIDATION BUFFER PERCENT": buffer_percent,
        "BACKUP SEQUENCE": "AFTER R2",
        "PROGRESSIVE BACKUP FUNDING": True,
        "FULL LADDER RESERVATION": False,
        "EXPOSURE CAP PERCENT": cap_percent,

        "INDEPENDENT BACKUP TP CONFIGURED": True,

        "TP ALLOCATION": (
            float(allocation["TP1"]),
            float(allocation["TP2"]),
            float(allocation["TP3"]),
        ),

        "TP NET ROI REQUESTED": tp_roi_requested,

        "ACCEPTED TP NET ROI FLOORS": (
            float(tp1_roi),
            float(tp2_roi),
        ),

        "FEE COVERAGE ENABLED": fee_coverage_enabled,
        "CONFIGURATION READY": True,
    }

    for name, value in report.items():
        log("UNIT 2 " + name + " = " + str(value))

    return config


# ============================================================
# RUN UNIT 2
# ============================================================

FRESH_RECONSTRUCTION_CONFIG = (
    fresh_reconstruction_unit_2()
)

FRESH_UNIT_2_OPTIMIZATION_READY = True

log("WEEX BOT - UNIT 2 CONFIGURATION READY")


# ============================================================
# END COMPLETE UNIT 2
# UNIT 3 TO FOLLOW
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE UNIT 3
# LEAN RECONSTRUCTION - 37278 MODEL BASELINE
# UNIVERSAL MARKET PRICE DATA
# CHECKLIST: F31, F37, F45, F74
# ============================================================

import json
import math
import time
import urllib.error
import urllib.parse
import urllib.request


# ============================================================
# MARKET PAYLOAD NORMALIZATION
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
            "UNIT 3 INVALID MARKET RESPONSE"
        )

    if isinstance(payload.get("data"), dict):
        payload = payload["data"]

    symbol = str(
        payload.get("symbol", expected_symbol)
    ).strip().upper()

    if symbol != expected_symbol.upper():
        raise RuntimeError(
            "UNIT 3 RESPONSE SYMBOL MISMATCH"
        )

    price = float(payload["price"])

    if not math.isfinite(price) or price <= 0:
        raise RuntimeError(
            "UNIT 3 INVALID MARKET PRICE"
        )

    timestamp = payload.get(
        "time",
        payload.get("timestamp")
    )

    exchange_time_ms = None
    market_age_ms = None

    if timestamp is not None:
        try:
            exchange_time_ms = int(timestamp)

            if 0 < exchange_time_ms < 100000000000:
                exchange_time_ms *= 1000

            if exchange_time_ms > 0:
                market_age_ms = (
                    int(received_time_ms)
                    - exchange_time_ms
                )
            else:
                exchange_time_ms = None

        except (TypeError, ValueError, OverflowError):
            exchange_time_ms = None

    return {
        "price": price,
        "exchange_time_ms": exchange_time_ms,
        "market_age_ms": market_age_ms,
    }


# ============================================================
# UNIVERSAL WEEX MARKET PRICE RETRIEVAL
# ============================================================

def fresh_reconstruction_unit_3():

    config = FRESH_RECONSTRUCTION_CONFIG

    exchange = config["exchange"]

    base_url = exchange.get(
        "contract_base_url",
        "https://api-contract.weex.com"
    ).rstrip("/")

    market_symbol = str(
        exchange["market_symbol"]
    ).strip().upper()

    price_type = "MARK"

    query = urllib.parse.urlencode({
        "symbol": market_symbol,
        "priceType": price_type,
    })

    request_url = (
        base_url
        + "/capi/v3/market/symbolPrice?"
        + query
    )

    request = urllib.request.Request(
        request_url,
        method="GET",
        headers={
            "Accept": "application/json",
            "User-Agent": "WEEX-Hybrid-Market-Data",
        }
    )

    request_start = time.monotonic()

    with urllib.request.urlopen(
        request,
        timeout=15
    ) as response:

        http_status = response.getcode()

        payload = json.loads(
            response.read().decode("utf-8")
        )

    received_time_ms = int(
        time.time() * 1000
    )

    latency_ms = round(
        (time.monotonic() - request_start) * 1000,
        2
    )

    normalized = unit_3_validate_mark_payload(
        payload=payload,
        expected_symbol=market_symbol,
        received_time_ms=received_time_ms
    )

    market_snapshot = {
        "exchange": "WEEX",
        "api_version": "V3",
        "symbol": market_symbol,
        "price": normalized["price"],
        "price_type": price_type,

        "exchange_time_ms":
            normalized["exchange_time_ms"],

        "source": "WEEX_V3_PUBLIC_MARK_PRICE",
        "read_only": True,

        "market_age_ms":
            normalized["market_age_ms"],

        "received_time_ms": received_time_ms,
        "request_latency_ms": latency_ms,
        "http_status": http_status,

        "execution_environment": config.get(
            "execution_environment"
        ),

        "active_order_symbol": exchange.get(
            "active_order_symbol",
            market_symbol
        ),
    }

    # --------------------------------------------------------
    # COMPACT MARKET REPORT
    # --------------------------------------------------------

    report = {
        "MARKET SYMBOL": market_symbol,

        "ORDER SYMBOL":
            market_snapshot["active_order_symbol"],

        "EXECUTION ENVIRONMENT":
            market_snapshot["execution_environment"],

        "MARK PRICE": market_snapshot["price"],

        "EXCHANGE TIMESTAMP":
            market_snapshot["exchange_time_ms"],

        "MARKET AGE MS":
            market_snapshot["market_age_ms"],

        "REQUEST LATENCY MS": latency_ms,

        "HTTP STATUS": http_status,
        "STATUS": "READY",
    }

    for name, value in report.items():
        log("UNIT 3 " + name + " = " + str(value))

    return market_snapshot


# ============================================================
# ORIGINAL HANDOVER INTERFACE
# ============================================================

FRESH_UNIT_3_OPTIMIZATION_READY = True

FRESH_RECONSTRUCTION_MARKET_SNAPSHOT = (
    fresh_reconstruction_unit_3()
)


# ============================================================
# END COMPLETE UNIT 3
# UNIT 4 TO FOLLOW
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE UNIT 4
# LEAN RECONSTRUCTION - 37278 MODEL BASELINE
# UNIVERSAL MARKET ANALYSIS AND STRATEGY EVIDENCE
# CHECKLIST: F31, F37, F45
# ============================================================

import json
import math
import time
import urllib.parse
import urllib.request
import urllib.error


# ============================================================
# ADJUSTABLE STRATEGY PARAMETERS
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
# ORIGINAL NUMERIC INTERFACES
# ============================================================

def unit_4_v5_number(value, name):
    result = float(value)

    if not math.isfinite(result):
        raise ValueError(
            "UNIT 4 INVALID NUMBER: " + name
        )

    return result


def unit_4_v5_positive(
    value, name, allow_zero=True
):
    result = unit_4_v5_number(value, name)

    if result < 0 or (
        result == 0 and not allow_zero
    ):
        raise ValueError(
            "UNIT 4 INVALID RANGE: " + name
        )

    return result


def unit_4_v5_integer(
    value, name, minimum, maximum
):
    result = unit_4_v5_number(value, name)

    if not result.is_integer():
        raise ValueError(
            "UNIT 4 INVALID INTEGER: " + name
        )

    return int(result)


# ============================================================
# EMA CALCULATION
# ============================================================

def unit_4_v5_ema(prices, period):

    period = int(period)

    if period <= 0 or len(prices) < period:
        raise ValueError(
            "UNIT 4 INSUFFICIENT EMA HISTORY"
        )

    current = sum(prices[:period]) / period

    alpha = 2.0 / (period + 1.0)

    for price in prices[period:]:
        current = (
            alpha * price
            + (1.0 - alpha) * current
        )

    return current


def unit_4_v5_same_direction(move, direction):

    return (
        direction == "LONG" and move > 0
    ) or (
        direction == "SHORT" and move < 0
    )


# ============================================================
# CANDLE NORMALIZATION
# ============================================================

def unit_4_v5_normalize_candles(
    rows, market_time_ms
):

    if isinstance(rows, dict):
        rows = rows.get("data", [])

    if not isinstance(rows, list):
        raise ValueError(
            "UNIT 4 INVALID KLINE RESPONSE"
        )

    unique = {}

    for row in rows:

        try:
            candle = {
                "open_time_ms": int(row[0]),
                "open": float(row[1]),
                "high": float(row[2]),
                "low": float(row[3]),
                "close": float(row[4]),
                "volume": float(row[5]),
                "close_time_ms": int(row[6]),
            }

            values = (
                candle["open"],
                candle["high"],
                candle["low"],
                candle["close"],
                candle["volume"],
            )

            if not all(
                math.isfinite(v) for v in values
            ):
                continue

            if not (
                0 < candle["low"]
                <= min(
                    candle["open"],
                    candle["close"]
                )
                <= max(
                    candle["open"],
                    candle["close"]
                )
                <= candle["high"]
            ):
                continue

            if (
                candle["volume"] < 0
                or candle["close_time_ms"]
                <= candle["open_time_ms"]
            ):
                continue

            unique[
                candle["open_time_ms"]
            ] = candle

        except (
            TypeError,
            ValueError,
            IndexError,
            KeyError,
            OverflowError
        ):
            continue

    candles = sorted(
        unique.values(),
        key=lambda item: item["open_time_ms"]
    )

    closed = [
        item for item in candles
        if item["close_time_ms"] <= market_time_ms
    ]

    return candles, closed


# ============================================================
# DYNAMIC ATR14
# ============================================================

def unit_4_v5_atr(closed, period=14):

    ranges = []

    for previous, current in zip(
        closed, closed[1:]
    ):

        ranges.append(max(
            current["high"] - current["low"],

            abs(
                current["high"]
                - previous["close"]
            ),

            abs(
                current["low"]
                - previous["close"]
            ),
        ))

    if len(ranges) < period:
        raise ValueError(
            "UNIT 4 INSUFFICIENT ATR HISTORY"
        )

    return sum(ranges[-period:]) / period


# ============================================================
# COMPLETE MARKET ANALYSIS
# ============================================================

def fresh_reconstruction_unit_4():

    config = FRESH_RECONSTRUCTION_CONFIG

    market = FRESH_RECONSTRUCTION_MARKET_SNAPSHOT

    exchange = config["exchange"]

    qualification = config["qualification"]

    tuning = UNIT_4_V5_TUNING

    b = tuning["breakout"]
    s = tuning["structure"]
    p = tuning["scalp"]
    c = tuning["common"]

    market_symbol = exchange["market_symbol"]

    base_url = exchange[
        "contract_base_url"
    ].rstrip("/")

    live_mark = unit_4_v5_positive(
        market["price"],
        "MARK PRICE",
        False
    )

    current_time_ms = int(time.time() * 1000)

    exchange_time_ms = market.get(
        "exchange_time_ms"
    )

    market_time_ms = int(
        exchange_time_ms
        or market.get("received_time_ms")
        or current_time_ms
    )

    market_age_seconds = (
        current_time_ms - market_time_ms
    ) / 1000.0

    # --------------------------------------------------------
    # WEEX MARK PRICE CANDLES
    # --------------------------------------------------------

    query = urllib.parse.urlencode({
        "symbol": market_symbol,
        "interval": "1m",
        "limit": 300,
    })

    request = urllib.request.Request(
        base_url
        + "/capi/v3/market/markPriceKlines?"
        + query,

        method="GET",

        headers={
            "Accept": "application/json",
            "User-Agent": "WEEX-Unit4-Lean",
        }
    )

    started = time.monotonic()

    with urllib.request.urlopen(
        request, timeout=15
    ) as response:

        http_status = response.getcode()

        rows = json.loads(
            response.read().decode("utf-8")
        )

    latency_ms = round(
        (time.monotonic() - started) * 1000,
        2
    )

    candles, closed = unit_4_v5_normalize_candles(
        rows, market_time_ms
    )

    if len(closed) < 200:
        raise ValueError(
            "UNIT 4 INSUFFICIENT CLOSED HISTORY"
        )

    latest = closed[-1]
    previous = closed[-2]

    prices = [
        item["close"] for item in closed
    ]

    latest_close = latest["close"]
    previous_close = previous["close"]

    candle_age_seconds = (
        market_time_ms - latest["close_time_ms"]
    ) / 1000.0

    candle_gap_count = sum(
        current["open_time_ms"]
        - previous["open_time_ms"] != 60000

        for previous, current in zip(
            closed, closed[1:]
        )
    )

    # --------------------------------------------------------
    # EMA19 / EMA50 / EMA100 / EMA200
    # --------------------------------------------------------

    ema19 = unit_4_v5_ema(prices, 19)
    ema50 = unit_4_v5_ema(prices, 50)
    ema100 = unit_4_v5_ema(prices, 100)
    ema200 = unit_4_v5_ema(prices, 200)

    separation = (
        abs(ema19 - ema50)
        / ema50 * 100.0
    )

    ema_structure = (
        "BULLISH"
        if ema19 > ema50 > ema200

        else "BEARISH"
        if ema19 < ema50 < ema200

        else "MIXED"
    )

    # --------------------------------------------------------
    # UNIVERSAL MOMENTUM PERIODS
    # --------------------------------------------------------

    def momentum_at(period):

        period = int(period)

        if period <= 0:
            raise ValueError(
                "UNIT 4 INVALID MOMENTUM PERIOD"
            )

        target_time = (
            latest["open_time_ms"]
            - period * 60000
        )

        reference = next(
            (
                item["close"]
                for item in reversed(closed)
                if item["open_time_ms"] <= target_time
            ),
            None
        )

        if reference is None:
            raise ValueError(
                "UNIT 4 INSUFFICIENT MOMENTUM HISTORY"
            )

        return (
            (latest_close - reference)
            / reference * 100.0
        )

    moves = {
        period: momentum_at(period)

        for period in (1, 5, 15, 30, 60, 120)
    }

    # --------------------------------------------------------
    # DYNAMIC ATR
    # --------------------------------------------------------

    atr14 = unit_4_v5_atr(closed)

    atr_percent = (
        atr14 / latest_close * 100.0
    )

    def atr_ratio(distance):

        if atr14 > 0:
            return distance / atr14

        return (
            0.0 if distance == 0
            else math.copysign(
                float("inf"), distance
            )
        )

    # --------------------------------------------------------
    # DIRECTION VOTING
    # --------------------------------------------------------

    def direction_of(value):

        return (
            "LONG" if value > 0

            else "SHORT" if value < 0

            else "NONE"
        )

    ema_vote = direction_of(
        ema19 - ema50
    )

    momentum_vote = direction_of(
        moves[5] + moves[15]
    )

    price_vote = direction_of(
        latest_close - ema19
    )

    votes = (
        ema_vote,
        momentum_vote,
        price_vote
    )

    long_votes = votes.count("LONG")
    short_votes = votes.count("SHORT")

    common_votes_required = int(
        c["direction_votes_required"]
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

        return votes.count(side) >= int(required)

    def momentum_sufficient(settings, side):

        fast_ok = (
            not settings["require_fast_momentum"]

            or unit_4_v5_same_direction(
                momentum_at(
                    settings["fast_momentum_minutes"]
                ),
                side
            )
        )

        slow_ok = (
            not settings["require_slow_momentum"]

            or unit_4_v5_same_direction(
                momentum_at(
                    settings["slow_momentum_minutes"]
                ),
                side
            )
        )

        return fast_ok and slow_ok

    # --------------------------------------------------------
    # BREAKOUT
    # --------------------------------------------------------

    breakout_lookback = int(
        b["lookback_candles"]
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

    proximity = float(b["proximity_atr"])

    confirmation = float(
        b["confirmation_atr"]
    )

    breakout_max_extension = float(
        b["maximum_extension_atr"]
    )

    breakout_atr_min = float(
        b["minimum_atr_percent"]
    )

    def breakout_eligible(side):

        return bool(
            atr14 > 0

            and b["enabled"]

            and direction == side

            and votes_sufficient(
                side,
                b["direction_votes_required"]
            )

            and momentum_sufficient(b, side)

            and atr_percent >= breakout_atr_min
        )

    breakout_long_eligible = (
        breakout_eligible("LONG")
    )

    breakout_short_eligible = (
        breakout_eligible("SHORT")
    )

    long_breakout_distance = atr_ratio(
        latest_close - resistance
    )

    short_breakout_distance = atr_ratio(
        support - latest_close
    )

    breakout_confirmed_long = bool(
        breakout_long_eligible

        and confirmation
        < long_breakout_distance
        <= breakout_max_extension
    )

    breakout_confirmed_short = bool(
        breakout_short_eligible

        and confirmation
        < short_breakout_distance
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

    # --------------------------------------------------------
    # STRUCTURE
    # --------------------------------------------------------

    alignment = str(
        s["ema_alignment_mode"]
    ).upper()

    if alignment == "STRICT":

        structure_side = (
            "LONG"
            if ema19 > ema50 > ema200

            else "SHORT"
            if ema19 < ema50 < ema200

            else "NONE"
        )

    else:
        structure_side = ema_vote

    structure_min_separation = float(
        s["minimum_ema_separation_percent"]
    )

    structure_pullback = float(
        s["pullback_tolerance_atr"]
    )

    structure_max_extension = float(
        s["maximum_extension_atr"]
    )

    fast_structure_move = momentum_at(
        s["fast_momentum_minutes"]
    )

    slow_structure_move = momentum_at(
        s["slow_momentum_minutes"]
    )

    def structure_eligible(side):

        signed_distance = atr_ratio(
            latest_close - ema19

            if side == "LONG"

            else ema19 - latest_close
        )

        pullback_ok = (
            abs(signed_distance)
            <= structure_pullback
        )

        continuation_ok = (
            s["allow_continuation_entry"]

            and 0 <= signed_distance
            <= structure_max_extension
        )

        return bool(
            atr14 > 0

            and s["enabled"]

            and structure_side == side

            and direction == side

            and votes_sufficient(
                side,
                s["direction_votes_required"]
            )

            and momentum_sufficient(s, side)

            and separation
            >= structure_min_separation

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
            fast_structure_move,
            structure_side
        )
    )

    structure_slow_confirmed = (
        unit_4_v5_same_direction(
            slow_structure_move,
            structure_side
        )
    )

    # --------------------------------------------------------
    # SCALP AND SIDEWAYS EVIDENCE
    # --------------------------------------------------------

    scalp_lookback = int(
        p["range_lookback_candles"]
    )

    scalp_history = closed[
        -scalp_lookback - 1:-1
    ]

    scalp_high = max(
        item["high"]
        for item in scalp_history
    )

    scalp_low = min(
        item["low"]
        for item in scalp_history
    )

    ema_cluster = (
        max(ema19, ema50, ema100, ema200)
        - min(ema19, ema50, ema100, ema200)
    )

    compression_atr = atr_ratio(
        ema_cluster
    )

    scalp_range_atr = atr_ratio(
        scalp_high - scalp_low
    )

    momentum15_atr = atr_ratio(
        abs(
            latest_close
            - latest_close / (
                1.0 + moves[15] / 100.0
            )
        )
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
        atr14 > 0

        and p["enabled"]

        and compression_atr
        <= p["ema_compression_atr_max"]

        and scalp_range_atr
        <= p["range_atr_max"]

        and momentum15_atr
        <= p["momentum_atr_max"]

        and not higher_mode_developing
    )

    scalp_candidate = bool(
        atr14 > 0

        and p["enabled"]

        and not higher_mode_developing

        and (
            sideways_candidate

            or not p["require_sideways_market"]
        )
    )

    price_extension_atr = atr_ratio(
        abs(latest_close - ema19)
    )

    price_overextended = (
        price_extension_atr
        > structure_max_extension
    )

    # --------------------------------------------------------
    # ORIGINAL UNIT 5 AND UNIT 6 CONFIGURATION
    # --------------------------------------------------------

    qualification["common"].update({
        "direction_votes_required":
            common_votes_required,
    })

    qualification["breakout"].update({
        "enabled": bool(b["enabled"]),

        "developing_candidate_enabled":
            bool(b["developing_candidate_enabled"]),

        "support_resistance_lookback":
            breakout_lookback,

        "developing_proximity_atr":
            proximity,

        "confirmation_distance_atr":
            confirmation,

        "max_price_extension_atr":
            breakout_max_extension,

        "minimum_atr_percent":
            breakout_atr_min,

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

    qualification["structure"].update({
        "enabled": bool(s["enabled"]),

        "ema_alignment_mode":
            alignment,

        "direction_votes_required":
            s["direction_votes_required"],

        "minimum_ema_separation_percent":
            structure_min_separation,

        "pullback_tolerance_atr":
            structure_pullback,

        "allow_continuation_entry":
            bool(s["allow_continuation_entry"]),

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

    qualification["scalp"].update({
        "enabled": bool(p["enabled"]),

        "require_sideways_market":
            bool(p["require_sideways_market"]),

        "ema_compression_atr_max":
            p["ema_compression_atr_max"],

        "range20_atr_max":
            p["range_atr_max"],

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

    # --------------------------------------------------------
    # COMPLETE ORIGINAL ANALYSIS SNAPSHOT
    # --------------------------------------------------------

    snapshot = {
        "exchange": "WEEX",
        "api_version": "V3",
        "symbol": market_symbol,
        "interval": "1m",
        "price_type": "MARK",

        "live_mark_price": live_mark,
        "previous_close": previous_close,
        "latest_close": latest_close,

        "latest_open_time_ms":
            latest["open_time_ms"],

        "latest_close_time_ms":
            latest["close_time_ms"],

        "exchange_time_ms":
            market_time_ms,

        "ema19": ema19,
        "ema50": ema50,
        "ema100": ema100,
        "ema200": ema200,

        "ema19_50_separation_pct":
            separation,

        "ema_structure":
            ema_structure,

        "short_term_move_pct":
            moves[1],

        "move_1m_pct": moves[1],
        "move_5m_pct": moves[5],
        "move_15m_pct": moves[15],
        "move_30m_pct": moves[30],
        "move_60m_pct": moves[60],
        "move_120m_pct": moves[120],

        "recent_closed_klines": [
            dict(item)
            for item in closed[-60:]
        ],

        "candle_count": len(candles),

        "closed_candle_count":
            len(closed),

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

        "range20_atr_ratio": atr_ratio(
            resistance - support
        ),

        "near_resistance": bool(
            latest_close
            >= resistance - proximity * atr14
        ),

        "near_support": bool(
            latest_close
            <= support + proximity * atr14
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

        "sideways_candidate":
            sideways_candidate,

        "scalp_candidate":
            scalp_candidate,

        "direction_long_votes":
            long_votes,

        "direction_short_votes":
            short_votes,

        "direction_evidence":
            direction,

        "ema_cluster_height":
            ema_cluster,

        "ema_compression_atr":
            compression_atr,

        "scalp_range_atr":
            scalp_range_atr,

        "scalp_momentum_atr":
            momentum15_atr,

        "scalp_preliminary_ema_min_pct":
            p["preliminary_ema_separation_percent"],

        "scalp_preliminary_move_min_pct":
            p["preliminary_move_5m_percent"],

        "price_extension_cluster":
            price_extension_atr,

        "price_overextended":
            price_overextended,

        "strategy_evidence_version":
            "U4_HYBRID_V2",

        "qualification_tuning_revision":
            "UNIT4_V5_FULLY_INTEGRATED",

        "qualification_settings": {
            "breakout_lookback":
                breakout_lookback,

            "breakout_proximity_atr":
                proximity,

            "breakout_confirmation_atr":
                confirmation,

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

        "market_age_seconds":
            market_age_seconds,

        "candle_age_seconds":
            candle_age_seconds,

        "candle_gap_count":
            candle_gap_count,

        "request_latency_ms":
            latency_ms,

        "http_status":
            http_status,

        "execution_environment":
            config.get("execution_environment"),

        "active_order_symbol":
            exchange.get(
                "active_order_symbol",
                market_symbol
            ),

        "market_timestamp_source": (
            "EXCHANGE"
            if exchange_time_ms is not None

            else "LOCAL_RECEIPT_TIME"
        ),
    }

    # --------------------------------------------------------
    # COMPACT RENDER REPORT
    # --------------------------------------------------------

    report = {
        "MARKET SYMBOL": market_symbol,

        "ORDER SYMBOL":
            snapshot["active_order_symbol"],

        "EXECUTION ENVIRONMENT":
            snapshot["execution_environment"],

        "MARK PRICE": live_mark,

        "CLOSED CANDLES": len(closed),

        "CANDLE GAPS": candle_gap_count,

        "MARKET AGE SECONDS":
            round(market_age_seconds, 2),

        "CANDLE AGE SECONDS":
            round(candle_age_seconds, 2),

        "REQUEST LATENCY MS":
            latency_ms,

        "EMA19": ema19,
        "EMA50": ema50,
        "EMA100": ema100,
        "EMA200": ema200,

        "EMA STRUCTURE": ema_structure,

        "ATR14": atr14,
        "ATR PERCENT": atr_percent,

        "DIRECTION": direction,

        "DIRECTION VOTES":
            str(long_votes)
            + " / "
            + str(short_votes),

        "BREAKOUT CONFIRMED LONG":
            breakout_confirmed_long,

        "BREAKOUT CONFIRMED SHORT":
            breakout_confirmed_short,

        "BREAKOUT DEVELOPING LONG":
            breakout_developing_long,

        "BREAKOUT DEVELOPING SHORT":
            breakout_developing_short,

        "STRUCTURE EMA MODE":
            alignment,

        "STRUCTURE TREND SIDE":
            structure_side,

        "STRUCTURE DEVELOPING LONG":
            structure_developing_long,

        "STRUCTURE DEVELOPING SHORT":
            structure_developing_short,

        "SCALP QUALITY TARGET":
            p["quality_threshold"],

        "SCALP SIDEWAYS":
            sideways_candidate,

        "SCALP CANDIDATE":
            scalp_candidate,

        "PRICE OVEREXTENDED":
            price_overextended,

        "STATUS": "READY",
    }

    for name, value in report.items():
        log(
            "UNIT 4 "
            + name
            + " = "
            + str(value)
        )

    return snapshot


# ============================================================
# ORIGINAL UNIT 4 EXECUTION INTERFACE
# ============================================================

FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT = (
    fresh_reconstruction_unit_4()
)


# ============================================================
# END COMPLETE UNIT 4
# UNIT 5 TO FOLLOW
# ============================================================


# ============================================================
# WEEX BOT - COMPLETE UNIT 5
# LEAN RECONSTRUCTION - 37278 MODEL BASELINE
# ADJUSTABLE HYBRID CLASSIFICATION
# CHECKLIST: F31, F37, F45
# UNIT 4 -> UNIT 5 -> UNIT 6
# ============================================================

import math


# ============================================================
# 5.1 ORIGINAL SHARED HELPERS
# ============================================================

def unit_5_v8_number(value, name):
    return float(value)


def unit_5_v8_direction(value):
    return (
        "LONG" if value > 0
        else "SHORT" if value < 0
        else "NONE"
    )


def unit_5_v8_side_matches(value, side):
    return (
        value > 0 if side == "LONG"
        else value < 0 if side == "SHORT"
        else False
    )


def unit_5_v8_settings(config, group):
    return config.get(
        "qualification", {}
    ).get(group, {})


# ============================================================
# 5.2 COMPLETE HYBRID CLASSIFICATION
# ============================================================

def fresh_reconstruction_unit_5(
    unit_2_config,
    unit_4_snapshot
):

    config = unit_2_config
    analysis = unit_4_snapshot

    common = unit_5_v8_settings(
        config, "common"
    )

    b = unit_5_v8_settings(
        config, "breakout"
    )

    s = unit_5_v8_settings(
        config, "structure"
    )

    p = unit_5_v8_settings(
        config, "scalp"
    )

    def n(key):
        return float(analysis[key])

    def flag(key):
        return bool(
            analysis.get(key, False)
        )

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

    ema100 = analysis.get("ema100")

    atr14 = n("atr14")

    separation = abs(
        n("ema19_50_separation_pct")
    )

    candle_age = analysis.get(
        "candle_age_seconds"
    )

    if candle_age is None:

        exchange_ms = analysis.get(
            "exchange_time_ms"
        )

        close_ms = analysis.get(
            "latest_close_time_ms"
        )

        if (
            exchange_ms is not None
            and close_ms is not None
        ):

            candle_age = (
                float(exchange_ms)
                - float(close_ms)
            ) / 1000.0

    max_age = float(
        config.get(
            "market_data_policy", {}
        ).get(
            "max_market_age_seconds", 120
        )
    )

    candle_data_fresh = (
        None if candle_age is None

        else 0 <= candle_age <= max_age
    )

    periods = (1, 5, 15, 30, 60, 120)

    moves = {
        period: n(
            "move_%dm_pct" % period
        )

        for period in periods
    }

    directions = {
        period: unit_5_v8_direction(
            moves[period]
        )

        for period in periods
    }

    short_move = n(
        "short_term_move_pct"
    )

    ema_structure = analysis.get(
        "ema_structure", "MIXED"
    )

    ema_direction = (
        "LONG"
        if ema19 > ema50 > ema200

        else "SHORT"
        if ema19 < ema50 < ema200

        else "NONE"
    )

    direction_evidence = analysis.get(
        "direction_evidence", "NONE"
    )

    long_votes = int(
        analysis.get(
            "direction_long_votes", 0
        )
    )

    short_votes = int(
        analysis.get(
            "direction_short_votes", 0
        )
    )

    def votes_for(side):

        return (
            long_votes if side == "LONG"

            else short_votes
            if side == "SHORT"

            else 0
        )

    def votes_pass(side, settings):

        required = int(
            settings.get(
                "direction_votes_required",

                common.get(
                    "direction_votes_required", 2
                )
            )
        )

        return (
            side in ("LONG", "SHORT")
            and votes_for(side) >= required
        )

    # --------------------------------------------------------
    # UNIT 4 STRATEGY EVIDENCE
    # --------------------------------------------------------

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

    structure_trend = analysis.get(
        "structure_trend_direction",
        "NONE"
    )

    structure_ema_mode = analysis.get(
        "structure_ema_alignment_mode",

        s.get(
            "ema_alignment_mode", "EARLY"
        )
    )

    # --------------------------------------------------------
    # ORIGINAL CLASSIFIER DIAGNOSTICS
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

    breakout_move = abs(moves[30])

    # --------------------------------------------------------
    # 5.3 BREAKOUT QUALIFICATION
    # --------------------------------------------------------

    breakout_enabled = bool(
        b.get("enabled", True)
    )

    breakout_side = (
        "LONG" if b_long and not b_short

        else "SHORT"
        if b_short and not b_long

        else "NONE"
    )

    breakout_votes_ok = votes_pass(
        breakout_side, b
    )

    # Unit 4 already evaluates the configured
    # fast and slow momentum periods.

    breakout_momentum_ok = (
        breakout_side != "NONE"
    )

    breakout_qualified = bool(
        breakout_enabled

        and breakout_side != "NONE"

        and breakout_side
        == direction_evidence

        and breakout_votes_ok
    )

    breakout_developing = bool(
        breakout_enabled
        and (bd_long or bd_short)
    )

    developing_breakout_direction = (
        "LONG" if bd_long and not bd_short

        else "SHORT"
        if bd_short and not bd_long

        else "NONE"
    )

    # --------------------------------------------------------
    # 5.4 STRUCTURE QUALIFICATION
    # --------------------------------------------------------

    structure_enabled = bool(
        s.get("enabled", True)
    )

    structure_side = structure_trend

    structure_developing_same_side = (
        sd_long if structure_side == "LONG"

        else sd_short
        if structure_side == "SHORT"

        else False
    )

    structure_votes_ok = votes_pass(
        structure_side, s
    )

    structure_momentum_ok = bool(
        structure_developing_same_side
    )

    extension_distance = abs(
        latest_close - ema19
    )

    extension_atr = (
        extension_distance / atr14

        if atr14 > 0

        else 0.0
        if extension_distance == 0

        else float("inf")
    )

    max_structure_extension = float(
        s.get(
            "max_price_extension_atr", 2.0
        )
    )

    structure_extension_ok = (
        extension_atr
        <= max_structure_extension
    )

    structure_qualified = bool(
        structure_enabled

        and structure_side
        in ("LONG", "SHORT")

        and structure_side
        == direction_evidence

        and structure_developing_same_side

        and structure_votes_ok

        and structure_extension_ok
    )

    structure_developing = bool(
        structure_enabled
        and (sd_long or sd_short)
    )

    developing_structure_direction = (
        "LONG" if sd_long and not sd_short

        else "SHORT"
        if sd_short and not sd_long

        else "NONE"
    )

    # --------------------------------------------------------
    # 5.5 SCALP PRELIMINARY CLASSIFICATION
    # --------------------------------------------------------

    scalp_enabled = bool(
        p.get("enabled", True)
    )

    scalp_ema_min = float(
        p.get(
            "preliminary_ema_separation_percent",
            0.03
        )
    )

    scalp_move_min = float(
        p.get(
            "preliminary_move_5m_percent",
            0.015
        )
    )

    original_scalp_signal = bool(
        scalp_direction
        in ("LONG", "SHORT")

        and separation >= scalp_ema_min

        and scalp_move >= scalp_move_min
    )

    price_first_scalp_signal = bool(
        directions[5]
        in ("LONG", "SHORT")

        and scalp_move >= scalp_move_min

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

        and scalp_direction_candidate
        in ("LONG", "SHORT")
    )

    scalp_require_sideways = bool(
        p.get(
            "require_sideways_market", True
        )
    )

    scalp_sideways_ok = (
        sideways_evidence

        or not scalp_require_sideways
    )

    scalp_quality_minimum = float(
        p.get("quality_threshold", 70.0)
    )

    fee_multiplier = float(
        p.get(
            "minimum_fee_coverage_multiplier",
            2.0
        )
    )

    scalp_price_weight = float(
        p.get(
            "price_action_weight_percent", 50
        )
    )

    # --------------------------------------------------------
    # 5.6 EXCLUSIVE STRATEGY SELECTION
    # --------------------------------------------------------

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

    if breakout_qualified:

        qualified = True

        active_mode = "BREAKOUT"
        direction = breakout_side

        candidate_mode = "BREAKOUT"
        candidate_stage = "QUALIFIED"

        breakout_ready = True

        reason = (
            "HYBRID_BREAKOUT_CONFIRMED"
        )

    elif structure_qualified:

        qualified = True

        active_mode = "STRUCTURE"
        direction = structure_side

        candidate_mode = "STRUCTURE"
        candidate_stage = "QUALIFIED"

        structure_ready = True

        reason = (
            "HYBRID_STRUCTURE_QUALIFIED"
        )

    elif (
        scalp_preliminary
        and scalp_sideways_ok
    ):

        candidate_mode = "SCALP"

        candidate_stage = (
            "PENDING_UNIT_6"
        )

        scalp_ready = True

        reason = (
            "SCALP_PENDING_UNIT_6_QUALITY"
        )

    elif breakout_developing:

        candidate_mode = "BREAKOUT"
        candidate_stage = "DEVELOPING"

        reason = "BREAKOUT_DEVELOPING"

    elif structure_developing:

        candidate_mode = "STRUCTURE"
        candidate_stage = "DEVELOPING"

        reason = "STRUCTURE_DEVELOPING"

    elif scalp_preliminary:

        candidate_stage = "REJECTED"

        reason = "SCALP_NOT_SIDEWAYS_MARKET"

    # --------------------------------------------------------
    # 5.7 STRATEGY DIAGNOSTICS
    # --------------------------------------------------------

    breakout_rejection_reason = (
        "NONE" if breakout_qualified

        else "DISABLED"
        if not breakout_enabled

        else "DEVELOPING"
        if breakout_developing

        else "NOT_CONFIRMED"
        if breakout_side == "NONE"

        else "DIRECTION_MISMATCH"
        if breakout_side != direction_evidence

        else "INSUFFICIENT_VOTES"
        if not breakout_votes_ok

        else "NOT_QUALIFIED"
    )

    structure_rejection_reason = (
        "NONE" if structure_qualified

        else "DISABLED"
        if not structure_enabled

        else "DEVELOPING"
        if structure_developing

        else "NOT_QUALIFIED"
    )

    scalp_rejection_reason = (
        "DISABLED"
        if not scalp_enabled

        else "PRELIMINARY_FAILED"
        if not scalp_preliminary

        else "NOT_SIDEWAYS_MARKET"
        if not scalp_sideways_ok

        else "HIGHER_QUALIFIED_MODE"
        if qualified

        else "PENDING_UNIT_6"
    )

    # --------------------------------------------------------
    # 5.8 SCALP COST ESTIMATE
    # --------------------------------------------------------

    fee_sides = (
        int(
            bool(
                p.get(
                    "include_entry_fee", True
                )
            )
        )

        + int(
            bool(
                p.get(
                    "include_exit_fee", True
                )
            )
        )
    )

    taker_fee = float(
        p.get(
            "estimated_taker_fee_percent",
            0.08
        )
    )

    slippage = float(
        p.get(
            "estimated_slippage_percent",
            0.0
        )
    )

    round_trip_fee = (
        taker_fee * fee_sides
        + slippage
    )

    # --------------------------------------------------------
    # 5.9 ORIGINAL SIGNAL HANDOVER
    # --------------------------------------------------------

    candidate = {

        "symbol": symbol,

        "qualified": qualified,

        "active_mode": active_mode,

        "direction": direction,

        "qualification_reason": reason,

        "live_mark_price": live_price,

        "previous_close": previous_close,

        "latest_close": latest_close,

        "ema19": ema19,

        "ema50": ema50,

        "ema100": ema100,

        "ema200": ema200,

        "ema19_50_separation_pct":
            separation,

        "ema_structure": ema_structure,

        "ema_direction": ema_direction,

        "momentum_direction":
            directions[1],

        "direction_agreement": (
            ema_direction != "NONE"

            and ema_direction
            == directions[1]
        ),

        "short_term_move_pct":
            short_move,

        "atr14": atr14,

        "atr_percent": analysis.get(
            "atr_percent"
        ),

        "scalp_direction":
            scalp_direction,

        "scalp_move_pct":
            scalp_move,

        "scalp_1m_support":
            scalp_1m_support,

        "structure_direction":
            structure_direction,

        "structure_move_pct":
            structure_move,

        "breakout_direction":
            breakout_direction,

        "breakout_move_pct":
            breakout_move,

        "breakout_fast_support":
            breakout_fast_support,

        "direction_long_votes":
            long_votes,

        "direction_short_votes":
            short_votes,

        "candidate_mode":
            candidate_mode,

        "candidate_stage":
            candidate_stage,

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

        "scalp_candidate":
            scalp_preliminary
            and scalp_sideways_ok,

        "breakout_ready":
            breakout_ready,

        "structure_ready":
            structure_ready,

        "scalp_ready":
            scalp_ready,

        "sideways_context":
            sideways_evidence,

        "sideways_candidate":
            sideways_evidence,

        "direction_evidence":
            direction_evidence,

        "scalp_quality_minimum":
            scalp_quality_minimum,

        "scalp_price_weight_percent":
            scalp_price_weight,

        "estimated_round_trip_fee_pct":
            round_trip_fee,

        "scalp_minimum_fee_coverage":
            fee_multiplier,

        "candle_data_fresh":
            candle_data_fresh,

        "read_only": True,

        "trade_authorized": False,

        "order_payload_created": False,

        "strategy_evidence_version":
            "U5_HYBRID_ADJUSTABLE_V3",

        "unit_4_evidence_version":
            analysis.get(
                "strategy_evidence_version"
            ),

        "classification_revision":
            "V3.1",

        "candidate_protected": False,

        "candidate_age_seconds":
            candle_age,

        "original_unit5_qualified": (
            breakout_qualified
            or structure_qualified
            or scalp_preliminary
        ),

        "original_unit5_mode": (
            "BREAKOUT"
            if breakout_qualified

            else "STRUCTURE"
            if structure_qualified

            else "SCALP"
            if scalp_preliminary

            else "NONE"
        ),

        "original_unit5_direction": (
            breakout_side
            if breakout_qualified

            else structure_side
            if structure_qualified

            else scalp_direction_candidate
            if scalp_preliminary

            else "NONE"
        ),

        "original_unit5_reason":
            "INTEGRATED_V8_CLASSIFIER",

        "original_hybrid_conflict": bool(
            (b_long and b_short)
            or (bd_long and bd_short)
            or (sd_long and sd_short)
        ),

        "optimization_version":
            "UNIT5_V8",

        "hybrid_structure_qualified":
            structure_qualified,

        "hybrid_breakout_qualified":
            breakout_qualified,

        "structure_direction_votes":
            votes_for(structure_side),

        "structure_extension_atr":
            extension_atr,

        "structure_extension_pass":
            structure_extension_ok,

        "structure_momentum_agreement":
            structure_momentum_ok,

        "breakout_confirmation_votes":
            votes_for(breakout_side),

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

        "breakout_rejection_reason":
            breakout_rejection_reason,

        "structure_rejection_reason":
            structure_rejection_reason,

        "scalp_rejection_reason":
            scalp_rejection_reason,

        "price_overextended":
            overextended,

        "breakout_confirmed_long":
            b_long,

        "breakout_confirmed_short":
            b_short,

        "breakout_developing_long":
            bd_long,

        "breakout_developing_short":
            bd_short,

        "structure_developing_long":
            sd_long,

        "structure_developing_short":
            sd_short,

        "execution_environment":
            analysis.get(
                "execution_environment",

                config.get(
                    "execution_environment"
                )
            ),

        "active_order_symbol":
            analysis.get(
                "active_order_symbol",
                symbol
            ),
    }

    # Preserve standard momentum interfaces.

    for period in periods:

        candidate[
            "move_%dm_pct" % period
        ] = moves[period]

        candidate[
            "direction_%dm" % period
        ] = directions[period]

    # Preserve additional Unit 4 market evidence
    # without overwriting Unit 5 classification.

    for key, value in analysis.items():

        candidate.setdefault(
            key, value
        )

    # --------------------------------------------------------
    # 5.10 COMPACT RENDER REPORT
    # --------------------------------------------------------

    report = {

        "MARKET SYMBOL":
            symbol,

        "ORDER SYMBOL":
            candidate["active_order_symbol"],

        "EXECUTION ENVIRONMENT":
            candidate["execution_environment"],

        "MARK PRICE":
            live_price,

        "ATR14":
            atr14,

        "DIRECTION EVIDENCE":
            direction_evidence,

        "BREAKOUT READY":
            breakout_ready,

        "BREAKOUT REJECTION":
            breakout_rejection_reason,

        "STRUCTURE EMA MODE":
            structure_ema_mode,

        "STRUCTURE READY":
            structure_ready,

        "STRUCTURE REJECTION":
            structure_rejection_reason,

        "SCALP PRELIMINARY":
            scalp_preliminary,

        "SCALP SIDEWAYS REQUIRED":
            scalp_require_sideways,

        "SCALP SIDEWAYS PASS":
            scalp_sideways_ok,

        "SCALP READY":
            scalp_ready,

        "SCALP REJECTION":
            scalp_rejection_reason,

        "SCALP QUALITY TARGET":
            scalp_quality_minimum,

        "ROUND TRIP FEE %":
            round_trip_fee,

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

        "CANDLE AGE SECONDS":
            candle_age,

        "STATUS":
            "READY",
    }

    for name, value in report.items():

        log(
            "UNIT 5 "
            + name
            + " = "
            + str(value)
        )

    return candidate


# ============================================================
# 5.11 ORIGINAL EXECUTION INTERFACE
# ============================================================

FRESH_RECONSTRUCTION_SIGNAL_CANDIDATE = (
    fresh_reconstruction_unit_5(
        FRESH_RECONSTRUCTION_CONFIG,
        FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT
    )
)


# ============================================================
# END COMPLETE UNIT 5
# UNIT 6 FOLLOWS
# ============================================================


# ============================================================
# START COMPLETE UNIT 6
# WEEX LEAN RECONSTRUCTION
# 37278 MODEL BASELINE
# CHECKLIST: F31, F37, F45, F47, F60, F63
# STRATEGY QUALIFICATION AND EXECUTION HANDOVER
# ============================================================

import math


# ============================================================
# 6.1 SHARED HELPERS
# ============================================================

def unit_6_v9_number(value, label=""):

    return float(value)


def unit_6_v9_bool(value, label=""):

    if isinstance(value, str):

        return value.strip().lower() in (
            "true", "1", "yes", "on"
        )

    return bool(value)


def unit_6_v9_clamp(value, minimum, maximum):

    return max(minimum, min(maximum, value))


def unit_6_v9_side(value):

    return (
        "LONG" if value > 0
        else "SHORT" if value < 0
        else "NONE"
    )


# ============================================================
# 6.2 MAIN STRATEGY CLASSIFICATION
# ============================================================

def fresh_reconstruction_unit_6(
    unit_2_config,
    unit_4_analysis,
    unit_5_candidate
):

    config = unit_2_config
    analysis = unit_4_analysis
    candidate = unit_5_candidate

    qualification = config.get(
        "qualification", {}
    )

    scalp = qualification.get(
        "scalp", {}
    )

    strategy = config.get(
        "strategy", {}
    )

    exchange = config.get(
        "exchange", {}
    )

    flag = unit_6_v9_bool

    def a(key, default=None):

        value = analysis.get(key)

        if value is None:

            value = candidate.get(
                key, default
            )

        return (
            None if value is None
            else float(value)
        )

    # --------------------------------------------------------
    # MARKET AND EXECUTION SYMBOLS
    # --------------------------------------------------------

    symbol = candidate.get(
        "symbol",

        analysis.get(
            "symbol",

            exchange.get("market_symbol")
        )
    )

    order_symbol = candidate.get(
        "active_order_symbol",

        exchange.get(
            "active_order_symbol", symbol
        )
    )

    environment = candidate.get(
        "execution_environment",

        config.get(
            "execution_environment",

            exchange.get(
                "execution_environment"
            )
        )
    )

    # --------------------------------------------------------
    # MARKET INDICATORS
    # --------------------------------------------------------

    price = a("latest_close")
    live_price = a("live_mark_price")

    ema19 = a("ema19")
    ema50 = a("ema50")
    ema100 = a("ema100")
    ema200 = a("ema200")

    atr = a("atr14")

    move_1m = a("move_1m_pct")
    move_5m = a("move_5m_pct")
    move_15m = a("move_15m_pct")

    atr_pct = (
        atr / price * 100.0

        if atr is not None
        and price is not None
        and price > 0

        else None
    )

    # Freshness remains diagnostic only.

    candle_age = candidate.get(
        "candidate_age_seconds"
    )

    max_age = float(
        config.get(
            "market_data_policy", {}
        ).get(
            "max_market_age_seconds", 120
        )
    )

    fresh = candidate.get(
        "candle_data_fresh"
    )

    if candle_age is not None:

        fresh = (
            0 <= float(candle_age) <= max_age
        )

    # --------------------------------------------------------
    # STRATEGY HANDOVER
    # --------------------------------------------------------

    higher_developing = flag(
        candidate.get(
            "higher_mode_developing", False
        )
    )

    breakout_ready = flag(
        candidate.get(
            "breakout_ready", False
        )
    )

    structure_ready = flag(
        candidate.get(
            "structure_ready", False
        )
    )

    scalp_ready = flag(
        candidate.get(
            "scalp_ready", False
        )
    )

    mode = str(
        candidate.get(
            "candidate_mode", "NONE"
        )
    ).upper()

    stage = str(
        candidate.get(
            "candidate_stage", "NONE"
        )
    ).upper()

    qualified = flag(
        candidate.get("qualified", False)
    )

    incoming_direction = str(
        candidate.get(
            "direction", "NONE"
        )
    ).upper()

    scalp_side = str(
        candidate.get(
            "scalp_direction_candidate",
            "NONE"
        )
    ).upper()

    # --------------------------------------------------------
    # ADJUSTABLE QUALITY CONFIGURATION
    # --------------------------------------------------------

    scalp_minimum = float(
        scalp.get(
            "quality_threshold", 70
        )
    )

    fee_coverage_enabled = flag(
        strategy.get(
            "signal_fee_coverage_enabled",
            True
        )
    )

    fee_multiplier = float(
        scalp.get(
            "minimum_fee_coverage_multiplier",
            2
        )
    )

    estimated_fee = candidate.get(
        "estimated_round_trip_fee_pct"
    )

    if estimated_fee is None:

        fee_sides = (
            int(flag(
                scalp.get(
                    "include_entry_fee", True
                )
            ))

            + int(flag(
                scalp.get(
                    "include_exit_fee", True
                )
            ))
        )

        estimated_fee = (

            float(
                scalp.get(
                    "estimated_taker_fee_percent",
                    0.08
                )
            ) * fee_sides

            + float(
                scalp.get(
                    "estimated_slippage_percent",
                    0.0
                )
            )
        )

    estimated_fee = float(estimated_fee)

    required_move_pct = (
        estimated_fee * fee_multiplier
    )

    # Diagnostic only.
    # No separate fee-verification admission gate.

    fee_estimate_verified = (
        math.isfinite(estimated_fee)
        and estimated_fee >= 0
    )

    # --------------------------------------------------------
    # SCALP SIDEWAYS CONFIGURATION
    # --------------------------------------------------------

    sideways = flag(
        analysis.get(
            "sideways_candidate",

            candidate.get(
                "sideways_candidate", False
            )
        )
    )

    sideways_required = flag(
        scalp.get(
            "require_sideways_market", True
        )
    )

    sideways_pass = (
        sideways or not sideways_required
    )

    # --------------------------------------------------------
    # ORIGINAL DIRECTION PERSISTENCE
    # --------------------------------------------------------

    direction_1m = (
        unit_6_v9_side(move_1m)
        if move_1m is not None
        else "NONE"
    )

    direction_5m = (
        unit_6_v9_side(move_5m)
        if move_5m is not None
        else "NONE"
    )

    direction_15m = (
        unit_6_v9_side(move_15m)
        if move_15m is not None
        else "NONE"
    )

    persistence_directions = (
        direction_1m,
        direction_5m,
        direction_15m
    )

    persistence_window = 3

    persistence_required = int(
        scalp.get(
            "persistence_required", 2
        )
    )

    persistence_confirmations = (

        sum(
            direction == scalp_side

            for direction
            in persistence_directions
        )

        if scalp_side in ("LONG", "SHORT")

        else 0
    )

    persistence_pass = (
        persistence_confirmations
        >= persistence_required
    )

    fifteen_minute_support_pass = (

        scalp_side in ("LONG", "SHORT")

        and direction_15m == scalp_side
    )

    momentum_conflict = (

        scalp_side in ("LONG", "SHORT")

        and direction_5m not in (
            scalp_side, "NONE"
        )
    )

    # ========================================================
    # 6.3 ORIGINAL 100-POINT SCALP QUALITY
    # ========================================================

    price_action_score = 0.0
    persistence_score = 0.0
    location_score = 0.0
    ema_score = 0.0
    volatility_score = 0.0

    compression_limit = float(
        scalp.get(
            "ema_compression_atr_max", 0.7
        )
    )

    compression_atr = a(
        "ema_compression_atr"
    )

    if (
        compression_atr is None

        and ema19 is not None
        and ema50 is not None

        and atr is not None
        and atr > 0
    ):

        compression_atr = (
            abs(ema19 - ema50) / atr
        )

    ema_compressed = (

        compression_atr is not None

        and compression_atr
        <= compression_limit
    )

    extension_atr = (

        abs(price - ema19) / atr

        if price is not None
        and ema19 is not None
        and atr is not None
        and atr > 0

        else None
    )

    extreme_extension = (

        extension_atr is not None

        and extension_atr > 1.5
    )

    spike_ratio = (

        abs(move_1m)

        / max(
            abs(move_5m) / 5.0,
            0.000001
        )

        if move_1m is not None
        and move_5m is not None

        else None
    )

    extreme_spike = (

        spike_ratio is not None

        and spike_ratio > 2.0
    )

    late_impulse = (
        extreme_extension
        and extreme_spike
    )

    scalp_move_minimum = float(
        scalp.get(
            "preliminary_move_5m_percent",
            0.015
        )
    )

    if scalp_side in ("LONG", "SHORT"):

        # PRICE ACTION: 30 POINTS

        if direction_5m == scalp_side:

            price_action_score += 15

        if direction_1m == scalp_side:

            price_action_score += 10

        if (
            move_5m is not None

            and abs(move_5m)
            >= scalp_move_minimum
        ):

            price_action_score += 5

        # PERSISTENCE: 20 POINTS

        persistence_score = (

            20.0
            * persistence_confirmations
            / persistence_window
        )

        # EMA LOCATION: 15 POINTS

        if price is not None:

            if ema19 is not None:

                if (
                    (
                        scalp_side == "LONG"
                        and price >= ema19
                    )

                    or

                    (
                        scalp_side == "SHORT"
                        and price <= ema19
                    )
                ):

                    location_score += 10

            if ema100 is not None:

                if (
                    (
                        scalp_side == "LONG"
                        and price >= ema100
                    )

                    or

                    (
                        scalp_side == "SHORT"
                        and price <= ema100
                    )
                ):

                    location_score += 5

        # EMA QUALITY: 15 POINTS

        if ema_compressed:

            ema_score += 10

        if (
            ema19 is not None
            and ema50 is not None
        ):

            if (
                (
                    scalp_side == "LONG"
                    and ema19 >= ema50
                )

                or

                (
                    scalp_side == "SHORT"
                    and ema19 <= ema50
                )
            ):

                ema_score += 5

        # VOLATILITY: 20 POINTS

        if (
            extension_atr is not None

            and not extreme_extension
        ):

            volatility_score += 10

        if (
            spike_ratio is not None

            and not extreme_spike
        ):

            volatility_score += 5

        if (
            extension_atr is not None

            and spike_ratio is not None

            and not late_impulse
        ):

            volatility_score += 5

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
    # 6.4 ORIGINAL STRATEGY-SPECIFIC FEE COVERAGE
    # ========================================================

    projected_move_pct = None

    fee_coverage_method = (
        "NOT_APPLICABLE"
    )

    target_price = None

    support = a("support20")
    resistance = a("resistance20")

    if (

        stage == "QUALIFIED"

        and mode in (
            "STRUCTURE", "BREAKOUT"
        )

        and incoming_direction in (
            "LONG", "SHORT"
        )

        and price is not None
        and price > 0

        and support is not None
        and resistance is not None

        and resistance > support > 0
    ):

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

            / price * 100.0
        )

    elif (

        mode == "SCALP"

        and stage == "PENDING_UNIT_6"
    ):

        fee_coverage_method = (
            "SCALP_5M_ATR"
        )

        if (
            move_5m is not None
            and atr_pct is not None
        ):

            projected_move_pct = min(

                abs(move_5m),

                atr_pct
            )

    fee_coverage_pass = (

        projected_move_pct is not None

        and fee_estimate_verified

        and projected_move_pct
        >= required_move_pct
    )

    effective_fee_pass = (

        fee_coverage_pass

        or not fee_coverage_enabled
    )

    # ========================================================
    # 6.5 FINAL STRATEGY ADMISSION
    # ========================================================

    execution_intent = False

    active_mode = "NONE"
    direction = "NONE"

    admission_reason = candidate.get(

        "qualification_reason",

        "NO_ACCEPTABLE_CANDIDATE"
    )

    # --------------------------------------------------------
    # QUALIFIED BREAKOUT OR STRUCTURE
    # --------------------------------------------------------

    if (

        qualified

        and stage == "QUALIFIED"

        and mode in (
            "BREAKOUT", "STRUCTURE"
        )

        and incoming_direction in (
            "LONG", "SHORT"
        )
    ):

        if effective_fee_pass:

            execution_intent = True

            active_mode = mode

            direction = incoming_direction

            admission_reason = (

                mode

                + "_QUALIFIED_FOR_NEXT_UNITS"
            )

        else:

            admission_reason = (
                "QUALIFIED_MODE_FEE_COVERAGE_FAILED"
            )

    # --------------------------------------------------------
    # SCALP FINAL QUALIFICATION
    # --------------------------------------------------------

    elif (

        mode == "SCALP"

        and stage == "PENDING_UNIT_6"
    ):

        # Developing higher modes are diagnostic.
        # They do not independently block SCALP.

        if not scalp_ready:

            admission_reason = (
                "SCALP_NOT_READY"
            )

        elif scalp_side not in (
            "LONG", "SHORT"
        ):

            admission_reason = (
                "SCALP_DIRECTION_MISSING"
            )

        elif not sideways_pass:

            admission_reason = (
                "SCALP_NOT_SIDEWAYS_MARKET"
            )

        elif momentum_conflict:

            admission_reason = (
                "SCALP_MOMENTUM_CONFLICT"
            )

        elif not persistence_pass:

            admission_reason = (
                "SCALP_PERSISTENCE_INSUFFICIENT"
            )

        elif not quality_pass:

            admission_reason = (
                "SCALP_QUALITY_BELOW_THRESHOLD"
            )

        elif not effective_fee_pass:

            admission_reason = (
                "SCALP_ESTIMATED_FEE_COVERAGE_FAILED"
            )

        else:

            execution_intent = True

            active_mode = "SCALP"

            direction = scalp_side

            admission_reason = (
                "SCALP_QUALIFIED_FOR_NEXT_UNITS"
            )

    elif stage == "DEVELOPING":

        admission_reason = (

            mode + "_DEVELOPING"
        )

    signal_qualified = execution_intent

    # ========================================================
    # 6.6 ORIGINAL QUALITY DETAILS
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

        "effective_fee_coverage_pass":
            effective_fee_pass,

        "fee_coverage_method":
            fee_coverage_method,
    }

    # ========================================================
    # 6.7 ORIGINAL UNIT 7 OUTPUT CONTRACT
    # ========================================================

    execution_candidate = {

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
                "qualification_reason",
                "UNKNOWN"
            ),

        "admission_reason":
            admission_reason,

        # Original exchange leverage interface.
        # No hardcoded leverage or new leverage gate.

        "leverage_target": None,

        "leverage_regime":
            "WEEX_EXCHANGE_SETTING",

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

        # Universal symbol handover

        "symbol":
            symbol,

        "market_symbol":
            symbol,

        "active_order_symbol":
            order_symbol,

        "execution_environment":
            environment,

        "live_mark_price":
            live_price,

        "latest_close":
            price,

        "atr14":
            atr,

        "atr_percent":
            atr_pct,

        "breakout_ready":
            breakout_ready,

        "structure_ready":
            structure_ready,

        "scalp_ready":
            scalp_ready,

        "scalp_direction":
            scalp_side,

        "sideways_required":
            sideways_required,

        "sideways_pass":
            sideways_pass,

        "signal_fee_coverage_enabled":
            fee_coverage_enabled,

        "fee_coverage_pass":
            fee_coverage_pass,

        "effective_fee_coverage_pass":
            effective_fee_pass,

        "fee_coverage_method":
            fee_coverage_method,

        "estimated_move_pct":
            projected_move_pct,

        "estimated_round_trip_fee_pct":
            estimated_fee,

        "required_move_pct":
            required_move_pct,

        "fee_estimate_verified":
            fee_estimate_verified,

        "target_price":
            target_price,
    }

    # ========================================================
    # 6.8 COMPACT RENDER REPORT
    # ========================================================

    report = {

        "MARKET SYMBOL":
            symbol,

        "ORDER SYMBOL":
            order_symbol,

        "EXECUTION ENVIRONMENT":
            environment,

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

        "ESTIMATED PRICE MOVE %":
            projected_move_pct,

        "ESTIMATED ROUND TRIP FEE %":
            estimated_fee,

        "REQUIRED FEE COVERAGE MOVE %":
            required_move_pct,

        "FEE COVERAGE PASS":
            fee_coverage_pass,

        "EFFECTIVE FEE COVERAGE PASS":
            effective_fee_pass,

        "FEE COVERAGE METHOD":
            fee_coverage_method,

        "LEVERAGE CONTROL":
            "WEEX EXCHANGE SETTING",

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

        "STATUS":
            "READY",
    }

    for name, value in report.items():

        log(

            "UNIT 6 "

            + name

            + " = "

            + str(value)
        )

    return execution_candidate


# ============================================================
# 6.9 SINGLE EXECUTION SEQUENCE
# ============================================================

FRESH_RECONSTRUCTION_EXECUTION_CANDIDATE = (

    fresh_reconstruction_unit_6(

        FRESH_RECONSTRUCTION_CONFIG,

        FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT,

        FRESH_RECONSTRUCTION_SIGNAL_CANDIDATE
    )
)


# ============================================================
# END COMPLETE UNIT 6
# UNIT 7 FOLLOWS
# ============================================================


# ============================================================
# START COMPLETE UNIT 7
# WEEX LEAN RECONSTRUCTION
# 37278 MODEL BASELINE
# DYNAMIC SIZING POLICY
# F19 F22 F23 F24 F25 F26 F27
# F37 F45 F47 F50 F52
# ============================================================

from decimal import Decimal


# ============================================================
# 7.1 DECIMAL CONVERSION
# ============================================================

def unit_7_v10_decimal(value, name="", allow_zero=False):

    return Decimal(str(value))


# ============================================================
# 7.2 DYNAMIC BACKUP MARGIN
# ============================================================

def unit_7_v10_backup_margin(
    available_balance,
    backup_percent
):

    return (
        Decimal(str(available_balance))
        * Decimal(str(backup_percent))
        / Decimal("100")
    )


# ============================================================
# 7.3 SHARED LIQUIDATION BUFFER
# ============================================================

def unit_7_v10_backup_trigger(
    liquidation_price,
    direction,
    buffer_percent
):

    liquidation = Decimal(str(liquidation_price))

    buffer = (
        Decimal(str(buffer_percent))
        / Decimal("100")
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

    return None


# ============================================================
# 7.4 REMAINING EXPOSURE CAPACITY
# ============================================================

def unit_7_v10_remaining_margin_capacity(
    account_equity,
    committed_margin,
    reserved_margin,
    exposure_cap_percent
):

    maximum_margin = (
        Decimal(str(account_equity))
        * Decimal(str(exposure_cap_percent))
        / Decimal("100")
    )

    remaining = (
        maximum_margin
        - Decimal(str(committed_margin))
        - Decimal(str(reserved_margin))
    )

    return max(Decimal("0"), remaining)


# ============================================================
# 7.5 MAIN DYNAMIC SIZING POLICY
# ============================================================

def fresh_reconstruction_unit_7(
    unit_2_config,
    unit_6_candidate
):

    config = unit_2_config
    signal = unit_6_candidate

    strategy = config.get("strategy", {})
    exchange = config.get("exchange", {})
    precision = config.get("market_precision", {})
    hedge = config.get("hedge", {})

    # --------------------------------------------------------
    # UNIT 6 DIRECT HANDOVER
    # --------------------------------------------------------

    intent = bool(
        signal.get("execution_intent", False)
    )

    qualified = bool(
        signal.get("signal_qualified", False)
    )

    mode = signal.get("active_mode", "NONE")

    direction = signal.get("direction", "NONE")

    admission = signal.get(
        "admission_reason",
        "NO_QUALIFIED_ENTRY_SIGNAL"
    )

    # --------------------------------------------------------
    # UNIVERSAL SYMBOL HANDOVER
    # --------------------------------------------------------

    market_symbol = exchange.get(
        "market_symbol",
        signal.get("symbol")
    )

    demo_symbol = exchange.get(
        "demo_order_symbol"
    )

    environment = config.get(
        "execution_environment",
        exchange.get("execution_environment")
    )

    order_symbol = exchange.get(
        "active_order_symbol",
        signal.get("active_order_symbol")
    )

    if not order_symbol:

        order_symbol = (
            demo_symbol
            if environment == "DEMO"
            else market_symbol
        )

    # --------------------------------------------------------
    # EXACT CONFIGURED E0 MARGIN
    # --------------------------------------------------------

    initial_margin = float(
        strategy.get(
            "initial_fixed_usdt",
            config.get("initial_usdt", 0.5)
        )
    )

    # No multiplier.
    # No automatic increase.
    # No automatic reduction.
    # Unit 8 handles acceptance of Render entry margin.

    # --------------------------------------------------------
    # DYNAMIC BACKUP POLICY
    # --------------------------------------------------------

    backup_count = int(
        strategy.get("max_backups", 5)
    )

    backup_percent = float(
        strategy.get("backup_margin_percent", 0.5)
    )

    buffer_percent = float(
        strategy.get("backup_buffer_percent", 0.3)
    )

    backup_enabled = strategy.get(
        "backup_execution_enabled", True
    )

    buffer_fraction = (
        Decimal(str(buffer_percent))
        / Decimal("100")
    )

    long_factor = float(
        Decimal("1") + buffer_fraction
    )

    short_factor = float(
        Decimal("1") - buffer_fraction
    )

    # --------------------------------------------------------
    # EXPOSURE CONFIGURATION
    # --------------------------------------------------------

    exposure_cap = float(
        strategy.get("exposure_cap_percent", 35)
    )

    exposure_max = float(
        strategy.get("exposure_cap_max_percent", 100)
    )

    # --------------------------------------------------------
    # CURRENT LEVERAGE HANDOVER
    # --------------------------------------------------------

    leverage_target = signal.get("leverage_target")

    long_leverage = strategy.get(
        "long_leverage",
        config.get("long_leverage")
    )

    short_leverage = strategy.get(
        "short_leverage",
        config.get("short_leverage")
    )

    exchange_leverage = signal.get(
        "exchange_leverage"
    )

    # Actual operating exchange leverage takes precedence
    # whenever supplied by the exchange account mechanism.

    if exchange_leverage is not None:

        leverage_target = exchange_leverage

    elif leverage_target is None:

        if direction == "LONG":

            leverage_target = long_leverage

        elif direction == "SHORT":

            leverage_target = short_leverage

    # --------------------------------------------------------
    # HEDGE AND RECOVERY POLICY HANDOVER
    # --------------------------------------------------------

    h1_atr = hedge.get(
        "h1_atr_multiplier",
        strategy.get("h1_atr_multiplier", 1.0)
    )

    h2_atr = hedge.get(
        "h2_atr_multiplier",
        strategy.get("h2_atr_multiplier", 2.0)
    )

    r1_atr = hedge.get(
        "r1_atr_multiplier",
        strategy.get("r1_atr_multiplier", -1.0)
    )

    r2_atr = hedge.get(
        "r2_atr_multiplier",
        strategy.get("r2_atr_multiplier", -2.0)
    )

    hedge_cycles = hedge.get(
        "hedge_cycles",
        strategy.get("hedge_cycles")
    )

    # --------------------------------------------------------
    # ORIGINAL UNIT 8 OUTPUT CONTRACT
    # --------------------------------------------------------

    output = {

        "unit_7_version":
            "UNIT7_V10_DYNAMIC",

        "status":
            "READY_FOR_BALANCE" if intent else "IDLE",

        "skip_reason":
            None if intent else admission,

        "active_mode":
            mode if intent else "NONE",

        "direction":
            direction if intent else "NONE",

        "execution_intent":
            intent,

        "signal_qualified":
            qualified,

        "unit_5_reason":
            signal.get("unit_5_reason"),

        "admission_reason":
            admission,

        "candidate_stage":
            signal.get("candidate_stage", "NONE"),

        "candidate_age_seconds":
            signal.get("candidate_age_seconds"),

        # SYMBOL AND ENVIRONMENT

        "symbol":
            market_symbol,

        "market_symbol":
            market_symbol,

        "demo_order_symbol":
            demo_symbol,

        "active_order_symbol":
            order_symbol,

        "execution_environment":
            environment,

        # E0 ENTRY

        "initial_fixed_usdt":
            initial_margin,

        "initial_usdt":
            initial_margin,

        "initial_margin_percent":
            strategy.get("initial_margin_percent", 5),

        # BACKUP POLICY

        "max_backups":
            backup_count,

        "backup_execution_enabled":
            backup_enabled,

        "backup_margin_percent":
            backup_percent,

        "backup_buffer_percent":
            buffer_percent,

        "backup_sizing_mode":
            "PERCENT_AVAILABLE_BALANCE",

        "backup_trigger_reference":
            "FRESH_WEEX_LIQUIDATION_PRICE",

        "backup_trigger_recalculation":
            "AFTER_PRECEDING_CONFIRMED_FILL",

        "backup_long_liquidation_factor":
            long_factor,

        "backup_short_liquidation_factor":
            short_factor,

        "backup_margin_usdt":
            None,

        "full_ladder_margin_usdt":
            None,

        "progressive_backup_funding":
            True,

        "full_ladder_reservation_required":
            False,

        # EXPOSURE POLICY

        "exposure_cap_percent":
            exposure_cap,

        "exposure_cap_max_percent":
            exposure_max,

        "exposure_cap_basis":
            "TRADING_ACCOUNT_EQUITY",

        "exposure_includes_initial":
            True,

        "exposure_includes_filled_backups":
            True,

        "exposure_includes_pending_margin":
            True,

        # CONTRACT PRECISION

        "quantity_step":
            precision.get("quantity_step"),

        "minimum_quantity":
            precision.get("minimum_quantity"),

        "price_step":
            precision.get("price_step"),

        "contract_multiplier":
            precision.get("contract_multiplier"),

        # LEVERAGE

        "leverage_target":
            leverage_target,

        "leverage_source":
            "WEEX_EXCHANGE_SETTING",

        "long_leverage":
            long_leverage,

        "short_leverage":
            short_leverage,

        "exchange_leverage":
            exchange_leverage,

        "exchange_leverage_verified":
            exchange_leverage is not None,

        # HEDGE POLICY HANDOVER

        "hedge_mode":
            "REVERSIBLE_ATR_TWO_STAGE",

        "hedge_cycles":
            hedge_cycles,

        "h1_atr_multiplier":
            h1_atr,

        "h2_atr_multiplier":
            h2_atr,

        "r1_atr_multiplier":
            r1_atr,

        "r2_atr_multiplier":
            r2_atr,

        "dynamic_atr":
            True,

        "recovery_reference":
            "ADVERSE_PEAK_PRICE",

        "backup_after":
            "R2",

        "shared_liquidation_buffer_percent":
            buffer_percent,

        # INDEPENDENT BACKUP TP POLICY

        "independent_backup_tp":
            True,

        "tp_allocation":
            strategy.get("tp_allocation"),

        "tp1_allocation_percent":
            strategy.get("tp1_allocation_percent"),

        "tp2_allocation_percent":
            strategy.get("tp2_allocation_percent"),

        "tp3_allocation_percent":
            strategy.get("tp3_allocation_percent"),

        "tp1_net_roi_floor_percent":
            strategy.get("tp1_net_roi_floor_percent"),

        "tp2_net_roi_floor_percent":
            strategy.get("tp2_net_roi_floor_percent"),

        # MARKET DATA HANDOVER

        "latest_close":
            signal.get("latest_close"),

        "live_mark_price":
            signal.get("live_mark_price"),

        "atr14":
            signal.get("atr14"),

        # ORIGINAL EXECUTION STATE FIELDS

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
            signal.get("classification_version"),

    }

    # ========================================================
    # 7.6 COMPACT RENDER REPORT
    # ========================================================

    report = {

        "MARKET_SYMBOL":
            market_symbol,

        "DEMO_ORDER_SYMBOL":
            demo_symbol,

        "ACTIVE_ORDER_SYMBOL":
            order_symbol,

        "EXECUTION_ENV":
            environment,

        "LONG LEVERAGE":
            long_leverage,

        "SHORT LEVERAGE":
            short_leverage,

        "EXCHANGE LEVERAGE":
            exchange_leverage,

        "LEVERAGE TARGET":
            leverage_target,

        "LEVERAGE SOURCE":
            output["leverage_source"],

        "E0 INITIAL USDT":
            initial_margin,

        "MAX BACKUPS":
            backup_count,

        "BACKUP ENABLED":
            backup_enabled,

        "BACKUP AVAILABLE BALANCE %":
            backup_percent,

        "BACKUP AFTER":
            "R2",

        "HEDGE CYCLES":
            hedge_cycles,

        "H1 ATR":
            h1_atr,

        "H2 ATR":
            h2_atr,

        "R1 ATR":
            r1_atr,

        "R2 ATR":
            r2_atr,

        "SHARED LIQUIDATION BUFFER %":
            buffer_percent,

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

        "INDEPENDENT BACKUP TP":
            True,

        "ACTIVE MODE":
            output["active_mode"],

        "DIRECTION":
            output["direction"],

        "EXECUTION INTENT":
            intent,

        "SKIP REASON":
            output["skip_reason"],

        "STATUS":
            output["status"],

    }

    for name, value in report.items():

        log(
            "UNIT 7 "
            + name
            + " = "
            + str(value)
        )

    return output


# ============================================================
# 7.7 DIRECT EXECUTION
# ============================================================

FRESH_RECONSTRUCTION_SIZING_CANDIDATE = (

    fresh_reconstruction_unit_7(

        FRESH_RECONSTRUCTION_CONFIG,

        FRESH_RECONSTRUCTION_EXECUTION_CANDIDATE

    )
)

# Legacy compatibility marker.
# No mandatory validation or synthetic execution.

FRESH_UNIT_7_VALIDATION_READY = True


# ============================================================
# END COMPLETE UNIT 7
# UNIT 8 FOLLOWS
# ============================================================
