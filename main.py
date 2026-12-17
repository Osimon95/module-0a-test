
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
