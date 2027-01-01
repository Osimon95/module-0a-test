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
        "H1_ATR_MULTIPLIER", 5.0
    )

    h2_atr = unit_2_setting(
        "H2_ATR_MULTIPLIER", 10.0
    )

    r1_atr = unit_2_setting(
        "R1_ATR_MULTIPLIER", -5.0
    )

    r2_atr = unit_2_setting(
        "R2_ATR_MULTIPLIER", -10.0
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

        # DECIMAL DIAGNOSTICS - LOG ONLY
    try:
        def decimal_failed(checks):
            return [
                name for name, passed in checks.items()
                if not passed
            ]

        precision_diag = config.get("market_precision", {})
        precision_symbol = precision_diag.get(
            "specifications_symbol",
            precision_diag.get("symbol")
        )

        precision_confirmed = bool(
            precision_diag.get("symbol_specifications_confirmed")
            and precision_symbol == market_symbol
        )

        tick_diag = (
            float(precision_diag["price_step"])
            if precision_confirmed
            and precision_diag.get("price_step")
            else None
        )

        if tick_diag is not None and not (
            math.isfinite(tick_diag) and tick_diag > 0
        ):
            tick_diag = None

        log("UNIT 4 DECIMAL MARKET " + market_symbol + " = " + str({
            "mark": live_mark,
            "last_OHLC": (
                latest["open"], latest["high"],
                latest["low"], latest_close
            ),
            "previous_close": previous_close,
            "ATR14": atr14,
            "ATR_pct": atr_percent,
            "tick": tick_diag,
            "tick_pct": tick_diag / latest_close * 100 if tick_diag else None,
            "ATR_ticks": atr14 / tick_diag if tick_diag else None,
            "precision_confirmed": precision_confirmed,
            "quantity_step": precision_diag.get("quantity_step") if precision_confirmed else None,
            "minimum_quantity": precision_diag.get("minimum_quantity") if precision_confirmed else None,
            "contract_value": precision_diag.get("contract_value") if precision_confirmed else None,
            "flat_close_transitions_last20": sum(
                x["close"] == y["close"]
                for x, y in zip(closed[-21:-1], closed[-20:])
            ),
            "EMA_sep_pct": separation,
            "moves_pct": moves,
            "votes": votes,
            "direction": direction,
        }))

        breakout_checks = {}
        structure_checks = {}

        for side_diag, breakout_distance_diag in (
            ("LONG", long_breakout_distance),
            ("SHORT", short_breakout_distance)
        ):

            fast_breakout_ok = (
                not b["require_fast_momentum"]
                or unit_4_v5_same_direction(
                    momentum_at(b["fast_momentum_minutes"]),
                    side_diag
                )
            )

            slow_breakout_ok = (
                not b["require_slow_momentum"]
                or unit_4_v5_same_direction(
                    momentum_at(b["slow_momentum_minutes"]),
                    side_diag
                )
            )

            breakout_checks[side_diag] = decimal_failed({
                "ATR_POSITIVE": atr14 > 0,
                "ENABLED": b["enabled"],
                "DIRECTION": direction == side_diag,
                "VOTES": votes_sufficient(side_diag, b["direction_votes_required"]),
                "FAST_MOMENTUM": fast_breakout_ok,
                "SLOW_MOMENTUM": slow_breakout_ok,
                "MIN_ATR_PCT": atr_percent >= breakout_atr_min,
                "CONFIRMATION_DISTANCE": breakout_distance_diag > confirmation,
                "MAX_EXTENSION": breakout_distance_diag <= breakout_max_extension,
            })

            signed_diag = atr_ratio(
                latest_close - ema19
                if side_diag == "LONG"
                else ema19 - latest_close
            )

            pullback_diag = (
                abs(signed_diag) <= structure_pullback
            )

            continuation_diag = (
                s["allow_continuation_entry"]
                and 0 <= signed_diag <= structure_max_extension
            )

            structure_checks[side_diag] = decimal_failed({
                "ATR_POSITIVE": atr14 > 0,
                "ENABLED": s["enabled"],
                "EMA_SIDE": structure_side == side_diag,
                "DIRECTION": direction == side_diag,
                "VOTES": votes_sufficient(side_diag, s["direction_votes_required"]),
                "FAST_MOMENTUM": not s["require_fast_momentum"] or unit_4_v5_same_direction(fast_structure_move, side_diag),
                "SLOW_MOMENTUM": not s["require_slow_momentum"] or unit_4_v5_same_direction(slow_structure_move, side_diag),
                "MIN_EMA_SEP_PCT": separation >= structure_min_separation,
                "MAX_EXTENSION": abs(signed_diag) <= structure_max_extension,
                "PULLBACK_OR_CONTINUATION": pullback_diag or continuation_diag,
            })

        log("UNIT 4 DECIMAL BREAKOUT " + market_symbol + " = " + str({
            "support": support,
            "resistance": resistance,
            "distance_ATR": (
                long_breakout_distance,
                short_breakout_distance
            ),
            "confirm_ATR": confirmation,
            "max_ATR": breakout_max_extension,
            "develop_proximity_ATR": proximity,
            "ATR_pct_min": breakout_atr_min,
            "confirmed": (
                breakout_confirmed_long,
                breakout_confirmed_short
            ),
            "developing": (
                breakout_developing_long,
                breakout_developing_short
            ),
            "failed_confirmation_checks": breakout_checks,
        }))

        log("UNIT 4 DECIMAL STRUCTURE " + market_symbol + " = " + str({
            "EMA_side": structure_side,
            "EMA_sep_pct": separation,
            "min_EMA_sep_pct": structure_min_separation,
            "signed_LONG_distance_ATR": atr_ratio(latest_close - ema19),
            "pullback_ATR": structure_pullback,
            "max_extension_ATR": structure_max_extension,
            "momentum_pct": (
                fast_structure_move,
                slow_structure_move
            ),
            "developing": (
                structure_developing_long,
                structure_developing_short
            ),
            "failed_checks": structure_checks,
        }))

        log("UNIT 4 DECIMAL SCALP " + market_symbol + " = " + str({
            "EMA_compression_ATR": (
                compression_atr,
                p["ema_compression_atr_max"]
            ),
            "range_ATR": (
                scalp_range_atr,
                p["range_atr_max"]
            ),
            "momentum15_ATR": (
                momentum15_atr,
                p["momentum_atr_max"]
            ),
            "higher_mode_developing": higher_mode_developing,
            "sideways": sideways_candidate,
            "failed_sideways_checks": decimal_failed({
                "ATR_POSITIVE": atr14 > 0,
                "ENABLED": p["enabled"],
                "EMA_COMPRESSION": compression_atr <= p["ema_compression_atr_max"],
                "RANGE": scalp_range_atr <= p["range_atr_max"],
                "MOMENTUM15": momentum15_atr <= p["momentum_atr_max"],
                "HIGHER_MODES_CLEAR": not higher_mode_developing,
            }),
        }))

    except Exception as decimal_diag_error:
        log(
            "UNIT 4 DECIMAL DIAGNOSTIC ONLY ERROR = "
            + str(decimal_diag_error)
        )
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

        # DECIMAL DIAGNOSTICS - LOG ONLY
    try:
        def decimal_failed(checks):
            return [
                name for name, passed in checks.items()
                if not passed
            ]

        log("UNIT 5 DECIMAL BREAKOUT " + symbol + " = " + str({
            "side": breakout_side,
            "direction_evidence": direction_evidence,
            "votes": (long_votes, short_votes),
            "developing_side": developing_breakout_direction,
            "qualified": breakout_qualified,
            "failed_checks": decimal_failed({
                "ENABLED": breakout_enabled,
                "CONFIRMED_SIDE": breakout_side != "NONE",
                "DIRECTION_MATCH": breakout_side == direction_evidence,
                "VOTES": breakout_votes_ok,
            }),
        }))

        log("UNIT 5 DECIMAL STRUCTURE " + symbol + " = " + str({
            "side": structure_side,
            "direction_evidence": direction_evidence,
            "extension_ATR": (
                extension_atr,
                max_structure_extension
            ),
            "qualified": structure_qualified,
            "failed_checks": decimal_failed({
                "ENABLED": structure_enabled,
                "VALID_SIDE": structure_side in ("LONG", "SHORT"),
                "DIRECTION_MATCH": structure_side == direction_evidence,
                "UNIT4_STRUCTURE_EVIDENCE": structure_developing_same_side,
                "VOTES": structure_votes_ok,
                "MAX_EXTENSION": structure_extension_ok,
            }),
        }))

        log("UNIT 5 DECIMAL SCALP " + symbol + " = " + str({
            "EMA_sep_pct_actual_min": (
                separation,
                scalp_ema_min
            ),
            "move5_pct_actual_min": (
                scalp_move,
                scalp_move_min
            ),
            "direction_1m_5m_15m": (
                directions[1],
                directions[5],
                directions[15]
            ),
            "preliminary_side": scalp_direction_candidate,
            "original_signal": original_scalp_signal,
            "price_first_signal": price_first_scalp_signal,
            "failed_original_checks": decimal_failed({
                "EMA_MOMENTUM_SIDE": scalp_direction in ("LONG", "SHORT"),
                "EMA_SEPARATION_PCT": separation >= scalp_ema_min,
                "MOVE5_PCT": scalp_move >= scalp_move_min,
            }),
            "failed_price_first_checks": decimal_failed({
                "MOVE5_SIDE": directions[5] in ("LONG", "SHORT"),
                "MOVE5_PCT": scalp_move >= scalp_move_min,
                "MOVE1_MOVE5_AGREEMENT": directions[1] == directions[5],
            }),
            "enabled": scalp_enabled,
            "preliminary": scalp_preliminary,
            "sideways_required": scalp_require_sideways,
            "sideways_pass": scalp_sideways_ok,
            "higher_mode_developing": higher_mode_developing,
            "candidate": (
                candidate_mode,
                candidate_stage
            ),
        }))

    except Exception as decimal_diag_error:
        log(
            "UNIT 5 DECIMAL DIAGNOSTIC ONLY ERROR = "
            + str(decimal_diag_error)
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

        "support20":
            support,

        "resistance20":
            resistance,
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

# ============================================================
# UNIT 7 SHARED HEDGE CONFIGURATION
# UNIT 7 AND UNIT 14 ATR RECONCILIATION
# ============================================================

import os
import sqlite3

from decimal import Decimal


UNIT14_ATR_CONFIG_PATH = (
    "/var/data/unit14_atr_configuration.sqlite3"
)

UNIT14_ATR_LAST_INPUT = None

UNIT14_ATR_ACCEPTED = None

UNIT14_ATR_PENDING_NOTICE = None


def unit_14_parse_atr_thresholds(raw):

    values = tuple(
        Decimal(value.strip())
        for value in str(raw).split(",")
    )

    if len(values) != 4:

        raise ValueError(
            "Expected four ATR thresholds"
        )

    if not all(
        value.is_finite()
        for value in values
    ):

        raise ValueError(
            "ATR thresholds must be finite"
        )

    h1, h2, r1, r2 = values

    if not (
        Decimal("0") < h1 < h2
        and r2 < r1 < Decimal("0")
    ):

        raise ValueError(
            "Required: H2 > H1 > 0; R2 < R1 < 0"
        )

    return values


def weex_accepted_hedge_atr(config=None):

    global UNIT14_ATR_LAST_INPUT
    global UNIT14_ATR_ACCEPTED
    global UNIT14_ATR_PENDING_NOTICE

    config = (
        config
        or globals().get("_UNIT14_CONFIG")
        or globals().get(
            "FRESH_RECONSTRUCTION_CONFIG",
            {}
        )
    )

    raw = os.getenv(
        "HEDGE_ATR_THRESHOLDS",
        "5,10,-5,-10"
    ).strip()

    if (
        raw == UNIT14_ATR_LAST_INPUT
        and UNIT14_ATR_ACCEPTED is not None
    ):

        return UNIT14_ATR_ACCEPTED.copy()

    os.makedirs(
        os.path.dirname(
            UNIT14_ATR_CONFIG_PATH
        ) or ".",
        exist_ok=True
    )

    db = sqlite3.connect(
        UNIT14_ATR_CONFIG_PATH,
        timeout=10
    )

    try:

        db.execute(
            """
            CREATE TABLE IF NOT EXISTS
                accepted_atr_configuration (
                    id INTEGER PRIMARY KEY,
                    value TEXT NOT NULL
                )
            """
        )

        row = db.execute(
            """
            SELECT value
            FROM accepted_atr_configuration
            WHERE id = 1
            """
        ).fetchone()

        try:

            previous = unit_14_parse_atr_thresholds(
                row[0] if row else "5,10,-5,-10"
            )

        except (ValueError, ArithmeticError):

            previous = unit_14_parse_atr_thresholds(
                "5,10,-5,-10"
            )

        try:

            accepted = unit_14_parse_atr_thresholds(
                raw
            )

            status = "ACCEPTED"

            reason = "VALID_CONFIGURATION"

        except Exception as exc:

            accepted = previous

            status = "REJECTED"

            reason = str(exc)

        accepted_text = ",".join(
            str(value)
            for value in accepted
        )

        db.execute(
            """
            INSERT INTO accepted_atr_configuration
                (id, value)
            VALUES (1, ?)
            ON CONFLICT(id)
            DO UPDATE SET value = excluded.value
            """,
            (accepted_text,)
        )

        db.commit()

    finally:

        db.close()

    h1, h2, r1, r2 = accepted

    UNIT14_ATR_ACCEPTED = {
        "h1": h1,
        "h2": h2,
        "r1": r1,
        "r2": r2,
    }

    UNIT14_ATR_LAST_INPUT = raw

    UNIT14_ATR_PENDING_NOTICE = (
        f"HEDGE ATR CONFIGURATION {status}\n"
        f"Requested: {raw}\n"
        f"H1: {h1:+f} ATR\n"
        f"H2: {h2:+f} ATR\n"
        f"R1: {r1:+f} ATR\n"
        f"R2: {r2:+f} ATR\n"
        f"Reason: {reason}"
    )

    print(
        "UNIT 14 ATR CONFIGURATION STATUS =",
        status,
        flush=True
    )

    print(
        "UNIT 14 REQUESTED ATR THRESHOLDS =",
        raw,
        flush=True
    )

    print(
        "UNIT 14 ACCEPTED ATR THRESHOLDS =",
        accepted_text,
        flush=True
    )

    return UNIT14_ATR_ACCEPTED.copy()


# ============================================================
# SHARED RENDER HEDGE STAGE MODES
# ============================================================

def unit_7_hedge_stage_modes(config=None):

    config = config or {}

    stages = (
        "H1",
        "H2",
        "R1",
        "R2"
    )

    raw = os.getenv(
        "HEDGE_STAGE_MODES"
    )

    if raw is None:

        raw = config.get(
            "strategy",
            {}
        ).get(
            "hedge_stage_modes",
            "MONITOR"
        )

    modes = dict.fromkeys(
        stages,
        "MONITOR"
    )

    def normalize(value):

        mode = str(value).strip().upper()

        if mode == "MONITORING":

            mode = "MONITOR"

        return (
            mode
            if mode in (
                "MONITOR",
                "DEMO",
                "PAUSE"
            )
            else "MONITOR"
        )

    if isinstance(raw, dict):

        entries = raw.items()

    elif ":" not in str(raw):

        return dict.fromkeys(
            stages,
            normalize(raw)
        )

    else:

        entries = (
            item.split(":", 1)
            for item in str(raw).split(",")
            if ":" in item
        )

    for stage, mode in entries:

        stage = str(stage).strip().upper()

        if stage in modes:

            modes[stage] = normalize(mode)

    return modes


# ============================================================
# END SHARED HEDGE CONFIGURATION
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

    accepted_atr = weex_accepted_hedge_atr(
        config
    )

    h1_atr = float(accepted_atr["h1"])

    h2_atr = float(accepted_atr["h2"])

    r1_atr = float(accepted_atr["r1"])

    r2_atr = float(accepted_atr["r2"])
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



# ============================================================
# START COMPLETE UNIT 8
# WEEX LEAN RECONSTRUCTION - 37278 MODEL
# ACCOUNT, SYMBOL, LEVERAGE AND ENTRY SIZING
# ============================================================

import os
import re
import json
import time
import hmac
import hashlib
import base64
import sqlite3
import urllib.request
import urllib.error

from datetime import datetime, timezone
from decimal import (
    Decimal,
    InvalidOperation,
    ROUND_FLOOR,
    ROUND_CEILING
)
from urllib.parse import urlencode


# ============================================================
# 8.1 NUMERIC CONVERSION
# ============================================================

def unit_8_v6_decimal(value, name="", allow_zero=False):

    number = Decimal(str(value))

    if not number.is_finite():
        raise ValueError(name)

    if number < 0 or (number == 0 and not allow_zero):
        raise ValueError(name)

    return number


# ============================================================
# 8.2 CREDENTIAL SELECTION
# ============================================================

def unit_8_credentials(config=None):

    config = config or FRESH_RECONSTRUCTION_CONFIG

    demo = config.get("execution_environment") == "DEMO"

    if demo:
        return (
            os.getenv("WEEX_DEMO_API_KEY")
            or os.getenv("WEEX_API_KEY"),

            os.getenv("WEEX_DEMO_API_SECRET")
            or os.getenv("WEEX_API_SECRET"),

            os.getenv("WEEX_DEMO_API_PASSPHRASE")
            or os.getenv("WEEX_API_PASSPHRASE"),
        )

    return (
        os.getenv("WEEX_LIVE_API_KEY"),
        os.getenv("WEEX_LIVE_API_SECRET"),
        os.getenv("WEEX_LIVE_API_PASSPHRASE"),
    )


# ============================================================
# 8.3 SHARED SIGNED GET REQUEST
# ============================================================

def unit_8_v6_signed_get(
    path,
    params=None,
    config=None,
    base_url="https://api-contract.weex.com"
):

    config = config or FRESH_RECONSTRUCTION_CONFIG

    demo = config.get("execution_environment") == "DEMO"

    if path.endswith("/balance"):
        path = (
            "/capi/v3/sim/balance"
            if demo else
            "/capi/v3/account/balance"
        )

    elif path.endswith("/position/allPosition"):
        path = (
            "/capi/v3/sim/position/allPosition"
            if demo else
            "/capi/v3/account/position/allPosition"
        )

    key, secret, phrase = unit_8_credentials(config)

    if not all((key, secret, phrase)):
        raise RuntimeError("API_CREDENTIALS_MISSING")

    query = urlencode(params or {})
    target = path + ("?" + query if query else "")
    timestamp = str(int(time.time() * 1000))

    signature = base64.b64encode(
        hmac.new(
            secret.encode(),
            (timestamp + "GET" + target).encode(),
            hashlib.sha256
        ).digest()
    ).decode()

    request = urllib.request.Request(
        base_url.rstrip("/") + target,
        method="GET",
        headers={
            "ACCESS-KEY": key,
            "ACCESS-SIGN": signature,
            "ACCESS-PASSPHRASE": phrase,
            "ACCESS-TIMESTAMP": timestamp,
            "Content-Type": "application/json",
            "locale": "en-US",
        }
    )

    with urllib.request.urlopen(
        request, timeout=12
    ) as response:

        payload = json.loads(response.read().decode())

    if isinstance(payload, dict):

        code = payload.get("code")

        if code is not None and str(code) not in (
            "0", "200", "00000"
        ):
            raise RuntimeError("WEEX API CODE " + str(code))

        return payload.get("data", payload)

    return payload


# ============================================================
# 8.4 PUBLIC MARKET INFORMATION
# ============================================================

def unit_8_public_get(path, params=None):

    query = urlencode(params or {})

    request = urllib.request.Request(
        "https://api-contract.weex.com"
        + path
        + ("?" + query if query else ""),
        headers={"Accept": "application/json"},
        method="GET"
    )

    with urllib.request.urlopen(
        request, timeout=12
    ) as response:

        payload = json.loads(response.read().decode())

    if isinstance(payload, dict):
        return payload.get("data", payload)

    return payload


def unit_8_contract_precision(contract):

    if str(
        contract.get("quoteAsset", "USDT")
    ).upper() != "USDT":

        raise ValueError("NOT_USDT_QUOTED")

    def step_value(increment, precision):

        raw = contract.get(increment)

        if raw is not None:

            return unit_8_v6_decimal(
                raw,
                increment
            )

        index = Decimal(
            str(contract[precision])
        )

        if (
            not index.is_finite()
            or index != index.to_integral_value()
            or not -18 <= index <= 18
        ):

            raise ValueError(
                "INVALID_" + precision
            )

        return Decimal("1").scaleb(
            -int(index)
        )

    return {

        "quantity_step": step_value(
            "size_increment",
            "quantityPrecision"
        ),

        "price_step": step_value(
            "tick_size",
            "pricePrecision"
        ),

        "minimum_quantity": unit_8_v6_decimal(
            contract["minOrderSize"],
            "MINIMUM_ORDER_SIZE"
        ),

        "contract_value": unit_8_v6_decimal(
            contract.get("contractVal", 1),
            "CONTRACT_VALUE"
        ),

    }
def unit_8_verify_market_contract(market_symbol):

    result = {
        "market_symbol": market_symbol,
        "market_verified": False,
        "api_trading_enabled": None,
        "demo_contract_verified": False,
        "contract": None,
        "reason": "NOT_CHECKED",
    }

    try:
        data = unit_8_public_get(
            "/capi/v3/market/exchangeInfo",
            {"symbol": market_symbol}
        )

        contract = next(
            (
                item for item in data.get("symbols", [])
                if item.get("symbol") == market_symbol
            ),
            None
        )

        result.update({
            "contract": contract,
            "market_verified": contract is not None,
            "reason": (
                "MARKET_CONTRACT_FOUND"
                if contract else
                "MARKET_CONTRACT_NOT_FOUND"
            ),
        })

    except Exception as exc:
        result["reason"] = str(exc)

    return result


# ============================================================
# 8.5 UNIVERSAL AUTOMATIC SYMBOL MAPPING
# ============================================================

def unit_8_discover_demo_contract(market_symbol):

    market = str(market_symbol or "").strip().upper()

    market = market.replace("/", "").replace("-", "")

    demo = (
        market[:-4] + "SUSDT"
        if market.endswith("USDT")
        else market
    )

    return {
        "market_symbol": market,
        "demo_symbol": demo,
        "candidate_ready": bool(market),
        "verified": False,
        "directory_verified": False,
        "source": "AUTOMATIC_SUSDT_MAPPING",
        "reason": "DEMO_CANDIDATE_READY",
        "matches": [demo] if demo else [],
        "errors": [],
    }


# ============================================================
# 8.6 SYMBOL PERSISTENCE
# ============================================================

def unit_8_symbol_switch_db():

    db = sqlite3.connect(
        "/var/data/weex_symbol_switch.sqlite3",
        timeout=10
    )

    db.execute("""
        CREATE TABLE IF NOT EXISTS symbol_switch (
            id INTEGER PRIMARY KEY,
            active_market TEXT NOT NULL,
            active_demo TEXT NOT NULL,
            queued_market TEXT,
            queued_demo TEXT,
            updated_at TEXT NOT NULL
        )
    """)

    db.execute("""
        CREATE TABLE IF NOT EXISTS symbol_events (
            event_id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_type TEXT NOT NULL,
            message TEXT NOT NULL,
            delivered INTEGER NOT NULL DEFAULT 0
        )
    """)

    db.execute("""
        CREATE TABLE IF NOT EXISTS unit8_entry_margin_state (
            scope TEXT PRIMARY KEY,
            accepted_margin TEXT,
            last_request TEXT,
            last_decision TEXT
        )
    """)

    db.commit()
    return db


def unit_8_symbol_event(db, event_type, message):

    last = db.execute("""
        SELECT event_type, message
        FROM symbol_events
        ORDER BY event_id DESC
        LIMIT 1
    """).fetchone()

    if last != (event_type, message):

        db.execute("""
            INSERT INTO symbol_events (
                event_type, message, delivered
            ) VALUES (?, ?, 0)
        """, (event_type, message))

        log("UNIT 8 CONFIG EVENT = " + message)


def unit_8_symbol_switch(
    requested_market,
    requested_demo,
    positions,
    positions_verified,
    contract_verified=False,
    candidate_ready=False,
    config=None
):

    config = config or FRESH_RECONSTRUCTION_CONFIG
    exchange = config["exchange"]

    active_market = exchange.get("market_symbol")
    active_demo = exchange.get("demo_order_symbol")

    queued_market = None
    queued_demo = None

    status = "POSITION_VERIFICATION_PENDING"

    db = None

    try:
        db = unit_8_symbol_switch_db()

        with db:

            row = db.execute("""
                SELECT active_market, active_demo,
                       queued_market, queued_demo
                FROM symbol_switch
                WHERE id = 1
            """).fetchone()

            if row and row[0]:

                active_market, active_demo = row[:2]
                queued_market, queued_demo = row[2:]

            requested = (requested_market, requested_demo)
            active = (active_market, active_demo)

            if not positions_verified:

                status = "POSITION_VERIFICATION_PENDING"

            elif requested == active:

                queued_market = queued_demo = None
                status = "SYMBOL_READY"

            elif positions:

                changed_queue = (
                    queued_market,
                    queued_demo
                ) != requested

                queued_market, queued_demo = requested

                status = "SYMBOL_CHANGE_QUEUED"

                if changed_queue:

                    unit_8_symbol_event(

                        db,

                        status,

                        "WEEX symbol change queued: "
                        + requested_market
                        + ". Existing position management continues."

                    )

            else:

                check = (
                    {"market_verified": True}
                    if contract_verified else
                    unit_8_verify_market_contract(
                        requested_market
                    )
                )

                if check.get("market_verified"):

                    active_market, active_demo = requested
                    queued_market = queued_demo = None

                    status = "SYMBOL_ACCEPTED"

                    unit_8_symbol_event(
                        db,
                        status,
                        "WEEX symbol accepted: "
                        + requested_market
                    )

                elif check.get("reason") == (
                    "MARKET_CONTRACT_NOT_FOUND"
                ):

                    status = "SYMBOL_REJECTED"
                    queued_market = queued_demo = None

                    unit_8_symbol_event(
                        db,
                        status,
                        "WEEX symbol rejected: "
                        + requested_market
                        + ". Previous symbol retained."
                    )

                else:

                    status = "SYMBOL_CHANGE_PENDING"
                    queued_market, queued_demo = requested

            db.execute("""
                INSERT INTO symbol_switch (
                    id, active_market, active_demo,
                    queued_market, queued_demo, updated_at
                )
                VALUES (1, ?, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    active_market=excluded.active_market,
                    active_demo=excluded.active_demo,
                    queued_market=excluded.queued_market,
                    queued_demo=excluded.queued_demo,
                    updated_at=excluded.updated_at
            """, (
                active_market or "",
                active_demo or "",
                queued_market,
                queued_demo,
                datetime.now(timezone.utc).isoformat()
            ))

    except Exception as exc:

        status = "SYMBOL_STATE_PENDING"
        log("UNIT 8 SYMBOL STATE = " + str(exc))

    finally:
        if db is not None:
            db.close()

    return {
        "status": status,
        "active_market_symbol": active_market,
        "active_demo_symbol": active_demo,
        "requested_market_symbol": requested_market,
        "requested_demo_symbol": requested_demo,
        "queued_market_symbol": queued_market,
        "queued_demo_symbol": queued_demo,
        "position_flat_verified": (
            positions_verified and not positions
        ),
        "contract_verified": contract_verified,
    }


# ============================================================
# 8.7 EXISTING TELEGRAM EVENT DELIVERY
# ============================================================

def unit_8_symbol_telegram_flush():

    sender = globals().get("unit15_telegram")

    if not callable(sender):
        return 0

    delivered = 0
    db = None

    try:
        db = unit_8_symbol_switch_db()

        rows = db.execute("""
            SELECT event_id, message
            FROM symbol_events
            WHERE delivered = 0
            ORDER BY event_id
        """).fetchall()

        for event_id, message in rows:

            if sender(message) is not True:
                break

            with db:
                db.execute("""
                    UPDATE symbol_events
                    SET delivered = 1
                    WHERE event_id = ?
                """, (event_id,))

            delivered += 1

    except Exception as exc:

        log("UNIT 8 TELEGRAM EVENT = " + str(exc))

    finally:
        if db is not None:
            db.close()

    return delivered


# ============================================================
# 8.8 RENDER LEVERAGE
# ============================================================

def unit_8_v6_render_leverage(config=None):

    config = config or FRESH_RECONSTRUCTION_CONFIG

    strategy = config.get("strategy", {})
    leverage = config.get("leverage", {})

    def read(side):

        raw = os.getenv(
            "WEEX_DEMO_" + side.upper() + "_LEVERAGE"
        )

        if raw is None:
            raw = strategy.get(
                "leverage_" + side,
                leverage.get(side)
            )

        if raw is None:
            return None

        try:
            return unit_8_v6_decimal(raw, side)
        except Exception:
            return None

    return read("long"), read("short")


# ============================================================
# 8.9 CURRENT OPERATING EXCHANGE LEVERAGE
# ============================================================

def unit_8_inspect_demo_contract(demo_symbol, config=None):

    result = {
        "symbol": demo_symbol,
        "status": "UNVERIFIED",
        "authenticated_read": False,
        "symbol_returned": False,
        "execution_verified": False,
        "reason": "NOT_CHECKED",
        "configuration": None,
    }

    try:
        data = unit_8_v6_signed_get(
            "/capi/v3/account/symbolConfig",
            {"symbol": demo_symbol},
            config
        )

        rows = data if isinstance(data, list) else [data]

        record = next(
            (
                item for item in rows
                if isinstance(item, dict)
                and str(
                    item.get("symbol", "")
                ).upper() == demo_symbol
            ),
            None
        )

        result.update({
            "authenticated_read": True,
            "symbol_returned": record is not None,
            "configuration": record,
            "status": "READ_COMPLETE",
            "reason": (
                "ACCOUNT_CONFIG_SYMBOL_MATCH"
                if record else
                "ACCOUNT_CONFIG_SYMBOL_NOT_CONFIRMED"
            ),
        })

    except Exception as exc:

        result["reason"] = str(exc)

        cfg = config or FRESH_RECONSTRUCTION_CONFIG

    def leverage_count(record):
        fields = (
            ("crossLeverage", "crossLeverage")
            if record.get("marginType") == "CROSSED"
            else (
                "isolatedLongLeverage",
                "isolatedShortLeverage"
            )
        )

        count = 0

        for field in fields:
            try:
                unit_8_v6_decimal(
                    record.get(field), field
                )
                count += 1
            except Exception:
                pass

        return count

    original = result.get("configuration") or {}

    if original:
        result["read_base_url"] = (
            "https://api-contract.weex.com"
        )
        result["read_symbol"] = demo_symbol

    if (
        cfg.get("execution_environment") == "DEMO"
        and leverage_count(original) < 2
    ):
        market = (
            cfg.get("exchange") or {}
        ).get("market_symbol")

        if market:
            try:
                data = unit_8_v6_signed_get(
                    "/capi/v3/account/symbolConfig",
                    {"symbol": market},
                    cfg,
                    base_url="https://api-sim.weex.com",
                )

                rows = (
                    data if isinstance(data, list)
                    else [data]
                )

                record = next(
                    (
                        r for r in rows
                        if isinstance(r, dict)
                        and str(
                            r.get("symbol", "")
                        ).upper() == market.upper()
                    ),
                    None,
                )

                if (
                    record
                    and leverage_count(record)
                    > leverage_count(original)
                ):
                    result.update(
                        authenticated_read=True,
                        symbol_returned=True,
                        configuration=record,
                        status="READ_COMPLETE",
                        reason="ACCOUNT_CONFIG_SYMBOL_MATCH",
                        read_base_url="https://api-sim.weex.com",
                        read_symbol=market,
                    )

            except Exception as exc:
                result["simulation_config_error"] = str(exc)
    return result


def unit_8_demo_contract_diagnostics(
    discovery, account, inspection=None
):

    inspection = inspection or {}

    return {
        "demo_symbol": discovery.get("demo_symbol"),
        "directory_verified": discovery.get(
            "directory_verified", False
        ),
        "account_verified": account.get(
            "demo_balance_verified", False
        ),
        "positions_verified": account.get(
            "demo_positions_verified", False
        ),
        "authenticated_read": inspection.get(
            "authenticated_read", False
        ),
        "authenticated_symbol_match": inspection.get(
            "symbol_returned", False
        ),
        "execution_verified": False,
        "status": inspection.get("status", "UNVERIFIED"),
    }


def unit_8_current_leverage(symbol, positions, config):

    inspection = unit_8_inspect_demo_contract(
        symbol, config
    )

    record = inspection.get("configuration") or {}

    def positive(value):

        try:
            return unit_8_v6_decimal(value, "LEVERAGE")

        except Exception:
            return None

    if record.get("marginType") == "CROSSED":

        long_value = positive(record.get("crossLeverage"))
        short_value = long_value

    else:

        long_value = positive(
            record.get("isolatedLongLeverage")
        )

        short_value = positive(
            record.get("isolatedShortLeverage")
        )

    for position in positions:

        if position.get("symbol") != symbol:
            continue

        value = positive(position.get("leverage"))

        if value is None:
            continue

        side = position.get("side") or position.get("positionSide")

        if side == "LONG" and long_value is None:
            long_value = value

        elif side == "SHORT" and short_value is None:
            short_value = value

    return long_value, short_value, inspection


# ============================================================
# 8.10 UNIVERSAL SYMMETRICAL QUANTITY
# ============================================================

def unit_8_v6_quantity(
    margin,
    leverage,
    price,
    quantity_step,
    minimum_quantity,
    contract_multiplier=1
):

    margin = unit_8_v6_decimal(margin, "MARGIN")
    leverage = unit_8_v6_decimal(leverage, "LEVERAGE")
    price = unit_8_v6_decimal(price, "PRICE")
    step = unit_8_v6_decimal(quantity_step, "STEP")
    minimum = unit_8_v6_decimal(minimum_quantity, "MINIMUM")

    multiplier = unit_8_v6_decimal(
        contract_multiplier, "MULTIPLIER"
    )

    raw_quantity = (
        margin * leverage / (price * multiplier)
    )

    symmetrical_step = step * 2

    normalized = (
        raw_quantity / symmetrical_step
    ).to_integral_value(
        rounding=ROUND_FLOOR
    ) * symmetrical_step

    executable_minimum = (
        minimum / step
    ).to_integral_value(
        rounding=ROUND_CEILING
    ) * step * 2

    required_margin = (
        executable_minimum
        * price
        * multiplier
        / leverage
    )

    return {
        "raw_quantity": raw_quantity,
        "quantity": normalized,
        "minimum_quantity": executable_minimum,
        "minimum_margin_required": required_margin,
        "minimum_quantity_pass": (
            normalized >= executable_minimum
        ),
        "symmetrical_step": symmetrical_step,
        "actual_margin": (
            normalized * price * multiplier / leverage
        ),
    }


# ============================================================
# 8.11 ENTRY MARGIN ACCEPTANCE AND PERSISTENCE
# ============================================================

def unit_8_entry_margin_decision(
    scope,
    requested,
    minimum,
    available,
    exposure_budget,
    occupied,
    market_symbol=None,
    raw_request=None
):
    def amount(value):
        return format(value.normalize(), "f")

    requested_text = (
        amount(requested)
        if requested is not None
        else str(raw_request)
    )

    symbol = market_symbol or scope.split(":")[1]

    accepted = queued = None

    decision = "PENDING"

    reason = "ACCOUNT_OR_CONTRACT_DATA_PENDING"

    db = None

    def acceptable(value):

        return (
            value is not None
            and value > 0
            and minimum is not None
            and available is not None
            and exposure_budget is not None
            and minimum <= value <= available
            and value <= exposure_budget
        )

    try:

        db = unit_8_symbol_switch_db()

        with db:

            db.execute("BEGIN IMMEDIATE")

            columns = {
                row[1]
                for row in db.execute(
                    "PRAGMA table_info(unit8_entry_margin_state)"
                )
            }

            if "queued_margin" not in columns:

                db.execute(
                    "ALTER TABLE unit8_entry_margin_state "
                    "ADD COLUMN queued_margin TEXT"
                )

            row = db.execute("""

                SELECT
                    accepted_margin,
                    last_request,
                    last_decision,
                    queued_margin

                FROM unit8_entry_margin_state

                WHERE scope=?

            """, (scope,)).fetchone()

            previous_request = previous_decision = None

            if row:

                accepted = (
                    Decimal(row[0])
                    if row[0] is not None
                    else None
                )

                previous_request = row[1]

                previous_decision = row[2]

                queued = (
                    Decimal(row[3])
                    if row[3] is not None
                    else None
                )

                try:

                    previous_request = amount(
                        Decimal(previous_request)
                    )

                except Exception:

                    pass

            message = None

            # ------------------------------------------------
            # VALIDATE REQUESTED ENTRY MARGIN
            # ------------------------------------------------

            if requested is None or requested <= 0:

                decision = "REJECTED"
                reason = "INVALID_ENTRY_MARGIN_INPUT"

            elif minimum is not None and requested < minimum:

                decision = "REJECTED"
                reason = "BELOW_EXECUTABLE_MINIMUM"

            elif available is not None and requested > available:

                decision = "REJECTED"
                reason = "ABOVE_AVAILABLE_BALANCE"

            elif (
                exposure_budget is not None
                and requested > exposure_budget
            ):

                decision = "REJECTED"
                reason = "ABOVE_EXPOSURE_BUDGET"

            elif not acceptable(requested):

                pass

            elif occupied is None:

                reason = "ACCOUNT_POSITION_DATA_PENDING"

            # ------------------------------------------------
            # ACCEPT AND QUEUE VALID REQUEST
            # ------------------------------------------------

            elif occupied and requested != accepted:

                decision = "QUEUED"

                reason = "EXISTING_POSITION"

                queued = requested

                message = (

                    f"{symbol} entry accepted & queued, "

                    f"${requested_text} entry pending."

                )

            # ------------------------------------------------
            # ACCEPT AND ENABLE VALID REQUEST
            # ------------------------------------------------

            else:

                decision = "ACCEPTED"

                reason = (
                    "EXISTING_POSITION"
                    if occupied
                    else "ENTRY_MARGIN_ACCEPTED"
                )

                accepted = requested

                queued = None

                message = (

                    f"{symbol} entry accepted, "
                    f"${requested_text} entry enabled."

                    if not occupied else

                    f"{symbol} entry accepted, "
                    f"${requested_text} retained for the next entry."

                )

            # ------------------------------------------------
            # REJECTION NOTIFICATION
            # ------------------------------------------------

            if decision == "REJECTED":

                message = (

                    f"{symbol} entry rejected.\n"

                    f"Requested: ${requested_text}."

                )

                if minimum is not None:

                    message += (

                        "\nMinimum acceptable margin: "

                        f"${amount(minimum)}."

                    )

                if reason == "ABOVE_AVAILABLE_BALANCE":

                    message += (

                        "\nAvailable balance: "

                        f"${amount(available)}."

                    )

                elif reason == "ABOVE_EXPOSURE_BUDGET":

                    message += (

                        "\nExposure budget: "

                        f"${amount(exposure_budget)}."

                    )

                if accepted is not None:

                    message += (

                        "\nPrevious accepted margin retained: "

                        f"${amount(accepted)}."

                    )

                if queued is not None and queued != accepted:

                    message += (

                        "\nPrevious accepted & queued margin retained: "

                        f"${amount(queued)}."

                    )

                if accepted is None and queued is None:

                    message += (

                        "\nNo previous accepted margin available."

                    )

            recorded = (

                "ACCEPTED_QUEUED"

                if decision == "QUEUED"

                else decision

            )

            # ------------------------------------------------
            # PERSIST DECISION AND PREVENT DUPLICATES
            # ------------------------------------------------

            if decision != "PENDING":

                same_request = (

                    previous_request == requested_text

                )

                notify = not (

                    same_request

                    and (

                        previous_decision == recorded

                        or (

                            previous_decision in (

                                "ACCEPTED",

                                "ACCEPTED_QUEUED"

                            )

                            and recorded in (

                                "ACCEPTED",

                                "ACCEPTED_QUEUED"

                            )

                        )

                    )

                )

                db.execute("""

                    INSERT INTO unit8_entry_margin_state (

                        scope,

                        accepted_margin,

                        last_request,

                        last_decision,

                        queued_margin

                    )

                    VALUES (?, ?, ?, ?, ?)

                    ON CONFLICT(scope) DO UPDATE SET

                        accepted_margin=excluded.accepted_margin,

                        last_request=excluded.last_request,

                        last_decision=excluded.last_decision,

                        queued_margin=excluded.queued_margin

                """, (

                    scope,

                    str(accepted)
                    if accepted is not None
                    else None,

                    requested_text,

                    recorded,

                    str(queued)
                    if queued is not None
                    else None

                ))
                if notify and message:

                    unit_8_symbol_event(

                        db,

                        "ENTRY_MARGIN_" + recorded,

                        message

                    )

    except Exception as exc:

        reason = "ENTRY_MARGIN_STATE_PENDING"

        log("UNIT 8 ENTRY STATE = " + str(exc))

        decision = "PENDING"

        if acceptable(requested) and occupied is False:

            accepted = requested

            queued = None

            decision = "ACCEPTED_IN_MEMORY"

    finally:

        if db is not None:

            db.close()

    return {

        "decision": decision,

        "reason": reason,

        "accepted_margin": accepted,

        "accepted_margin_executable": acceptable(accepted),

        "queued_margin": queued,

        "acceptance_status": (

            "ACCEPTED"

            if decision in (

                "ACCEPTED",

                "QUEUED",

                "ACCEPTED_IN_MEMORY"

            )

            else decision

        ),

        "eligible": (

            decision in (

                "ACCEPTED",

                "ACCEPTED_IN_MEMORY"

            )

            and occupied is False

            and acceptable(accepted)

        )

    }


# ============================================================
# SINGLE ENTRY MARGIN HANDOVER
# ============================================================

def unit_8_margin_handover(config, account, market):

    return account["entry_margin_control_result"]


def unit_8_read_accepted_margin(config):

    exchange = config["exchange"]

    symbol = (

        exchange.get("active_order_symbol")

        or exchange.get("order_symbol")

    )

    if not symbol:

        return None

    environment = config.get("execution_environment")

    key = unit_8_credentials(config)[0] or ""

    scope = (

        environment

        + ":"

        + symbol

        + ":"

        + hashlib.sha256(
            key.encode()
        ).hexdigest()[:16]

    )

    db = unit_8_symbol_switch_db()

    try:

        row = db.execute("""

            SELECT accepted_margin

            FROM unit8_entry_margin_state

            WHERE scope=?

        """, (scope,)).fetchone()

        return (

            Decimal(row[0])

            if row and row[0] is not None

            else None

        )

    finally:

        db.close()


# ============================================================
# 8.12 COMPLETE ACCOUNT AND SIZING ENGINE
# ============================================================

def fresh_reconstruction_unit_8(
    config,
    unit_7_result,
    market_snapshot=None
):

    global FRESH_RECONSTRUCTION_SYMBOL_SWITCH_RESULT
    global FRESH_RECONSTRUCTION_CONTRACT_CHECK

    exchange = config["exchange"]
    strategy = config["strategy"]
    precision = config["market_precision"]

    environment = config.get("execution_environment")

    demo = environment == "DEMO"

    asset_name = "SUSDT" if demo else "USDT"

    market_symbol = exchange.get("market_symbol")
    demo_symbol = exchange.get("demo_order_symbol")

    demo_mapping = config.get(
        "demo_mapping_enabled",
        exchange.get("demo_mapping_enabled", demo)
    )

    order_symbol = (
        demo_symbol if demo_mapping else market_symbol
    )

    mode = unit_7_result.get("active_mode", "NONE")
    direction = unit_7_result.get("direction", "NONE")

    intent = bool(unit_7_result.get("execution_intent"))
    qualified = bool(unit_7_result.get("signal_qualified"))

    render_long, render_short = (
        unit_8_v6_render_leverage(config)
    )

    def f(value):

        return None if value is None else float(value)

    output = dict(unit_7_result)

    output.update({
        "unit_8_version": "UNIT8_V6_RENDER_LEVERAGE",
        "status": "IDLE",
        "active_mode": mode,
        "direction": direction,
        "signal_qualified": qualified,
        "execution_intent": False,
        "trade_plan_ready": False,
        "trade_plan": None,
        "skip_reason": "NONE",
        "read_only": True,
        "execution_environment": environment,
        "credential_source": (
            "WEEX_DEMO" if demo else "WEEX_LIVE"
        ),
        "market_symbol": market_symbol,
        "demo_symbol": order_symbol,
        "demo_order_symbol": demo_symbol,
        "active_order_symbol": order_symbol,
        "weex_demo_long_leverage": f(render_long),
        "weex_demo_short_leverage": f(render_short),
        "selected_leverage": None,
        "exchange_leverage_verified": False,
        "demo_leverage_verified": False,
        "demo_balance_verified": False,
        "demo_positions_verified": False,
        "position_flat_verified": False,
        "available_balance": None,
        "account_equity": None,
        "account_equity_source": None,
        "positions": [],
        "quantity_calculated": False,
        "execution_quantity": None,
        "order_payload_created": False,
        "exchange_write": False,
    })

    def finish(status, reason):

        output["status"] = status
        output["skip_reason"] = reason

        report = {
            "MARKET SYMBOL": output.get("market_symbol"),
            "ORDER SYMBOL": output.get("active_order_symbol"),
            "EXECUTION ENV": environment,
            "CREDENTIAL SOURCE": output["credential_source"],
            "AVAILABLE " + asset_name: output["available_balance"],
            "ACCOUNT EQUITY": output["account_equity"],
            "OPEN POSITIONS": len(output["positions"]),
            "POSITION FLAT": output["position_flat_verified"],
            "RENDER LONG LEVERAGE": f(render_long),
            "RENDER SHORT LEVERAGE": f(render_short),
            "EXCHANGE LONG LEVERAGE": output.get("exchange_long_leverage"),
            "EXCHANGE SHORT LEVERAGE": output.get("exchange_short_leverage"),
            "SELECTED LEVERAGE": output["selected_leverage"],
            "LEVERAGE SOURCE": output.get("leverage_source"),
            "INITIAL USDT REQUESTED": output.get("requested_entry_margin"),
            "INITIAL USDT ACCEPTED": output.get("accepted_entry_margin"),
            "MIN REQUIRED MARGIN": output.get("minimum_margin_required"),
            "ENTRY MARGIN STATUS": output.get("entry_margin_status"),
            "EXECUTION QUANTITY": output["execution_quantity"],
            "TRADE PLAN READY": output["trade_plan_ready"],
            "STATUS": status,
            "REASON": reason,
        }

        for name, value in report.items():
            log("UNIT 8 " + name + " = " + str(value))

        return output

    # --------------------------------------------------------
    # ACCOUNT BALANCE - INDEPENDENT OF NEW ENTRY SIGNAL
    # --------------------------------------------------------

    available = None
    equity = None

    try:
        data = unit_8_v6_signed_get(
            "/capi/v3/sim/balance",
            config=config
        )

        rows = data if isinstance(data, list) else [data]

        asset = next(
            item for item in rows
            if isinstance(item, dict)
            and item.get("asset") == asset_name
        )

        available = unit_8_v6_decimal(
            asset["availableBalance"],
            "AVAILABLE",
            True
        )

        output["available_balance"] = str(available)

        output["demo_balance_verified"] = True
        output["account_balance_verified"] = True

        if asset.get("equity") is not None:

            equity = Decimal(str(asset["equity"]))
            source = "WEEX_REPORTED_EQUITY"

        elif (
            asset.get("balance") is not None
            and asset.get("unrealizePnl") is not None
        ):

            equity = (
                Decimal(str(asset["balance"]))
                + Decimal(str(asset["unrealizePnl"]))
            )

            source = "BALANCE_PLUS_UNREALIZED_PNL"

        else:
            source = None

        if equity is not None and equity.is_finite():

            output["account_equity"] = str(equity)
            output["account_equity_source"] = source

        else:
            equity = None

    except Exception as exc:

        log("UNIT 8 ACCOUNT READ = " + str(exc))

    # --------------------------------------------------------
    # ACCOUNT-WIDE OPEN POSITION DISCOVERY
    # --------------------------------------------------------

    positions = []

    try:
        data = unit_8_v6_signed_get(
            "/capi/v3/sim/position/allPosition",
            config=config
        )

        rows = data if isinstance(data, list) else [data]

        for position in rows:

            size = Decimal(str(position["size"]))

            if not size.is_finite():
                raise ValueError("INVALID POSITION SIZE")

            if abs(size) > 0:
                positions.append(position)

        output["positions"] = positions

        output["demo_positions_verified"] = True
        output["account_positions_verified"] = True

        output["position_flat_verified"] = not positions

    except Exception as exc:

        output["positions"] = positions

        log("UNIT 8 POSITION READ = " + str(exc))

    # --------------------------------------------------------
    # AUTOMATIC SYMBOL SELECTION AND PERSISTENT SWITCH
    # --------------------------------------------------------

    requested_market = (
        os.getenv("WEEX_SYMBOL")
        or exchange.get("requested_market_symbol")
        or market_symbol
    )

    discovery = unit_8_discover_demo_contract(
        requested_market
    )

    switch = unit_8_symbol_switch(
        discovery["market_symbol"],
        discovery["demo_symbol"],
        positions,
        output["demo_positions_verified"],
        candidate_ready=discovery["candidate_ready"],
        config=config
    )

    FRESH_RECONSTRUCTION_SYMBOL_SWITCH_RESULT = switch

    market_symbol = (
        switch["active_market_symbol"] or market_symbol
    )

    demo_symbol = (
        switch["active_demo_symbol"] or demo_symbol
    )

    order_symbol = (
        demo_symbol if demo_mapping else market_symbol
    )

    symbol_fields = {
        "symbol": market_symbol,
        "market_symbol": market_symbol,
        "active_market_symbol": market_symbol,
        "demo_order_symbol": demo_symbol,
        "active_order_symbol": order_symbol,
        "order_symbol": order_symbol,
    }

    exchange.update(symbol_fields)
    config.update(symbol_fields)
    output.update(symbol_fields)

    output["demo_symbol"] = order_symbol
    output["symbol_switch_status"] = switch["status"]
    output["symbol_switch_result"] = switch

    # --------------------------------------------------------
    # CURRENT EXCHANGE LEVERAGE OVERRIDES RENDER
    # --------------------------------------------------------

    exchange_long, exchange_short, inspection = (
        unit_8_current_leverage(
            order_symbol, positions, config
        )
    )

    long_leverage = (
        exchange_long if exchange_long is not None
        else render_long
    )

    short_leverage = (
        exchange_short if exchange_short is not None
        else render_short
    )

    selected_leverage = (
        long_leverage if direction == "LONG"
        else short_leverage if direction == "SHORT"
        else None
    )

    selected_exchange = (
        exchange_long if direction == "LONG"
        else exchange_short if direction == "SHORT"
        else None
    )

    leverage_source = (
        "CURRENT_EXCHANGE_LEVERAGE"
        if selected_exchange is not None
        else "RENDER_FALLBACK"
        if selected_leverage is not None
        else "NOT_SELECTED"
    )

    output.update({
        "render_long_leverage": f(render_long),
        "render_short_leverage": f(render_short),
        "exchange_long_leverage": f(exchange_long),
        "exchange_short_leverage": f(exchange_short),
        "long_leverage": (
            str(long_leverage) if long_leverage else None
        ),
        "short_leverage": (
            str(short_leverage) if short_leverage else None
        ),
        "selected_leverage": f(selected_leverage),
        "leverage_source": leverage_source,
        "leverage_configured": (
            long_leverage is not None
            and short_leverage is not None
        ),
        "exchange_leverage_verified": (
            selected_exchange is not None
        ),
        "demo_leverage_verified": (
            demo and selected_exchange is not None
        ),
    })

    # --------------------------------------------------------
    # UNIVERSAL CONTRACT PRECISION
    # --------------------------------------------------------

    contract_check = unit_8_verify_market_contract(
        market_symbol
    )

    FRESH_RECONSTRUCTION_CONTRACT_CHECK = contract_check

    contract = contract_check.get("contract")

    step = minimum = price_step = None

    multiplier = Decimal("1")

    try:

        if contract:

            specs = unit_8_contract_precision(
                contract
            )

            step = specs["quantity_step"]

            minimum = specs["minimum_quantity"]

            price_step = specs["price_step"]

            precision.update({

                "quantity_step": float(step),

                "minimum_quantity": float(minimum),

                "price_step": float(price_step),

                "contract_multiplier": 1.0,

                "contract_value": float(
                    specs["contract_value"]
                ),

                "symbol_specifications_confirmed": True,

                "symbol": market_symbol,

                "specifications_symbol": market_symbol,

            })

            output["contract_value"] = contract.get(
                "contractVal"
            )
        elif (
            precision.get("symbol_specifications_confirmed")
            and precision.get(
                "specifications_symbol",
                precision.get("symbol")
            ) == market_symbol
        ):

            step = unit_8_v6_decimal(
                precision["quantity_step"], "STEP"
            )

            minimum = unit_8_v6_decimal(
                precision["minimum_quantity"], "MINIMUM"
            )

            price_step = unit_8_v6_decimal(
                precision["price_step"], "PRICE STEP"
            )

            multiplier = unit_8_v6_decimal(
                precision.get("contract_multiplier", 1),
                "MULTIPLIER"
            )

    except Exception as exc:

        step = minimum = price_step = None

        log("UNIT 8 CONTRACT DATA = " + str(exc))

    output.update({
        "quantity_step": f(step),
        "minimum_quantity": f(minimum),
        "price_step": f(price_step),
        "contract_multiplier": float(multiplier),
        "symbol_specifications_confirmed": (
            step is not None and minimum is not None
        ),
    })

    # --------------------------------------------------------
    # CURRENT MARKET PRICE
    # --------------------------------------------------------

    market_snapshot = market_snapshot or globals().get(
        "FRESH_RECONSTRUCTION_MARKET_SNAPSHOT", {}
    )

    price = None

    if market_snapshot.get("symbol") == market_symbol:

        try:
            price = unit_8_v6_decimal(
                market_snapshot.get("price"),
                "MARK PRICE"
            )

        except Exception:
            pass

    # --------------------------------------------------------
    # EXACT RENDER ENTRY MARGIN REQUEST
    # --------------------------------------------------------

    raw_margin = (

        os.getenv("INITIAL_ENTRY_MARGIN_USDT")

        or os.getenv("INITIAL_USDT")

        or str(strategy.get("initial_fixed_usdt"))

    ).strip()

    try:

        requested = unit_8_v6_decimal(

            raw_margin,

            "ENTRY MARGIN"

        )

    except Exception:

        requested = None

    cap = Decimal(str(

        strategy.get("exposure_cap_percent", 35)

    ))

    exposure_budget = (

        max(Decimal("0"), equity * cap / 100)

        if equity is not None

        else None

    )

    # --------------------------------------------------------
    # UNIFIED EXECUTABLE MINIMUM BY SIDE
    # PRESERVE TP ALLOCATION AND SYMMETRICAL SIZING
    # --------------------------------------------------------

    def minimum_for(leverage):

        if any(

            v is None

            for v in (

                leverage,

                price,

                step,

                minimum

            )

        ):

            return None

        try:

            allocations = [

                unit_8_v6_decimal(

                    strategy[name],

                    name

                )

                for name in (

                    "tp1_allocation_percent",

                    "tp2_allocation_percent",

                    "tp3_allocation_percent"

                )

            ]

            if sum(allocations) != 100:

                raise ValueError(

                    "TP_ALLOCATIONS_MUST_TOTAL_100"

                )

            min_lot = (

                minimum / step

            ).to_integral_value(

                rounding=ROUND_CEILING

            ) * step

            required = max(

                max(

                    min_lot * 100 / pct

                    for pct in allocations

                ),

                min_lot * 2

            )

            quantity = (

                required / (step * 2)

            ).to_integral_value(

                rounding=ROUND_CEILING

            ) * step * 2

            return (

                quantity

                * price

                * multiplier

                / leverage

            ).quantize(

                Decimal("0.01"),

                rounding=ROUND_CEILING

            )

        except Exception as exc:

            log(

                "UNIT 8 ENTRY MINIMUM = "

                + str(exc)

            )

            return None

    minimum_long = minimum_for(
        long_leverage
    )

    minimum_short = minimum_for(
        short_leverage
    )

    if direction == "LONG":
        minimum_required = minimum_long
        minimum_basis = "LONG_" + leverage_source

    elif direction == "SHORT":
        minimum_required = minimum_short
        minimum_basis = "SHORT_" + leverage_source

    else:
        minimum_required = (
            max(minimum_long, minimum_short)
            if minimum_long is not None
            and minimum_short is not None
            else None
        )

        minimum_basis = "BOTH_DIRECTIONS_PREVIEW"

    log(
        "UNIT 8 MINIMUM MARGIN BASIS = " + str({
            "basis": minimum_basis,
            "quantity_step": f(step),
            "minimum_lot": f(minimum),
            "long_leverage": f(long_leverage),
            "short_leverage": f(short_leverage),
            "minimum_long": f(minimum_long),
            "minimum_short": f(minimum_short),
            "minimum_required": f(minimum_required),
            "exchange_config_host": inspection.get(
                "read_base_url"
            ),
            "exchange_config_symbol": inspection.get(
                "read_symbol"
            ),
            "simulation_config_error": inspection.get(
                "simulation_config_error"
            ),
        })
    )

    key = unit_8_credentials(config)[0] or ""

    account_scope = hashlib.sha256(

        key.encode()

    ).hexdigest()[:16]

    scope = (

        environment

        + ":"

        + order_symbol

        + ":"

        + account_scope

    )

    decision = unit_8_entry_margin_decision(

        scope,

        requested,

        minimum_required,

        available,

        exposure_budget,

        occupied=(

            bool(positions)

            if output.get("account_positions_verified")

            else None

        ),

        market_symbol=market_symbol,

        raw_request=raw_margin

    )

    margin = decision["accepted_margin"]

    if margin is not None:

        strategy["initial_fixed_usdt"] = float(margin)

    output.update({

        "requested_entry_margin": f(requested),

        "accepted_entry_margin": f(margin),

        "initial_usdt": f(margin),

        "initial_fixed_usdt": f(margin),

        "minimum_margin_required": f(minimum_required),

        "minimum_long_margin": f(minimum_long),

        "minimum_short_margin": f(minimum_short),

        "entry_margin_status": decision["decision"],

        "entry_margin_reason": decision["reason"],

        "entry_margin_acceptance_status": (

            decision["acceptance_status"]

        ),

        "queued_entry_margin": f(

            decision["queued_margin"]

        ),

        "entry_margin_control_result": {

            "status": decision["decision"],

            "reason": decision["reason"],

            "acceptance_status": (

                decision["acceptance_status"]

            ),

            "eligible": decision["eligible"],

            "requested_margin": f(requested),

            "accepted_margin": f(margin),

            "queued_margin": f(

                decision["queued_margin"]

            ),

            "minimum_margin": f(minimum_required),

            "margin": (

                str(margin)

                if margin is not None

                else None

            ),

            "minimum": (

                str(minimum_required)

                if minimum_required is not None

                else None

            )

        },

        "exposure_budget": f(exposure_budget),

        "entry_eligible": False

    })

    # --------------------------------------------------------
    # ACCOUNT STATE ALWAYS RETURNS TO OTHER UNITS
    # --------------------------------------------------------

    if positions:

        return finish(
            "IDLE",
            "EXISTING_POSITION"
        )

    if not intent or not qualified:

        return finish(
            "IDLE",
            unit_7_result.get("skip_reason")
            or "NO_QUALIFIED_ENTRY_SIGNAL"
        )

    if config.get("bot_mode", "RUN") == "PAUSE":

        return finish(
            "IDLE",
            "BOT_MODE_PAUSE"
        )

    if not output["position_flat_verified"]:

        return finish(
            "IDLE",
            "ACCOUNT_POSITION_DATA_PENDING"
        )

    if unit_7_result.get("symbol") != market_symbol:

        return finish(
            "IDLE",
            "NEW_SYMBOL_MARKET_REFRESH"
        )

    if not decision["eligible"]:

        return finish(
            "IDLE",
            "ENTRY_MARGIN_" + decision["decision"]
        )

    if (
        selected_leverage is None
        or price is None
        or step is None
        or minimum is None
    ):

        return finish(
            "IDLE",
            "SIZING_DATA_PENDING"
        )

    # --------------------------------------------------------
    # EXECUTABLE SYMMETRICAL QUANTITY
    # --------------------------------------------------------

    sizing = unit_8_v6_quantity(
        margin=margin,
        leverage=selected_leverage,
        price=price,
        quantity_step=step,
        minimum_quantity=minimum,
        contract_multiplier=multiplier
    )

    quantity = sizing["quantity"]

    if not sizing["minimum_quantity_pass"]:

        return finish(
            "IDLE",
            "QUANTITY_BELOW_EXCHANGE_MINIMUM"
        )

    # --------------------------------------------------------
    # ORIGINAL UNIT 9 POSITION SIZING CONTRACT
    # --------------------------------------------------------

    position_sizing = {
        "asset": asset_name,
        "available_balance": float(available),
        "initial_margin_percent": unit_7_result.get(
            "initial_margin_percent", 5
        ),
        "margin_allocation": float(margin),
        "actual_margin": float(sizing["actual_margin"]),
        "leverage_target": float(selected_leverage),
        "live_mark_price": float(price),
        "raw_quantity": float(sizing["raw_quantity"]),
        "quantity_step": float(step),
        "minimum_quantity": float(sizing["minimum_quantity"]),
        "quantity": float(quantity),
        "contract_multiplier": float(multiplier),
        "position_sizing_performed": True,
        "quantity_calculated": True,
        "source": (
            "WEEX_V3_DEMO_BALANCE"
            if demo else
            "WEEX_V3_LIVE_BALANCE"
        ),
        "read_only": True,
        "leverage_source": leverage_source,
        "long_leverage": f(long_leverage),
        "short_leverage": f(short_leverage),
        "exchange_leverage_verified": (
            selected_exchange is not None
        ),
        "exposure_cap_percent": float(cap),
        "exposure_budget": f(exposure_budget),
        "max_backups": unit_7_result.get("max_backups", 5),
        "backup_margin_percent": unit_7_result.get(
            "backup_margin_percent"
        ),
        "backup_sizing_mode": "PERCENT_AVAILABLE_BALANCE",
        "backup_margin_reserved": False,
    }

    trade_plan = {
        "active_mode": mode,
        "direction": direction,
        "quantity": float(quantity),
        "position_sizing": position_sizing,
        "execution_environment": environment,
        "symbol": order_symbol,
        "market_symbol": market_symbol,
    }

    output.update({
        "execution_intent": True,
        "trade_plan_ready": True,
        "trade_plan": trade_plan,
        "quantity_calculated": True,
        "position_sizing_performed": True,
        "execution_quantity": str(quantity),
        "entry_eligible": True,
        "actual_margin": f(sizing["actual_margin"]),
        "trade_authorized": False,
        "order_payload_created": False,
        "exchange_write": False,
    })

    return finish("READY", "NONE")


# ============================================================
# 8.13 DIRECT ORIGINAL EXECUTION INTERFACE
# ============================================================

FRESH_UNIT_8_VALIDATION_READY = True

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


# ============================================================
# END COMPLETE UNIT 8
# UNIT 9 FOLLOWS
# ============================================================



# ============================================================
# START COMPLETE UNIT 9
# WEEX LEAN RECONSTRUCTION - 37278 MODEL
# DIRECT EXECUTION CANDIDATE HANDOVER
# F37 F45 F47 F50 F51 F52 F55 F59
# ============================================================

import os
from decimal import Decimal, InvalidOperation


def unit_9_v4_decimal(value, name, allow_zero=False):
    try:
        number = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError(name + "_INVALID")
    if not number.is_finite():
        raise ValueError(name + "_NONFINITE")
    if number < 0 or (number == 0 and not allow_zero):
        raise ValueError(name + "_NONPOSITIVE")
    return number


def unit_9_v4_entry_margin(unit_7_result=None):
    data = unit_7_result or {}
    if "accepted_entry_margin" in data:
        raw = data["accepted_entry_margin"]
        source = "UNIT8_ACCEPTED_MARGIN"
    else:
        plan = data.get("trade_plan") or {}
        sizing = plan.get("position_sizing") or {}
        raw = sizing.get("margin_allocation")
        source = "UNIT8_TRADE_PLAN"
        if raw is None and "trade_plan" not in data:
            raw = data.get("initial_fixed_usdt")
            source = "UNIT7_REQUESTED_MARGIN"
    if raw is None:
        return None, "ENTRY_MARGIN_PENDING"
    return unit_9_v4_decimal(raw, "ENTRY_MARGIN"), source


def unit_9_funding_projection(
    config, symbol, side, hours
):
    import json
    import time
    import urllib.parse
    import urllib.request

    base, _ = unit_12_v5_route(config)

    url = (
        base + "/capi/v3/market/premiumIndex?"
        + urllib.parse.urlencode({"symbol": symbol})
    )

    with urllib.request.urlopen(
        url, timeout=4
    ) as response:
        data = json.loads(response.read())

    if isinstance(data, dict):
        data = data.get("data", data)

    rows = data if isinstance(data, list) else [data]

    row = next(
        item for item in rows
        if isinstance(item, dict)
        and item.get("symbol") == symbol
    )

    rate = Decimal(str(row["forecastFundingRate"]))
    next_ms = int(row["nextFundingTime"])
    interval_ms = int(row["collectCycle"]) * 60000

    now_ms = int(time.time() * 1000)
    end_ms = now_ms + int(hours * 3600000)

    if (
        not rate.is_finite()
        or interval_ms <= 0
        or next_ms < now_ms
    ):
        raise ValueError("FUNDING_DATA_INVALID")

    count = (
        0 if next_ms > end_ms
        else 1 + (end_ms - next_ms) // interval_ms
    )

    paying_rate = max(
        Decimal(0),
        rate if side == "LONG" else -rate
    )

    return {
        "forecast_rate_pct": rate * 100,
        "next_funding_ms": next_ms,
        "settlements": count,
        "estimated_cost_pct": paying_rate * count * 100,
        "source": base
    }


def unit_9_candidate_tp_roi(
    config, upstream, sizing, candidate, accepted_tp1
):
    from decimal import ROUND_UP, ROUND_DOWN

    if not unit_2_enabled(
        "CANDIDATE_TP_ROI_QUALIFICATION", False
    ):
        return {
            "eligible": True,
            "status": "DISABLED",
            "reason": "NONE"
        }

    if candidate is None or accepted_tp1 is None:
        return {
            "eligible": False,
            "status": "PENDING",
            "reason": "CANDIDATE_TP_ROI_AWAITING_SCAN"
        }

    D = unit_9_v4_decimal

    try:
        side = upstream["direction"]
        mode = upstream["active_mode"]
        symbol = upstream["market_symbol"]

        if (
            side not in ("LONG", "SHORT")
            or candidate.get("direction") != side
            or candidate.get("active_mode") != mode
            or candidate.get("market_symbol") != symbol
        ):
            raise ValueError("CANDIDATE_MISMATCH")

        if not upstream.get("exchange_leverage_verified"):
            raise ValueError("EXCHANGE_LEVERAGE_PENDING")

        price = D(sizing["live_mark_price"], "MARK_PRICE")
        leverage = D(sizing["leverage_target"], "LEVERAGE")
        tick = D(upstream["price_step"], "PRICE_STEP")
        floor = D(accepted_tp1, "TP1_ROI")
        sign = Decimal(1 if side == "LONG" else -1)

        strategy = config["strategy"]

        slip = Decimal("0.04")

        taker = D(
            strategy.get(
                "estimated_taker_fee_percent",
                strategy.get("futures_taker_fee_percent", "0.08")
            ),
            "TAKER_FEE", True
        )

        trade_cost = max(
            D(
                candidate["estimated_round_trip_fee_pct"],
                "FEE", True
            ),
            2 * taker + slip
        )

        if mode in ("STRUCTURE", "BREAKOUT"):

            target = D(candidate["target_price"], "TARGET")

        elif mode == "SCALP":

            support = D(candidate["support20"], "SUPPORT")
            resistance = D(candidate["resistance20"], "RESISTANCE")
            width = resistance - support

            if width <= 2 * tick:
                return {
                    "eligible": False,
                    "status": "FAIL",
                    "reason": "SIDEWAYS_RANGE_TOO_NARROW"
                }

            location = (price - support) / width
            edge = Decimal("0.25")

            if not (
                0 <= location <= edge if side == "LONG"
                else 1 - edge <= location <= 1
            ):
                return {
                    "eligible": False,
                    "status": "FAIL",
                    "reason": "SIDEWAYS_ENTRY_OUTSIDE_EDGE",
                    "range_location": str(location)
                }

            close = D(candidate["latest_close"], "LATEST_CLOSE")
            move = D(candidate["estimated_move_pct"], "MOVE", True)

            target = close * (1 + sign * move / 100)
            cap = price * (1 + sign * move / 100)

            target = (
                min(target, cap, resistance - tick)
                if side == "LONG"
                else max(target, cap, support + tick)
            )

        else:
            raise ValueError("UNKNOWN_CANDIDATE_MODE")

        hours = Decimal("24")
        reserve = Decimal("0")
        funding = unit_9_funding_projection(
            config, symbol, side, hours
        )

        total_cost = (
            trade_cost
            + reserve
            + funding["estimated_cost_pct"]
        )

        projected = max(
            Decimal(0),
            sign * (target - price) / price * 100
        )

        net = (projected - total_cost) * leverage

        raw = price * (
            1 + sign * (floor / leverage + total_cost) / 100
        )

        tp1 = (raw / tick).to_integral_value(
            rounding=ROUND_UP if side == "LONG" else ROUND_DOWN
        ) * tick

        passed = (
            tp1 > 0
            and sign * (target - tp1) >= 0
        )

        return {
            "eligible": passed,
            "status": "PASS" if passed else "FAIL",
            "reason": "NONE" if passed else "INSUFFICIENT_PROJECTED_TP1_ROI",
            "mode": mode,
            "direction": side,
            "leverage": str(leverage),
            "mark_price": str(price),
            "projected_target": str(target),
            "required_tp1_price": str(tp1),
            "projected_move_pct": str(projected),
            "round_trip_cost_pct": str(trade_cost),
            "hedge_reserve_pct": str(reserve),
            "funding_estimated_pct": str(funding["estimated_cost_pct"]),
            "funding_rate_pct": str(funding["forecast_rate_pct"]),
            "funding_settlements": funding["settlements"],
            "next_funding_ms": funding["next_funding_ms"],
            "funding_source": funding["source"],
            "projected_net_roi_pct": str(net),
            "accepted_tp1_roi_pct": str(floor)
        }

    except Exception as exc:
        return {
            "eligible": False,
            "status": "PENDING",
            "reason": "CANDIDATE_PROFIT_DATA_PENDING",
            "detail": str(exc)
        }

def fresh_reconstruction_unit_9(
    config, unit_8_result, profit_candidate=None, accepted_tp1=None
):
    upstream = unit_8_result
    exchange = config.get("exchange", {})
    environment = upstream.get(
        "execution_environment", config.get("execution_environment")
    )
    market_symbol = upstream.get(
        "market_symbol", exchange.get("market_symbol")
    )
    order_symbol = upstream.get(
        "active_order_symbol", exchange.get("active_order_symbol")
    )
    mode = upstream.get("active_mode", "NONE")
    direction = upstream.get("direction", "NONE")

    # Preserve account, position, backup and strategy information.
    result = dict(upstream)
    result.update({
        "unit_9_version": "UNIT9_V4_DYNAMIC_ENTRY",
        "unit_8_status": upstream.get("status"),
        "status": "IDLE",
        "active_mode": mode,
        "direction": direction,
        "signal_qualified": upstream.get("signal_qualified", False),
        "execution_intent": False,
        "trade_plan_ready": False,
        "trade_plan": None,
        "execution_ready": False,
        "execution_candidate": None,
        "entry_eligible": False,
        "skip_reason": upstream.get("skip_reason") or "NONE",
        "entry_margin_usdt": None,
        "entry_margin_source": None,
        "entry_margin_verified": False,
        "quantity": None,
        "margin_budget_prechecked": False,
        "margin_budget_fresh_verified": False,
        "leverage_source": upstream.get("leverage_source"),
        "exchange_leverage_verified": upstream.get("exchange_leverage_verified", False),
        "execution_environment": environment,
        "market_symbol": market_symbol,
        "active_order_symbol": order_symbol,
        "order_payload_created": False,
        "tp_execution_requested": False,
        "sl_execution_requested": False,
        "trade_authorized": False,
        "exchange_write": False,
        "read_only": True,
    })

    def finish(state, reason):
        result["status"] = state
        result["skip_reason"] = reason
        report = {
            "MARKET SYMBOL": market_symbol,
            "ORDER SYMBOL": order_symbol,
            "EXECUTION ENVIRONMENT": environment,
            "ENTRY MARGIN": result["entry_margin_usdt"],
            "ENTRY MARGIN STATUS": upstream.get("entry_margin_status"),
            "ENTRY SOURCE": result["entry_margin_source"],
            "ACTUAL CALCULATED MARGIN": result.get("actual_margin"),
            "SELECTED LEVERAGE": result.get("selected_leverage"),
            "LEVERAGE SOURCE": result["leverage_source"],
            "MAX BACKUPS": result.get("max_backups"),
            "QUANTITY": result["quantity"],
            "EXECUTION READY": result["execution_ready"],
            "STATUS": state,
            "SKIP REASON": reason,
        }
        for key, value in report.items():
            log("UNIT 9 " + key + " = " + str(value))
        return result

    try:
        margin, source = unit_9_v4_entry_margin(upstream)
    except ValueError:
        margin, source = None, "ENTRY_MARGIN_DATA_PENDING"

    result["entry_margin_usdt"] = (
        str(margin) if margin is not None else None
    )
    result["entry_margin_source"] = source

    # No new entry intent: return account information unchanged.
    if not (
        upstream.get("execution_intent")
        and upstream.get("trade_plan_ready")
    ):
        return finish("IDLE", result["skip_reason"])

    plan = upstream.get("trade_plan")
    if not isinstance(plan, dict):
        return finish("IDLE", "TRADE_PLAN_DATA_PENDING")

    sizing = plan.get("position_sizing")
    if not isinstance(sizing, dict):
        return finish("IDLE", "POSITION_SIZING_DATA_PENDING")

    try:
        plan_margin = unit_9_v4_decimal(
            sizing.get("margin_allocation"), "PLAN_MARGIN"
        )
        quantity = unit_9_v4_decimal(
            plan.get("quantity"), "QUANTITY"
        )
        leverage = unit_9_v4_decimal(
            sizing.get("leverage_target"), "LEVERAGE"
        )
    except ValueError:
        return finish("IDLE", "TRADE_PLAN_DATA_PENDING")

    # A missing or different accepted margin cannot be invented.
    # Unit 8 alone owns entry margin acceptance.
    if margin is None or plan_margin != margin:
        return finish("IDLE", "ACCEPTED_MARGIN_HANDOVER_PENDING")

    profit_check = unit_9_candidate_tp_roi(
        config, upstream, sizing, profit_candidate, accepted_tp1
    )

    result["candidate_profit_qualification"] = profit_check

    print(
        "UNIT 9 CANDIDATE PROFIT QUALIFICATION =",
        profit_check,
        flush=True
    )

    if not profit_check["eligible"]:
        result["signal_qualified"] = False
        return finish("IDLE", profit_check["reason"])

    # No resizing, leverage mutation or new order.
    execution_candidate = {
        "active_mode": mode,
        "direction": direction,
        "trade_plan": plan,
        "execution_environment": environment,
        "symbol": order_symbol,
        "market_symbol": market_symbol,
    }

    result.update({
        "execution_intent": True,
        "trade_plan_ready": True,
        "trade_plan": plan,
        "execution_ready": True,
        "execution_candidate": execution_candidate,
        "entry_eligible": True,
        "entry_margin_verified": True,
        "quantity": float(quantity),
        "selected_leverage": float(leverage),
        "leverage_source": sizing.get(
            "leverage_source", upstream.get("leverage_source")
        ),
        "exchange_leverage_verified": sizing.get(
            "exchange_leverage_verified",
            upstream.get("exchange_leverage_verified", False)
        ),
        "actual_margin": sizing.get(
            "actual_margin", upstream.get("actual_margin")
        ),
        "margin_budget_prechecked": True,
    })

    return finish("READY", "NONE")


# Original direct execution interface.
FRESH_RECONSTRUCTION_UNIT_9_RESULT = (
    fresh_reconstruction_unit_9(
        FRESH_RECONSTRUCTION_CONFIG,
        FRESH_RECONSTRUCTION_UNIT_8_RESULT
    )
)

# Legacy readiness marker only; no synthetic startup tests.
FRESH_UNIT_9_VALIDATION_READY = True


# ============================================================
# END COMPLETE UNIT 9
# UNIT 10 FOLLOWS
# ============================================================


# ============================================================
# START COMPLETE UNIT 10
# WEEX LEAN RECONSTRUCTION - 37278 MODEL
# DYNAMIC EXECUTION BOUNDARY
# UNIT 9 -> UNIT 10 -> UNIT 11
# ============================================================

from decimal import Decimal, InvalidOperation


def unit_10_v3_decimal(value, name):
    try:
        number = Decimal(str(value))
    except (
        InvalidOperation,
        TypeError,
        ValueError
    ) as exc:
        raise ValueError(
            name + "_INVALID"
        ) from exc

    if not number.is_finite() or number <= 0:
        raise ValueError(
            name + "_NONPOSITIVE"
        )

    return number


def fresh_reconstruction_unit_10(
    config,
    unit_9_result,
):
    upstream = unit_9_result
    exchange = config.get("exchange") or {}

    plan = upstream.get("trade_plan")
    candidate = upstream.get(
        "execution_candidate"
    )

    plan_data = (
        plan if isinstance(plan, dict)
        else {}
    )

    candidate_data = (
        candidate if isinstance(candidate, dict)
        else {}
    )

    sizing = (
        plan_data.get("position_sizing") or {}
    )

    environment = (
        upstream.get("execution_environment")
        or config.get("execution_environment")
    )

    market_symbol = (
        upstream.get("market_symbol")
        or exchange.get("market_symbol")
    )

    demo_symbol = (
        upstream.get("demo_order_symbol")
        or exchange.get("demo_order_symbol")
    )

    order_symbol = (
        upstream.get("active_order_symbol")
        or candidate_data.get("symbol")
        or plan_data.get("symbol")
        or exchange.get("active_order_symbol")
        or exchange.get("order_symbol")
    )

    status = upstream.get("status", "IDLE")
    mode = upstream.get("active_mode", "NONE")
    direction = upstream.get("direction", "NONE")

    reason = (
        upstream.get("skip_reason") or "NONE"
    )

    # Preserve account, position and execution context.

    result = dict(upstream)

    result.update({
        "unit_10_version":
            "UNIT10_V3_DYNAMIC_BOUNDARY",

        "unit_9_status": status,

        "execution_environment": environment,
        "market_symbol": market_symbol,
        "demo_order_symbol": demo_symbol,
        "active_order_symbol": order_symbol,
        "order_symbol": order_symbol,

        # Original Unit 11 handover.

        "status": status,
        "active_mode": mode,
        "direction": direction,

        "signal_qualified": upstream.get(
            "signal_qualified", False
        ),

        "execution_intent": False,
        "trade_plan_ready": False,
        "trade_plan": None,
        "execution_ready": False,
        "execution_candidate": None,
        "demo_boundary_ready": False,
        "demo_submission_instruction": None,
        "skip_reason": reason,
        "order_payload_created": False,
        "demo_submission_requested": False,
        "real_submission_requested": False,
        "tp_execution_requested": False,
        "sl_execution_requested": False,
        "backup_execution_requested": False,
        "read_only": True,

        # General DEMO and LIVE handover.

        "execution_boundary_ready": False,
        "submission_instruction": None,
        "exchange_write": False,
    })

    def finish():

        report = {
            "EXECUTION ENVIRONMENT":
                environment,

            "MARKET SYMBOL":
                market_symbol,

            "DEMO ORDER SYMBOL":
                demo_symbol,

            "ACTIVE ORDER SYMBOL":
                order_symbol,

            "ACTIVE MODE":
                mode,

            "DIRECTION":
                direction,

            "ENTRY MARGIN":
                result.get("entry_margin_usdt"),

            "ENTRY MARGIN SOURCE":
                result.get("entry_margin_source"),

            "ACTUAL CALCULATED MARGIN":
                result.get("actual_margin"),

            "SELECTED LEVERAGE":
                result.get("selected_leverage"),

            "LEVERAGE SOURCE":
                result.get("leverage_source"),

            "QUANTITY":
                result.get("quantity"),

            "MAX BACKUPS":
                result.get("max_backups"),

            "EXECUTION READY":
                result["execution_ready"],

            "EXECUTION BOUNDARY READY":
                result["execution_boundary_ready"],

            "DEMO BOUNDARY READY":
                result["demo_boundary_ready"],

            "STATUS":
                result["status"],

            "SKIP REASON":
                result["skip_reason"],

            "ORDER PAYLOAD CREATED":
                False,

            "EXCHANGE WRITE":
                "NONE",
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
    # PRESERVE UNIT 9 EXECUTION DECISION
    # ========================================================

    if status != "READY":
        return finish()

    if not upstream.get("execution_ready"):
        result["status"] = "IDLE"
        result["skip_reason"] = (
            "UNIT9_HANDOVER_PENDING"
        )
        return finish()

    if not plan_data or not candidate_data:
        result["status"] = "IDLE"
        result["skip_reason"] = (
            "UNIT9_HANDOVER_PENDING"
        )
        return finish()

    # ========================================================
    # PRESERVE ACCEPTED ENTRY MARGIN
    # NO INDEPENDENT MARGIN ADJUSTMENT
    # ========================================================

    margin = upstream.get(
        "entry_margin_usdt"
    )

    if margin is None:
        margin = sizing.get(
            "margin_allocation"
        )

    # ========================================================
    # PRESERVE EXECUTION QUANTITY AND LEVERAGE
    # ========================================================

    quantity = plan_data.get("quantity")

    leverage = sizing.get(
        "leverage_target",
        upstream.get("selected_leverage")
    )

    leverage_source = sizing.get(
        "leverage_source",
        upstream.get("leverage_source")
    )

    max_backups = sizing.get(
        "max_backups",
        upstream.get("max_backups")
    )

    # ========================================================
    # UNIVERSAL EXECUTION INSTRUCTION
    # ========================================================

    instruction = {
        "exchange": exchange.get(
            "name", "WEEX"
        ),

        "api_version": exchange.get(
            "api_version", "V3"
        ),

        "execution_environment": environment,

        "market_symbol": market_symbol,
        "demo_order_symbol": demo_symbol,
        "active_order_symbol": order_symbol,
        "order_symbol": order_symbol,
        "symbol": order_symbol,

        "active_mode": mode,
        "direction": direction,

        "trade_plan": plan,

        "execution_candidate":
            candidate,

        "entry_margin_usdt": margin,

        "quantity": quantity,

        "selected_leverage": leverage,

        "leverage_source": leverage_source,

        "max_backups": max_backups,

        # Legacy fields without additional strategy locks.

        "anti_duplicate_required": False,

        "one_direction_only_required": False,

        "active_trade_mode_lock_required": False,

        # Unit 10 responsibilities only.

        "payload_creation_allowed": False,
        "submission_allowed": False,
        "read_only": True,
    }

    # ========================================================
    # COMPLETE UNIT 11 HANDOVER
    # ========================================================

    result.update({
        "status": "READY",

        "execution_intent": upstream.get(
            "execution_intent", True
        ),

        "trade_plan_ready": True,

        "trade_plan": plan,

        "execution_ready": True,

        "execution_candidate": candidate,

        "entry_margin_usdt": margin,

        "quantity": quantity,

        "selected_leverage": leverage,

        "leverage_source": leverage_source,

        "max_backups": max_backups,

        "execution_boundary_ready": True,

        "submission_instruction": instruction,

        # Original Unit 11 compatibility fields.

        "demo_boundary_ready": True,

        "demo_submission_instruction":
            instruction,

        "skip_reason": "NONE",
    })

    return finish()


# ============================================================
# UNIT 10 HYBRID ADAPTER
# ORIGINAL CALL INTERFACE
# ============================================================

def fresh_unit_10_hybrid_adapter(
    execution_config,
    unit_9_result,
):
    return fresh_reconstruction_unit_10(
        execution_config,
        unit_9_result,
    )


# ============================================================
# SINGLE DIRECT EXECUTION
# ============================================================

FRESH_RECONSTRUCTION_UNIT_10_RESULT = (
    fresh_unit_10_hybrid_adapter(
        FRESH_RECONSTRUCTION_CONFIG,
        FRESH_RECONSTRUCTION_UNIT_9_RESULT,
    )
)

# Legacy compatibility marker.
# No startup validation routine.

FRESH_UNIT_10_VALIDATION_READY = True


# ============================================================
# END COMPLETE UNIT 10
# UNIT 11 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# START COMPLETE UNIT 11
# WEEX LEAN RECONSTRUCTION - 37278 MODEL
# DYNAMIC MARKET ORDER PAYLOAD - DEMO / LIVE
# UNIT 10 -> UNIT 11 -> UNIT 12
# ============================================================

import time
import uuid
from decimal import Decimal, InvalidOperation


UNIT_11_V3_INPUT_FIELDS = (
    "status",
    "active_mode",
    "direction",
    "signal_qualified",
    "execution_intent",
    "trade_plan_ready",
    "trade_plan",
    "execution_ready",
    "execution_candidate",
    "demo_boundary_ready",
    "demo_submission_instruction",
    "skip_reason",
    "order_payload_created",
    "demo_submission_requested",
    "real_submission_requested",
    "tp_execution_requested",
    "sl_execution_requested",
    "backup_execution_requested",
    "read_only",
)


UNIT_11_V3_OUTPUT_FIELDS = (
    UNIT_11_V3_INPUT_FIELDS[:11]
    + ("payload_ready", "order_payload")
    + UNIT_11_V3_INPUT_FIELDS[11:]
)


# ============================================================
# DECIMAL CONVERSION
# ============================================================

def unit_11_v3_decimal(value, label):

    try:
        number = Decimal(str(value))

    except (
        InvalidOperation,
        TypeError,
        ValueError
    ) as exc:

        raise ValueError(
            label + "_INVALID"
        ) from exc

    if not number.is_finite() or number <= 0:
        raise ValueError(
            label + "_NONPOSITIVE"
        )

    return number


# ============================================================
# ORIGINAL UNIT 12 OUTPUT CONTRACT
# ============================================================

def unit_11_v3_result(
    status,
    mode,
    direction,
    plan=None,
    candidate=None,
    instruction=None,
    payload=None,
    reason="NONE",
):

    ready = (
        status == "READY"
        and payload is not None
    )

    return {
        "status": status,

        "active_mode": mode,

        "direction": direction,

        "signal_qualified": ready,

        "execution_intent": ready,

        "trade_plan_ready": ready,

        "trade_plan":
            plan if ready else None,

        "execution_ready": ready,

        "execution_candidate":
            candidate if ready else None,

        "demo_boundary_ready": ready,

        "demo_submission_instruction":
            instruction if ready else None,

        "payload_ready": ready,

        "order_payload":
            payload if ready else None,

        "skip_reason": reason,

        "order_payload_created": ready,

        "demo_submission_requested": False,

        "real_submission_requested": False,

        "tp_execution_requested": False,

        "sl_execution_requested": False,

        "backup_execution_requested": False,

        "read_only": True,
    }


# ============================================================
# UNIT 11 MAIN
# ============================================================

def fresh_reconstruction_unit_11(
    config,
    unit_10_result,
):

    upstream = unit_10_result

    exchange = config.get("exchange") or {}

    status = upstream.get("status", "IDLE")

    mode = upstream.get(
        "active_mode", "NONE"
    )

    direction = str(
        upstream.get("direction") or "NONE"
    ).upper()

    plan = upstream.get("trade_plan")

    candidate = upstream.get(
        "execution_candidate"
    )

    instruction = (
        upstream.get("submission_instruction")
        or upstream.get(
            "demo_submission_instruction"
        )
    )

    data = (
        instruction
        if isinstance(instruction, dict)
        else {}
    )

    plan_data = (
        plan
        if isinstance(plan, dict)
        else {}
    )

    candidate_data = (
        candidate
        if isinstance(candidate, dict)
        else {}
    )

    # ========================================================
    # DYNAMIC EXECUTION ENVIRONMENT
    # ========================================================

    environment = (
        upstream.get("execution_environment")
        or data.get("execution_environment")
        or config.get("execution_environment")
    )

    market_symbol = (
        upstream.get("market_symbol")
        or data.get("market_symbol")
        or exchange.get("market_symbol")
    )

    demo_symbol = (
        upstream.get("demo_order_symbol")
        or exchange.get("demo_order_symbol")
    )

    order_symbol = (
        upstream.get("active_order_symbol")
        or data.get("active_order_symbol")
        or data.get("order_symbol")
        or data.get("symbol")
        or candidate_data.get("symbol")
        or plan_data.get("symbol")
    )

    # Legacy Unit 10 handover compatibility.

    if not order_symbol:

        order_symbol = (
            exchange.get("active_order_symbol")
            or exchange.get("order_symbol")
        )

        if not order_symbol:

            if environment == "DEMO":
                order_symbol = demo_symbol

            elif environment == "LIVE":
                order_symbol = market_symbol

    # ========================================================
    # COMPLETE UNIT 12 HANDOVER
    # ========================================================

    def finish(
        state,
        payload=None,
        reason="NONE",
    ):

        result = unit_11_v3_result(
            state,
            mode,
            direction,
            plan,
            candidate,
            instruction,
            payload,
            reason,
        )

        # Preserve additional upstream information.

        for key, value in upstream.items():
            result.setdefault(key, value)

        ready = result["payload_ready"]

        result.update({

            "unit_11_version":
                "UNIT11_V3_DYNAMIC_PAYLOAD",

            "unit_10_status":
                status,

            "signal_qualified":
                upstream.get(
                    "signal_qualified", ready
                ),

            "execution_environment":
                environment,

            "market_symbol":
                market_symbol,

            "demo_order_symbol":
                demo_symbol,

            "active_order_symbol":
                order_symbol,

            "order_symbol":
                order_symbol,

            "execution_boundary_ready":
                ready,

            "submission_instruction":
                instruction if ready else None,

            "client_order_id": (
                payload["newClientOrderId"]
                if ready else None
            ),

            "exchange_write":
                False,
        })

        # ====================================================
        # RENDER LOG REPORT
        # ====================================================

        report = {

            "EXECUTION ENVIRONMENT":
                environment,

            "MARKET SYMBOL":
                market_symbol,

            "ACTIVE ORDER SYMBOL":
                order_symbol,

            "ACTIVE MODE":
                mode,

            "DIRECTION":
                direction,

            "ENTRY MARGIN":
                result.get("entry_margin_usdt"),

            "SELECTED LEVERAGE":
                result.get("selected_leverage"),

            "LEVERAGE SOURCE":
                result.get("leverage_source"),

            "QUANTITY": (
                payload["quantity"]
                if ready
                else result.get("quantity")
            ),

            "CLIENT ORDER ID":
                result["client_order_id"],

            "PAYLOAD READY":
                ready,

            "ORDER PAYLOAD CREATED":
                result["order_payload_created"],

            "STATUS":
                state,

            "SKIP REASON":
                reason,

            "EXCHANGE WRITE":
                "NONE",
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
    # PRESERVE UPSTREAM EXECUTION DECISION
    # ========================================================

    if status != "READY":

        return finish(
            status,
            reason=(
                upstream.get("skip_reason")
                or "NONE"
            ),
        )

    if (
        not upstream.get("execution_ready")
        or not plan_data
    ):

        return finish(
            "IDLE",
            reason="UNIT10_HANDOVER_PENDING",
        )

    # ========================================================
    # REQUIRED ORDER DATA
    # ========================================================

    if (
        direction not in ("LONG", "SHORT")
        or not order_symbol
    ):

        return finish(
            "IDLE",
            reason="ORDER_DATA_PENDING",
        )

    # ========================================================
    # EXACT UPSTREAM QUANTITY
    # NO MARGIN OR LEVERAGE RECALCULATION
    # ========================================================

    try:

        quantity = unit_11_v3_decimal(
            plan_data.get("quantity"),
            "QUANTITY",
        )

    except ValueError:

        return finish(
            "IDLE",
            reason="QUANTITY_DATA_PENDING",
        )

    quantity_text = format(quantity, "f")

    if "." in quantity_text:
        quantity_text = quantity_text.rstrip("0").rstrip(".")

    # ========================================================
    # LONG AND SHORT ORDER MAPPING
    # ========================================================

    side = (
        "BUY"
        if direction == "LONG"
        else "SELL"
    )

    # ========================================================
    # ORIGINAL CLIENT ORDER ID GENERATION
    # ========================================================

    client_order_id = (
        "FR11"
        + (
            "L"
            if direction == "LONG"
            else "S"
        )
        + uuid.uuid4().hex[:24]
    )

    # ========================================================
    # ORIGINAL SIX-FIELD WEEX ORDER PAYLOAD
    # ========================================================

    payload = {

        "symbol":
            order_symbol,

        "side":
            side,

        "positionSide":
            direction,

        "type":
            "MARKET",

        "quantity":
            quantity_text,

        "newClientOrderId":
            client_order_id,
    }

    return finish(
        "READY",
        payload,
    )


# ============================================================
# ORIGINAL UNIT 11 HYBRID ADAPTER
# ============================================================

def fresh_unit_11_hybrid_adapter(
    execution_config,
    unit_10_result,
):

    return fresh_reconstruction_unit_11(
        execution_config,
        unit_10_result,
    )


# ============================================================
# SINGLE DIRECT EXECUTION
# ============================================================

FRESH_RECONSTRUCTION_UNIT_11_RESULT = (
    fresh_unit_11_hybrid_adapter(
        FRESH_RECONSTRUCTION_CONFIG,
        FRESH_RECONSTRUCTION_UNIT_10_RESULT,
    )
)

# Legacy compatibility marker.
# No startup self-test.

FRESH_UNIT_11_VALIDATION_READY = True


# ============================================================
# END COMPLETE UNIT 11
# UNIT 12 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# START COMPLETE UNIT 12
# WEEX LEAN RECONSTRUCTION - 37278 MODEL
# DEMO / LIVE INITIAL ENTRY EXECUTION
# UNIT 11 -> UNIT 12 -> UNIT 13
# ============================================================

import os
import re
import json
import time
import hmac
import base64
import hashlib
import urllib.request
import urllib.error
from decimal import Decimal, InvalidOperation


# Original compatibility constants.

UNIT_12_V5_BASE_URL = (
    "https://api-contract.weex.com"
)

UNIT_12_V5_POSITION_PATH = (
    "/capi/v3/sim/position/allPosition"
)

UNIT_12_V5_ORDER_PATH = (
    "/capi/v3/sim/order"
)


# ============================================================
# DECIMAL CONVERSION
# ============================================================

def unit_12_v5_decimal(
    value,
    name,
    allow_zero=False,
):

    try:
        number = Decimal(str(value))

    except (
        InvalidOperation,
        TypeError,
        ValueError
    ) as exc:

        raise ValueError(
            name + "_INVALID"
        ) from exc

    if (
        not number.is_finite()
        or number < 0
        or (number == 0 and not allow_zero)
    ):

        raise ValueError(
            name + "_INVALID"
        )

    return number


# ============================================================
# CLIENT ORDER ID
# ============================================================

def unit_12_v5_client_order_id(
    value,
    direction,
):

    if value is None or not str(value).strip():

        raise ValueError(
            "CLIENT_ORDER_ID_MISSING"
        )

    original = str(value)

    if re.fullmatch(
        r"[.A-Za-z0-9_:/-]{1,36}",
        original
    ):

        return original

    digest = hashlib.sha256(
        original.encode("utf-8")
    ).hexdigest()

    return (
        "FR12"
        + (
            "L"
            if direction == "LONG"
            else "S"
        )
        + digest[:28]
    )


# ============================================================
# DYNAMIC ACTIVE POSITION EXTRACTION
# ============================================================

def unit_12_v5_active_positions(
    rows,
    demo_symbol=None,
):

    active = []

    if not isinstance(rows, list):
        return active

    for record in rows:

        if not isinstance(record, dict):
            continue

        if demo_symbol and (
            str(record.get("symbol", "")).upper()
            != str(demo_symbol).upper()
        ):
            continue

        size = record.get("size")

        if size is None:

            size = record.get(
                "positionAmt",
                record.get("quantity")
            )

        try:

            number = Decimal(str(size))

        except (
            InvalidOperation,
            TypeError,
            ValueError
        ):

            continue

        if number.is_finite() and number != 0:

            active.append(record)

    return active


# ============================================================
# ORIGINAL UNIT 13 RESULT CONTRACT
# ============================================================

def unit_12_v5_result(
    unit_11_result,
    status,
    reason,
):

    upstream = unit_11_result

    rows = upstream.get("positions")

    if rows is None:

        rows = upstream.get(
            "open_positions", []
        )

    symbol = upstream.get(
        "active_order_symbol"
    )

    active = unit_12_v5_active_positions(
        rows,
        symbol,
    )

    result = dict(upstream)

    result.update({

        "unit": 12,

        "version": "V5",

        "status": status,

        "read_only": False,

        "unit_11_status":
            upstream.get("status"),

        "active_mode":
            upstream.get("active_mode"),

        "direction":
            upstream.get("direction"),

        "signal_qualified":
            upstream.get("signal_qualified") is True,

        "execution_intent":
            upstream.get("execution_intent") is True,

        # Account information inherited from Unit 8.

        "position_check_attempted": False,

        "position_check_completed": False,

        "position_endpoint_access": False,

        "position_http_status": None,

        "active_position_exists": bool(active),

        "active_positions": active,

        "initial_entry_permitted": False,

        "duplicate_initial_entry_blocked": False,

        # Independent management.

        "management_path_permitted": True,

        "tp_management_permitted": True,

        "backup_management_permitted": True,

        "demo_submission_attempted": False,

        "demo_submission_completed": False,

        "real_submission_attempted": False,

        "real_submission_completed": False,

        "submission_completed": False,

        "authenticated_request": False,

        "order_endpoint_access": False,

        "exchange_write": False,

        "exchange_write_unknown": False,

        "replayed_submission_result": False,

        "order_id": None,

        "client_order_id": None,

        "http_status": None,

        "request_path": None,

        "request_payload": None,

        "weex_response": None,

        "weex_error_code": None,

        "weex_error_message": None,

        "skip_reason": reason,
    })

    return result


# ============================================================
# EXECUTION ENVIRONMENT
# ============================================================

def unit_12_v5_config_check(config):

    return config.get(
        "execution_environment"
    ) in (
        "DEMO",
        "LIVE",
    )


# ============================================================
# DYNAMIC EXECUTION ROUTE
# ============================================================

def unit_12_v5_route(config):

    environment = config.get(
        "execution_environment"
    )

    exchange = config.get("exchange") or {}

    if environment == "LIVE":

        return (
            UNIT_12_V5_BASE_URL,
            "/capi/v3/order",
        )

    base = str(
        exchange.get("contract_base_url")
        or UNIT_12_V5_BASE_URL
    ).rstrip("/")

    # Preserve the working legacy demo route,
    # unless Unit 2 selects the simulation host.

    if base == "https://api-sim.weex.com":

        return (
            base,
            "/capi/v3/order",
        )

    return (
        UNIT_12_V5_BASE_URL,
        UNIT_12_V5_ORDER_PATH,
    )


# ============================================================
# PRESERVE UNIT 11 ORDER PAYLOAD
# ============================================================

def unit_12_v5_validate_payload(
    config,
    upstream,
):

    original = upstream.get(
        "order_payload"
    )

    if not isinstance(original, dict):

        raise ValueError(
            "ORDER_PAYLOAD_MISSING"
        )

    payload = dict(original)

    direction = upstream.get("direction")

    expected_side = {
        "LONG": "BUY",
        "SHORT": "SELL",
    }.get(direction)

    symbol = upstream.get(
        "active_order_symbol"
    )

    if (
        not expected_side
        or not payload.get("symbol")
        or (
            symbol
            and payload["symbol"] != symbol
        )
        or payload.get("side") != expected_side
        or payload.get("positionSide") != direction
        or payload.get("type") != "MARKET"
    ):

        raise ValueError(
            "ORDER_DATA_PENDING"
        )

    quantity = unit_12_v5_decimal(
        payload.get("quantity"),
        "QUANTITY",
    )

    payload["newClientOrderId"] = (
        unit_12_v5_client_order_id(
            payload.get("newClientOrderId"),
            direction,
        )
    )

    return payload, quantity


# ============================================================
# AUTHENTICATED WEEX REQUEST
# REUSE UNIT 8 CREDENTIAL SELECTOR
# ============================================================

def unit_12_v5_request(
    method,
    path,
    body=None,
    config=None,
    credentials=None,
):

    if config is None:

        config = FRESH_RECONSTRUCTION_CONFIG

    key, secret, phrase = (

        credentials

        if credentials is not None

        else unit_8_credentials(config)
    )

    if not all((key, secret, phrase)):

        raise ValueError(
            "WEEX_CREDENTIALS_MISSING"
        )

    base, _ = unit_12_v5_route(config)

    method = method.upper()

    body_text = (

        json.dumps(
            body,
            separators=(",", ":"),
            ensure_ascii=False,
        )

        if body is not None

        else ""
    )

    timestamp = str(
        int(time.time() * 1000)
    )

    message = (
        timestamp
        + method
        + path
        + body_text
    )

    signature = base64.b64encode(
        hmac.new(
            secret.encode("utf-8"),
            message.encode("utf-8"),
            hashlib.sha256,
        ).digest()
    ).decode("utf-8")

    request = urllib.request.Request(

        base + path,

        data=(
            body_text.encode("utf-8")
            if body is not None
            else None
        ),

        method=method,

        headers={

            "ACCESS-KEY": key,

            "ACCESS-SIGN": signature,

            "ACCESS-TIMESTAMP": timestamp,

            "ACCESS-PASSPHRASE": phrase,

            "Content-Type": "application/json",

            "Accept": "application/json",

            "locale": "en-US",
        },
    )

    try:

        with urllib.request.urlopen(
            request,
            timeout=15,
        ) as response:

            status = response.getcode()

            raw = response.read().decode(
                "utf-8",
                errors="replace",
            )

    except urllib.error.HTTPError as exc:

        status = exc.code

        raw = exc.read().decode(
            "utf-8",
            errors="replace",
        )

    try:

        response_data = json.loads(raw)

    except ValueError:

        response_data = {
            "error": "INVALID_RESPONSE_JSON"
        }

    return status, response_data


# ============================================================
# DIRECT INITIAL ENTRY EXECUTION
# ============================================================

def fresh_reconstruction_unit_12(
    config,
    unit_11_result,
):

    upstream = unit_11_result

    environment = config.get(
        "execution_environment"
    )

    bot_mode = str(

        os.getenv("BOT_MODE")

        or config.get("bot_mode")

        or "PAUSE"

    ).strip().upper()

    result = unit_12_v5_result(
        upstream,
        "IDLE",
        "NONE",
    )

    result["execution_environment"] = (

        upstream.get("execution_environment")

        or environment
    )

    result["bot_mode"] = bot_mode

    # ========================================================
    # RENDER LOG REPORT
    # ========================================================

    def finish(
        status,
        reason="NONE",
    ):

        result.update(
            status=status,
            skip_reason=reason,
        )

        report = {

            "BOT_MODE":
                bot_mode,

            "EXECUTION ENVIRONMENT":
                result["execution_environment"],

            "ACTIVE ORDER SYMBOL":
                result.get("active_order_symbol"),

            "ENTRY MARGIN":
                result.get("entry_margin_usdt"),

            "SELECTED LEVERAGE":
                result.get("selected_leverage"),

            "QUANTITY":
                result.get("quantity"),

            "CLIENT ORDER ID":
                result["client_order_id"],

            "ORDER ID":
                result["order_id"],

            "HTTP STATUS":
                result["http_status"],

            "WEEX ERROR CODE":
                result["weex_error_code"],

            "WEEX ERROR MESSAGE":
                result["weex_error_message"],

            "DEMO SUBMISSION COMPLETED":
                result["demo_submission_completed"],

            "REAL SUBMISSION COMPLETED":
                result["real_submission_completed"],

            "MANAGEMENT INDEPENDENT":
                True,

            "STATUS":
                status,

            "SKIP REASON":
                reason,
        }

        for key, value in report.items():

            log(
                "UNIT 12 "
                + key
                + " = "
                + str(value)
            )

        return result

    # ========================================================
    # BOT_MODE CONTROLS NEW ENTRY ONLY
    # ========================================================

    if bot_mode != "RUN":

        return finish(
            "IDLE",
            "BOT_MODE_PAUSE",
        )

    # ========================================================
    # PRESERVE UNIT 11 DECISION
    # ========================================================

    if (
        upstream.get("status") != "READY"
        or not upstream.get("payload_ready")
    ):

        return finish(

            upstream.get("status", "IDLE")

            if upstream.get("status") != "READY"

            else "IDLE",

            upstream.get("skip_reason")

            or "NO_ACCEPTABLE_CANDIDATE",
        )

    if (
        not unit_12_v5_config_check(config)
        or result["execution_environment"] != environment
    ):

        return finish(
            "IDLE",
            "EXECUTION_CONTEXT_PENDING",
        )

    # ========================================================
    # ORDER PAYLOAD AND SELECTED CREDENTIALS
    # ========================================================

    try:

        payload, quantity = (
            unit_12_v5_validate_payload(
                config,
                upstream,
            )
        )

        credentials = tuple(
            unit_8_credentials(config)
        )

        if len(credentials) != 3:

            raise ValueError(
                "CREDENTIALS_INVALID"
            )

    except Exception as exc:

        return finish(
            "IDLE",
            "ORDER_DATA_PENDING_"
            + type(exc).__name__,
        )

    if not all(credentials):

        return finish(
            "IDLE",
            "WEEX_CREDENTIALS_MISSING",
        )

    base, path = unit_12_v5_route(config)

        # SUBMISSION DIAGNOSTICS ONLY
    if environment == "DEMO":

        log("UNIT 12 ACTUAL SUBMISSION URL = " + base + path)

        log(
            "UNIT 12 ACTUAL ORDER PAYLOAD = "
            + json.dumps(payload)
        )

        if not globals().get("_WEEX_DIRECTORY_DIAGNOSTIC_DONE"):

            globals()["_WEEX_DIRECTORY_DIAGNOSTIC_DONE"] = True

            for host in (
                "https://api-contract.weex.com",
                "https://api-sim.weex.com"
            ):

                try:
                    request_diag = urllib.request.Request(
                        host + "/capi/v3/market/apiTradingSymbols",
                        method="GET",
                        headers={
                            "Accept": "application/json",
                            "User-Agent": "WEEX-Diagnostic"
                        }
                    )

                    with urllib.request.urlopen(
                        request_diag,
                        timeout=5
                    ) as response_diag:

                        directory = json.loads(
                            response_diag.read().decode("utf-8")
                        )

                    if isinstance(directory, dict):
                        directory = directory.get("data", directory)

                    if isinstance(directory, dict):
                        directory = directory.get("symbols", [])

                    supported = {
                        str(
                            item.get("symbol", "")
                            if isinstance(item, dict)
                            else item
                        ).upper()
                        for item in directory
                    }

                    log(
                        "UNIT 12 API DIRECTORY = "
                        + host
                    )

                    for market_diag in (
                        "FRAXUSDT",
                        "HOMEUSDT",
                        "XLMUSDT",
                        "NEARUSDT",
                        "BTCUSDT"
                    ):
                        demo_diag = market_diag[:-4] + "SUSDT"

                        log(
                            "UNIT 12 API SYMBOL CHECK = "
                            + market_diag
                            + " USDT_SUPPORTED = "
                            + str(market_diag in supported)
                            + " SUSDT_SUPPORTED = "
                            + str(demo_diag in supported)
                        )

                except Exception as exc_diag:

                    log(
                        "UNIT 12 API DIRECTORY ERROR = "
                        + host + " " + str(exc_diag)
                    )
    client_id = payload["newClientOrderId"]

    result.update({

        "active_order_symbol":
            payload["symbol"],

        "quantity":
            format(quantity, "f"),

        "client_order_id":
            client_id,

        "request_path":
            path,

        "request_payload":
            payload,

        "initial_entry_permitted":
            True,

        "credential_source": (

            "WEEX_DEMO"

            if environment == "DEMO"

            else "WEEX_LIVE"
        ),
    })

    # ========================================================
    # ORIGINAL EXACT CLIENT ORDER ID ATTEMPT HANDLING
    # NO RESTRICTION ON OTHER CANDIDATES OR MANAGEMENT
    # ========================================================

    attempts = globals().setdefault(
        "_UNIT12_V5_SUBMISSION_RESULTS",
        {},
    )

    attempt_key = (
        environment,
        base,
        payload["symbol"],
        client_id,
    )

    pending = {

        "status":
            "ORDER_UNCERTAIN",

        "skip_reason":
            "ORDER_REQUEST_IN_PROGRESS",

        "exchange_write_unknown":
            True,
    }

    previous = attempts.setdefault(
        attempt_key,
        pending,
    )

    if previous is not pending:

        result.update(previous)

        result["demo_submission_attempted"] = False

        result["real_submission_attempted"] = False

        result["exchange_write"] = False

        result["replayed_submission_result"] = True

        return finish(
            result["status"],
            result["skip_reason"],
        )

    # ========================================================
    # ACTUAL ORDER SUBMISSION
    # ========================================================

    result["demo_submission_attempted"] = (
        environment == "DEMO"
    )

    result["real_submission_attempted"] = (
        environment == "LIVE"
    )

    result["authenticated_request"] = True

    def completed(
        status,
        reason,
    ):

        result.update(
            status=status,
            skip_reason=reason,
        )

        fields = (
            "status",
            "skip_reason",
            "order_id",
            "client_order_id",
            "http_status",
            "order_endpoint_access",
            "weex_response",
            "weex_error_code",
            "weex_error_message",
            "demo_submission_completed",
            "real_submission_completed",
            "submission_completed",
            "exchange_write_unknown",
        )

        attempts[attempt_key] = {
            key: result[key]
            for key in fields
        }

        return finish(
            status,
            reason,
        )

    try:

        http, response = unit_12_v5_request(
            "POST",
            path,
            payload,
            config,
            credentials,
        )

    except Exception as exc:

        result["exchange_write_unknown"] = True

        return completed(
            "ORDER_UNCERTAIN",
            "ORDER_REQUEST_"
            + type(exc).__name__,
        )

    result.update(

        http_status=http,

        order_endpoint_access=True,

        weex_response=response,
    )

    # ========================================================
    # EXCHANGE ERROR DETAILS
    # ========================================================

    if isinstance(response, dict):

        info = response.get("data")

        if not isinstance(info, dict):

            info = response

        result["weex_error_code"] = info.get(
            "errorCode",
            response.get("code"),
        )

        message = (

            info.get("errorMessage")

            or response.get("msg")

            or response.get("message")

            or response.get("error")
        )

        result["weex_error_message"] = (

            str(message)[:250]

            if message

            else None
        )

    # ========================================================
    # HTTP RESPONSE HANDLING
    # ========================================================

    if http >= 500 or http == 408:

        result["exchange_write_unknown"] = True

        return completed(
            "ORDER_UNCERTAIN",
            "WEEX_HTTP_" + str(http),
        )

    if not 200 <= http < 300:

        code = str(
            result.get("weex_error_code")
        )

        reason = {

            "-1058": "WEEX_API_TRADING_PAIR_UNSUPPORTED",

            "-1160": "WEEX_DECIMAL_PRECISION_ERROR",

        }.get(
            code,
            "WEEX_HTTP_" + str(http)
        )

        return completed(
            "ORDER_REJECTED",
            reason
        )

    if not isinstance(response, dict):

        result["exchange_write_unknown"] = True

        return completed(
            "ORDER_UNCERTAIN",
            "INVALID_ORDER_RESPONSE",
        )

    # ========================================================
    # WEEX ORDER ACKNOWLEDGEMENT
    # ========================================================

    data = response.get("data")

    if not isinstance(data, dict):

        data = response

    success = data.get(
        "success",
        response.get("success"),
    )

    code = response.get("code")

    error_code = data.get(
        "errorCode",
        response.get("errorCode"),
    )

    if (
        success is False

        or (
            code is not None
            and str(code) not in (
                "0",
                "200",
                "00000",
            )
        )

        or (
            error_code is not None
            and str(error_code) not in (
                "",
                "0",
                "00000",
            )
        )
    ):

        rejected_code = str(
            error_code or code
        )

        reason = {

            "-1058": "WEEX_API_TRADING_PAIR_UNSUPPORTED",

            "-1160": "WEEX_DECIMAL_PRECISION_ERROR",

        }.get(
            rejected_code,
            "WEEX_ORDER_REJECTED"
        )

        return completed(
            "ORDER_REJECTED",
            reason
        )

    order_id = data.get("orderId")

    acknowledged = (

        success is True

        or (

            success is None

            and str(code) in (
                "0",
                "200",
                "00000",
            )
        )
    )

    if not acknowledged or not order_id:

        result["exchange_write_unknown"] = True

        return completed(
            "ORDER_UNCERTAIN",
            "ORDER_ACKNOWLEDGEMENT_PENDING",
        )

    # ========================================================
    # SUCCESSFUL DEMO OR LIVE SUBMISSION
    # ========================================================

    result.update({

        "order_id":
            str(order_id),

        "demo_submission_completed":
            environment == "DEMO",

        "real_submission_completed":
            environment == "LIVE",

        "submission_completed":
            True,

        "exchange_write":
            True,
    })

    return completed(

        "DEMO_SUBMITTED"

        if environment == "DEMO"

        else "LIVE_SUBMITTED",

        "NONE",
    )


# ============================================================
# ORIGINAL UNIT 12 HYBRID EXECUTION ADAPTER
# ============================================================

def fresh_unit_12_hybrid_execution_adapter(
    execution_config,
    unit_11_result,
):

    return fresh_reconstruction_unit_12(
        execution_config,
        unit_11_result,
    )


# ============================================================
# SINGLE DIRECT EXECUTION
# ============================================================

FRESH_RECONSTRUCTION_UNIT_12_RESULT = (

    fresh_unit_12_hybrid_execution_adapter(

        FRESH_RECONSTRUCTION_CONFIG,

        FRESH_RECONSTRUCTION_UNIT_11_RESULT,
    )
)

FRESH_UNIT_12_VALIDATION_READY = True


# ============================================================
# END COMPLETE UNIT 12
# UNIT 13 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# COMPLETE UNIT 13 V9 - REPLACEMENT - PART 1 OF 3
# POSITION, ACCOUNT, SQLITE AND TRANSACTION FOUNDATION
# ============================================================

import os
import json
import time
import hashlib
import sqlite3
import uuid
import urllib.parse
import urllib.request

from decimal import Decimal, InvalidOperation, ROUND_DOWN, ROUND_UP
from contextlib import closing

UNIT13_V9_VERSION = 'V9'

UNIT13_V4_BASE = 'https://api-contract.weex.com'

UNIT13_V4_POSITION = '/capi/v3/sim/position/allPosition'

UNIT13_V4_ORDER = '/capi/v3/sim/order'

UNIT13_V4_HISTORY = '/capi/v3/sim/order/history'

UNIT13_V9_DB_PATH = '/var/data/unit13_execution_v8.sqlite3'


def unit_13_v4_D(value, name='NUMBER', allow_zero=False):
    number = Decimal(str(value))
    if not number.is_finite():
        raise ValueError(name)
    return number


def unit_13_amount(value):
    return format(unit_13_v4_D(value), 'f')


def unit_13_floor(quantity, step):
    D = unit_13_v4_D
    return (D(quantity) / D(step)).to_integral_value(rounding=ROUND_DOWN) * D(step)


def unit_13_v4_allocation(total, step, pct1=10, pct2=20, minimum=None):
    D = unit_13_v4_D
    total, step = (D(total), D(step))
    minimum = D(minimum if minimum is not None else step)
    n = int(total / step)
    m = max(1, int((minimum / step).to_integral_value(rounding=ROUND_UP)))
    a = b = 0
    c = n
    if n >= 3 * m:
        a = min(max(m, int(D(n) * D(pct1) / 100)), n - 2 * m)
        b = min(max(m, int(D(n) * D(pct2) / 100)), n - a - m)
        c = n - a - b
    elif n >= 2 * m:
        a, b, c = (m, n - m, 0)
    elif n >= m:
        a, b, c = (n, 0, 0)
    return (D(a) * step, D(b) * step, D(c) * step)


def unit_13_v4_targets(entry, leverage, side, price_step, tp1_floor, tp2_floor, taker_fee):
    D = unit_13_v4_D
    entry, leverage, step = (D(entry), D(leverage), D(price_step))
    fee_roi = 2 * D(taker_fee) * leverage
    sign = D(1) if side.upper() == 'LONG' else D(-1)
    rounding = ROUND_UP if sign > 0 else ROUND_DOWN
    targets = []
    for floor in (tp1_floor, tp2_floor):
        raw = entry * (1 + sign * (D(floor) + fee_roi) / leverage / 100)
        targets.append((raw / step).to_integral_value(rounding=rounding) * step)
    t1, t2 = targets
    if sign * (t2 - t1) <= 0:
        t2 = t1 + sign * step
    return (t1, t2)


def unit_13_target_reached(side, mark, target):
    D = unit_13_v4_D
    return D(mark) >= D(target) if side.upper() == 'LONG' else D(mark) <= D(target)


def unit_13_config(config=None):
    return config if config is not None else globals().get('_UNIT13_ACTIVE_CONFIG', globals().get('FRESH_RECONSTRUCTION_CONFIG', {}))


def unit_13_scope():
    return unit_13_config().get('execution_environment', 'DEMO')


def unit_13_14_active_symbols():
    config = unit_13_config()
    exchange = config.get('exchange', {})
    market = exchange.get('market_symbol')
    order = exchange.get('active_order_symbol') or exchange.get('order_symbol')
    if not order:
        order = exchange.get('demo_order_symbol') if unit_13_scope() == 'DEMO' else market
    return (market, order)


def unit_13_v4_signed_request(method, path, payload=None, config=None):
    config = unit_13_config(config)
    _, order_path = unit_12_v5_route(config)

    if order_path != UNIT13_V4_ORDER:
        path = {
            UNIT13_V4_POSITION: '/capi/v3/account/position/allPosition',
            UNIT13_V4_ORDER: order_path,
            UNIT13_V4_HISTORY: '/capi/v3/order/history'
        }.get(path, path)

    method = method.upper()

    if method == 'GET' and payload:
        path += '?' + urllib.parse.urlencode(payload)

    http, response = unit_12_v5_request(
        method, path, payload if method == 'POST' else None, config
    )

    if not 200 <= http < 300:
        error = RuntimeError('UNIT 13 WEEX HTTP ' + str(http))
        error.http_status = http
        error.exchange_response = response
        raise error

    if method == 'GET' and isinstance(response, dict):
        code = response.get('code')
        if response.get('success') is False or (code is not None and str(code) not in ('0', '200', '00000')):
            raise RuntimeError('WEEX_READ_REJECTED')

    return response


def unit_13_response_records(response):
    if isinstance(response, list):
        return response
    if isinstance(response, dict):
        for key in ('data', 'list', 'rows', 'records', 'positions', 'orders', 'orderList', 'items'):
            value = response.get(key)
            if isinstance(value, (list, dict)):
                try:
                    return unit_13_response_records(value)
                except ValueError:
                    pass
    raise ValueError('UNRECOGNIZED_EXCHANGE_RECORDS')


def unit_13_side(position):
    return str(position.get('positionSide') or position.get('side') or '').upper()


def unit_13_size(position):
    return abs(unit_13_v4_D(position.get('size') or position.get('positionAmt') or 0))


def unit_13_v4_positions():
    _, symbol = unit_13_14_active_symbols()
    records = unit_13_response_records(unit_13_v4_signed_request('GET', UNIT13_V4_POSITION))
    return [
        p for p in records
        if str(p.get('symbol', '')).upper() == str(symbol).upper()
        and unit_13_size(p) > 0
        and (unit_13_side(p) in ('LONG', 'SHORT'))
    ]


def unit_13_cycle_id(position):
    symbol = str(position.get('symbol') or '').upper()
    side = unit_13_side(position)
    pid = str(position.get('id') or position.get('positionId') or '')
    opened = str(position.get('createdTime') or position.get('openTime') or '')

    if not pid and (not opened):
        pid = str(position.get('separatedOpenOrderId') or position.get('createdMatchSequenceId') or '')

    if not pid and (not opened):
        raise ValueError('POSITION_IDENTITY_UNAVAILABLE')

    identity = symbol + ':' + side + ':' + pid + ':' + opened
    return hashlib.sha256(identity.encode()).hexdigest()[:32]


def unit_13_current_position(side, symbol=None, cycle_id=None):
    positions = unit_13_v4_positions()
    matches = [
        p for p in positions
        if unit_13_side(p) == side.upper()
        and (not symbol or p.get('symbol') == symbol)
    ]
    if cycle_id is not None:
        matches = [p for p in matches if unit_13_cycle_id(p) == cycle_id]

    return matches[0] if len(matches) == 1 else None


def unit_13_active_size(side, cycle_id=None):
    p = unit_13_current_position(side, cycle_id=cycle_id)
    return unit_13_size(p) if p is not None else Decimal(0)


def unit_13_v4_mark_price():
    market, _ = unit_13_14_active_symbols()
    query = urllib.parse.urlencode({'symbol': market, 'priceType': 'MARK'})

    with urllib.request.urlopen(
        UNIT13_V4_BASE + '/capi/v3/market/symbolPrice?' + query,
        timeout=15
    ) as response:
        data = json.loads(response.read().decode('utf-8'))

    return unit_13_v4_D(data['price'])


def unit_13_v4_history(symbol):
    return unit_13_response_records(
        unit_13_v4_signed_request(
            'GET', UNIT13_V4_HISTORY,
            {'symbol': symbol, 'limit': 500, 'page': 0}
        )
    )


def unit_13_v4_trades(symbol):
    _, order_path = unit_12_v5_route(unit_13_config())
    if order_path == UNIT13_V4_ORDER:
        return []
    return unit_13_response_records(
        unit_13_v4_signed_request(
            'GET', '/capi/v3/userTrades',
            {'symbol': symbol, 'limit': 100}
        )
    )


def unit_13_new_client_id(stage):
    return ('FR13-' + str(stage)[:6] + '-' + uuid.uuid4().hex[:24])[:36]


def unit_13_submit_close(symbol, side, quantity, client_id):
    return unit_13_v4_signed_request(
        'POST', UNIT13_V4_ORDER,
        {
            'symbol': symbol,
            'side': 'SELL' if side == 'LONG' else 'BUY',
            'positionSide': side,
            'type': 'MARKET',
            'quantity': unit_13_amount(quantity),
            'newClientOrderId': client_id
        }
    )


def unit_13_response_details(response):
    record = dict(response) if isinstance(response, dict) else {}

    if isinstance(record.get('data'), dict):
        record.update(record['data'])

    exchange_id = record.get('orderId') or record.get('order_id')
    status = str(record.get('status') or record.get('orderStatus') or '').upper()
    fill = unit_13_v4_D(record.get('executedQty') or record.get('filledQty') or 0)
    code = record.get('errorCode')

    if record.get('success') is False or status == 'REJECTED' or (code is not None and str(code) not in ('', '0', '00000')):
        state = 'REJECTED'
    elif status in ('CANCELED', 'CANCELLED', 'EXPIRED'):
        state = status
    elif status == 'FILLED':
        state = 'FILLED' if fill > 0 else 'FILL_QUANTITY_UNREPORTED'
    elif fill > 0:
        state = 'PARTIALLY_FILLED'
    elif exchange_id:
        state = 'ACKNOWLEDGED'
    else:
        state = 'SUBMISSION_UNCERTAIN'

    return {
        'order_id': str(exchange_id) if exchange_id else None,
        'status': state,
        'filled_quantity': unit_13_amount(fill),
        'exchange_status': status,
        'exchange_response': response
    }


# ============================================================
# SQLITE DATABASE FOUNDATION
# ============================================================

def unit_13_db():
    directory = os.path.dirname(UNIT13_V9_DB_PATH)

    if directory:
        os.makedirs(directory, exist_ok=True)

    db = sqlite3.connect(UNIT13_V9_DB_PATH, timeout=30)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA journal_mode=WAL')

    db.executescript("""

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
            exchange_response TEXT,
            execution_error TEXT,
            created_at INTEGER NOT NULL,
            updated_at INTEGER NOT NULL
        );

        CREATE INDEX IF NOT EXISTS unit13_tp_cycle_index
        ON unit13_tp_orders(
            symbol,position_side,cycle_id,stage
        );

        CREATE TABLE IF NOT EXISTS unit13_tp_activation (
            symbol TEXT NOT NULL,
            side TEXT NOT NULL,
            cycle_id TEXT NOT NULL,
            stage TEXT NOT NULL,
            PRIMARY KEY(symbol,side,cycle_id,stage)
        );

        CREATE TABLE IF NOT EXISTS unit13_virtual_openings (
            environment TEXT NOT NULL,
            symbol TEXT NOT NULL,
            order_key TEXT NOT NULL,
            parent_cycle_id TEXT NOT NULL,
            position_side TEXT NOT NULL,
            entry_stage TEXT NOT NULL,
            virtual_id TEXT NOT NULL,
            exchange_order_id TEXT,
            confirmed_quantity TEXT NOT NULL,
            confirmed_value TEXT NOT NULL,
            source TEXT NOT NULL,
            superseded INTEGER DEFAULT 0,
            PRIMARY KEY(environment,symbol,order_key)
        );

        CREATE TABLE IF NOT EXISTS unit13_virtual_adjustments (
            environment TEXT NOT NULL,
            virtual_id TEXT NOT NULL,
            action TEXT NOT NULL,
            exchange_order_id TEXT NOT NULL,
            confirmed_quantity TEXT NOT NULL,
            PRIMARY KEY(
                environment,
                virtual_id,
                action,
                exchange_order_id
            )
        );

    """)

    columns = {
        r['name']
        for r in db.execute('PRAGMA table_info(unit13_tp_orders)')
    }

    if 'environment' not in columns:
        db.execute("""
            ALTER TABLE unit13_tp_orders
            ADD COLUMN environment TEXT
            NOT NULL DEFAULT 'DEMO'
        """)

    db.commit()
    return db


def unit_13_initialize_database():
    with closing(unit_13_db()):
        pass
    return True


def unit_13_record_order(symbol, side, cycle_id, stage, quantity, client_id):
    now = int(time.time() * 1000)

    with closing(unit_13_db()) as db, db:
        db.execute("""

            INSERT INTO unit13_tp_orders (
                client_id,
                symbol,
                position_side,
                cycle_id,
                stage,
                quantity,
                status,
                created_at,
                updated_at,
                environment
            )

            VALUES (?,?,?,?,?,?,?,?,?,?)

        """, (
            client_id, symbol, side, cycle_id, stage,
            unit_13_amount(quantity), 'SUBMITTING',
            now, now, unit_13_scope()
        ))

    return client_id


def unit_13_read_transaction(client_id):
    with closing(unit_13_db()) as db, db:
        row = db.execute("""

            SELECT * FROM unit13_tp_orders
            WHERE client_id=?

        """, (client_id,)).fetchone()

    return dict(row) if row else None


def unit_13_read_orders(symbol, side, cycle_id, stage=None):
    sql = """

        SELECT * FROM unit13_tp_orders
        WHERE environment=?
        AND symbol=?
        AND position_side=?
        AND cycle_id=?

    """

    args = [unit_13_scope(), symbol, side, cycle_id]

    if stage is not None:
        sql += ' AND stage=?'
        args.append(stage)

    with closing(unit_13_db()) as db, db:
        rows = db.execute(
            sql + ' ORDER BY created_at,client_id', args
        ).fetchall()

    return [dict(row) for row in rows]


def unit_13_update_order(client_id, status, exchange_order_id=None, filled_quantity=None, exchange_response=None, execution_error=None):
    D = unit_13_v4_D

    with closing(unit_13_db()) as db, db:
        row = db.execute("""

            SELECT * FROM unit13_tp_orders
            WHERE client_id=?

        """, (client_id,)).fetchone()

        if row is None:
            raise ValueError('TRANSACTION_NOT_FOUND')

        previous = D(row['filled_quantity'])

        fill = previous if filled_quantity is None else max(previous, D(filled_quantity))

        if fill >= D(row['quantity']):
            status = 'FILLED'
        elif status == 'FILLED':
            status = 'FILL_QUANTITY_UNREPORTED'

        if unit_13_terminal_status(row['status']) and fill == previous and (not unit_13_terminal_status(status)):
            status = row['status']

        changed = fill != previous or status != row['status']

        db.execute("""

            UPDATE unit13_tp_orders
            SET status=?,
                filled_quantity=?,
                exchange_order_id=COALESCE(
                    ?,exchange_order_id
                ),
                exchange_response=COALESCE(
                    ?,exchange_response
                ),
                execution_error=?,
                updated_at=?
            WHERE client_id=?

        """, (
            status,
            unit_13_amount(fill),
            str(exchange_order_id) if exchange_order_id else None,
            json.dumps(exchange_response, default=str) if exchange_response is not None else None,
            execution_error,
            int(time.time() * 1000) if changed else row['updated_at'],
            client_id
        ))


def unit_13_terminal_status(status):
    return str(status).upper() in (
        'FILLED', 'CANCELED', 'CANCELLED',
        'EXPIRED', 'REJECTED', 'PARTIAL_TERMINAL',
        'TERMINAL_UNFILLED'
    )


def unit_13_find_history_order(order, history):
    matches = []

    for r in history:
        cid = str(r.get('clientOrderId') or r.get('newClientOrderId') or '')
        oid = str(r.get('orderId') or '')
        expected_id = str(order.get('exchange_order_id') or '')

        if not (cid and cid == order['client_id'] or (expected_id and oid == expected_id)):
            continue

        if expected_id and oid and (oid != expected_id):
            continue

        if cid and cid != order['client_id']:
            continue

        if r.get('symbol') and r['symbol'] != order['symbol']:
            continue

        if r.get('positionSide') and r['positionSide'] != order['position_side']:
            continue

        matches.append(r)

    return max(
        matches,
        key=lambda r: (
            unit_13_v4_D(r.get('executedQty') or r.get('filledQty') or 0),
            int(r.get('updateTime') or r.get('time') or 0)
        ),
        default=None
    )


def unit_13_reconcile_order(order, history):
    record = unit_13_find_history_order(order, history)

    if record is not None:
        d = unit_13_response_details(record)
        unit_13_update_order(
            order['client_id'],
            d['status'],
            d['order_id'],
            d['filled_quantity'],
            exchange_response=record
        )
        return unit_13_read_transaction(order['client_id'])

    return order


def unit_13_reconcile_cycle(symbol, side, cycle_id, history=None):
    D = unit_13_v4_D
    error = None

    if history is None:
        try:
            history = unit_13_v4_history(symbol)
        except Exception as exc:
            history, error = ([], str(exc))

    totals = {s: D(0) for s in ('TP1', 'TP2', 'TP3')}
    unresolved = dict(totals)
    orders = []
    counted = set()

    for order in unit_13_read_orders(symbol, side, cycle_id):
        try:
            order = unit_13_reconcile_order(order, history)
        except Exception as exc:
            error = str(exc)

        orders.append(order)

        stage = order['stage']
        identity = order.get('exchange_order_id') or order['client_id']

        if stage not in totals or identity in counted:
            continue

        counted.add(identity)
        fill = D(order['filled_quantity'])
        totals[stage] += fill

        if not unit_13_terminal_status(order['status']):
            unresolved[stage] += max(D(0), D(order['quantity']) - fill)

    return {
        'filled': totals,
        'pending': {s: q > 0 for s, q in unresolved.items()},
        'unresolved_quantity': unresolved,
        'orders': orders,
        'history_error': error
    }


def unit_13_submission_error(exc):
    http = getattr(exc, 'http_status', None)

    return {
        'status': 'REJECTED' if http in (400, 401, 403, 404, 405, 422, 429) else 'SUBMISSION_UNCERTAIN',
        'http_status': http,
        'exchange_response': getattr(exc, 'exchange_response', None),
        'error': str(exc)
    }


def unit_13_execute_tp(symbol, side, cycle_id, stage, quantity):
    D = unit_13_v4_D
    cid = unit_13_new_client_id(stage)

    unit_13_record_order(
        symbol, side, cycle_id, stage, quantity, cid
    )

    try:
        response = unit_13_submit_close(symbol, side, quantity, cid)
        details = unit_13_response_details(response)

        unit_13_update_order(
            cid, details['status'], details['order_id'],
            details['filled_quantity'], exchange_response=response
        )

    except Exception as exc:
        failure = unit_13_submission_error(exc)

        unit_13_update_order(
            cid, failure['status'],
            exchange_response=failure['exchange_response'],
            execution_error=failure['error']
        )

    order = unit_13_read_transaction(cid)

    try:
        order = unit_13_reconcile_order(
            order, unit_13_v4_history(symbol)
        )
    except Exception:
        pass

    fill = D(order['filled_quantity'])
    remaining = max(D(0), D(quantity) - fill)

    return {
        'symbol': symbol,
        'position_side': side,
        'cycle_id': cycle_id,
        'stage': stage,
        'client_id': cid,
        'order_id': order['exchange_order_id'],
        'status': order['status'],
        'attempted': True,
        'completed': remaining == 0,
        'requested_quantity': unit_13_amount(quantity),
        'filled_quantity': unit_13_amount(fill),
        'remaining_quantity': unit_13_amount(remaining),
        'exchange_write': bool(fill > 0 or (order['exchange_order_id'] and order['status'] != 'REJECTED')),
        'submission_uncertain': not unit_13_terminal_status(order['status']) and remaining > 0,
        'retry_available': remaining > 0 and unit_13_terminal_status(order['status']),
        'exchange_response': order['exchange_response'],
        'error': order['execution_error']
    }


# ============================================================
# END PART 1 OF 3
# PART 2 FOLLOWS
# ============================================================


# ============================================================
# COMPLETE UNIT 13 V9 - PART 2 OF 3
# INDEPENDENT VIRTUAL POSITION MANAGEMENT
# ============================================================

def unit_13_virtual_id(parent_cycle_id, symbol, side, stage):
    identity = json.dumps(
        [parent_cycle_id, symbol, side, stage],
        separators=(',', ':')
    )
    return 'VP-' + stage + '-' + hashlib.sha256(
        identity.encode()
    ).hexdigest()[:24]


def unit_13_virtual_register_opening(
    parent_cycle_id,
    symbol,
    side,
    entry_stage,
    exchange_order_id,
    confirmed_quantity,
    confirmed_average_price
):
    D = unit_13_v4_D

    symbol, side, stage = (
        symbol.upper(),
        side.upper(),
        entry_stage.upper()
    )

    qty = D(confirmed_quantity)
    price = D(confirmed_average_price)

    if not exchange_order_id or qty <= 0 or price <= 0:
        raise ValueError('CONFIRMED_OPENING_DATA_REQUIRED')

    vid = unit_13_virtual_id(
        parent_cycle_id, symbol, side, stage
    )

    oid = str(exchange_order_id)
    env = unit_13_scope()

    with closing(unit_13_db()) as db, db:

        old = db.execute("""

            SELECT * FROM unit13_virtual_openings

            WHERE environment=?
            AND symbol=?
            AND order_key=?

        """, (env, symbol, oid)).fetchone()

        if old and old['virtual_id'] != vid:
            raise ValueError('OPENING_ORDER_ALREADY_ATTRIBUTED')

        if old is None or qty >= D(old['confirmed_quantity']):

            db.execute("""

                INSERT OR REPLACE INTO
                unit13_virtual_openings

                VALUES (?,?,?,?,?,?,?,?,?,?,?,0)

            """, (
                env,
                symbol,
                oid,
                parent_cycle_id,
                side,
                stage,
                vid,
                oid,
                unit_13_amount(qty),
                unit_13_amount(qty * price),
                'CONFIRMED_ORDER_FILL'
            ))

        if stage == 'E0':

            db.execute("""

                UPDATE unit13_virtual_openings
                SET superseded=1

                WHERE environment=?
                AND virtual_id=?
                AND source='EXCHANGE_SNAPSHOT'

            """, (env, vid))

    return vid


def unit_13_virtual_register_close(
    virtual_id,
    action,
    exchange_order_id,
    confirmed_quantity
):
    D = unit_13_v4_D
    qty = D(confirmed_quantity)

    if not exchange_order_id or qty <= 0:
        raise ValueError('CONFIRMED_CLOSING_DATA_REQUIRED')

    key = (
        unit_13_scope(),
        virtual_id,
        action.upper(),
        str(exchange_order_id)
    )

    with closing(unit_13_db()) as db, db:

        old = db.execute("""

            SELECT confirmed_quantity
            FROM unit13_virtual_adjustments
            WHERE environment=?
            AND virtual_id=?
            AND action=?
            AND exchange_order_id=?

        """, key).fetchone()

        if old:
            qty = max(qty, D(old['confirmed_quantity']))

        db.execute("""

            INSERT OR REPLACE INTO
            unit13_virtual_adjustments

            VALUES (?,?,?,?,?)

        """, key + (unit_13_amount(qty),))

    return unit_13_amount(qty)


def unit_13_virtual_register_recovery(
    virtual_id,
    exchange_order_id,
    confirmed_quantity
):
    return unit_13_virtual_register_close(
        virtual_id,
        'RECOVERY_OPEN',
        exchange_order_id,
        confirmed_quantity
    )


def unit_13_virtual_adjustments(virtual_id):
    D = unit_13_v4_D

    with closing(unit_13_db()) as db, db:

        rows = db.execute("""

            SELECT * FROM unit13_virtual_adjustments
            WHERE environment=?
            AND virtual_id=?

        """, (
            unit_13_scope(),
            virtual_id
        )).fetchall()

    totals = {}

    for row in rows:

        action = row['action']

        totals[action] = (
            totals.get(action, D(0))
            + D(row['confirmed_quantity'])
        )

    return totals


# ============================================================
# INDEPENDENT E0 AND B1-B5 VIRTUAL LOTS
# ============================================================

def unit_13_virtual_lots(parent_cycle_id, symbol, side):
    D = unit_13_v4_D

    with closing(unit_13_db()) as db, db:

        rows = db.execute("""

            SELECT * FROM unit13_virtual_openings

            WHERE environment=?
            AND parent_cycle_id=?
            AND symbol=?
            AND position_side=?
            AND superseded=0

            ORDER BY entry_stage,order_key

        """, (
            unit_13_scope(),
            parent_cycle_id,
            symbol,
            side
        )).fetchall()

    lots = {}

    for r in rows:

        vid = r['virtual_id']

        lot = lots.setdefault(
            vid,
            {
                'virtual_id': vid,
                'entry_stage': r['entry_stage'],
                'parent_cycle_id': parent_cycle_id,

                'ledger_cycle_id': (
                    parent_cycle_id
                    if r['entry_stage'] == 'E0'
                    else vid
                ),

                'opening_quantity': D(0),
                'opening_value': D(0),
                'opening_order_ids': [],
                'source': r['source']
            }
        )

        lot['opening_quantity'] += D(
            r['confirmed_quantity']
        )

        lot['opening_value'] += D(
            r['confirmed_value']
        )

        if r['exchange_order_id']:

            lot['opening_order_ids'].append(
                r['exchange_order_id']
            )

    for lot in lots.values():

        lot['entry_price'] = (
            lot['opening_value']
            / lot['opening_quantity']
        )

    return sorted(
        lots.values(),
        key=lambda lot: (
            lot['entry_stage'] != 'E0',
            lot['entry_stage']
        )
    )


# ============================================================
# ORDER HISTORY AND TRADE HISTORY RECONCILIATION
# ============================================================

def unit_13_merge_trade_history(history, trades):
    D = unit_13_v4_D
    records = {}

    for r in history:

        if not r.get('orderId'):
            continue

        oid = str(r['orderId'])
        old = records.get(oid, {})

        def priority(item):
            return (
                D(
                    item.get('executedQty')
                    or item.get('filledQty')
                    or 0
                ),
                int(
                    item.get('updateTime')
                    or item.get('time')
                    or 0
                )
            )

        if not old or priority(r) >= priority(old):
            records[oid] = dict(r)

    grouped = {}
    seen = set()

    for t in trades:

        oid = str(t.get('orderId') or '')
        tid = t.get('id')

        if not oid or tid is None or str(tid) in seen:
            continue

        seen.add(str(tid))

        qty = D(t.get('qty') or 0)
        price = D(t.get('price') or 0)

        if qty <= 0 or price <= 0:
            continue

        g = grouped.setdefault(
            oid,
            {
                'qty': D(0),
                'value': D(0),
                'trade': t,
                'first': int(t.get('time') or 0)
            }
        )

        g['qty'] += qty
        g['value'] += qty * price

        if int(t.get('time') or 0) < g['first']:
            g['first'] = int(t.get('time') or 0)

    for oid, g in grouped.items():

        t = g['trade']

        row = records.setdefault(
            oid,
            {
                'orderId': oid,
                'symbol': t.get('symbol'),
                'side': t.get('side'),
                'positionSide': t.get('positionSide')
            }
        )

        if g['qty'] >= D(
            row.get('executedQty')
            or row.get('filledQty')
            or 0
        ):

            row['executedQty'] = unit_13_amount(
                g['qty']
            )

            row['avgPrice'] = unit_13_amount(
                g['value'] / g['qty']
            )

        row['firstFillTime'] = g['first']

    return list(records.values()) + [
        r for r in history
        if not r.get('orderId')
    ]


# ============================================================
# EXISTING POSITION IDENTITY
# ============================================================

def unit_13_inherited_position_identity(
    context,
    position,
    history=None
):
    D = unit_13_v4_D

    symbol = position['symbol']
    side = unit_13_side(position)

    pid = (
        position.get('id')
        or position.get('positionId')
    )

    opened = (
        position.get('createdTime')
        or position.get('openTime')
    )

    direct_id = (
        position.get('separatedOpenOrderId')
        or position.get('openOrderId')
    )

    records = (
        history
        if history is not None
        else context.get('order_history', [])
    )

    candidates = []

    for r in records:

        if r.get('symbol') != symbol:
            continue

        if r.get('positionSide') != side:
            continue

        if r.get('side') != (
            'BUY' if side == 'LONG' else 'SELL'
        ):
            continue

        if D(
            r.get('executedQty')
            or r.get('filledQty')
            or 0
        ) <= 0:
            continue

        rid = r.get('positionId')

        matched_id = (
            direct_id
            and str(r.get('orderId')) == str(direct_id)
        )

        matched_position = (
            pid
            and rid
            and str(pid) == str(rid)
        )

        matched_time = bool(
            opened
            and str(
                r.get('firstFillTime')
                or r.get('time')
            ) == str(opened)
        )

        if matched_id or (
            not direct_id
            and (matched_position or matched_time)
        ):
            candidates.append(r)

    matched = None

    unique = {
        str(r.get('orderId')): r
        for r in candidates
        if r.get('orderId')
    }

    if len(unique) == 1:

        matched = next(iter(unique.values()))

    elif direct_id:

        matched = unique.get(str(direct_id))

    else:

        exact = [
            r for r in unique.values()
            if opened
            and str(
                r.get('firstFillTime')
                or r.get('time')
            ) == str(opened)
        ]

        if len(exact) == 1:
            matched = exact[0]

    oid = direct_id or (
        matched.get('orderId')
        if matched
        else None
    )

    return {
        'symbol': symbol,
        'direction': side,
        'position_id': str(pid) if pid is not None else None,
        'opened_at': opened,
        'order_id': str(oid) if oid else None,

        'client_order_id': (
            matched.get('clientOrderId')
            if matched
            else None
        ),

        'opening_order': matched,
        'cycle_id': unit_13_cycle_id(position)
    }


# ============================================================
# INDEPENDENT REMAINING POSITION QUANTITY
# ============================================================

def unit_13_adjusted_remaining(
    lot,
    reconciliation,
    adjustments
):
    D = unit_13_v4_D

    closed = sum(
        reconciliation['filled'].values(),
        D(0)
    )

    external = sum(
        (
            q for a, q in adjustments.items()
            if a != 'RECOVERY_OPEN'
        ),
        D(0)
    )

    return max(
        D(0),
        lot['opening_quantity']
        - closed
        - external
        + adjustments.get('RECOVERY_OPEN', D(0))
    )


def unit_13_position_entry(position):

    value = (
        position.get('entryPrice')
        or position.get('averageEntryPrice')
        or position.get('avgEntryPrice')
    )

    return (
        unit_13_v4_D(value)
        if value
        else unit_13_v4_D(position['openValue'])
        / unit_13_size(position)
    )


# ============================================================
# REGISTER AND INHERIT EXISTING POSITIONS
# ============================================================

def unit_13_register_inherited(position, identity, history):
    D = unit_13_v4_D

    symbol = position['symbol']
    side = unit_13_side(position)
    parent = identity['cycle_id']

    lots = unit_13_virtual_lots(
        parent, symbol, side
    )

    e0 = next(
        (
            lot for lot in lots
            if lot['entry_stage'] == 'E0'
        ),
        None
    )

    order = identity['opening_order'] or {}

    qty = D(order.get('executedQty') or 0)
    price = D(order.get('avgPrice') or 0)

    if (
        (not e0 or e0['source'] == 'EXCHANGE_SNAPSHOT')
        and identity['order_id']
        and qty > 0
        and price > 0
    ):

        unit_13_virtual_register_opening(
            parent,
            symbol,
            side,
            'E0',
            identity['order_id'],
            qty,
            price
        )

        return

    if e0:

        if (
            identity['order_id']
            and e0['source'] == 'EXCHANGE_SNAPSHOT'
        ):

            with closing(unit_13_db()) as db, db:

                db.execute("""

                    UPDATE unit13_virtual_openings

                    SET exchange_order_id=?

                    WHERE environment=?
                    AND virtual_id=?
                    AND source='EXCHANGE_SNAPSHOT'

                """, (
                    identity['order_id'],
                    unit_13_scope(),
                    e0['virtual_id']
                ))

        return

    backup_remaining = D(0)

    for lot in lots:

        rec = unit_13_reconcile_cycle(
            symbol,
            side,
            lot['ledger_cycle_id'],
            history
        )

        backup_remaining += unit_13_adjusted_remaining(
            lot,
            rec,
            unit_13_virtual_adjustments(
                lot['virtual_id']
            )
        )

    legacy = unit_13_reconcile_cycle(
        symbol, side, parent, history
    )

    qty = max(
        D(0),
        unit_13_size(position) - backup_remaining
    ) + sum(
        legacy['filled'].values(),
        D(0)
    )

    if qty <= 0:
        return

    vid = unit_13_virtual_id(
        parent, symbol, side, 'E0'
    )

    price = unit_13_position_entry(position)

    with closing(unit_13_db()) as db, db:

        db.execute("""

            INSERT OR IGNORE INTO
            unit13_virtual_openings

            VALUES (?,?,?,?,?,?,?,?,?,?,?,0)

        """, (
            unit_13_scope(),
            symbol,
            'INHERITED:' + parent,
            parent,
            side,
            'E0',
            vid,
            identity['order_id'],
            unit_13_amount(qty),
            unit_13_amount(qty * price),
            'EXCHANGE_SNAPSHOT'
        ))


# ============================================================
# CONFIRMED TRANSACTION HANDOVER
# ============================================================

def unit_13_confirmed_transactions(
    symbol,
    side=None,
    cycle_id=None,
    since_ms=None,
    until_ms=None
):

    sql = """

        SELECT * FROM unit13_tp_orders
        WHERE environment=?
        AND symbol=?

    """

    args = [
        unit_13_scope(),
        symbol.upper()
    ]

    if side is not None:

        sql += ' AND position_side=?'
        args.append(side.upper())

    if cycle_id is not None:

        if str(cycle_id).startswith('VP-E0-'):

            with closing(unit_13_db()) as db:

                e0 = db.execute("""

                    SELECT parent_cycle_id
                    FROM unit13_virtual_openings

                    WHERE environment=?
                    AND virtual_id=?

                    LIMIT 1

                """, (
                    unit_13_scope(),
                    cycle_id
                )).fetchone()

            sql += ' AND cycle_id=?'

            args.append(
                e0['parent_cycle_id']
                if e0
                else cycle_id
            )

        else:

            sql += ' AND cycle_id=?'
            args.append(cycle_id)

    if since_ms is not None:

        sql += ' AND updated_at>=?'
        args.append(int(since_ms))

    if until_ms is not None:

        sql += ' AND updated_at<=?'
        args.append(int(until_ms))

    with closing(unit_13_db()) as db, db:

        rows = db.execute(
            sql + ' ORDER BY created_at,client_id',
            args
        ).fetchall()

    result = []
    seen = set()

    for r in rows:

        oid = (
            r['exchange_order_id']
            or r['client_id']
        )

        qty = unit_13_v4_D(
            r['filled_quantity']
        )

        if qty <= 0 or oid in seen:
            continue

        seen.add(oid)

        result.append(
            {
                'source_unit': 13,
                'symbol': r['symbol'],
                'position_side': r['position_side'],
                'cycle_id': r['cycle_id'],
                'action': r['stage'],
                'stage': r['stage'],
                'client_id': r['client_id'],
                'order_id': r['exchange_order_id'],
                'requested_quantity': r['quantity'],
                'confirmed_quantity': unit_13_amount(qty),
                'filled_quantity': unit_13_amount(qty),
                'status': r['status'],
                'created_at': r['created_at'],
                'updated_at': r['updated_at']
            }
        )

    return result


def unit_13_parent_confirmed_transactions(
    symbol,
    side,
    parent_cycle_id
):

    cycles = [parent_cycle_id] + [
        lot['ledger_cycle_id']
        for lot in unit_13_virtual_lots(
            parent_cycle_id, symbol, side
        )
        if lot['ledger_cycle_id'] != parent_cycle_id
    ]

    return [
        row
        for cycle in cycles
        for row in unit_13_confirmed_transactions(
            symbol, side, cycle
        )
    ]


def unit_13_confirmed_close_quantity(
    symbol,
    side,
    cycle_id=None,
    since_ms=None,
    until_ms=None
):

    transactions = unit_13_confirmed_transactions(
        symbol,
        side,
        cycle_id,
        since_ms,
        until_ms
    )

    total = sum(
        (
            unit_13_v4_D(r['confirmed_quantity'])
            for r in transactions
        ),
        Decimal(0)
    )

    return {
        'symbol': symbol,
        'position_side': side,
        'cycle_id': cycle_id,
        'confirmed_close_quantity': unit_13_amount(total),
        'transaction_count': len(transactions),
        'transactions': transactions
    }


def unit_13_transaction_handover(
    symbol,
    side,
    cycle_id
):

    rec = unit_13_reconcile_cycle(
        symbol, side, cycle_id
    )

    transactions = unit_13_confirmed_transactions(
        symbol, side, cycle_id
    )

    totals = {
        s: Decimal(0)
        for s in ('TP1', 'TP2')
    }

    for row in transactions:

        if row['action'] in totals:

            totals[row['action']] += unit_13_v4_D(
                row['confirmed_quantity']
            )

    return {
        'symbol': symbol,
        'position_side': side,
        'cycle_id': cycle_id,

        'tp1_confirmed_quantity': unit_13_amount(
            totals['TP1']
        ),

        'tp2_confirmed_quantity': unit_13_amount(
            totals['TP2']
        ),

        'total_tp_confirmed_quantity': unit_13_amount(
            sum(totals.values())
        ),

        'tp1_pending': rec['pending']['TP1'],
        'tp2_pending': rec['pending']['TP2'],
        'transactions': transactions,
        'history_error': rec['history_error']
    }


# ============================================================
# PERSISTENT TP STAGE ACTIVATION
# ============================================================

def unit_13_activate_stage(
    symbol,
    side,
    cycle_id,
    stage,
    reached
):

    key = (
        symbol,
        side,
        cycle_id if unit_13_scope() == 'DEMO'
        else 'LIVE:' + cycle_id,
        stage
    )

    with closing(unit_13_db()) as db, db:

        if reached:

            db.execute("""

                INSERT OR IGNORE INTO
                unit13_tp_activation

                VALUES (?,?,?,?)

            """, key)

        active = db.execute("""

            SELECT 1
            FROM unit13_tp_activation

            WHERE symbol=?
            AND side=?
            AND cycle_id=?
            AND stage=?

        """, key).fetchone()

    return active is not None


def unit_13_remaining_quantity(
    planned,
    confirmed,
    active_size,
    step
):
    D = unit_13_v4_D

    return unit_13_floor(
        min(
            max(D(0), D(planned) - D(confirmed)),
            max(D(0), D(active_size))
        ),
        step
    )


def unit_13_stage_executable_quantity(
    planned,
    confirmed,
    unresolved,
    active_size,
    step
):

    return unit_13_remaining_quantity(
        planned,

        unit_13_v4_D(confirmed)
        + unit_13_v4_D(unresolved),

        active_size,
        step
    )


def unit_13_stage_completed(planned, confirmed):
    D = unit_13_v4_D

    return (
        D(planned) > 0
        and D(confirmed) >= D(planned)
    )


# ============================================================
# POSITION DETAILS AND DYNAMIC TP TARGETS
# ============================================================

def unit_13_position_details(config, position, lot=None):
    D = unit_13_v4_D

    strategy = config['strategy']
    precision = config['market_precision']

    def s(key, default):
        return D(strategy.get(key, default))

    size = unit_13_size(position)

    leverage = D(position['leverage'])

    entry = (
        lot['entry_price']
        if lot
        else unit_13_position_entry(position)
    )

    total = (
        lot['opening_quantity']
        if lot
        else size
    )

    step, minimum, price_step = (
        D(precision[k])
        for k in (
            'quantity_step',
            'minimum_quantity',
            'price_step'
        )
    )

    pct1 = s('tp1_allocation_percent', 10)
    pct2 = s('tp2_allocation_percent', 20)

    floor1 = s('tp1_net_roi_floor_percent', 20)
    floor2 = s('tp2_net_roi_floor_percent', 40)

    fee = s(
        'estimated_taker_fee_percent',
        strategy.get(
            'futures_taker_fee_percent',
            '0.08'
        )
    )

    q1, q2, q3 = unit_13_v4_allocation(
        total,
        step,
        pct1,
        pct2,
        minimum
    )

    side = unit_13_side(position)

    t1, t2 = unit_13_v4_targets(
        entry,
        leverage,
        side,
        price_step,
        floor1,
        floor2,
        fee
    )

    return {
        'symbol': position['symbol'],
        'side': side,

        'cycle_id': (
            lot['ledger_cycle_id']
            if lot
            else unit_13_cycle_id(position)
        ),

        'size': size,
        'entry': entry,
        'leverage': leverage,
        'cumulative_open': total,

        'cumulative_close': D(
            position.get('cumCloseSize') or 0
        ),

        'step': step,
        'minimum': minimum,
        'price_step': price_step,

        'pct1': pct1,
        'pct2': pct2,
        'pct3': 100 - pct1 - pct2,

        'tp1_floor': floor1,
        'tp2_floor': floor2,

        'fee': fee,

        'q1': q1,
        'q2': q2,
        'q3': q3,

        't1': t1,
        't2': t2,

        'trail_ref': s(
            'tp3_trailing_reference_percent',
            '0.20'
        ),

        'trail_min': s(
            'tp3_trailing_min_percent',
            '0.10'
        ),

        'trail_max': s(
            'tp3_trailing_max_percent',
            '0.40'
        )
    }


# ============================================================
# POSITION PROFIT AND ROI
# ============================================================

def unit_13_position_profit(
    side,
    size,
    entry,
    mark,
    leverage,
    multiplier='1'
):
    D = unit_13_v4_D

    size, entry, mark, leverage, multiplier = map(
        D,
        (size, entry, mark, leverage, multiplier)
    )

    pnl = (
        (mark - entry)
        * size
        * multiplier
        * (1 if side == 'LONG' else -1)
    )

    margin = (
        entry
        * size
        * multiplier
        / leverage
    )

    return (
        pnl,
        pnl / margin * 100
        if margin > 0
        else D(0)
    )


# ============================================================
# INDEPENDENT TP1 AND TP2 STAGE EXECUTION
# ============================================================

def unit_13_tp_trailing_state(
    symbol, side, cycle, stage, state=None, scope=None
):
    key = (
        scope or unit_13_scope(),
        symbol, side, cycle, stage
    )

    with closing(unit_13_db()) as db, db:

        db.execute("""
            CREATE TABLE IF NOT EXISTS unit13_tp_trailing_v1 (
                environment TEXT NOT NULL,
                symbol TEXT NOT NULL,
                side TEXT NOT NULL,
                cycle_id TEXT NOT NULL,
                stage TEXT NOT NULL,
                state_json TEXT NOT NULL,
                PRIMARY KEY(
                    environment,symbol,side,cycle_id,stage
                )
            )
        """)

        if state is not None:
            db.execute("""
                INSERT INTO unit13_tp_trailing_v1
                VALUES (?,?,?,?,?,?)
                ON CONFLICT(
                    environment,symbol,side,cycle_id,stage
                )
                DO UPDATE SET state_json=excluded.state_json
            """, key + (json.dumps(state),))

        row = db.execute("""
            SELECT state_json FROM unit13_tp_trailing_v1
            WHERE environment=? AND symbol=? AND side=?
            AND cycle_id=? AND stage=?
        """, key).fetchone()

    return json.loads(row['state_json']) if row else {}


def unit_13_tp_trailing_net_roi(
    entry, mark, leverage, fee, side
):
    D = unit_13_v4_D

    sign = D(1) if side == 'LONG' else D(-1)

    return (
        sign * (D(mark) - D(entry)) / D(entry) * 100
        - 2 * D(fee)
    ) * D(leverage)


def unit_13_tp_trailing_update(
    details, stage, mark, committed=False
):
    D = unit_13_v4_D

    symbol = details['symbol']
    side = details['side']
    cycle = details['cycle_id']

    entry = D(details['entry'])
    leverage = D(details['leverage'])
    fee = D(details['fee'])
    tick = D(details['price_step'])

    floor = D(
        details['tp1_floor']
        if stage == 'TP1'
        else details['tp2_floor']
    )

    target = (
        details['t1']
        if stage == 'TP1'
        else details['t2']
    )

    current = unit_13_tp_trailing_net_roi(
        entry, mark, leverage, fee, side
    )

    previous = unit_13_tp_trailing_state(
        symbol, side, cycle, stage
    )

    basis = [
        str(v.normalize())
        for v in (entry, leverage, fee)
    ]

    state = dict(previous)

    if not state.get('triggered') and not committed:

        if state.get('basis') != basis:
            state = {}

        try:
            atr = D(
                FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT['atr14']
            )

            if atr <= 0:
                raise ValueError('ATR_UNAVAILABLE')

            source = 'DYNAMIC_ATR'

        except (
            KeyError, NameError, ValueError,
            ArithmeticError, TypeError
        ):
            atr = entry * D(details['trail_ref']) / 100
            source = 'EXISTING_TRAILING_REFERENCE'

        factor = (
            D('0.75')
            if stage == 'TP1'
            else D('1')
        )

        distance = (
            max(tick, atr * factor)
            / entry * leverage * 100
        )

        was_armed = bool(state.get('armed'))

        if was_armed and D(state['best_roi']) < floor:
            state = {}
            was_armed = False

        if was_armed or unit_13_target_reached(
            side, mark, target
        ):

            best = max(
                current,
                D(state.get('best_roi', current))
            )

            stop = max(
                floor,
                best - distance,
                D(state.get('stop_roi', floor))
            )

            triggered = (
                was_armed
                and current <= stop
                and current < best
            )

            state.update(
                armed=True,
                best_roi=str(best),
                stop_roi=str(stop),
                triggered=triggered
            )

            if triggered:
                state['trigger_roi'] = str(current)

        else:
            state.update(
                armed=False,
                triggered=False
            )

        state.update(
            activation_floor=str(floor),
            trail_distance_roi=str(distance),
            atr_source=source,
            basis=basis
        )

    elif not state.get('triggered'):

        state.update(
            triggered=True,
            legacy_commit=True,
            activation_floor=str(floor),
            basis=basis
        )

    state['current_net_roi'] = str(current)

    unit_13_tp_trailing_state(
        symbol, side, cycle, stage, state
    )

    print(
        'UNIT 13',
        symbol,
        side,
        cycle,
        stage,
        'NET ROI TRAILING =',
        state,
        flush=True
    )

    return state


def unit_13_tp_trailing_notification(
    record, scope=None
):
    try:
        state = unit_13_tp_trailing_state(
            record['symbol'],
            record['position_side'],
            record['cycle_id'],
            record['stage'],
            scope=scope
        )

        if not state.get('armed') or 'stop_roi' not in state:
            return ''

        return (
            '\nActivation net ROI: '
            + state['activation_floor'] + '%'
            + '\nHighest observed net ROI: '
            + state['best_roi'] + '%'
            + '\nTrailing floor: '
            + state['stop_roi'] + '%'
            + '\nROI at trigger: '
            + state.get('trigger_roi', 'unverified')
            + '% (estimated, excludes funding)'
        )

    except Exception:
        return ''
def unit_13_execute_stage(
    details,
    stage,
    mark,
    reconciliation
):
    D = unit_13_v4_D

    symbol = details['symbol']
    side = details['side']
    cycle = details['cycle_id']

    planned, target = (
        (details['q1'], details['t1'])
        if stage == 'TP1'
        else (details['q2'], details['t2'])
    )

    confirmed = reconciliation['filled'][stage]

    pending = reconciliation[
        'unresolved_quantity'
    ][stage]

    reached = unit_13_target_reached(
        side, mark, target
    )

    done = unit_13_stage_completed(
        planned, confirmed
    )

    outcome = {
        'stage': stage,
        'symbol': symbol,
        'position_side': side,
        'cycle_id': cycle,

        'target_price': unit_13_amount(target),
        'target_reached': reached,

        'planned_quantity': unit_13_amount(planned),

        'confirmed_quantity': unit_13_amount(
            confirmed
        ),

        'unresolved_quantity': unit_13_amount(
            pending
        ),

        'completed': done,
        'attempted': False,
        'exchange_write': False,
        'execution': None,
        'status': 'MONITORING'
    }

    if planned <= 0 or done:

        outcome['status'] = (
            'STAGE_COMPLETED'
            if done
            else 'STAGE_NOT_ALLOCATED'
        )

        return outcome

    old_activation = unit_13_activate_stage(
        symbol, side, cycle, stage, False
    )

    prior_order = any(
        row.get('stage') == stage
        for row in reconciliation.get('orders', [])
    )

    committed = (
        confirmed > 0
        or pending > 0
        or (old_activation and prior_order)
    )

    trailing = unit_13_tp_trailing_update(
        details, stage, mark, committed
    )

    outcome['trailing'] = trailing

    activated = bool(trailing.get('triggered'))

    outcome['execution_activated'] = activated

    if not activated:

        outcome['status'] = (
            'TP_TRAILING_MONITORING'
            if trailing.get('armed')
            else 'TARGET_NOT_REACHED'
        )

        return outcome

    unit_13_activate_stage(
        symbol, side, cycle, stage, True
    )

    if (
        stage == 'TP2'
        and not committed
        and details['q1'] > 0
        and not unit_13_stage_completed(
            details['q1'],
            reconciliation['filled']['TP1']
        )
    ):

        outcome['status'] = 'WAITING_TP1_CONFIRMATION'

        return outcome
    shared = details.get('scan_capacity')

    capacity = (
        shared['remaining']
        if shared is not None
        else unit_13_active_size(side, cycle)
    )

    lot_capacity = details.get(
        'lot_capacity',
        capacity
    )

    qty = unit_13_stage_executable_quantity(
        planned,
        confirmed,
        pending,
        min(capacity, lot_capacity),
        details['step']
    )

    outcome['executable_quantity'] = unit_13_amount(
        qty
    )

    if qty < details['minimum'] or qty <= 0:

        outcome['status'] = (
            'ORDER_QUANTITY_PENDING'
            if pending > 0
            else 'NO_EXECUTABLE_QUANTITY'
        )

        return outcome

    execution = unit_13_execute_tp(
        symbol,
        side,
        cycle,
        stage,
        qty
    )

    filled = D(execution['filled_quantity'])

    used = (
        filled
        if unit_13_terminal_status(
            execution['status']
        )
        else max(filled, qty)
    )

    if shared is not None:

        shared['remaining'] = max(
            D(0),
            shared['remaining'] - used
        )

    details['lot_capacity'] = max(
        D(0),
        lot_capacity - used
    )

    confirmed += filled

    outcome.update(
        confirmed_quantity=unit_13_amount(confirmed),

        completed=unit_13_stage_completed(
            planned,
            confirmed
        ),

        attempted=True,
        exchange_write=execution['exchange_write'],
        status=execution['status'],
        execution=execution
    )

    return outcome


# ============================================================
# END COMPLETE UNIT 13 PART 2 OF 3
# PART 3 FOLLOWS
# ZERO INDENTATION
# ============================================================

# ============================================================
# COMPLETE UNIT 13 V9 - PART 3 OF 3
# INDEPENDENT POSITION MANAGEMENT AND EXECUTION
# ============================================================

def unit_13_v4_base_result(
    unit_12_result,
    status,
    reason
):

    upstream = unit_12_result or {}

    result = dict(upstream)

    result.update({

        'unit': 13,
        'version': UNIT13_V9_VERSION,

        'status': status,
        'reason': reason,
        'skip_reason': reason,

        'read_only': False,

        'unit_12_status': upstream.get('status'),
        'unit_12_order_id': upstream.get('order_id'),

        'active_position_exists': False,
        'position_exists': False,
        'active_position_count': 0,

        'position_results': [],
        'virtual_position_results': [],
        'tp3_positions': [],

        'tp_management_required': False,
        'tp_execution_attempted': False,
        'tp_execution_completed': False,
        'tp_execution_results': [],

        'tp1_completed': False,
        'tp2_completed': False,
        'tp3_armed': False,

        'tp1_pending': False,
        'tp2_pending': False,

        'tp_history_unresolved': False,
        'tp_legacy_closures_unattributed': False,

        'tp1_verified_filled_quantity': '0',
        'tp2_verified_filled_quantity': '0',

        'tp_action': 'NONE',

        'demo_order_executed': False,
        'sl_execution_attempted': False,
        'backup_execution_attempted': False,
        'real_submission_attempted': False,

        'exchange_write': False,

        'position_management_independent_of_bot_mode': True

    })

    return result


# ============================================================
# INDEPENDENT LONG AND SHORT POSITION MANAGEMENT
# ============================================================

def unit_13_manage_position(
    config,
    unit_12_result,
    position,
    mark,
    history=None,
    close_addressable=True
):

    D = unit_13_v4_D

    history = (
        history
        if history is not None
        else unit_13_v4_history(position['symbol'])
    )

    symbol = position['symbol']

    side = unit_13_side(position)

    identity = unit_13_inherited_position_identity(
        unit_12_result,
        position,
        history
    )

    parent = identity['cycle_id']

    actual_size = unit_13_size(position)

    actual_entry = unit_13_position_entry(
        position
    )

    leverage = D(position['leverage'])

    unit_13_register_inherited(
        position,
        identity,
        history
    )

    lots = unit_13_virtual_lots(
        parent,
        symbol,
        side
    )

    e0 = next(
        (
            lot for lot in lots
            if lot['entry_stage'] == 'E0'
        ),
        {}
    )

    saved = e0.get(
        'opening_order_ids',
        []
    )

    if not identity['order_id'] and len(saved) == 1:

        identity['order_id'] = saved[0]

    contexts = []

    pending_total = D(0)

    for lot in lots:

        rec = unit_13_reconcile_cycle(
            symbol,
            side,
            lot['ledger_cycle_id'],
            history
        )

        adjustments = unit_13_virtual_adjustments(
            lot['virtual_id']
        )

        remaining = unit_13_adjusted_remaining(
            lot,
            rec,
            adjustments
        )

        pending = sum(
            rec['unresolved_quantity'].values(),
            D(0)
        )

        pending_total += pending

        contexts.append(
            (
                lot,
                rec,
                adjustments,
                remaining,
                pending
            )
        )

    capacity = {

        'remaining': (
            max(
                D(0),
                actual_size - pending_total
            )
            if close_addressable
            else D(0)
        )

    }

    virtual_results = []

    executions = []

    stages = []


    # ========================================================
    # INDEPENDENT E0 AND BACKUP TP MANAGEMENT
    # ========================================================

    for lot, rec, adjustments, remaining, pending in contexts:

        d = unit_13_position_details(
            config,
            position,
            lot
        )

        d.update(

            scan_capacity=capacity,

            lot_capacity=max(
                D(0),
                remaining - pending
            )

        )

        outcomes = []

        for stage in ('TP1', 'TP2'):

            try:

                outcome = unit_13_execute_stage(
                    d,
                    stage,
                    mark,
                    rec
                )

                if outcome.get('execution'):

                    outcome['execution'].update(

                        virtual_id=lot['virtual_id'],

                        entry_stage=lot['entry_stage'],

                        parent_cycle_id=parent

                    )

                    executions.append(
                        outcome['execution']
                    )

                    rec = unit_13_reconcile_cycle(

                        symbol,

                        side,

                        lot['ledger_cycle_id'],

                        []

                    )

            except Exception as exc:

                outcome = {

                    'stage': stage,

                    'status': 'EXECUTION_ERROR',

                    'error': str(exc),

                    'attempted': False

                }

            outcome['virtual_id'] = lot['virtual_id']

            outcome['entry_stage'] = lot['entry_stage']

            outcomes.append(outcome)

        stages.extend(outcomes)

        remaining = unit_13_adjusted_remaining(
            lot,
            rec,
            adjustments
        )

        f1 = rec['filled']['TP1']

        f2 = rec['filled']['TP2']

        done1 = unit_13_stage_completed(
            d['q1'],
            f1
        )

        done2 = unit_13_stage_completed(
            d['q2'],
            f2
        )


        # ====================================================
        # INDEPENDENT TP3 HANDOVER
        # ====================================================

        tp3_remaining = max(

            D(0),

            min(

                remaining,

                d['q3']

                - rec['filled']['TP3']

                - adjustments.get(
                    'TP3',
                    D(0)
                )

            )

        )

        armed = bool(

            close_addressable

            and (done1 or d['q1'] == 0)

            and (done2 or d['q2'] == 0)

            and tp3_remaining >= d['minimum']

            and tp3_remaining > 0

        )

        v = {

            'symbol': symbol,

            'position_side': side,

            'cycle_id': lot['ledger_cycle_id'],

            'parent_cycle_id': parent,

            'virtual_id': lot['virtual_id'],

            'entry_stage': lot['entry_stage'],

            'opening_order_ids': lot['opening_order_ids'],

            'opening_order_id': (

                lot['opening_order_ids'][0]

                if len(lot['opening_order_ids']) == 1

                else None

            ),

            'opening_source': lot['source'],

            'opening_quantity': float(
                lot['opening_quantity']
            ),

            'close_addressable': close_addressable,

            'position_size': float(remaining),

            'remaining_quantity': float(remaining),

            'average_entry_price': float(d['entry']),

            'position_entry_price': float(d['entry']),

            'position_leverage': float(leverage),

            'mark_price': float(mark),

            'position_mark_price': float(mark),

            'tp_target_allocation': [

                float(d[k])

                for k in (
                    'pct1',
                    'pct2',
                    'pct3'
                )

            ],

            'tp1_quantity': float(d['q1']),

            'tp2_quantity': float(d['q2']),

            'tp3_planned_quantity': float(d['q3']),

            'tp3_quantity': (

                float(tp3_remaining)

                if armed

                else 0.0

            ),

            'tp1_target_price': float(d['t1']),

            'tp2_target_price': float(d['t2']),

            'tp1_net_roi_floor_percent': float(
                d['tp1_floor']
            ),

            'tp2_net_roi_floor_percent': float(
                d['tp2_floor']
            ),

            'tp1_verified_filled_quantity': unit_13_amount(
                f1
            ),

            'tp2_verified_filled_quantity': unit_13_amount(
                f2
            ),

            'tp1_completed': done1,

            'tp2_completed': done2,

            'tp3_armed': armed,

            'tp1_target_reached': unit_13_target_reached(
                side,
                mark,
                d['t1']
            ),

            'tp2_target_reached': unit_13_target_reached(
                side,
                mark,
                d['t2']
            ),

            'tp1_pending': rec['pending']['TP1'],

            'tp2_pending': rec['pending']['TP2'],

            'tp_history_error': rec['history_error'],

            'tp1_unresolved_quantity': unit_13_amount(

                rec['unresolved_quantity']['TP1']

            ),

            'tp2_unresolved_quantity': unit_13_amount(

                rec['unresolved_quantity']['TP2']

            ),

            'tp3_trailing_percent': float(
                d['trail_ref']
            ),

            'tp3_trailing_reference_percent': float(
                d['trail_ref']
            ),

            'tp3_trailing_min_percent': float(
                d['trail_min']
            ),

            'tp3_trailing_max_percent': float(
                d['trail_max']
            ),

            'tp3_trailing_dynamic': True,

            'tp_stage_results': outcomes

        }

        virtual_results.append(v)

        for key in (

            'virtual_id',

            'entry_stage',

            'opening_order_id',

            'opening_quantity',

            'position_entry_price',

            'position_size',

            'tp1_quantity',

            'tp2_quantity',

            'tp3_quantity',

            'tp1_verified_filled_quantity',

            'tp2_verified_filled_quantity',

            'tp3_armed'

        ):

            log(

                'UNIT 13 '

                + side

                + ' '

                + lot['entry_stage']

                + ' '

                + key.upper()

                + ' = '

                + str(v[key])

            )


    # ========================================================
    # REFRESH ACTUAL EXCHANGE POSITION AFTER EXECUTION
    # ========================================================

    if executions:

        try:

            current = unit_13_current_position(
                side,
                symbol,
                parent
            )

            actual_size = (

                unit_13_size(current)

                if current is not None

                else D(0)

            )

            if current is not None:

                actual_entry = unit_13_position_entry(
                    current
                )

                leverage = D(
                    current['leverage']
                )

        except Exception as exc:

            log(

                'UNIT 13 POSITION REFRESH ERROR = '

                + str(exc)

            )

    for v in virtual_results:

        v['exchange_position_size'] = float(
            actual_size
        )

        if actual_size <= 0:

            v['tp3_armed'] = False

            v['tp3_quantity'] = 0.0

        else:

            v['tp3_quantity'] = min(

                v['tp3_quantity'],

                float(actual_size)

            )


    # ========================================================
    # COMPLETE POSITION AND VIRTUAL LOT HANDOVER
    # ========================================================

    primary = next(

        (

            v for v in virtual_results

            if v['entry_stage'] == 'E0'

        ),

        {}

    )

    armed_lots = [

        v for v in virtual_results

        if v['tp3_armed']

    ]

    transactions = unit_13_parent_confirmed_transactions(

        symbol,

        side,

        parent

    )

    total_close = sum(

        (

            D(r['confirmed_quantity'])

            for r in transactions

        ),

        D(0)

    )

    virtual_remaining = sum(

        (

            D(v['remaining_quantity'])

            for v in virtual_results

        ),

        D(0)

    )

    pnl, roi = unit_13_position_profit(

        side,

        actual_size,

        actual_entry,

        mark,

        leverage,

        config['market_precision'].get(
            'contract_multiplier',
            1
        )

    )

    status = 'MONITORING'

    reason = 'DYNAMIC_TP_TARGET_NOT_REACHED'

    if any(
        stage.get('trailing', {}).get('armed')
        for stage in stages
    ):
        reason = 'DYNAMIC_TP1_TP2_TRAILING_MONITORING'
    if executions:

        status = (

            executions[-1]['stage']

            + '_'

            + executions[-1]['status']

        )

        reason = 'EXCHANGE_EXECUTION_RESPONSE'

    if armed_lots:

        status = 'TP3_ARMED'

        reason = 'DYNAMIC_TP3_RUNTIME_REQUIRED'

    if not close_addressable:

        status = 'MONITORING'

        reason = 'SEPARATED_POSITION_CLOSE_ADDRESS_UNAVAILABLE'

    if actual_size <= 0:

        status = 'POSITION_CLOSED'

        reason = 'NO_REMAINING_CYCLE_POSITION'

    result = unit_13_v4_base_result(

        unit_12_result,

        status,

        reason

    )

    result.update(primary)

    any_write = any(

        e['exchange_write']

        for e in executions

    )

    any_fill = any(

        D(e['filled_quantity']) > 0

        for e in executions

    )

    result.update({

        'status': status,

        'reason': reason,

        'skip_reason': reason,

        'symbol': symbol,

        'cycle_id': parent,

        'position_id': identity['position_id'],

        'order_id': identity['order_id'],

        'close_addressable': close_addressable,

        'entry_order_id': identity['order_id'],

        'entry_client_order_id': identity['client_order_id'],

        'position_opened_at': identity['opened_at'],

        'position_side': side,

        'position_size': float(actual_size),

        'active_position_exists': actual_size > 0,

        'position_exists': actual_size > 0,

        'tp_management_required': actual_size > 0,

        'exchange_position_entry_price': float(
            actual_entry
        ),

        'average_entry_price': float(
            actual_entry
        ),

        'position_entry_price': float(
            actual_entry
        ),

        'mark_price': float(mark),

        'position_mark_price': float(mark),

        'position_leverage': float(leverage),

        'position_unrealized_pnl': float(pnl),

        'position_roi_percent': float(roi),

        'position_cumulative_open_quantity': float(

            D(

                position.get('cumOpenSize')

                or unit_13_size(position)

            )

        ),

        'position_cumulative_close_quantity': float(

            D(

                position.get('cumCloseSize')

                or 0

            )

        ),

        'virtual_position_results': virtual_results,

        'tp3_positions': armed_lots,

        'virtual_remaining_quantity': float(
            virtual_remaining
        ),

        'unattributed_position_quantity': float(

            actual_size - virtual_remaining

        ),

        'tp_legacy_closures_unattributed': (

            actual_size != virtual_remaining

        ),

        'tp_history_unresolved': any(

            v['tp1_pending']

            or v['tp2_pending']

            for v in virtual_results

        ),

        'tp_action': '+'.join(

            e['stage']

            for e in executions

        ) or 'NONE',

        'tp_execution_attempted': bool(executions),

        'tp_execution_completed': any(

            e['completed']

            for e in executions

        ),

        'tp_execution_results': executions,

        'tp_stage_results': stages,

        'tp_confirmed_transactions': transactions,

        'tp_total_confirmed_close_quantity': unit_13_amount(

            total_close

        ),

        'demo_order_executed': (

            unit_13_scope() == 'DEMO'

            and any_fill

        ),

        'real_submission_attempted': (

            unit_13_scope() == 'LIVE'

            and bool(executions)

        ),

        'exchange_write': any_write

    })

    if executions:

        latest = executions[-1]

        result.update(

            tp_order_id=latest['order_id'],

            tp_client_order_id=latest['client_id'],

            tp_close_quantity=latest['requested_quantity'],

            tp_execution_status=latest['status'],

            tp_execution_filled_quantity=latest['filled_quantity']

        )

    for key in (

        'position_id',

        'entry_order_id',

        'position_size',

        'position_entry_price',

        'mark_price',

        'position_leverage',

        'unattributed_position_quantity',

        'tp_action',

        'status',

        'reason'

    ):

        log(

            'UNIT 13 '

            + side

            + ' '

            + key.upper()

            + ' = '

            + str(result.get(key))

        )

    return result


# ============================================================
# MAIN UNIT 13 EXECUTION
# INDEPENDENT MANAGEMENT OF EXISTING POSITIONS
# ============================================================

def fresh_reconstruction_unit_13(
    config,
    unit_12_result
):

    globals()['_UNIT13_ACTIVE_CONFIG'] = config

    unit_13_initialize_database()

    try:

        positions = unit_13_v4_positions()

    except Exception as exc:

        result = unit_13_v4_base_result(

            unit_12_result,

            'POSITION_REQUEST_ERROR',

            str(exc)

        )

        result['execution_error'] = str(exc)

        return result

    if not positions:

        return unit_13_v4_base_result(

            unit_12_result,

            'IDLE_NO_POSITION',

            'NO_ACTIVE_POSITION'

        )

    _, symbol = unit_13_14_active_symbols()

    try:

        history = unit_13_v4_history(symbol)

    except Exception as exc:

        history = []

        log(

            'UNIT 13 HISTORY ERROR = '

            + str(exc)

        )

    try:

        history = unit_13_merge_trade_history(

            history,

            unit_13_v4_trades(symbol)

        )

    except Exception as exc:

        log(

            'UNIT 13 TRADE HISTORY ERROR = '

            + str(exc)

        )

    try:

        mark = unit_13_v4_mark_price()

    except Exception:

        mark = None

    results = []

    for p in positions:

        try:

            same_side = sum(

                1

                for row in positions

                if row['symbol'] == p['symbol']

                and unit_13_side(row) == unit_13_side(p)

            )

            price = (

                mark

                if mark is not None

                else unit_13_v4_D(p['markPrice'])

            )

            row = unit_13_manage_position(

                config,

                unit_12_result,

                p,

                price,

                history,

                close_addressable=same_side == 1

            )

        except Exception as exc:

            row = unit_13_v4_base_result(

                unit_12_result,

                'ERROR',

                str(exc)

            )

            row.update(

                symbol=p.get('symbol'),

                position_side=unit_13_side(p),

                active_position_exists=True,

                position_exists=True,

                position_size=float(
                    unit_13_size(p)
                )

            )

            log(

                'UNIT 13 POSITION ERROR = '

                + str(exc)

            )

        results.append(row)

    primary = next(

        (

            r for r in results

            if r['active_position_exists']

            and r['status'] != 'ERROR'

        ),

        results[0]

    )

    output = dict(primary)

    output['position_results'] = results

    output['active_position_count'] = sum(

        1

        for r in results

        if r['active_position_exists']

    )

    output['active_position_exists'] = (

        output['position_exists']

    ) = bool(

        output['active_position_count']

    )

    for key in (

        'exchange_write',

        'tp_execution_attempted',

        'tp_execution_completed',

        'demo_order_executed',

        'real_submission_attempted'

    ):

        output[key] = any(

            r.get(key, False)

            for r in results

        )

    for key in (

        'tp_execution_results',

        'tp_confirmed_transactions',

        'virtual_position_results',

        'tp3_positions'

    ):

        output[key] = [

            item

            for r in results

            for item in r.get(key, [])

        ]

    output['tp_execution_count'] = len(

        output['tp_execution_results']

    )

    log(

        'UNIT 13 ACTIVE POSITION COUNT = '

        + str(output['active_position_count'])

    )

    log(

        'UNIT 13 TOTAL TP EXECUTIONS = '

        + str(output['tp_execution_count'])

    )

    return output


# ============================================================
# UNIT 13 HYBRID ADAPTER
# CONTINUOUS SCAN AND UNIT 14 HANDOVER
# ============================================================

def fresh_unit_13_hybrid_adapter(
    config,
    unit_12_result
):

    try:

        return fresh_reconstruction_unit_13(

            config,

            unit_12_result

        )

    except Exception as exc:

        result = unit_13_v4_base_result(

            unit_12_result,

            'ERROR',

            str(exc)

        )

        result['execution_error'] = str(exc)

        log(

            'UNIT 13 EXECUTION ERROR = '

            + str(exc)

        )

        return result


# ============================================================
# SINGLE STARTUP EXECUTION
# ============================================================

FRESH_RECONSTRUCTION_UNIT_13_RESULT = (

    fresh_unit_13_hybrid_adapter(

        FRESH_RECONSTRUCTION_CONFIG,

        FRESH_RECONSTRUCTION_UNIT_12_RESULT

    )

)


FRESH_UNIT_13_VALIDATION_READY = {

    'unit': 13,

    'version': 'V9',

    'passed': True,

    'checks': {},

    'startup_validation_performed': False

}


# ============================================================
# END COMPLETE UNIT 13 V9 REPLACEMENT
# END PART 3 OF 3
# UNIT 14 FOLLOWS
# ZERO INDENTATION
# ============================================================


    

# ============================================================
# COMPLETE UNIT 14 V7
# PART 1 OF 5
# ORIGINAL 37278-LINE WORKING MODEL
# ZERO INDENTATION
# ============================================================

import os
import json
import time
import uuid
import hashlib
import sqlite3
import urllib.parse

from decimal import Decimal, ROUND_DOWN


UNIT14_V3_BASE = 'https://api-contract.weex.com'

UNIT14_V3_POSITION = '/capi/v3/sim/position/allPosition'

UNIT14_V3_BALANCE = '/capi/v3/sim/balance'

UNIT14_V3_HISTORY = '/capi/v3/sim/order/history'

UNIT14_V3_ORDER = '/capi/v3/sim/order'

UNIT14_HEDGE_ACTIONS = (
    'H1-C', 'H1-H',
    'H2-C', 'H2-H',
    'R1-C', 'R1-O',
    'R2-C', 'R2-O'
)

UNIT14_BACKUP_ACTIONS = (
    'B1', 'B2', 'B3', 'B4', 'B5'
)

UNIT14_PROFIT_ACTIONS = (
    'BE-C', 'TP3-C'
)

UNIT14_STAGE_ACTIONS = (
    UNIT14_HEDGE_ACTIONS
    + UNIT14_BACKUP_ACTIONS
    + UNIT14_PROFIT_ACTIONS
)


def unit_14_v3_D(value, name='VALUE', zero=False):
    return Decimal(str(value))


def unit_14_amount(value):
    return format(Decimal(str(value)), 'f')


def unit_14_v3_floor(value, step):
    value = Decimal(str(value))
    step = Decimal(str(step))

    return (
        (value / step).to_integral_value(
            rounding=ROUND_DOWN
        ) * step
    )


def unit_14_opposite_side(side):
    return {
        'LONG': 'SHORT',
        'SHORT': 'LONG'
    }[str(side).upper()]


def unit_14_active_symbols():
    return unit_13_14_active_symbols()


def unit_14_v3_signed_request(
    method,
    path,
    query='',
    payload=None
):
    config = (
        _UNIT14_CONFIG
        or FRESH_RECONSTRUCTION_CONFIG
    )

    if not unit_14_legacy_demo(config):
        path = {
            UNIT14_V3_POSITION:
                '/capi/v3/account/position/allPosition',

            UNIT14_V3_BALANCE:
                '/capi/v3/account/balance',

            UNIT14_V3_HISTORY:
                '/capi/v3/order/history',

            UNIT14_V3_ORDER:
                '/capi/v3/order',

        }.get(path, path)

    params = (
        urllib.parse.parse_qsl(
            query,
            keep_blank_values=True
        )
        if isinstance(query, str)
        else query
    )

    return unit_13_v4_signed_request(
        method,
        path,
        (params or None)
        if method.upper() == 'GET'
        else payload,
        config=config
    )


def unit_14_response_records(response):

    if isinstance(response, list):
        return response

    if isinstance(response, dict):

        for key in (
            'data',
            'list',
            'rows',
            'records',
            'orders',
            'positions',
            'balances',
            'orderList'
        ):

            if key in response:
                return unit_14_response_records(
                    response[key]
                )

    raise RuntimeError(
        'UNIT 14 UNRECOGNIZED EXCHANGE RESPONSE: '
        + str(response)
    )


def unit_14_v3_positions():

    _, symbol = unit_14_active_symbols()

    rows = unit_14_response_records(
        unit_14_v3_signed_request(
            'GET',
            UNIT14_V3_POSITION
        )
    )

    grouped = {}

    for row in rows:

        if (
            str(row.get('symbol') or '').upper()
            != symbol.upper()
        ):
            continue

        side = str(
            row.get('side')
            or row.get('positionSide')
            or ''
        ).upper()

        size = Decimal(
            str(
                row.get('size')
                or row.get('positionAmt')
                or 0
            )
        )

        if side in ('LONG', 'SHORT') and size > 0:

            position = dict(
                row,
                side=side,
                size=unit_14_amount(size)
            )

            grouped.setdefault(
                side,
                []
            ).append(position)

    positions = {}

    for side, rows in grouped.items():

        if len(rows) == 1:

            positions[side] = rows[0]

        else:

            positions[side] = dict(
                rows[0],
                size=unit_14_amount(
                    sum(
                        Decimal(r['size'])
                        for r in rows
                    )
                ),
                _unit14_separated_rows=rows
            )

    return positions


def unit_14_v3_position(side=None):

    positions = unit_14_v3_positions()

    if side is not None:
        return positions.get(
            str(side).upper()
        )

    if len(positions) == 1:
        return next(
            iter(positions.values())
        )

    return None


def unit_14_position_quantities():

    positions = unit_14_v3_positions()

    return {
        side: Decimal(
            str(
                positions.get(
                    side,
                    {}
                ).get('size') or 0
            )
        )

        for side in ('LONG', 'SHORT')
    }


def unit_14_v3_balance():

    response = unit_14_v3_signed_request(
        'GET',
        UNIT14_V3_BALANCE
    )

    rows = unit_14_response_records(
        response
    )

    preferred = (
        ('SUSDT', 'USDT')
        if unit_14_scope() == 'DEMO'
        else ('USDT',)
    )

    for asset in preferred:

        for row in rows:

            if (
                str(
                    row.get('asset') or ''
                ).upper() == asset
            ):

                return Decimal(
                    str(
                        row['availableBalance']
                    )
                )

    raise RuntimeError(
        'UNIT 14 SETTLEMENT BALANCE MISSING'
    )


def unit_14_v3_history(
    demo_symbol=None,
    start_time=None,
    end_time=None
):

    symbol = (
        demo_symbol
        or unit_14_active_symbols()[1]
    )

    if (
        start_time is None
        and end_time is None
        and 'unit_13_v4_history' in globals()
    ):

        orders = unit_13_v4_history(symbol)

        if (
            'unit_13_v4_trades' in globals()
            and
            'unit_13_merge_trade_history'
            in globals()
        ):

            try:

                return unit_13_merge_trade_history(
                    orders,
                    unit_13_v4_trades(symbol)
                )

            except Exception as exc:

                print(
                    'UNIT 14 TRADE HISTORY:',
                    exc,
                    flush=True
                )

        return orders

    limit = (
        1000
        if unit_14_legacy_demo()
        else 100
    )

    orders = []

    for page in range(20):

        params = {
            'symbol': symbol,
            'limit': limit,
            'page': page
        }

        if start_time is not None:
            params['startTime'] = int(start_time)

        if end_time is not None:
            params['endTime'] = int(end_time)

        batch = unit_14_response_records(
            unit_14_v3_signed_request(
                'GET',
                UNIT14_V3_HISTORY,
                params
            )
        )

        orders.extend(batch)

        if len(batch) < limit:
            break

    return orders


def unit_14_v3_mark():

    return Decimal(
        str(
            unit_13_v4_mark_price()
        )
    )


def unit_14_current_atr():

    return Decimal(
        str(
            FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT[
                'atr14'
            ]
        )
    )


def unit_14_v3_trade_key(position):

    return (
        position.get(
            '_unit14_virtual_cycle'
        )
        or unit_13_cycle_id(position)
    )


def unit_14_position_details(position):

    D = unit_14_v3_D

    size = D(position['size'])

    side = str(
        position['side']
    ).upper()

    entry = (
        position.get('_unit14_virtual_entry')
        or position.get('entryPrice')
        or position.get('avgPrice')
    )

    if not entry:

        entry = (
            unit_13_position_entry(position)
            if 'unit_13_position_entry' in globals()
            else D(position['openValue']) / size
        )

    return {

        'symbol':
            str(position['symbol']).upper(),

        'side':
            side,

        'size':
            size,

        'entry':
            D(entry),

        'leverage':
            D(position['leverage'])
            if D(position.get('leverage') or 0) > 0
            else unit_14_opening_leverage(
                _UNIT14_CONFIG
                or FRESH_RECONSTRUCTION_CONFIG,
                side
            ),

        'liquidation':
            D(
                position.get('liquidatePrice')
                or position.get('liquidationPrice')
                or 0
            ),

        'cycle_id':
            unit_14_v3_trade_key(position),

        'position':
            position
    }


def unit_14_contract_details(config):

    D = unit_14_v3_D

    precision = config['market_precision']

    return {

        'step':
            D(precision['quantity_step']),

        'minimum':
            D(precision['minimum_quantity']),

        'price_step':
            D(precision['price_step']),

        'multiplier':
            D(
                precision.get(
                    'contract_multiplier',
                    '1'
                )
            )
    }


# ============================================================
# FRACTIONAL AND SYMMETRICAL QUANTITIES
# ============================================================

def unit_14_symmetrical_quantities(
    original_quantity,
    quantity_step
):

    D = unit_14_v3_D

    total = unit_14_v3_floor(
        D(original_quantity),
        D(quantity_step)
    )

    half = unit_14_v3_floor(
        total / D(2),
        D(quantity_step)
    )

    remainder = total - half

    return {

        'original_quantity': total,

        'h1_quantity': half,

        'h2_quantity': remainder,

        'r1_after_h1_quantity': half,

        'r1_after_h2_quantity': remainder,

        'r2_quantity': half,

        'symmetrical_step':
            D(quantity_step) * D(2),

        'exact_half_supported':
            half == remainder
    }


def unit_14_stage_distribution(
    original_quantity,
    quantity_step,
    stage,
    recovered_before_h2=False
):

    quantities = unit_14_symmetrical_quantities(
        original_quantity,
        quantity_step
    )

    total = quantities['original_quantity']

    half = quantities['h1_quantity']

    remainder = quantities['h2_quantity']

    distributions = {

        'E0':
            (total, Decimal('0')),

        'H1':
            (remainder, half),

        'H2':
            (Decimal('0'), total),

        'R1':
            (total, Decimal('0'))
            if recovered_before_h2
            else (remainder, half),

        'R2':
            (total, Decimal('0'))
    }

    original, opposite = distributions[stage]

    return {

        'original_quantity': original,

        'opposite_quantity': opposite,

        'total_quantity': original + opposite,

        'baseline_quantity': total
    }


# ============================================================
# ADJUSTABLE RENDER ATR CONFIGURATION
# ============================================================

# ============================================================
# SHARED ATR AND HEDGE STAGE CONFIGURATION
# ============================================================

def unit_14_atr_thresholds(config=None):

    return weex_accepted_hedge_atr(config)


def unit_14_hedge_stage_enabled(stage, config=None):

    config = (
        config
        or _UNIT14_CONFIG
        or globals().get(
            "FRESH_RECONSTRUCTION_CONFIG",
            {}
        )
    )

    return (
        unit_7_hedge_stage_modes(config).get(
            stage,
            "MONITOR"
        ) == "DEMO"
        and unit_14_legacy_demo(config)
    )

# ============================================================
# DYNAMIC ATR PRICE REFERENCES
# ============================================================

def unit_14_atr_references(
    original_side,
    original_entry,
    adverse_peak,
    mark,
    atr
):
    D = Decimal
    side = str(original_side).upper()
    entry = D(str(original_entry))
    peak = D(str(adverse_peak))
    mark = D(str(mark))
    atr = D(str(atr))

    thresholds = unit_14_atr_thresholds()
    h1 = thresholds['h1']
    h2 = thresholds['h2']
    r1 = thresholds['r1']
    r2 = thresholds['r2']

    tolerance = D("1e-10")

    if atr <= 0:
        raise ValueError('Dynamic ATR must be positive')

    if side == 'LONG':
        adverse_atr = (entry - mark) / atr
        recovery_atr = (peak - mark) / atr
        h1_price = entry - h1 * atr
        h2_price = entry - h2 * atr
        r1_price = peak - r1 * atr
        r2_price = peak - r2 * atr

    elif side == 'SHORT':
        adverse_atr = (mark - entry) / atr
        recovery_atr = (mark - peak) / atr
        h1_price = entry + h1 * atr
        h2_price = entry + h2 * atr
        r1_price = peak + r1 * atr
        r2_price = peak + r2 * atr

    else:
        raise ValueError('Invalid original position side')

    return {
        'side': side,
        'entry': entry,
        'peak': peak,
        'mark': mark,
        'atr': atr,
        'adverse_atr': adverse_atr,
        'recovery_atr': recovery_atr,
        'h1_price': h1_price,
        'h2_price': h2_price,
        'r1_price': r1_price,
        'r2_price': r2_price,
        'h1_reached': adverse_atr + tolerance >= h1,
        'h2_reached': adverse_atr + tolerance >= h2,
        'r1_reached': recovery_atr - tolerance <= r1,
        'r2_reached': recovery_atr - tolerance <= r2,
        'h1_threshold': h1,
        'h2_threshold': h2,
        'r1_threshold': r1,
        'r2_threshold': r2
    }

def unit_14_update_adverse_peak(
    original_side,
    previous_peak,
    mark
):

    D = unit_14_v3_D

    mark = D(mark)

    if previous_peak is None:

        return mark

    peak = D(previous_peak)

    if str(original_side).upper() == 'LONG':

        return min(peak, mark)

    return max(peak, mark)


# ============================================================
# DIRECT ORDER SUBMISSION
# ============================================================

def unit_14_stage_client_id(
    cycle_id,
    action
):

    digest = hashlib.sha256(
        (
            str(cycle_id)
            + '|'
            + str(action)
            + '|'
            + uuid.uuid4().hex
        ).encode('utf-8')
    ).hexdigest()[:20]

    return (
        'U14-'
        + str(action).upper()
        + '-'
        + digest
    )


def unit_14_v3_backup_id(stage, key):

    return (
        'FR-B'
        + str(stage)
        + '-'
        + str(key)
    )[:36]


def unit_14_submit_order(
    symbol,
    position_side,
    quantity,
    client_id,
    is_close=False
):

    position_side = str(
        position_side
    ).upper()

    if is_close:

        order_side = {
            'LONG': 'SELL',
            'SHORT': 'BUY'
        }[position_side]

    else:

        order_side = {
            'LONG': 'BUY',
            'SHORT': 'SELL'
        }[position_side]

    payload = {

        'symbol':
            symbol,

        'side':
            order_side,

        'positionSide':
            position_side,

        'type':
            'MARKET',

        'quantity':
            unit_14_amount(quantity),

        'newClientOrderId':
            client_id
    }

    print(
        'UNIT 14 DIRECT ORDER SUBMISSION =',
        payload,
        flush=True
    )

    response = unit_14_v3_signed_request(
        'POST',
        UNIT14_V3_ORDER,
        payload=payload
    )

    print(
        'UNIT 14 EXCHANGE RESPONSE =',
        response,
        flush=True
    )

    return response


def unit_14_submit_close(
    symbol,
    side,
    quantity,
    client_id
):

    return unit_14_submit_order(
        symbol,
        side,
        quantity,
        client_id,
        is_close=True
    )


def unit_14_submit_open(
    symbol,
    side,
    quantity,
    client_id
):

    return unit_14_submit_order(
        symbol,
        side,
        quantity,
        client_id,
        is_close=False
    )


def unit_14_response_details(response):

    D = unit_14_v3_D

    if not isinstance(response, dict):

        return {

            'state': 'SUBMISSION_UNCERTAIN',

            'exchange_order_id': None,

            'confirmed_filled': '0',

            'response': response
        }

    data = response.get('data')

    order = (
        data
        if isinstance(data, dict)
        else response
    )

    exchange_id = (
        order.get('orderId')
        or order.get('order_id')
    )

    status = str(
        order.get('status')
        or order.get('state')
        or ''
    ).upper()

    filled = D(
        order.get('executedQty')
        or order.get('filledQty')
        or 0
    )

    if status == 'FILLED':

        state = (
            'FILLED'
            if filled > 0
            else 'FILL_QUANTITY_UNREPORTED'
        )

    elif status in (
        'REJECTED',
        'CANCELED',
        'CANCELLED',
        'EXPIRED'
    ):

        state = (
            'PARTIAL_TERMINAL'
            if filled > 0
            else status
        )

    elif response.get('success') is False:

        state = (
            'PARTIAL_TERMINAL'
            if filled > 0
            else 'REJECTED'
        )

    elif filled > 0:

        state = 'PARTIALLY_FILLED'

    elif exchange_id:

        state = 'SUBMITTED'

    else:

        state = 'SUBMISSION_UNCERTAIN'

    return {

        'state': state,

        'exchange_order_id':
            str(exchange_id)
            if exchange_id is not None
            else None,

        'confirmed_filled':
            unit_14_amount(filled),

        'response':
            response
    }


# ============================================================
# PROGRESSIVE FUNDING
# ============================================================

def unit_14_required_margin(
    quantity,
    mark,
    leverage,
    contract_multiplier='1',
    buffer_percent='0'
):

    D = unit_14_v3_D

    return (
        D(quantity)
        * D(mark)
        * D(contract_multiplier)
        / D(leverage)
        * (
            D(1)
            + D(buffer_percent) / D(100)
        )
    )


def unit_14_affordable_quantity(
    available,
    outstanding,
    mark,
    leverage,
    quantity_step,
    contract_multiplier='1',
    buffer_percent='0'
):

    D = unit_14_v3_D

    available = max(
        D(0),
        D(available)
    )

    outstanding = max(
        D(0),
        D(outstanding)
    )

    margin_per_contract = (
        unit_14_required_margin(
            D(1),
            mark,
            leverage,
            contract_multiplier,
            buffer_percent
        )
    )

    affordable = (
        available / margin_per_contract
    )

    executable = unit_14_v3_floor(
        min(
            outstanding,
            affordable
        ),
        quantity_step
    )

    remaining = max(
        D(0),
        outstanding - executable
    )

    return {

        'available': available,

        'outstanding': outstanding,

        'affordable': affordable,

        'executable': executable,

        'remaining': remaining,

        'required_margin':
            executable * margin_per_contract
    }


def unit_14_balance_quantity(
    balance,
    allocation_percent,
    mark,
    leverage,
    quantity_step,
    contract_multiplier='1'
):

    D = unit_14_v3_D

    allocation = (
        D(balance)
        * D(allocation_percent)
        / D(100)
    )

    quantity = (
        allocation
        * D(leverage)
        / (
            D(mark)
            * D(contract_multiplier)
        )
    )

    return unit_14_v3_floor(
        quantity,
        quantity_step
    )


# ============================================================
# CURRENT EXCHANGE LEVERAGE
# ============================================================

def unit_14_opening_leverage(
    config,
    side,
    fallback=None
):

    side = str(side).upper()

    try:

        actual = unit_14_v3_position(side)

        value = (
            Decimal(
                str(
                    actual.get('leverage') or 0
                )
            )
            if actual
            else Decimal(0)
        )

        if value > 0:

            return value

    except Exception:

        pass

    exchange = config.get(
        'exchange',
        {}
    )

    strategy = config.get(
        'strategy',
        {}
    )

    key = 'leverage_' + side.lower()

    value = (
        exchange.get(key)
        or strategy.get(key)
        or os.getenv(
            'WEEX_'
            + unit_14_scope()
            + '_'
            + side
            + '_LEVERAGE'
        )
        or fallback
    )

    leverage = Decimal(
        str(value or 0)
    )

    if leverage <= 0:

        raise ValueError(
            'UNIT 14 LEVERAGE NOT AVAILABLE: '
            + side
        )

    return leverage


# ============================================================
# ADJUSTABLE BACKUP CONFIGURATION
# ============================================================

def unit_14_backup_configuration(config):

    strategy = config.get(
        'strategy',
        {}
    )

    enabled = os.getenv(
        'BACKUP_EXECUTION_ENABLED'
    )

    if enabled is None:

        enabled = strategy.get(
            'backup_execution_enabled',
            True
        )

    enabled = str(
        enabled
    ).strip().upper() in (
        'TRUE',
        '1',
        'YES',
        'ON',
        'ENABLED'
    )

    margin_percent = Decimal(
        str(
            os.getenv('BACKUP_MARGIN_PERCENT')
            or strategy.get(
                'backup_available_balance_percent',
                '0.5'
            )
        )
    )

    buffer_percent = Decimal(
        str(
            os.getenv('BACKUP_BUFFER_PERCENT')
            or strategy.get(
                'backup_buffer_percent',
                '0.3'
            )
        )
    )

    exposure_cap = Decimal(
        str(
            os.getenv('EXPOSURE_CAP_PERCENT')
            or strategy.get(
                'exposure_cap_percent',
                '100'
            )
        )
    )

    return {

        'enabled': enabled,

        'margin_percent': margin_percent,

        'buffer_percent': buffer_percent,

        'exposure_cap_percent': exposure_cap
    }


# ============================================================
# DYNAMIC LIQUIDATION BUFFER
# ============================================================

def unit_14_v3_trigger(
    side,
    liquidation,
    mark,
    buffer_pct
):

    D = unit_14_v3_D

    liquidation = D(liquidation)

    mark = D(mark)

    fraction = D(buffer_pct) / D(100)

    if liquidation <= 0:

        return D(0), False

    if str(side).upper() == 'LONG':

        trigger = (
            liquidation
            * (D(1) + fraction)
        )

        reached = mark <= trigger

    else:

        trigger = (
            liquidation
            * (D(1) - fraction)
        )

        reached = mark >= trigger

    return trigger, reached


# ============================================================
# UNIT 13 POSITION HANDOVER
# ============================================================

def unit_14_tp_position_result(
    unit_13_result,
    side
):

    side = str(side).upper()

    for result in unit_13_result.get(
        'position_results',
        []
    ):

        if str(
            result.get('position_side')
            or ''
        ).upper() == side:

            return result

    if str(
        unit_13_result.get('position_side')
        or ''
    ).upper() == side:

        return unit_13_result

    return {}


# ============================================================
# END UNIT 14 V7
# PART 1 OF 5
# PART 2 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# COMPLETE UNIT 14 V7
# PART 2 OF 5
# PERSISTENT EXECUTION ACCOUNTING
# ZERO INDENTATION
# ============================================================

def unit_14_tp_transactions(unit_13_result, side=None, cycle_id=None):
    transactions = unit_13_result.get('tp_confirmed_transactions', [])
    selected = []

    for transaction in transactions:
        transaction_side = str(
            transaction.get('position_side')
            or transaction.get('side')
            or ''
        ).upper()

        if side is not None:
            if transaction_side != str(side).upper():
                continue

        if cycle_id is not None:
            if transaction.get('cycle_id') != cycle_id:
                continue

        selected.append(transaction)

    return selected


def unit_14_pair_actions(stage):

    if stage in ('H1', 'H2'):
        return stage + '-C', stage + '-H'

    return stage + '-C', stage + '-O'


def unit_14_terminal_status(status):

    return str(status).upper() in (
        'FILLED',
        'CANCELED',
        'CANCELLED',
        'REJECTED',
        'EXPIRED',
        'TERMINAL_UNFILLED',
        'PARTIAL_TERMINAL'
    )


def unit_14_v3_result(unit_13_result):

    return {
        'unit': 14,
        'version': 'V7',
        'status': 'MONITORING',
        'unit_13_status': unit_13_result.get('status'),
        'position_exists': False,
        'active_position_exists': False,
        'position_results': [],
        'stage_results': [],
        'execution_events': [],
        'backup_maximum': 5,
        'backups_filled': 0,
        'backup_next_stage': None,
        'backup_trigger_reached': False,
        'backup_submission_enabled': True,
        'backup_execution_attempted': False,
        'backup_execution_completed': False,
        'hedge_execution_attempted': False,
        'hedge_execution_completed': False,
        'recovery_execution_attempted': False,
        'recovery_execution_completed': False,
        'combined_h1_h2_execution': False,
        'combined_r1_r2_execution': False,
        'breakeven_armed': False,
        'breakeven_execution_attempted': False,
        'breakeven_execution_completed': False,
        'tp3_armed': False,
        'tp3_execution_attempted': False,
        'tp3_execution_completed': False,
        'real_submission_attempted': False,
        'sl_execution_attempted': False,
        'exchange_write': False,
        'position_management_independent_of_bot_mode': True,
        'skip_reason': 'NONE'
    }


# ============================================================
# EXISTING DATABASES PRESERVED
# ============================================================

UNIT14_DB_PATH = (
    '/var/data/unit14_execution_v6.sqlite3'
)

UNIT14_BACKUP_DB_PATH = (
    '/var/data/unit14_backup_v6.sqlite3'
)

UNIT14_BE_DB_PATH = (
    '/var/data/unit14_breakeven_v6.sqlite3'
)

UNIT14_TP3_DB_PATH = (
    '/var/data/unit14_tp3_v6.sqlite3'
)

UNIT14_ORDER_TABLES = (
    'hedge_orders_v6',
    'backup_orders_v6',
    'breakeven_orders_v6',
    'tp3_orders_v6'
)


def unit_14_order_table(action):

    action = str(action).upper()

    if action == 'BE-C':
        return 'breakeven_orders_v6'

    if action == 'TP3-C':
        return 'tp3_orders_v6'

    if action in UNIT14_BACKUP_ACTIONS:
        return 'backup_orders_v6'

    return 'hedge_orders_v6'


def unit_14_table_database(table):

    return {

        'hedge_orders_v6':
            UNIT14_DB_PATH,

        'backup_orders_v6':
            UNIT14_BACKUP_DB_PATH,

        'breakeven_orders_v6':
            UNIT14_BE_DB_PATH,

        'tp3_orders_v6':
            UNIT14_TP3_DB_PATH

    }[table]


def unit_14_open_database(path):

    directory = os.path.dirname(path)

    if directory:
        os.makedirs(directory, exist_ok=True)

    db = sqlite3.connect(
        path,
        timeout=30,
        isolation_level=None
    )

    db.row_factory = sqlite3.Row

    db.execute('PRAGMA journal_mode=WAL')

    return db


def unit_14_create_order_table(db, table):

    db.execute(f"""
        CREATE TABLE IF NOT EXISTS {table} (
            client_id TEXT PRIMARY KEY,
            cycle_id TEXT NOT NULL,
            symbol TEXT NOT NULL,
            position_side TEXT NOT NULL,
            action TEXT NOT NULL,
            is_close INTEGER NOT NULL,
            quantity TEXT NOT NULL,
            state TEXT NOT NULL,
            exchange_order_id TEXT,
            confirmed_filled TEXT NOT NULL
                DEFAULT '0',
            response TEXT,
            error TEXT,
            created_at TEXT
                DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT
                DEFAULT CURRENT_TIMESTAMP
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


def unit_14_stage_db():

    db = unit_14_open_database(
        UNIT14_DB_PATH
    )

    db.execute("""
        CREATE TABLE IF NOT EXISTS stage_cycles (
            cycle_id TEXT PRIMARY KEY,
            symbol TEXT NOT NULL,
            original_side TEXT NOT NULL,
            original_quantity TEXT NOT NULL,
            original_entry TEXT NOT NULL,
            frozen_atr TEXT NOT NULL,
            stage TEXT NOT NULL
                DEFAULT 'READY',
            state TEXT NOT NULL
                DEFAULT 'ACTIVE',
            created_at TEXT
                DEFAULT CURRENT_TIMESTAMP
        )
    """)

    db.execute("""
        CREATE TABLE IF NOT EXISTS
            unit14_stage_targets (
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
        CREATE TABLE IF NOT EXISTS
            unit14_runtime_state (
            cycle_id TEXT NOT NULL,
            state_key TEXT NOT NULL,
            state_value TEXT,
            PRIMARY KEY (
                cycle_id,
                state_key
            )
        )
    """)

    db.execute("""
        CREATE TABLE IF NOT EXISTS
            unit14_external_transactions (
            transaction_id TEXT PRIMARY KEY,
            cycle_id TEXT NOT NULL,
            symbol TEXT NOT NULL,
            position_side TEXT NOT NULL,
            action TEXT NOT NULL,
            quantity TEXT NOT NULL,
            exchange_order_id TEXT,
            created_at TEXT
                DEFAULT CURRENT_TIMESTAMP
        )
    """)

    unit_14_create_order_table(
        db,
        'hedge_orders_v6'
    )

    return db


def unit_14_order_db(action):

    table = unit_14_order_table(action)

    path = unit_14_table_database(table)

    db = unit_14_open_database(path)

    unit_14_create_order_table(db, table)

    return db


def unit_14_profit_db(action):

    path = (
        UNIT14_TP3_DB_PATH
        if action == 'TP3-C'
        else UNIT14_BE_DB_PATH
    )

    db = unit_14_open_database(path)

    db.execute("""
        CREATE TABLE IF NOT EXISTS
            unit14_profit_runtime (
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


def unit_14_initialize_databases():

    db = unit_14_stage_db()

    db.close()

    for action in (
        'H1-C',
        'B1',
        'BE-C',
        'TP3-C'
    ):

        db = unit_14_order_db(action)
        db.close()

    for action in ('BE-C', 'TP3-C'):

        db = unit_14_profit_db(action)
        db.close()

    print(
        'UNIT 14 V6 HEDGE DATABASE =',
        UNIT14_DB_PATH,
        flush=True
    )

    print(
        'UNIT 14 V6 BACKUP DATABASE =',
        UNIT14_BACKUP_DB_PATH,
        flush=True
    )

    print(
        'UNIT 14 V6 BREAK EVEN DATABASE =',
        UNIT14_BE_DB_PATH,
        flush=True
    )

    print(
        'UNIT 14 V6 TP3 DATABASE =',
        UNIT14_TP3_DB_PATH,
        flush=True
    )

    print(
        'UNIT 14 LEGACY IMPORT = DISABLED',
        flush=True
    )

    return True


# ============================================================
# INDEPENDENT CYCLE REGISTRATION
# ============================================================

def unit_14_stage_create_cycle(
    cycle_id,
    symbol,
    original_side,
    original_quantity,
    original_entry,
    frozen_atr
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
            unit_14_amount(original_quantity),
            unit_14_amount(original_entry),
            unit_14_amount(frozen_atr)
        ))

    finally:

        db.close()

    return cycle_id


def unit_14_state_get(
    cycle_id,
    key,
    default=None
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
            key
        )).fetchone()

        if row is None:
            return default

        return json.loads(
            row['state_value']
        )

    finally:

        db.close()


def unit_14_state_set(
    cycle_id,
    key,
    value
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
                state_value =
                    excluded.state_value
        """, (
            cycle_id,
            key,
            json.dumps(value, default=str)
        ))

    finally:

        db.close()

    return value


# ============================================================
# INDEPENDENT BREAK-EVEN AND TP3 STATE
# ============================================================

def unit_14_profit_state_get(
    cycle_id,
    key,
    default=None,
    action='TP3-C'
):

    db = unit_14_profit_db(action)

    try:

        row = db.execute("""
            SELECT state_value
            FROM unit14_profit_runtime
            WHERE cycle_id = ?
            AND state_key = ?
        """, (
            cycle_id,
            key
        )).fetchone()

        if row is None:
            return default

        return json.loads(
            row['state_value']
        )

    finally:

        db.close()


def unit_14_profit_state_set(
    cycle_id,
    key,
    value,
    action='TP3-C'
):

    db = unit_14_profit_db(action)

    try:

        db.execute("""
            INSERT INTO unit14_profit_runtime (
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
                state_value =
                    excluded.state_value
        """, (
            cycle_id,
            key,
            json.dumps(value, default=str)
        ))

    finally:

        db.close()

    return value


def unit_14_set_cycle_stage(
    cycle_id,
    stage,
    state='ACTIVE'
):

    db = unit_14_stage_db()

    try:

        db.execute("""
            UPDATE stage_cycles
            SET stage = ?,
                state = ?
            WHERE cycle_id = ?
        """, (
            str(stage),
            str(state),
            cycle_id
        ))

    finally:

        db.close()

    return stage


def unit_14_stage_orders(
    cycle_id,
    action
):

    table = unit_14_order_table(action)

    db = unit_14_order_db(action)

    try:

        rows = db.execute(f"""
            SELECT *
            FROM {table}
            WHERE cycle_id = ?
            AND action = ?
            ORDER BY rowid
        """, (
            cycle_id,
            action
        )).fetchall()

        return [
            dict(row)
            for row in rows
        ]

    finally:

        db.close()


def unit_14_stage_target(
    cycle_id,
    action,
    quantity=None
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
                unit_14_amount(quantity)
            ))

        row = db.execute("""
            SELECT target_quantity
            FROM unit14_stage_targets
            WHERE cycle_id = ?
            AND action = ?
        """, (
            cycle_id,
            action
        )).fetchone()

        if row is None:
            return None

        return Decimal(
            row['target_quantity']
        )

    finally:

        db.close()


def unit_14_update_stage_target(
    cycle_id,
    action,
    quantity
):

    quantity = max(
        Decimal('0'),
        Decimal(str(quantity))
    )

    attempts = unit_14_stage_orders(
        cycle_id,
        action
    )

    confirmed = sum(
        (
            Decimal(row['confirmed_filled'])
            for row in attempts
        ),
        Decimal('0')
    )

    quantity = max(
        quantity,
        confirmed
    )

    db = unit_14_stage_db()

    try:

        db.execute("""
            INSERT INTO unit14_stage_targets (
                cycle_id,
                action,
                target_quantity
            )
            VALUES (?, ?, ?)
            ON CONFLICT (
                cycle_id,
                action
            )
            DO UPDATE SET
                target_quantity =
                    excluded.target_quantity
        """, (
            cycle_id,
            action,
            unit_14_amount(quantity)
        ))

    finally:

        db.close()

    print(
        'UNIT 14 TARGET UPDATED',
        'ACTION =', action,
        'TARGET =', quantity,
        'CONFIRMED =', confirmed,
        flush=True
    )

    return quantity


# ============================================================
# ACTUAL TP AND EXTERNAL TRANSACTION ACCOUNTING
# ============================================================

def unit_14_record_external_transaction(
    cycle_id,
    transaction
):

    D = unit_14_v3_D

    exchange_id = (
        transaction.get('exchange_order_id')
        or transaction.get('order_id')
        or transaction.get('orderId')
    )

    quantity = D(
        transaction.get('confirmed_filled')
        or transaction.get('confirmed_quantity')
        or transaction.get('executedQty')
        or 0
    )

    if exchange_id is None or quantity <= 0:
        return False

    symbol = str(
        transaction.get('symbol') or ''
    ).upper()

    side = str(
        transaction.get('position_side')
        or transaction.get('side')
        or ''
    ).upper()

    action = str(
        transaction.get('action') or 'TP-C'
    ).upper()

    if not symbol or side not in (
        'LONG',
        'SHORT'
    ):
        return False

    transaction_id = (
        symbol
        + '|'
        + str(exchange_id)
    )

    db = unit_14_stage_db()

    try:

        db.execute('BEGIN IMMEDIATE')

        previous = db.execute("""
            SELECT quantity
            FROM unit14_external_transactions
            WHERE transaction_id = ?
        """, (
            transaction_id,
        )).fetchone()

        if previous is None:

            db.execute("""
                INSERT INTO
                    unit14_external_transactions (
                    transaction_id,
                    cycle_id,
                    symbol,
                    position_side,
                    action,
                    quantity,
                    exchange_order_id
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                transaction_id,
                cycle_id,
                symbol,
                side,
                action,
                unit_14_amount(quantity),
                str(exchange_id)
            ))

            changed = True

        elif quantity > D(
            previous['quantity']
        ):

            db.execute("""
                UPDATE unit14_external_transactions
                SET quantity = ?
                WHERE transaction_id = ?
            """, (
                unit_14_amount(quantity),
                transaction_id
            ))

            changed = True

        else:

            changed = False

        db.execute('COMMIT')

        return changed

    except Exception:

        if db.in_transaction:
            db.execute('ROLLBACK')

        raise

    finally:

        db.close()


def unit_14_external_transactions(
    cycle_id
):

    db = unit_14_stage_db()

    try:

        rows = db.execute("""
            SELECT *
            FROM unit14_external_transactions
            WHERE cycle_id = ?
            ORDER BY rowid
        """, (
            cycle_id,
        )).fetchall()

        return [
            dict(row)
            for row in rows
        ]

    finally:

        db.close()


def unit_14_stage_read(cycle_id):

    db = unit_14_stage_db()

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

    result['orders'] = {}

    result['order_attempts'] = {}

    for action in UNIT14_STAGE_ACTIONS:

        attempts = unit_14_stage_orders(
            cycle_id,
            action
        )

        result['order_attempts'][action] = attempts

        if attempts:
            result['orders'][action] = attempts[-1]

    return result


def unit_14_active_cycles(symbol=None):

    db = unit_14_stage_db()

    try:

        if symbol is None:

            rows = db.execute("""
                SELECT *
                FROM stage_cycles
                WHERE state = 'ACTIVE'
                ORDER BY rowid
            """).fetchall()

        else:

            rows = db.execute("""
                SELECT *
                FROM stage_cycles
                WHERE state = 'ACTIVE'
                AND symbol = ?
                ORDER BY rowid
            """, (
                str(symbol).upper(),
            )).fetchall()

        return [
            dict(row)
            for row in rows
        ]

    finally:

        db.close()


# ============================================================
# INDEPENDENT ORDER ATTEMPT REGISTRATION
# ============================================================

def unit_14_stage_claim(
    cycle_id,
    action,
    quantity,
    target_quantity=None,
    symbol=None,
    side=None,
    is_close=False,
    client_id=None
):

    quantity = Decimal(str(quantity))

    if target_quantity is not None:

        unit_14_stage_target(
            cycle_id,
            action,
            target_quantity
        )

    if client_id is None:

        client_id = unit_14_stage_client_id(
            cycle_id,
            action
        )

    if symbol is None:

        _, symbol = unit_14_active_symbols()

    table = unit_14_order_table(action)

    db = unit_14_order_db(action)

    try:

        db.execute(f"""
            INSERT INTO {table} (
                client_id,
                cycle_id,
                symbol,
                position_side,
                action,
                is_close,
                quantity,
                state
            )
            VALUES (
                ?, ?, ?, ?, ?, ?, ?,
                'SUBMITTING'
            )
        """, (
            client_id,
            cycle_id,
            str(symbol).upper(),
            str(side or '').upper(),
            action,
            int(bool(is_close)),
            unit_14_amount(quantity)
        ))

    finally:

        db.close()

    return {

        'claimed': True,

        'client_id': client_id,

        'state': 'SUBMITTING',

        'quantity':
            unit_14_amount(quantity)
    }


def unit_14_stage_update(
    client_id,
    state,
    exchange_order_id=None,
    confirmed_filled=None,
    response=None,
    error=None
):

    D = unit_14_v3_D

    for table in UNIT14_ORDER_TABLES:

        path = unit_14_table_database(table)

        db = unit_14_open_database(path)

        try:

            unit_14_create_order_table(
                db,
                table
            )

            db.execute('BEGIN IMMEDIATE')

            row = db.execute(f"""
                SELECT *
                FROM {table}
                WHERE client_id = ?
            """, (
                client_id,
            )).fetchone()

            if row is None:

                db.execute('COMMIT')

                continue

            filled = D(
                row['confirmed_filled']
            )

            if confirmed_filled is not None:

                filled = max(
                    filled,
                    D(confirmed_filled)
                )

            state = str(state).upper()

            if filled >= D(row['quantity']):

                state = 'FILLED'

            elif row['state'] == 'FILLED':

                state = 'FILLED'

            db.execute(f"""
                UPDATE {table}
                SET
                    state = ?,
                    exchange_order_id =
                        COALESCE(
                            exchange_order_id,
                            ?
                        ),
                    confirmed_filled = ?,
                    response =
                        COALESCE(?, response),
                    error =
                        COALESCE(?, error),
                    updated_at =
                        CURRENT_TIMESTAMP
                WHERE client_id = ?
            """, (
                state,

                str(exchange_order_id)
                if exchange_order_id is not None
                else None,

                unit_14_amount(filled),

                json.dumps(response, default=str)
                if response is not None
                else None,

                str(error)
                if error is not None
                else None,

                client_id
            ))

            db.execute('COMMIT')

            return True

        except Exception:

            if db.in_transaction:
                db.execute('ROLLBACK')

            raise

        finally:

            db.close()

    return False


# ============================================================
# EXCHANGE ORDER ID AND CLIENT ID RECONCILIATION
# ============================================================

def unit_14_match_exchange_order(
    record,
    history,
    symbol
):

    client_id = str(
        record['client_id']
    )

    exchange_id = str(
        record.get('exchange_order_id')
        or ''
    )

    matches = []

    for order in history:

        if not isinstance(order, dict):
            continue

        order_symbol = str(
            order.get('symbol') or symbol
        ).upper()

        if order_symbol != symbol.upper():
            continue

        clients = {

            str(order[field])

            for field in (
                'clientOrderId',
                'newClientOrderId',
                'clientOid'
            )

            if order.get(field) is not None
        }

        order_ids = {

            str(order[field])

            for field in (
                'orderId',
                'order_id'
            )

            if order.get(field) is not None
        }

        if exchange_id and order_ids:

            matched = exchange_id in order_ids

        else:

            matched = client_id in clients

        if matched:

            matches.append(order)

    return matches


def unit_14_reconcile_attempt(
    record,
    history,
    symbol
):

    D = unit_14_v3_D

    matches = unit_14_match_exchange_order(
        record,
        history,
        symbol
    )

    if not matches and record.get(
        'exchange_order_id'
    ):

        try:

            response = unit_14_v3_signed_request(
                'GET',
                UNIT14_V3_ORDER,
                {
                    'orderId':
                        record['exchange_order_id']
                }
            )

            if isinstance(response, dict):

                order = (
                    response.get('data')
                    if isinstance(
                        response.get('data'),
                        dict
                    )
                    else response
                )

                matches = unit_14_match_exchange_order(
                    record,
                    [order],
                    symbol
                )

        except Exception:

            pass

    if not matches:
        return record

    order_ids = {

        str(
            order.get('orderId')
            or order.get('order_id')
        )

        for order in matches

        if (
            order.get('orderId')
            or order.get('order_id')
        )
    }

    if len(order_ids) > 1:

        print(
            'UNIT 14 ORDER ACCOUNTING CONFLICT',
            record['client_id'],
            order_ids,
            flush=True
        )

        return record

    previous = D(
        record['confirmed_filled']
    )

    requested = D(
        record['quantity']
    )

    filled = max(

        [previous]

        + [

            D(
                order.get('executedQty')
                or order.get('filledQty')
                or 0
            )

            for order in matches
        ]
    )

    statuses = {

        str(
            order.get('status')
            or order.get('state')
            or ''
        ).upper()

        for order in matches
    }

    terminal = {
        'REJECTED',
        'CANCELED',
        'CANCELLED',
        'EXPIRED'
    }

    if filled >= requested:

        state = 'FILLED'

    elif 'FILLED' in statuses:

        state = (
            'PARTIAL_TERMINAL'
            if filled > 0
            else 'FILL_QUANTITY_UNREPORTED'
        )

    elif statuses & terminal:

        state = (
            'PARTIAL_TERMINAL'
            if filled > 0
            else 'TERMINAL_UNFILLED'
        )

    elif filled > 0:

        state = 'PARTIALLY_FILLED'

    else:

        state = 'SUBMITTED'

    exchange_id = (
        next(iter(order_ids), None)
        or record.get('exchange_order_id')
    )

    best = max(

        matches,

        key=lambda order: D(
            order.get('executedQty')
            or order.get('filledQty')
            or 0
        )
    )

    unit_14_stage_update(
        record['client_id'],
        state,
        exchange_id,
        filled,
        response=best
    )

    record.update({

        'state': state,

        'exchange_order_id': exchange_id,

        'confirmed_filled':
            unit_14_amount(filled)
    })

    return record


# ============================================================
# PARTIAL FILL AND OUTSTANDING QUANTITY ACCOUNTING
# ============================================================

def unit_14_stage_reconcile_order(
    cycle_id,
    action,
    history=None
):

    D = unit_14_v3_D

    attempts = unit_14_stage_orders(
        cycle_id,
        action
    )

    target = unit_14_stage_target(
        cycle_id,
        action
    )

    if target is None:

        target = sum(
            (
                D(row['quantity'])
                for row in attempts
            ),
            D(0)
        )

    confirmed = D(0)

    inflight = D(0)

    updated_attempts = []

    for record in attempts:

        if history is not None:

            if not unit_14_terminal_status(
                record['state']
            ):

                record = unit_14_reconcile_attempt(
                    record,
                    history,
                    record['symbol']
                )

        filled = D(
            record['confirmed_filled']
        )

        requested = D(
            record['quantity']
        )

        confirmed += filled

        if not unit_14_terminal_status(
            record['state']
        ):

            inflight += max(
                D(0),
                requested - filled
            )

        updated_attempts.append(record)

    remaining = max(
        D(0),
        target - confirmed
    )

    executable = max(
        D(0),
        remaining - inflight
    )

    complete = (
        target > 0
        and confirmed >= target
    )

    if complete:

        state = 'FILLED'

    elif not attempts:

        state = 'NOT_STARTED'

    elif confirmed > 0:

        state = 'PARTIAL'

    elif inflight > 0:

        state = 'SUBMITTED'

    else:

        state = 'OUTSTANDING'

    latest = (
        updated_attempts[-1]
        if updated_attempts
        else {}
    )

    return {

        'action': action,

        'state': state,

        'client_id':
            latest.get('client_id'),

        'exchange_order_id':
            latest.get('exchange_order_id'),

        'confirmed_filled':
            unit_14_amount(confirmed),

        'expected_quantity':
            unit_14_amount(target),

        'remaining_quantity':
            unit_14_amount(remaining),

        'inflight_quantity':
            unit_14_amount(inflight),

        'executable_quantity':
            unit_14_amount(executable),

        'complete':
            complete,

        'pending':
            inflight > 0,

        'retry_available':
            executable > 0,

        'attempts':
            updated_attempts
    }


def unit_14_refresh_action(
    cycle_id,
    action,
    symbol
):

    try:

        history = unit_14_v3_history(symbol)

        return unit_14_stage_reconcile_order(
            cycle_id,
            action,
            history
        )

    except Exception as exc:

        result = unit_14_stage_reconcile_order(
            cycle_id,
            action
        )

        result['history_error'] = str(exc)

        print(
            'UNIT 14 HISTORY ACCOUNTING ERROR',
            'ACTION =', action,
            'ERROR =', str(exc),
            flush=True
        )

        return result


def unit_14_stage_reconcile_cycle(cycle_id):

    results = {}

    history = None

    cycle = unit_14_stage_read(cycle_id)

    if cycle is not None:

        unresolved = any(

            not unit_14_terminal_status(
                record['state']
            )

            for attempts in (
                cycle['order_attempts'].values()
            )

            for record in attempts
        )

        if unresolved:

            try:

                history = unit_14_v3_history(
                    cycle['symbol']
                )

            except Exception as exc:

                print(
                    'UNIT 14 CYCLE HISTORY ERROR =',
                    str(exc),
                    flush=True
                )

    for action in UNIT14_STAGE_ACTIONS:

        try:

            results[action] = (
                unit_14_stage_reconcile_order(
                    cycle_id,
                    action,
                    history
                )
            )

        except Exception as exc:

            results[action] = {

                'action': action,

                'state': 'ACCOUNTING_ERROR',

                'complete': False,

                'confirmed_filled': '0',

                'error': str(exc)
            }

    return results


def unit_14_submission_error_state(exc):

    code = getattr(exc, 'code', None)

    if code in (
        400,
        401,
        403,
        404,
        422,
        429
    ):

        return 'REJECTED'

    return 'SUBMISSION_UNCERTAIN'


# ============================================================
# DIRECT STAGE EXECUTION
# ============================================================

def unit_14_execute_action(
    cycle_id,
    action,
    symbol,
    side,
    quantity,
    is_close=False,
    target_quantity=None
):

    if (
        action in UNIT14_HEDGE_ACTIONS
        and not unit_14_hedge_stage_enabled(
            action.split("-", 1)[0]
        )
    ):

        return {
            "status": "HEDGE_STAGE_MONITORING_BY_RENDER",
            "attempted": False,
            "exchange_write": False,
            "complete": False,
            "execution_events": [],
            "attempt_confirmed_filled": "0",
        }
    D = unit_14_v3_D

    quantity = D(quantity)

    if target_quantity is None:

        target_quantity = quantity

    unit_14_stage_target(
        cycle_id,
        action,
        target_quantity
    )

    previous = unit_14_stage_reconcile_order(
        cycle_id,
        action
    )

    if previous.get('pending'):

        previous = unit_14_refresh_action(
            cycle_id,
            action,
            symbol
        )

    outstanding = D(
        previous.get(
            'remaining_quantity',
            '0'
        )
    )

    available_quantity = D(
        previous.get(
            'executable_quantity',
            '0'
        )
    )

    executable = min(
        quantity,
        outstanding,
        available_quantity
    )

    if executable <= 0:

        return {

            **previous,

            'status':
                'TARGET_EXECUTED'
                if previous.get('complete')
                else 'NO_UNALLOCATED_QUANTITY',

            'attempted': False,

            'exchange_write': False
        }

    position = unit_14_v3_position(side)

    if (
        position is not None
        and position.get('_unit14_separated_rows')
    ):

        raise RuntimeError(
            'Multiple separated positions require '
            'a position-specific exchange order'
        )

    if is_close:

        current_size = (
            D(position['size'])
            if position is not None
            else D(0)
        )

        executable = min(
            executable,
            current_size
        )

        if executable <= 0:

            return {

                **previous,

                'status':
                    'NO_CURRENT_CLOSE_QUANTITY',

                'attempted': False,

                'exchange_write': False
            }

    claim = unit_14_stage_claim(
        cycle_id,
        action,
        executable,
        target_quantity,
        symbol=symbol,
        side=side,
        is_close=is_close
    )

    client_id = claim['client_id']

    unit_14_record_order_context(
        cycle_id,
        action,
        client_id,
        position
    )

    print(
        'UNIT 14 EXECUTION ATTEMPT',
        'ACTION =', action,
        'SIDE =', side,
        'QUANTITY =', executable,
        'TARGET =', target_quantity,
        'CLIENT ID =', client_id,
        flush=True
    )

    try:

        response = unit_14_submit_order(
            symbol,
            side,
            executable,
            client_id,
            is_close=is_close
        )

        details = unit_14_response_details(
            response
        )

        unit_14_stage_update(
            client_id,
            details['state'],
            details['exchange_order_id'],
            details['confirmed_filled'],
            response=response
        )

    except Exception as exc:

        state = unit_14_submission_error_state(
            exc
        )

        unit_14_stage_update(
            client_id,
            state,
            error=str(exc)
        )

        print(
            'UNIT 14 EXCHANGE SUBMISSION ERROR',
            'ACTION =', action,
            'STATE =', state,
            'ERROR =', str(exc),
            flush=True
        )

        result = unit_14_stage_reconcile_order(
            cycle_id,
            action
        )

        return {

            **result,

            'status': state,

            'submission_status': state,

            'client_id': client_id,

            'attempted': True,

            'exchange_write': False,

            'error': str(exc)
        }

    result = unit_14_stage_reconcile_order(
        cycle_id,
        action
    )

    if not unit_14_terminal_status(
        details['state']
    ):

        result = unit_14_refresh_action(
            cycle_id,
            action,
            symbol
        )

    attempts = result.get(
        'attempts',
        []
    )

    current_attempt = next(

        (
            row
            for row in attempts
            if row['client_id'] == client_id
        ),

        {}
    )

    actual_fill = D(
        current_attempt.get(
            'confirmed_filled',
            '0'
        )
    )

    actual_order_id = (
        current_attempt.get('exchange_order_id')
        or details['exchange_order_id']
    )

    try:

        if unit_14_sync_attempt_virtual(
            cycle_id,
            action,
            current_attempt
        ):

            unit_14_state_set(
                cycle_id,
                'VIRTUAL_SYNC_' + client_id,
                current_attempt['confirmed_filled']
            )

    except Exception as exc:

        print(
            'UNIT 14 VIRTUAL ACCOUNTING ERROR',
            action,
            actual_order_id,
            exc,
            flush=True
        )

    result.update({

        'status':
            result['state'],

        'submission_status':
            current_attempt.get(
                'state',
                details['state']
            ),

        'client_id':
            client_id,

        'exchange_order_id':
            actual_order_id,

        'submitted_quantity':
            unit_14_amount(executable),

        'attempt_confirmed_filled':
            unit_14_amount(actual_fill),

        'attempted':
            True,

        'exchange_write':
            bool(
                actual_order_id
                or actual_fill > 0
            ),

        'position_side':
            side,

        'symbol':
            symbol,

        'is_close':
            is_close
    })

    print(
        'UNIT 14 EXECUTION RESULT',
        'ACTION =', action,
        'SUBMITTED =', executable,
        'CONFIRMED =', actual_fill,
        'TOTAL CONFIRMED =',
        result['confirmed_filled'],
        'OUTSTANDING =',
        result['remaining_quantity'],
        'ORDER ID =', actual_order_id,
        flush=True
    )

    return result


# ============================================================
# PROGRESSIVE OPEN EXECUTOR
# ============================================================

def unit_14_execute_progressive_open(
    cycle_id,
    action,
    symbol,
    side,
    target_quantity,
    mark,
    leverage,
    quantity_step,
    minimum_quantity,
    contract_multiplier='1',
    margin_buffer_percent='0'
):

    D = unit_14_v3_D

    target_quantity = D(target_quantity)

    unit_14_stage_target(
        cycle_id,
        action,
        target_quantity
    )

    previous = unit_14_stage_reconcile_order(
        cycle_id,
        action
    )

    if previous.get('pending'):

        previous = unit_14_refresh_action(
            cycle_id,
            action,
            symbol
        )

    outstanding = D(
        previous.get(
            'executable_quantity',
            '0'
        )
    )

    if outstanding <= 0:

        return {

            **previous,

            'status':
                'TARGET_EXECUTED'
                if previous.get('complete')
                else 'NO_UNALLOCATED_QUANTITY',

            'attempted': False,

            'exchange_write': False
        }

    available = unit_14_v3_balance()

    funding = unit_14_affordable_quantity(
        available,
        outstanding,
        mark,
        leverage,
        quantity_step,
        contract_multiplier,
        margin_buffer_percent
    )

    executable = funding['executable']

    print(
        'UNIT 14 PROGRESSIVE FUNDING',
        'ACTION =', action,
        'AVAILABLE =', available,
        'OUTSTANDING =', outstanding,
        'AFFORDABLE =', executable,
        'REMAINING AFTER SUBMISSION =',
        funding['remaining'],
        flush=True
    )

    if executable < D(minimum_quantity):

        return {

            **previous,

            'status':
                'AVAILABLE_QUANTITY_BELOW_EXCHANGE_MINIMUM',

            'available_balance':
                unit_14_amount(available),

            'affordable_quantity':
                unit_14_amount(executable),

            'attempted': False,

            'exchange_write': False
        }

    result = unit_14_execute_action(
        cycle_id,
        action,
        symbol,
        side,
        executable,
        is_close=False,
        target_quantity=target_quantity
    )

    result['progressive_funding'] = {

        key: unit_14_amount(value)

        for key, value in funding.items()
    }

    return result


# ============================================================
# PROGRESSIVE CLOSE EXECUTOR
# NO AVAILABLE BALANCE REQUIREMENT FOR CLOSING
# ============================================================

def unit_14_execute_progressive_close(
    cycle_id,
    action,
    symbol,
    side,
    target_quantity,
    quantity_step,
    minimum_quantity
):

    D = unit_14_v3_D

    target_quantity = D(target_quantity)

    unit_14_stage_target(
        cycle_id,
        action,
        target_quantity
    )

    previous = unit_14_stage_reconcile_order(
        cycle_id,
        action
    )

    if previous.get('pending'):

        previous = unit_14_refresh_action(
            cycle_id,
            action,
            symbol
        )

    outstanding = D(
        previous.get(
            'executable_quantity',
            '0'
        )
    )

    position = unit_14_v3_position(side)

    current_size = (
        D(position['size'])
        if position is not None
        else D(0)
    )

    executable = unit_14_v3_floor(

        min(
            outstanding,
            current_size
        ),

        quantity_step
    )

    if executable < D(minimum_quantity):

        return {

            **previous,

            'status':
                'TARGET_EXECUTED'
                if previous.get('complete')
                else 'NO_EXECUTABLE_CLOSE_QUANTITY',

            'current_position_quantity':
                unit_14_amount(current_size),

            'executable_close_quantity':
                unit_14_amount(executable),

            'attempted': False,

            'exchange_write': False
        }

    return unit_14_execute_action(
        cycle_id,
        action,
        symbol,
        side,
        executable,
        is_close=True,
        target_quantity=target_quantity
    )


# ============================================================
# STAGE PAIR ACCOUNTING
# ============================================================

def unit_14_confirmed_quantity(
    orders,
    action
):

    return Decimal(
        str(
            orders.get(
                action,
                {}
            ).get(
                'confirmed_filled',
                '0'
            )
        )
    )


def unit_14_read_pair(
    cycle_id,
    stage
):

    close_action, open_action = (
        unit_14_pair_actions(stage)
    )

    return {

        close_action:
            unit_14_stage_reconcile_order(
                cycle_id,
                close_action
            ),

        open_action:
            unit_14_stage_reconcile_order(
                cycle_id,
                open_action
            )
    }


def unit_14_pair_complete(
    orders,
    stage
):

    close_action, open_action = (
        unit_14_pair_actions(stage)
    )

    return bool(

        orders.get(
            close_action,
            {}
        ).get('complete')

        and

        orders.get(
            open_action,
            {}
        ).get('complete')
    )


def unit_14_pair_started(
    orders,
    stage
):

    return any(

        bool(
            orders.get(
                action,
                {}
            ).get('attempts')
        )

        for action in unit_14_pair_actions(stage)
    )


def unit_14_finalize_flat_cycle(cycle_id):

    cycle = unit_14_stage_read(cycle_id)

    if cycle is None:

        return {

            'status': 'CYCLE_NOT_FOUND',

            'terminated': False
        }

    positions = unit_14_v3_positions()

    if positions:

        return {

            'status': 'POSITIONS_ACTIVE',

            'terminated': False
        }

    unit_14_set_cycle_stage(
        cycle_id,
        'EXCHANGE_FLAT',
        'CLOSED'
    )

    return {

        'status': 'CYCLE_TERMINATED',

        'cycle_id': cycle_id,

        'terminated': True,

        'state': 'CLOSED',

        'exchange_write': False
    }


# ============================================================
# END UNIT 14 V7
# PART 2 OF 5
# PART 3 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# COMPLETE UNIT 14 V7
# PART 3 OF 5
# HEDGE, RECOVERY AND BACKUP EXECUTION
# ZERO INDENTATION
# ============================================================

def unit_14_collect_event(events, result):
    if result.get('attempted'):
        events.append(result)
    return result


def unit_14_activate_stage(cycle_id, stage):
    unit_14_state_set(
        cycle_id,
        stage + '_ACTIVATED',
        True
    )
    print(
        'UNIT 14 STAGE ACTIVATED =',
        stage,
        flush=True
    )


def unit_14_stage_activated(cycle_id, stage):
    return bool(
        unit_14_state_get(
            cycle_id,
            stage + '_ACTIVATED',
            False
        )
    )


def unit_14_action_completed(cycle_id, action):
    target = unit_14_stage_target(
        cycle_id,
        action
    )

    if target is None:
        return False

    result = unit_14_stage_reconcile_order(
        cycle_id,
        action
    )

    confirmed = Decimal(
        result['confirmed_filled']
    )

    return confirmed >= target


def unit_14_stage_completed(cycle_id, stage):
    close_action, open_action = (
        unit_14_pair_actions(stage)
    )

    return (
        unit_14_action_completed(
            cycle_id,
            close_action
        )
        and unit_14_action_completed(
            cycle_id,
            open_action
        )
    )


def unit_14_action_filled(cycle_id, action):
    result = unit_14_stage_reconcile_order(
        cycle_id,
        action
    )
    return Decimal(result['confirmed_filled'])


def unit_14_action_outstanding(cycle_id, action):
    result = unit_14_stage_reconcile_order(
        cycle_id,
        action
    )
    return Decimal(result['remaining_quantity'])


def unit_14_action_executable(cycle_id, action):
    result = unit_14_stage_reconcile_order(
        cycle_id,
        action
    )
    return Decimal(result['executable_quantity'])


def unit_14_stage_sides(original_side, stage):
    opposite = unit_14_opposite_side(
        original_side
    )

    if stage in ('H1', 'H2'):
        return original_side, opposite

    return opposite, original_side


def unit_14_current_side_quantity(side):

    position = unit_14_v3_position(side)

    if position is None:
        return Decimal('0')

    return Decimal(str(position['size']))


# ============================================================
# INITIAL HEDGE QUANTITY DISTRIBUTION
# ============================================================

def unit_14_initialize_hedge_targets(
    cycle,
    config
):

    cycle_id = cycle['cycle_id']

    precision = unit_14_contract_details(
        config
    )

    quantities = unit_14_symmetrical_quantities(
        cycle['original_quantity'],
        precision['step']
    )

    h1 = quantities['h1_quantity']

    h2 = quantities['h2_quantity']

    for action in ('H1-C', 'H1-H'):
        unit_14_stage_target(
            cycle_id,
            action,
            h1
        )

    for action in ('H2-C', 'H2-H'):
        unit_14_stage_target(
            cycle_id,
            action,
            h2
        )

    return quantities


# ============================================================
# UNIT 13 CONFIRMED TRANSACTION SYNCHRONIZATION
# ============================================================

def unit_14_sync_tp_transactions(
    cycle,
    unit_13_result
):

    cycle_id = cycle['cycle_id']

    symbol = cycle['symbol']

    known_cycles = set(
        unit_14_state_get(
            cycle_id,
            'ASSOCIATED_POSITION_CYCLES',
            [cycle_id]
        )
    )

    recorded = []

    for transaction in unit_14_tp_transactions(
        unit_13_result
    ):

        if (
            str(
                transaction.get('symbol')
                or ''
            ).upper()
            != symbol.upper()
        ):
            continue

        transaction_cycle = (
            transaction.get('parent_cycle_id')
            or transaction.get('cycle_id')
        )

        if transaction_cycle not in known_cycles:
            continue

        normalized = dict(transaction)

        normalized['confirmed_filled'] = (
            transaction.get('confirmed_filled')
            or transaction.get('filled_quantity')
            or transaction.get('confirmed_quantity')
            or transaction.get('executedQty')
            or '0'
        )

        normalized['action'] = (
            transaction.get('action')
            or transaction.get('stage')
            or 'TP-C'
        )

        if unit_14_record_external_transaction(
            cycle_id,
            normalized
        ):
            recorded.append(normalized)

    return recorded


def unit_14_associate_position(
    cycle_id,
    position
):

    if position is None:
        return

    position_cycle = unit_14_v3_trade_key(
        position
    )

    known = unit_14_state_get(
        cycle_id,
        'ASSOCIATED_POSITION_CYCLES',
        [cycle_id]
    )

    if position_cycle not in known:

        known.append(position_cycle)

        unit_14_state_set(
            cycle_id,
            'ASSOCIATED_POSITION_CYCLES',
            known
        )


def unit_14_external_close_total(
    cycle_id,
    side
):

    return sum(
        (
            Decimal(row['quantity'])

            for row in unit_14_external_transactions(
                cycle_id
            )

            if row['position_side'] == side
        ),
        Decimal('0')
    )


# ============================================================
# ACTUAL HEDGE CYCLE DISTRIBUTION
# ============================================================

def unit_14_cycle_distribution(cycle):

    D = unit_14_v3_D

    cycle_id = cycle['cycle_id']

    original = cycle['original_side']

    opposite = unit_14_opposite_side(
        original
    )

    baseline = D(
        cycle['original_quantity']
    )

    fills = {
        action: unit_14_action_filled(
            cycle_id,
            action
        )
        for action in UNIT14_HEDGE_ACTIONS
    }

    backup_quantity = sum(
        (
            unit_14_action_filled(
                cycle_id,
                action
            )
            for action in UNIT14_BACKUP_ACTIONS
        ),
        D(0)
    )

    original_tp = unit_14_external_close_total(
        cycle_id,
        original
    )

    opposite_tp = unit_14_external_close_total(
        cycle_id,
        opposite
    )

    original_quantity = (
        baseline
        - fills['H1-C']
        - fills['H2-C']
        + fills['R1-O']
        + fills['R2-O']
        + backup_quantity
        - original_tp
    )

    opposite_quantity = (
        fills['H1-H']
        + fills['H2-H']
        - fills['R1-C']
        - fills['R2-C']
        - opposite_tp
    )

    return {
        'original_side': original,
        'opposite_side': opposite,
        'baseline_quantity': baseline,
        'original_quantity':
            max(D(0), original_quantity),
        'opposite_quantity':
            max(D(0), opposite_quantity),
        'original_tp_closed': original_tp,
        'opposite_tp_closed': opposite_tp,
        'backup_quantity': backup_quantity,
        'fills': fills
    }


def unit_14_remaining_cycle_quantity(cycle):

    distribution = unit_14_cycle_distribution(
        cycle
    )

    return max(
        Decimal('0'),
        distribution['baseline_quantity']
        - distribution['original_tp_closed']
        - distribution['opposite_tp_closed']
    )


# ============================================================
# DYNAMIC RECOVERY QUANTITY TARGETS
# ============================================================

def unit_14_prepare_recovery_targets(
    cycle,
    config,
    stage,
    direct=False
):

    D = unit_14_v3_D

    cycle_id = cycle['cycle_id']

    precision = unit_14_contract_details(
        config
    )

    step = precision['step']

    original = cycle['original_side']

    opposite = unit_14_opposite_side(
        original
    )

    distribution = unit_14_cycle_distribution(
        cycle
    )

    remaining_total = (
        unit_14_remaining_cycle_quantity(
            cycle
        )
    )

    quantities = unit_14_symmetrical_quantities(
        remaining_total,
        step
    )

    if direct or stage == 'R2':

        desired_original = remaining_total

        desired_opposite = D(0)

    else:

        desired_original = quantities[
            'h2_quantity'
        ]

        desired_opposite = quantities[
            'h1_quantity'
        ]

    current_original = distribution[
        'original_quantity'
    ]

    current_opposite = distribution[
        'opposite_quantity'
    ]

    actual_original = (
        unit_14_current_side_quantity(
            original
        )
    )

    actual_opposite = (
        unit_14_current_side_quantity(
            opposite
        )
    )

    close_action, open_action = (
        unit_14_pair_actions(stage)
    )

    closed = unit_14_action_filled(
        cycle_id,
        close_action
    )

    opened = unit_14_action_filled(
        cycle_id,
        open_action
    )

    close_remaining = max(
        D(0),
        current_opposite
        - desired_opposite
    )

    close_remaining = min(
        close_remaining,
        actual_opposite
    )

    open_remaining = max(
        D(0),
        desired_original
        - current_original
    )

    close_target = (
        closed
        + unit_14_v3_floor(
            close_remaining,
            step
        )
    )

    open_target = (
        opened
        + unit_14_v3_floor(
            open_remaining,
            step
        )
    )

    unit_14_update_stage_target(
        cycle_id,
        close_action,
        close_target
    )

    unit_14_update_stage_target(
        cycle_id,
        open_action,
        open_target
    )

    print(
        'UNIT 14 RECOVERY DISTRIBUTION',
        'STAGE =', stage,
        'ACTUAL ORIGINAL =', actual_original,
        'ACTUAL OPPOSITE =', actual_opposite,
        'DESIRED ORIGINAL =', desired_original,
        'DESIRED OPPOSITE =', desired_opposite,
        'CLOSE TARGET =', close_target,
        'OPEN TARGET =', open_target,
        flush=True
    )

    return {
        'close_target': close_target,
        'open_target': open_target,
        'desired_original': desired_original,
        'desired_opposite': desired_opposite,
        'direct_recovery': direct
    }


def unit_14_adjust_hedge_targets(
    cycle,
    config,
    stage
):

    D = unit_14_v3_D

    cycle_id = cycle['cycle_id']

    precision = unit_14_contract_details(
        config
    )

    remaining = unit_14_remaining_cycle_quantity(
        cycle
    )

    quantities = unit_14_symmetrical_quantities(
        remaining,
        precision['step']
    )

    target = (
        quantities['h1_quantity']
        if stage == 'H1'
        else quantities['h2_quantity']
    )

    close_action, open_action = (
        unit_14_pair_actions(stage)
    )

    closed = unit_14_action_filled(
        cycle_id,
        close_action
    )

    opened = unit_14_action_filled(
        cycle_id,
        open_action
    )

    actual_original = (
        unit_14_current_side_quantity(
            cycle['original_side']
        )
    )

    target = max(
        closed,
        opened,
        min(
            target,
            closed + actual_original
        )
    )

    unit_14_update_stage_target(
        cycle_id,
        close_action,
        target
    )

    unit_14_update_stage_target(
        cycle_id,
        open_action,
        target
    )

    return target


# ============================================================
# INDEPENDENT HEDGE AND RECOVERY OPENING
# ============================================================

def unit_14_pair_open(
    cycle,
    config,
    action,
    side,
    mark,
    events
):

    cycle_id = cycle['cycle_id']

    precision = unit_14_contract_details(
        config
    )

    position = unit_14_v3_position(side)

    fallback = (
        position.get('leverage')
        if position is not None
        else unit_14_state_get(
            cycle_id,
            'ORIGINAL_LEVERAGE',
            None
        )
    )

    leverage = unit_14_opening_leverage(
        config,
        side,
        fallback
    )

    target = unit_14_stage_target(
        cycle_id,
        action
    )

    if target is None or target <= 0:

        return {
            'action': action,
            'status': 'ZERO_TARGET',
            'attempted': False,
            'exchange_write': False
        }

    result = unit_14_execute_progressive_open(
        cycle_id,
        action,
        cycle['symbol'],
        side,
        target,
        mark,
        leverage,
        precision['step'],
        precision['minimum'],
        precision['multiplier']
    )

    unit_14_collect_event(
        events,
        result
    )

    if Decimal(
        result.get(
            'attempt_confirmed_filled',
            '0'
        )
    ) > 0:

        unit_14_associate_position(
            cycle_id,
            unit_14_v3_position(side)
        )

    return result


# ============================================================
# INDEPENDENT HEDGE AND RECOVERY CLOSING
# ============================================================

def unit_14_pair_close(
    cycle,
    config,
    action,
    side,
    quantity,
    events
):

    D = unit_14_v3_D

    cycle_id = cycle['cycle_id']

    precision = unit_14_contract_details(
        config
    )

    target = unit_14_stage_target(
        cycle_id,
        action
    )

    if target is None:

        return {
            'action': action,
            'status': 'ZERO_TARGET',
            'attempted': False,
            'exchange_write': False
        }

    quantity = unit_14_v3_floor(
        min(
            D(quantity),
            unit_14_action_executable(
                cycle_id,
                action
            ),
            unit_14_current_side_quantity(side)
        ),
        precision['step']
    )

    if quantity < precision['minimum']:

        return {
            'action': action,
            'status': 'NO_EXECUTABLE_QUANTITY',
            'attempted': False,
            'exchange_write': False
        }

    result = unit_14_execute_action(
        cycle_id,
        action,
        cycle['symbol'],
        side,
        quantity,
        is_close=True,
        target_quantity=target
    )

    unit_14_collect_event(
        events,
        result
    )

    return result


# ============================================================
# COMPLETE H1, H2, R1 AND R2 EXECUTION PAIRS
# ============================================================

def unit_14_stage_execute_pair(
    cycle,
    config,
    stage,
    mark,
    direct=False
):

    if not unit_14_hedge_stage_enabled(
        stage,
        config
    ):

        return {
            "stage": stage,
            "status": stage + "_MONITORING_BY_RENDER",
            "complete": False,
            "execution_events": [],
            "exchange_write": False,
        }
    D = unit_14_v3_D

    cycle_id = cycle['cycle_id']

    events = []

    precision = unit_14_contract_details(
        config
    )

    close_action, open_action = (
        unit_14_pair_actions(stage)
    )

    close_side, open_side = (
        unit_14_stage_sides(
            cycle['original_side'],
            stage
        )
    )

    unit_14_activate_stage(
        cycle_id,
        stage
    )

    if stage in ('H1', 'H2'):

        unit_14_adjust_hedge_targets(
            cycle,
            config,
            stage
        )

    else:

        unit_14_prepare_recovery_targets(
            cycle,
            config,
            stage,
            direct=direct
        )

    opening = unit_14_pair_open(
        cycle,
        config,
        open_action,
        open_side,
        mark,
        events
    )

    opened = unit_14_action_filled(
        cycle_id,
        open_action
    )

    closed = unit_14_action_filled(
        cycle_id,
        close_action
    )

    close_target = unit_14_stage_target(
        cycle_id,
        close_action
    )

    open_target = unit_14_stage_target(
        cycle_id,
        open_action
    )

    matched_close = max(
        D(0),
        opened - closed
    )

    close_only_requirement = max(
        D(0),
        close_target - open_target
    )

    matched_close = max(
        D(0),
        opened
        + close_only_requirement
        - closed
    )

    if matched_close > 0:

        unit_14_pair_close(
            cycle,
            config,
            close_action,
            close_side,
            matched_close,
            events
        )

    close_remaining = unit_14_action_executable(
        cycle_id,
        close_action
    )

    open_remaining = unit_14_action_executable(
        cycle_id,
        open_action
    )

    insufficient_funding = (
        opening.get('status')
        == 'AVAILABLE_QUANTITY_BELOW_EXCHANGE_MINIMUM'
    )

    if (
        insufficient_funding
        and close_remaining > 0
        and open_remaining > 0
    ):

        release_quantity = min(
            close_remaining,
            open_remaining,
            unit_14_current_side_quantity(
                close_side
            ),
            max(
                precision['minimum'],
                precision['step']
            )
        )

        unit_14_pair_close(
            cycle,
            config,
            close_action,
            close_side,
            release_quantity,
            events
        )

    if unit_14_action_executable(
        cycle_id,
        open_action
    ) > 0:

        unit_14_pair_open(
            cycle,
            config,
            open_action,
            open_side,
            mark,
            events
        )

    opened = unit_14_action_filled(
        cycle_id,
        open_action
    )

    closed = unit_14_action_filled(
        cycle_id,
        close_action
    )

    final_close = max(
        D(0),
        opened
        + close_only_requirement
        - closed
    )

    if final_close > 0:

        unit_14_pair_close(
            cycle,
            config,
            close_action,
            close_side,
            final_close,
            events
        )

    complete = unit_14_stage_completed(
        cycle_id,
        stage
    )

    closed = unit_14_action_filled(
        cycle_id,
        close_action
    )

    opened = unit_14_action_filled(
        cycle_id,
        open_action
    )

    status = (
        stage + '_COMPLETED'
        if complete
        else stage + '_IN_PROGRESS'
    )

    unit_14_set_cycle_stage(
        cycle_id,
        status
    )

    if complete:

        unit_14_state_set(
            cycle_id,
            stage + '_COMPLETED',
            True
        )

    print(
        'UNIT 14 STAGE =', stage,
        'CLOSE TARGET =', close_target,
        'OPEN TARGET =', open_target,
        'CLOSED =', closed,
        'OPENED =', opened,
        'COMPLETE =', complete,
        flush=True
    )

    return {
        'stage': stage,
        'status': status,
        'complete': complete,
        'direct_recovery': direct,
        'close_side': close_side,
        'open_side': open_side,
        'closed_quantity':
            unit_14_amount(closed),
        'opened_quantity':
            unit_14_amount(opened),
        'close_target':
            unit_14_amount(close_target),
        'open_target':
            unit_14_amount(open_target),
        'execution_events': events,
        'exchange_write': any(
            event.get('exchange_write', False)
            for event in events
        )
    }


# ============================================================
# INHERITED POSITION CYCLE INITIALIZATION
# ============================================================

def unit_14_initialize_position_cycle(
    config,
    position,
    mark,
    atr
):

    details = unit_14_position_details(
        position
    )

    cycle_id = details['cycle_id']

    unit_14_stage_create_cycle(
        cycle_id,
        details['symbol'],
        details['side'],
        details['size'],
        details['entry'],
        atr
    )

    cycle = unit_14_stage_read(cycle_id)

    if unit_14_state_get(
        cycle_id,
        'ADVERSE_PEAK'
    ) is None:

        peak = unit_14_update_adverse_peak(
            details['side'],
            details['entry'],
            mark
        )

        unit_14_state_set(
            cycle_id,
            'ADVERSE_PEAK',
            unit_14_amount(peak)
        )

    unit_14_state_set(
        cycle_id,
        'ORIGINAL_LEVERAGE',
        unit_14_amount(
            details['leverage']
        )
    )

    unit_14_associate_position(
        cycle_id,
        position
    )

    unit_14_initialize_hedge_targets(
        cycle,
        config
    )

    return cycle


# ============================================================
# CONTINUOUS DYNAMIC ATR UPDATE
# ============================================================

def unit_14_cycle_atr(
    cycle,
    mark,
    atr
):

    cycle_id = cycle['cycle_id']

    previous_peak = unit_14_state_get(
        cycle_id,
        'ADVERSE_PEAK',
        cycle['original_entry']
    )

    peak = unit_14_update_adverse_peak(
        cycle['original_side'],
        previous_peak,
        mark
    )

    unit_14_state_set(
        cycle_id,
        'ADVERSE_PEAK',
        unit_14_amount(peak)
    )

    references = unit_14_atr_references(
        cycle['original_side'],
        cycle['original_entry'],
        peak,
        mark,
        atr
    )

    print(
        'UNIT 14 DYNAMIC ATR =',
        atr,
        flush=True
    )

    print(
        'UNIT 14 ORIGINAL ENTRY =',
        cycle['original_entry'],
        flush=True
    )

    print(
        'UNIT 14 ADVERSE PEAK =',
        peak,
        flush=True
    )

    print(
        'UNIT 14 MARK PRICE =',
        format(references['mark'], 'f'),
        flush=True
    )
    print(
        'UNIT 14 ADVERSE ATR INDEX =',
        references['adverse_atr'],
        flush=True
    )

    print(
        'UNIT 14 RECOVERY ATR INDEX =',
        references['recovery_atr'],
        flush=True
    )

    for stage in ('h1', 'h2', 'r1', 'r2'):

        print(
            'UNIT 14',
            stage.upper(),
            'ATR THRESHOLD =',
            references[stage + '_threshold'],
            'TRIGGER =',
            references[stage + '_price'],
            'REACHED =',
            references[stage + '_reached'],
            flush=True
        )

    return references


# ============================================================
# PROGRESSIVE BACKUP MARGIN
# ============================================================

def unit_14_backup_margin_available(
    config,
    available,
    mark,
    exposure_cap_percent
):

    D = unit_14_v3_D

    precision = unit_14_contract_details(
        config
    )

    used_margin = D(0)

    for position in (
        unit_14_v3_positions().values()
    ):

        used_margin += unit_14_required_margin(
            position['size'],
            mark,
            position['leverage'],
            precision['multiplier']
        )

    available = D(available)

    estimated_equity = (
        available + used_margin
    )

    permitted_margin = (
        estimated_equity
        * D(exposure_cap_percent)
        / D(100)
    )

    remaining_cap = max(
        D(0),
        permitted_margin - used_margin
    )

    return min(
        available,
        remaining_cap
    )


# ============================================================
# INDEPENDENT BACKUP EXECUTION
# ============================================================

def unit_14_execute_backup(
    cycle,
    config,
    action,
    mark
):

    D = unit_14_v3_D

    cycle_id = cycle['cycle_id']

    side = cycle['original_side']

    settings = unit_14_backup_configuration(
        config
    )

    precision = unit_14_contract_details(
        config
    )

    result = {
        'action': action,
        'stage': action,
        'status': 'BACKUP_MONITORING',
        'attempted': False,
        'exchange_write': False,
        'complete': False,
        'backup_trigger_reached': False
    }

    if not settings['enabled']:

        result['status'] = (
            'BACKUP_DISABLED_BY_RENDER'
        )

        return result

    position = unit_14_v3_position(side)

    if position is None:

        result['status'] = (
            'NO_ORIGINAL_POSITION_FOR_BACKUP'
        )

        return result

    details = unit_14_position_details(
        position
    )

    trigger, reached = unit_14_v3_trigger(
        side,
        details['liquidation'],
        mark,
        settings['buffer_percent']
    )

    result['backup_trigger'] = (
        unit_14_amount(trigger)
    )

    result['backup_trigger_reached'] = reached

    activated = unit_14_stage_activated(
        cycle_id,
        action
    )

    if not reached and not activated:
        return result

    unit_14_activate_stage(
        cycle_id,
        action
    )

    leverage = unit_14_opening_leverage(
        config,
        side,
        details['leverage']
    )

    available = unit_14_v3_balance()

    target = unit_14_stage_target(
        cycle_id,
        action
    )

    if target is None:

        target = unit_14_balance_quantity(
            available,
            settings['margin_percent'],
            mark,
            leverage,
            precision['step'],
            precision['multiplier']
        )

        if target < precision['minimum']:

            result['status'] = (
                'BACKUP_ALLOCATION_BELOW_EXCHANGE_MINIMUM'
            )

            return result

        unit_14_stage_target(
            cycle_id,
            action,
            target
        )

    accounting = unit_14_refresh_action(
        cycle_id,
        action,
        cycle['symbol']
    )

    outstanding = D(
        accounting['executable_quantity']
    )

    if unit_14_action_completed(
        cycle_id,
        action
    ):

        result.update({
            'status': action + '_COMPLETED',
            'complete': True
        })

        return result

    affordable_margin = (
        unit_14_backup_margin_available(
            config,
            available,
            mark,
            settings['exposure_cap_percent']
        )
    )

    funding = unit_14_affordable_quantity(
        affordable_margin,
        outstanding,
        mark,
        leverage,
        precision['step'],
        precision['multiplier']
    )

    executable = funding['executable']

    result.update({
        'target_quantity':
            unit_14_amount(target),

        'available_balance':
            unit_14_amount(available),

        'affordable_quantity':
            unit_14_amount(executable)
    })

    if executable < precision['minimum']:

        result['status'] = (
            'BACKUP_OUTSTANDING_QUANTITY'
        )

        return result

    execution = unit_14_execute_action(
        cycle_id,
        action,
        cycle['symbol'],
        side,
        executable,
        is_close=False,
        target_quantity=target
    )

    result.update(execution)

    result['complete'] = (
        unit_14_action_completed(
            cycle_id,
            action
        )
    )

    result['status'] = (
        action + '_COMPLETED'
        if result['complete']
        else action + '_IN_PROGRESS'
    )

    print(
        'UNIT 14 BACKUP =', action,
        'TARGET =', target,
        'EXECUTABLE =', executable,
        'COMPLETE =', result['complete'],
        flush=True
    )

    return result


# ============================================================
# PROGRESSIVE B1-B5 SEQUENCE
# ============================================================

def unit_14_execute_backups(
    cycle,
    config,
    mark
):

    cycle_id = cycle['cycle_id']

    events = []

    completed = []

    next_stage = None

    latest = {}

    maximum = max(
        0,
        min(
            5,
            int(
                config.get(
                    'strategy',
                    {}
                ).get(
                    'max_backups',
                    5
                )
            )
        )
    )

    for action in UNIT14_BACKUP_ACTIONS[:maximum]:

        if unit_14_action_completed(
            cycle_id,
            action
        ):

            completed.append(action)

            continue

        next_stage = action

        latest = unit_14_execute_backup(
            cycle,
            config,
            action,
            mark
        )

        unit_14_collect_event(
            events,
            latest
        )

        if latest.get('complete'):

            completed.append(action)

            next_stage = None

            continue

        break

    status = (
        'ALL_BACKUPS_COMPLETED'
        if len(completed) == maximum
        else latest.get(
            'status',
            'BACKUP_MONITORING'
        )
    )

    return {
        'status': status,
        'backups_filled': len(completed),
        'completed_backups': completed,
        'backup_next_stage': next_stage,
        'backup_trigger_reached':
            latest.get(
                'backup_trigger_reached',
                False
            ),
        'backup_execution_attempted':
            bool(events),
        'backup_execution_completed':
            any(
                event.get('complete', False)
                for event in events
            ),
        'execution_events':
            events,
        'exchange_write':
            any(
                event.get('exchange_write', False)
                for event in events
            )
    }


# ============================================================
# REPEATABLE HEDGE CYCLES
# NO FIXED MAXIMUM HEDGE CYCLE COUNT
# ============================================================

def unit_14_restart_hedge_sequence(
    cycle,
    config,
    mark,
    atr
):

    previous_id = cycle['cycle_id']

    original = cycle['original_side']

    opposite = unit_14_opposite_side(
        original
    )

    positions = unit_14_v3_positions()

    position = positions.get(original)

    if position is None:
        return None

    details = unit_14_position_details(
        position
    )

    quantity = details['size']

    if quantity <= 0:
        return None

    if unit_14_cycle_distribution(
        cycle
    )['opposite_quantity'] > 0:

        return None

    sequence_id = uuid.uuid4().hex

    unit_14_stage_create_cycle(
        sequence_id,
        cycle['symbol'],
        original,
        quantity,
        details['entry'],
        atr
    )

    new_cycle = unit_14_stage_read(
        sequence_id
    )

    unit_14_state_set(
        sequence_id,
        'PREVIOUS_HEDGE_SEQUENCE',
        previous_id
    )

    unit_14_associate_position(
        sequence_id,
        position
    )

    unit_14_state_set(
        sequence_id,
        'ORIGINAL_LEVERAGE',
        unit_14_amount(
            details['leverage']
        )
    )

    peak = unit_14_update_adverse_peak(
        original,
        details['entry'],
        mark
    )

    unit_14_state_set(
        sequence_id,
        'ADVERSE_PEAK',
        unit_14_amount(peak)
    )

    unit_14_initialize_hedge_targets(
        new_cycle,
        config
    )

    unit_14_set_cycle_stage(
        previous_id,
        'HEDGE_SEQUENCE_RESTORED',
        'CLOSED'
    )

    print(
        'UNIT 14 NEW HEDGE SEQUENCE =',
        sequence_id,
        'PREVIOUS SEQUENCE =',
        previous_id,
        'QUANTITY =',
        quantity,
        flush=True
    )

    return new_cycle


# ============================================================
# H1-H2-R1-R2 AND BACKUP EXECUTION DISPATCH
# ============================================================

def unit_14_stage_dispatch(
    cycle,
    config,
    unit_13_result,
    mark,
    atr
):

    cycle_id = cycle["cycle_id"]
    original = cycle["original_side"]

    events = []
    processed = []
    stage_results = []

    combined_h1_h2 = False
    combined_r1_r2 = False

    status = "HEDGE_MONITORING"

    unit_14_stage_reconcile_cycle(cycle_id)

    unit_14_sync_tp_transactions(
        cycle, unit_13_result
    )

    references = unit_14_cycle_atr(
        cycle, mark, atr
    )

    position = unit_14_v3_position(original)

    tp_result = (
        unit_14_current_tp_result(
            unit_13_result, position
        )
        if position else {}
    )

    tp1_completed = bool(
        tp_result.get("tp1_completed")
    )

    def enabled(stage):

        return unit_14_hedge_stage_enabled(
            stage, config
        )

    def execute(stage, direct=False):

        nonlocal status, direct_recovery

        if not enabled(stage):

            status = stage + "_MONITORING_BY_RENDER"

            return False

        if stage == "R1" and direct:

            direct_recovery = True

            unit_14_state_set(
                cycle_id,
                "DIRECT_R1_RECOVERY",
                True
            )

        result = unit_14_stage_execute_pair(
            cycle,
            config,
            stage,
            mark,
            direct=direct
        )

        processed.append(stage)
        stage_results.append(result)

        events.extend(
            result.get("execution_events", [])
        )

        status = result["status"]

        return result["complete"]

    h1_done = unit_14_stage_completed(cycle_id, "H1")
    h2_done = unit_14_stage_completed(cycle_id, "H2")
    r1_done = unit_14_stage_completed(cycle_id, "R1")
    r2_done = unit_14_stage_completed(cycle_id, "R2")

    direct_recovery = bool(
        unit_14_state_get(
            cycle_id,
            "DIRECT_R1_RECOVERY",
            False
        )
    )

    h1_active = unit_14_stage_activated(cycle_id, "H1")
    h2_active = unit_14_stage_activated(cycle_id, "H2")
    r1_active = unit_14_stage_activated(cycle_id, "R1")
    r2_active = unit_14_stage_activated(cycle_id, "R2")

    # PERSIST ACTUAL SAMPLED CROSSINGS
    try:
        peak_index = (
            references["entry"] - references["peak"]
            if original == "LONG"
            else references["peak"] - references["entry"]
        ) / references["atr"]

        history = unit_14_state_get(
            cycle_id,
            "ATR_CROSSING_OBSERVATIONS_V1",
            {}
        ) or {}

        stage_states = {
            "H1": (h1_active, h1_done),
            "H2": (h2_active, h2_done),
            "R1": (r1_active, r1_done),
            "R2": (r2_active, r2_done),
        }

        changed = False

        for stage, (active, done) in stage_states.items():
            key = stage.lower()

            reached = bool(
                references[key + "_reached"]
            )

            if reached:
                history[stage] = {
                    "time_ms": int(time.time() * 1000),
                    "mark": str(references["mark"]),
                    "atr": str(references["atr"]),
                    "threshold": str(
                        references[key + "_threshold"]
                    ),
                    "index": str(
                        references["adverse_atr"]
                        if stage in ("H1", "H2")
                        else references["recovery_atr"]
                    ),
                    "enabled": enabled(stage),
                    "activated": active,
                    "completed": done,
                    "tp1_completed": tp1_completed,
                }

                changed = True

            print(
                "UNIT 14 CROSSING", stage,
                "CURRENT =", reached,
                "ENABLED =", enabled(stage),
                "ACTIVATED =", active,
                "COMPLETED =", done,
                "LAST_OBSERVED =", history.get(stage),
                flush=True,
            )

        if changed:
            unit_14_state_set(
                cycle_id,
                "ATR_CROSSING_OBSERVATIONS_V1",
                history
            )

        print(
            "UNIT 14 PEAK INDEX AT CURRENT ATR =",
            peak_index,
            "TP1 COMPLETED =", tp1_completed,
            flush=True,
        )

    except Exception as exc:
        print(
            "UNIT 14 CROSSING LOG ERROR =",
            str(exc),
            flush=True,
        )
    # RESTART AFTER DIRECT R1

    if (
        enabled("H1")
        and direct_recovery
        and r1_done
        and references["h1_reached"]
        and not tp1_completed
    ):

        new_cycle = unit_14_restart_hedge_sequence(
            cycle, config, mark, atr
        )

        if new_cycle is not None:

            return unit_14_stage_dispatch(
                new_cycle,
                config,
                unit_13_result,
                mark,
                atr
            )

    backup_result = {}

    # V7 RESTART AFTER COMPLETED R2

    if r2_done:

        restored = unit_14_state_get(
            cycle_id,
            "R2_RESTORED_MARK"
        )

        if restored is None:

            unit_14_state_set(
                cycle_id,
                "R2_RESTORED_MARK",
                unit_14_amount(mark)
            )

        elif (
            enabled("H1")
            and position
            and not tp1_completed
            and not any(
                unit_14_stage_activated(
                    cycle_id, action
                )
                for action in UNIT14_BACKUP_ACTIONS
            )
        ):

            settings = unit_14_backup_configuration(
                config
            )

            _, backup_reached = unit_14_v3_trigger(
                original,
                unit_14_position_details(
                    position
                )["liquidation"],
                mark,
                settings["buffer_percent"]
            )

            adverse = (
                Decimal(restored) - mark
                if original == "LONG"
                else mark - Decimal(restored)
            ) / atr

            if (
                adverse >=
                unit_14_atr_thresholds(config)["h1"]
                and not backup_reached
            ):

                new_cycle = (
                    unit_14_restart_hedge_sequence(
                        cycle, config, mark, atr
                    )
                )

                if new_cycle is not None:

                    return unit_14_stage_dispatch(
                        new_cycle,
                        config,
                        unit_13_result,
                        mark,
                        atr
                    )

        backup_result = unit_14_execute_backups(
            cycle, config, mark
        )

        events.extend(
            backup_result["execution_events"]
        )

        status = backup_result["status"]

    # ALL HEDGE STAGES MONITORING

    elif not any(
        enabled(stage)
        for stage in ("H1", "H2", "R1", "R2")
    ):

        status = "HEDGE_STAGE_MONITORING_BY_RENDER"

    # DIRECT R1 COMPLETED

    elif direct_recovery and r1_done:

        status = "DIRECT_R1_RESTORED"

    # ACTIVE R2

    elif r2_active:

        execute("R2")

    # ACTIVE R1

    elif r1_active:

        if (
            not direct_recovery
            and references["r2_reached"]
            and enabled("R1")
            and enabled("R2")
        ):

            unit_14_state_set(
                cycle_id,
                "COMBINED_R1_R2_REQUESTED",
                True
            )

        r1_done = execute(
            "R1", direct=direct_recovery
        )

        if (
            r1_done
            and not direct_recovery
            and (
                references["r2_reached"]
                or unit_14_state_get(
                    cycle_id,
                    "COMBINED_R1_R2_REQUESTED",
                    False
                )
            )
        ):

            combined_r1_r2 = enabled("R2")

            execute("R2")

    # H2 COMPLETED

    elif h2_done:

        if references["r1_reached"]:

            if (
                references["r2_reached"]
                and enabled("R1")
                and enabled("R2")
            ):

                unit_14_state_set(
                    cycle_id,
                    "COMBINED_R1_R2_REQUESTED",
                    True
                )

            r1_done = execute("R1")

            if (
                r1_done
                and (
                    references["r2_reached"]
                    or unit_14_state_get(
                        cycle_id,
                        "COMBINED_R1_R2_REQUESTED",
                        False
                    )
                )
            ):

                combined_r1_r2 = enabled("R2")

                execute("R2")

        else:

            status = "H2_RECOVERY_MONITORING"

    # DIRECT R1 AFTER H1

    elif (
        h1_done
        and not h2_active
        and references["r1_reached"]
    ):

        execute("R1", direct=True)

    # ACTIVE H2

    elif h2_active:

        h2_done = execute("H2")

        if h2_done and references["r1_reached"]:

            r1_done = execute("R1")

            if r1_done and references["r2_reached"]:

                combined_r1_r2 = enabled("R2")

                execute("R2")

    # H1 AND COMBINED H1/H2

    elif not h1_done:

        if (
            h1_active
            or (
                references["h1_reached"]
                and not tp1_completed
            )
        ):

            if (
                references["h2_reached"]
                and enabled("H1")
                and enabled("H2")
            ):

                unit_14_state_set(
                    cycle_id,
                    "COMBINED_H1_H2_REQUESTED",
                    True
                )

            h1_done = execute("H1")

            if h1_done:

                if references["r1_reached"]:

                    execute("R1", direct=True)

                elif (
                    references["h2_reached"]
                    or unit_14_state_get(
                        cycle_id,
                        "COMBINED_H1_H2_REQUESTED",
                        False
                    )
                ):

                    combined_h1_h2 = enabled("H2")

                    execute("H2")

        elif tp1_completed:

            status = "POST_TP1_MONITORING"

    # H1 COMPLETED

    elif h1_done:

        if references["h2_reached"]:

            execute("H2")

        else:

            status = "H1_MONITORING"

    # BACKUPS AFTER R2

    final_r2 = unit_14_stage_completed(
        cycle_id, "R2"
    )

    if final_r2 and not backup_result:

        if unit_14_state_get(
            cycle_id,
            "R2_RESTORED_MARK"
        ) is None:

            unit_14_state_set(
                cycle_id,
                "R2_RESTORED_MARK",
                unit_14_amount(mark)
            )

        backup_result = unit_14_execute_backups(
            cycle, config, mark
        )

        events.extend(
            backup_result["execution_events"]
        )

        status = backup_result["status"]

    print(
        "UNIT 14 BACKUP STATUS =",
        backup_result.get("status", "NOT_EVALUATED")
        if final_r2 else "WAITING_R2_COMPLETION",
        "R2 COMPLETED =", final_r2,
        "NEXT BACKUP =", backup_result.get(
            "backup_next_stage"
        ),
        "TRIGGER REACHED =", backup_result.get(
            "backup_trigger_reached"
        ),
        "ATTEMPTED =", backup_result.get(
            "backup_execution_attempted", False
        ),
        "FILLED =", backup_result.get(
            "backups_filled"
        ),
        flush=True,
    )
    # FINAL ACCOUNTING

    result = {

        "cycle_id": cycle_id,
        "symbol": cycle["symbol"],
        "original_side": original,
        "status": status,
        "stage_results": stage_results,
        "stages_processed": processed,
        "execution_events": events,

        "combined_h1_h2_execution": combined_h1_h2,
        "combined_r1_r2_execution": combined_r1_r2,

        "direct_r1_recovery": direct_recovery,

        "h1_completed":
            unit_14_stage_completed(cycle_id, "H1"),

        "h2_completed":
            unit_14_stage_completed(cycle_id, "H2"),

        "r1_completed":
            unit_14_stage_completed(cycle_id, "R1"),

        "r2_completed": final_r2,

        "atr_references": {
            key: (
                unit_14_amount(value)
                if isinstance(value, Decimal)
                else value
            )
            for key, value in references.items()
        },

        "exchange_write": any(
            event.get("exchange_write", False)
            for event in events
        ),
    }

    for key, value in backup_result.items():

        if key not in (
            "execution_events",
            "exchange_write",
            "status"
        ):

            result[key] = value

    print(
        "UNIT 14 STAGES PROCESSED =",
        processed,
        flush=True
    )

    print(
        "UNIT 14 FINAL STAGE STATUS =",
        status,
        flush=True
    )

    print(
        "UNIT 14 COMBINED H1 H2 =",
        combined_h1_h2,
        flush=True
    )

    print(
        "UNIT 14 COMBINED R1 R2 =",
        combined_r1_r2,
        flush=True
    )

    print(
        "UNIT 14 DIRECT R1 RECOVERY =",
        direct_recovery,
        flush=True
    )

    return result

# ============================================================
# NONBLOCKING LOCAL DIAGNOSTICS
# ============================================================

def unit_14_stage_diagnostics():

    D = unit_14_v3_D

    checks = {}

    try:

        quantities = unit_14_symmetrical_quantities(
            D('13'),
            D('0.5')
        )

        assert quantities['h1_quantity'] == D('6.5')

        assert quantities['h2_quantity'] == D('6.5')

        checks['FRACTIONAL_SYMMETRY'] = 'PASS'

    except Exception as exc:

        checks['FRACTIONAL_SYMMETRY'] = str(exc)

    try:

        references = unit_14_atr_references(
            'SHORT',
            D('100'),
            D('104'),
            D('102'),
            D('1')
        )

        assert references['adverse_atr'] == D('2')

        assert references['recovery_atr'] == D('-2')

        thresholds = unit_14_atr_thresholds()

        assert references['h1_reached'] == (
            references['adverse_atr']
            >= thresholds['h1']
        )

        assert references['h2_reached'] == (
            references['adverse_atr']
            >= thresholds['h2']
        )

        assert references['r1_reached'] == (
            references['recovery_atr']
            <= thresholds['r1']
        )

        assert references['r2_reached'] == (
            references['recovery_atr']
            <= thresholds['r2']
        )

        checks['SHORT_SIGNED_ATR'] = 'PASS'

    except Exception as exc:

        checks['SHORT_SIGNED_ATR'] = str(exc)

    try:

        references = unit_14_atr_references(
            'LONG',
            D('100'),
            D('96'),
            D('98'),
            D('1')
        )

        assert references['adverse_atr'] == D('2')

        assert references['recovery_atr'] == D('-2')

        thresholds = unit_14_atr_thresholds()

        assert references['h1_reached'] == (
            references['adverse_atr']
            >= thresholds['h1']
        )

        assert references['h2_reached'] == (
            references['adverse_atr']
            >= thresholds['h2']
        )

        assert references['r1_reached'] == (
            references['recovery_atr']
            <= thresholds['r1']
        )

        assert references['r2_reached'] == (
            references['recovery_atr']
            <= thresholds['r2']
        )

        checks['LONG_SIGNED_ATR'] = 'PASS'

    except Exception as exc:

        checks['LONG_SIGNED_ATR'] = str(exc)

    try:

        funding = unit_14_affordable_quantity(
            D('2'),
            D('6'),
            D('5'),
            D('5'),
            D('1')
        )

        assert funding['executable'] == D('2')

        assert funding['remaining'] == D('4')

        checks['PROGRESSIVE_FUNDING'] = 'PASS'

    except Exception as exc:

        checks['PROGRESSIVE_FUNDING'] = str(exc)

    for name, result in checks.items():

        print(
            'UNIT 14 TEST:',
            name,
            '=',
            result,
            flush=True
        )

    return checks


# ============================================================
# UNIT 13 TP HANDOVER
# ============================================================

def unit_14_v4_tp_handover(unit_13_result):

    D = unit_14_v3_D

    tp1_filled = D(
        unit_13_result.get(
            'tp1_verified_filled_quantity',
            '0'
        )
    )

    tp2_filled = D(
        unit_13_result.get(
            'tp2_verified_filled_quantity',
            '0'
        )
    )

    tp1_completed = bool(
        unit_13_result.get('tp1_completed')
    )

    tp2_completed = bool(
        unit_13_result.get('tp2_completed')
    )

    return {
        'tp1_completed':
            tp1_completed,

        'tp2_completed':
            tp2_completed,

        'tp3_armed':
            bool(
                unit_13_result.get(
                    'tp3_armed',
                    tp1_completed
                    and tp2_completed
                )
            ),

        'tp1_confirmed_filled':
            unit_14_amount(tp1_filled),

        'tp2_confirmed_filled':
            unit_14_amount(tp2_filled)
    }


# ============================================================
# END UNIT 14 V7
# PART 3 OF 5
# PART 4 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# COMPLETE UNIT 14 V7
# PART 4 OF 5
# INDEPENDENT VIRTUAL POSITION PROFIT MANAGEMENT
# ZERO INDENTATION
# ============================================================

def unit_14_atr_breakeven(
    symbol,
    position,
    mark,
    strategy
):

    D = unit_14_v3_D

    details = unit_14_position_details(
        position
    )

    cycle_id = details['cycle_id']

    side = details['side']

    entry = details['entry']

    mark = D(mark)

    atr = unit_14_current_atr()

    fee = D(
        strategy.get(
            'estimated_taker_fee_percent',
            strategy.get(
                'futures_taker_fee_percent',
                '0.08'
            )
        )
    ) / D(100)

    if side == 'LONG':

        breakeven = (
            entry
            * (1 + fee)
            / (1 - fee)
        )

    else:

        breakeven = (
            entry
            * (1 - fee)
            / (1 + fee)
        )

    previous = unit_14_profit_state_get(
        cycle_id,
        'ATR_BE',
        {},
        action='BE-C'
    )

    best = D(
        previous.get(
            'best_mark',
            mark
        )
    )

    previous_stop = D(
        previous.get(
            'stop_price',
            breakeven
        )
    )

    if side == 'LONG':

        best = max(best, mark)

        stop = max(
            previous_stop,
            breakeven,
            best - atr
        )

        reached = mark <= stop

    else:

        best = min(best, mark)

        stop = min(
            previous_stop,
            breakeven,
            best + atr
        )

        reached = mark >= stop

    unit_14_profit_state_set(
        cycle_id,
        'ATR_BE',
        {
            'best_mark':
                unit_14_amount(best),

            'stop_price':
                unit_14_amount(stop)
        },
        action='BE-C'
    )

    print(
        'UNIT 14 BREAKEVEN ENTRY =',
        entry,
        flush=True
    )

    print(
        'UNIT 14 FEE ADJUSTED BE =',
        breakeven,
        flush=True
    )

    print(
        'UNIT 14 BREAKEVEN STOP =',
        stop,
        flush=True
    )

    print(
        'UNIT 14 BREAKEVEN TRIGGERED =',
        reached,
        flush=True
    )

    return {
        'trade_key': cycle_id,
        'breakeven_price':
            unit_14_amount(breakeven),
        'best_mark':
            unit_14_amount(best),
        'stop_price':
            unit_14_amount(stop),
        'atr':
            unit_14_amount(atr),
        'triggered':
            reached
    }


# ============================================================
# INDEPENDENT DYNAMIC TP3 TRAILING
# ============================================================

def unit_14_tp3_persistent_state(
    cycle_id,
    side,
    mark,
    atr,
    trail_ref,
    trail_min,
    trail_max
):

    D = unit_14_v3_D

    mark = D(mark)

    atr = D(atr)

    trail_ref = D(trail_ref)

    trail_min = D(trail_min)

    trail_max = D(trail_max)

    atr_percent = (
        atr / mark * D(100)
    )

    dynamic_percent = min(
        trail_max,
        max(
            trail_min,
            trail_ref,
            atr_percent
        )
    )

    fraction = (
        dynamic_percent / D(100)
    )

    previous = unit_14_profit_state_get(
        cycle_id,
        'TP3_TRAILING',
        {},
        action='TP3-C'
    )

    best = D(
        previous.get(
            'best_mark',
            mark
        )
    )

    if side == 'LONG':

        best = max(best, mark)

        calculated_stop = (
            best * (1 - fraction)
        )

        stop = max(
            calculated_stop,
            D(
                previous.get(
                    'stop_price',
                    calculated_stop
                )
            )
        )

        reached = mark <= stop

    else:

        best = min(best, mark)

        calculated_stop = (
            best * (1 + fraction)
        )

        stop = min(
            calculated_stop,
            D(
                previous.get(
                    'stop_price',
                    calculated_stop
                )
            )
        )

        reached = mark >= stop

    unit_14_profit_state_set(
        cycle_id,
        'TP3_TRAILING',
        {
            'best_mark':
                unit_14_amount(best),

            'stop_price':
                unit_14_amount(stop),

            'trailing_percent':
                unit_14_amount(dynamic_percent)
        },
        action='TP3-C'
    )

    print(
        'UNIT 14 TP3 BEST MARK =',
        best,
        flush=True
    )

    print(
        'UNIT 14 TP3 STOP PRICE =',
        stop,
        flush=True
    )

    print(
        'UNIT 14 TP3 TRAILING PERCENT =',
        dynamic_percent,
        flush=True
    )

    print(
        'UNIT 14 TP3 TRIGGER REACHED =',
        reached,
        flush=True
    )

    return {
        'tp3_armed': True,

        'tp3_best_mark':
            unit_14_amount(best),

        'tp3_stop_price':
            unit_14_amount(stop),

        'tp3_trailing_percent':
            unit_14_amount(dynamic_percent),

        'tp3_trigger_reached':
            reached,

        'tp3_trailing_dynamic':
            True
    }


def unit_14_profit_activate(
    cycle_id,
    action
):

    return unit_14_profit_state_set(
        cycle_id,
        'CLOSE_ACTIVATED',
        True,
        action=action
    )


def unit_14_profit_activated(
    cycle_id,
    action
):

    return bool(
        unit_14_profit_state_get(
            cycle_id,
            'CLOSE_ACTIVATED',
            False,
            action=action
        )
    )


# ============================================================
# INDEPENDENT VIRTUAL REMAINING QUANTITY
# ============================================================

def unit_14_profit_close_target(
    cycle_id,
    action,
    side,
    remaining=None
):

    confirmed = unit_14_action_filled(
        cycle_id,
        action
    )

    if remaining is None:

        remaining = unit_14_current_side_quantity(
            side
        )

    remaining = Decimal(
        str(remaining)
    )

    target = unit_14_stage_target(
        cycle_id,
        action
    )

    if target is None:

        return unit_14_stage_target(
            cycle_id,
            action,
            confirmed + remaining
        )

    return unit_14_update_stage_target(
        cycle_id,
        action,
        min(
            target,
            confirmed + remaining
        )
    )


# ============================================================
# INDEPENDENT BREAKEVEN AND TP3 CLOSE EXECUTOR
# ============================================================

def unit_14_execute_remaining_close(
    cycle_id,
    position,
    action,
    quantity_step,
    minimum_quantity
):

    D = unit_14_v3_D

    symbol = str(
        position['symbol']
    ).upper()

    side = str(
        position['side']
    ).upper()

    current = unit_14_v3_position(side)

    if current is None:

        return {
            'action': action,
            'status': 'POSITION_FLAT',
            'confirmed': False,
            'position_flat': True,
            'execution_attempted': False,
            'attempted': False,
            'exchange_write': False,
            'order_id': None
        }

    target = unit_14_profit_close_target(
        cycle_id,
        action,
        side,
        position.get(
            '_unit14_virtual_remaining'
        )
    )

    execution = unit_14_execute_progressive_close(
        cycle_id,
        action,
        symbol,
        side,
        target,
        quantity_step,
        minimum_quantity
    )

    current = unit_14_v3_position(side)

    exchange_flat = current is None

    flat = (
        exchange_flat
        if '_unit14_virtual_remaining'
        not in position
        else bool(
            execution.get('complete')
        )
    )

    confirmed = D(
        execution.get(
            'confirmed_filled',
            '0'
        )
    )

    actual_fill = D(
        execution.get(
            'attempt_confirmed_filled',
            '0'
        )
    )

    execution.update({

        'action':
            action,

        'symbol':
            symbol,

        'position_side':
            side,

        'position_flat':
            exchange_flat,

        'virtual_position_flat':
            flat,

        'confirmed':
            flat and confirmed > 0,

        'execution_attempted':
            execution.get(
                'attempted',
                False
            ),

        'order_id':
            execution.get(
                'exchange_order_id'
            ),

        'confirmed_quantity':
            unit_14_amount(actual_fill)
    })

    if flat:

        execution['status'] = (
            action + '_CONFIRMED'
            if confirmed > 0
            else 'POSITION_FLAT'
        )

        unit_14_profit_state_set(
            cycle_id,
            'CLOSE_ACTIVATED',
            False,
            action=action
        )

    print(
        'UNIT 14 PROFIT CLOSE ACTION =',
        action,
        'CONFIRMED =',
        confirmed,
        'POSITION FLAT =',
        flat,
        flush=True
    )

    return execution


def unit_14_execute_breakeven(
    cycle_id,
    position,
    quantity_step,
    minimum_quantity
):

    return unit_14_execute_remaining_close(
        cycle_id,
        position,
        'BE-C',
        quantity_step,
        minimum_quantity
    )


def unit_14_execute_tp3(
    cycle_id,
    position,
    quantity_step,
    minimum_quantity
):

    return unit_14_execute_remaining_close(
        cycle_id,
        position,
        'TP3-C',
        quantity_step,
        minimum_quantity
    )


# ============================================================
# POST TP1 AND TP2 PROFIT MANAGEMENT
# INDEPENDENT OF BOT MODE AND HEDGE EXECUTION
# ============================================================

def unit_14_post_tp_management(
    config,
    cycle_id,
    position,
    tp,
    mark
):

    strategy = config.get(
        'strategy',
        {}
    )

    precision = unit_14_contract_details(
        config
    )

    handover = unit_14_v4_tp_handover(tp)

    symbol = str(
        position['symbol']
    ).upper()

    side = str(
        position['side']
    ).upper()

    events = []

    result = {

        'cycle_id': cycle_id,

        'symbol': symbol,

        'position_side': side,

        'status': 'PROFIT_MONITORING',

        'tp1_completed':
            handover['tp1_completed'],

        'tp2_completed':
            handover['tp2_completed'],

        'tp3_armed':
            handover['tp3_armed'],

        'breakeven_armed': False,

        'breakeven_execution_attempted':
            False,

        'breakeven_execution_completed':
            False,

        'tp3_execution_attempted':
            False,

        'tp3_execution_completed':
            False,

        'execution_events':
            events,

        'exchange_write':
            False
    }

    be_active = unit_14_profit_activated(
        cycle_id,
        'BE-C'
    )

    tp3_active = unit_14_profit_activated(
        cycle_id,
        'TP3-C'
    )

    be_enabled = unit_2_enabled(
        'BREAK_EVEN_ENABLED', True
    )

    if be_active and not be_enabled:

        previous = unit_14_stage_reconcile_order(
            cycle_id, 'BE-C'
        )

        if previous.get('pending'):

            unit_14_refresh_action(
                cycle_id, 'BE-C', symbol
            )

            result['status'] = (
                'BREAK_EVEN_DISABLED_RECONCILING'
            )

            return result

        unit_14_profit_state_set(
            cycle_id,
            'CLOSE_ACTIVATED',
            False,
            action='BE-C'
        )

        be_active = False

    action = None

    if be_active:

        action = 'BE-C'

    elif tp3_active:

        action = 'TP3-C'

    elif handover['tp3_armed']:

        trailing = unit_14_tp3_persistent_state(
            cycle_id,
            side,
            mark,
            unit_14_current_atr(),

            tp.get(
                'tp3_trailing_reference_percent',
                strategy.get(
                    'tp3_trailing_reference_percent',
                    '0.20'
                )
            ),

            tp.get(
                'tp3_trailing_min_percent',
                strategy.get(
                    'tp3_trailing_min_percent',
                    '0.10'
                )
            ),

            tp.get(
                'tp3_trailing_max_percent',
                strategy.get(
                    'tp3_trailing_max_percent',
                    '0.40'
                )
            )
        )

        result.update(trailing)

        result['status'] = (
            'TP3_TRAILING_MONITORING'
        )

        if trailing['tp3_trigger_reached']:

            action = 'TP3-C'

    elif handover['tp1_completed'] and not be_enabled:

        result['status'] = 'BREAK_EVEN_DISABLED'

    elif handover['tp1_completed']:

        protection = unit_14_atr_breakeven(
            symbol,
            position,
            mark,
            strategy
        )

        result.update({

            'status':
                'ATR_BREAKEVEN_MONITORING',

            'breakeven_armed':
                True,

            'breakeven':
                protection
        })

        if protection['triggered']:

            action = 'BE-C'

    if action is not None:

        unit_14_profit_activate(
            cycle_id,
            action
        )

        execution = (
            unit_14_execute_remaining_close(
                cycle_id,
                position,
                action,
                precision['step'],
                precision['minimum']
            )
        )

        unit_14_collect_event(
            events,
            execution
        )

        result['status'] = execution['status']

        result['exchange_write'] = (
            execution.get(
                'exchange_write',
                False
            )
        )

        if action == 'BE-C':

            result.update({

                'breakeven_execution':
                    execution,

                'breakeven_execution_attempted':
                    execution.get(
                        'attempted',
                        False
                    ),

                'breakeven_execution_completed':
                    execution.get(
                        'confirmed',
                        False
                    ),

                'breakeven_order_id':
                    execution.get('order_id')
            })

        else:

            result.update({

                'tp3_execution':
                    execution,

                'tp3_execution_attempted':
                    execution.get(
                        'attempted',
                        False
                    ),

                'tp3_execution_completed':
                    execution.get(
                        'confirmed',
                        False
                    ),

                'tp3_order_id':
                    execution.get('order_id')
            })

    return result


# ============================================================
# INDEPENDENT ACTIVE POSITION SELECTION
# ============================================================

def unit_14_current_tp_result(
    unit_13_result,
    position
):

    cycle_id = unit_14_v3_trade_key(
        position
    )

    side = str(
        position['side']
    ).upper()

    symbol = str(
        position['symbol']
    ).upper()

    candidates = list(
        unit_13_result.get(
            'position_results',
            []
        )
    )

    candidates.append(
        unit_13_result
    )

    for result in candidates:

        if str(
            result.get('position_side')
            or ''
        ).upper() != side:

            continue

        result_symbol = str(
            result.get('symbol')
            or symbol
        ).upper()

        if result_symbol != symbol:

            continue

        if result.get('cycle_id') == cycle_id:

            return result

    return {}


# ============================================================
# INDEPENDENT E0 AND B1-B5 PROFIT MANAGEMENT
# ============================================================

def unit_14_manage_profit_positions(
    config,
    unit_13_result,
    mark
):

    results = []

    positions = unit_14_v3_positions()

    for side, position in positions.items():

        if position.get(
            '_unit14_separated_rows'
        ):

            results.append({
                'position_side': side,
                'status':
                    'SEPARATED_POSITION_ADDRESS_UNAVAILABLE',
                'execution_events': [],
                'exchange_write': False
            })

            continue

        parent = unit_14_v3_trade_key(
            position
        )

        tp = unit_14_current_tp_result(
            unit_13_result,
            position
        )

        lots = (
            tp.get('virtual_position_results')
            if tp
            else None
        )

        if lots is None:

            lots = [

                lot

                for lot in unit_13_result.get(
                    'virtual_position_results',
                    []
                )

                if lot.get(
                    'parent_cycle_id'
                ) == parent
            ]

        if (
            not lots
            and 'virtual_position_results' not in tp
            and 'virtual_position_results'
            not in unit_13_result
        ):

            lots = [tp] if tp else []

        for lot in lots:

            try:

                current = unit_14_v3_position(
                    side
                )

                if current is None:
                    break

                if unit_14_v3_trade_key(
                    current
                ) != parent:

                    break

                cycle_id = (
                    lot.get('cycle_id')
                    or parent
                )

                remaining = Decimal(
                    str(
                        lot.get(
                            'remaining_quantity',
                            lot.get(
                                'position_size',
                                current['size']
                            )
                        )
                    )
                )

                if remaining <= 0:

                    continue

                remaining = min(
                    remaining,
                    Decimal(
                        str(current['size'])
                    )
                )

                synthetic = dict(

                    current,

                    _unit14_virtual_cycle=
                        cycle_id,

                    _unit14_virtual_entry=
                        lot.get(
                            'position_entry_price'
                        ),

                    _unit14_virtual_remaining=
                        unit_14_amount(remaining)
                )

                if lot.get('virtual_id'):

                    synthetic[
                        '_unit14_virtual_id'
                    ] = lot['virtual_id']

                for action in UNIT14_PROFIT_ACTIONS:

                    if lot.get('virtual_id'):

                        unit_14_state_set(
                            cycle_id,
                            'PROFIT_VIRTUAL_ID',
                            lot['virtual_id']
                        )

                    unit_14_state_set(
                        cycle_id,
                        'PROFIT_PARENT_CYCLE',
                        parent
                    )

                result = unit_14_post_tp_management(
                    config,
                    cycle_id,
                    synthetic,
                    lot,
                    mark
                )

                result.update({

                    'parent_cycle_id':
                        parent,

                    'virtual_id':
                        lot.get('virtual_id'),

                    'entry_stage':
                        lot.get(
                            'entry_stage',
                            'E0'
                        ),

                    'virtual_remaining_quantity':
                        unit_14_amount(remaining)
                })

                results.append(result)

            except Exception as exc:

                results.append({

                    'cycle_id':
                        lot.get('cycle_id'),

                    'position_side':
                        side,

                    'status':
                        'PROFIT_EXECUTION_ERROR',

                    'error':
                        str(exc),

                    'execution_events':
                        [],

                    'exchange_write':
                        False
                })

                print(
                    'UNIT 14 PROFIT ERROR',
                    side,
                    exc,
                    flush=True
                )

    return results


# ============================================================
# ASSOCIATED POSITION CYCLES
# ============================================================

def unit_14_associated_cycles(cycles):

    associated = set()

    for cycle in cycles:

        cycle_id = cycle['cycle_id']

        associated.add(cycle_id)

        associated.update(
            unit_14_state_get(
                cycle_id,
                'ASSOCIATED_POSITION_CYCLES',
                []
            )
        )

    return associated


def unit_14_discover_cycles(
    config,
    positions,
    mark,
    atr
):

    _, symbol = unit_14_active_symbols()

    cycles = unit_14_active_cycles(
        symbol
    )

    associated = unit_14_associated_cycles(
        cycles
    )

    for position in positions.values():

        if position.get(
            '_unit14_separated_rows'
        ):

            continue

        position_cycle = unit_14_v3_trade_key(
            position
        )

        if position_cycle in associated:

            continue

        cycle = unit_14_initialize_position_cycle(
            config,
            position,
            mark,
            atr
        )

        cycles.append(cycle)

        associated.add(position_cycle)

    return cycles


def unit_14_finalize_flat_cycles(symbol):

    results = []

    if unit_14_v3_positions():

        return results

    for cycle in unit_14_active_cycles(
        symbol
    ):

        cycle_id = cycle['cycle_id']

        unit_14_set_cycle_stage(
            cycle_id,
            'EXCHANGE_FLAT',
            'CLOSED'
        )

        results.append({
            'cycle_id': cycle_id,
            'status': 'CYCLE_TERMINATED',
            'terminated': True
        })

    return results


# ============================================================
# PROFIT AND HEDGE EXECUTION SYNCHRONIZATION
# ============================================================

def unit_14_sync_profit_events(
    cycle,
    profit_results
):

    cycle_id = cycle['cycle_id']

    associated = set(
        unit_14_state_get(
            cycle_id,
            'ASSOCIATED_POSITION_CYCLES',
            [cycle_id]
        )
    )

    associated.add(cycle_id)

    for result in profit_results:

        profit_cycle = (
            result.get('parent_cycle_id')
            or result.get('cycle_id')
        )

        if profit_cycle not in associated:
            continue

        for event in result.get(
            'execution_events',
            []
        ):

            if Decimal(
                event.get(
                    'attempt_confirmed_filled',
                    '0'
                )
            ) <= 0:

                continue

            unit_14_record_external_transaction(
                cycle_id,
                {
                    'symbol':
                        event.get('symbol'),

                    'position_side':
                        event.get('position_side'),

                    'action':
                        event.get('action'),

                    'exchange_order_id':
                        event.get('exchange_order_id'),

                    'confirmed_filled':
                        event.get(
                            'attempt_confirmed_filled'
                        )
                }
            )


# ============================================================
# INDEPENDENT HEDGE AND BACKUP CYCLE MANAGEMENT
# ============================================================

def unit_14_manage_conversion_cycles(
    config,
    unit_13_result,
    profit_results,
    mark,
    atr
):

    results = []

    positions = unit_14_v3_positions()

    if not positions:

        return results

    cycles = unit_14_discover_cycles(
        config,
        positions,
        mark,
        atr
    )

    for cycle in cycles:

        cycle_id = cycle['cycle_id']

        try:

            unit_14_sync_profit_events(
                cycle,
                profit_results
            )

            current_positions = (
                unit_14_v3_positions()
            )

            if not current_positions:

                unit_14_set_cycle_stage(
                    cycle_id,
                    'EXCHANGE_FLAT',
                    'CLOSED'
                )

                continue

            result = unit_14_stage_dispatch(
                cycle,
                config,
                unit_13_result,
                mark,
                atr
            )

            results.append(result)

        except Exception as exc:

            results.append({

                'cycle_id':
                    cycle_id,

                'original_side':
                    cycle['original_side'],

                'status':
                    'CONVERSION_EXECUTION_ERROR',

                'error':
                    str(exc),

                'execution_events':
                    [],

                'exchange_write':
                    False
            })

            print(
                'UNIT 14 CONVERSION ERROR',
                'CYCLE =',
                cycle_id,
                'ERROR =',
                str(exc),
                flush=True
            )

    return results


# ============================================================
# CONFIRMED EXECUTION EVENT HANDOVER
# ============================================================

def unit_14_normalize_event(event):

    D = unit_14_v3_D

    result = dict(event)

    actual_fill = D(
        event.get(
            'attempt_confirmed_filled',
            event.get(
                'confirmed_quantity',
                '0'
            )
        )
        or 0
    )

    order_id = (
        event.get('exchange_order_id')
        or event.get('order_id')
    )

    result.update({

        'order_id':
            order_id,

        'exchange_order_id':
            order_id,

        'confirmed_quantity':
            unit_14_amount(actual_fill),

        'filled_quantity':
            unit_14_amount(actual_fill),

        'confirmed':
            actual_fill > 0
            and bool(order_id),

        'execution_attempted':
            bool(event.get('attempted')),

        'execution_completed':
            bool(event.get('complete')),

        'demo_order_executed':
            unit_14_scope() == 'DEMO'
            and actual_fill > 0,

        'notification_status':
            'CONFIRMED'
            if actual_fill > 0
            else event.get(
                'submission_status',
                event.get('status')
            )
    })

    return result


def unit_14_collect_execution_events(
    profit_results,
    conversion_results
):

    events = []

    for result in (
        profit_results
        + conversion_results
    ):

        for event in result.get(
            'execution_events',
            []
        ):

            events.append(
                unit_14_normalize_event(
                    event
                )
            )

    return events


def unit_14_event_group(
    events,
    actions
):

    return [

        event

        for event in events

        if event.get('action') in actions
    ]


# ============================================================
# PERSISTENT CONFIRMED TRANSACTIONS FOR UNIT 15
# ============================================================

def unit_14_confirmed_transaction_records(
    symbol
):

    records = []

    for table in UNIT14_ORDER_TABLES:

        path = unit_14_table_database(
            table
        )

        db = unit_14_open_database(
            path
        )

        try:

            unit_14_create_order_table(
                db,
                table
            )

            rows = db.execute(f"""
                SELECT *
                FROM {table}
                WHERE symbol = ?
                ORDER BY rowid
            """, (
                symbol.upper(),
            )).fetchall()

            for row in rows:

                record = dict(row)

                filled = Decimal(
                    record['confirmed_filled']
                )

                if (
                    filled <= 0
                    or not record.get(
                        'exchange_order_id'
                    )
                ):

                    continue

                record.update({

                    'order_id':
                        record['exchange_order_id'],

                    'confirmed_quantity':
                        unit_14_amount(filled),

                    'filled_quantity':
                        unit_14_amount(filled),

                    'confirmed':
                        True,

                    'notification_status':
                        'CONFIRMED'
                })

                records.append(record)

        finally:

            db.close()

    return records


# ============================================================
# UNIT 14 MAIN EXECUTION
# ============================================================

def fresh_reconstruction_unit_14(
    config,
    unit_13_result
):

    unit_14_set_context(config)

    print(
        'UNIT 14 BREAK EVEN =',
        'ENABLED' if unit_2_enabled(
            'BREAK_EVEN_ENABLED', True
        ) else 'DISABLED',
        flush=True
    )
    print(
        "UNIT 14 HEDGE STAGE RENDER INPUT =",
        os.getenv("HEDGE_STAGE_MODES"),
        flush=True
    )

    print(
        "UNIT 14 HEDGE STAGE MODES =",
        unit_7_hedge_stage_modes(config),
        flush=True
    )

    result = unit_14_v3_result(
        unit_13_result
    )

    _, symbol = unit_14_active_symbols()

    result['symbol'] = symbol

    result['exchange_environment'] = (
        unit_14_scope()
    )

    result['read_only'] = False

    result['management_errors'] = []

    result['backup_maximum'] = max(
        0,
        min(
            5,
            int(
                config.get(
                    'strategy',
                    {}
                ).get(
                    'max_backups',
                    5
                )
            )
        )
    )

    try:

        unit_14_sync_virtual_history(
            symbol
        )

    except Exception as exc:

        result['management_errors'].append({

            'branch':
                'VIRTUAL_HISTORY',

            'error':
                str(exc)
        })

    positions = unit_14_v3_positions()

    result['active_position_exists'] = (
        bool(positions)
    )

    result['position_exists'] = (
        bool(positions)
    )

    result['active_position_count'] = (
        len(positions)
    )

    if not positions:

        result.update({

            'status':
                'POSITION_FLAT',

            'skip_reason':
                'NO_CURRENT_POSITION',

            'position_flat':
                True,

            'final_position_flat':
                True,

            'terminated_cycles':
                unit_14_finalize_flat_cycles(
                    symbol
                )
        })

        result['confirmed_transactions'] = (
            unit_14_confirmed_transaction_records(
                symbol
            )
        )

        return result

    # --------------------------------------------------------
    # INDEPENDENT PROFIT MANAGEMENT BRANCH
    # --------------------------------------------------------

    profit_results = []

    try:

        profit_mark = unit_14_v3_mark()

        profit_results = (
            unit_14_manage_profit_positions(
                config,
                unit_13_result,
                profit_mark
            )
        )

    except Exception as exc:

        result['management_errors'].append({

            'branch':
                'PROFIT',

            'error':
                str(exc)
        })

        print(
            'UNIT 14 PROFIT BRANCH ERROR =',
            str(exc),
            flush=True
        )

    # --------------------------------------------------------
    # INDEPENDENT CONVERSION MANAGEMENT BRANCH
    # --------------------------------------------------------

    conversion_results = []

    try:

        remaining_positions = (
            unit_14_v3_positions()
        )

        if remaining_positions:

            conversion_mark = (
                unit_14_v3_mark()
            )

            atr = unit_14_current_atr()

            conversion_results = (
                unit_14_manage_conversion_cycles(
                    config,
                    unit_13_result,
                    profit_results,
                    conversion_mark,
                    atr
                )
            )

    except Exception as exc:

        result['management_errors'].append({

            'branch':
                'CONVERSION',

            'error':
                str(exc)
        })

        print(
            'UNIT 14 CONVERSION BRANCH ERROR =',
            str(exc),
            flush=True
        )

    # --------------------------------------------------------
    # UNIFIED EXECUTION HANDOVER
    # --------------------------------------------------------

    events = unit_14_collect_execution_events(
        profit_results,
        conversion_results
    )

    result['profit_results'] = (
        profit_results
    )

    result['conversion_results'] = (
        conversion_results
    )

    result['position_results'] = (
        profit_results
        + conversion_results
    )

    result['stage_results'] = [

        stage

        for conversion in conversion_results

        for stage in conversion.get(
            'stage_results',
            []
        )
    ]

    result['execution_events'] = events

    result['execution_count'] = len(events)

    result['confirmed_execution_count'] = sum(
        1
        for event in events
        if event.get('confirmed')
    )

    result['exchange_write'] = any(
        event.get('exchange_write', False)
        for event in events
    )

    result['demo_order_executed'] = (

        unit_14_scope() == 'DEMO'

        and any(
            event.get('confirmed', False)
            for event in events
        )
    )

    result['real_submission_attempted'] = (

        unit_14_scope() == 'LIVE'

        and any(
            event.get('attempted', False)
            for event in events
        )
    )

    hedge_events = unit_14_event_group(
        events,
        (
            'H1-C',
            'H1-H',
            'H2-C',
            'H2-H'
        )
    )

    result['hedge_execution_attempted'] = (
        bool(hedge_events)
    )

    result['hedge_execution_completed'] = any(

        event.get('execution_completed')

        for event in hedge_events
    )

    recovery_events = unit_14_event_group(
        events,
        (
            'R1-C',
            'R1-O',
            'R2-C',
            'R2-O'
        )
    )

    result['recovery_execution_attempted'] = (
        bool(recovery_events)
    )

    result['recovery_execution_completed'] = any(

        event.get('execution_completed')

        for event in recovery_events
    )

    for key in (
        'combined_h1_h2_execution',
        'combined_r1_r2_execution',
        'direct_r1_recovery'
    ):

        result[key] = any(

            conversion.get(key, False)

            for conversion in conversion_results
        )

    for key in (
        'tp1_completed',
        'tp2_completed',
        'tp3_armed',
        'breakeven_armed',
        'breakeven_execution_attempted',
        'breakeven_execution_completed',
        'tp3_execution_attempted',
        'tp3_execution_completed'
    ):

        result[key] = any(

            profit.get(key, False)

            for profit in profit_results
        )

    result['backups_filled'] = sum(

        conversion.get(
            'backups_filled',
            0
        )

        for conversion in conversion_results
    )

    result['backup_execution_attempted'] = any(

        conversion.get(
            'backup_execution_attempted',
            False
        )

        for conversion in conversion_results
    )

    result['backup_execution_completed'] = any(

        conversion.get(
            'backup_execution_completed',
            False
        )

        for conversion in conversion_results
    )

    result['backup_trigger_reached'] = any(

        conversion.get(
            'backup_trigger_reached',
            False
        )

        for conversion in conversion_results
    )

    result['backup_next_stage'] = next(

        (
            conversion.get('backup_next_stage')

            for conversion in conversion_results

            if conversion.get('backup_next_stage')
        ),

        None
    )

    result['backup_submission_enabled'] = (
        unit_14_backup_configuration(
            config
        )['enabled']
    )

    for stage in (
        'h1',
        'h2',
        'r1',
        'r2'
    ):

        key = stage + '_completed'

        result[key] = any(

            conversion.get(key, False)

            for conversion in conversion_results
        )

    # --------------------------------------------------------
    # INDEPENDENT BRANCH ERROR REPORTING
    # --------------------------------------------------------

    for branch_result in (
        profit_results
        + conversion_results
    ):

        if branch_result.get('error'):

            result['management_errors'].append({

                'status':
                    branch_result.get('status'),

                'error':
                    branch_result.get('error'),

                'cycle_id':
                    branch_result.get('cycle_id')
            })

    # --------------------------------------------------------
    # ACTUAL FINAL EXCHANGE POSITION
    # --------------------------------------------------------

    final_positions = unit_14_v3_positions()

    result['final_position_flat'] = (
        not final_positions
    )

    result['position_flat'] = (
        not final_positions
    )

    result['final_position_count'] = (
        len(final_positions)
    )

    result['final_position_quantities'] = {

        side: unit_14_amount(
            final_positions.get(
                side,
                {}
            ).get(
                'size',
                '0'
            )
        )

        for side in ('LONG', 'SHORT')
    }

    if not final_positions:

        result['terminated_cycles'] = (
            unit_14_finalize_flat_cycles(
                symbol
            )
        )

    try:

        unit_14_sync_virtual_history(
            symbol
        )

    except Exception as exc:

        result['management_errors'].append({

            'branch':
                'VIRTUAL_HISTORY',

            'error':
                str(exc)
        })

    result['confirmed_transactions'] = (
        unit_14_confirmed_transaction_records(
            symbol
        )
    )

    result['profit_statuses'] = [

        profit.get('status')

        for profit in profit_results
    ]

    result['conversion_statuses'] = [

        conversion.get('status')

        for conversion in conversion_results
    ]

    if result['management_errors']:

        result['status'] = 'MANAGEMENT_ERROR'

    elif not final_positions:

        result['status'] = 'POSITION_FLAT'

    elif result['tp3_execution_completed']:

        result['status'] = 'TP3_CONFIRMED'

    elif result['breakeven_execution_completed']:

        result['status'] = 'BE_CONFIRMED'

    elif conversion_results:

        result['status'] = (
            conversion_results[-1].get(
                'status',
                'MONITORING'
            )
        )

    elif profit_results:

        result['status'] = (
            profit_results[-1].get(
                'status',
                'MONITORING'
            )
        )

    else:

        result['status'] = 'MONITORING'

    result['management_error'] = bool(
        result['management_errors']
    )

    print(
        'UNIT 14 PROFIT STATUSES =',
        result['profit_statuses'],
        flush=True
    )

    print(
        'UNIT 14 CONVERSION STATUSES =',
        result['conversion_statuses'],
        flush=True
    )

    print(
        'UNIT 14 EXECUTION EVENTS =',
        events,
        flush=True
    )

    print(
        'UNIT 14 FINAL POSITION QUANTITIES =',
        result['final_position_quantities'],
        flush=True
    )

    print(
        'UNIT 14 FINAL STATUS =',
        result['status'],
        flush=True
    )

    print(
        'UNIT 14 EXCHANGE WRITE =',
        result['exchange_write'],
        flush=True
    )

    print(
        'UNIT 14 FINAL POSITION FLAT =',
        result['final_position_flat'],
        flush=True
    )

    return result


# ============================================================
# END UNIT 14 V7
# PART 4 OF 5
# PART 5 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# COMPLETE UNIT 14 V7
# PART 5 OF 5
# VIRTUAL POSITION ACCOUNTING AND FINAL HANDOVER
# ZERO INDENTATION
# ============================================================

def fresh_unit_14_hybrid_adapter(
    config,
    unit_13_result
):

    try:

        return fresh_reconstruction_unit_14(
            config,
            unit_13_result
        )

    except Exception as exc:

        result = unit_14_v3_result(
            unit_13_result
        )

        result.update({

            'status':
                'UNIT14_EXECUTION_ERROR',

            'execution_error':
                str(exc),

            'management_error':
                True,

            'skip_reason':
                str(exc)
        })

        print(
            'UNIT 14 EXECUTION ERROR =',
            str(exc),
            flush=True
        )

        return result


# ============================================================
# EXCHANGE SUBMISSION ERROR CLASSIFICATION
# ============================================================

def unit_14_submission_error_state(exc):

    code = (
        getattr(
            exc,
            'http_status',
            None
        )
        or getattr(
            exc,
            'code',
            None
        )
    )

    try:

        code = int(code)

    except (
        TypeError,
        ValueError
    ):

        code = None

    if code in (
        400,
        401,
        403,
        404,
        422,
        429
    ):

        return 'REJECTED'

    return 'SUBMISSION_UNCERTAIN'


# ============================================================
# NONBLOCKING LOCAL DIAGNOSTICS
# NO EXECUTION AUTHORIZATION DEPENDENCY
# ============================================================

def unit_14_validation_v3():

    tests = {}

    try:

        unit_14_initialize_databases()

        tests['FRESH_DATABASES'] = True

    except Exception as exc:

        tests['FRESH_DATABASES'] = False

        print(
            'UNIT 14 DATABASE ERROR =',
            str(exc),
            flush=True
        )

    try:

        diagnostics = (
            unit_14_stage_diagnostics()
        )

        for name, value in diagnostics.items():

            tests[name] = value == 'PASS'

    except Exception as exc:

        tests['STAGE_DIAGNOSTICS'] = False

        print(
            'UNIT 14 DIAGNOSTIC ERROR =',
            str(exc),
            flush=True
        )

    tests['INDEPENDENT_BE_DATABASE'] = (

        unit_14_table_database(
            unit_14_order_table('BE-C')
        )

        == UNIT14_BE_DB_PATH
    )

    tests['INDEPENDENT_TP3_DATABASE'] = (

        unit_14_table_database(
            unit_14_order_table('TP3-C')
        )

        == UNIT14_TP3_DB_PATH
    )

    tests['INDEPENDENT_BACKUP_DATABASE'] = (

        unit_14_table_database(
            unit_14_order_table('B1')
        )

        == UNIT14_BACKUP_DB_PATH
    )

    for name, passed in tests.items():

        print(
            'UNIT 14 TEST:',
            name,
            '=',
            'PASS' if passed else 'FAIL',
            flush=True
        )

    passed = all(
        tests.values()
    )

    print(
        'UNIT 14 VALIDATION RESULT =',
        'PASS' if passed else 'FAIL',
        flush=True
    )

    return passed


# ============================================================
# PRESERVE EXISTING DEMO DATABASE PATHS
# ============================================================

_UNIT14_ORIGINAL_PATHS = (
    UNIT14_DB_PATH,
    UNIT14_BACKUP_DB_PATH,
    UNIT14_BE_DB_PATH,
    UNIT14_TP3_DB_PATH
)


# ============================================================
# DEMO AND LIVE EXECUTION CONTEXT
# ============================================================

_UNIT14_CONFIG = None


def unit_14_scope():

    if 'unit_13_scope' in globals():

        return str(
            unit_13_scope()
        ).upper()

    config = (
        _UNIT14_CONFIG
        or globals().get(
            'FRESH_RECONSTRUCTION_CONFIG',
            {}
        )
    )

    exchange = config.get(
        'exchange',
        {}
    )

    return str(
        exchange.get(
            'execution_environment'
        )
        or config.get(
            'execution_environment'
        )
        or 'DEMO'
    ).upper()


def unit_14_legacy_demo(config=None):

    config = (
        config
        or _UNIT14_CONFIG
        or globals().get(
            'FRESH_RECONSTRUCTION_CONFIG',
            {}
        )
    )

    if 'unit_12_v5_route' in globals():

        _, order_path = unit_12_v5_route(
            config
        )

        return '/sim/' in order_path

    return unit_14_scope() == 'DEMO'


# ============================================================
# INDEPENDENT DEMO AND LIVE DATABASE SELECTION
# ============================================================

def unit_14_set_context(config):

    global _UNIT14_CONFIG

    global UNIT14_DB_PATH

    global UNIT14_BACKUP_DB_PATH

    global UNIT14_BE_DB_PATH

    global UNIT14_TP3_DB_PATH

    _UNIT14_CONFIG = config

    suffix = (
        '_live'
        if unit_14_scope() == 'LIVE'
        else ''
    )

    paths = _UNIT14_ORIGINAL_PATHS

    (
        UNIT14_DB_PATH,
        UNIT14_BACKUP_DB_PATH,
        UNIT14_BE_DB_PATH,
        UNIT14_TP3_DB_PATH
    ) = (

        path.replace(
            '.sqlite3',
            suffix + '.sqlite3'
        )

        for path in paths
    )


# ============================================================
# INDEPENDENT ORDER CONTEXT REGISTRATION
# ============================================================

def unit_14_record_order_context(
    cycle_id,
    action,
    client_id,
    position
):

    parent = (
        unit_14_v3_trade_key(position)
        if position
        else None
    )

    context = {

        'parent_cycle_id':
            parent
    }

    if action in UNIT14_PROFIT_ACTIONS:

        context.update({

            'parent_cycle_id':
                unit_14_state_get(
                    cycle_id,
                    'PROFIT_PARENT_CYCLE',
                    parent
                ),

            'virtual_id':
                unit_14_state_get(
                    cycle_id,
                    'PROFIT_VIRTUAL_ID'
                )
        })

    unit_14_state_set(
        cycle_id,
        'ORDER_CONTEXT_' + client_id,
        context
    )


# ============================================================
# ACTUAL CONFIRMED EXECUTION PRICE
# ============================================================

def unit_14_fill_price(row):

    response = row.get('response')

    if isinstance(response, str):

        try:

            response = json.loads(
                response
            )

        except (
            TypeError,
            ValueError
        ):

            response = {}

    if not isinstance(response, dict):

        return Decimal(0)

    order = (

        response.get('data')

        if isinstance(
            response.get('data'),
            dict
        )

        else response
    )

    qty = Decimal(
        str(
            row.get('confirmed_filled')
            or 0
        )
    )

    price = (
        order.get('avgPrice')
        or order.get('averagePrice')
        or order.get('avgFillPrice')
    )

    if (
        not price
        and qty > 0
        and order.get('cumQuote')
    ):

        price = Decimal(
            str(order['cumQuote'])
        ) / qty

    return Decimal(
        str(price or 0)
    )


# ============================================================
# CONFIRMED VIRTUAL POSITION SYNCHRONIZATION
# E0 AND B1-B5 INDEPENDENT ACCOUNTING
# ============================================================

def unit_14_sync_attempt_virtual(
    cycle_id,
    action,
    row
):

    if not row or not row.get(
        'exchange_order_id'
    ):

        return False

    quantity = Decimal(
        str(
            row.get('confirmed_filled')
            or 0
        )
    )

    if quantity <= 0:

        return False

    if 'unit_13_virtual_id' not in globals():

        return False

    oid = str(
        row['exchange_order_id']
    )

    side = row['position_side']

    symbol = row['symbol']

    context = unit_14_state_get(
        cycle_id,
        'ORDER_CONTEXT_' + row['client_id'],
        {}
    )

    parent = context.get(
        'parent_cycle_id'
    )

    virtual = context.get(
        'virtual_id'
    )

    # --------------------------------------------------------
    # INDEPENDENT BREAKEVEN AND TP3 CONFIRMED CLOSURES
    # --------------------------------------------------------

    if action in UNIT14_PROFIT_ACTIONS:

        virtual = (

            virtual

            or unit_14_state_get(
                cycle_id,
                'PROFIT_VIRTUAL_ID'
            )
        )

        if not virtual:

            return False

        unit_13_virtual_register_close(
            virtual,
            action,
            oid,
            quantity
        )

        return True

    # --------------------------------------------------------
    # INDEPENDENT BACKUP B1-B5 OPENING REGISTRATION
    # --------------------------------------------------------

    if action in UNIT14_BACKUP_ACTIONS:

        if not parent:

            parent = unit_14_state_get(
                cycle_id,
                'BACKUP_PARENT_' + action
            )

        if not parent:

            cycle = unit_14_stage_read(
                cycle_id
            )

            current = unit_14_v3_position(
                side
            )

            known = unit_14_state_get(
                cycle_id,
                'ASSOCIATED_POSITION_CYCLES',
                [cycle_id]
            )

            if (
                cycle
                and current
                and unit_14_v3_trade_key(
                    current
                ) in known
            ):

                parent = unit_14_v3_trade_key(
                    current
                )

        if (
            not parent
            or unit_14_fill_price(row) <= 0
        ):

            return False

        unit_14_state_set(
            cycle_id,
            'BACKUP_PARENT_' + action,
            parent
        )

        unit_13_virtual_register_opening(
            parent,
            symbol,
            side,
            action,
            oid,
            quantity,
            unit_14_fill_price(row)
        )

        return True

    # --------------------------------------------------------
    # ACTUAL HEDGE AND RECOVERY CLOSE REGISTRATION
    # --------------------------------------------------------

    if (

        action in (
            'H1-C',
            'H2-C',
            'R1-C',
            'R2-C'
        )

        and parent
    ):

        virtual = unit_13_virtual_id(
            parent,
            symbol,
            side,
            'E0'
        )

        unit_13_virtual_register_close(
            virtual,
            action,
            oid,
            quantity
        )

        return True

    # --------------------------------------------------------
    # ORIGINAL POSITION RECOVERY REGISTRATION
    # --------------------------------------------------------

    if action in (
        'R1-O',
        'R2-O'
    ):

        if not parent:

            parent = unit_14_state_get(
                cycle_id,
                'RECOVERY_PARENT_'
                + row['client_id']
            )

            if not parent:

                current = (
                    unit_14_v3_position(side)
                )

                if not current:

                    return False

                known = unit_14_state_get(
                    cycle_id,
                    'ASSOCIATED_POSITION_CYCLES',
                    [cycle_id]
                )

                if (
                    not context
                    and unit_14_v3_trade_key(
                        current
                    ) not in known
                ):

                    return False

                parent = unit_14_v3_trade_key(
                    current
                )

                unit_14_state_set(
                    cycle_id,
                    'RECOVERY_PARENT_'
                    + row['client_id'],
                    parent
                )

                unit_14_state_set(
                    cycle_id,
                    'RECOVERY_NEW_PARENT',
                    parent
                )

            price = unit_14_fill_price(row)

            if price > 0:

                unit_13_virtual_register_opening(
                    parent,
                    symbol,
                    side,
                    'E0',
                    oid,
                    quantity,
                    price
                )

                return True

            return False

        if parent == unit_14_state_get(
            cycle_id,
            'RECOVERY_NEW_PARENT'
        ):

            price = unit_14_fill_price(row)

            if price <= 0:

                return False

            unit_13_virtual_register_opening(
                parent,
                symbol,
                side,
                'E0',
                oid,
                quantity,
                price
            )

            return True

        virtual = unit_13_virtual_id(
            parent,
            symbol,
            side,
            'E0'
        )

        unit_13_virtual_register_recovery(
            virtual,
            oid,
            quantity
        )

        return True

    return False


# ============================================================
# DELAYED CONFIRMATION AND VIRTUAL HISTORY RESTORATION
# ============================================================

def unit_14_sync_virtual_history(symbol):

    if 'unit_13_virtual_id' not in globals():

        return

    records = unit_14_confirmed_transaction_records(
        symbol
    )

    history = None

    for row in records:

        action = row['action']

        cycle_id = row['cycle_id']

        if action in (
            'H1-H',
            'H2-H'
        ):

            continue

        if unit_14_state_get(
            cycle_id,
            'VIRTUAL_SYNC_' + row['client_id']
        ) == row['confirmed_filled']:

            continue

        try:

            if (

                (
                    action in UNIT14_BACKUP_ACTIONS
                    or action in (
                        'R1-O',
                        'R2-O'
                    )
                )

                and unit_14_fill_price(row) <= 0
            ):

                if history is None:

                    history = unit_14_v3_history(
                        symbol
                    )

                row = unit_14_reconcile_attempt(
                    row,
                    history,
                    symbol
                )

                latest = unit_14_stage_orders(
                    cycle_id,
                    action
                )

                row = next(

                    (
                        r
                        for r in latest
                        if r['client_id']
                        == row['client_id']
                    ),

                    row
                )

            if unit_14_sync_attempt_virtual(
                cycle_id,
                action,
                row
            ):

                unit_14_state_set(
                    cycle_id,
                    'VIRTUAL_SYNC_'
                    + row['client_id'],
                    row['confirmed_filled']
                )

        except Exception as exc:

            print(
                'UNIT 14 VIRTUAL ACCOUNTING ERROR',
                action,
                row.get('exchange_order_id'),
                exc,
                flush=True
            )


# ============================================================
# FINAL UNIT 14 INITIALIZATION
# DIAGNOSTICS DO NOT AUTHORIZE OR BLOCK EXECUTION
# ============================================================

try:

    unit_14_set_context(
        FRESH_RECONSTRUCTION_CONFIG
    )

    FRESH_UNIT_14_VALIDATION_READY = (
        unit_14_validation_v3()
    )

except Exception as exc:

    FRESH_UNIT_14_VALIDATION_READY = False

    print(
        'UNIT 14 STARTUP DIAGNOSTIC:',
        exc,
        flush=True
    )


# ============================================================
# UNIT 13 -> UNIT 14 -> UNIT 15
# ============================================================

FRESH_RECONSTRUCTION_UNIT_14_RESULT = (

    fresh_unit_14_hybrid_adapter(
        FRESH_RECONSTRUCTION_CONFIG,
        FRESH_RECONSTRUCTION_UNIT_13_RESULT
    )

)


print(
    'FRESH RECONSTRUCTION UNIT 14 V7 READY =',
    FRESH_UNIT_14_VALIDATION_READY,
    flush=True
)


# ============================================================
# END COMPLETE UNIT 14 V7
# END PART 5 OF 5
# UNIT 15 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# COMPLETE UNIT 15 V8
# PART 1 OF 3
# REPORTING FOUNDATION AND PERSISTENCE
# ============================================================

import os as _u15_os
import time as _u15_time
import json as _u15_json
import threading as _u15_thread
import urllib.request as _u15_http
import urllib.parse as _u15_url
import urllib.error as _u15_error
import sqlite3 as _u15_sql

from contextlib import closing as _u15_closing
from decimal import Decimal as _U15_D
from datetime import datetime as _U15_DT
from datetime import timedelta as _U15_TD
from zoneinfo import ZoneInfo as _U15_Zone
from collections import Counter as _U15_Counter


# ============================================================
# EXISTING RENDER CONFIGURATION
# ============================================================

def unit15_flag(name, default='TRUE'):

    return _u15_os.getenv(
        name, default
    ).strip().upper() in (
        'TRUE',
        'YES',
        'ON',
        '1'
    )


UNIT15_ENABLED = unit15_flag(
    'UNIT15_ENABLED'
)

UNIT15_8H_ENABLED = unit15_flag(
    'UNIT15_8H_ENABLED'
)

UNIT15_ON_DEMAND = unit15_flag(
    'UNIT15_ON_DEMAND_ENABLED'
)

UNIT15_STARTUP_NOTIFY = unit15_flag(
    'UNIT15_STARTUP_NOTIFY'
)


# ============================================================
# REPORTING CONSTANTS
# ============================================================

_UNIT15_TZ = _U15_Zone('Africa/Lagos')

_UNIT15_HISTORY = '/capi/v3/sim/order/history'

_UNIT15_BALANCE = '/capi/v3/sim/balance'

_UNIT15_SLOTS = (5, 13, 21)

_UNIT15_CATCHUP_MINUTES = 120

_UNIT15_POLL_SECONDS = 10

_UNIT15_EQUITY_POLL_SECONDS = 300

_UNIT15_LOCK = _u15_thread.Lock()

_UNIT15_WORKER_LOCK = _u15_thread.Lock()

_UNIT15_NOTIFICATION_LOCK = _u15_thread.Lock()

_UNIT15_HEALTH_LOCK = _u15_thread.Lock()

_UNIT15_HEALTH = {}

_UNIT15_NEXT_POLL = 0

_UNIT15_LAST_EQUITY_POLL = {}

_UNIT15_LAST_REPORT = None

_UNIT15_THREAD = None


# ============================================================
# EXISTING PERSISTENT DATABASE
# ============================================================

_UNIT15_DB_PATH = (
    '/var/data/unit15_reporting.sqlite3'
)

_UNIT15_DB_INIT_LOCK = _u15_thread.Lock()

_UNIT15_DB_INITIALIZED = set()


# ============================================================
# DECIMAL AND DATA NORMALIZATION
# ============================================================

def unit15_num(value):

    if value is None or value == '':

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

    if not isinstance(record, dict):

        return None

    for name in names:

        value = record.get(name)

        if value is not None and value != '':

            return value

    return None


def unit15_ms(value):

    try:

        number = int(_U15_D(str(value)))

        if number < 100000000000:

            number *= 1000

        return number if number > 0 else None

    except Exception:

        return None


def unit15_now():

    return _U15_DT.now(_UNIT15_TZ)


def unit15_now_ms():

    return int(_u15_time.time() * 1000)


# ============================================================
# CURRENT EXECUTION ENVIRONMENT
# ============================================================

def unit15_scope():

    resolver = globals().get(
        'unit_13_scope'
    )

    config = globals().get(
        'FRESH_RECONSTRUCTION_CONFIG',
        {}
    )

    exchange = config.get(
        'exchange',
        {}
    )

    value = (
        resolver()
        if callable(resolver)
        else exchange.get('execution_environment')
        or config.get('execution_environment')
        or 'DEMO'
    )

    return (
        'LIVE'
        if str(value).upper() in (
            'LIVE',
            'CASH',
            'REAL'
        )
        else 'DEMO'
    )


def unit15_asset():

    return (
        'USDT'
        if unit15_scope() == 'LIVE'
        else 'SUSDT'
    )


# ============================================================
# UNIVERSAL ACTIVE SYMBOL INTERFACE
# ============================================================

def unit15_active_symbols():

    config = globals().get(
        'FRESH_RECONSTRUCTION_CONFIG',
        {}
    )

    exchange = config.get(
        'exchange',
        {}
    )

    market = exchange.get(
        'market_symbol'
    )

    demo = exchange.get(
        'demo_order_symbol'
    )

    if not market:

        resolver = globals().get(
            'unit_13_14_active_symbols'
        )

        if callable(resolver):

            market, demo = resolver()

    return (
        str(market or '').upper(),
        str(demo or '').upper()
    )


def unit15_active_order_symbol():

    config = globals().get(
        'FRESH_RECONSTRUCTION_CONFIG',
        {}
    )

    exchange = config.get(
        'exchange',
        {}
    )

    market, demo = unit15_active_symbols()

    return str(
        exchange.get('active_order_symbol')
        or (
            demo
            if unit15_scope() == 'DEMO'
            else market
        )
        or ''
    ).upper()


# ============================================================
# CONFIGURATION STATUS
# REPORTING ONLY
# ============================================================

def unit15_configuration_check():

    market, demo = unit15_active_symbols()

    print(
        'UNIT 15 ENVIRONMENT =',
        unit15_scope(),
        'MARKET SYMBOL =',
        market,
        'DEMO SYMBOL =',
        demo,
        'ACTIVE ORDER SYMBOL =',
        unit15_active_order_symbol(),
        flush=True
    )

    return bool(
        market
        and unit15_active_order_symbol()
    )


# ============================================================
# EXISTING AUTHENTICATED EXCHANGE READ INTERFACE
# ============================================================

def unit15_get(path, query=''):

    params = (

        _u15_url.parse_qsl(
            query,
            keep_blank_values=True
        )

        if isinstance(query, str)

        else query
    )

    return unit_14_v3_signed_request(
        'GET',
        path,
        query=params or []
    )


# ============================================================
# DIRECT AND WRAPPED EXCHANGE RESPONSE RECORDS
# ============================================================

def unit15_response_records(response):

    if isinstance(response, list):

        return response

    if isinstance(response, dict):

        for key in (
            'data',
            'result',
            'list',
            'rows',
            'records',
            'orders',
            'orderList',
            'positions',
            'balances'
        ):

            if isinstance(
                response.get(key),
                (dict, list)
            ):

                try:

                    return unit15_response_records(
                        response[key]
                    )

                except ValueError:

                    continue

    raise ValueError(
        'UNIT 15 UNRECOGNIZED READ RESPONSE'
    )


# ============================================================
# INDEPENDENT DEMO AND LIVE REPORTING DATABASE
# EXISTING DEMO HISTORY PRESERVED
# ============================================================

def unit15_database_path(scope=None):

    scope = scope or unit15_scope()

    if scope == 'LIVE':

        root, extension = (
            _u15_os.path.splitext(
                _UNIT15_DB_PATH
            )
        )

        return (
            root
            + '_live'
            + extension
        )

    return _UNIT15_DB_PATH


# ============================================================
# SQLITE CONNECTION
# PRESERVE EXISTING TABLES AND RECORDS
# ============================================================

def unit15_db(scope=None):

    path = unit15_database_path(scope)

    directory = _u15_os.path.dirname(path)

    if directory:

        _u15_os.makedirs(
            directory,
            exist_ok=True
        )

    db = _u15_sql.connect(
        path,
        timeout=0.5,
        isolation_level=None
    )

    db.row_factory = _u15_sql.Row

    try:

        if path not in _UNIT15_DB_INITIALIZED:

            with _UNIT15_DB_INIT_LOCK:

                if path not in _UNIT15_DB_INITIALIZED:

                    db.execute(
                        'PRAGMA journal_mode=WAL'
                    )

                    db.executescript("""

                    CREATE TABLE IF NOT EXISTS
                    unit15_runtime (

                        state_key TEXT PRIMARY KEY,

                        state_value TEXT,

                        updated_at INTEGER NOT NULL

                    );

                    CREATE TABLE IF NOT EXISTS
                    unit15_symbols (

                        demo_symbol TEXT PRIMARY KEY,

                        market_symbol TEXT,

                        first_seen INTEGER NOT NULL,

                        last_seen INTEGER NOT NULL

                    );

                    CREATE TABLE IF NOT EXISTS
                    unit15_equity (

                        time_ms INTEGER PRIMARY KEY,

                        equity TEXT NOT NULL,

                        field TEXT NOT NULL

                    );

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

                    );

                    CREATE TABLE IF NOT EXISTS
                    unit15_commands (

                        update_id INTEGER PRIMARY KEY,

                        command TEXT NOT NULL,

                        report_hours INTEGER NOT NULL,

                        state TEXT NOT NULL,

                        received_at INTEGER NOT NULL,

                        updated_at INTEGER NOT NULL

                    );

                    CREATE TABLE IF NOT EXISTS
                    unit15_notifications (

                        notification_id TEXT PRIMARY KEY,

                        message TEXT NOT NULL,

                        state TEXT NOT NULL,

                        attempts INTEGER NOT NULL DEFAULT 0,

                        message_id TEXT,

                        created_at INTEGER NOT NULL,

                        updated_at INTEGER NOT NULL

                    );

                    """)

                    _UNIT15_DB_INITIALIZED.add(path)

        return db

    except Exception:

        db.close()

        raise


# ============================================================
# SHARED SQLITE READ AND WRITE
# REPORTING DATABASE ONLY
# ============================================================

def unit15_rows(
    sql,
    params=(),
    scope=None
):

    with _u15_closing(
        unit15_db(scope)
    ) as db:

        return [

            dict(row)

            for row in db.execute(
                sql,
                params
            ).fetchall()

        ]


def unit15_write(
    sql,
    params=(),
    scope=None
):

    with _u15_closing(
        unit15_db(scope)
    ) as db:

        return db.execute(
            sql,
            params
        ).rowcount


# ============================================================
# PERSISTENT RUNTIME STATE
# ============================================================

def unit15_state_get(
    key,
    default=None,
    scope=None
):

    rows = unit15_rows(

        """
        SELECT state_value

        FROM unit15_runtime

        WHERE state_key=?
        """,

        (key,),

        scope
    )

    return (

        _u15_json.loads(
            rows[0]['state_value']
        )

        if rows

        else default
    )


def unit15_state_set(
    key,
    value,
    scope=None
):

    unit15_write(

        """

        INSERT INTO unit15_runtime

        VALUES (?, ?, ?)

        ON CONFLICT(state_key)

        DO UPDATE SET

            state_value=excluded.state_value,

            updated_at=excluded.updated_at

        """,

        (
            key,

            _u15_json.dumps(
                value,
                default=str
            ),

            unit15_now_ms()
        ),

        scope
    )

    return value


# ============================================================
# PERSISTENT UNIVERSAL SYMBOL REGISTRATION
# ============================================================

def unit15_register_symbol():

    market, _ = unit15_active_symbols()

    symbol = unit15_active_order_symbol()

    if not symbol:

        return None

    now = unit15_now_ms()

    unit15_write(

        """

        INSERT INTO unit15_symbols (

            demo_symbol,

            market_symbol,

            first_seen,

            last_seen

        )

        VALUES (?, ?, ?, ?)

        ON CONFLICT(demo_symbol)

        DO UPDATE SET

            market_symbol=excluded.market_symbol,

            last_seen=excluded.last_seen

        """,

        (
            symbol,
            market,
            now,
            now
        )
    )

    return symbol


def unit15_registered_symbols():

    unit15_register_symbol()

    return [

        row['demo_symbol']

        for row in unit15_rows(

            """

            SELECT demo_symbol

            FROM unit15_symbols

            ORDER BY first_seen

            """

        )
    ]


# ============================================================
# PERSISTENT EQUITY SNAPSHOTS
# ============================================================

def unit15_save_equity(
    equity,
    field,
    time_ms=None
):

    equity = unit15_num(equity)

    if equity is None or equity < 0:

        raise ValueError(
            'UNIT 15 INVALID EQUITY'
        )

    timestamp = int(

        unit15_now_ms()

        if time_ms is None

        else time_ms
    )

    unit15_write(

        """

        INSERT OR REPLACE INTO unit15_equity (

            time_ms,

            equity,

            field

        )

        VALUES (?, ?, ?)

        """,

        (
            timestamp,
            str(equity),
            str(field)
        )
    )

    return {

        'time_ms': timestamp,

        'equity': equity,

        'field': str(field),

    }


def unit15_equity_boundary(
    boundary_ms,
    tolerance_ms=360000
):

    rows = unit15_rows(

        """

        SELECT time_ms, equity, field

        FROM unit15_equity

        WHERE time_ms BETWEEN ? AND ?

        ORDER BY ABS(time_ms - ?)

        LIMIT 1

        """,

        (

            boundary_ms - tolerance_ms,

            boundary_ms + tolerance_ms,

            boundary_ms

        )
    )

    if not rows:

        return None

    row = rows[0]

    row['equity'] = _U15_D(
        row['equity']
    )

    return row


# ============================================================
# PERSISTENT REPORT DELIVERY RECORDS
# ============================================================

def unit15_register_report(
    report_key,
    hours,
    notification,
    window_end
):

    now = unit15_now_ms()

    unit15_write(

        """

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

        VALUES (?, ?, ?, ?, 'PENDING', ?, ?)

        """,

        (

            report_key,

            int(hours),

            notification,

            int(window_end),

            now,

            now

        )
    )

    return report_key


def unit15_report_record(report_key):

    rows = unit15_rows(

        """

        SELECT *

        FROM unit15_report_delivery

        WHERE report_key=?

        """,

        (report_key,)
    )

    return rows[0] if rows else None


def unit15_report_delivered(report_key):

    record = unit15_report_record(
        report_key
    )

    return bool(

        record

        and record['state'] == 'DELIVERED'

    )


def unit15_update_delivery(
    report_key,
    delivered,
    message_id=None,
    error=None
):

    unit15_write(

        """

        UPDATE unit15_report_delivery

        SET

            state=?,

            attempts=attempts+1,

            message_id=COALESCE(?, message_id),

            last_error=?,

            updated_at=?

        WHERE report_key=?

        AND state!='DELIVERED'

        """,

        (

            'DELIVERED'
            if delivered
            else 'PENDING',

            message_id,

            error,

            unit15_now_ms(),

            report_key

        )
    )


# ============================================================
# PERSISTENT TELEGRAM COMMAND RECORDS
# ============================================================

def unit15_store_command(
    update_id,
    command,
    hours
):

    now = unit15_now_ms()

    unit15_write(

        """

        INSERT OR IGNORE INTO unit15_commands (

            update_id,

            command,

            report_hours,

            state,

            received_at,

            updated_at

        )

        VALUES (?, ?, ?, 'PENDING', ?, ?)

        """,

        (

            int(update_id),

            command,

            int(hours),

            now,

            now

        )
    )


def unit15_pending_commands():

    return unit15_rows(

        """

        SELECT *

        FROM unit15_commands

        WHERE state='PENDING'

        ORDER BY update_id

        """

    )


def unit15_complete_command(update_id):

    unit15_write(

        """

        UPDATE unit15_commands

        SET

            state='DELIVERED',

            updated_at=?

        WHERE update_id=?

        """,

        (

            unit15_now_ms(),

            int(update_id)

        )
    )


# ============================================================
# SHARED NOTIFICATION QUEUE
# COMPATIBLE WITH CONTINUOUS SCAN V5
# ============================================================

def unit15_queue_notification(
    notification_id,
    message
):

    now = unit15_now_ms()

    unit15_write(

        """

        INSERT OR IGNORE INTO
        unit15_notifications (

            notification_id,

            message,

            state,

            created_at,

            updated_at

        )

        VALUES (?, ?, 'PENDING', ?, ?)

        """,

        (

            str(notification_id),

            str(message),

            now,

            now

        )
    )

    return notification_id


def unit15_pending_notifications(
    scope=None
):

    return unit15_rows(

        """

        SELECT *

        FROM unit15_notifications

        WHERE state='PENDING'

        ORDER BY created_at, notification_id

        """,

        scope=scope
    )


def unit15_update_notification(
    notification_id,
    delivered,
    message_id=None,
    scope=None
):

    unit15_write(

        """

        UPDATE unit15_notifications

        SET

            state=?,

            attempts=attempts+1,

            message_id=COALESCE(?, message_id),

            updated_at=?

        WHERE notification_id=?

        AND state!='DELIVERED'

        """,

        (

            'DELIVERED'
            if delivered
            else 'PENDING',

            message_id,

            unit15_now_ms(),

            str(notification_id)

        ),

        scope
    )


# ============================================================
# END COMPLETE UNIT 15 V8
# PART 1 OF 3
#
# PART 2 FOLLOWS
# EXCHANGE HISTORY AND PERFORMANCE REPORTS
#
# ZERO INDENTATION
# ============================================================
    

# ============================================================
# COMPLETE UNIT 15 V8
# PART 2 OF 3
# EXCHANGE HISTORY, EQUITY AND PERFORMANCE
# ============================================================


# ============================================================
# EXCHANGE ORDER NORMALIZATION HELPERS
# ============================================================

def unit15_order_quantity(order):

    return unit15_num(
        unit15_value(
            order,
            'executedQty',
            'filledQty',
            'filledSize',
            'executedQuantity',
            'dealSize',
            'cumExecQty'
        )
    )


def unit15_order_identity(order):

    return unit15_value(
        order,
        'orderId',
        'order_id',
        'id',
        'clientOrderId',
        'newClientOrderId',
        'clientOid'
    )


def unit15_order_timestamp(order):

    return unit15_ms(
        unit15_value(
            order,
            'lastFillTime',
            'fillTime',
            'updateTime',
            'updatedAt',
            'createdTime',
            'createTime',
            'cTime',
            'ctime',
            'createdAt',
            'timestamp',
            'time'
        )
    )


# ============================================================
# UNIVERSAL EXCHANGE ORDER HISTORY
# ============================================================

def unit15_history(demo_symbol=None):

    symbol = str(
        demo_symbol
        or unit15_active_order_symbol()
    ).upper()

    scope = unit15_scope()

    limit = (
        1000
        if scope == 'DEMO'
        else 100
    )

    orders = {}

    signatures = set()

    complete = False

    for page in range(20):

        batch = unit15_response_records(
            unit15_get(
                _UNIT15_HISTORY,
                {
                    'symbol': symbol,
                    'limit': limit,
                    'page': page,
                }
            )
        )

        if unit15_scope() != scope:

            raise RuntimeError(
                'UNIT 15 ACCOUNT CHANGED DURING HISTORY READ'
            )

        signature = tuple(
            sorted(
                str(unit15_order_identity(row))
                for row in batch
                if isinstance(row, dict)
            )
        )

        if signature and signature in signatures:

            break

        signatures.add(signature)

        for i, order in enumerate(batch):

            if not isinstance(order, dict):

                continue

            if str(
                order.get('symbol')
                or symbol
            ).upper() != symbol:

                continue

            record = dict(
                order,
                symbol=symbol
            )

            oid = unit15_order_identity(record)

            key = (
                str(oid)
                if oid is not None
                else f'UNKNOWN:{page}:{i}'
            )

            old = orders.get(key)

            revision = (
                unit15_order_quantity(record)
                or _U15_D(0),

                unit15_order_timestamp(record)
                or 0
            )

            if old is None or revision >= (

                unit15_order_quantity(old)
                or _U15_D(0),

                unit15_order_timestamp(old)
                or 0

            ):

                orders[key] = record

        if len(batch) < limit:

            complete = True

            break

    records = list(orders.values())

    # --------------------------------------------------------
    # REUSE EXISTING UNIT 13 TRADE HISTORY ENRICHMENT
    # --------------------------------------------------------

    trade_reader = globals().get(
        'unit_13_v4_trades'
    )

    merge = globals().get(
        'unit_13_merge_trade_history'
    )

    if callable(trade_reader) and callable(merge):

        try:

            merged = merge(
                records,
                trade_reader(symbol)
            )

            if isinstance(merged, list):

                records = merged

        except Exception as exc:

            print(
                'UNIT 15 TRADE HISTORY ENRICHMENT ERROR =',
                type(exc).__name__,
                flush=True
            )

    if unit15_scope() != scope:

        raise RuntimeError(
            'UNIT 15 ACCOUNT CHANGED DURING HISTORY READ'
        )

    print(
        'UNIT 15 HISTORY SYMBOL =',
        symbol,
        'RECORDS =',
        len(records),
        'PAGINATION COMPLETE =',
        complete,
        flush=True
    )

    return records, complete


# ============================================================
# ACCOUNT-WIDE EXCHANGE POSITIONS
# ============================================================

def unit15_account_positions():

    path = globals().get(
        'UNIT14_V3_POSITION',
        '/capi/v3/sim/position/allPosition'
    )

    rows = unit15_response_records(
        unit15_get(path)
    )

    positions = []

    for row in rows:

        if not isinstance(row, dict):

            continue

        qty = unit15_num(
            unit15_value(
                row,
                'size',
                'positionAmt',
                'quantity',
                'total'
            )
        )

        if qty is None or qty == 0:

            continue

        symbol = str(
            row.get('symbol')
            or ''
        ).upper()

        side = str(
            unit15_value(
                row,
                'positionSide',
                'side',
                'holdSide'
            )
            or ''
        ).upper()

        positions.append({

            'symbol': symbol,

            'side': side,

            'quantity': abs(qty),

            'position_id': unit15_value(
                row,
                'positionId',
                'position_id',
                'id'
            ),

            'order_id': unit15_value(
                row,
                'orderId',
                'openOrderId',
                'entryOrderId'
            ),

            'entry_price': unit15_num(
                unit15_value(
                    row,
                    'entryPrice',
                    'avgPrice',
                    'averageOpenPrice'
                )
            ),

            'mark_price': unit15_num(
                unit15_value(
                    row,
                    'markPrice',
                    'mark_price'
                )
            ),

            'leverage': unit15_num(
                row.get('leverage')
            ),

            'unrealized_pnl': unit15_num(
                unit15_value(
                    row,
                    'unrealizedPnl',
                    'unrealizedPNL',
                    'unrealizedProfit',
                    'unrealizedPL'
                )
            ),

        })

    return positions


# ============================================================
# MULTI-SYMBOL ORDER HISTORY
# ============================================================

def unit15_all_history():

    combined = []

    failures = {}

    complete = True

    scope = unit15_scope()

    symbols = set(
        unit15_registered_symbols()
    )

    positions = None

    try:

        positions = unit15_account_positions()

        symbols.update(
            p['symbol']
            for p in positions
            if p['symbol']
        )

        now = unit15_now_ms()

        for symbol in symbols:

            if symbol:

                unit15_write(

                    """

                    INSERT OR IGNORE INTO
                    unit15_symbols (

                        demo_symbol,

                        market_symbol,

                        first_seen,

                        last_seen

                    )

                    VALUES (?, ?, ?, ?)

                    """,

                    (
                        symbol,
                        None,
                        now,
                        now
                    ),

                    scope
                )

    except Exception as exc:

        failures['ACCOUNT_POSITIONS'] = (
            type(exc).__name__
        )

    for symbol in sorted(symbols):

        try:

            orders, verified = unit15_history(
                symbol
            )

            combined.extend(orders)

            complete = (
                complete
                and verified
            )

        except Exception as exc:

            complete = False

            failures[symbol] = (
                type(exc).__name__
            )

    if unit15_scope() != scope:

        raise RuntimeError(
            'UNIT 15 ACCOUNT CHANGED DURING REPORT'
        )

    if not symbols:

        complete = False

    return {

        'orders': combined,

        'complete': complete,

        'symbols': sorted(symbols),

        'failures': failures,

        'positions': positions,

    }


# ============================================================
# CONFIRMED FULL AND PARTIAL ORDER FILLS
# ============================================================

def unit15_parse_order(order):

    D = _U15_D

    if not isinstance(order, dict):

        return None, 'INVALID_RECORD'

    qty = unit15_order_quantity(order)

    if qty is None or qty <= 0:

        return None, 'NO_CONFIRMED_FILL'

    price = unit15_num(
        unit15_value(
            order,
            'avgPrice',
            'averagePrice',
            'avgFillPrice',
            'fillPrice',
            'priceAvg',
            'executedPrice'
        )
    )

    if price is None or price <= 0:

        return None, 'INVALID_PRICE'

    ts = unit15_order_timestamp(order)

    if ts is None:

        return None, 'INVALID_TIMESTAMP'

    oid = unit15_order_identity(order)

    if oid is None:

        return None, 'MISSING_ORDER_ID'

    symbol = str(
        order.get('symbol')
        or ''
    ).strip().upper()

    if not symbol:

        return None, 'MISSING_SYMBOL'

    side = str(
        unit15_value(
            order,
            'side',
            'orderSide'
        )
        or ''
    ).upper()

    direction = str(
        unit15_value(
            order,
            'positionSide',
            'holdSide',
            'posSide'
        )
        or ''
    ).upper()

    action = str(
        unit15_value(
            order,
            'tradeSide',
            'tradeType',
            'offset'
        )
        or ''
    ).upper()

    if (

        direction in ('LONG', 'SHORT')

        and action not in ('OPEN', 'CLOSE')

    ):

        if side in ('BUY', 'SELL'):

            action = (

                'OPEN'

                if (
                    (direction == 'LONG')
                    ==
                    (side == 'BUY')
                )

                else 'CLOSE'

            )

    if (

        direction not in ('LONG', 'SHORT')

        or action not in ('OPEN', 'CLOSE')

    ):

        return None, 'UNRESOLVED_DIRECTION'

    status = str(
        unit15_value(
            order,
            'status',
            'state',
            'orderStatus'
        )
        or ''
    ).upper()

    full = status in (

        'FILLED',

        'FULLY_FILLED',

        'FULL_FILLED',

        'FULLFILL',

    )

    if not status:

        original = unit15_num(
            unit15_value(
                order,
                'quantity',
                'origQty',
                'orderQty'
            )
        )

        full = (

            original is not None

            and original > 0

            and qty >= original

        )

    exchange_id = unit15_value(
        order,
        'orderId',
        'order_id',
        'id'
    )

    return {

        'id': str(oid),

        'exchange_order_id': (
            str(exchange_id)
            if exchange_id is not None
            else None
        ),

        'client_id': str(
            unit15_value(
                order,
                'clientOrderId',
                'newClientOrderId',
                'clientOid'
            )
            or ''
        ),

        'position_id': unit15_value(
            order,
            'positionId',
            'position_id'
        ),

        'symbol': symbol,

        'time': ts,

        'qty': qty,

        'price': price,

        'direction': direction,

        'action': action,

        'status': status,

        'fully_filled': full,

        'partial_fill': not full,

        'has_fill_time': (
            unit15_value(
                order,
                'lastFillTime',
                'fillTime'
            )
            is not None
        ),

        'created_time': unit15_ms(
            unit15_value(
                order,
                'createdTime',
                'createTime',
                'cTime',
                'createdAt'
            )
        ),

    }, None


# ============================================================
# UNIVERSAL CONTRACT MULTIPLIER
# ============================================================

def unit15_contract_multiplier(symbol):

    symbol = str(symbol).upper()

    config = globals().get(
        'FRESH_RECONSTRUCTION_CONFIG',
        {}
    )

    precision = config.get(
        'market_precision',
        {}
    )

    market, _ = unit15_active_symbols()

    specification_symbol = str(
        precision.get('specifications_symbol')
        or market
    ).upper()

    if (

        symbol == unit15_active_order_symbol()

        and specification_symbol in (
            market,
            symbol
        )

    ):

        multiplier = unit15_num(
            precision.get('contract_multiplier')
        )

        if multiplier is not None and multiplier > 0:

            unit15_state_set(
                'MULTIPLIER:' + symbol,
                str(multiplier)
            )

            return multiplier

    saved = unit15_num(
        unit15_state_get(
            'MULTIPLIER:' + symbol
        )
    )

    return (

        saved

        if saved is not None and saved > 0

        else None

    )


# ============================================================
# INDEPENDENT LONG AND SHORT EXCHANGE ACCOUNTING
# FRACTIONAL ORDER QUANTITIES PRESERVED
# ============================================================

def unit15_analyze(
    orders,
    history_complete,
    start_ms,
    end_ms
):

    D = _U15_D

    reasons = _U15_Counter()

    normalized = {}

    for order in orders:

        fill, error = unit15_parse_order(
            order
        )

        if fill is None:

            reasons[error] += 1

            continue

        key = (
            fill['symbol'],
            fill['id']
        )

        old = normalized.get(key)

        if old is None or (

            fill['qty'],
            fill['time']

        ) >= (

            old['qty'],
            old['time']

        ):

            normalized[key] = fill

    fills = sorted(

        normalized.values(),

        key=lambda x: (
            x['time'],
            x['id']
        )

    )

    positions = {}

    cycles = []

    multipliers = {}

    symbol_results = {}

    unmatched = 0

    window_fills = 0

    window_full = 0

    window_partial = 0

    realized_window = D(0)

    unknown_multiplier = set()

    for fill in fills:

        if fill['time'] >= end_ms:

            continue

        symbol = fill['symbol']

        direction = fill['direction']

        key = (
            symbol,
            direction
        )

        qty = fill['qty']

        price = fill['price']

        inside = (
            start_ms
            <= fill['time']
            < end_ms
        )

        if inside:

            window_fills += 1

            window_full += int(
                fill['fully_filled']
            )

            window_partial += int(
                fill['partial_fill']
            )

            if not fill['has_fill_time']:

                reasons['ORDER_TIME_USED'] += 1

            if (

                fill['partial_fill']

                or (

                    fill['created_time'] is not None

                    and fill['created_time'] < start_ms

                )

            ):

                reasons[
                    'CUMULATIVE_FILL_TIME_APPROXIMATION'
                ] += 1

        if symbol not in multipliers:

            try:

                multipliers[symbol] = (
                    unit15_contract_multiplier(symbol)
                )

            except Exception:

                multipliers[symbol] = None

        multiplier = multipliers[symbol]

        if multiplier is None:

            unknown_multiplier.add(symbol)

        p = positions.setdefault(

            key,

            {

                'qty': D(0),

                'cost': D(0),

                'pnl': D(0),

                'unknown': False,

            }

        )

        # ----------------------------------------------------
        # OPEN OR INCREASE POSITION
        # ----------------------------------------------------

        if fill['action'] == 'OPEN':

            p['qty'] += qty

            p['cost'] += qty * price

            continue

        # ----------------------------------------------------
        # ACCOUNTING FOR UNMATCHED HISTORICAL CLOSES
        # REPORTING ONLY
        # ----------------------------------------------------

        if p['qty'] <= 0 or qty > p['qty']:

            unmatched += 1

            p.update(

                qty=D(0),

                cost=D(0),

                pnl=D(0),

                unknown=True

            )

            continue

        average = p['cost'] / p['qty']

        # ----------------------------------------------------
        # LONG AND SHORT GROSS P&L
        # ----------------------------------------------------

        raw_pnl = (

            (price - average)

            if direction == 'LONG'

            else (average - price)

        ) * qty

        if multiplier is None:

            p['unknown'] = True

        else:

            pnl = raw_pnl * multiplier

            p['pnl'] += pnl

            if inside and not p['unknown']:

                realized_window += pnl

        # ----------------------------------------------------
        # REMAINING EXCHANGE POSITION
        # ----------------------------------------------------

        p['qty'] -= qty

        p['cost'] = average * p['qty']

        # ----------------------------------------------------
        # COMPLETED EXCHANGE POSITION CYCLE
        # ----------------------------------------------------

        if p['qty'] == 0:

            if inside and not p['unknown']:

                cycles.append({

                    'symbol': symbol,

                    'direction': direction,

                    'pnl': p['pnl'],

                    'closed_at': fill['time'],

                })

            p.update(

                qty=D(0),

                cost=D(0),

                pnl=D(0),

                unknown=False

            )

    # --------------------------------------------------------
    # COMPLETED CYCLE PROFIT AND LOSS
    # --------------------------------------------------------

    profit = sum(

        (

            x['pnl']

            for x in cycles

            if x['pnl'] > 0

        ),

        D(0)

    )

    loss = sum(

        (

            -x['pnl']

            for x in cycles

            if x['pnl'] < 0

        ),

        D(0)

    )

    # --------------------------------------------------------
    # INDIVIDUAL SYMBOL PERFORMANCE
    # --------------------------------------------------------

    for item in cycles:

        row = symbol_results.setdefault(

            item['symbol'],

            {

                'cycles': 0,

                'wins': 0,

                'losses': 0,

                'breakeven': 0,

                'gross_pnl': D(0),

            }

        )

        row['cycles'] += 1

        row['wins'] += int(
            item['pnl'] > 0
        )

        row['losses'] += int(
            item['pnl'] < 0
        )

        row['breakeven'] += int(
            item['pnl'] == 0
        )

        row['gross_pnl'] += item['pnl']

    return {

        'orders': len(orders),

        'executed_orders': window_fills,

        'fully_filled': window_full,

        'partially_filled': window_partial,

        'cycles': len(cycles),

        'wins': sum(
            x['pnl'] > 0
            for x in cycles
        ),

        'losses': sum(
            x['pnl'] < 0
            for x in cycles
        ),

        'breakeven': sum(
            x['pnl'] == 0
            for x in cycles
        ),

        'gross_profit': profit,

        'gross_loss': loss,

        'gross_pnl': profit - loss,

        'realized_window_pnl': realized_window,

        'unmatched': unmatched,

        'history_complete': bool(history_complete),

        'provisional': bool(

            not history_complete

            or unmatched

            or unknown_multiplier

            or any(
                k != 'NO_CONFIRMED_FILL'
                for k in reasons
            )

        ),

        'unknown_multiplier': sorted(
            unknown_multiplier
        ),

        'symbol_results': symbol_results,

        'diagnostics': dict(reasons),

    }


# ============================================================
# EXCHANGE ACCOUNT BALANCE
# ============================================================

def unit15_account_balance():

    asset = unit15_asset()

    rows = unit15_response_records(
        unit15_get(_UNIT15_BALANCE)
    )

    for row in rows:

        if (
            not isinstance(row, dict)
            or str(
                row.get("asset") or ""
            ).upper() != asset
        ):

            continue

        def first_number(*names):

            for name in names:

                value = unit15_num(
                    row.get(name)
                )

                if value is not None:

                    return value

            return None

        wallet = first_number(
            "balance",
            "walletBalance",
            "totalWalletBalance"
        )

        pnl = first_number(
            "unrealizePnl",
            "unrealizedPnl",
            "unrealizedPNL",
            "unrealizedProfit"
        )

        equity = None

        equity_field = None

        for name in (
            "equity",
            "accountEquity",
            "totalEquity",
            "marginBalance"
        ):

            value = unit15_num(
                row.get(name)
            )

            if value is not None:

                equity = value

                equity_field = name

                break

        if (
            equity is None
            and wallet is not None
            and pnl is not None
        ):

            equity = wallet + pnl

            equity_field = (
                "BALANCE_PLUS_UNREALIZED_PNL"
            )

        return {

            "asset": asset,

            "available": first_number(
                "availableBalance",
                "available"
            ),

            "wallet": wallet,

            "equity": equity,

            "equity_field": equity_field,

            "unrealized_pnl": pnl,

        }

    raise RuntimeError(
        "UNIT 15 SETTLEMENT ASSET UNAVAILABLE"
    )


# ============================================================
# PERSISTENT ACCOUNT EQUITY
# ============================================================

def unit15_equity_snapshot():

    scope = unit15_scope()

    balance = unit15_account_balance()

    if unit15_scope() != scope:

        raise RuntimeError(
            'UNIT 15 ACCOUNT CHANGED DURING EQUITY READ'
        )

    equity = balance['equity']

    if equity is None:

        raise RuntimeError(
            'UNIT 15 EQUITY FIELD UNAVAILABLE'
        )

    return unit15_save_equity(

        equity,

        balance['equity_field']

    )


# ============================================================
# ACCOUNT EQUITY CHANGE AND ROI
# ============================================================

def unit15_equity_change(
    start_ms,
    end_ms
):

    a = unit15_equity_boundary(start_ms)

    b = unit15_equity_boundary(end_ms)

    if (

        a is None

        or b is None

        or a['field'] != b['field']

        or a['time_ms'] >= b['time_ms']

    ):

        return None

    change = b['equity'] - a['equity']

    roi = (

        change * _U15_D(100) / a['equity']

        if a['equity'] > 0

        else None

    )

    return {

        'starting': a['equity'],

        'ending': b['equity'],

        'change': change,

        'roi': roi,

        'starting_time_ms': a['time_ms'],

        'ending_time_ms': b['time_ms'],

        'field': a['field'],

    }


# ============================================================
# POSITION ID AND ENTRY ORDER ID ASSOCIATION
# REPORTING ONLY
# ============================================================

def unit15_position_order_ids(
    position,
    orders
):

    result = set()

    if position.get('order_id'):

        result.add(
            str(position['order_id'])
        )

    pid = position.get('position_id')

    if pid is None:

        return sorted(result)

    for order in orders:

        fill, _ = unit15_parse_order(order)

        if (

            fill

            and fill['action'] == 'OPEN'

            and fill['symbol'] == position['symbol']

            and fill['direction'] == position['side']

            and fill['position_id'] is not None

            and str(fill['position_id']) == str(pid)

            and fill['exchange_order_id']

        ):

            result.add(
                fill['exchange_order_id']
            )

    return sorted(result)


# ============================================================
# REPORT NUMBER FORMAT
# ============================================================

def unit15_fmt(value, signed=False):

    number = unit15_num(value)

    if number is None:

        return 'N/A'

    return format(

        number,

        '+.4f'
        if signed
        else '.4f'

    )


# ============================================================
# TELEGRAM PERFORMANCE REPORT FORMAT
# ============================================================

def unit15_income_cost_lines(start, end):

    try:
        config = FRESH_RECONSTRUCTION_CONFIG

        body = {
            "startTime": int(start.timestamp() * 1000),
            "endTime": int(end.timestamp() * 1000),
            "limit": 100
        }

        seen = set()
        cursors = set()
        totals = {}

        for _ in range(100):

            http, data = unit_12_v5_request(
                "POST",
                "/capi/v3/account/income",
                body,
                config=config
            )

            if http != 200 or not isinstance(data, dict):
                raise ValueError("INCOME_HTTP_" + str(http))

            data = data.get("data", data)

            if not isinstance(data.get("items"), list):
                raise ValueError("INCOME_RESPONSE_UNAVAILABLE")

            for row in data["items"]:

                bill = str(row["billId"])

                if bill in seen:
                    continue

                seen.add(bill)

                key = (
                    str(row["asset"]),
                    str(row["incomeType"])
                )

                item = totals.setdefault(
                    key, [Decimal(0), Decimal(0), 0, 0]
                )

                income = Decimal(str(row["income"]))

                if not income.is_finite():
                    raise ValueError("INVALID_INCOME")

                item[0] += income

                if row.get("fillFee") is not None:

                    fee = Decimal(str(row["fillFee"]))

                    if not fee.is_finite():
                        raise ValueError("INVALID_FILL_FEE")

                    item[1] += fee
                    item[3] += 1

                item[2] += 1

            if data.get("hasNextPage") is False:
                break

            cursor = data["nextKey"]

            key = (
                int(cursor["nextKeyId"]),
                int(cursor["nextKeyTime"])
            )

            if key in cursors:
                raise ValueError("REPEATED_INCOME_CURSOR")

            cursors.add(key)

            body.update(
                nextKeyId=key[0],
                nextKeyTime=key[1]
            )

        else:
            raise ValueError("INCOME_PAGINATION_INCOMPLETE")

        lines = ["", "ACTUAL ACCOUNT BILL COST AUDIT"]

        for (asset, kind), values in sorted(totals.items()):

            income, fee, count, fee_count = values

            lines.append(
                f"{kind} {asset}: income={income:+f}; "
                f"fillFee(raw)={fee:+f}; records={count}; "
                f"fee fields={fee_count}"
            )

        if not totals:
            lines.append("No account bills returned in window.")

        lines.append(
            "Net cycle P&L remains unverified; "
            "bill amounts not attributed to individual virtual positions."
        )

        return lines

    except Exception as exc:

        return [
            "Account bill cost audit unavailable: " + str(exc),
            "Fees/funding and net trading P&L: Unverified"
        ]
        
def unit15_format_report(
    hours,
    notification,
    start,
    end,
    summary,
    equity,
    symbols
):

    asset = unit15_asset()

    count = summary['cycles']

    wins = summary['wins']

    winrate = (

        f'{wins * 100 / count:.2f}%'

        if count

        else 'N/A'

    )

    lines = [

        f'WEEX {unit15_scope()} TRADING PERFORMANCE',

        f'Notification: {notification}',

        f'Period: {hours}h',

        f'Window: {start:%Y-%m-%d %H:%M} '
        f'to {end:%Y-%m-%d %H:%M} WAT',

        'Symbols: ' + (
            ', '.join(symbols)
            or 'N/A'
        ),

        f"History orders scanned: {summary['orders']}",

        f"Executed orders: {summary['executed_orders']}",

        f"Fully filled: {summary['fully_filled']}",

        f"Partially filled: {summary['partially_filled']}",

        '',

        'COMPLETED EXCHANGE POSITION CYCLES',

        f'Completed cycles: {count}',

        f'Winning cycles: {wins}',

        f"Losing cycles: {summary['losses']}",

        f"Break-even: {summary['breakeven']}",

        f'Gross win rate: {winrate}',

        f"Gross profit: "
        f"{unit15_fmt(summary['gross_profit'])} {asset}",

        f"Gross loss: "
        f"{unit15_fmt(summary['gross_loss'])} {asset}",

        f"Gross cycle P&L: "
        f"{unit15_fmt(summary['gross_pnl'], True)} {asset}",

        f"Realized gross P&L in window: "
        f"{unit15_fmt(summary['realized_window_pnl'], True)} {asset}",

        f"Unmatched closes: {summary['unmatched']}",

        f"History pagination complete: "
        f"{summary['history_complete']}",

        f"Provisional: {summary['provisional']}",

        'Exchange order-history estimates; '
        'not independent virtual-lot cycle totals.',

        *unit15_income_cost_lines(start, end),

    ]

    if summary['unknown_multiplier']:

        lines.append(

            'Missing contract multiplier: '

            + ', '.join(
                summary['unknown_multiplier']
            )

        )

    for symbol, item in summary[
        'symbol_results'
    ].items():

        lines.append(

            f"{symbol}: {item['cycles']} cycles | "

            f"W:{item['wins']} L:{item['losses']} | "

            f"{unit15_fmt(item['gross_pnl'], True)} {asset}"

        )

    if summary['diagnostics']:

        lines.append(

            'History diagnostics: '

            + ', '.join(

                f'{k}={v}'

                for k, v in summary['diagnostics'].items()

            )

        )

    lines.extend([

        '',

        'EQUITY-BASED PERFORMANCE',

    ])

    if equity is None:

        lines.extend([

            'Starting equity: N/A',

            'Ending equity: N/A',

            'Equity change: N/A',

            'Equity ROI: N/A',

        ])

    else:

        lines.extend([

            f"Starting equity: "
            f"{unit15_fmt(equity['starting'])} {asset}",

            f"Ending equity: "
            f"{unit15_fmt(equity['ending'])} {asset}",

            f"Equity change: "
            f"{unit15_fmt(equity['change'], True)} {asset}",

            (
                'Equity ROI: N/A'

                if equity['roi'] is None

                else f"Equity ROI: "
                     f"{unit15_fmt(equity['roi'], True)}%"
            ),

            'Deposits/withdrawals: Unverified',

        ])

    return '\n'.join(lines)


# ============================================================
# CURRENT ACCOUNT AND OPEN POSITION REPORT
# ============================================================

def unit15_report_account_section(history):

    asset = unit15_asset()

    lines = [

        '',

        'CURRENT ACCOUNT SNAPSHOT',

    ]

    try:

        account = unit15_account_balance()

        for label, key in (

            ('Available', 'available'),

            ('Wallet', 'wallet'),

            ('Equity', 'equity'),

            ('Unrealized P&L', 'unrealized_pnl'),

        ):

            lines.append(

                f'{label}: '

                f'{unit15_fmt(account[key])} {asset}'

            )

    except Exception:

        lines.append(
            'Account balance: N/A'
        )

    positions = history.get('positions')

    if positions is None:

        lines.append(
            'Open exchange positions: N/A'
        )

    else:

        lines.append(
            f'Open exchange positions: {len(positions)}'
        )

        for p in positions:

            ids = unit15_position_order_ids(

                p,

                history['orders']

            )

            lines.extend([

                f"{p['symbol']} {p['side']} "
                f"| Qty: {p['quantity']}",

                f"Position ID: "
                f"{p['position_id'] or 'N/A'}",

                'Entry order ID(s): '
                + (
                    ', '.join(ids)
                    or 'N/A'
                ),

                f"Entry: "
                f"{p['entry_price'] if p['entry_price'] is not None else 'N/A'}",

                f"Mark: "
                f"{p['mark_price'] if p['mark_price'] is not None else 'N/A'}",

                f"Leverage: "
                f"{p['leverage'] if p['leverage'] is not None else 'N/A'}",

                f"Unrealized P&L: "
                f"{unit15_fmt(p['unrealized_pnl'], True)} {asset}",

            ])

    return '\n'.join(lines)


# ============================================================
# COMPLETE AUTOMATIC AND ON-DEMAND REPORT GENERATION
# ============================================================

def unit15_report(
    hours=8,
    notification='ON_DEMAND',
    end=None,
    report_key=None
):

    global _UNIT15_LAST_REPORT

    if hours not in (1, 8, 24):

        raise ValueError(
            'UNIT 15 INVALID REPORT HOURS'
        )

    if not _UNIT15_LOCK.acquire(
        blocking=False
    ):

        return False

    scope = unit15_scope()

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

        report_key = (

            report_key

            or f'{notification}:{hours}:{end_ms}'

        )

        unit15_register_report(

            report_key,

            hours,

            notification,

            end_ms

        )

        if unit15_report_delivered(report_key):

            return True

        payload_key = (
            'REPORT_PAYLOAD:' + report_key
        )

        cursor_key = (
            'REPORT_CURSOR:' + report_key
        )

        payload = unit15_state_get(

            payload_key,

            scope=scope

        )

        if not isinstance(payload, dict):

            history = unit15_all_history()

            summary = unit15_analyze(

                history['orders'],

                history['complete'],

                start_ms,

                end_ms

            )

            equity = unit15_equity_change(

                start_ms,

                end_ms

            )

            report = unit15_format_report(

                hours,

                notification,

                start,

                end,

                summary,

                equity,

                history['symbols']

            )

            report += (

                '\n'

                + unit15_report_account_section(history)

            )

            if history['failures']:

                report += (

                    '\nUnavailable data: '

                    + ', '.join(history['failures'])

                )

            if unit15_scope() != scope:

                return False

            print(
                report,
                flush=True
            )

            # ------------------------------------------------
            # TELEGRAM MESSAGE LENGTH MANAGEMENT
            # ------------------------------------------------

            chunks = []

            while report:

                cut = min(
                    3500,
                    len(report)
                )

                if len(report) > cut:

                    newline = report.rfind(
                        '\n',
                        0,
                        cut
                    )

                    if newline > 0:

                        cut = newline + 1

                chunks.append(
                    report[:cut].rstrip()
                )

                report = report[cut:]

            payload = {

                'messages': chunks,

                'summary': summary,

            }

            unit15_state_set(

                payload_key,

                payload,

                scope

            )

        # ----------------------------------------------------
        # RESUME FROM LAST RECORDED TELEGRAM DELIVERY
        # ----------------------------------------------------

        progress = unit15_state_get(

            cursor_key,

            0,

            scope

        )

        cursor = (

            int(progress.get('sent', 0))

            if isinstance(progress, dict)

            else int(progress)

        )

        message_id = (

            progress.get('message_id')

            if isinstance(progress, dict)

            else None

        )

        for index, message in enumerate(
            payload['messages']
        ):

            if index < cursor:

                continue

            if unit15_scope() != scope:

                return False

            delivery = unit15_send_message(
                message
            )

            if not delivery['delivered']:

                if unit15_scope() == scope:

                    unit15_update_delivery(

                        report_key,

                        False,

                        error=delivery.get('error')

                    )

                return False

            message_id = delivery.get(
                'message_id'
            )

            unit15_state_set(

                cursor_key,

                {

                    'sent': index + 1,

                    'message_id': message_id,

                },

                scope

            )

        if unit15_scope() != scope:

            return False

        # ----------------------------------------------------
        # COMPLETE SUCCESSFUL REPORT DELIVERY
        # ----------------------------------------------------

        unit15_update_delivery(

            report_key,

            True,

            message_id=message_id

        )

        _UNIT15_LAST_REPORT = payload['summary']

        unit15_state_set(

            'LAST_REPORT',

            _UNIT15_LAST_REPORT,

            scope

        )

        return True

    except Exception as exc:

        print(

            'UNIT 15 REPORT ERROR =',

            type(exc).__name__,

            str(exc)[:150],

            flush=True

        )

        if (

            report_key is not None

            and unit15_scope() == scope

        ):

            try:

                unit15_update_delivery(

                    report_key,

                    False,

                    error=str(exc)[:150]

                )

            except Exception:

                pass

        return False

    finally:

        _UNIT15_LOCK.release()


# ============================================================
# END COMPLETE UNIT 15 V8
# PART 2 OF 3
#
# PART 3 FOLLOWS
# TELEGRAM WORKER, SCHEDULER AND EXECUTION HANDOVER
#
# ZERO INDENTATION
# ============================================================
    


# ============================================================
# COMPLETE UNIT 15 V8
# PART 3 OF 3
# TELEGRAM, WORKER, SCHEDULER AND SCAN HANDOVER
# ============================================================

import queue as _u15_queue

_UNIT15_HANDOVER_QUEUE = _u15_queue.SimpleQueue()


# ============================================================
# INDEPENDENT REPORTING HEALTH
# ============================================================

def unit15_health_set(component, error=None):

    with _UNIT15_HEALTH_LOCK:

        _UNIT15_HEALTH[component] = {

            'error': (
                str(error)[:250]
                if error
                else None
            ),

            'updated_at': unit15_now_ms(),

        }


def unit15_health_errors():

    with _UNIT15_HEALTH_LOCK:

        return [

            name + ':' + item['error']

            for name, item in _UNIT15_HEALTH.items()

            if item.get('error')

        ]


# ============================================================
# TELEGRAM API
# ============================================================

def unit15_telegram_api(method, values):

    token = _u15_os.getenv(
        'TELEGRAM_BOT_TOKEN',
        ''
    ).strip()

    if not token:

        raise RuntimeError(
            'TELEGRAM_TOKEN_MISSING'
        )

    request = _u15_http.Request(

        'https://api.telegram.org/bot'
        + token
        + '/'
        + method,

        data=_u15_url.urlencode(
            values
        ).encode('utf-8'),

        method='POST'

    )

    try:

        with _u15_http.urlopen(
            request,
            timeout=20
        ) as response:

            reply = _u15_json.loads(
                response.read().decode('utf-8')
            )

    except _u15_error.HTTPError as exc:

        description = ''

        try:

            description = str(

                _u15_json.loads(
                    exc.read().decode('utf-8')
                ).get('description', '')

            )

        except Exception:

            pass

        raise RuntimeError(

            f'TELEGRAM HTTP {exc.code} '

            + description.replace(
                token,
                '[REDACTED]'
            )[:200]

        ) from None

    except Exception as exc:

        raise RuntimeError(

            'TELEGRAM CONNECTION '

            + type(exc).__name__

        ) from None

    if not isinstance(reply, dict):

        raise RuntimeError(
            'TELEGRAM INVALID RESPONSE'
        )

    if reply.get('ok') is not True:

        description = str(
            reply.get('description', '')
        ).replace(
            token,
            '[REDACTED]'
        )

        raise RuntimeError(

            f"TELEGRAM API "
            f"{reply.get('error_code', 'UNKNOWN')} "
            f"{description[:200]}"

        )

    return reply


# ============================================================
# TELEGRAM MESSAGE DELIVERY
# ============================================================

def unit15_send_message(
    message,
    attempts=3
):

    chat_id = _u15_os.getenv(
        'TELEGRAM_CHAT_ID',
        ''
    ).strip()

    if not chat_id:

        error = 'TELEGRAM_CHAT_ID_MISSING'

        unit15_health_set(
            'TELEGRAM_SEND',
            error
        )

        return {

            'delivered': False,

            'message_id': None,

            'error': error,

        }

    last_error = None

    for attempt in range(
        1,
        attempts + 1
    ):

        try:

            reply = unit15_telegram_api(

                'sendMessage',

                {

                    'chat_id': chat_id,

                    'text': str(message),

                }

            )

            mid = reply.get(
                'result',
                {}
            ).get('message_id')

            if mid is None:

                raise RuntimeError(
                    'TELEGRAM MESSAGE ID MISSING'
                )

            unit15_health_set(
                'TELEGRAM_SEND'
            )

            return {

                'delivered': True,

                'message_id': str(mid),

                'error': None,

            }

        except Exception as exc:

            last_error = str(exc)[:250]

            unit15_health_set(
                'TELEGRAM_SEND',
                last_error
            )

            print(

                'UNIT 15 TELEGRAM ERROR =',

                last_error,

                flush=True

            )

            if any(

                code in last_error

                for code in (

                    'HTTP 400',

                    'HTTP 401',

                    'HTTP 403',

                    'HTTP 429',

                    'API 400',

                    'API 401',

                    'API 403',

                    'API 429',

                    'TOKEN_MISSING',

                )

            ):

                break

            if attempt < attempts:

                _u15_time.sleep(
                    3 * attempt
                )

    return {

        'delivered': False,

        'message_id': None,

        'error': last_error,

    }


def unit15_telegram(message):

    return bool(

        unit15_send_message(
            message
        )['delivered']

    )


# ============================================================
# PERSISTENT NOTIFICATION DELIVERY
# DEMO AND LIVE REPORTING DATABASES
# ============================================================

def unit15_flush_notifications():

    if not _UNIT15_NOTIFICATION_LOCK.acquire(
        blocking=False
    ):

        return 0

    count = 0

    try:

        for scope in (
            'DEMO',
            'LIVE'
        ):

            if not _u15_os.path.exists(
                unit15_database_path(scope)
            ):

                continue

            for record in (
                unit15_pending_notifications(scope)[:20]
            ):

                delivery = unit15_send_message(

                    record['message'],

                    attempts=1

                )

                unit15_update_notification(

                    record['notification_id'],

                    delivery['delivered'],

                    delivery.get('message_id'),

                    scope

                )

                if delivery['delivered']:

                    count += 1

                else:

                    return count

        return count

    finally:

        _UNIT15_NOTIFICATION_LOCK.release()


# ============================================================
# INDEPENDENT FIVE-MINUTE EQUITY POLLING
# ============================================================

def unit15_poll_equity():

    scope = unit15_scope()

    now = _u15_time.monotonic()

    last = _UNIT15_LAST_EQUITY_POLL.get(
        scope
    )

    if (

        last is not None

        and now - last < _UNIT15_EQUITY_POLL_SECONDS

    ):

        return None

    _UNIT15_LAST_EQUITY_POLL[scope] = now

    try:

        snapshot = unit15_equity_snapshot()

        unit15_health_set('EQUITY')

        print(

            'UNIT 15 EQUITY SNAPSHOT =',

            snapshot['equity'],

            unit15_asset(),

            flush=True

        )

        return snapshot

    except Exception as exc:

        unit15_health_set(
            'EQUITY',
            str(exc)
        )

        print(

            'UNIT 15 EQUITY ERROR =',

            type(exc).__name__,

            flush=True

        )

        return None


# ============================================================
# ON-DEMAND TELEGRAM REPORT COMMANDS
# ============================================================

# ============================================================
# UNIT 15 TELEGRAM POLLING RECONCILIATION
# ============================================================

def unit15_get_updates(query):

    try:

        return unit15_telegram_api(

            'getUpdates',

            query
        )

    except RuntimeError as exc:

        error = str(exc).lower()

        if (

            '409' not in error

            or 'webhook is active' not in error
        ):

            raise

        owner = _u15_os.getenv(

            'UNIT15_TELEGRAM_POLL_OWNER',

            ''

        ).strip().upper()

        if owner != 'RENDER':

            raise RuntimeError(

                'TELEGRAM HTTP 409: webhook active. '

                'Select Render polling ownership '

                'or disable on-demand polling.'

            ) from None

        reply = unit15_telegram_api(
            "getWebhookInfo",
            {}
        )

        info = reply.get('result')

        if not isinstance(info, dict):

            raise RuntimeError(

                'TELEGRAM WEBHOOK INFO INVALID'
            )

        if info.get('url'):

            removed = unit15_telegram_api(

                'deleteWebhook',

                {
                    'drop_pending_updates': 'false'
                }
            )

            if removed.get('result') is not True:

                raise RuntimeError(

                    'TELEGRAM WEBHOOK REMOVAL NOT CONFIRMED'
                )

            reply = unit15_telegram_api(

                'getWebhookInfo',

                {}
            )

            if (

                not isinstance(reply.get('result'), dict)

                or reply['result'].get('url')
            ):

                raise RuntimeError(

                    'TELEGRAM WEBHOOK STILL ACTIVE'
                )

            print(

                'UNIT 15 TELEGRAM WEBHOOK REMOVED',

                'PENDING UPDATES RETAINED',

                flush=True
            )

        return unit15_telegram_api(

            'getUpdates',

            query
        )
def unit15_poll_commands():

    global _UNIT15_NEXT_POLL

    if not UNIT15_ON_DEMAND:

        return []

    now = _u15_time.monotonic()

    if now < _UNIT15_NEXT_POLL:

        return []

    chat_id = _u15_os.getenv(
        'TELEGRAM_CHAT_ID',
        ''
    ).strip()

    if not chat_id or not _u15_os.getenv(
        'TELEGRAM_BOT_TOKEN',
        ''
    ).strip():

        unit15_health_set(

            'TELEGRAM_POLL',

            'TELEGRAM CONFIGURATION MISSING'

        )

        _UNIT15_NEXT_POLL = now + 60

        return []

    # Telegram offset is shared between demo and live.

    offset = unit15_state_get(

        'TELEGRAM_OFFSET',

        None,

        'DEMO'

    )

    params = {

        'timeout': 0,

        'limit': 100,

    }

    if offset is not None:

        params['offset'] = int(offset)

    try:

        updates = unit15_get_updates(
            params
        ).get(
            'result',
            []
        )

        if not isinstance(updates, list):

            raise RuntimeError(
                'TELEGRAM INVALID UPDATES'
            )

        aliases = {

            '/report': 8,

            '/report1h': 1,

            '/report8h': 8,

            '/report24h': 24,

        }

        received = []

        for update in sorted(

            updates,

            key=lambda item: item.get(
                'update_id',
                0
            )

        ):

            uid = update.get('update_id')

            if uid is None:

                continue

            uid = int(uid)

            message = (

                update.get('message')

                or update.get('edited_message')

                or {}

            )

            sender = str(

                (
                    message.get('chat')
                    or {}
                ).get('id')

            )

            if sender == chat_id:

                text = str(
                    message.get('text')
                    or ''
                ).strip()

                command = (

                    text.split(' ', 1)[0]

                    .split('@', 1)[0]

                    .lower()

                )

                hours = aliases.get(command)

                if hours is not None:

                    unit15_store_command(

                        uid,

                        command,

                        hours

                    )

                    received.append(hours)

                    print(

                        'UNIT 15 COMMAND RECEIVED =',

                        command,

                        flush=True

                    )

            offset = max(

                int(offset or 0),

                uid + 1

            )

            unit15_state_set(

                'TELEGRAM_OFFSET',

                offset,

                'DEMO'

            )

        unit15_health_set('TELEGRAM_POLL')

        _UNIT15_NEXT_POLL = (

            _u15_time.monotonic()

            + _UNIT15_POLL_SECONDS

        )

        return received

    except Exception as exc:

        unit15_health_set(

            'TELEGRAM_POLL',

            str(exc)

        )

        _UNIT15_NEXT_POLL = (

            _u15_time.monotonic()

            + 60

        )

        print(

            'UNIT 15 TELEGRAM POLL ERROR =',

            str(exc)[:200],

            flush=True

        )

        return []


# ============================================================
# PERSISTENT ON-DEMAND COMMAND EXECUTION
# ============================================================

def unit15_process_commands():

    if not UNIT15_ON_DEMAND:

        return 0

    count = 0

    scope = unit15_scope()

    for record in (
        unit15_pending_commands()[:10]
    ):

        if unit15_scope() != scope:

            break

        uid = int(record['update_id'])

        key = 'COMMAND:' + str(uid)

        end = _U15_DT.fromtimestamp(

            record['received_at'] / 1000,

            tz=_UNIT15_TZ

        )

        if unit15_report_delivered(key) or unit15_report(

            hours=record['report_hours'],

            notification='ON_DEMAND',

            end=end,

            report_key=key

        ):

            if unit15_scope() != scope:

                break

            unit15_complete_command(uid)

            count += 1

    return count


# ============================================================
# AUTOMATIC 8-HOUR REPORT SCHEDULING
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

                tzinfo=_UNIT15_TZ

            )

            minutes = (

                now - slot

            ).total_seconds() / 60

            if 0 <= minutes <= _UNIT15_CATCHUP_MINUTES:

                slots.append(slot)

    return sorted(slots)


def unit15_register_due_reports():

    if not UNIT15_8H_ENABLED:

        return 0

    count = 0

    for slot in unit15_due_slots(
        unit15_now()
    ):

        key = (

            'SCHEDULED:'

            + slot.strftime('%Y-%m-%d %H:%M')

        )

        if unit15_report_record(key) is None:

            unit15_register_report(

                key,

                8,

                'SCHEDULED_8H',

                int(slot.timestamp() * 1000)

            )

            count += 1

    return count


def unit15_pending_scheduled_reports():

    return unit15_rows(

        """

        SELECT *

        FROM unit15_report_delivery

        WHERE state='PENDING'

        AND notification='SCHEDULED_8H'

        ORDER BY window_end

        """

    )


def unit15_process_scheduled_reports():

    if not UNIT15_8H_ENABLED:

        return 0

    unit15_register_due_reports()

    count = 0

    scope = unit15_scope()

    for record in (
        unit15_pending_scheduled_reports()[:3]
    ):

        if unit15_scope() != scope:

            break

        end = _U15_DT.fromtimestamp(

            record['window_end'] / 1000,

            tz=_UNIT15_TZ

        )

        if unit15_report(

            8,

            'SCHEDULED_8H',

            end,

            record['report_key']

        ):

            count += 1

    return count


# ============================================================
# MANUAL DEMO CONTROLLER STATUS
# REPORTING ONLY
# ============================================================

def unit15_manual_controller_status():

    command = _u15_os.getenv(

        'DEMO_POSITION_CONTROL',

        'OFF'

    ).strip().upper()

    valid = {

        'OFF',

        'INSPECT',

        'STATUS',

        'CLOSE_LONG',

        'CLOSE_SHORT',

        'CLOSE_ALL',

    }

    return {

        'manual_controller_available': callable(
            globals().get('dpc_process')
        ),

        'manual_command': command,

        'manual_command_valid': command in valid,

        'manual_close_armed': unit15_flag(
            'DEMO_CONTROL_ARM',
            'NO'
        ),

        'manual_control_active': command != 'OFF',

        'reporting_independent': True,

        'exchange_write': False,

    }


# ============================================================
# PERSISTENT CONFIRMED EXECUTION NOTIFICATION QUEUE
# ============================================================

def unit15_queue_scoped_notification(
    notification_id,
    message,
    scope
):

    now = unit15_now_ms()

    return unit15_write(

        """

        INSERT OR IGNORE INTO
        unit15_notifications (

            notification_id,

            message,

            state,

            created_at,

            updated_at

        )

        VALUES (?, ?, 'PENDING', ?, ?)

        """,

        (

            str(notification_id),

            str(message),

            now,

            now

        ),

        scope

    ) > 0


def unit15_confirmed_quantity(execution):

    value = execution.get(
        'attempt_confirmed_filled'
    )

    if value is None:

        value = unit15_value(

            execution,

            'confirmed_filled',

            'confirmed_quantity',

            'filled_quantity',

            'executedQty',

            'filledQty'

        )

    return unit15_num(value)


def unit15_quantity_text(value):

    return format(

        _U15_D(str(value)).normalize(),

        'f'

    )


# ============================================================
# CONFIRMED EXECUTION NOTIFICATIONS
# ============================================================

def unit15_queue_execution_notice(
    symbol,
    side,
    action,
    execution,
    scope=None
):

    if not isinstance(execution, dict):

        return False

    scope = scope or unit15_scope()

    filled = unit15_confirmed_quantity(
        execution
    )

    order_id = unit15_value(

        execution,

        'exchange_order_id',

        'order_id',

        'orderId'

    )

    if filled is None or filled <= 0 or not order_id:

        return False

    symbol = str(

        execution.get('symbol')

        or symbol

        or ''

    ).upper()

    side = str(

        execution.get('position_side')

        or side

        or ''

    ).upper()

    action = str(

        action

        or execution.get('action')

        or ''

    ).upper()

    if not symbol or not action:

        return False

    quantity = unit15_quantity_text(filled)

    legacy = (
        f'EXECUTION:{symbol}:{action}:{order_id}'
    )

    # Preserve notification records generated
    # by the previous Unit 15.

    old = unit15_rows(

        """

        SELECT message

        FROM unit15_notifications

        WHERE notification_id=?

        """,

        (legacy,),

        scope

    )

    for row in old:

        for line in row['message'].splitlines():

            if line.startswith(
                'Confirmed quantity:'
            ):

                old_qty = unit15_num(

                    line.split(':', 1)[1].strip()

                )

                if old_qty is not None and old_qty >= filled:

                    return False

    notification_id = (

        legacy

        + ':'

        + quantity

    )

    message = (

        f'WEEX {scope} EXECUTION\n'

        f'Symbol: {symbol}\n'

        f'Position: {side}\n'

        f'Action: {action}\n'

        f'Confirmed quantity: {quantity}\n'

        f'Order ID: {order_id}'

    )

    if execution.get('cycle_id'):

        message += (

            '\nCycle ID: '

            + str(execution['cycle_id'])

        )

    return unit15_queue_scoped_notification(

        notification_id,

        message,

        scope

    )


# ============================================================
# UNIT 14 V7 CONFIRMED TRANSACTION HANDOVER
# H1, H2, R1, R2, B1-B5, BREAK-EVEN AND TP3
# ============================================================

def unit15_process_unit14_result(
    unit_14_result,
    scope=None
):

    if not isinstance(unit_14_result, dict):

        return {

            'received': False,

            'notifications': 0,

        }

    scope = scope or unit15_scope()

    symbol = (

        unit_14_result.get('symbol')

        or unit15_active_order_symbol()

    )

    count = 0

    records = {}

    authoritative = set()

    # --------------------------------------------------------
    # NORMALIZE ACTUAL CONFIRMED ORDER RECORDS
    # --------------------------------------------------------

    def collect(
        record,
        fallback_symbol=None,
        side=None,
        action=None,
        persisted=False
    ):

        if not isinstance(record, dict):

            return

        row = dict(record)

        row['symbol'] = (

            row.get('symbol')

            or fallback_symbol

            or symbol

        )

        row['position_side'] = (

            row.get('position_side')

            or row.get('side')

            or side

        )

        row['action'] = (

            row.get('action')

            or action

            or row.get('stage')

        )

        oid = unit15_value(

            row,

            'exchange_order_id',

            'order_id',

            'orderId'

        )

        qty = unit15_confirmed_quantity(row)

        if not oid or qty is None or qty <= 0:

            return

        key = (

            row['symbol'],

            str(oid),

            str(row['action']).upper()

        )

        old = records.get(key)

        if key in authoritative and not persisted:

            return

        if (

            old is None

            or persisted

            or qty > unit15_confirmed_quantity(old)

        ):

            records[key] = row

        if persisted:

            authoritative.add(key)

    # --------------------------------------------------------
    # UNIT 14 V7 PERSISTENT CONFIRMED TRANSACTIONS
    # --------------------------------------------------------

    for row in (

        unit_14_result.get('confirmed_transactions')

        or []

    ):

        collect(
            row,
            persisted=True
        )

    # --------------------------------------------------------
    # CURRENT EXECUTION EVENTS
    # --------------------------------------------------------

    for row in (

        unit_14_result.get('execution_events')

        or []

    ):

        collect(row)

    # --------------------------------------------------------
    # EXISTING AND LEGACY POSITION RESULTS
    # --------------------------------------------------------

    for outcome in (

        unit_14_result.get('position_results')

        or [unit_14_result]

    ):

        if not isinstance(outcome, dict):

            continue

        sym = (

            outcome.get('symbol')

            or symbol

        )

        side = str(

            outcome.get('position_side')

            or outcome.get('original_side')

            or ''

        ).upper()

        other = {

            'LONG': 'SHORT',

            'SHORT': 'LONG',

        }.get(side, '')

        for row in (

            outcome.get('execution_events')

            or []

        ):

            collect(
                row,
                sym,
                side
            )

        stage = str(

            outcome.get('stage')

            or ''

        ).upper()

        # ----------------------------------------------------
        # HEDGE AND RECOVERY
        # ----------------------------------------------------

        if stage in (
            'H1',
            'H2',
            'R1',
            'R2'
        ):

            hedge = stage.startswith('H')

            collect(

                outcome.get('close_record'),

                sym,

                side if hedge else other,

                stage + '-C'

            )

            collect(

                outcome.get('open_record'),

                sym,

                other if hedge else side,

                stage + (
                    '-H'
                    if hedge
                    else '-O'
                )

            )

        # ----------------------------------------------------
        # BACKUP EXECUTIONS
        # ----------------------------------------------------

        backup = outcome.get(
            'backup_execution'
        )

        if isinstance(backup, dict):

            backup_stage = str(

                outcome.get('backup_submitted_stage')

                or ''

            )

            action = (

                backup.get('action')

                or (

                    backup_stage

                    if backup_stage.startswith('B')

                    else 'B' + backup_stage

                )

            )

            collect(

                backup,

                sym,

                side,

                action

            )

        # ----------------------------------------------------
        # BREAK-EVEN AND TP3
        # ----------------------------------------------------

        collect(

            outcome.get('breakeven_execution'),

            sym,

            side,

            'BE-C'

        )

        collect(

            outcome.get('tp3_execution'),

            sym,

            side,

            'TP3-C'

        )

    for row in records.values():

        count += int(

            unit15_queue_execution_notice(

                row['symbol'],

                row.get('position_side'),

                row.get('action'),

                row,

                scope

            )

        )

    return {

        'received': True,

        'notifications': count,

    }


# ============================================================
# UNIT 13 CONFIRMED TP NOTIFICATIONS
# SAME NOTIFICATION IDs AS CONTINUOUS SCAN V5
# ============================================================

def unit15_process_unit13_result(
    unit13,
    scope=None
):

    if not isinstance(unit13, dict):

        return 0

    scope = scope or unit15_scope()

    count = 0

    for row in (

        unit13.get('tp_confirmed_transactions')

        or []

    ):

        if not isinstance(row, dict):

            continue

        stage = str(

            row.get('stage')

            or row.get('action')

            or ''

        ).upper().removesuffix('-C')

        if stage not in (
            'TP1',
            'TP2'
        ):

            continue

        filled = unit15_confirmed_quantity(row)

        oid = unit15_value(

            row,

            'exchange_order_id',

            'order_id',

            'orderId'

        )

        if filled is None or filled <= 0 or not oid:

            continue

        symbol = row.get('symbol')

        side = (

            row.get('position_side')

            or row.get('side')

        )

        quantity = unit15_quantity_text(filled)

        prefix = (

            'UNIT13:'

            if scope == 'DEMO'

            else 'UNIT13:LIVE:'

        )

        notification_id = prefix + ':'.join(

            map(

                str,

                (

                    symbol,

                    side,

                    stage,

                    oid,

                    quantity

                )

            )

        )

        message = (

            f'WEEX {scope} TP EXECUTION\n'

            f'Symbol: {symbol}\n'

            f'Position: {side}\n'

            f'Stage: {stage}\n'

            f'Confirmed filled quantity: {quantity}\n'

            f'Order ID: {oid}'

        )

        message += unit_13_tp_trailing_notification(
            row, scope
        )
        count += int(

            unit15_queue_scoped_notification(

                notification_id,

                message,

                scope

            )

        )

    return count


# ============================================================
# BACKGROUND EXECUTION NOTIFICATION HANDOVER
# ============================================================

def unit15_drain_handover():

    count = 0

    for _ in range(50):

        try:

            scope, unit13, unit14 = (
                _UNIT15_HANDOVER_QUEUE.get_nowait()
            )

        except _u15_queue.Empty:

            break

        try:

            count += unit15_process_unit13_result(

                unit13,

                scope

            )

            count += unit15_process_unit14_result(

                unit14,

                scope

            )['notifications']

        except Exception:

            _UNIT15_HANDOVER_QUEUE.put(

                (
                    scope,
                    unit13,
                    unit14
                )

            )

            raise

    return count


# ============================================================
# PERSISTENT STARTUP NOTIFICATION
# ============================================================

def unit15_startup_notification():

    if not UNIT15_STARTUP_NOTIFY:

        return False

    scope = unit15_scope()

    market, demo = unit15_active_symbols()

    message = (

        f'WEEX {scope} UNIT 15 V8\n'

        'Reporting worker started\n'

        f'Market symbol: {market}\n'

        f'Active order symbol: '
        f'{unit15_active_order_symbol()}\n'

        'Schedule: 05:00 / 13:00 / 21:00 WAT\n'

        'Commands: /report, /report1h, '
        '/report8h, /report24h\n'

        'Reporting independent of BOT_MODE\n'

        f'Startup time: '
        f'{unit15_now():%Y-%m-%d %H:%M:%S} WAT'

    )

    return unit15_queue_scoped_notification(

        'UNIT15:STARTUP:V8:' + scope,

        message,

        scope

    )


# ============================================================
# INDEPENDENT REPORTING WORKER TASKS
# ============================================================

def unit15_worker_task(
    component,
    function,
    clear_health=True
):

    try:

        result = function()

        if clear_health:

            unit15_health_set(component)

        return result

    except Exception as exc:

        unit15_health_set(

            component,

            str(exc)

        )

        print(

            'UNIT 15',

            component,

            'ERROR =',

            type(exc).__name__,

            flush=True

        )

        return None


def unit15_worker_symbol():

    symbol = unit15_register_symbol()

    if symbol:

        unit15_contract_multiplier(
            symbol
        )

    return symbol


# ============================================================
# INDEPENDENT REPORTING WORKER
# ============================================================

def unit15_worker():

    print(

        'UNIT 15 V8 REPORTING WORKER STARTED',

        flush=True

    )

    print(

        'UNIT 15 SCHEDULE = '
        '05:00 / 13:00 / 21:00 WAT',

        flush=True

    )

    print(

        'UNIT 15 EXCHANGE WRITE = NONE',

        flush=True

    )

    seen_scopes = set()

    while True:

        scope = unit15_worker_task(

            'SCOPE',

            unit15_scope

        )

        # ----------------------------------------------------
        # STARTUP NOTIFICATIONS
        # ----------------------------------------------------

        if scope is not None and scope not in seen_scopes:

            started = unit15_worker_task(

                'STARTUP',

                unit15_startup_notification

            )

            if started is not None:

                seen_scopes.add(scope)

        # ----------------------------------------------------
        # SYMBOL REGISTRATION
        # ----------------------------------------------------

        unit15_worker_task(

            'SYMBOL',

            unit15_worker_symbol

        )

        # ----------------------------------------------------
        # UNIT 13 AND UNIT 14 HANDOVER
        # ----------------------------------------------------

        unit15_worker_task(

            'HANDOVER',

            unit15_drain_handover

        )

        # ----------------------------------------------------
        # EQUITY SNAPSHOTS
        # ----------------------------------------------------

        unit15_worker_task(

            'EQUITY',

            unit15_poll_equity,

            False

        )

        # ----------------------------------------------------
        # PERSISTENT NOTIFICATION DELIVERY
        # ----------------------------------------------------

        unit15_worker_task(

            'NOTIFICATIONS',

            unit15_flush_notifications

        )

        # ----------------------------------------------------
        # ON-DEMAND TELEGRAM COMMANDS
        # ----------------------------------------------------

        if UNIT15_ON_DEMAND:

            unit15_worker_task(

                'TELEGRAM_POLL',

                unit15_poll_commands,

                False

            )

            unit15_worker_task(

                'COMMAND_EXECUTION',

                unit15_process_commands

            )

        # ----------------------------------------------------
        # AUTOMATIC REPORTS
        # ----------------------------------------------------

        if UNIT15_8H_ENABLED:

            unit15_worker_task(

                'SCHEDULER',

                unit15_process_scheduled_reports

            )

        _u15_time.sleep(
            _UNIT15_POLL_SECONDS
        )


# ============================================================
# SINGLE INDEPENDENT REPORTING WORKER
# ============================================================

def unit15_start_worker():

    global _UNIT15_THREAD

    if not UNIT15_ENABLED:

        return 'DISABLED'

    with _UNIT15_WORKER_LOCK:

        if (

            _UNIT15_THREAD is not None

            and _UNIT15_THREAD.is_alive()

        ):

            return 'RUNNING'

        _UNIT15_THREAD = _u15_thread.Thread(

            target=unit15_worker,

            name='WEEX-UNIT15-REPORTING',

            daemon=True

        )

        _UNIT15_THREAD.start()

    return 'RUNNING'


# ============================================================
# CONTINUOUS SCAN V5 HANDOVER
# NO EXCHANGE READ OR WRITE IN THIS ADAPTER
# ============================================================

def fresh_unit_15_hybrid_adapter(
    config,
    unit_14_result
):

    received = (

        unit_14_result

        if isinstance(unit_14_result, dict)

        else {}

    )

    scope = unit15_scope()

    errors = []

    status = 'DISABLED'

    notification_result = {

        'received': isinstance(
            unit_14_result,
            dict
        ),

        'queued': False,

        'notifications': 0,

        'asynchronous': True,

    }

    if UNIT15_ENABLED:

        try:

            unit13 = globals().get(

                'FRESH_RECONSTRUCTION_UNIT_13_RESULT',

                {}

            )

            handover_scope = str(

                received.get('exchange_environment')

                or scope

            ).upper()

            handover_scope = (

                'LIVE'

                if handover_scope in (
                    'LIVE',
                    'REAL',
                    'CASH'
                )

                else 'DEMO'

            )

            _UNIT15_HANDOVER_QUEUE.put(

                (

                    handover_scope,

                    unit13,

                    received

                )

            )

            notification_result['queued'] = True

            status = unit15_start_worker()

        except Exception as exc:

            status = 'WORKER_START_ERROR'

            errors.append(

                'WORKER:'

                + type(exc).__name__

            )

        errors.extend(

            unit15_health_errors()

        )

    manual_status = unit15_manual_controller_status()

    reporting_health = (

        'DISABLED'

        if status == 'DISABLED'

        else 'DEGRADED'

        if errors

        else 'NO_KNOWN_ERRORS'

    )

    print(

        'UNIT 15 HYBRID ADAPTER STATUS =',

        status,

        flush=True

    )

    print(

        'UNIT 15 MANUAL CONTROLLER =',

        manual_status['manual_command'],

        flush=True

    )

    print(

        'UNIT 15 REPORTING HEALTH =',

        reporting_health,

        flush=True

    )

    return {

        'unit': 15,

        'version': 'V8',

        'status': status,

        'unit_14_status': received.get('status'),

        'unit_14_position_results': received.get(

            'position_results',

            []

        ),

        'unit_14_exchange_write': bool(

            received.get(
                'exchange_write',
                False
            )

        ),

        'exchange_write': False,

        'real_cash_execution': False,

        'exchange_environment': scope,

        'scheduled_8h_enabled': UNIT15_8H_ENABLED,

        'on_demand_enabled': UNIT15_ON_DEMAND,

        'performance_report_hours': (

            1,

            8,

            24

        ),

        'timezone': 'Africa/Lagos',

        'manual_controller': manual_status,

        'notification_result': notification_result,

        'reporting_independent': True,

        'reporting_health': reporting_health,

        'errors': errors,

    }


# ============================================================
# UNIT 15 INITIALIZATION
# NO MANDATORY DATABASE OR EXCHANGE VALIDATION
# ============================================================

# Legacy compatibility field indicates definitions
# loaded, not live exchange validation.

FRESH_UNIT_15_VALIDATION_READY = True

FRESH_RECONSTRUCTION_UNIT_15_RESULT = {

    'unit': 15,

    'version': 'V8',

    'status': 'READY',

    'reporting_independent': True,

    'exchange_write': False,

    'errors': [],

}

try:

    FRESH_RECONSTRUCTION_UNIT_15_RESULT = (

        fresh_unit_15_hybrid_adapter(

            globals().get(

                'FRESH_RECONSTRUCTION_CONFIG',

                {}

            ),

            globals().get(

                'FRESH_RECONSTRUCTION_UNIT_14_RESULT',

                {}

            )

        )

    )

except Exception as _u15_init_error:

    FRESH_RECONSTRUCTION_UNIT_15_RESULT.update(

        status='REPORTING_START_ERROR',

        errors=[
            str(_u15_init_error)
        ]

    )

    print(

        'UNIT 15 STARTUP ERROR =',

        type(_u15_init_error).__name__,

        flush=True

    )

print(

    'FRESH RECONSTRUCTION UNIT 15 V8 STATUS =',

    FRESH_RECONSTRUCTION_UNIT_15_RESULT.get(
        'status'
    ),

    flush=True

)


# ============================================================
# END COMPLETE UNIT 15 V8
# CONTINUOUS SCAN CONTROLLER V5 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# COMPLETE CONTINUOUS SCAN CONTROLLER V5
# PART 1 OF 3
# RUNTIME AND CONFIGURATION
# ZERO INDENTATION
# ============================================================

import os as _scan_os
import time as _scan_time
import threading as _scan_thread
import traceback as _scan_traceback
import urllib.request as _scan_http
import urllib.parse as _scan_url
import json

from datetime import datetime as _SCAN_DT, timezone
from zoneinfo import ZoneInfo as _SCAN_Zone
from decimal import Decimal, ROUND_DOWN, ROUND_CEILING, ROUND_FLOOR


SCAN_TZ = _SCAN_Zone('Africa/Lagos')
SCAN_LOCK = _scan_thread.Lock()
SCAN_NUMBER = 0
SCAN_LAST_MARKET_SUCCESS = None
SCAN_LAST_MANAGEMENT_SUCCESS = None
SCAN_LAST_STATUS = 'NOT_STARTED'
SCAN_LAST_ATR_SYMBOL = None
SCAN_LAST_ATR_TIME = None


# ============================================================
# ADJUSTABLE SCAN INTERVAL
# ============================================================

def scan_interval():

    raw = _scan_os.getenv(
        'SCAN_INTERVAL_SECONDS',
        '30'
    )

    try:

        value = float(raw)

        if not (0 < value < float('inf')):
            raise ValueError('INVALID_INTERVAL')

        return value

    except (
        TypeError,
        ValueError,
        OverflowError
    ):

        print(
            'SCAN INTERVAL INVALID; USING 30 SECONDS:',
            raw,
            flush=True
        )

        return 30.0


SCAN_INTERVAL_SECONDS = scan_interval()


# ============================================================
# DECIMAL AND PRECISION HELPERS
# ============================================================

def scan_decimal(value):

    number = Decimal(str(value))

    if not number.is_finite():
        raise ValueError('NONFINITE_DECIMAL')

    return number


def scan_positive_decimal(value, name):

    number = scan_decimal(value)

    if number <= 0:
        raise ValueError('INVALID_' + name)

    return number


def scan_floor(value, step):

    step = scan_positive_decimal(
        step,
        'STEP'
    )

    return (
        scan_decimal(value) / step
    ).to_integral_value(
        rounding=ROUND_DOWN
    ) * step


def scan_ceil(value, step):

    step = scan_positive_decimal(
        step,
        'STEP'
    )

    return (
        scan_decimal(value) / step
    ).to_integral_value(
        rounding=ROUND_CEILING
    ) * step


def scan_config_amount(value):

    return format(
        scan_decimal(value).normalize(),
        'f'
    )


def scan_config_timestamp():

    return _SCAN_DT.now(
        timezone.utc
    ).isoformat()


# ============================================================
# DEMO AND LIVE EXECUTION ENVIRONMENT
# ============================================================

def scan_scope(config=None):

    config = config or globals().get(
        'FRESH_RECONSTRUCTION_CONFIG',
        {}
    )

    if callable(
        globals().get('unit_13_scope')
    ):

        return str(
            unit_13_scope()
        ).upper()

    return str(
        config.get(
            'exchange',
            {}
        ).get(
            'execution_environment'
        )
        or config.get(
            'execution_environment'
        )
        or 'DEMO'
    ).upper()


# ============================================================
# INDEPENDENT UNIT 12 IDLE AND ERROR HANDOVER
# ============================================================

def scan_idle_unit12_result(reason):

    return {
        'unit': 12,
        'status': 'IDLE',
        'skip_reason': str(reason),
        'active_mode': 'NONE',
        'direction': 'NONE',
        'signal_qualified': False,
        'execution_intent': False,
        'execution_authorized': False,
        'position_exists': False,
        'demo_submission_attempted': False,
        'demo_submission_completed': False,
        'real_submission_attempted': False,
        'exchange_write': False,
        'management_path_permitted': True,
        'execution_environment': scan_scope()
    }


def scan_error_unit12_result(reason):

    result = scan_idle_unit12_result(
        reason
    )

    result.update(
        status='ERROR',
        execution_error=str(reason)
    )

    return result


# ============================================================
# UNIVERSAL PRECISION INDEX CONVERSION
# POSITIVE, ZERO AND NEGATIVE PRECISION
# ============================================================

def scan_precision_step(value, name):

    if value is None or isinstance(
        value,
        bool
    ):

        raise ValueError(
            'INVALID_' + name
        )

    number = scan_decimal(value)

    if (
        number != number.to_integral_value()
        or not -18 <= number <= 18
    ):

        raise ValueError(
            'INVALID_' + name
        )

    return Decimal('1').scaleb(
        -int(number)
    )


# ============================================================
# UNIVERSAL EXCHANGE CONTRACT INFORMATION
# ============================================================

def scan_public_contract_information(
    config,
    symbol
):

    symbol = str(symbol).strip().upper()

    exchange = config.get(
        'exchange',
        {}
    )

    base = str(
        exchange.get('contract_base_url')
        or 'https://api-contract.weex.com'
    ).rstrip('/')

    url = (
        base
        + '/capi/v3/market/exchangeInfo?'
        + _scan_url.urlencode({
            'symbol': symbol
        })
    )

    request = _scan_http.Request(
        url,
        method='GET',
        headers={
            'Accept': 'application/json',
            'User-Agent': 'WEEX-Contract-Specs-V5'
        }
    )

    with _scan_http.urlopen(
        request,
        timeout=15
    ) as response:

        payload = json.loads(
            response.read().decode('utf-8')
        )

    if (

        isinstance(payload, dict)

        and isinstance(
            payload.get('data'),
            dict
        )
    ):

        payload = payload['data']

    rows = (
        payload.get('symbols', [])
        if isinstance(payload, dict)
        else payload
    )

    if not isinstance(rows, list):

        raise ValueError(
            'CONTRACT_SYMBOL_LIST_MISSING'
        )

    selected = next(

        (
            row

            for row in rows

            if isinstance(row, dict)

            and str(
                row.get('symbol', '')
            ).upper() == symbol
        ),

        None
    )

    if selected is None:

        raise ValueError(
            'SYMBOL_NOT_IN_EXCHANGE_INFO: '
            + symbol
        )

    return selected


# ============================================================
# UNIVERSAL CONTRACT NORMALIZATION
# ============================================================

def scan_normalize_contract(symbol, selected):

    specs = unit_8_contract_precision(
        selected
    )

    return {

        "quantity_step": float(
            specs["quantity_step"]
        ),

        "minimum_quantity": float(
            specs["minimum_quantity"]
        ),

        "price_step": float(
            specs["price_step"]
        ),

        "contract_multiplier": 1.0,

        "contract_value": float(
            specs["contract_value"]
        ),

        "specifications_symbol": symbol,

        "symbol_specifications_confirmed": True,

    }

# ============================================================
# UNIVERSAL SYMBOL SPECIFICATION LOADER
# ============================================================

def scan_load_symbol_specifications(
    config,
    symbol
):

    symbol = str(symbol).strip().upper()

    precision = config.setdefault(
        'market_precision',
        {}
    )

    previous_symbol = str(
        precision.get(
            'specifications_symbol',
            ''
        )
    ).upper()

    if previous_symbol != symbol:

        for key in (
            'quantity_step',
            'minimum_quantity',
            'price_step',
            'contract_multiplier',
            'contract_value',
            'specifications_symbol'
        ):

            precision.pop(key, None)

        precision[
            'symbol_specifications_confirmed'
        ] = False

    try:

        selected = scan_public_contract_information(
            config,
            symbol
        )

        print(

            "UNIT 9 EXCHANGE PRECISION FIELDS =",

            symbol,

            {

                key: selected.get(key)

                for key in (

                    "quantityPrecision",

                    "pricePrecision",

                    "size_increment",

                    "tick_size",

                    "minOrderSize",

                    "contractVal"

                )

            },

            flush=True

        )
        precision.update(
            scan_normalize_contract(
                symbol,
                selected
            )
        )

        for key in (
            'specifications_symbol',
            'quantity_step',
            'minimum_quantity',
            'price_step',
            'contract_value',
            'contract_multiplier'
        ):

            print(
                'UNIT 9',
                key.upper(),
                '=',
                precision[key],
                flush=True
            )

        print(
            'UNIT 9 CONTRACT SPECIFICATIONS = LOADED',
            flush=True
        )

        return True

    except Exception as exc:

        retained = (

            previous_symbol == symbol

            and all(
                key in precision
                for key in (
                    'quantity_step',
                    'minimum_quantity',
                    'price_step'
                )
            )

            and bool(
                precision.get(
                    'symbol_specifications_confirmed'
                )
            )
        )

        print(
            'UNIT 9 CONTRACT SPECIFICATIONS ERROR =',
            symbol,
            str(exc),
            'RETAINED SAME SYMBOL =',
            retained,
            flush=True
        )

        return retained


# Preserve the already reconstructed Unit 9 interface.

if not callable(
    globals().get(
        'unit_9_load_symbol_specifications'
    )
):

    unit_9_load_symbol_specifications = (
        scan_load_symbol_specifications
    )


def scan_contract_details(config):

    precision = config.get(
        'market_precision',
        {}
    )

    symbol = str(
        config['exchange']['market_symbol']
    ).upper()

    if str(
        precision.get(
            'specifications_symbol',
            ''
        )
    ).upper() != symbol:

        raise RuntimeError(
            'CONTRACT_SYMBOL_MISMATCH'
        )

    return {

        'symbol':
            symbol,

        'quantity_step':
            scan_positive_decimal(
                precision['quantity_step'],
                'QUANTITY_STEP'
            ),

        'minimum_quantity':
            scan_positive_decimal(
                precision['minimum_quantity'],
                'MINIMUM_QUANTITY'
            ),

        'price_step':
            scan_positive_decimal(
                precision['price_step'],
                'PRICE_STEP'
            ),

        'contract_multiplier':
            scan_positive_decimal(
                precision.get(
                    'contract_multiplier',
                    1
                ),
                'CONTRACT_MULTIPLIER'
            ),

        'confirmed':
            bool(
                precision.get(
                    'symbol_specifications_confirmed'
                )
            )
    }


# ============================================================
# RESULT ERROR REPORTING
# DIAGNOSTIC ONLY
# ============================================================

def scan_result_has_error(result):

    if not isinstance(result, dict):

        return True

    status = str(
        result.get('status', '')
    ).upper()

    if (

        'ERROR' in status

        or status in ('FAIL', 'FAILED')

        or result.get('execution_error')
    ):

        return True

    return any(

        scan_result_has_error(item)

        for item in result.get(
            'position_results',
            []
        ) or []

        if isinstance(item, dict)
    )


# ============================================================
# PRESERVE EXISTING CONFIGURATION SQLITE DATABASE
# ============================================================

def scan_configuration_db():

    db = unit_8_symbol_switch_db()

    db.execute("""
        CREATE TABLE IF NOT EXISTS
            scan_configuration_v3 (
            setting TEXT PRIMARY KEY,
            decision_key TEXT NOT NULL,
            status TEXT NOT NULL,
            requested TEXT,
            accepted TEXT,
            minimum TEXT,
            reason TEXT,
            updated_at TEXT NOT NULL
        )
    """)

    db.execute("""
        CREATE TABLE IF NOT EXISTS
            scan_configuration_history_v3 (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            setting TEXT NOT NULL,
            decision_key TEXT NOT NULL,
            status TEXT NOT NULL,
            requested TEXT,
            accepted TEXT,
            minimum TEXT,
            reason TEXT,
            created_at TEXT NOT NULL
        )
    """)

    db.commit()

    return db


def scan_configuration_read(setting):

    db = scan_configuration_db()

    try:

        row = db.execute("""
            SELECT
                decision_key,
                status,
                requested,
                accepted,
                minimum,
                reason
            FROM scan_configuration_v3
            WHERE setting = ?
        """, (
            setting,
        )).fetchone()

        if row is None:

            return None

        return {

            'decision_key':
                row[0],

            'status':
                row[1],

            'requested':
                json.loads(row[2])
                if row[2] is not None
                else None,

            'accepted':
                json.loads(row[3])
                if row[3] is not None
                else None,

            'minimum':
                json.loads(row[4])
                if row[4] is not None
                else None,

            'reason':
                row[5]
        }

    finally:

        db.close()


# ============================================================
# CONFIGURATION DECISION PERSISTENCE
# RECEIVE / CHECK / DECIDE / PERSIST / NOTIFY
# ============================================================

def scan_configuration_commit(
    setting,
    decision_key,
    status,
    requested,
    accepted,
    minimum,
    reason,
    message=None
):

    db = scan_configuration_db()

    try:

        db.execute('BEGIN IMMEDIATE')

        previous = db.execute("""
            SELECT decision_key, status
            FROM scan_configuration_v3
            WHERE setting = ?
        """, (
            setting,
        )).fetchone()

        changed = (

            previous is None

            or previous[0] != decision_key

            or previous[1] != status
        )

        already_notified = db.execute("""
            SELECT 1
            FROM scan_configuration_history_v3
            WHERE setting = ?
            AND decision_key = ?
            AND status = ?
            LIMIT 1
        """, (
            setting,
            decision_key,
            status
        )).fetchone()

        notify = changed and (
            setting == 'ENTRY_MARGIN'
            or already_notified is None
        )

        values = (
            setting,
            decision_key,
            status,
            json.dumps(
                requested,
                default=str
            ),
            json.dumps(
                accepted,
                default=str
            ),
            json.dumps(
                minimum,
                default=str
            ),
            reason,
            scan_config_timestamp()
        )

        db.execute("""
            INSERT INTO scan_configuration_v3 (
                setting,
                decision_key,
                status,
                requested,
                accepted,
                minimum,
                reason,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(setting)
            DO UPDATE SET
                decision_key = excluded.decision_key,
                status = excluded.status,
                requested = excluded.requested,
                accepted = excluded.accepted,
                minimum = excluded.minimum,
                reason = excluded.reason,
                updated_at = excluded.updated_at
        """, values)

        if changed:

            db.execute("""
                INSERT INTO
                    scan_configuration_history_v3 (
                    setting,
                    decision_key,
                    status,
                    requested,
                    accepted,
                    minimum,
                    reason,
                    created_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, values)

        if setting == 'ENTRY_MARGIN':

            accepted_states = (

                'ACCEPTED',

                'ACCEPTED_QUEUED',

                'QUEUED'
            )

            same_acceptance = (

                previous is not None

                and previous[0] == decision_key

                and previous[1] in accepted_states

                and status in accepted_states
            )

            notify = (

                changed

                and not same_acceptance
            )
        if message and notify:

            try:

                unit_8_symbol_event(
                    db,
                    setting + '_' + status,
                    message
                )

            except Exception as exc:

                print(
                    'SCAN CONFIGURATION NOTIFICATION QUEUE ERROR =',
                    str(exc),
                    flush=True
                )

        db.commit()

        return changed

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()


# ============================================================
# RESTORE PREVIOUSLY ACCEPTED TP CONFIGURATION
# ============================================================

def scan_previous_tp_values(config):

    previous = scan_configuration_read(
        'TP_NET_ROI'
    )

    if previous and isinstance(
        previous.get('accepted'),
        dict
    ):

        accepted = previous['accepted']

        if (
            accepted.get('TP1') is not None
            and accepted.get('TP2') is not None
        ):

            return {

                key: scan_decimal(
                    accepted[key]
                )

                for key in ('TP1', 'TP2')
            }

    db = scan_configuration_db()

    try:

        exists = db.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name = 'tp_net_roi_state'
        """).fetchone()

        if exists:

            row = db.execute("""
                SELECT
                    accepted_tp1,
                    accepted_tp2
                FROM tp_net_roi_state
                WHERE id = 1
            """).fetchone()

            if row:

                return {
                    'TP1': scan_decimal(row[0]),
                    'TP2': scan_decimal(row[1])
                }

    finally:

        db.close()

    return None


def scan_publish_tp_values(
    config,
    accepted
):

    if accepted is None:
        return False

    strategy = config['strategy']

    tp1 = scan_decimal(
        accepted['TP1']
    )

    tp2 = scan_decimal(
        accepted['TP2']
    )

    strategy.update(

        tp1_net_roi_floor_percent=
            float(tp1),

        tp2_net_roi_floor_percent=
            float(tp2),

        tp1_tp2_min_roi_separation_percent=
            float(tp2 - tp1)
    )

    return True


# ============================================================
# CONSOLIDATED RENDER TP ROI INPUT
# ============================================================

def scan_parse_tp_roi(raw):

    requested = {}

    for item in str(raw).split(','):

        key, value = item.strip().split(
            ':',
            1
        )

        key = key.strip().upper()

        if key in requested:

            raise ValueError(
                'DUPLICATE_TP_KEY'
            )

        requested[key] = scan_positive_decimal(
            value.strip(),
            key
        )

    if set(requested) != {'TP1', 'TP2'}:

        raise ValueError(
            'TP1_AND_TP2_REQUIRED'
        )

    return requested


# ============================================================
# CURRENT MARKET PRICE
# ============================================================

def scan_market_price(market):

    for key in (
        'price',
        'latest_close',
        'mark_price',
        'last_price',
        'close'
    ):

        if market.get(key) is not None:

            return scan_positive_decimal(
                market[key],
                'MARKET_PRICE'
            )

    raise ValueError(
        'MARKET_PRICE_MISSING'
    )


# ============================================================
# CURRENT OPERATING EXCHANGE LEVERAGE
# NO HARDCODED BTC OR 20X LEVERAGE
# ============================================================

def scan_leverage(
    config,
    account,
    side
):

    side = side.upper()

    exchange = config.get(
        'exchange',
        {}
    )

    active = (
        exchange.get('active_order_symbol')
        or exchange.get('demo_order_symbol')
        or exchange.get('market_symbol')
    )

    for position in account.get(
        'positions',
        []
    ) or []:

        if (
            position.get('symbol')
            and active
            and str(
                position['symbol']
            ).upper() != str(active).upper()
        ):

            continue

        position_side = str(
            position.get('side')
            or position.get('positionSide')
            or ''
        ).upper()

        if position_side == side:

            if scan_decimal(
                position.get('size')
                or position.get('positionAmt')
                or 0
            ) != 0:

                if position.get(
                    'leverage'
                ) is not None:

                    return scan_positive_decimal(
                        position['leverage'],
                        side + '_LEVERAGE'
                    )

    key = side.lower() + '_leverage'

    value = (

        account.get(key)

        or account.get(
            'exchange_' + key
        )

        or config['exchange'].get(
            'leverage_' + side.lower()
        )

        or config['strategy'].get(
            'leverage_' + side.lower()
        )
    )

    return scan_positive_decimal(
        value,
        side + '_LEVERAGE'
    )


# ============================================================
# TP NET ROI EXECUTABLE MINIMUMS
# ============================================================

def scan_tp_minimums(
    config,
    account,
    market
):

    contract = scan_contract_details(
        config
    )

    if not contract['confirmed']:

        raise RuntimeError(
            'CONTRACT_SPECS_UNAVAILABLE'
        )

    price = scan_market_price(market)

    tick = contract['price_step']

    long_lev = scan_leverage(
        config,
        account,
        'LONG'
    )

    short_lev = scan_leverage(
        config,
        account,
        'SHORT'
    )

    fee = scan_decimal(

        config['strategy'].get(

            'estimated_taker_fee_percent',

            config['strategy'].get(
                'futures_taker_fee_percent',
                '0.08'
            )
        )
    )

    if fee < 0 or fee >= 50:

        raise ValueError(
            'INVALID_TRADING_FEE'
        )

    fee_move = 2 * fee / 100

    long_be = price * (1 + fee_move)

    short_be = price * (1 - fee_move)

    long_first = (

        (long_be / tick).to_integral_value(
            rounding=ROUND_FLOOR
        )

        + 1

    ) * tick

    short_first = (

        (short_be / tick).to_integral_value(
            rounding=ROUND_CEILING
        )

        - 1

    ) * tick

    if short_first - tick <= 0:

        raise RuntimeError(
            'SHORT_TP_PRICE_UNAVAILABLE'
        )

    long_min_roi = (

        (long_first - price)

        / price

        * 100

        * long_lev

        - 2 * fee * long_lev
    )

    short_min_roi = (

        (price - short_first)

        / price

        * 100

        * short_lev

        - 2 * fee * short_lev
    )

    long_roi_tick = (
        tick / price * 100 * long_lev
    )

    short_roi_tick = (
        tick / price * 100 * short_lev
    )

    minimum_tp1 = max(
        long_min_roi,
        short_min_roi
    ).quantize(

        Decimal('0.000001'),

        rounding=ROUND_CEILING
    )

    minimum_tp2 = max(
        long_min_roi + long_roi_tick,
        short_min_roi + short_roi_tick
    ).quantize(

        Decimal('0.000001'),

        rounding=ROUND_CEILING
    )

    return {
        'price': price,
        'price_step': tick,
        'fee': fee,
        'long_leverage': long_lev,
        'short_leverage': short_lev,
        'long_first': long_first,
        'short_first': short_first,
        'long_minimum_roi': long_min_roi,
        'short_minimum_roi': short_min_roi,
        'minimum_tp1': minimum_tp1,
        'minimum_tp2': minimum_tp2,
        'source': 'EXCHANGE_SPECS_ESTIMATED_FEES',
        'fill_verified': False
    }


# ============================================================
# CHECK REQUESTED TP TARGETS USING EXISTING UNIT 13
# ============================================================

def scan_validate_tp_targets(
    requested,
    minimums
):

    tp1 = requested['TP1']

    tp2 = requested['TP2']

    if tp1 < minimums['minimum_tp1']:

        raise ValueError(

            'TP1 below calculated executable minimum '

            + scan_config_amount(
                minimums['minimum_tp1']
            )
        )

    if tp2 <= tp1:

        raise ValueError(
            'TP2 must exceed TP1'
        )

    if tp2 < minimums['minimum_tp2']:

        raise ValueError(

            'TP2 below calculated executable minimum '

            + scan_config_amount(
                minimums['minimum_tp2']
            )
        )

    targets = {}

    for side, leverage in (

        (
            'LONG',
            minimums['long_leverage']
        ),

        (
            'SHORT',
            minimums['short_leverage']
        )
    ):

        t1, t2 = unit_13_v4_targets(
            minimums['price'],
            leverage,
            side,
            minimums['price_step'],
            tp1,
            tp2,
            minimums['fee']
        )

        t1 = scan_decimal(t1)

        t2 = scan_decimal(t2)

        valid = (

            t2 > t1 > minimums['price']

            if side == 'LONG'

            else (
                0 < t2 < t1 < minimums['price']
            )
        )

        if not valid:

            raise ValueError(
                side
                + '_TP_TARGETS_NOT_EXECUTABLE'
            )

        targets[side] = {

            'TP1': str(t1),

            'TP2': str(t2)
        }

    return targets


# ============================================================
# END CONTINUOUS SCAN CONTROLLER V5
# END PART 1 OF 3
# PART 2 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# CONTINUOUS SCAN CONTROLLER V5
# PART 2 OF 3
# CONFIGURATION AND ENTRY PIPELINE
# ============================================================

def scan_tp_net_roi_control(config, account, market):
    symbol = str(config['exchange']['market_symbol']).upper()
    strategy = config['strategy']

    raw = _scan_os.getenv('TP_NET_ROI_FLOOR_PERCENT')

    if not raw:
        raw = (
            'TP1:'
            + str(strategy.get('tp1_net_roi_floor_percent', 20))
            + ',TP2:'
            + str(strategy.get('tp2_net_roi_floor_percent', 40))
        )

    raw = raw.strip()

    accepted = scan_previous_tp_values(config)

    scan_publish_tp_values(config, accepted)

    result = {
        'status': 'PENDING',
        'eligible': False,
        'minimum_tp1': None,
        'minimum_tp2': None,
        'accepted_tp1': accepted['TP1'] if accepted else None,
        'accepted_tp2': accepted['TP2'] if accepted else None,
        'minimum_tp1_fill_verified': False,
    }

    print(
        'UNIT 8 TP ROI RENDER INPUT =',
        raw,
        flush=True
    )

    try:
        minimums = scan_tp_minimums(
            config,
            account,
            market
        )

    except Exception as exc:
        result.update(
            status='CONTRACT_PARAMETERS_PENDING',
            reason=str(exc)
        )
        return result

    result.update(
        minimum_tp1=minimums['minimum_tp1'],
        minimum_tp2=minimums['minimum_tp2'],
        minimum_tp1_source=minimums['source']
    )

    requested = None
    targets = {}
    reason = ''

    decision_key = symbol + '|' + raw

    try:
        requested = scan_parse_tp_roi(raw)

        decision_key = (
            symbol
            + '|'
            + scan_config_amount(requested['TP1'])
            + '|'
            + scan_config_amount(requested['TP2'])
        )

        targets = scan_validate_tp_targets(
            requested,
            minimums
        )

        status = 'ACCEPTED'
        accepted = dict(requested)

        message = (
            f"{symbol} TP1 accepted, "
            f"{scan_config_amount(accepted['TP1'])}% "
            "net ROI floor enabled.\n"
            f"{symbol} TP2 accepted, "
            f"{scan_config_amount(accepted['TP2'])}% "
            "net ROI floor enabled."
        )

    except Exception as exc:
        status = 'REJECTED'
        reason = str(exc)

        message = (
            f"{symbol} TP net ROI rejected.\n"
            f"{reason}\n"
            f"Calculated TP1 minimum: "
            f"{scan_config_amount(minimums['minimum_tp1'])}%.\n"
            f"Calculated TP2 minimum: "
            f"{scan_config_amount(minimums['minimum_tp2'])}%.\n"
            "Based on exchange price precision and estimated fees."
        )

        if accepted:
            message += (
                f"\nRetained TP1: "
                f"{scan_config_amount(accepted['TP1'])}%, "
                f"TP2: "
                f"{scan_config_amount(accepted['TP2'])}%."
            )

    scan_configuration_commit(
        'TP_NET_ROI',
        decision_key,
        status,
        requested if requested is not None else raw,
        accepted,
        {
            'TP1': minimums['minimum_tp1'],
            'TP2': minimums['minimum_tp2'],
        },
        reason,
        message
    )

    scan_publish_tp_values(
        config,
        accepted
    )

    eligible = False

    if accepted is not None:
        try:
            targets = scan_validate_tp_targets(
                accepted,
                minimums
            )

            eligible = True

        except Exception:
            pass

    result.update(
        status=status,
        eligible=eligible,
        accepted_tp1=accepted['TP1'] if accepted else None,
        accepted_tp2=accepted['TP2'] if accepted else None,
        retained_configuration=(
            status == 'REJECTED'
            and accepted is not None
        ),
        targets=targets,
        reason=reason
    )

    for label, key in (
        ('TP NET ROI STATUS', 'status'),
        ('MINIMUM TP1 NET ROI', 'minimum_tp1'),
        ('MINIMUM TP2 NET ROI', 'minimum_tp2'),
        ('ACCEPTED TP1 NET ROI', 'accepted_tp1'),
        ('ACCEPTED TP2 NET ROI', 'accepted_tp2'),
        ('TP CONFIGURATION ELIGIBLE', 'eligible'),
    ):
        print(
            'UNIT 8',
            label,
            '=',
            result[key],
            flush=True
        )

    return result


# ============================================================
# RENDER INITIAL ENTRY MARGIN
# ============================================================

def scan_requested_initial_usdt(config):

    for key in (
        'INITIAL_ENTRY_MARGIN_USDT',
        'INITIAL_USDT',
    ):

        raw = _scan_os.getenv(key)

        if raw and raw.strip():
            return raw.strip(), key

    return (
        str(config['strategy']['initial_fixed_usdt']),
        'EXISTING_CONFIGURATION'
    )


def scan_previous_initial_usdt():

    return unit_8_read_accepted_margin(

        FRESH_RECONSTRUCTION_CONFIG

    )


def scan_publish_initial_usdt(config, margin):

    if margin is None:
        return False

    config['strategy']['initial_fixed_usdt'] = float(
        scan_positive_decimal(
            margin,
            'INITIAL_USDT'
        )
    )

    return True


# ============================================================
# CURRENT EXCHANGE POSITION STATE
# ============================================================

def scan_entry_position_state(account):

    positions = account.get('positions')

    if positions is None:
        positions = account.get('open_positions')

    keys = (
        'positions_verified',
        'account_positions_verified',
        'demo_positions_verified'
        if scan_scope() == 'DEMO'
        else 'live_positions_verified',
    )

    verified = next(
        (
            account[key]
            for key in keys
            if key in account
        ),
        None
    )

    if verified is None:
        verified = account.get(
            'demo_positions_verified'
        )

    if verified is not True or not isinstance(
        positions,
        list
    ):

        return {
            'verified': False,
            'flat': None,
            'count': None,
            'status': 'POSITION_UNVERIFIED',
        }

    active = []

    for position in positions:

        if not isinstance(position, dict):
            raise ValueError(
                'INVALID_POSITION_RECORD'
            )

        size = scan_decimal(
            position.get('size')
            or position.get('positionAmt')
            or 0
        )

        if size != 0:
            active.append(position)

    flat = not active

    reported = account.get(
        'position_flat_verified'
    )

    if isinstance(reported, bool) and reported != flat:

        return {
            'verified': False,
            'flat': None,
            'count': len(active),
            'status': 'POSITION_STATE_INCONSISTENT',
        }

    return {
        'verified': True,
        'flat': flat,
        'count': len(active),
        'status': 'FLAT' if flat else 'OCCUPIED',
        'positions': positions,
    }


# ============================================================
# EXECUTABLE MINIMUM ENTRY MARGIN
# ============================================================

def scan_minimum_initial_usdt(
    config,
    account,
    market
):

    contract = scan_contract_details(config)

    if not contract['confirmed']:
        raise RuntimeError(
            'CONTRACT_SPECS_UNAVAILABLE'
        )

    price = scan_market_price(market)

    step = contract['quantity_step']

    minimum = contract['minimum_quantity']

    multiplier = contract['contract_multiplier']

    leverage = min(
        scan_leverage(config, account, 'LONG'),
        scan_leverage(config, account, 'SHORT')
    )

    strategy = config['strategy']

    allocations = [
        scan_positive_decimal(
            strategy[key],
            key
        )
        for key in (
            'tp1_allocation_percent',
            'tp2_allocation_percent',
            'tp3_allocation_percent',
        )
    ]

    if sum(allocations) != 100:
        raise ValueError(
            'TP_ALLOCATIONS_MUST_TOTAL_100'
        )

    executable_minimum = scan_ceil(
        minimum,
        step
    )

    required_quantity = max(
        executable_minimum * 100 / allocation
        for allocation in allocations
    )

    entry_quantity = scan_ceil(
        max(
            required_quantity,
            executable_minimum * 2
        ),
        step * 2
    )

    q1, q2, q3 = unit_13_v4_allocation(
        entry_quantity,
        step,
        allocations[0],
        allocations[1],
        minimum=executable_minimum
    )

    q1, q2, q3 = map(
        scan_decimal,
        (q1, q2, q3)
    )

    if min(q1, q2, q3) < executable_minimum:
        raise RuntimeError(
            'TP_ALLOCATION_SIZING_INCONSISTENT'
        )

    minimum_margin = (
        entry_quantity
        * price
        * multiplier
        / leverage
    ).quantize(
        Decimal('0.01'),
        rounding=ROUND_CEILING
    )

    return {
        'minimum_margin': minimum_margin,
        'minimum_order_quantity': executable_minimum,
        'required_entry_quantity': entry_quantity,
        'quantity_step': step,
        'price': price,
        'leverage': leverage,
        'contract_multiplier': multiplier,
        'tp1_quantity': q1,
        'tp2_quantity': q2,
        'tp3_quantity': q3,
    }


# ============================================================
# INITIAL ENTRY MARGIN ACCEPTANCE
# ============================================================

# ============================================================
# ENTRY MARGIN ACCEPTANCE AND QUEUE CONTROLLER
# ============================================================

# ============================================================
# ENTRY MARGIN ACCEPTANCE CONTROLLER
# ============================================================

def scan_entry_margin_control(config, account, market):

    result = unit_8_margin_handover(
        config,
        account,
        market
    )

    print(

        "UNIT 8 ENTRY MARGIN DECISION =",
        result.get("status"),

        "REQUESTED =",
        result.get("requested_margin"),

        "ACTIVE =",
        result.get("accepted_margin"),

        "QUEUED =",
        result.get("queued_margin"),

        "MINIMUM REQUIRED MARGIN =",
        result.get("minimum_margin"),

        "POSITION FLAT =",
        account.get("position_flat_verified"),

        "UNIT 12 ENTRY ELIGIBLE =",
        result.get("eligible"),

        "REASON =",
        result.get("reason"),

        flush=True

    )

    return result


# ============================================================
# PRESERVE EXISTING UNIT 8 INTERFACES
# ============================================================

if not callable(globals().get('unit_8_tp_net_roi_control')):
    unit_8_tp_net_roi_control = scan_tp_net_roi_control

unit_8_entry_margin_control = scan_entry_margin_control

unit_8_render_entry_margin = scan_entry_margin_control

# ============================================================
# END ENTRY MARGIN ACCEPTANCE CORRECTION
# ============================================================


# ============================================================
# RESTORE ACCEPTED CONFIGURATION
# ============================================================

def scan_restore_accepted_configuration(config):

    tp_values = scan_previous_tp_values(
        config
    )

    margin = scan_previous_initial_usdt()

    return {
        'tp_restored': scan_publish_tp_values(
            config,
            tp_values
        ),
        'margin_restored': scan_publish_initial_usdt(
            config,
            margin
        ),
        'accepted_tp': tp_values,
        'accepted_initial_usdt': margin,
    }


# ============================================================
# CONFIGURATION TELEGRAM NOTIFICATIONS
# ============================================================

def scan_flush_configuration_notifications():

    try:

        delivered = unit_8_symbol_telegram_flush()

        print(
            'SCAN SYMBOL TELEGRAM DELIVERED =',
            delivered,
            flush=True
        )

        return delivered

    except Exception as exc:

        print(
            'SCAN CONFIGURATION TELEGRAM ERROR =',
            repr(exc),
            flush=True
        )

        return None


# ============================================================
# ACTIVE SYMBOL PAIR REFRESH
# ============================================================

def scan_refresh_active_pair(config):

    active_pair = unit_2_active_symbol_pair()

    exchange = config['exchange']

    market = str(
        active_pair.get('market_symbol')
        or active_pair.get('active_market_symbol')
        or exchange.get('market_symbol')
        or ''
    ).strip().upper()

    demo = str(
        active_pair.get('demo_order_symbol')
        or active_pair.get('active_demo_symbol')
        or exchange.get('demo_order_symbol')
        or market
    ).strip().upper()

    if not market:
        raise RuntimeError(
            'SCAN ACTIVE MARKET SYMBOL MISSING'
        )

    active = (
        active_pair.get('active_order_symbol')
        or active_pair.get('order_symbol')
    )

    if not active:

        previous_order = str(
            exchange.get('active_order_symbol')
            or ''
        ).upper()

        if previous_order in (market, demo):

            active = previous_order

        else:

            active = (
                demo
                if scan_scope(config) == 'DEMO'
                else market
            )

    active = str(active).upper()

    exchange.update(
        market_symbol=market,
        demo_order_symbol=demo,
        active_order_symbol=active,
        active_symbol_source=active_pair.get('source')
    )

    print(
        'SCAN ACTIVE MARKET SYMBOL =',
        market,
        'DEMO SYMBOL =',
        demo,
        'ORDER SYMBOL =',
        active,
        'ENVIRONMENT =',
        scan_scope(config),
        flush=True
    )

    return market, demo


# ============================================================
# REFRESH UNIT 3 AND UNIT 4
# ============================================================

def scan_refresh_market_analysis(config):

    global FRESH_RECONSTRUCTION_MARKET_SNAPSHOT
    global FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT
    global SCAN_LAST_ATR_SYMBOL
    global SCAN_LAST_ATR_TIME
    global SCAN_LAST_MARKET_SUCCESS

    market_symbol = str(
        config['exchange']['market_symbol']
    ).upper()

    market = fresh_reconstruction_unit_3()

    if not isinstance(market, dict):
        raise RuntimeError(
            'SCAN UNIT 3 SNAPSHOT INVALID'
        )

    FRESH_RECONSTRUCTION_MARKET_SNAPSHOT = market

    analysis = fresh_reconstruction_unit_4()

    if not isinstance(analysis, dict):
        raise RuntimeError(
            'SCAN UNIT 4 SNAPSHOT INVALID'
        )

    atr = scan_positive_decimal(
        analysis['atr14'],
        'ATR14'
    )

    FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT = analysis

    SCAN_LAST_ATR_SYMBOL = market_symbol

    SCAN_LAST_ATR_TIME = _scan_time.time()

    SCAN_LAST_MARKET_SUCCESS = SCAN_LAST_ATR_TIME

    print(
        'SCAN FRESH MARKET TIMESTAMP =',
        market.get('exchange_time_ms'),
        'SCAN REFRESHED ATR14 =',
        atr,
        'SCAN ATR SYMBOL =',
        market_symbol,
        flush=True
    )

    return market, analysis


# ============================================================
# AUTOMATIC SYMBOL SWITCH RECONCILIATION
# ============================================================

def scan_reconcile_symbol(config, account):

    global FRESH_RECONSTRUCTION_SYMBOL_SWITCH_RESULT

    state = scan_entry_position_state(account)

    exchange = config['exchange']

    active_market = str(
        exchange['market_symbol']
    ).upper()

    active_demo = str(
        exchange['demo_order_symbol']
    ).upper()

    requested_market = str(
        _scan_os.getenv('WEEX_SYMBOL')
        or active_market
    ).strip().upper()

    if not state['verified']:

        return {
            'changed': False,
            'requested_active': (
                requested_market == active_market
            ),
            'market_symbol': active_market,
            'demo_symbol': active_demo,
            'status': state['status'],
            'result': {},
        }

    discovery = unit_8_discover_demo_contract(
        requested_market
    )

    requested_demo = str(
        discovery.get('demo_symbol')
        or ''
    ).upper()

    if not requested_demo and requested_market == active_market:

        requested_demo = active_demo

    switch_result = unit_8_symbol_switch(
        requested_market=requested_market,
        requested_demo=requested_demo,
        positions=state['positions'],
        positions_verified=True,
        contract_verified=False,
        candidate_ready=bool(
            discovery.get('candidate_ready')
        )
    )

    FRESH_RECONSTRUCTION_SYMBOL_SWITCH_RESULT = (
        switch_result
    )

    new_market = str(
        switch_result.get('active_market_symbol')
        or active_market
    ).upper()

    new_demo = str(
        switch_result.get('active_demo_symbol')
        or active_demo
    ).upper()

    changed = (
        (new_market, new_demo)
        !=
        (active_market, active_demo)
    )

    exchange.update(
        market_symbol=new_market,
        demo_order_symbol=new_demo
    )

    print(
        'SCAN SYMBOL SWITCH STATUS =',
        switch_result.get('status'),
        'ACTIVE MARKET =',
        new_market,
        'ACTIVE DEMO =',
        new_demo,
        'QUEUED MARKET =',
        switch_result.get('queued_market_symbol'),
        flush=True
    )

    return {
        'changed': changed,
        'requested_active': (
            (requested_market, requested_demo)
            ==
            (new_market, new_demo)
        ),
        'market_symbol': new_market,
        'demo_symbol': new_demo,
        'status': switch_result.get('status'),
        'result': switch_result,
    }


# ============================================================
# REFRESH ENTRY SNAPSHOT
# UNITS 3 TO 8
# ============================================================

def scan_entry_snapshot(config):

    market_symbol, _ = scan_refresh_active_pair(
        config
    )

    specifications_loaded = (
        scan_load_symbol_specifications(
            config,
            market_symbol
        )
    )

    market, analysis = scan_refresh_market_analysis(
        config
    )

    candidate = fresh_reconstruction_unit_5(
        config,
        analysis
    )

    execution = fresh_reconstruction_unit_6(
        config,
        analysis,
        candidate
    )

    sizing = fresh_reconstruction_unit_7(
        config,
        execution
    )

    globals().update(
        FRESH_RECONSTRUCTION_SIGNAL_CANDIDATE=candidate,
        FRESH_RECONSTRUCTION_EXECUTION_CANDIDATE=execution,
        FRESH_RECONSTRUCTION_SIZING_CANDIDATE=sizing
    )

    account = fresh_reconstruction_unit_8(
        config,
        sizing,
        market
    )

    if not isinstance(account, dict):

        raise RuntimeError(
            'SCAN UNIT 8 ACCOUNT INVALID'
        )

    globals().update(
        FRESH_RECONSTRUCTION_ACCOUNT_CANDIDATE=account,
        FRESH_RECONSTRUCTION_UNIT_8_RESULT=account
    )

    return (
        specifications_loaded,
        market,
        analysis,
        execution,
        account
    )


# ============================================================
# CONTINUOUS ENTRY PIPELINE
# UNITS 3 TO 12
# ============================================================

def scan_refresh_entry_pipeline(
    allow_submission=True
):

    config = FRESH_RECONSTRUCTION_CONFIG

    try:

        scan_restore_accepted_configuration(
            config
        )

    except Exception as exc:

        print(
            'SCAN CONFIGURATION RESTORE ERROR =',
            exc,
            flush=True
        )

    (
        loaded,
        market,
        analysis,
        execution,
        account
    ) = scan_entry_snapshot(config)

    symbol_decision = scan_reconcile_symbol(
        config,
        account
    )

    # Refresh immediately after an accepted symbol switch.

    if (

        symbol_decision['changed']

        or str(
            market.get('symbol', '')
        ).upper() != symbol_decision['market_symbol']

    ):

        (
            loaded,
            market,
            analysis,
            execution,
            account
        ) = scan_entry_snapshot(config)

        exchange = config['exchange']

        symbol_decision['requested_active'] = (

            str(
                exchange.get('market_symbol', '')
            ).upper()
            == symbol_decision['market_symbol']

            and

            str(
                exchange.get('demo_order_symbol', '')
            ).upper()
            == symbol_decision['demo_symbol']

            and

            str(
                _scan_os.getenv('WEEX_SYMBOL')
                or exchange['market_symbol']
            ).upper()
            == symbol_decision['market_symbol']
        )

    if not loaded:

        return scan_idle_unit12_result(
            'CONTRACT_SPECIFICATIONS_PENDING'
        )

    tp_decision = unit_8_tp_net_roi_control(
        config,
        account,
        market
    )

    margin_decision = scan_entry_margin_control(
        config,
        account,
        market
    )

    # Manual entry remains independent.

    if not allow_submission:

        return scan_idle_unit12_result(
            'MANUAL_ENTRY_MODE'
        )

    if not symbol_decision['requested_active']:

        return scan_idle_unit12_result(
            'SYMBOL_REQUEST_'
            + str(symbol_decision['status'])
        )

    if not tp_decision.get('eligible'):

        return scan_idle_unit12_result(
            'TP_NET_ROI_'
            + str(tp_decision.get('status'))
        )

    if not margin_decision.get('eligible'):

        return scan_idle_unit12_result(

            'EXISTING_POSITION'

            if margin_decision.get('reason')
            == 'EXISTING_POSITION'

            else

            'ENTRY_MARGIN_'
            + str(margin_decision.get('status'))

        )

        return scan_idle_unit12_result(
            'ENTRY_MARGIN_'
            + str(margin_decision.get('status'))
        )

    # --------------------------------------------------------
    # REFRESH UNIT 7 WITH ACCEPTED RENDER MARGIN
    # --------------------------------------------------------

    sizing = fresh_reconstruction_unit_7(
        config,
        execution
    )

    globals()[
        'FRESH_RECONSTRUCTION_SIZING_CANDIDATE'
    ] = sizing

    # --------------------------------------------------------
    # REFRESH UNIT 8 ACCOUNT
    # --------------------------------------------------------

    account = fresh_reconstruction_unit_8(
        config,
        sizing,
        market
    )

    if not isinstance(account, dict):

        raise RuntimeError(
            'SCAN REFRESHED ACCOUNT INVALID'
        )

    globals().update(
        FRESH_RECONSTRUCTION_ACCOUNT_CANDIDATE=account,
        FRESH_RECONSTRUCTION_UNIT_8_RESULT=account
    )

    # --------------------------------------------------------
    # UNIT 9
    # --------------------------------------------------------

    entry = fresh_reconstruction_unit_9(
        config,
        account,
        profit_candidate=execution,
        accepted_tp1=tp_decision.get("accepted_tp1")
    )

    globals()[
        'FRESH_RECONSTRUCTION_UNIT_9_RESULT'
    ] = entry

    # --------------------------------------------------------
    # UNIT 10
    # --------------------------------------------------------

    boundary = fresh_unit_10_hybrid_adapter(
        config,
        entry
    )

    globals()[
        'FRESH_RECONSTRUCTION_UNIT_10_RESULT'
    ] = boundary

    # --------------------------------------------------------
    # UNIT 11
    # --------------------------------------------------------

    prepared = fresh_unit_11_hybrid_adapter(
        config,
        boundary
    )

    globals()[
        'FRESH_RECONSTRUCTION_UNIT_11_RESULT'
    ] = prepared

    # --------------------------------------------------------
    # UNIT 12
    # --------------------------------------------------------

    submission = fresh_unit_12_hybrid_execution_adapter(
        config,
        prepared
    )

    if not isinstance(submission, dict):

        raise RuntimeError(
            'SCAN UNIT 12 RESULT INVALID'
        )

    globals()[
        'FRESH_RECONSTRUCTION_UNIT_12_RESULT'
    ] = submission

    return submission


# ============================================================
# END CONTINUOUS SCAN CONTROLLER V5
# PART 2 OF 3
# PART 3 FOLLOWS
# ZERO INDENTATION
# ============================================================


# ============================================================
# CONTINUOUS SCAN CONTROLLER V5
# PART 3 OF 3
# POSITION MANAGEMENT AND CONTINUOUS SUPERVISION
# ============================================================


# ============================================================
# UNIT 13 CONFIRMED TP NOTIFICATIONS
# ============================================================

def scan_queue_unit13_notifications(unit13):

    transactions = list(
        unit13.get('tp_confirmed_transactions')
        or []
    )

    if not transactions:

        for outcome in (
            unit13.get('position_results')
            or [unit13]
        ):

            lots = (
                outcome.get('virtual_position_results')
                or [outcome]
            )

            for lot in lots:

                action = lot.get('tp_action')

                if isinstance(action, dict):

                    transactions.append(
                        dict(
                            action,
                            symbol=(
                                lot.get('symbol')
                                or outcome.get('symbol')
                            ),
                            position_side=(
                                lot.get('position_side')
                                or outcome.get('position_side')
                            )
                        )
                    )

    queued = 0

    seen = set()

    for record in transactions:

        stage = str(
            record.get('stage')
            or record.get('action')
            or ''
        ).upper().removesuffix('-C')

        if stage not in ('TP1', 'TP2'):
            continue

        order_id = (
            record.get('exchange_order_id')
            or record.get('order_id')
            or record.get('orderId')
        )

        try:

            filled = scan_decimal(
                record.get('confirmed_filled')
                or record.get('confirmed_quantity')
                or record.get('filled_quantity')
                or record.get('executedQty')
                or 0
            )

        except Exception:
            continue

        if not order_id or filled <= 0:
            continue

        symbol = record.get('symbol')

        side = (
            record.get('position_side')
            or record.get('side')
        )

        prefix = (
            'UNIT13:'
            if scan_scope() == 'DEMO'
            else 'UNIT13:LIVE:'
        )

        notification_id = prefix + ':'.join(
            map(
                str,
                (
                    symbol,
                    side,
                    stage,
                    order_id,
                    scan_config_amount(filled)
                )
            )
        )

        if notification_id in seen:
            continue

        seen.add(notification_id)

        message = (
            f'WEEX {scan_scope()} TP EXECUTION\n'
            f'Symbol: {symbol}\n'
            f'Position: {side}\n'
            f'Stage: {stage}\n'
            f'Confirmed filled quantity: '
            f'{scan_config_amount(filled)}\n'
            f'Order ID: {order_id}'
        )

        message += unit_13_tp_trailing_notification(
            record, scan_scope()
        )
        try:

            unit15_queue_notification(
                notification_id,
                message
            )

            queued += 1

        except Exception as exc:

            print(
                'SCAN UNIT 13 NOTIFICATION ERROR =',
                order_id,
                exc,
                flush=True
            )

    return queued


# ============================================================
# INDEPENDENT POSITION MANAGEMENT
# UNITS 13, 14 AND 15
# ============================================================

def scan_manage_position(unit12_result):

    global FRESH_RECONSTRUCTION_UNIT_12_RESULT
    global FRESH_RECONSTRUCTION_UNIT_13_RESULT
    global FRESH_RECONSTRUCTION_UNIT_14_RESULT
    global FRESH_RECONSTRUCTION_UNIT_15_RESULT

    config = FRESH_RECONSTRUCTION_CONFIG

    FRESH_RECONSTRUCTION_UNIT_12_RESULT = (
        unit12_result
    )

    # --------------------------------------------------------
    # UNIT 13
    # POSITION INHERITANCE
    # INDEPENDENT VIRTUAL POSITION MANAGEMENT
    # TP1, TP2 AND TP3
    # --------------------------------------------------------

    try:

        unit13 = fresh_unit_13_hybrid_adapter(
            config,
            unit12_result
        )

        if not isinstance(unit13, dict):

            raise RuntimeError(
                'UNIT13_RESULT_INVALID'
            )

    except Exception as exc:

        print(
            'SCAN UNIT 13 ERROR =',
            repr(exc),
            flush=True
        )

        unit13 = {
            'unit': 13,
            'status': 'ERROR',
            'execution_error': str(exc),
            'position_results': [],
            'tp_confirmed_transactions': [],
            'exchange_write': False,
        }

    FRESH_RECONSTRUCTION_UNIT_13_RESULT = unit13

    print(
        'SCAN UNIT 13 STATUS =',
        unit13.get('status'),
        flush=True
    )

    # --------------------------------------------------------
    # UNIT 14
    # HEDGE AND RECOVERY EXECUTION
    # H1, H2, R1, R2
    # BACKUP B1 TO B5
    # --------------------------------------------------------

    try:

        unit14 = fresh_unit_14_hybrid_adapter(
            config,
            unit13
        )

        if not isinstance(unit14, dict):

            raise RuntimeError(
                'UNIT14_RESULT_INVALID'
            )

    except Exception as exc:

        print(
            'SCAN UNIT 14 ERROR =',
            repr(exc),
            flush=True
        )

        unit14 = {
            'unit': 14,
            'status': 'ERROR',
            'execution_error': str(exc),
            'position_results': [],
            'execution_events': [],
            'confirmed_transactions': [],
            'exchange_write': False,
        }

    FRESH_RECONSTRUCTION_UNIT_14_RESULT = unit14

    print(
        'SCAN UNIT 14 STATUS =',
        unit14.get('status'),
        flush=True
    )

    # --------------------------------------------------------
    # CONFIRMED TP NOTIFICATIONS
    # INDEPENDENT OF UNIT 14 EXECUTION RESULT
    # --------------------------------------------------------

    try:

        print(
            'SCAN UNIT 13 TP NOTIFICATIONS =',
            scan_queue_unit13_notifications(unit13),
            flush=True
        )

    except Exception as exc:

        print(
            'SCAN UNIT 13 NOTIFICATION ERROR =',
            repr(exc),
            flush=True
        )

    # --------------------------------------------------------
    # UNIT 15
    # REPORTING AND TELEGRAM HANDOVER
    # --------------------------------------------------------

    try:

        unit15 = fresh_unit_15_hybrid_adapter(
            config,
            unit14
        )

        if not isinstance(unit15, dict):

            raise RuntimeError(
                'UNIT15_RESULT_INVALID'
            )

    except Exception as exc:

        print(
            'SCAN UNIT 15 HANDOVER ERROR =',
            repr(exc),
            flush=True
        )

        unit15 = {
            'unit': 15,
            'status': 'HANDOVER_ERROR',
            'errors': [str(exc)],
            'exchange_write': False,
        }

    FRESH_RECONSTRUCTION_UNIT_15_RESULT = unit15

    print(
        'SCAN UNIT 15 STATUS =',
        unit15.get('status'),
        'ERRORS =',
        unit15.get('errors', []),
        flush=True
    )

    return unit13, unit14


# ============================================================
# INDEPENDENT MARKET AND DYNAMIC ATR REFRESH
# ============================================================

def scan_management_market_refresh():

    config = FRESH_RECONSTRUCTION_CONFIG

    try:

        scan_refresh_market_analysis(
            config
        )

        print(
            'SCAN MANAGEMENT ATR REFRESH = PASS',
            flush=True
        )

        return True

    except Exception as exc:

        active = str(
            config['exchange']['market_symbol']
        ).upper()

        print(
            'SCAN MANAGEMENT ATR REFRESH ERROR =',
            repr(exc),
            'LAST ATR SYMBOL =',
            SCAN_LAST_ATR_SYMBOL,
            'ACTIVE SYMBOL =',
            active,
            flush=True
        )

        # Same-symbol management may retain its last
        # actual market data following a refresh error.
        # Do not reuse another symbol's ATR.

        if SCAN_LAST_ATR_SYMBOL != active:

            snapshot = globals().get(
                'FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT',
                {}
            )

            if isinstance(snapshot, dict):

                globals()[
                    'FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT'
                ] = {
                    key: value
                    for key, value in snapshot.items()
                    if key != 'atr14'
                }

        return False


# ============================================================
# INDEPENDENT REPORTING STATUS
# ============================================================

def scan_reporting_status():

    result = globals().get(
        'FRESH_RECONSTRUCTION_UNIT_15_RESULT',
        {}
    )

    return (
        isinstance(result, dict)
        and not scan_result_has_error(result)
        and not result.get('errors')
    )


# ============================================================
# MANUAL DEMO CONTROLLER HANDOVER
# ============================================================

def scan_manual_position_control():

    control_mode = _scan_os.getenv(
        'DEMO_POSITION_CONTROL',
        'OFF'
    ).strip().upper()

    if control_mode == 'OFF':

        return {
            'active': False,
            'status': 'OFF',
        }

    try:

        result = dpc_process()

        print(
            'SCAN DEMO CONTROL STATUS =',
            result,
            flush=True
        )

        return {
            'active': True,
            'status': 'MANUAL_CONTROL',
            'result': result,
        }

    except Exception as exc:

        print(
            'SCAN DEMO CONTROL ERROR =',
            repr(exc),
            flush=True
        )

        return {
            'active': True,
            'status': 'MANUAL_CONTROL_ERROR',
            'error': str(exc),
        }


# ============================================================
# COMPLETE SINGLE SCAN EXECUTION
# ============================================================

def scan_one_cycle():

    global SCAN_NUMBER
    global SCAN_LAST_STATUS
    global SCAN_LAST_MANAGEMENT_SUCCESS

    if not SCAN_LOCK.acquire(blocking=False):

        print(
            'SCAN ALREADY RUNNING',
            flush=True
        )

        return

    SCAN_NUMBER += 1

    SCAN_LAST_STATUS = 'RUNNING'

    started = _scan_time.time()

    entry_ok = False

    management_ok = False

    reporting_ok = False

    manual = {
        'active': False,
        'status': 'OFF',
    }

    try:

        submission = scan_idle_unit12_result(
            'ENTRY_NOT_ATTEMPTED'
        )

        print(
            '=' * 80,
            flush=True
        )

        print(
            'CONTINUOUS SCAN NUMBER =',
            SCAN_NUMBER,
            'TIME WAT =',
            _SCAN_DT.now(SCAN_TZ).isoformat(),
            'BOT_MODE =',
            _scan_os.getenv('BOT_MODE', 'PAUSE'),
            flush=True
        )

        # ----------------------------------------------------
        # MANUAL DEMO CONTROLLER
        # ----------------------------------------------------

        # Manual entry priority does not suspend TP,
        # hedge, recovery, backup or reporting execution.

        manual = scan_manual_position_control()

        # ----------------------------------------------------
        # AUTOMATIC ENTRY PIPELINE
        # UNITS 3 TO 12
        # ----------------------------------------------------

        try:

            submission = scan_refresh_entry_pipeline(
                allow_submission=not manual['active']
            )

            entry_ok = not scan_result_has_error(
                submission
            )

            print(
                'SCAN UNIT 12 STATUS =',
                submission.get('status'),
                'REASON =',
                submission.get('skip_reason'),
                flush=True
            )

        except Exception as exc:

            submission = scan_error_unit12_result(
                str(exc)
            )

            print(
                'SCAN ENTRY PIPELINE ERROR =',
                repr(exc),
                flush=True
            )

        # ----------------------------------------------------
        # REFRESH DYNAMIC ATR FOR EXISTING POSITIONS
        # ----------------------------------------------------

        try:

            active = str(
                FRESH_RECONSTRUCTION_CONFIG[
                    'exchange'
                ]['market_symbol']
            ).upper()

            if (
                SCAN_LAST_ATR_SYMBOL != active
                or SCAN_LAST_ATR_TIME is None
                or SCAN_LAST_ATR_TIME < started
            ):

                scan_management_market_refresh()

        except Exception as exc:

            print(
                'SCAN MANAGEMENT REFRESH ERROR =',
                repr(exc),
                flush=True
            )

        # ----------------------------------------------------
        # EXISTING POSITION MANAGEMENT
        # INDEPENDENT OF NEW ENTRY RESULT
        # INDEPENDENT OF BOT_MODE
        # ----------------------------------------------------

        try:

            unit13, unit14 = scan_manage_position(
                submission
            )

            management_ok = not (
                scan_result_has_error(unit13)
                or scan_result_has_error(unit14)
            )

            if management_ok:

                SCAN_LAST_MANAGEMENT_SUCCESS = (
                    _scan_time.time()
                )

        except Exception as exc:

            print(
                'SCAN POSITION MANAGEMENT ERROR =',
                repr(exc),
                flush=True
            )

        # ----------------------------------------------------
        # REPORTING STATUS
        # ----------------------------------------------------

        reporting_ok = scan_reporting_status()

        # ----------------------------------------------------
        # FINAL SCAN RESULT
        # STATUS REPORTING ONLY
        # ----------------------------------------------------

        if entry_ok and management_ok:

            SCAN_LAST_STATUS = (
                'PASS'
                if reporting_ok
                else 'PASS_REPORTING_ERROR'
            )

        elif management_ok:

            SCAN_LAST_STATUS = (
                'MANAGEMENT_ONLY'
                if reporting_ok
                else 'MANAGEMENT_ONLY_REPORTING_ERROR'
            )

        elif entry_ok:

            SCAN_LAST_STATUS = (
                'POSITION_MANAGEMENT_ERROR'
            )

        else:

            SCAN_LAST_STATUS = (
                'ENTRY_AND_MANAGEMENT_ERROR'
            )

    except Exception as exc:

        SCAN_LAST_STATUS = 'SCAN_EXECUTION_ERROR'

        print(
            'SCAN EXECUTION ERROR =',
            repr(exc),
            flush=True
        )

    finally:

        try:

            scan_flush_configuration_notifications()

        finally:

            SCAN_LOCK.release()

        print(
            'SCAN MANUAL STATUS =',
            manual['status'],
            'SCAN ENTRY PIPELINE SUCCESS =',
            entry_ok,
            'SCAN MANAGEMENT SUCCESS =',
            management_ok,
            'SCAN REPORTING SUCCESS =',
            reporting_ok,
            flush=True
        )

        print(
            'SCAN FINAL STATUS =',
            SCAN_LAST_STATUS,
            'SCAN EXCHANGE ENVIRONMENT =',
            scan_scope(),
            flush=True
        )

        print(
            'SCAN CONTINUES = TRUE',
            flush=True
        )

    return {
        'status': SCAN_LAST_STATUS,
        'entry_success': entry_ok,
        'management_success': management_ok,
        'reporting_success': reporting_ok,
        'manual_status': manual['status'],
    }


# ============================================================
# OPTIONAL SCAN DIAGNOSTICS
# NOT AUTOMATICALLY EXECUTED
# NO STARTUP DEPENDENCY
# ============================================================

def scan_validation_v3():

    tests = {

        'NEGATIVE_PRECISION': (
            scan_precision_step(-1, 'TEST')
            == Decimal('10')
        ),

        'ZERO_PRECISION': (
            scan_precision_step(0, 'TEST')
            == Decimal('1')
        ),

        'POSITIVE_PRECISION': (
            scan_precision_step(3, 'TEST')
            == Decimal('0.001')
        ),

        'FRACTIONAL_QUANTITY': (
            scan_floor('6.5', '0.5')
            == Decimal('6.5')
        ),

        'TP_CONFIGURATION': (
            scan_parse_tp_roi('TP1:20,TP2:40')
            == {
                'TP1': Decimal(20),
                'TP2': Decimal(40),
            }
        ),

        'IDLE_NOT_ERROR': (
            not scan_result_has_error(
                scan_idle_unit12_result('TEST')
            )
        ),

        'ERROR_DETECTION': (
            scan_result_has_error(
                scan_error_unit12_result('TEST')
            )
        ),
    }

    for name, passed in tests.items():

        print(
            'SCAN TEST:',
            name,
            '=',
            'PASS' if passed else 'FAIL',
            flush=True
        )

    return all(tests.values())


# ============================================================
# CONTINUOUS SCAN SUPERVISOR
# ============================================================

# ============================================================
# UNIT 14 - RETAIN COMPLETED R2 CYCLE FOR B1-B5
# ============================================================

if '_unit14_restart_before_r2_fix' not in globals():
    _unit14_restart_before_r2_fix = unit_14_restart_hedge_sequence


def unit_14_restart_hedge_sequence(cycle, config, mark, atr):

    cycle_id = cycle['cycle_id']

    if unit_14_stage_completed(cycle_id, 'R2'):

        print(
            'UNIT 14 HEDGE RESTART = DISABLED_AFTER_R2',
            'CYCLE =', cycle_id,
            'NEXT = B1_B5_MONITORING',
            flush=True
        )

        return None

    return _unit14_restart_before_r2_fix(
        cycle, config, mark, atr
    )


# ============================================================
# END UNIT 14 R2 SEQUENCE CORRECTION
# ============================================================
def scan_forever():

    global SCAN_INTERVAL_SECONDS

    print(
        'CONTINUOUS SCAN CONTROLLER V5 STARTED',
        flush=True
    )

    print(
        'SCAN MANAGEMENT INDEPENDENT OF '
        'BOT_MODE AND MANUAL ENTRY MODE',
        flush=True
    )

    try:

        scan_restore_accepted_configuration(
            FRESH_RECONSTRUCTION_CONFIG
        )

    except Exception as exc:

        print(
            'SCAN CONFIGURATION RESTORE ERROR =',
            repr(exc),
            flush=True
        )

    scan_flush_configuration_notifications()

    while True:

        started = _scan_time.monotonic()

        try:

            scan_one_cycle()

        except Exception as exc:

            print(
                'SCAN SUPERVISOR ERROR =',
                repr(exc),
                flush=True
            )

        # ----------------------------------------------------
        # CURRENT RENDER SCAN INTERVAL
        # ----------------------------------------------------

        SCAN_INTERVAL_SECONDS = scan_interval()

        elapsed = (
            _scan_time.monotonic() - started
        )

        sleep_for = max(
            0.1,
            SCAN_INTERVAL_SECONDS - elapsed
        )

        print(
            'SCAN ELAPSED SECONDS =',
            round(elapsed, 2),
            'NEXT SLEEP SECONDS =',
            round(sleep_for, 2),
            flush=True
        )

        _scan_time.sleep(sleep_for)


# ============================================================
# END COMPLETE CONTINUOUS SCAN CONTROLLER V5
# MANUAL DEMO CONTROLLER FOLLOWS
# NO SCAN STARTUP CALL HERE
# ZERO INDENTATION
# ============================================================


# ============================================================
# WEEX MANUAL DEMO POSITION CONTROLLER V3
# COMPLETE REPLACEMENT
# ZERO INDENTATION
# ============================================================

import os as _dpc_os
import json as _dpc_json
import time as _dpc_time
import sqlite3 as _dpc_sql
import hashlib as _dpc_hashlib
import uuid as _dpc_uuid

from contextlib import closing as _dpc_closing
from decimal import Decimal as _DPC_D
from decimal import ROUND_DOWN as _DPC_ROUND_DOWN


# ============================================================
# EXISTING SQLITE DATABASE
# ============================================================

_DPC_JOURNAL_DIR = '/var/data/demo_position_control'

_DPC_DB_PATH = _dpc_os.path.join(
    _DPC_JOURNAL_DIR,
    'manual_execution_v2.sqlite3'
)

_DPC_TERMINAL_COMMANDS = {
    'CLOSED_CONFIRMED',
    'POSITION_CHANGED',
    'POSITION_ALREADY_FLAT',
    'NO_POSITION',
    'TARGET_FILLED_POSITION_REMAINS',
}

_DPC_CLOSE_COMMANDS = {
    'CLOSE_LONG',
    'CLOSE_SHORT',
    'CLOSE_ALL',
}


# ============================================================
# RENDER SETTINGS AND DECIMAL HELPERS
# ============================================================

def dpc_setting(name, default=''):

    return _dpc_os.getenv(
        name,
        default
    ).strip()


def dpc_decimal(value):

    number = _DPC_D(str(value))

    if not number.is_finite():
        raise ValueError('DPC_INVALID_DECIMAL')

    return number


def dpc_amount(value):

    return format(
        dpc_decimal(value).normalize(),
        'f'
    )


def dpc_now_ms():

    return int(_dpc_time.time() * 1000)


# ============================================================
# DEMO CONTROLLER EXECUTION ENVIRONMENT
# ============================================================

def dpc_demo_active():

    config = FRESH_RECONSTRUCTION_CONFIG

    return (

        str(unit_14_scope()).upper() == 'DEMO'

        and bool(unit_14_legacy_demo(config))

    )


# ============================================================
# UNIVERSAL ACTIVE SYMBOLS
# ============================================================

def dpc_symbols():

    market, symbol = unit_14_active_symbols()

    return (
        str(market).upper(),
        str(symbol).upper()
    )


def dpc_positions():

    positions = unit_14_v3_positions()

    if not isinstance(positions, dict):
        raise RuntimeError('DPC_INVALID_POSITION_RESPONSE')

    return positions


# ============================================================
# CURRENT CONTRACT SPECIFICATIONS
# ============================================================

def dpc_contract_details():

    config = FRESH_RECONSTRUCTION_CONFIG

    market, symbol = dpc_symbols()

    try:

        contract = scan_contract_details(config)

        if not contract.get('confirmed'):
            raise ValueError('DPC_CONTRACT_NOT_LOADED')

    except Exception:

        try:

            scan_load_symbol_specifications(
                config,
                market
            )

            contract = scan_contract_details(config)

            if not contract.get('confirmed'):
                raise ValueError('DPC_CONTRACT_NOT_LOADED')

        except Exception as exc:

            print(
                'DPC CONTRACT DETAILS UNAVAILABLE =',
                type(exc).__name__,
                flush=True
            )

            contract = {}

    return {
        'market_symbol': market,
        'demo_symbol': symbol,
        'quantity_step': contract.get('quantity_step'),
        'minimum_quantity': contract.get('minimum_quantity'),
        'contract_multiplier': contract.get('contract_multiplier'),
    }


# ============================================================
# POSITION ENTRY PRICE
# ============================================================

def dpc_entry_price(position):

    for key in (
        'avgPrice',
        'entryPrice',
        'openPriceAvg'
    ):

        try:

            value = dpc_decimal(position.get(key))

            if value > 0:
                return value

        except Exception:
            continue

    return None


# ============================================================
# MANUAL POSITION INSPECTION
# ============================================================

def dpc_inspect():

    positions = dpc_positions()

    market, symbol = dpc_symbols()

    try:

        mark = dpc_decimal(
            unit_14_v3_mark()
        )

    except Exception:

        mark = None

    precision = FRESH_RECONSTRUCTION_CONFIG.get(
        'market_precision',
        {}
    )

    multiplier = None

    if (

        str(
            precision.get('specifications_symbol', '')
        ).upper() == market

        and precision.get(
            'symbol_specifications_confirmed'
        )

    ):

        try:

            multiplier = dpc_decimal(
                precision['contract_multiplier']
            )

        except Exception:
            pass

    print(
        'DEMO POSITION CONTROLLER = INSPECT',
        'MARKET =',
        market,
        'ORDER SYMBOL =',
        symbol,
        'MARK =',
        mark,
        'OPEN POSITIONS =',
        len(positions),
        flush=True
    )

    for side, position in positions.items():

        size = dpc_decimal(position['size'])

        entry = dpc_entry_price(position)

        pnl = position.get(
            'unrealizedPnl',
            position.get('unrealizedProfit')
        )

        if (
            pnl is None
            and entry is not None
            and mark is not None
            and multiplier is not None
        ):

            pnl = (
                mark - entry
                if side == 'LONG'
                else entry - mark
            ) * size * multiplier

        print(
            'DPC POSITION =',
            side,
            'POSITION ID =',
            position.get('positionId')
            or position.get('id')
            or 'N/A',
            'SIZE =',
            size,
            'ENTRY =',
            entry,
            'MARK =',
            mark,
            'LEVERAGE =',
            position.get('leverage', 'N/A'),
            'LIQUIDATION =',
            position.get(
                'liquidationPrice',
                position.get('liqPrice', 'N/A')
            ),
            'UNREALIZED PNL =',
            pnl,
            flush=True
        )

    return positions


# ============================================================
# EXISTING SQLITE MANUAL EXECUTION JOURNAL
# NO HISTORY DELETION
# ============================================================

def dpc_db():

    _dpc_os.makedirs(
        _DPC_JOURNAL_DIR,
        exist_ok=True
    )

    db = _dpc_sql.connect(
        _DPC_DB_PATH,
        timeout=0.5,
        isolation_level=None
    )

    db.row_factory = _dpc_sql.Row

    try:

        db.execute('PRAGMA journal_mode=WAL')

        db.executescript("""

            CREATE TABLE IF NOT EXISTS dpc_commands_v2 (

                command_key TEXT PRIMARY KEY,

                command_id TEXT NOT NULL,

                symbol TEXT NOT NULL,

                position_side TEXT NOT NULL,

                position_identity TEXT NOT NULL,

                original_quantity TEXT NOT NULL,

                state TEXT NOT NULL,

                created_at INTEGER NOT NULL,

                updated_at INTEGER NOT NULL

            );

            CREATE TABLE IF NOT EXISTS dpc_orders_v2 (

                client_id TEXT PRIMARY KEY,

                command_key TEXT NOT NULL,

                symbol TEXT NOT NULL,

                position_side TEXT NOT NULL,

                quantity TEXT NOT NULL,

                confirmed_filled TEXT NOT NULL DEFAULT '0',

                exchange_order_id TEXT,

                state TEXT NOT NULL,

                created_at INTEGER NOT NULL,

                updated_at INTEGER NOT NULL

            );

            CREATE INDEX IF NOT EXISTS
                dpc_order_command_index_v2

            ON dpc_orders_v2(command_key);

        """)

        return db

    except Exception:

        db.close()

        raise


def dpc_rows(sql, params=()):

    with _dpc_closing(dpc_db()) as db:

        return [
            dict(row)
            for row in db.execute(
                sql,
                params
            ).fetchall()
        ]


def dpc_write(sql, params=()):

    with _dpc_closing(dpc_db()) as db:

        return db.execute(
            sql,
            params
        ).rowcount


# ============================================================
# EXISTING COMMAND IDENTITY
# ============================================================

def dpc_command_key(
    command_id,
    symbol,
    side
):

    raw = (
        str(command_id)
        + '|'
        + str(symbol)
        + '|'
        + str(side)
    )

    return _dpc_hashlib.sha256(
        raw.encode('utf-8')
    ).hexdigest()


# ============================================================
# EXCHANGE POSITION IDENTITY
# ============================================================

def dpc_position_identity(position):

    rows = (
        position.get('_unit14_separated_rows')
        or [position]
    )

    tokens = []

    for row in rows:

        pid = (
            row.get('positionId')
            or row.get('id')
        )

        opened = (
            row.get('createdTime')
            or row.get('openTime')
        )

        if not pid and not opened:
            return 'UNKNOWN'

        text = str(
            row.get('symbol')
            or position.get('symbol')
            or ''
        ).upper()

        text += '|' + str(
            row.get('positionSide')
            or row.get('side')
            or position.get('side')
            or ''
        ).upper()

        text += (
            '|'
            + str(pid or '')
            + '|'
            + str(opened or '')
        )

        tokens.append(
            _dpc_hashlib.sha256(
                text.encode('utf-8')
            ).hexdigest()
        )

    return 'DPC3:' + _dpc_json.dumps(
        sorted(set(tokens))
    )


def dpc_same_position(command, position):

    original = command['position_identity']

    current = dpc_position_identity(position)

    if (
        original.startswith('DPC3:')
        and current.startswith('DPC3:')
    ):

        return set(
            _dpc_json.loads(current[5:])
        ).issubset(
            set(_dpc_json.loads(original[5:]))
        )

    if original == 'UNKNOWN':
        return False

    return str(
        unit_13_cycle_id(position)
    ) == original


# ============================================================
# PRESERVE LEGACY JSON COMMAND HISTORY
# ============================================================

def dpc_legacy_command_exists(command_id):

    digest = _dpc_hashlib.sha256(
        str(command_id).encode('utf-8')
    ).hexdigest()

    return _dpc_os.path.isfile(
        _dpc_os.path.join(
            _DPC_JOURNAL_DIR,
            digest + '.json'
        )
    )


# ============================================================
# READ EXISTING MANUAL COMMAND
# ============================================================

def dpc_read_command(command_key):

    rows = dpc_rows(

        """
        SELECT *
        FROM dpc_commands_v2
        WHERE command_key=?
        """,

        (command_key,)

    )

    return rows[0] if rows else None


def dpc_find_command(command_id, side):

    rows = dpc_rows(

        """
        SELECT *
        FROM dpc_commands_v2
        WHERE command_id=?
        AND position_side=?
        ORDER BY created_at,command_key
        LIMIT 1
        """,

        (
            str(command_id),
            side
        )

    )

    return rows[0] if rows else None


# ============================================================
# REGISTER INDEPENDENT MANUAL CLOSE COMMAND
# ============================================================

def dpc_command_claim(
    command_id,
    symbol,
    side,
    position
):

    key = dpc_command_key(
        command_id,
        symbol,
        side
    )

    identity = (
        dpc_position_identity(position)
        if position
        else 'NONE'
    )

    quantity = (
        dpc_decimal(position['size'])
        if position
        else _DPC_D(0)
    )

    now = dpc_now_ms()

    with _dpc_closing(dpc_db()) as db:

        db.execute('BEGIN IMMEDIATE')

        previous = db.execute(

            """
            SELECT *
            FROM dpc_commands_v2
            WHERE command_id=?
            AND position_side=?
            ORDER BY created_at,command_key
            LIMIT 1
            """,

            (
                str(command_id),
                side
            )

        ).fetchone()

        if previous is not None:

            db.execute('COMMIT')

            return dict(previous)

        db.execute(

            """

            INSERT OR IGNORE INTO dpc_commands_v2 (

                command_key,
                command_id,
                symbol,
                position_side,
                position_identity,
                original_quantity,
                state,
                created_at,
                updated_at

            )

            VALUES (?,?,?,?,?,?,?,?,?)

            """,

            (
                key,
                str(command_id),
                symbol,
                side,
                identity,
                str(quantity),
                'ACTIVE' if position else 'NO_POSITION',
                now,
                now
            )

        )

        db.execute('COMMIT')

    return dpc_read_command(key)


# ============================================================
# UPDATE MANUAL COMMAND STATE
# ============================================================

def dpc_update_command(command_key, state):

    dpc_write(

        """
        UPDATE dpc_commands_v2
        SET state=?,updated_at=?
        WHERE command_key=?
        """,

        (
            state,
            dpc_now_ms(),
            command_key
        )

    )


# ============================================================
# READ EXISTING ORDER ATTEMPTS
# ============================================================

def dpc_read_orders(command_key):

    return dpc_rows(

        """
        SELECT *
        FROM dpc_orders_v2
        WHERE command_key=?
        ORDER BY created_at,client_id
        """,

        (command_key,)

    )


def dpc_terminal(state):

    return str(state).upper() in (
        'FILLED',
        'CANCELED',
        'CANCELLED',
        'REJECTED',
        'EXPIRED',
        'PARTIAL_TERMINAL',
        'TERMINAL_UNFILLED',
    )


# ============================================================
# REGISTER MANUAL ORDER ATTEMPT
# ============================================================

def dpc_order_claim(command, quantity):

    with _dpc_closing(dpc_db()) as db:

        db.execute('BEGIN IMMEDIATE')

        current = db.execute(
            'SELECT state FROM dpc_commands_v2 WHERE command_key=?',
            (command['command_key'],)
        ).fetchone()

        rows = db.execute(
            'SELECT state FROM dpc_orders_v2 WHERE command_key=?',
            (command['command_key'],)
        ).fetchall()

        if (

            current is None

            or current['state'] in _DPC_TERMINAL_COMMANDS

            or any(
                not dpc_terminal(row['state'])
                for row in rows
            )

        ):

            db.execute('ROLLBACK')

            return None

        client = (
            'DPC-'
            + _dpc_uuid.uuid4().hex[:24]
        )

        now = dpc_now_ms()

        db.execute(

            """

            INSERT INTO dpc_orders_v2 (

                client_id,
                command_key,
                symbol,
                position_side,
                quantity,
                confirmed_filled,
                state,
                created_at,
                updated_at

            )

            VALUES (?,?,?,?,?,'0','SUBMITTING',?,?)

            """,

            (
                client,
                command['command_key'],
                command['symbol'],
                command['position_side'],
                str(quantity),
                now,
                now
            )

        )

        db.execute('COMMIT')

        return client


# ============================================================
# UPDATE CONFIRMED ORDER EXECUTION
# ============================================================

def dpc_update_order(
    client_id,
    state,
    exchange_order_id=None,
    confirmed_filled=None
):

    with _dpc_closing(dpc_db()) as db:

        db.execute('BEGIN IMMEDIATE')

        row = db.execute(

            """
            SELECT *
            FROM dpc_orders_v2
            WHERE client_id=?
            """,

            (client_id,)

        ).fetchone()

        if row is None:

            db.execute('ROLLBACK')

            return False

        filled = dpc_decimal(
            row['confirmed_filled']
        )

        if confirmed_filled is not None:

            filled = max(
                filled,
                dpc_decimal(confirmed_filled)
            )

        old_id = row['exchange_order_id']

        if (
            old_id
            and exchange_order_id
            and str(old_id) != str(exchange_order_id)
        ):

            raise RuntimeError(
                'DPC_EXCHANGE_ORDER_ID_CONFLICT'
            )

        if row['state'] == 'FILLED':

            state = 'FILLED'

        elif filled >= dpc_decimal(row['quantity']):

            state = 'FILLED'

        elif str(state).upper() == 'FILLED':

            state = (
                'PARTIAL_TERMINAL'
                if filled > 0
                else 'FILL_QUANTITY_UNREPORTED'
            )

        db.execute(

            """

            UPDATE dpc_orders_v2

            SET state=?,
                confirmed_filled=?,
                exchange_order_id=?,
                updated_at=?

            WHERE client_id=?

            """,

            (
                str(state).upper(),
                str(filled),
                exchange_order_id or old_id,
                dpc_now_ms(),
                client_id
            )

        )

        db.execute('COMMIT')

        return True


# ============================================================
# EXISTING EXCHANGE ORDER HISTORY
# ============================================================

def dpc_history(symbol):

    history = unit_14_v3_history(
        demo_symbol=symbol
    )

    if not isinstance(history, list):

        raise RuntimeError(
            'DPC_INVALID_HISTORY_RESPONSE'
        )

    return history


# ============================================================
# MATCH MANUAL ORDER ID AND CLIENT ORDER ID
# ============================================================

def dpc_match_order(attempt, history):

    expected = (
        'SELL'
        if attempt['position_side'] == 'LONG'
        else 'BUY'
    )

    matches = []

    for record in history:

        if not isinstance(record, dict):
            continue

        cid = (
            record.get('clientOrderId')
            or record.get('newClientOrderId')
            or record.get('clientOid')
        )

        oid = (
            record.get('orderId')
            or record.get('order_id')
        )

        if attempt.get('exchange_order_id') and oid:

            equal = (
                str(oid)
                == str(attempt['exchange_order_id'])
            )

        else:

            equal = (
                cid is not None
                and str(cid) == attempt['client_id']
            )

        if not equal:
            continue

        if str(
            record.get('symbol')
            or attempt['symbol']
        ).upper() != attempt['symbol']:

            continue

        pos_side = str(
            record.get('positionSide')
            or record.get('holdSide')
            or ''
        ).upper()

        order_side = str(
            record.get('side')
            or ''
        ).upper()

        if pos_side and pos_side != attempt['position_side']:
            continue

        if order_side and order_side != expected:
            continue

        matches.append(record)

    if not matches:
        return None

    ids = {

        str(
            r.get('orderId')
            or r.get('order_id')
        )

        for r in matches

        if r.get('orderId') or r.get('order_id')

    }

    if len(ids) > 1:

        raise RuntimeError(
            'DPC_CONFLICTING_ORDER_HISTORY'
        )

    return max(

        matches,

        key=lambda r: (

            dpc_decimal(
                r.get('executedQty')
                or r.get('filledQty')
                or 0
            ),

            str(
                r.get('updateTime')
                or r.get('updatedAt')
                or ''
            )

        )

    )


# ============================================================
# RECONCILE EXISTING MANUAL ORDER ATTEMPTS
# ============================================================

def dpc_reconcile_command(command):

    attempts = dpc_read_orders(
        command['command_key']
    )

    pending = [
        row
        for row in attempts
        if not dpc_terminal(row['state'])
    ]

    history = []

    if pending:

        try:

            history = dpc_history(
                command['symbol']
            )

        except Exception as exc:

            print(
                'DPC HISTORY ERROR =',
                type(exc).__name__,
                flush=True
            )

    for attempt in pending:

        record = dpc_match_order(
            attempt,
            history
        )

        if record is None and attempt.get('exchange_order_id'):

            try:

                response = unit_14_v3_signed_request(
                    'GET',
                    UNIT14_V3_ORDER,
                    {
                        'orderId': attempt['exchange_order_id']
                    }
                )

                row = (
                    response.get('data')
                    if isinstance(response, dict)
                    else None
                )

                record = dpc_match_order(

                    attempt,

                    [
                        row
                        if isinstance(row, dict)
                        else response
                    ]

                )

            except Exception:
                pass

        if record is None:
            continue

        details = unit_14_response_details(record)

        dpc_update_order(

            attempt['client_id'],

            details['state'],

            details.get('exchange_order_id'),

            details.get('confirmed_filled')

        )

    attempts = dpc_read_orders(
        command['command_key']
    )

    confirmed = sum(

        (
            dpc_decimal(row['confirmed_filled'])
            for row in attempts
        ),

        _DPC_D(0)

    )

    original = dpc_decimal(
        command['original_quantity']
    )

    return {

        'confirmed_filled': confirmed,

        'original_quantity': original,

        'remaining_quantity': max(
            _DPC_D(0),
            original - confirmed
        ),

        'pending': any(
            not dpc_terminal(row['state'])
            for row in attempts
        ),

        'attempts': attempts,

    }


# ============================================================
# UNIT 15 MANUAL CLOSE NOTIFICATION
# ============================================================

def dpc_notify_completion(
    command,
    confirmed_quantity,
    state='CLOSED_CONFIRMED'
):

    if confirmed_quantity <= 0:
        return

    notification_id = (

        'DPC:'

        + command['command_key']

        + ':'

        + dpc_amount(confirmed_quantity)

    )

    attempts = dpc_read_orders(
        command['command_key']
    )

    ids = sorted({

        str(row['exchange_order_id'])

        for row in attempts

        if row.get('exchange_order_id')

    })

    message = (

        'WEEX DEMO MANUAL CLOSE\n'

        f"Symbol: {command['symbol']}\n"

        f"Position: {command['position_side']}\n"

        f"Confirmed closed quantity: "
        f"{dpc_amount(confirmed_quantity)}\n"

        "Order ID(s): "

        + (', '.join(ids) or 'N/A')

        + "\nStatus: "

        + state

    )

    try:

        unit15_queue_notification(
            notification_id,
            message
        )

    except Exception as exc:

        print(
            'DPC NOTIFICATION ERROR =',
            type(exc).__name__,
            flush=True
        )


# ============================================================
# DIRECT MANUAL MARKET CLOSE
# REUSE UNIT 14 EXECUTION INTERFACE
# ============================================================

def dpc_submit_close(command, quantity):

    if not dpc_demo_active():

        return 'DEMO_CONTROL_NOT_APPLICABLE'

    client_id = dpc_order_claim(
        command,
        quantity
    )

    if client_id is None:

        return 'RECONCILIATION_PENDING'

    try:

        if not dpc_demo_active():

            dpc_update_order(
                client_id,
                'REJECTED'
            )

            return 'DEMO_CONTROL_NOT_APPLICABLE'

        reply = unit_14_submit_close(

            command['symbol'],

            command['position_side'],

            quantity,

            client_id

        )

        details = unit_14_response_details(reply)

        dpc_update_order(

            client_id,

            details['state'],

            details.get('exchange_order_id'),

            details.get('confirmed_filled')

        )

        print(

            'DPC ORDER =',

            client_id,

            'EXCHANGE ORDER ID =',

            details.get('exchange_order_id'),

            'STATUS =',

            details['state'],

            flush=True

        )

        return details['state']

    except Exception as exc:

        dpc_update_order(
            client_id,
            'ACK_UNKNOWN'
        )

        print(

            'DPC ACK UNKNOWN =',

            type(exc).__name__,

            flush=True

        )

        return 'ACK_UNKNOWN'


# ============================================================
# COMPLETE MANUAL COMMAND RESULT
# ============================================================

def dpc_finish(
    command,
    reconciliation,
    state
):

    dpc_update_command(
        command['command_key'],
        state
    )

    dpc_notify_completion(

        command,

        reconciliation['confirmed_filled'],

        state

    )

    return state


# ============================================================
# INDEPENDENT LONG AND SHORT POSITION CLOSING
# ============================================================

def dpc_close(side, command_id):

    side = str(side).upper()

    if side not in ('LONG', 'SHORT'):

        raise ValueError(
            'DPC_INVALID_POSITION_SIDE'
        )

    if not str(command_id or '').strip():

        return 'COMMAND_ID_REQUIRED'

    if not dpc_demo_active():

        return 'DEMO_CONTROL_NOT_APPLICABLE'

    _, symbol = dpc_symbols()

    command = dpc_find_command(
        command_id,
        side
    )

    # --------------------------------------------------------
    # PREVIOUSLY COMPLETED COMMAND
    # --------------------------------------------------------

    if command and command['state'] in _DPC_TERMINAL_COMMANDS:

        reconciliation = dpc_reconcile_command(
            command
        )

        dpc_notify_completion(

            command,

            reconciliation['confirmed_filled'],

            command['state']

        )

        return command['state']

    # --------------------------------------------------------
    # NEW MANUAL COMMAND
    # --------------------------------------------------------

    if command is None:

        if dpc_legacy_command_exists(command_id):

            return 'LEGACY_COMMAND_REQUIRES_NEW_ID'

        command = dpc_command_claim(

            command_id,

            symbol,

            side,

            dpc_positions().get(side)

        )

        if command['state'] in _DPC_TERMINAL_COMMANDS:

            return command['state']

    # --------------------------------------------------------
    # RECONCILE PREVIOUS CLOSE ATTEMPTS
    # --------------------------------------------------------

    reconciliation = dpc_reconcile_command(command)

    if reconciliation['pending']:

        return 'RECONCILIATION_PENDING'

    if command['symbol'] != symbol:

        return 'COMMAND_SYMBOL_CHANGED'

    position = dpc_positions().get(side)

    if position is None:

        state = (

            'CLOSED_CONFIRMED'

            if reconciliation['remaining_quantity'] == 0

            else 'POSITION_ALREADY_FLAT'

        )

        return dpc_finish(
            command,
            reconciliation,
            state
        )

    if reconciliation['remaining_quantity'] == 0:

        return dpc_finish(

            command,

            reconciliation,

            'TARGET_FILLED_POSITION_REMAINS'

        )

    same = dpc_same_position(
        command,
        position
    )

    if not same and not (

        command['position_identity'] == 'UNKNOWN'

        and not reconciliation['attempts']

    ):

        return dpc_finish(

            command,

            reconciliation,

            'POSITION_CHANGED'

        )

    # --------------------------------------------------------
    # CURRENT REMAINING CLOSE QUANTITY
    # --------------------------------------------------------

    quantity = min(

        dpc_decimal(position['size']),

        reconciliation['remaining_quantity']

    )

    contract = dpc_contract_details()

    step = contract['quantity_step']

    if step is not None:

        step = dpc_decimal(step)

        if step > 0:

            quantity = (

                quantity / step

            ).to_integral_value(

                rounding=_DPC_ROUND_DOWN

            ) * step

    if quantity <= 0:

        return 'EXCHANGE_QUANTITY_STEP_UNEXECUTABLE'

    # No available funds or entry margin requirement.
    # Exchange determines whether closing quantity is accepted.

    submission = dpc_submit_close(

        command,

        quantity

    )

    print(

        'DPC SUBMISSION STATUS =',

        submission,

        flush=True

    )

    # --------------------------------------------------------
    # IMMEDIATE EXECUTION RECONCILIATION
    # --------------------------------------------------------

    reconciliation = dpc_reconcile_command(command)

    if reconciliation['pending']:

        return 'RECONCILIATION_PENDING'

    position = dpc_positions().get(side)

    if position is None:

        state = (

            'CLOSED_CONFIRMED'

            if reconciliation['remaining_quantity'] == 0

            else 'POSITION_ALREADY_FLAT'

        )

        return dpc_finish(

            command,

            reconciliation,

            state

        )

    if reconciliation['remaining_quantity'] == 0:

        return dpc_finish(

            command,

            reconciliation,

            'TARGET_FILLED_POSITION_REMAINS'

        )

    return 'REMAINING_POSITION_PENDING'


# ============================================================
# RENDER MANUAL DEMO COMMAND PROCESSOR
# ============================================================

def dpc_process():

    command = dpc_setting(

        'DEMO_POSITION_CONTROL',

        'OFF'

    ).upper()

    command_id = dpc_setting(
        'DEMO_CONTROL_COMMAND_ID'
    )

    if command == 'OFF':

        return 'OFF'

    if (

        command not in _DPC_CLOSE_COMMANDS

        and command not in ('INSPECT', 'STATUS')

    ):

        return 'UNKNOWN_COMMAND'

    if not dpc_demo_active():

        return 'DEMO_CONTROL_NOT_APPLICABLE'

    scan_refresh_active_pair(
        FRESH_RECONSTRUCTION_CONFIG
    )

    unit_14_set_context(
        FRESH_RECONSTRUCTION_CONFIG
    )

    # --------------------------------------------------------
    # READ-ONLY INSPECTION
    # --------------------------------------------------------

    if command in ('INSPECT', 'STATUS'):

        dpc_inspect()

        return 'INSPECTED'

    if not command_id:

        return 'COMMAND_ID_REQUIRED'

    # DEMO_CONTROL_ARM is no longer an execution gate.

    # --------------------------------------------------------
    # INDEPENDENT CLOSE ALL
    # --------------------------------------------------------

    if command == 'CLOSE_ALL':

        if dpc_legacy_command_exists(command_id) and not any(

            dpc_find_command(
                command_id + '-' + side,
                side
            )

            for side in ('LONG', 'SHORT')

        ):

            return 'LEGACY_COMMAND_REQUIRES_NEW_ID'

        results = {}

        for side in ('LONG', 'SHORT'):

            try:

                results[side] = dpc_close(

                    side,

                    command_id + '-' + side

                )

            except Exception as exc:

                results[side] = (

                    'ERROR:'

                    + str(exc)

                )

        print(

            'DEMO CONTROL CLOSE ALL RESULTS =',

            results,

            flush=True

        )

        if all(

            state in (

                'CLOSED_CONFIRMED',

                'NO_POSITION',

                'POSITION_ALREADY_FLAT',

            )

            for state in results.values()

        ) and not dpc_positions():

            return 'CLOSE_ALL_CONFIRMED_FLAT'

        if all(

            state in _DPC_TERMINAL_COMMANDS

            for state in results.values()

        ):

            return (

                'CLOSE_ALL_COMMAND_TERMINAL:'

                + _dpc_json.dumps(results)

            )

        return (

            'CLOSE_ALL_PENDING:'

            + _dpc_json.dumps(results)

        )

    # --------------------------------------------------------
    # SINGLE POSITION SIDE CLOSE
    # --------------------------------------------------------

    result = dpc_close(

        command.split('_', 1)[1],

        command_id

    )

    print(

        'DEMO CONTROL RESULT =',

        result,

        flush=True

    )

    return result


# ============================================================
# CONTINUOUS SCAN V5 MANUAL HANDOVER
# INSPECTION DOES NOT BLOCK AUTOMATIC ENTRY
# NON-DEMO CONTROLLER DOES NOT BLOCK AUTOMATIC ENTRY
# ============================================================

def scan_manual_position_control():

    command = dpc_setting(

        'DEMO_POSITION_CONTROL',

        'OFF'

    ).upper()

    if command == 'OFF':

        return {

            'active': False,

            'status': 'OFF',

        }

    active = False

    try:

        active = (

            command in _DPC_CLOSE_COMMANDS

            and bool(
                dpc_setting('DEMO_CONTROL_COMMAND_ID')
            )

            and dpc_demo_active()

        )

        result = dpc_process()

        if result in (

            'DEMO_CONTROL_NOT_APPLICABLE',

            'UNKNOWN_COMMAND',

            'COMMAND_ID_REQUIRED',

            'COMMAND_SYMBOL_CHANGED',

            'LEGACY_COMMAND_REQUIRES_NEW_ID',

        ):

            active = False

        print(

            'SCAN DEMO CONTROL STATUS =',

            result,

            flush=True

        )

        return {

            'active': active,

            'status': result,

            'result': result,

        }

    except Exception as exc:

        print(

            'SCAN DEMO CONTROL ERROR =',

            type(exc).__name__,

            flush=True

        )

        return {

            'active': active,

            'status': 'MANUAL_CONTROL_ERROR',

            'error': str(exc),

        }


# ============================================================
# END COMPLETE WEEX MANUAL DEMO POSITION CONTROLLER V3
# ZERO INDENTATION
# ============================================================


# ============================================================
# SINGLE CONTINUOUS SCAN V5 ACTIVATION
# ALL UNITS AND CONTROLLERS NOW DEFINED
# ============================================================

# ============================================================
# UNIT 13/14 - CONFIRMED HEDGE OPENING RECONCILIATION
# ============================================================

_unit13_inherit_original = unit_13_register_inherited


def unit_13_reconcile_hedge_openings(position, identity, history):
    D = unit_13_v4_D
    symbol = position['symbol']
    side = unit_13_side(position)
    parent = identity['cycle_id']
    env = unit_13_scope()
    actual = unit_13_size(position)
    vid = unit_13_virtual_id(parent, symbol, side, 'E0')

    lots = unit_13_virtual_lots(parent, symbol, side)
    e0 = next((x for x in lots if x['entry_stage'] == 'E0'), None)
    if not e0:
        return

    other = D(0)
    for lot in lots:
        rec = unit_13_reconcile_cycle(
            symbol, side, lot['ledger_cycle_id'], history
        )
        if rec.get('history_error') or any(
            rec['unresolved_quantity'].values()
        ):
            return

        adj = unit_13_virtual_adjustments(lot['virtual_id'])

        if lot['entry_stage'] == 'E0':
            e0_rec, e0_adj = rec, adj
            old_remaining = unit_13_adjusted_remaining(lot, rec, adj)
        else:
            other += unit_13_adjusted_remaining(lot, rec, adj)

    if old_remaining + other == actual:
        return

    # Identify the associated conversion cycle.

    unit_14_set_context(unit_13_config())
    owners = []

    for cycle in unit_14_active_cycles(symbol):
        cid = cycle['cycle_id']

        known = unit_14_state_get(
            cid, 'ASSOCIATED_POSITION_CYCLES', [cid]
        )

        if parent in known and cycle['original_side'] != side:
            owners.append(cid)

    if len(owners) != 1:
        print(
            'UNIT 13 HEDGE RECONCILIATION = OWNER_NOT_UNIQUE',
            symbol, side, parent, flush=True
        )
        return

    cid = owners[0]

    orders = {
        str(h['orderId']): h
        for h in history
        if h.get('orderId')
    }

    fills = {}
    bound = False

    # Recover confirmed H1/H2 opening transactions.

    for row in unit_14_confirmed_transaction_records(symbol):

        if (
            row['cycle_id'] != cid
            or row['action'] not in ('H1-H', 'H2-H')
            or row['position_side'] != side
            or row.get('is_close')
        ):
            continue

        oid = str(row['exchange_order_id'])
        qty = D(row['confirmed_filled'])

        context = unit_14_state_get(
            cid,
            'ORDER_CONTEXT_' + row['client_id'],
            {}
        ) or {}

        h = orders.get(oid, {})

        if (
            context.get('parent_cycle_id') not in (None, parent)
            or (
                h.get('positionId')
                and identity.get('position_id')
                and str(h['positionId']) != identity['position_id']
            )
        ):
            print(
                'UNIT 13 HEDGE RECONCILIATION = POSITION_MISMATCH',
                oid, flush=True
            )
            return

        bound = bound or context.get('parent_cycle_id') == parent

        bound = bound or bool(
            h.get('positionId')
            and identity.get('position_id')
            and str(h['positionId']) == identity['position_id']
        )

        price = unit_14_fill_price(row)

        if D(h.get('executedQty') or h.get('filledQty') or 0) == qty:
            price = D(h.get('avgPrice') or price or 0)

        if qty <= 0 or price <= 0:
            print(
                'UNIT 13 HEDGE RECONCILIATION = FILL_DATA_MISSING',
                oid, flush=True
            )
            return

        if oid in fills and fills[oid] != (qty, price):
            return

        fills[oid] = (qty, price)

    if not fills:
        return

    if not bound:
        print(
            'UNIT 13 HEDGE RECONCILIATION = ORDER_PARENT_UNVERIFIED',
            symbol, side, parent, flush=True
        )
        return

    # Preserve previously confirmed closing transactions.

    opening = sum(
        (q for q, p in fills.values()),
        D(0)
    )

    remaining = (
        opening
        - sum(e0_rec['filled'].values(), D(0))
        - sum(
            (
                q for a, q in e0_adj.items()
                if a != 'RECOVERY_OPEN'
            ),
            D(0)
        )
        + e0_adj.get('RECOVERY_OPEN', D(0))
    )

    if remaining < 0 or remaining + other != actual:
        print(
            'UNIT 13 HEDGE RECONCILIATION = QUANTITY_MISMATCH',
            'EXPECTED =', remaining + other,
            'EXCHANGE =', actual,
            flush=True
        )
        return

    # Restore confirmed openings atomically.
    # Preserve all TP and independent backup records.

    with closing(unit_13_db()) as db, db:

        db.execute('BEGIN IMMEDIATE')

        old = db.execute("""
            SELECT * FROM unit13_virtual_openings
            WHERE environment=?
            AND virtual_id=?
            AND superseded=0
        """, (env, vid)).fetchall()

        for r in old:
            if (
                r['source'] != 'EXCHANGE_SNAPSHOT'
                and r['order_key'] not in fills
            ):
                return

        for oid, (qty, price) in fills.items():

            r = db.execute("""
                SELECT * FROM unit13_virtual_openings
                WHERE environment=?
                AND symbol=?
                AND order_key=?
            """, (env, symbol, oid)).fetchone()

            if r and (
                r['virtual_id'] != vid
                or D(r['confirmed_quantity']) > qty
            ):
                return

        for oid, (qty, price) in fills.items():

            db.execute("""
                INSERT OR REPLACE INTO
                unit13_virtual_openings
                VALUES (?,?,?,?,?,?,?,?,?,?,?,0)
            """, (
                env,
                symbol,
                oid,
                parent,
                side,
                'E0',
                vid,
                oid,
                unit_13_amount(qty),
                unit_13_amount(qty * price),
                'CONFIRMED_ORDER_FILL'
            ))

        db.execute("""
            UPDATE unit13_virtual_openings
            SET superseded=1
            WHERE environment=?
            AND virtual_id=?
            AND source='EXCHANGE_SNAPSHOT'
        """, (env, vid))

    print(
        'UNIT 13 HEDGE RECONCILIATION = RESTORED',
        'SYMBOL =', symbol,
        'SIDE =', side,
        'CONFIRMED OPENING =', opening,
        'VIRTUAL REMAINING =', remaining + other,
        'EXCHANGE QUANTITY =', actual,
        'UNATTRIBUTED =', actual - remaining - other,
        flush=True
    )


def unit_13_register_inherited(position, identity, history):

    result = _unit13_inherit_original(
        position, identity, history
    )

    try:
        unit_13_reconcile_hedge_openings(
            position, identity, history
        )

    except Exception as exc:
        print(
            'UNIT 13 HEDGE RECONCILIATION ERROR =',
            str(exc),
            flush=True
        )

    return result


# ============================================================
# END UNIT 13/14 RECONCILIATION CORRECTION
# ============================================================

# ============================================================
# UNIT 8/13/14 - INDEPENDENT TP1, TP2 AND TP3
# ============================================================

if '_tp_old_stage' not in globals():
    _tp_old_publish = scan_publish_tp_values
    _tp_old_restore = scan_previous_tp_values
    _tp_old_stage = unit_13_execute_stage
    _tp_old_profit = unit_14_post_tp_management


def scan_parse_tp_roi(raw):

    values = {}

    for item in str(raw).split(','):
        key, value = item.strip().split(':', 1)
        key = key.strip().upper()

        if key not in ('TP1', 'TP2', 'TP3') or key in values:
            raise ValueError('INVALID_TP_KEY')

        values[key] = scan_positive_decimal(value.strip(), key)

    if not {'TP1', 'TP2'} <= values.keys():
        raise ValueError('TP1_AND_TP2_REQUIRED')

    values.setdefault('TP3', values['TP2'])

    return values


def scan_previous_tp_values(config):

    values = _tp_old_restore(config)

    if values:
        saved = scan_configuration_read('TP_NET_ROI') or {}
        accepted = saved.get('accepted') or {}

        values['TP3'] = scan_decimal(
            accepted.get('TP3', values['TP2'])
        )

    return values


def scan_publish_tp_values(config, accepted):

    result = _tp_old_publish(config, accepted)

    if accepted:
        value = scan_decimal(
            accepted.get('TP3', accepted['TP2'])
        )

        config['strategy']['tp3_net_roi_floor_percent'] = float(value)

        print(
            'UNIT 8 ACCEPTED TP3 NET ROI =',
            value,
            flush=True
        )

    return result


def independent_tp_price(entry, leverage, side, step, floor, fee):

    D = unit_13_v4_D

    entry, leverage, step, floor, fee = map(
        D, (entry, leverage, step, floor, fee)
    )

    sign = D(1) if side == 'LONG' else D(-1)

    raw = entry * (
        1 + sign * (floor + 2 * fee * leverage) / leverage / 100
    )

    rounding = ROUND_UP if sign > 0 else ROUND_DOWN

    return (
        (raw / step).to_integral_value(rounding=rounding) * step
    )


def unit_13_v4_targets(
    entry, leverage, side, price_step,
    tp1_floor, tp2_floor, taker_fee
):

    return tuple(
        independent_tp_price(
            entry, leverage, side, price_step, f, taker_fee
        )
        for f in (tp1_floor, tp2_floor)
    )


def scan_validate_tp_targets(requested, minimums):

    targets = {}

    for side, lev in (
        ('LONG', minimums['long_leverage']),
        ('SHORT', minimums['short_leverage'])
    ):

        targets[side] = {}

        for stage in ('TP1', 'TP2', 'TP3'):

            floor = scan_decimal(
                requested.get(stage, requested['TP2'])
            )

            if floor < minimums['minimum_tp1']:
                raise ValueError(
                    stage + '_BELOW_EXECUTABLE_MINIMUM'
                )

            price = independent_tp_price(
                minimums['price'],
                lev,
                side,
                minimums['price_step'],
                floor,
                minimums['fee']
            )

            if not (
                price > minimums['price']
                if side == 'LONG'
                else 0 < price < minimums['price']
            ):
                raise ValueError(
                    stage + '_INVALID_TARGET_PRICE'
                )

            targets[side][stage] = str(price)

    return targets


# ============================================================
# INDEPENDENT PERSISTENT NET ROI TRAILING
# ============================================================

def independent_tp_trail(
    symbol, side, cycle, stage,
    entry, mark, lev, fee, floor, distance
):

    D = unit_13_v4_D

    entry, mark, lev, fee, floor, distance = map(
        D, (entry, mark, lev, fee, floor, distance)
    )

    sign = D(1) if side == 'LONG' else D(-1)

    roi = (
        sign * (mark - entry) / entry * lev * 100
        - 2 * fee * lev
    )

    key = (
        'INDEPENDENT_NET_ROI_'
        + symbol + '_' + side + '_' + stage
    )

    basis = [
        str(x.normalize())
        for x in (entry, lev, fee, floor)
    ]

    old = unit_14_profit_state_get(
        cycle, key, {}, action='TP3-C'
    )

    state = dict(old) if old.get('basis') == basis else {}

    if distance <= 0:
        raise ValueError('DYNAMIC_ATR_NOT_AVAILABLE')

    armed = bool(state.get('armed')) or roi >= floor
    triggered = bool(state.get('triggered'))

    state.update(
        basis=basis,
        armed=armed,
        triggered=triggered,
        activation_floor=str(floor),
        current_net_roi=str(roi),
        trail_distance_roi=str(distance),
        atr_source='DYNAMIC_ATR'
    )

    if armed:

        best = max(
            D(state.get('best_roi', roi)),
            roi
        )

        stop = max(
            floor,
            best - distance,
            D(state.get('stop_roi', floor))
        )

        state.update(
            best_roi=str(best),
            stop_roi=str(stop)
        )

        if not triggered and roi < stop and roi < best:

            state.update(
                triggered=True,
                trigger_roi=str(roi)
            )

    unit_14_profit_state_set(
        cycle, key, state, action='TP3-C'
    )

    print(
        'UNIT', 13 if stage == 'TP2' else 14,
        symbol, side, cycle,
        stage, 'NET ROI TRAILING =',
        state,
        flush=True
    )

    return state


# ============================================================
# UNIT 13 - TP2 INDEPENDENT OF TP1
# ============================================================

def unit_13_execute_stage(details, stage, mark, reconciliation):

    D = unit_13_v4_D

    d = details

    symbol = d['symbol']
    side = d['side']
    cycle = d['cycle_id']

    unit_14_set_context(unit_13_config())

    for action in ('BE-C', 'TP3-C'):

        pending14 = unit_14_stage_reconcile_order(
            cycle, action
        )

        if (
            pending14.get('pending')
            or unit_14_profit_activated(cycle, action)
        ):

            return dict(
                stage=stage,
                status='PROFIT_CLOSE_IN_PROGRESS',
                attempted=False,
                exchange_write=False,
                execution=None
            )

    # Preserve existing TP1 trailing mechanism.

    if stage != 'TP2':

        return _tp_old_stage(
            details, stage, mark, reconciliation
        )

    planned = D(d['q2'])

    confirmed = D(
        reconciliation['filled'][stage]
    )

    pending = D(
        reconciliation['unresolved_quantity'][stage]
    )

    outcome = dict(
        stage=stage,
        symbol=symbol,
        position_side=side,
        cycle_id=cycle,
        planned_quantity=str(planned),
        confirmed_quantity=str(confirmed),
        unresolved_quantity=str(pending),
        attempted=False,
        exchange_write=False,
        execution=None,
        completed=confirmed >= planned,
        status='MONITORING'
    )

    if planned <= 0 or confirmed >= planned:

        outcome['status'] = (
            'STAGE_COMPLETED'
            if planned > 0
            else 'STAGE_NOT_ALLOCATED'
        )

        return outcome

    atr = D(unit_14_current_atr())

    distance = (
        atr / D(d['entry'])
        * D(d['leverage']) * 100
    )

    trail = independent_tp_trail(
        symbol,
        side,
        cycle,
        stage,
        d['entry'],
        mark,
        d['leverage'],
        d['fee'],
        d['tp2_floor'],
        distance
    )

    outcome['net_roi_trailing'] = trail

    if not (
        trail['triggered']
        or confirmed > 0
        or pending > 0
    ):
        return outcome

    activated = unit_13_activate_stage(
        symbol, side, cycle, stage, True
    )

    shared = d.get('scan_capacity')

    capacity = (
        shared['remaining']
        if shared is not None
        else unit_13_active_size(side, cycle)
    )

    lot_capacity = d.get(
        'lot_capacity', capacity
    )

    qty = unit_13_stage_executable_quantity(
        planned,
        confirmed,
        pending,
        min(capacity, lot_capacity),
        d['step']
    )

    outcome.update(
        execution_activated=activated,
        executable_quantity=str(qty)
    )

    if (
        qty <= 0
        or qty < d['minimum']
        or reconciliation.get('history_error')
    ):
        return outcome

    execution = unit_13_execute_tp(
        symbol, side, cycle, stage, qty
    )

    filled = D(execution['filled_quantity'])

    used = (
        filled
        if unit_13_terminal_status(execution['status'])
        else max(filled, qty)
    )

    if shared is not None:

        shared['remaining'] = max(
            D(0), shared['remaining'] - used
        )

    d['lot_capacity'] = max(
        D(0), lot_capacity - used
    )

    execution.update(net_roi_trailing=trail)

    outcome.update(
        confirmed_quantity=str(confirmed + filled),
        completed=confirmed + filled >= planned,
        attempted=True,
        exchange_write=execution['exchange_write'],
        status=execution['status'],
        execution=execution
    )

    return outcome


# ============================================================
# UNIT 14 - TP3 INDEPENDENT OF TP1 AND TP2
# ============================================================

def unit_14_post_tp_management(config, cycle_id, position, tp, mark):

    D = unit_13_v4_D

    symbol = position['symbol']
    side = position['side']

    strategy = config['strategy']

    precision = unit_14_contract_details(config)

    safe_tp = dict(tp, tp3_armed=False)

    rec = unit_13_reconcile_cycle(
        symbol, side, cycle_id, []
    )

    if (
        any(rec['unresolved_quantity'].values())
        or rec.get('history_error')
    ):

        return dict(
            cycle_id=cycle_id,
            status='TP_CLOSE_RECONCILING',
            tp3_armed=False,
            execution_events=[],
            exchange_write=False
        )

    if not tp.get('close_addressable', True):

        return dict(
            cycle_id=cycle_id,
            status='POSITION_CLOSE_UNAVAILABLE',
            tp3_armed=False,
            execution_events=[],
            exchange_write=False
        )

    if unit_14_profit_activated(cycle_id, 'BE-C'):

        return _tp_old_profit(
            config, cycle_id, position, safe_tp, mark
        )

    planned = D(
        tp.get('tp3_planned_quantity', 0)
    )

    prior = unit_14_stage_reconcile_order(
        cycle_id, 'TP3-C'
    )

    if prior.get('pending'):

        prior = unit_14_refresh_action(
            cycle_id, 'TP3-C', symbol
        )

    filled = D(prior['confirmed_filled'])

    remaining = min(
        D(
            position.get(
                '_unit14_virtual_remaining',
                position['size']
            )
        ),
        max(D(0), planned - filled)
    )

    remaining = unit_14_v3_floor(
        remaining, precision['step']
    )

    if remaining < precision['minimum'] or remaining <= 0:

        if prior.get('pending'):

            return dict(
                cycle_id=cycle_id,
                status='TP3_CLOSE_RECONCILING',
                tp3_armed=False,
                execution_events=[],
                exchange_write=False
            )

        unit_14_profit_state_set(
            cycle_id,
            'CLOSE_ACTIVATED',
            False,
            action='TP3-C'
        )

        return _tp_old_profit(
            config, cycle_id, position, safe_tp, mark
        )

    entry = D(
        tp.get('position_entry_price')
        or unit_13_position_entry(position)
    )

    lev = D(position['leverage'])

    fee = D(
        strategy.get(
            'estimated_taker_fee_percent',
            strategy.get(
                'futures_taker_fee_percent', '0.08'
            )
        )
    )

    floor = D(
        strategy.get(
            'tp3_net_roi_floor_percent',
            strategy.get(
                'tp2_net_roi_floor_percent', 40
            )
        )
    )

    atr = D(unit_14_current_atr())

    pct = min(
        D(tp.get('tp3_trailing_max_percent', '0.40')),
        max(
            D(tp.get('tp3_trailing_min_percent', '0.10')),
            D(tp.get('tp3_trailing_reference_percent', '0.20')),
            atr / D(mark) * 100
        )
    )

    trail = independent_tp_trail(
        symbol,
        side,
        cycle_id,
        'TP3',
        entry,
        mark,
        lev,
        fee,
        floor,
        pct * D(mark) / entry * lev
    )

    print(
        'UNIT 14 TP3 INDEPENDENT QUANTITY =',
        remaining,
        flush=True
    )

    if (
        trail['triggered']
        or prior.get('pending')
        or unit_14_profit_activated(cycle_id, 'TP3-C')
    ):

        if not prior.get('pending'):

            unit_14_update_stage_target(
                cycle_id,
                'TP3-C',
                filled + remaining
            )

        unit_14_profit_activate(
            cycle_id, 'TP3-C'
        )

        capped = dict(
            position,
            _unit14_virtual_remaining=unit_14_amount(remaining)
        )

        result = _tp_old_profit(
            config, cycle_id, capped, safe_tp, mark
        )

    else:

        result = _tp_old_profit(
            config, cycle_id, position, safe_tp, mark
        )

    result.update(
        tp3_armed=trail['armed'],
        tp3_net_roi_trailing=trail,
        tp3_independent_quantity=unit_14_amount(remaining)
    )

    return result


# ============================================================
# END FULLY INDEPENDENT TP1, TP2 AND TP3 CORRECTION
# ============================================================
scan_forever()


# ============================================================
# END COMPLETE MAIN.PY
# ============================================================
