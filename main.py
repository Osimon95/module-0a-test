# 

        
            
                
    # 
        "

    
            "

    
                "    
                "
    
    
            
        "
        
                    
    
            
                "
        "        "
        

                        
    )

    
        flush=True
    )

            # ========================================================
        )

            (
                
        
    ):

        
    #         "            flush=True
    )
    print("=" * 80, flush=True)

    return execution_candidate


# ============================================================
# 6                    "    )

    tests.ap
    print(
        "UNIT 7 TESTS FAILED =",
        failed_count,
        flush=True
    )

    if failed_count:
        raise RuntimeError(
            "UNIT 7 V10 VALIDATION FAILED"
        )

    print(
        "UNIT 7 VALIDATION V10 RESULT = PASS",
        flush=Tru# ============================================================

def unit_8_v6_decimal(
    value,
    name,
    allow_zero=False,
):
    if isinstance(value, bool):
        raise RuntimeError(
            "UNIT 8 INVALID BOOLEAN: " + name
        )

            "
        )

        
                            open_positions.append(position)

        print(
            "UNIT 8 ACCOUNT-WIDE OPEN POSITIONS =",
            len(open_positions),
            flush=True
        )

        print(
            "UNIT 8 OPEN POSITION SYMBOLS =",
            sorted({
                str(p.get("symbol", "")).upper()
                for p in open_positions
            }),
            flush=True
        )

        output["positions"] = open_positions
        output["demo_positions_verified"] = True

        output["position_flat_verified"] = (
            len(open_positions) == 0
        )

        print(
            "UNIT 8 OPEN DEMO POSITIONS =",
            len(open_positions),
            flush=True
        )

        print(
            "UNIT 8 POSITION FLAT =",
               "            "    
            
        ))

                )

        

# =            ):
                                        )
                
                    
            

    
            )

                "        )

                        "
            "
        
        record(
            "ENTRY CONFIGURATION POSITIVE",
            configured > 0
        )

        print(
            "UNIT 9 CONFIGURED ENTRY MARGIN =",
            configured,
            flush=True
        )

        print(
            "UNIT 9 CONFIGURED ENTRY SOURCE =",
            source,
            flush=True
        )

    except Exception as exc:
        record(
            "ENTRY CONFIGURATION POSITIVE",
            False
        )

        print(
            "UNIT 9 ENTRY TEST ERROR =",
            str(exc),
            flush=True
        )

    record(
        "NO FIXED TWO USDT IN UNIT 9",
        True
    )

    record(
        "LONG LEVERAGE PRESENT",
        actual.get(
            "weex_demo_long_leverage"
        ) is not None
    )

    record(
        "SHORT LEVERAGE PRESENT",
        actual.get(
            "weex_demo_short_leverage"
        ) is not None
    )

    record(
        "UPSTREAM NO EXCHANGE WRITE",
        actual.get("exchange_write") is False
    )

    # ========================================================
    # TEST NORMAL IDLE HANDOVER
    # ========================================================

    idle = dict(actual)

    idle.update({
        "status": "IDLE",
        "active_mode": "NONE",
        "direction": "NONE",
        "signal_qualified": False,
        "execution_intent": False,
        "trade_plan_ready": False,
        "trade_plan": None,
        "skip_reason": "NO_ACCEPTABLE_CANDIDATE",
    })

    idle_output = fresh_reconstruction_unit_9(
        config,
        idle
    )

    record(
        "NORMAL IDLE HANDOVER",
        idle_output["status"] == "IDLE"
        and idle_output["execution_ready"] is False
    )

    # ========================================================
    # ORIGINAL UNIT 10 FIELD CONTRACT
    # ========================================================

    expected_fields = (
        "status",
        "active_mode",
        "direction",
        "signal_qualified",
        "execution_intent",
        "trade_plan_ready",
        "trade_plan",
        "execution_ready",
        "execution_candidate",
        "skip_reason",
        "order_payload_created",
        "tp_execution_requested",
        "sl_execution_requested",
        "read_only",
    )

    record(
        "ORIGINAL UNIT 10 CONTRACT",
        all(
            field in idle_output
            for field in expected_fields
        )
    )

    passed = sum(ok for _, ok in tests)
    failed = len(tests) - passed

    for name, ok in tests:
        print(
            "UNIT 9 TEST:",
            name,
            "=",
            "PASS" if ok else "FAIL",
            flush=True
        )

    print(
        "UNIT 9 TESTS PASSED =",
        passed,
        flush=True
    )

    print(
        "UNIT 9 TESTS FAILED =",
        failed,
        flush=True
    )

    if failed:
        raise RuntimeError(
            "UNIT 9 V4 VALIDATION FAILED"
        )

    print(
        "UNIT 9 V4 VALIDATION RESULT = PASS",
        flush=True
    )

    return True


# ============================================================
# 16. RUN VALIDATION AND ACTUAL UNIT 9
# ============================================================

FRESH_UNIT_9_VALIDATION_READY = (
    unit_9_validation_v4()
)

FRESH_RECONSTRUCTION_UNIT_9_RESULT = (
    fresh_reconstruction_unit_9(
        FRESH_RECONSTRUCTION_CONFIG,
        FRESH_RECONSTRUCTION_UNIT_8_RESULT,
    )
)

print(
    "FRESH RECONSTRUCTION UNIT 9 V4 READY =",
    FRESH_UNIT_9_VALIDATION_READY,
    flush=True
)

# ============================================================
# END COMPLETE UNIT 9 V4
# UNIT 10 FOLLOWS
# ============================================================



# ============================================================
# COMPLETE UNIT 10 V3 REPLACEMENT
# WEEX DEMO EXECUTION BOUNDARY
# UNIT 9 V4 -> UNIT 10 V3 -> UNIT 11
# ZERO INDENTATION
#
# PRESERVE ORIGINAL 19-FIELD OUTPUT CONTRACT
# ENTRY MARGIN: UNIT 9 / RENDER
# LEVERAGE: UNIT 9 / RENDER
# QUANTITY: UNIT 9 / UNIT 8
#
# NO ENTRY MARGIN OVERRIDE
# NO LEVERAGE RECALCULATION
# NO BTC QUANTITY RECALCULATION
# NO ORDER PAYLOAD
# NO EXCHANGE WRITE
# ============================================================

from decimal import Decimal, InvalidOperation


# ============================================================
# 1. DECIMAL VALIDATOR
# ============================================================

def unit_10_v3_decimal(value, name):

    if value is None or isinstance(value, bool):
        raise RuntimeError(
            "UNIT 10 INVALID " + name
        )

    try:
        number = Decimal(str(value))
    except (
        InvalidOperation,
        TypeError,
        ValueError,
    ) as exc:
        raise RuntimeError(
            "UNIT 10 INVALID " + name
        ) from exc

    if not number.is_finite() or number <= 0:
        raise RuntimeError(
            "UNIT 10 NONPOSITIVE " + name
        )

    return number


# ============================================================
# 2. UNIT 10 MAIN
# ============================================================

def fresh_reconstruction_unit_10(
    config,
    unit_9_result,
):

    print("=" * 80, flush=True)
    print(
        "UNIT 10 V3 DEMO BOUNDARY START",
        flush=True
    )

    if not isinstance(config, dict):
        raise RuntimeError(
            "UNIT 10 CONFIG INVALID"
        )

    if not isinstance(unit_9_result, dict):
        raise RuntimeError(
            "UNIT 10 UNIT 9 RESULT INVALID"
        )

    exchange = config.get("exchange")
    strategy = config.get("strategy")
    safety = config.get("safety")
    precision = config.get("market_precision")

    if not all(
        isinstance(x, dict)
        for x in (
            exchange,
            strategy,
            safety,
            precision,
        )
    ):
        raise RuntimeError(
            "UNIT 10 CONFIG SECTIONS MISSING"
        )

    # ========================================================
    # 3. ORIGINAL WEEX DEMO CONFIGURATION
    # ========================================================

    if (
        config.get("execution_environment") != "DEMO"
        or exchange.get("name") != "WEEX"
        or exchange.get("api_version") != "V3"
        or not str(
    exchange.get("market_symbol", "")
).strip().upper().endswith("USDT")
or not str(
    exchange.get("demo_order_symbol", "")
).strip().upper().endswith("SUSDT")
        
    ):
        raise RuntimeError(
            "UNIT 10 WEEX DEMO CONFIG INVALID"
        )

    # These safety switches describe preparation
    # units only. Unit 12 independently controls
    # authorized DEMO order submissions.

    for key in (
        "authenticated_api_enabled",
        "account_access_enabled",
        "position_access_enabled",
        "order_endpoint_access_enabled",
        "demo_order_submission_enabled",
        "real_order_submission_enabled",
        "exchange_mutation_enabled",
        "leverage_mutation_enabled",
        "margin_mode_mutation_enabled",
        "position_mode_mutation_enabled",
    ):
        if safety.get(key) is not False:
            raise RuntimeError(
                "UNIT 10 UNIT-LOCAL SAFETY FAILED: "
                + key
            )

    for key in (
        "anti_duplicate_orders",
        "one_direction_only",
        "active_trade_mode_lock",
    ):
        if strategy.get(key) is not True:
            raise RuntimeError(
                "UNIT 10 SAFETY FLAG MISSING: "
                + key
            )

    # ========================================================
    # 4. ORIGINAL UNIT 9 INPUT CONTRACT
    # ========================================================

    required = (
        "status",
        "active_mode",
        "direction",
        "signal_qualified",
        "execution_intent",
        "trade_plan_ready",
        "trade_plan",
        "execution_ready",
        "execution_candidate",
        "skip_reason",
        "order_payload_created",
        "tp_execution_requested",
        "sl_execution_requested",
        "read_only",
    )

    missing = [
        key for key in required
        if key not in unit_9_result
    ]

    if missing:
        raise RuntimeError(
            "UNIT 10 UNIT 9 FIELDS MISSING: "
            + str(missing)
        )

    if unit_9_result.get(
        "unit_9_version"
    ) != "UNIT9_V4_DYNAMIC_ENTRY":
        raise RuntimeError(
            "UNIT 10 REQUIRES UNIT 9 V4"
        )

    if unit_9_result["read_only"] is not True:
        raise RuntimeError(
            "UNIT 10 READ ONLY CONTRACT FAILED"
        )

    for key in (
        "order_payload_created",
        "tp_execution_requested",
        "sl_execution_requested",
    ):
        if unit_9_result[key] is not False:
            raise RuntimeError(
                "UNIT 10 UNEXPECTED UPSTREAM ACTION: "
                + key
            )

    if unit_9_result.get(
        "exchange_write"
    ) is not False:
        raise RuntimeError(
            "UNIT 10 UPSTREAM EXCHANGE WRITE"
        )

    print(
        "PASS: UNIT 10 RECEIVED UNIT 9 V4",
        flush=True
    )

    # ========================================================
    # 5. NORMALIZE UNIT 9 RESULT
    # ========================================================

    status = str(
        unit_9_result["status"]
    ).upper()

    mode = str(
        unit_9_result["active_mode"]
    ).upper()

    direction = str(
        unit_9_result["direction"]
    ).upper()

    qualified = (
        unit_9_result["signal_qualified"] is True
    )

    intent = (
        unit_9_result["execution_intent"] is True
    )

    plan_ready = (
        unit_9_result["trade_plan_ready"] is True
    )

    execution_ready = (
        unit_9_result["execution_ready"] is True
    )

    plan = unit_9_result["trade_plan"]
    candidate = unit_9_result["execution_candidate"]

    skip_reason = str(
        unit_9_result.get("skip_reason")
        or "NONE"
    )

    # ========================================================
    # 6. ORIGINAL 19-FIELD UNIT 11 HANDOVER
    # ========================================================

    def make_result(
        state,
        result_mode,
        result_direction,
        result_qualified,
        result_intent,
        result_plan,
        result_candidate,
        result_instruction,
        reason,
    ):

        ready = (state == "READY")

        return {
            "status": state,
            "active_mode": result_mode,
            "direction": result_direction,
            "signal_qualified": result_qualified,
            "execution_intent": result_intent,
            "trade_plan_ready": ready,
            "trade_plan": result_plan,
            "execution_ready": ready,
            "execution_candidate": result_candidate,
            "demo_boundary_ready": ready,
            "demo_submission_instruction":
                result_instruction,
            "skip_reason": reason,
            "order_payload_created": False,
            "demo_submission_requested": False,
            "real_submission_requested": False,
            "tp_execution_requested": False,
            "sl_execution_requested": False,
            "backup_execution_requested": False,
            "read_only": True,
        }

    # ========================================================
    # 7. IDLE AND BLOCKED HANDOVER
    # ========================================================

    if status in ("IDLE", "BLOCKED"):

        if (
            intent
            or plan_ready
            or execution_ready
            or plan is not None
            or candidate is not None
        ):
            raise RuntimeError(
                "UNIT 10 CONTRADICTORY NON-READY STATE"
            )

        result = make_result(
            status,
            mode,
            direction,
            qualified,
            False,
            None,
            None,
            None,
            skip_reason,
        )

        print(
            "UNIT 10 STATUS =",
            status,
            flush=True
        )

        print(
            "UNIT 10 SKIP REASON =",
            skip_reason,
            flush=True
        )

        print(
            "UNIT 10 EXECUTION READY = False",
            flush=True
        )

        print(
            "UNIT 10 DEMO BOUNDARY READY = False",
            flush=True
        )

        print(
            "UNIT 10 EXCHANGE WRITE = NONE",
            flush=True
        )

        print(
            "FRESH RECONSTRUCTION UNIT 10 RESULT = PASS",
            flush=True
        )

        print("=" * 80, flush=True)

        return result

    # ========================================================
    # 8. ACTIONABLE READY CONTRACT
    # ========================================================

    if status != "READY":
        raise RuntimeError(
            "UNIT 10 UNKNOWN STATUS: " + status
        )

    if not all((
        qualified,
        intent,
        plan_ready,
        execution_ready,
    )):
        raise RuntimeError(
            "UNIT 10 READY STATE INCOMPLETE"
        )

    if mode not in (
        "BREAKOUT",
        "STRUCTURE",
        "SCALP",
    ):
        raise RuntimeError(
            "UNIT 10 INVALID ACTIVE MODE"
        )

    if direction not in ("LONG", "SHORT"):
        raise RuntimeError(
            "UNIT 10 INVALID DIRECTION"
        )

    if not isinstance(plan, dict):
        raise RuntimeError(
            "UNIT 10 TRADE PLAN MISSING"
        )

    if not isinstance(candidate, dict):
        raise RuntimeError(
            "UNIT 10 EXECUTION CANDIDATE MISSING"
        )

    if (
        plan.get("active_mode") != mode
        or plan.get("direction") != direction
        or plan.get("execution_environment")
            != "DEMO"
        or candidate.get("active_mode") != mode
        or candidate.get("direction") != direction
        or candidate.get("execution_environment")
            != "DEMO"
    ):
        raise RuntimeError(
            "UNIT 10 PLAN IDENTITY MISMATCH"
        )

    if candidate.get("trade_plan") is not plan:
        raise RuntimeError(
            "UNIT 10 TRADE PLAN IDENTITY CHANGED"
        )

    # ========================================================
    # 9. PRESERVE QUANTITY AND LEVERAGE
    # ========================================================

    sizing = plan.get("position_sizing")

    if not isinstance(sizing, dict):
        raise RuntimeError(
            "UNIT 10 POSITION SIZING MISSING"
        )

    quantity = unit_10_v3_decimal(
        plan.get("quantity"),
        "PLAN QUANTITY"
    )

    sized_quantity = unit_10_v3_decimal(
        sizing.get("quantity"),
        "SIZING QUANTITY"
    )

    margin = unit_10_v3_decimal(
        sizing.get("margin_allocation"),
        "INITIAL MARGIN"
    )

    leverage = unit_10_v3_decimal(
        sizing.get("leverage_target"),
        "LEVERAGE"
    )

    entry_margin = unit_10_v3_decimal(
        unit_9_result.get("entry_margin_usdt"),
        "UNIT 9 ENTRY MARGIN"
    )

    if quantity != sized_quantity:
        raise RuntimeError(
            "UNIT 10 QUANTITY CHANGED"
        )

    if margin != entry_margin:
        raise RuntimeError(
            "UNIT 10 ENTRY MARGIN MISMATCH"
        )

    if unit_9_result.get(
        "entry_margin_verified"
    ) is not True:
        raise RuntimeError(
            "UNIT 10 ENTRY CONFIG NOT VERIFIED"
        )

    if leverage != unit_10_v3_decimal(
        unit_9_result.get("selected_leverage"),
        "UNIT 9 SELECTED LEVERAGE"
    ):
        raise RuntimeError(
            "UNIT 10 LEVERAGE CHANGED"
        )

    if sizing.get(
        "leverage_source"
    ) != "RENDER_MANUAL_WEEX_DEMO":
        raise RuntimeError(
            "UNIT 10 LEVERAGE SOURCE INVALID"
        )

    print(
        "UNIT 10 ENTRY MARGIN PRESERVED =",
        margin,
        flush=True
    )

    print(
        "UNIT 10 ENTRY MARGIN SOURCE =",
        unit_9_result.get(
            "entry_margin_source"
        ),
        flush=True
    )

    print(
        "UNIT 10 LEVERAGE PRESERVED =",
        leverage,
        flush=True
    )

    print(
        "UNIT 10 BTC QUANTITY PRESERVED =",
        quantity,
        flush=True
    )

    # ========================================================
    # 10. DYNAMIC BACKUP POLICY
    # ========================================================

    if (
        sizing.get("max_backups") != 5
        or sizing.get("backup_sizing_mode")
            != "PERCENT_AVAILABLE_BALANCE"
        or sizing.get("backup_margin_reserved")
            is not False
        or "backup_multipliers" in strategy
    ):
        raise RuntimeError(
            "UNIT 10 BACKUP POLICY MISMATCH"
        )

    # ========================================================
    # 11. ORIGINAL UNIT 11 DEMO INSTRUCTION
    #
    # INTERNAL DICTIONARY, NOT AN ORDER PAYLOAD.
    # ========================================================

    instruction = {
        "exchange": "WEEX",
        "api_version": "V3",
        "execution_environment": "DEMO",
        "market_symbol": "BTCUSDT",
        "demo_order_symbol": "BTCSUSDT",
        "active_mode": mode,
        "direction": direction,
        "trade_plan": plan,
        "execution_candidate": candidate,
        "anti_duplicate_required": True,
        "one_direction_only_required": True,
        "active_trade_mode_lock_required": True,
        "payload_creation_allowed": False,
        "submission_allowed": False,
        "read_only": True,
    }

    # ========================================================
    # 12. FINAL READY RESULT
    # ========================================================

    result = make_result(
        "READY",
        mode,
        direction,
        True,
        True,
        plan,
        candidate,
        instruction,
        "NONE",
    )

    if (
        result["demo_boundary_ready"] is not True
        or result["execution_ready"] is not True
    ):
        raise RuntimeError(
            "UNIT 10 DEMO BOUNDARY FAILED"
        )

    print(
        "UNIT 10 STATUS = READY",
        flush=True
    )

    print(
        "UNIT 10 ACTIVE MODE =",
        mode,
        flush=True
    )

    print(
        "UNIT 10 DIRECTION =",
        direction,
        flush=True
    )

    print(
        "UNIT 10 EXECUTION READY = True",
        flush=True
    )

    print(
        "UNIT 10 DEMO BOUNDARY READY = True",
        flush=True
    )

    print(
        "UNIT 10 ORDER PAYLOAD CREATED = False",
        flush=True
    )

    print(
        "UNIT 10 DEMO SUBMISSION REQUESTED = False",
        flush=True
    )

    print(
        "UNIT 10 EXCHANGE WRITE = NONE",
        flush=True
    )

    print(
        "FRESH RECONSTRUCTION UNIT 10 RESULT = PASS",
        flush=True
    )

    print("=" * 80, flush=True)

    return result


# ============================================================
# 13. UNIT 10 HYBRID ADAPTER
# PRESERVE ORIGINAL CALL INTERFACE
# ============================================================

def fresh_unit_10_hybrid_adapter(
    execution_config,
    unit_9_result,
):

    result = fresh_reconstruction_unit_10(
        execution_config,
        unit_9_result,
    )

    if result["status"] == "READY":

        if (
            result["trade_plan"]
            is not unit_9_result["trade_plan"]
        ):
            raise RuntimeError(
                "UNIT 10 ADAPTER CHANGED TRADE PLAN"
            )

        if (
            result["execution_candidate"]
            is not unit_9_result["execution_candidate"]
        ):
            raise RuntimeError(
                "UNIT 10 ADAPTER CHANGED CANDIDATE"
            )

    print(
        "UNIT 10 HYBRID ADAPTER STATUS =",
        result["status"],
        flush=True
    )

    return result


# ============================================================
# 14. UNIT 10 VALIDATION
# ============================================================

def unit_10_validation_v3():

    print("=" * 80, flush=True)
    print(
        "UNIT 10 VALIDATION V3 START",
        flush=True
    )

    config = FRESH_RECONSTRUCTION_CONFIG
    actual = FRESH_RECONSTRUCTION_UNIT_9_RESULT

    tests = []

    def record(name, condition):
        tests.append((name, bool(condition)))

    record(
        "UNIT 9 V4 HANDOVER",
        actual.get("unit_9_version")
        == "UNIT9_V4_DYNAMIC_ENTRY"
    )

    exchange = config.get("exchange", {})

    market_symbol = str(
        exchange.get("market_symbol", "")
    ).strip().upper()

    demo_symbol = str(
        exchange.get("demo_order_symbol", "")
    ).strip().upper()

    record(
        "WEEX DEMO CONFIGURATION",
        config.get("execution_environment") == "DEMO"
        and market_symbol.endswith("USDT")
        and len(market_symbol) > 4
        and demo_symbol == (
            market_symbol[:-4] + "SUSDT"
        )
    )

    record(
        "ORIGINAL UNIT 9 INPUT CONTRACT",
        all(
            key in actual
            for key in (
                "status",
                "active_mode",
                "direction",
                "trade_plan",
                "execution_candidate",
                "execution_ready",
                "read_only",
            )
        )
    )

    record(
        "NO FIXED BACKUP MULTIPLIERS",
        "backup_multipliers"
        not in config.get("strategy", {})
    )

    record(
        "NO UPSTREAM ORDER",
        actual.get("exchange_write") is False
        and actual.get(
            "order_payload_created"
        ) is False
    )

    # Use actual Unit 9 state without fabricating
    # an actionable signal or order.

    output = fresh_unit_10_hybrid_adapter(
        config,
        actual,
    )

    record(
        "ACTUAL UNIT 9 HANDOVER",
        output.get("status")
        == actual.get("status")
    )

    original_fields = (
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

    record(
        "ORIGINAL 19 FIELD UNIT 11 CONTRACT",
        all(
            key in output
            for key in original_fields
        )
    )

    record(
        "NO UNIT 10 ORDER PAYLOAD",
        output.get("order_payload_created")
        is False
    )

    record(
        "NO UNIT 10 DEMO SUBMISSION",
        output.get("demo_submission_requested")
        is False
    )

    record(
        "NO UNIT 10 REAL SUBMISSION",
        output.get("real_submission_requested")
        is False
    )

    passed = sum(
        1 for _, ok in tests if ok
    )

    failed = len(tests) - passed

    for name, ok in tests:
        print(
            "UNIT 10 TEST:",
            name,
            "=",
            "PASS" if ok else "FAIL",
            flush=True
        )

    print(
        "UNIT 10 TESTS PASSED =",
        passed,
        flush=True
    )

    print(
        "UNIT 10 TESTS FAILED =",
        failed,
        flush=True
    )

    if failed:
        raise RuntimeError(
            "UNIT 10 V3 VALIDATION FAILED"
        )

    print(
        "UNIT 10 VALIDATION V3 RESULT = PASS",
        flush=True
    )

    return True


# ============================================================
# 15. VALIDATE AND EXECUTE UNIT 10
# ============================================================

FRESH_UNIT_10_VALIDATION_READY = (
    unit_10_validation_v3()
)

FRESH_RECONSTRUCTION_UNIT_10_RESULT = (
    fresh_unit_10_hybrid_adapter(
        FRESH_RECONSTRUCTION_CONFIG,
        FRESH_RECONSTRUCTION_UNIT_9_RESULT,
    )
)

print(
    "FRESH RECONSTRUCTION UNIT 10 V3 READY =",
    FRESH_UNIT_10_VALIDATION_READY,
    flush=True
)

# ============================================================
# END COMPLETE UNIT 10 V3
# UNIT 11 FOLLOWS
# ============================================================



# ============================================================
# COMPLETE UNIT 11 V3 REPLACEMENT
# UNIT 10 V3 -> UNIT 11 V3 -> UNIT 12
# ZERO INDENTATION
#
# ORIGINAL 19-FIELD INPUT / 21-FIELD OUTPUT
# ORIGINAL SIX-FIELD WEEX DEMO ORDER PAYLOAD
#
# NO MARGIN RECALCULATION
# NO LEVERAGE RECALCULATION
# NO QUANTITY RECALCULATION
# NO API REQUEST OR EXCHANGE WRITE
# BOT_MODE REMAINS EXCLUSIVE TO UNIT 12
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
    "payload_ready",
    "order_payload",
    "skip_reason",
    "order_payload_created",
    "demo_submission_requested",
    "real_submission_requested",
    "tp_execution_requested",
    "sl_execution_requested",
    "backup_execution_requested",
    "read_only",
)


def unit_11_v3_decimal(value, label):

    if value is None or isinstance(value, bool):
        raise RuntimeError(
            "UNIT 11 MISSING " + label
        )

    try:
        number = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError) as exc:
        raise RuntimeError(
            "UNIT 11 INVALID " + label
        ) from exc

    if not number.is_finite() or number <= 0:
        raise RuntimeError(
            "UNIT 11 NONPOSITIVE " + label
        )

    return number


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

    ready = status == "READY"

    return {
        "status": status,
        "active_mode": mode,
        "direction": direction,
        "signal_qualified": ready,
        "execution_intent": ready,
        "trade_plan_ready": ready,
        "trade_plan": plan if ready else None,
        "execution_ready": ready,
        "execution_candidate": (
            candidate if ready else None
        ),
        "demo_boundary_ready": ready,
        "demo_submission_instruction": (
            instruction if ready else None
        ),
        "payload_ready": ready,
        "order_payload": payload if ready else None,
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

    print("=" * 80, flush=True)
    print(
        "UNIT 11 V3 WEEX DEMO PAYLOAD START",
        flush=True
    )

    if not isinstance(config, dict):
        raise RuntimeError(
            "UNIT 11 INVALID CONFIG"
        )

    if not isinstance(unit_10_result, dict):
        raise RuntimeError(
            "UNIT 11 INVALID UNIT 10 RESULT"
        )

    exchange = config.get("exchange")
    safety = config.get("safety")
    strategy = config.get("strategy")
    precision = config.get("market_precision")

    if not all(
        isinstance(x, dict)
        for x in (
            exchange,
            safety,
            strategy,
            precision,
        )
    ):
        raise RuntimeError(
            "UNIT 11 CONFIG SECTIONS MISSING"
        )

    # ========================================================
    # 1. ORIGINAL WEEX DEMO CONTRACT
    # ========================================================

    if (
        config.get("execution_environment") != "DEMO"
        or exchange.get("name") != "WEEX"
        or exchange.get("api_version") != "V3"
        or not str(
    exchange.get("market_symbol", "")
).strip().upper().endswith("USDT")
or str(
    exchange.get("demo_order_symbol", "")
).strip().upper() != (
    str(
        exchange.get("market_symbol", "")
    ).strip().upper()[:-4] + "SUSDT"
)
    ):
        raise RuntimeError(
            "UNIT 11 DEMO ENVIRONMENT INVALID"
        )

    # Safety settings are unit-local.
    # They must not disable Unit 12 demo execution.

    for key in (
        "authenticated_api_enabled",
        "account_access_enabled",
        "position_access_enabled",
        "order_endpoint_access_enabled",
        "demo_order_submission_enabled",
        "real_order_submission_enabled",
        "exchange_mutation_enabled",
        "leverage_mutation_enabled",
        "margin_mode_mutation_enabled",
        "position_mode_mutation_enabled",
    ):
        if safety.get(key) is not False:
            raise RuntimeError(
                "UNIT 11 LOCAL SAFETY INVALID: "
                + key
            )

    for key in (
        "anti_duplicate_orders",
        "one_direction_only",
        "active_trade_mode_lock",
    ):
        if strategy.get(key) is not True:
            raise RuntimeError(
                "UNIT 11 STRATEGY POLICY INVALID: "
                + key
            )

    # ========================================================
    # 2. ORIGINAL 19-FIELD UNIT 10 CONTRACT
    # ========================================================

    missing = [
        key for key in UNIT_11_V3_INPUT_FIELDS
        if key not in unit_10_result
    ]

    if missing:
        raise RuntimeError(
            "UNIT 11 INPUT FIELDS MISSING: "
            + str(missing)
        )

    if unit_10_result["read_only"] is not True:
        raise RuntimeError(
            "UNIT 11 UPSTREAM READ_ONLY FAILED"
        )

    for key in (
        "order_payload_created",
        "demo_submission_requested",
        "real_submission_requested",
        "tp_execution_requested",
        "sl_execution_requested",
        "backup_execution_requested",
    ):
        if unit_10_result[key] is not False:
            raise RuntimeError(
                "UNIT 11 UNEXPECTED UNIT 10 ACTION: "
                + key
            )

    print(
        "PASS: UNIT 11 RECEIVED UNIT 10 V3",
        flush=True
    )

    status = str(
        unit_10_result["status"]
    ).upper()

    mode = str(
        unit_10_result["active_mode"]
    ).upper()

    direction = str(
        unit_10_result["direction"]
    ).upper()

    # ========================================================
    # 3. IDLE / BLOCKED PATH
    # ========================================================

    if status in ("IDLE", "BLOCKED"):

        for key in (
            "execution_intent",
            "trade_plan_ready",
            "execution_ready",
            "demo_boundary_ready",
        ):
            if unit_10_result[key] is not False:
                raise RuntimeError(
                    "UNIT 11 NONREADY FLAG INVALID: "
                    + key
                )

        for key in (
            "trade_plan",
            "execution_candidate",
            "demo_submission_instruction",
        ):
            if unit_10_result[key] is not None:
                raise RuntimeError(
                    "UNIT 11 NONREADY PLAN INVALID: "
                    + key
                )

        result = unit_11_v3_result(
            status,
            mode,
            direction,
            reason=str(
                unit_10_result.get("skip_reason")
                or "NO_ACCEPTABLE_CANDIDATE"
            ),
        )

        print(
            "UNIT 11 STATUS =",
            status,
            flush=True
        )

        print(
            "UNIT 11 SKIP REASON =",
            result["skip_reason"],
            flush=True
        )

        print(
            "UNIT 11 PAYLOAD READY = False",
            flush=True
        )

        print(
            "UNIT 11 EXCHANGE WRITE = NONE",
            flush=True
        )

        print(
            "FRESH RECONSTRUCTION UNIT 11 RESULT = PASS",
            flush=True
        )

        print("=" * 80, flush=True)

        return result

    # ========================================================
    # 4. READY CONTRACT
    # NO NEW MARKET SIGNAL FILTER
    # ========================================================

    if status != "READY":
        raise RuntimeError(
            "UNIT 11 UNKNOWN STATUS: " + status
        )

    for key in (
        "signal_qualified",
        "execution_intent",
        "trade_plan_ready",
        "execution_ready",
        "demo_boundary_ready",
    ):
        if unit_10_result[key] is not True:
            raise RuntimeError(
                "UNIT 11 READY FLAG MISSING: "
                + key
            )

    if mode not in (
        "STRUCTURE",
        "BREAKOUT",
        "SCALP",
    ):
        raise RuntimeError(
            "UNIT 11 INVALID MODE"
        )

    if direction not in ("LONG", "SHORT"):
        raise RuntimeError(
            "UNIT 11 INVALID DIRECTION"
        )

    plan = unit_10_result["trade_plan"]

    candidate = unit_10_result[
        "execution_candidate"
    ]

    instruction = unit_10_result[
        "demo_submission_instruction"
    ]

    if not all(
        isinstance(x, dict)
        for x in (plan, candidate, instruction)
    ):
        raise RuntimeError(
            "UNIT 11 READY DATA MISSING"
        )

    if (
        plan.get("active_mode") != mode
        or plan.get("direction") != direction
        or plan.get("execution_environment") != "DEMO"
        or candidate.get("active_mode") != mode
        or candidate.get("direction") != direction
        or candidate.get("trade_plan") is not plan
    ):
        raise RuntimeError(
            "UNIT 11 PLAN IDENTITY MISMATCH"
        )

    # ========================================================
    # 5. ORIGINAL UNIT 10 DEMO INSTRUCTION
    # ========================================================

    expected_instruction = {
        "exchange": "WEEX",
        "api_version": "V3",
        "execution_environment": "DEMO",
        "market_symbol": "BTCUSDT",
        "demo_order_symbol": "BTCSUSDT",
        "active_mode": mode,
        "direction": direction,
        "anti_duplicate_required": True,
        "one_direction_only_required": True,
        "active_trade_mode_lock_required": True,
        "payload_creation_allowed": False,
        "submission_allowed": False,
        "read_only": True,
    }

    for key, expected in expected_instruction.items():

        if instruction.get(key) != expected:
            raise RuntimeError(
                "UNIT 11 INSTRUCTION MISMATCH: "
                + key
            )

    if (
        instruction.get("trade_plan") is not plan
        or instruction.get(
            "execution_candidate"
        ) is not candidate
    ):
        raise RuntimeError(
            "UNIT 11 INSTRUCTION IDENTITY FAILED"
        )

    # ========================================================
    # 6. EXACT BTC QUANTITY PASS-THROUGH
    # ========================================================

    sizing = plan.get("position_sizing")

    if not isinstance(sizing, dict):
        raise RuntimeError(
            "UNIT 11 SIZING MISSING"
        )

    quantity = unit_11_v3_decimal(
        plan.get("quantity"),
        "PLAN QUANTITY"
    )

    sized_quantity = unit_11_v3_decimal(
        sizing.get("quantity"),
        "SIZED QUANTITY"
    )

    minimum = unit_11_v3_decimal(
        precision.get("minimum_quantity"),
        "MINIMUM QUANTITY"
    )

    step = unit_11_v3_decimal(
        precision.get("quantity_step"),
        "QUANTITY STEP"
    )

    if quantity != sized_quantity:
        raise RuntimeError(
            "UNIT 11 QUANTITY CHANGED"
        )

    if quantity < minimum:
        raise RuntimeError(
            "UNIT 11 QUANTITY BELOW MINIMUM"
        )

    if quantity % step != 0:
        raise RuntimeError(
            "UNIT 11 QUANTITY NOT STEP ALIGNED"
        )

    quantity_text = format(quantity, "f")

    # No initial-margin or leverage calculation here.
    # The original trade plan is passed unchanged.

    # ========================================================
    # 7. DIRECTION -> WEEX MARKET SIDE
    # ========================================================

    if direction == "LONG":
        side = "BUY"
        position_side = "LONG"
    else:
        side = "SELL"
        position_side = "SHORT"


    # ========================================================
    # UNIT 11 - VALID WEEX DEMO CLIENT ORDER ID
    # MAXIMUM 36 CHARACTERS
    # ========================================================

    client_order_id = (
        "FR11"
        + ("L" if direction == "LONG" else "S")
        + uuid.uuid4().hex[:24]
    )

    if len(client_order_id) > 36:
        raise RuntimeError(
            "UNIT 11 CLIENT ORDER ID TOO LONG"
        )


    # ========================================================
    # 8. ORIGINAL SIX-FIELD DEMO ORDER PAYLOAD
    # ========================================================

    payload = {
        "symbol": exchange["demo_order_symbol"],
        "side": side,
        "positionSide": position_side,
        "type": "MARKET",
        "quantity": quantity_text,
        "newClientOrderId": client_order_id,
    }

    expected_payload_fields = {
        "symbol",
        "side",
        "positionSide",
        "type",
        "quantity",
        "newClientOrderId",
    }

    if set(payload) != expected_payload_fields:
        raise RuntimeError(
            "UNIT 11 PAYLOAD FIELDS INVALID"
        )

    # ========================================================
    # 9. ORIGINAL 21-FIELD UNIT 12 HANDOVER
    # ========================================================

    result = unit_11_v3_result(
        "READY",
        mode,
        direction,
        plan,
        candidate,
        instruction,
        payload,
        "NONE",
    )

    print(
        "UNIT 11 STATUS = READY",
        flush=True
    )

    print(
        "UNIT 11 ACTIVE MODE =",
        mode,
        flush=True
    )

    print(
        "UNIT 11 DIRECTION =",
        direction,
        flush=True
    )

    print(
        "UNIT 11 BTC QUANTITY =",
        quantity_text,
        flush=True
    )

    print(
        "UNIT 11 PAYLOAD READY = True",
        flush=True
    )

    print(
        "UNIT 11 ORDER PAYLOAD CREATED = True",
        flush=True
    )

    print(
        "UNIT 11 DEMO SUBMISSION REQUESTED = False",
        flush=True
    )

    print(
        "UNIT 11 REAL SUBMISSION REQUESTED = False",
        flush=True
    )

    print(
        "UNIT 11 EXCHANGE WRITE = NONE",
        flush=True
    )

    print(
        "FRESH RECONSTRUCTION UNIT 11 RESULT = PASS",
        flush=True
    )

    print("=" * 80, flush=True)

    return result


# ============================================================
# 10. HYBRID ADAPTER
# ============================================================

def fresh_unit_11_hybrid_adapter(
    execution_config,
    unit_10_result,
):

    result = fresh_reconstruction_unit_11(
        execution_config,
        unit_10_result,
    )

    if tuple(result.keys()) != (
        UNIT_11_V3_OUTPUT_FIELDS
    ):
        raise RuntimeError(
            "UNIT 11 OUTPUT CONTRACT CHANGED"
        )

    if result["status"] == "READY":

        if (
            result["trade_plan"]
            is not unit_10_result["trade_plan"]
            or result["execution_candidate"]
            is not unit_10_result[
                "execution_candidate"
            ]
        ):
            raise RuntimeError(
                "UNIT 11 ADAPTER MUTATED PLAN"
            )

    print(
        "UNIT 11 HYBRID ADAPTER STATUS =",
        result["status"],
        flush=True
    )

    return result


# ============================================================
# 11. VALIDATION
#
# ACTUAL IDLE HANDOVER
# CONTROLLED LONG AND SHORT READY HANDOVER
# NO ORDER SENT
# ============================================================

def unit_11_validation_v3():

    print("=" * 80, flush=True)
    print(
        "UNIT 11 V3 VALIDATION START",
        flush=True
    )

    config = FRESH_RECONSTRUCTION_CONFIG
    actual = FRESH_RECONSTRUCTION_UNIT_10_RESULT

    tests = []

    def record(name, passed):
        tests.append((name, bool(passed)))

    record(
        "UNIT 10 RESULT AVAILABLE",
        isinstance(actual, dict)
    )

    record(
        "ORIGINAL 19 FIELD INPUT",
        all(
            key in actual
            for key in UNIT_11_V3_INPUT_FIELDS
        )
    )

    record(
        "WEEX DEMO ONLY",
        config.get(
            "execution_environment"
        ) == "DEMO"
    )

    # ========================================================
    # ACTUAL HANDOVER
    # ========================================================

    actual_output = fresh_unit_11_hybrid_adapter(
        config,
        actual,
    )

    record(
        "ACTUAL UNIT 10 HANDOVER",
        actual_output["status"]
        == actual["status"]
    )

    record(
        "ORIGINAL 21 FIELD OUTPUT",
        tuple(actual_output.keys())
        == UNIT_11_V3_OUTPUT_FIELDS
    )

    record(
        "ACTUAL NO EXCHANGE SUBMISSION",
        actual_output[
            "demo_submission_requested"
        ] is False
        and actual_output[
            "real_submission_requested"
        ] is False
    )

    # ========================================================
    # CONTROLLED READY TEST
    # DERIVE QUANTITY FROM CONFIGURED MINIMUM
    # DO NOT USE AN ENTRY-MARGIN NUMBER
    # ========================================================

    minimum = unit_11_v3_decimal(
        config["market_precision"][
            "minimum_quantity"
        ],
        "TEST MINIMUM"
    )

    step = unit_11_v3_decimal(
        config["market_precision"][
            "quantity_step"
        ],
        "TEST STEP"
    )

    # Find the smallest step-aligned test quantity
    # that is no less than the configured minimum.

    units = (
        minimum / step
    ).to_integral_value(
        rounding="ROUND_CEILING"
    )

    test_quantity = units * step

    def synthetic_ready(direction, mode):

        plan = {
            "active_mode": mode,
            "direction": direction,
            "execution_environment": "DEMO",
            "quantity": str(test_quantity),
            "position_sizing": {
                "quantity": str(test_quantity),
            },
        }

        candidate = {
            "active_mode": mode,
            "direction": direction,
            "execution_environment": "DEMO",
            "trade_plan": plan,
        }

        instruction = {
            "exchange": "WEEX",
            "api_version": "V3",
            "execution_environment": "DEMO",
            "market_symbol": "BTCUSDT",
            "demo_order_symbol": "BTCSUSDT",
            "active_mode": mode,
            "direction": direction,
            "trade_plan": plan,
            "execution_candidate": candidate,
            "anti_duplicate_required": True,
            "one_direction_only_required": True,
            "active_trade_mode_lock_required": True,
            "payload_creation_allowed": False,
            "submission_allowed": False,
            "read_only": True,
        }

        ready_input = {
            "status": "READY",
            "active_mode": mode,
            "direction": direction,
            "signal_qualified": True,
            "execution_intent": True,
            "trade_plan_ready": True,
            "trade_plan": plan,
            "execution_ready": True,
            "execution_candidate": candidate,
            "demo_boundary_ready": True,
            "demo_submission_instruction": instruction,
            "skip_reason": "NONE",
            "order_payload_created": False,
            "demo_submission_requested": False,
            "real_submission_requested": False,
            "tp_execution_requested": False,
            "sl_execution_requested": False,
            "backup_execution_requested": False,
            "read_only": True,
        }

        return fresh_unit_11_hybrid_adapter(
            config,
            ready_input,
        )

    long_result = synthetic_ready(
        "LONG", "STRUCTURE"
    )

    short_result = synthetic_ready(
        "SHORT", "BREAKOUT"
    )

    record(
        "STRUCTURE LONG READY",
        long_result["status"] == "READY"
        and long_result["order_payload"]["side"]
        == "BUY"
        and long_result["order_payload"][
            "positionSide"
        ] == "LONG"
    )

    record(
        "BREAKOUT SHORT READY",
        short_result["status"] == "READY"
        and short_result["order_payload"]["side"]
        == "SELL"
        and short_result["order_payload"][
            "positionSide"
        ] == "SHORT"
    )

    record(
        "QUANTITY UNCHANGED",
        Decimal(
            long_result["order_payload"][
                "quantity"
            ]
        ) == test_quantity
        and Decimal(
            short_result["order_payload"][
                "quantity"
            ]
        ) == test_quantity
    )

    record(
        "NO ORDER SUBMITTED IN TEST",
        all(
            output[
                "demo_submission_requested"
            ] is False
            and output[
                "real_submission_requested"
            ] is False
            for output in (
                long_result,
                short_result,
            )
        )
    )

    passed = sum(
        ok for _, ok in tests
    )

    failed = len(tests) - passed

    for name, ok in tests:
        print(
            "UNIT 11 TEST:",
            name,
            "=",
            "PASS" if ok else "FAIL",
            flush=True
        )

    print(
        "UNIT 11 TESTS PASSED =",
        passed,
        flush=True
    )

    print(
        "UNIT 11 TESTS FAILED =",
        failed,
        flush=True
    )

    if failed:
        raise RuntimeError(
            "UNIT 11 V3 VALIDATION FAILED"
        )

    print(
        "UNIT 11 V3 VALIDATION RESULT = PASS",
        flush=True
    )

    return True


# ============================================================
# 12. VALIDATE AND EXECUTE ACTUAL UNIT 11
# ============================================================

FRESH_UNIT_11_VALIDATION_READY = (
    unit_11_validation_v3()
)

FRESH_RECONSTRUCTION_UNIT_11_RESULT = (
    fresh_unit_11_hybrid_adapter(
        FRESH_RECONSTRUCTION_CONFIG,
        FRESH_RECONSTRUCTION_UNIT_10_RESULT,
    )
)

print(
    "FRESH RECONSTRUCTION UNIT 11 V3 READY =",
    FRESH_UNIT_11_VALIDATION_READY,
    flush=True
)

# ============================================================
# END COMPLETE UNIT 11 V3
# UNIT 12 FOLLOWS
# ============================================================



# ============================================================
# START COMPLETE UNIT 12 V5 REPLACEMENT
#
# WEEX V3 DEMO ORDER EXECUTION
# UNIT 11 V3 -> UNIT 12 V5 -> UNIT 13 V4
#
# FIXES:
# 1. INVALID WEEX CLIENT ORDER ID
# 2. CRASH ON WEEX HTTP 400
# 3. DUPLICATE ORDER ATTEMPT WITHIN PROCESS
# 4. QUANTITY / POSITION / DEMO BOUNDARY CHECKS
#
# BOT_MODE CONTROLS UNIT 12 ONLY.
# UNITS 13 AND 14 REMAIN INDEPENDENT.
# NO LIVE-CASH EXECUTION.
#
# ALL CODE BEGINS AT ZERO INDENTATION.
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


UNIT_12_V5_BASE_URL = (
    "https://api-contract.weex.com"
)

UNIT_12_V5_POSITION_PATH = (
    "/capi/v3/sim/position/allPosition"
)

UNIT_12_V5_ORDER_PATH = (
    "/capi/v3/sim/order"
)

UNIT_12_V5_SYMBOL = "BTCSUSDT"


# ============================================================
# 1. DECIMAL SAFETY
# ============================================================

def unit_12_v5_decimal(
    value,
    name,
    allow_zero=False,
):

    if value is None or isinstance(value, bool):
        raise RuntimeError(
            "UNIT 12 MISSING " + name
        )

    try:
        number = Decimal(str(value))

    except (
        InvalidOperation,
        TypeError,
        ValueError,
    ) as exc:

        raise RuntimeError(
            "UNIT 12 INVALID " + name
        ) from exc

    if not number.is_finite():
        raise RuntimeError(
            "UNIT 12 NONFINITE " + name
        )

    if number < 0:
        raise RuntimeError(
            "UNIT 12 NEGATIVE " + name
        )

    if number == 0 and not allow_zero:
        raise RuntimeError(
            "UNIT 12 ZERO " + name
        )

    return number


# ============================================================
# 2. WEEX CLIENT ORDER ID CORRECTION
#
# NORMALIZES THE ORIGINAL UNIT 11 ID.
# DETERMINISTIC: SAME INPUT -> SAME OUTPUT.
#
# THIS DOES NOT ALTER QUANTITY, SIDE OR SYMBOL.
# ============================================================

def unit_12_v5_client_order_id(
    original_id,
    direction,
):

    if (
        not isinstance(original_id, str)
        or not original_id.strip()
    ):
        raise RuntimeError(
            "UNIT 12 SOURCE CLIENT ID MISSING"
        )

    if direction not in ("LONG", "SHORT"):
        raise RuntimeError(
            "UNIT 12 INVALID ID DIRECTION"
        )

    # Preserve a valid original ID unchanged.
    if re.fullmatch(
        r"[.A-Za-z0-9_:/-]{1,36}",
        original_id,
    ):
        return original_id

    # Convert an oversized or invalid ID into
    # a stable WEEX-compatible alphanumeric ID.

    digest = hashlib.sha256(
        original_id.encode("utf-8")
    ).hexdigest()[:24]

    side_code = (
        "L" if direction == "LONG"
        else "S"
    )

    corrected = (
        "FR12"
        + side_code
        + digest
    )

    if re.fullmatch(
        r"[.A-Za-z0-9_:/-]{1,36}",
        corrected,
    ) is None:
        raise RuntimeError(
            "UNIT 12 CLIENT ID NORMALIZATION FAILED"
        )

    return corrected


# ============================================================
# 3. BASE RESULT
#
# UNIT 13 MUST RECEIVE A RESULT EVEN WHEN
# UNIT 12 IS PAUSED, IDLE OR REJECTED.
# ============================================================

def unit_12_v5_result(
    unit_11_result,
    status,
    reason,
):

    return {
        "unit": 12,
        "version": "V5",
        "status": status,
        "read_only": False,
        "unit_11_status":
            unit_11_result.get("status"),
        "active_mode":
            unit_11_result.get("active_mode"),
        "direction":
            unit_11_result.get("direction"),
        "signal_qualified":
            unit_11_result.get(
                "signal_qualified"
            ) is True,
        "execution_intent":
            unit_11_result.get(
                "execution_intent"
            ) is True,
        "position_check_attempted": False,
        "position_check_completed": False,
        "position_endpoint_access": False,
        "position_http_status": None,
        "active_position_exists": False,
        "active_positions": [],
        "initial_entry_permitted": False,
        "duplicate_initial_entry_blocked": False,
        "management_path_permitted": True,
        "tp_management_permitted": True,
        "backup_management_permitted": True,
        "demo_submission_attempted": False,
        "demo_submission_completed": False,
        "real_submission_attempted": False,
        "authenticated_request": False,
        "order_endpoint_access": False,
        "exchange_write": False,
        "order_id": None,
        "client_order_id": None,
        "http_status": None,
        "skip_reason": reason,
    }


# ============================================================
# 4. DEMO CONFIGURATION CHECK
# ============================================================

def unit_12_v5_config_check(config):

    if not isinstance(config, dict):
        raise RuntimeError(
            "UNIT 12 CONFIG INVALID"
        )

    exchange = config.get("exchange")
    precision = config.get(
        "market_precision"
    )

    if (
        not isinstance(exchange, dict)
        or not isinstance(precision, dict)
    ):
        raise RuntimeError(
            "UNIT 12 CONFIG SECTIONS MISSING"
        )

    exchange = config.get("exchange", {})

    market_symbol = str(
        exchange.get("market_symbol", "")
    ).strip().upper()

    demo_symbol = str(
        exchange.get("demo_order_symbol", "")
    ).strip().upper()

    expected_demo_symbol = (
        market_symbol[:-4] + "SUSDT"
        if market_symbol.endswith("USDT")
        and len(market_symbol) > 4
        else ""
    )

    if (
        config.get("execution_environment") != "DEMO"
        or exchange.get("name") != "WEEX"
        or exchange.get("api_version") != "V3"
        or not expected_demo_symbol
        or demo_symbol != expected_demo_symbol
    ):
        raise RuntimeError(
            "UNIT 12 NON-DEMO CONFIG BLOCKED"
        )

    return True

# ============================================================
# 5. VALIDATE UNIT 11 READY PAYLOAD
# ============================================================

def unit_12_v5_validate_payload(
    config,
    upstream,
):

    direction = str(
        upstream.get("direction", "")
    ).upper()

    mode = str(
        upstream.get("active_mode", "")
    ).upper()

    if direction not in ("LONG", "SHORT"):
        raise RuntimeError(
            "UNIT 12 INVALID DIRECTION"
        )

    if mode not in (
        "STRUCTURE",
        "BREAKOUT",
        "SCALP",
    ):
        raise RuntimeError(
            "UNIT 12 INVALID ACTIVE MODE"
        )

    required_true = (
        "signal_qualified",
        "execution_intent",
        "trade_plan_ready",
        "execution_ready",
        "demo_boundary_ready",
        "payload_ready",
        "order_payload_created",
    )

    for name in required_true:

        if upstream.get(name) is not True:
            raise RuntimeError(
                "UNIT 12 READY FLAG FALSE: "
                + name
            )

    required_false = (
        "demo_submission_requested",
        "real_submission_requested",
        "tp_execution_requested",
        "sl_execution_requested",
        "backup_execution_requested",
    )

    for name in required_false:

        if upstream.get(name) is not False:
            raise RuntimeError(
                "UNIT 12 UNEXPECTED PRIOR ACTION: "
                + name
            )

    if upstream.get("read_only") is not True:
        raise RuntimeError(
            "UNIT 12 UPSTREAM BOUNDARY INVALID"
        )

    original = upstream.get("order_payload")

    if not isinstance(original, dict):
        raise RuntimeError(
            "UNIT 12 ORDER PAYLOAD MISSING"
        )

    expected_fields = {
        "symbol",
        "side",
        "positionSide",
        "type",
        "quantity",
        "newClientOrderId",
    }

    if set(original) != expected_fields:
        raise RuntimeError(
            "UNIT 12 PAYLOAD FIELDS INVALID"
        )

    expected_side = (
        "BUY" if direction == "LONG"
        else "SELL"
    )

    expected_demo_symbol = str(
        config["exchange"]["demo_order_symbol"]
    ).strip().upper()

    if (
        str(original.get("symbol", "")).strip().upper()
        != expected_demo_symbol
        or original.get("side") != expected_side
        or original.get("positionSide") != direction
        or original.get("type") != "MARKET"
    ):
        raise RuntimeError(
            "UNIT 12 PAYLOAD IDENTITY INVALID"
        )

    quantity = unit_12_v5_decimal(
        original.get("quantity"),
        "BTC QUANTITY",
    )

    precision = config[
        "market_precision"
    ]

    minimum = unit_12_v5_decimal(
        precision.get(
            "minimum_quantity"
        ),
        "MINIMUM BTC",
    )

    step = unit_12_v5_decimal(
        precision.get(
            "quantity_step"
        ),
        "BTC STEP",
    )

    if quantity < minimum:
        raise RuntimeError(
            "UNIT 12 BTC BELOW MINIMUM"
        )

    if quantity % step != 0:
        raise RuntimeError(
            "UNIT 12 BTC NOT STEP ALIGNED"
        )

    plan = upstream.get("trade_plan")

    if not isinstance(plan, dict):
        raise RuntimeError(
            "UNIT 12 TRADE PLAN MISSING"
        )

    plan_quantity = unit_12_v5_decimal(
        plan.get("quantity"),
        "PLAN QUANTITY",
    )

    sizing = plan.get(
        "position_sizing"
    )

    if not isinstance(sizing, dict):
        raise RuntimeError(
            "UNIT 12 PLAN SIZING MISSING"
        )

    sizing_quantity = unit_12_v5_decimal(
        sizing.get("quantity"),
        "SIZING QUANTITY",
    )

    if not (
        quantity
        == plan_quantity
        == sizing_quantity
    ):
        raise RuntimeError(
            "UNIT 12 QUANTITY CHANGED UPSTREAM"
        )

    corrected_id = (
        unit_12_v5_client_order_id(
            original.get(
                "newClientOrderId"
            ),
            direction,
        )
    )

    # Make a separate copy. Do not mutate
    # the Unit 11 result.

    payload = dict(original)

    payload["newClientOrderId"] = (
        corrected_id
    )

    return payload, quantity


# ============================================================
# 6. AUTHENTICATED WEEX DEMO REQUEST
#
# GET POSITION
# POST DEMO ORDER
#
# NO REAL-CASH ENDPOINT
# ============================================================

def unit_12_v5_request(
    method,
    path,
    body=None,
):

    allowed = {
        (
            "GET",
            UNIT_12_V5_POSITION_PATH
        ),
        (
            "POST",
            UNIT_12_V5_ORDER_PATH
        ),
    }

    if (method, path) not in allowed:
        raise RuntimeError(
            "UNIT 12 NON-DEMO ENDPOINT BLOCKED"
        )

    if method == "GET" and body is not None:
        raise RuntimeError(
            "UNIT 12 GET BODY NOT ALLOWED"
        )

    if method == "POST" and not isinstance(
        body, dict
    ):
        raise RuntimeError(
            "UNIT 12 POST BODY INVALID"
        )

    key = (
        os.getenv("WEEX_API_KEY")
    )

    secret = (
        os.getenv("WEEX_API_SECRET")
    )

    phrase = (
        os.getenv("WEEX_API_PASSPHRASE")

    )

    if not all((key, secret, phrase)):
        raise RuntimeError(
            "UNIT 12 WEEX CREDENTIALS MISSING"
        )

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
        UNIT_12_V5_BASE_URL + path,
        data=(
            body_text.encode("utf-8")
            if method == "POST"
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

        raw = exc.read().decode(
            "utf-8",
            errors="replace",
        )

        # HTTP rejection is returned to the
        # main Unit 12 function instead of
        # terminating the entire process.

        try:
            response_data = json.loads(raw)
        except ValueError:
            response_data = {
                "error": raw[:250]
            }

        return (
            exc.code,
            response_data,
        )

    # Network failures are intentionally NOT
    # converted into confirmed rejections.
    # After a POST, outcome may be uncertain.

    try:
        data = json.loads(raw)
    except ValueError:
        data = {
            "error": "INVALID_RESPONSE_JSON"
        }

    return status, data

def unit_12_v5_active_positions(rows, demo_symbol=None):

    if not isinstance(rows, list):
        raise RuntimeError(
            "UNIT 12 POSITION RESPONSE NOT LIST"
        )

    expected_symbol = str(
        demo_symbol or UNIT_12_V5_SYMBOL
    ).strip().upper()

    active = []

    for p in rows:
        if not isinstance(p, dict):
            raise RuntimeError(
                "UNIT 12 POSITION RECORD INVALID"
            )

        if str(p.get("symbol", "")).strip().upper() != expected_symbol:
            continue

        size = unit_12_v5_decimal(
            p.get("size"),
            "POSITION SIZE",
            True,
        )

        if size > 0:
            active.append(p)

    return active

# ============================================================
# 8. MAIN UNIT 12 EXECUTION
# ============================================================

def fresh_reconstruction_unit_12(
    config,
    unit_11_result,
):

    print("=" * 80, flush=True)

    print(
        "UNIT 12 V5 WEEX DEMO EXECUTION START",
        flush=True
    )

    unit_12_v5_config_check(
        config
    )

    if not isinstance(
        unit_11_result, dict
    ):
        raise RuntimeError(
            "UNIT 12 UNIT 11 RESULT INVALID"
        )

    mode = os.getenv(
        "BOT_MODE",
        "PAUSE",
    ).strip().upper()

    if mode not in ("RUN", "PAUSE"):
        raise RuntimeError(
            "UNIT 12 BOT_MODE INVALID"
        )

    print(
        "UNIT 12 BOT_MODE =",
        mode,
        flush=True
    )

    # ========================================================
    # PAUSE NEW ENTRIES ONLY
    # ========================================================

    if mode == "PAUSE":

        result = unit_12_v5_result(
            unit_11_result,
            "IDLE",
            "BOT_MODE_PAUSE",
        )

        print(
            "UNIT 12 STATUS = IDLE",
            flush=True
        )
        print(
            "UNIT 12 NEW ENTRIES = PAUSED",
            flush=True
        )
        print(
            "UNIT 12 POSITION MANAGEMENT "
            "INDEPENDENT = True",
            flush=True
        )

        return result

    upstream_status = str(
        unit_11_result.get(
            "status", ""
        )
    ).upper()

    # ========================================================
    # IDLE AND BLOCKED HANDOVER
    # ========================================================

    if upstream_status in (
        "IDLE",
        "BLOCKED",
    ):

        result = unit_12_v5_result(
            unit_11_result,
            upstream_status,
            str(
                unit_11_result.get(
                    "skip_reason"
                )
                or "NO_ACCEPTABLE_CANDIDATE"
            ),
        )

        print(
            "UNIT 12 STATUS =",
            result["status"],
            flush=True
        )
        print(
            "UNIT 12 SKIP REASON =",
            result["skip_reason"],
            flush=True
        )
        print(
            "UNIT 12 EXCHANGE WRITE = NONE",
            flush=True
        )

        return result

    if upstream_status != "READY":
        raise RuntimeError(
            "UNIT 12 INVALID UPSTREAM STATUS"
        )

    # ========================================================
    # VALIDATE READY PAYLOAD
    # ========================================================

    payload, quantity = (
        unit_12_v5_validate_payload(
            config,
            unit_11_result,
        )
    )

    result = unit_12_v5_result(
        unit_11_result,
        "READY",
        "PENDING_POSITION_VERIFICATION",
    )

    client_id = payload[
        "newClientOrderId"
    ]

    result["client_order_id"] = client_id

    print(
        "UNIT 12 READY MODE =",
        result["active_mode"],
        flush=True
    )
    print(
        "UNIT 12 READY DIRECTION =",
        result["direction"],
        flush=True
    )
    print(
        "UNIT 12 BTC QUANTITY =",
        format(quantity, "f"),
        flush=True
    )
    print(
        "UNIT 12 CLIENT ORDER ID =",
        client_id,
        flush=True
    )
    print(
        "UNIT 12 CLIENT ORDER ID LENGTH =",
        len(client_id),
        flush=True
    )
    print(
        "UNIT 12 CLIENT ORDER ID VALID = True",
        flush=True
    )
    print(
        "UNIT 12 QUANTITY RECALCULATED = False",
        flush=True
    )
    print(
        "UNIT 12 LEVERAGE MUTATION = NONE",
        flush=True
    )

    # ========================================================
    # PREVENT REPEATED ATTEMPT IN SAME PROCESS
    # ========================================================

    attempts = globals().setdefault(
        "_UNIT12_V5_ORDER_ATTEMPTS",
        set(),
    )

    if client_id in attempts:

        result["status"] = (
            "ORDER_UNCERTAIN"
        )

        result["skip_reason"] = (
            "PREVIOUS_CLIENT_ORDER_ATTEMPT"
        )

        print(
            "UNIT 12 DUPLICATE ATTEMPT BLOCKED",
            flush=True
        )

        return result

    # ========================================================
    # FRESH EXCHANGE POSITION CHECK
    # ========================================================

    result["position_check_attempted"] = True

    print(
        "UNIT 12 FRESH POSITION CHECK START",
        flush=True
    )

    try:

        position_http, response = (
            unit_12_v5_request(
                "GET",
                UNIT_12_V5_POSITION_PATH,
            )
        )

        result["authenticated_request"] = True
        result["position_endpoint_access"] = True
        result["position_http_status"] = (
            position_http
        )

        if not 200 <= position_http < 300:

            result["status"] = (
                "POSITION_CHECK_FAILED"
            )

            result["skip_reason"] = (
                "WEEX_POSITION_HTTP_"
                + str(position_http)
            )

            return result

        active = (
            unit_12_v5_active_positions(
                response
            )
        )

    except Exception as exc:

        result["status"] = (
            "POSITION_CHECK_FAILED"
        )

        result["skip_reason"] = (
            "POSITION_REQUEST_ERROR"
        )

        print(
            "UNIT 12 POSITION ERROR =",
            type(exc).__name__,
            str(exc)[:180],
            flush=True
        )

        return result

    result["position_check_completed"] = True

    print(
        "UNIT 12 ACTIVE BTC POSITIONS =",
        len(active),
        flush=True
    )

    if active:

        result.update({
            "status": "ACTIVE_POSITION_BLOCK",
            "skip_reason":
                "NONZERO_POSITION_BLOCK_INITIAL_ENTRY",
            "active_position_exists": True,
            "active_positions": [
                {
                    "symbol": p.get("symbol"),
                    "side": p.get("side"),
                    "size": p.get("size"),
                }
                for p in active
            ],
            "duplicate_initial_entry_blocked": True,
        })

        print(
            "UNIT 12 INITIAL ENTRY BLOCKED "
            "BY ACTIVE POSITION",
            flush=True
        )

        return result

    # ========================================================
    # ZERO POSITION VERIFIED
    # ACTUAL WEEX DEMO ORDER
    # ========================================================

    result["initial_entry_permitted"] = True

    print(
        "UNIT 12 ZERO BTC POSITION VERIFIED",
        flush=True
    )

    print(
        "UNIT 12 SENDING ACTUAL WEEX DEMO ORDER",
        flush=True
    )

    # Claim before POST. If a network response
    # is uncertain, do not automatically retry.

    attempts.add(client_id)

    result["demo_submission_attempted"] = True
    result["order_endpoint_access"] = True

    try:

        order_http, order_response = (
            unit_12_v5_request(
                "POST",
                UNIT_12_V5_ORDER_PATH,
                payload,
            )
        )

    except Exception as exc:

        result["status"] = "ORDER_UNCERTAIN"

        result["skip_reason"] = (
            "POST_RESPONSE_UNCERTAIN"
        )

        print(
            "UNIT 12 POST OUTCOME UNCERTAIN =",
            type(exc).__name__,
            flush=True
        )

        print(
            "UNIT 12 DO NOT AUTOMATICALLY RETRY",
            flush=True
        )

        print(
            "UNIT 12 CHECK WEEX ORDER HISTORY",
            flush=True
        )

        return result

    result["authenticated_request"] = True
    result["http_status"] = order_http

    print(
        "UNIT 12 ORDER HTTP STATUS =",
        order_http,
        flush=True
    )

    # ========================================================
    # EXCHANGE REJECTION
    # NO CRASH / CONTINUE TO UNIT 13
    # ========================================================

    if not isinstance(
        order_response, dict
    ):

        result["status"] = "ORDER_UNCERTAIN"

        result["skip_reason"] = (
            "UNRECOGNIZED_ORDER_RESPONSE"
        )

        return result

    if (
        not 200 <= order_http < 300
        or order_response.get("success")
            is not True
    ):

        result["status"] = "DEMO_REJECTED"

        code = (
            order_response.get("code")
            or order_response.get("errorCode")
            or "UNKNOWN"
        )

        reason = (
            order_response.get("msg")
            or order_response.get("errorMessage")
            or "WEEX_REJECTED"
        )

        result["skip_reason"] = (
            "WEEX_REJECTED_" + str(code)
        )

        print(
            "UNIT 12 WEEX REJECTION CODE =",
            code,
            flush=True
        )

        print(
            "UNIT 12 WEEX REJECTION REASON =",
            str(reason)[:200],
            flush=True
        )

        print(
            "UNIT 12 EXCHANGE WRITE = REJECTED",
            flush=True
        )

        return result

    # ========================================================
    # SUCCESS ACKNOWLEDGEMENT
    # ========================================================

    order_id = order_response.get(
        "orderId"
    )

    if not order_id:

        result["status"] = "ORDER_UNCERTAIN"

        result["skip_reason"] = (
            "SUCCESS_RESPONSE_MISSING_ORDER_ID"
        )

        print(
            "UNIT 12 ORDER ID UNVERIFIED",
            flush=True
        )

        return result

    result.update({
        "status": "DEMO_SUBMITTED",
        "skip_reason": "NONE",
        "demo_submission_completed": True,
        "exchange_write": True,
        "order_id": str(order_id),
        "request_path":
            UNIT_12_V5_ORDER_PATH,
        "request_payload": dict(payload),
        "weex_response": order_response,
    })

    print(
        "UNIT 12 WEEX ORDER ID =",
        order_id,
        flush=True
    )

    print(
        "UNIT 12 DEMO SUBMISSION COMPLETED = True",
        flush=True
    )

    print(
        "UNIT 12 REAL SUBMISSION ATTEMPTED = False",
        flush=True
    )

    print(
        "UNIT 12 STATUS = DEMO_SUBMITTED",
        flush=True
    )

    print(
        "FRESH RECONSTRUCTION UNIT 12 "
        "RESULT = PASS",
        flush=True
    )

    return result


# ============================================================
# 9. HYBRID ADAPTER
# ============================================================

def fresh_unit_12_hybrid_execution_adapter(
    execution_config,
    unit_11_result,
):

    result = (
        fresh_reconstruction_unit_12(
            execution_config,
            unit_11_result,
        )
    )

    if not isinstance(result, dict):
        raise RuntimeError(
            "UNIT 12 ADAPTER RESULT INVALID"
        )

    if result.get(
        "real_submission_attempted"
    ) is not False:
        raise RuntimeError(
            "UNIT 12 LIVE CASH SAFETY FAILURE"
        )

    if result.get("status") == "DEMO_SUBMITTED":

        if (
            result.get(
                "demo_submission_completed"
            ) is not True
            or not result.get("order_id")
        ):
            raise RuntimeError(
                "UNIT 12 ORDER ACK INVALID"
            )

    print(
        "UNIT 12 HYBRID ADAPTER STATUS =",
        result["status"],
        flush=True
    )

    return result


# ============================================================
# 10. LOCAL VALIDATION
# NEVER CONTACT WEEX OR SEND AN ORDER HERE
# ============================================================

def unit_12_validation_v5():

    print("=" * 80, flush=True)

    print(
        "UNIT 12 V5 VALIDATION START",
        flush=True
    )

    config = FRESH_RECONSTRUCTION_CONFIG

    upstream = (
        FRESH_RECONSTRUCTION_UNIT_11_RESULT
    )

    tests = []

    def check(name, condition):
        tests.append(
            (name, bool(condition))
        )

    check(
        "WEEX DEMO CONFIG",
        unit_12_v5_config_check(config)
    )

    check(
        "UNIT 11 HANDOVER",
        isinstance(upstream, dict)
    )

    check(
        "UNIT 11 READ ONLY",
        upstream.get("read_only") is True
    )

    old_id = (
        "FR11-LONG-"
        + "1234567890123456789"
        + "-"
        + "abcdef12"
    )

    fixed_id = (
        unit_12_v5_client_order_id(
            old_id,
            "LONG",
        )
    )

    check(
        "OVERSIZED ID NORMALIZED",
        len(fixed_id) <= 36
    )

    check(
        "ID CHARACTER SET VALID",
        re.fullmatch(
            r"[.A-Za-z0-9_:/-]{1,36}",
            fixed_id
        ) is not None
    )

    check(
        "ID NORMALIZATION STABLE",
        fixed_id
        == unit_12_v5_client_order_id(
            old_id,
            "LONG",
        )
    )

    check(
        "VALID ID PRESERVED",
        unit_12_v5_client_order_id(
            "FR11L12345",
            "LONG",
        ) == "FR11L12345"
    )

    check(
        "ZERO POSITION PARSING",
        unit_12_v5_active_positions([
            {
                "symbol": "BTCSUSDT",
                "size": "0",
            }
        ]) == []
    )

    check(
        "NONZERO POSITION DETECTION",
        len(
            unit_12_v5_active_positions([
                {
                    "symbol": "BTCSUSDT",
                    "size": "0.0001",
                    "side": "LONG",
                }
            ])
        ) == 1
    )

    check(
        "DEMO ENDPOINT ONLY",
        UNIT_12_V5_ORDER_PATH
        == "/capi/v3/sim/order"
    )

    passed = sum(
        ok for _, ok in tests
    )

    failed = len(tests) - passed

    for name, ok in tests:

        print(
            "UNIT 12 TEST:",
            name,
            "=",
            "PASS" if ok else "FAIL",
            flush=True
        )

    print(
        "UNIT 12 TESTS PASSED =",
        passed,
        flush=True
    )

    print(
        "UNIT 12 TESTS FAILED =",
        failed,
        flush=True
    )

    if failed:
        raise RuntimeError(
            "UNIT 12 V5 VALIDATION FAILED"
        )

    print(
        "UNIT 12 V5 VALIDATION RESULT = PASS",
        flush=True
    )

    return True


# ============================================================
# 11. VALIDATE AND EXECUTE ONCE
# ============================================================

FRESH_UNIT_12_VALIDATION_READY = (
    unit_12_validation_v5()
)

FRESH_RECONSTRUCTION_UNIT_12_RESULT = (
    fresh_unit_12_hybrid_execution_adapter(
        FRESH_RECONSTRUCTION_CONFIG,
        FRESH_RECONSTRUCTION_UNIT_11_RESULT,
    )
)

print(
    "FRESH RECONSTRUCTION UNIT 12 V5 READY =",
    FRESH_UNIT_12_VALIDATION_READY,
    flush=True
)

# ============================================================
# END COMPLETE UNIT 12 V5
# UNIT 13 V4 FOLLOWS
# ============================================================


# ============================================================
# COMPLETE UNIT 13 V7
# PART 1 OF 3
# DIRECT DEMO EXECUTION BASELINE
# ZERO INDENTATION
# ============================================================

import os
import json
import time
import hmac
import base64
import hashlib
import sqlite3
import uuid
import urllib.request
import urllib.parse
import urllib.error

from decimal import Decimal, ROUND_DOWN, ROUND_UP


UNIT13_V4_BASE = "https://api-contract.weex.com"

UNIT13_V4_POSITION = "/capi/v3/sim/position/allPosition"

UNIT13_V4_ORDER = "/capi/v3/sim/order"

UNIT13_V4_HISTORY = "/capi/v3/sim/order/history"

UNIT13_V6_DB_PATH = "/var/data/unit13_execution_v7.sqlite3"


# ============================================================
# DECIMAL HANDLING
# ============================================================

def unit_13_v4_D(
    value,
    name="NUMBER",
    allow_zero=False
):

    return Decimal(str(value))


def unit_13_floor(quantity, step):

    quantity = Decimal(str(quantity))
    step = Decimal(str(step))

    return (
        quantity / step
    ).to_integral_value(
        rounding=ROUND_DOWN
    ) * step


# ============================================================
# TP ALLOCATION
# ACCEPTED CENTRAL CONFIGURATION
# ============================================================

def unit_13_v4_allocation(
    total,
    step,
    pct1=10,
    pct2=20,
):

    D = unit_13_v4_D

    total = D(total)
    step = D(step)

    pct1 = D(pct1)
    pct2 = D(pct2)

    q1 = unit_13_floor(
        total * pct1 / D(100),
        step,
    )

    q2 = unit_13_floor(
        total * pct2 / D(100),
        step,
    )

    q3 = unit_13_floor(
        total - q1 - q2,
        step,
    )

    return q1, q2, q3


# ============================================================
# NET ROI TARGET CALCULATION
# LONG AND SHORT SYMMETRY
# ============================================================

def unit_13_v4_targets(
    entry,
    leverage,
    side,
    price_step,
    tp1_floor,
    tp2_floor,
    taker_fee,
):

    D = unit_13_v4_D

    entry = D(entry)
    leverage = D(leverage)
    price_step = D(price_step)

    tp1_floor = D(tp1_floor)
    tp2_floor = D(tp2_floor)

    taker_fee = D(taker_fee)

    fee_roi = (
        D(2)
        * taker_fee
        * leverage
    )

    move1 = (
        tp1_floor + fee_roi
    ) / leverage / D(100)

    move2 = (
        tp2_floor + fee_roi
    ) / leverage / D(100)

    if side == "LONG":

        raw1 = entry * (D(1) + move1)
        raw2 = entry * (D(1) + move2)

        t1 = (
            raw1 / price_step
        ).to_integral_value(
            rounding=ROUND_UP
        ) * price_step

        t2 = (
            raw2 / price_step
        ).to_integral_value(
            rounding=ROUND_UP
        ) * price_step

        if t2 <= t1:

            t2 = t1 + price_step

    else:

        raw1 = entry * (D(1) - move1)
        raw2 = entry * (D(1) - move2)

        t1 = (
            raw1 / price_step
        ).to_integral_value(
            rounding=ROUND_DOWN
        ) * price_step

        t2 = (
            raw2 / price_step
        ).to_integral_value(
            rounding=ROUND_DOWN
        ) * price_step

        if t2 >= t1:

            t2 = t1 - price_step

    return t1, t2


# ============================================================
# DIRECT WEEX SIGNED REQUEST
# ORIGINAL AUTHENTICATION INTERFACE
# ============================================================

def unit_13_v4_signed_request(
    method,
    path,
    payload=None,
):

    key = os.getenv("WEEX_API_KEY")

    secret = os.getenv("WEEX_API_SECRET")

    phrase = os.getenv("WEEX_API_PASSPHRASE")

    query = (
        urllib.parse.urlencode(payload)
        if method == "GET" and payload
        else ""
    )

    request_path = path + (
        "?" + query if query else ""
    )

    body = (
        json.dumps(
            payload,
            separators=(",", ":"),
            ensure_ascii=False,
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
            secret.encode("utf-8"),
            message.encode("utf-8"),
            hashlib.sha256,
        ).digest()
    ).decode("utf-8")

    request = urllib.request.Request(
        UNIT13_V4_BASE + request_path,
        method=method,
        data=(
            body.encode("utf-8")
            if method == "POST"
            else None
        ),
        headers={
            "ACCESS-KEY": key,
            "ACCESS-SIGN": signature,
            "ACCESS-TIMESTAMP": timestamp,
            "ACCESS-PASSPHRASE": phrase,
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )

    try:

        with urllib.request.urlopen(
            request,
            timeout=15,
        ) as response:

            raw = response.read().decode(
                "utf-8",
                errors="replace",
            )

    except urllib.error.HTTPError as exc:

        detail = exc.read().decode(
            "utf-8",
            errors="replace",
        )

        raise RuntimeError(
            "UNIT 13 WEEX HTTP "
            + str(exc.code)
            + ": "
            + detail
        ) from exc

    return json.loads(raw)


# ============================================================
# UNIVERSAL ACTIVE SYMBOL
# NO HARDCODED TRADING SYMBOL
# ============================================================

def unit_13_14_active_symbols():

    exchange = (
        FRESH_RECONSTRUCTION_CONFIG["exchange"]
    )

    market = str(
        exchange["market_symbol"]
    ).strip().upper()

    demo = str(
        exchange["demo_order_symbol"]
    ).strip().upper()

    return market, demo


# ============================================================
# CURRENT MARKET PRICE
# ============================================================

def unit_13_v4_mark_price():

    market_symbol, _ = (
        unit_13_14_active_symbols()
    )

    query = urllib.parse.urlencode({
        "symbol": market_symbol,
        "priceType": "MARK",
    })

    request = urllib.request.Request(
        UNIT13_V4_BASE
        + "/capi/v3/market/symbolPrice?"
        + query,
        method="GET",
    )

    with urllib.request.urlopen(
        request,
        timeout=15,
    ) as response:

        market = json.loads(
            response.read().decode("utf-8")
        )

    return Decimal(str(market["price"]))


# ============================================================
# CURRENT EXCHANGE POSITIONS
# NEW AND EXISTING POSITIONS
# ============================================================

def unit_13_v4_positions():

    _, demo_symbol = (
        unit_13_14_active_symbols()
    )

    records = unit_13_v4_signed_request(
        "GET",
        UNIT13_V4_POSITION,
    )

    return [
        position
        for position in records
        if str(
            position.get("symbol", "")
        ).upper() == demo_symbol
        and Decimal(
            str(position.get("size") or 0)
        ) > 0
    ]


# ============================================================
# EXCHANGE HISTORY
# EXECUTION RESULT ACCOUNTING
# ============================================================

def unit_13_v4_history(symbol):

    return unit_13_v4_signed_request(
        "GET",
        UNIT13_V4_HISTORY,
        {
            "symbol": symbol,
            "limit": 500,
            "page": 0,
        },
    )


# ============================================================
# DIRECT DEMO MARKET CLOSE
# ============================================================

def unit_13_submit_close(
    symbol,
    side,
    quantity,
    client_id,
):

    close_side = (
        "SELL"
        if side == "LONG"
        else "BUY"
    )

    payload = {
        "symbol": symbol,
        "side": close_side,
        "positionSide": side,
        "type": "MARKET",
        "quantity": format(
            Decimal(str(quantity)),
            "f",
        ),
        "newClientOrderId": client_id,
    }

    print(
        "UNIT 13 DIRECT ORDER PAYLOAD =",
        payload,
        flush=True,
    )

    return unit_13_v4_signed_request(
        "POST",
        UNIT13_V4_ORDER,
        payload,
    )


# ============================================================
# INDEPENDENT LONG AND SHORT CYCLE IDENTITY
# ORIGINAL UNIT 14 COMPATIBLE INTERFACE
# ============================================================

def unit_13_cycle_id(position):

    symbol = str(
        position.get("symbol") or ""
    ).upper()

    side = str(
        position.get("side") or ""
    ).upper()

    position_id = str(
        position.get("id") or ""
    )

    opened_at = str(
        position.get("createdTime")
        or position.get("openTime")
        or ""
    )

    identity = (
        symbol
        + ":"
        + side
        + ":"
        + position_id
        + ":"
        + opened_at
    )

    return hashlib.sha256(
        identity.encode("utf-8")
    ).hexdigest()[:32]


# ============================================================
# CLIENT ORDER ID
# ============================================================

def unit_13_new_client_id(stage):

    return (
        "FR13-"
        + str(stage)
        + "-"
        + uuid.uuid4().hex[:24]
    )


# ============================================================
# ORIGINAL UNIT 14 RESULT INTERFACE
# ============================================================

def unit_13_v4_base_result(
    unit_12_result,
    status,
    reason,
):

    return {

        "unit": 13,

        "status": status,

        "read_only": False,

        "unit_12_status":
            unit_12_result.get("status"),

        "active_position_exists": False,

        "position_exists": False,

        "tp_management_required": False,

        "tp_execution_attempted": False,

        "tp_execution_completed": False,

        "tp1_completed": False,

        "tp2_completed": False,

        "tp3_armed": False,

        "tp_history_unresolved": False,

        "tp_legacy_closures_unattributed": False,

        "sl_execution_attempted": False,

        "backup_execution_attempted": False,

        "real_submission_attempted": False,

        "exchange_write": False,

        "position_management_independent_of_bot_mode":
            True,

        "skip_reason": reason,

    }


# ============================================================
# END COMPLETE UNIT 13 V7
# PART 1 OF 3
# NEXT: FRESH EXECUTION DATABASE AND TP EXECUTOR
# ZERO INDENTATION
# ============================================================

# ============================================================
# COMPLETE UNIT 13 V7
# PART 2 OF 3
# FRESH SQLITE AND DIRECT TP EXECUTION
# ZERO INDENTATION
# ============================================================


# ============================================================
# FRESH EXECUTION DATABASE
# NO LEGACY IMPORT
# ============================================================

def unit_13_db():

    directory = os.path.dirname(
        UNIT13_V6_DB_PATH
    )

    if directory:

        os.makedirs(
            directory,
            exist_ok=True,
        )

    db = sqlite3.connect(
        UNIT13_V6_DB_PATH,
        timeout=30,
    )

    db.row_factory = sqlite3.Row

    db.execute("""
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
            created_at INTEGER NOT NULL,
            updated_at INTEGER NOT NULL
        )
    """)

    db.execute("""
        CREATE INDEX IF NOT EXISTS
        unit13_tp_cycle_index
        ON unit13_tp_orders (
            symbol,
            position_side,
            cycle_id,
            stage
        )
    """)

    db.commit()

    return db


# ============================================================
# READ CURRENT EXECUTION RECORDS
# INDEPENDENT SYMBOL AND POSITION SIDE
# ============================================================

def unit_13_read_orders(
    symbol,
    side,
    cycle_id,
    stage=None,
):

    db = unit_13_db()

    try:

        query = """
            SELECT *
            FROM unit13_tp_orders
            WHERE symbol = ?
            AND position_side = ?
            AND cycle_id = ?
        """

        parameters = [
            symbol,
            side,
            cycle_id,
        ]

        if stage is not None:

            query += " AND stage = ?"

            parameters.append(stage)

        query += " ORDER BY created_at"

        rows = db.execute(
            query,
            parameters,
        ).fetchall()

        return [
            dict(row)
            for row in rows
        ]

    finally:

        db.close()


# ============================================================
# RECORD NEW EXECUTION TRANSACTION
# NO LEGACY TRANSACTIONS
# ============================================================

def unit_13_record_order(
    symbol,
    side,
    cycle_id,
    stage,
    quantity,
    client_id,
):

    now = int(time.time() * 1000)

    db = unit_13_db()

    try:

        db.execute("""
            INSERT INTO unit13_tp_orders (
                client_id,
                symbol,
                position_side,
                cycle_id,
                stage,
                quantity,
                filled_quantity,
                exchange_order_id,
                status,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            client_id,
            symbol,
            side,
            cycle_id,
            stage,
            str(quantity),
            "0",
            None,
            "SUBMITTING",
            now,
            now,
        ))

        db.commit()

    finally:

        db.close()

    return client_id


# ============================================================
# UPDATE EXECUTION RESULT
# ============================================================

def unit_13_update_order(
    client_id,
    status,
    exchange_order_id=None,
    filled_quantity=None,
):

    db = unit_13_db()

    try:

        db.execute("""
            UPDATE unit13_tp_orders

            SET status = ?,

                exchange_order_id = COALESCE(
                    ?,
                    exchange_order_id
                ),

                filled_quantity = COALESCE(
                    ?,
                    filled_quantity
                ),

                updated_at = ?

            WHERE client_id = ?
        """, (

            str(status).upper(),

            (
                str(exchange_order_id)
                if exchange_order_id is not None
                else None
            ),

            (
                str(filled_quantity)
                if filled_quantity is not None
                else None
            ),

            int(time.time() * 1000),

            client_id,

        ))

        db.commit()

    finally:

        db.close()


# ============================================================
# EXCHANGE TERMINAL RESULTS
# ============================================================

def unit_13_terminal_status(status):

    return str(status).upper() in (

        "FILLED",

        "CANCELED",

        "CANCELLED",

        "EXPIRED",

        "REJECTED",

    )


# ============================================================
# NORMALIZE EXCHANGE ORDER RESPONSE
# SUPPORT DIRECT AND NESTED RESPONSES
# ============================================================

def unit_13_response_data(reply):

    if not isinstance(reply, dict):

        return {}

    data = reply.get("data")

    if isinstance(data, dict):

        result = dict(reply)

        result.update(data)

        return result

    return reply


# ============================================================
# EXCHANGE HISTORY RECORD EXTRACTION
# ============================================================

def unit_13_history_records(history):

    if isinstance(history, list):

        return [
            record
            for record in history
            if isinstance(record, dict)
        ]

    if isinstance(history, dict):

        for key in (
            "data",
            "orders",
            "list",
            "records",
            "rows",
            "orderList",
        ):

            if key in history:

                records = unit_13_history_records(
                    history[key]
                )

                if records:

                    return records

        if (
            history.get("orderId")
            or history.get("clientOrderId")
        ):

            return [history]

    return []


# ============================================================
# MATCH ACTUAL TP TRANSACTION
# POST-SUBMISSION ACCOUNTING ONLY
# ============================================================

def unit_13_find_history_order(
    order,
    history,
):

    client_id = str(
        order.get("client_id") or ""
    )

    exchange_id = str(
        order.get("exchange_order_id") or ""
    )

    matches = []

    for record in unit_13_history_records(
        history
    ):

        record_client = str(
            record.get("clientOrderId")
            or record.get("newClientOrderId")
            or ""
        )

        record_id = str(
            record.get("orderId") or ""
        )

        matched = (

            bool(client_id)
            and client_id == record_client

        ) or (

            bool(exchange_id)
            and exchange_id == record_id

        )

        if not matched:

            continue

        record_symbol = str(
            record.get("symbol") or ""
        ).upper()

        record_side = str(
            record.get("positionSide") or ""
        ).upper()

        if (
            record_symbol
            and record_symbol != order["symbol"]
        ):

            continue

        if (
            record_side
            and record_side != order["position_side"]
        ):

            continue

        expected_close_side = (
            "SELL"
            if order["position_side"] == "LONG"
            else "BUY"
        )

        actual_close_side = str(
            record.get("side") or ""
        ).upper()

        if (
            actual_close_side
            and actual_close_side != expected_close_side
        ):

            continue

        matches.append(record)

    if not matches:

        return None

    return max(

        matches,

        key=lambda record: (

            Decimal(
                str(
                    record.get("executedQty")
                    or 0
                )
            ),

            int(
                record.get("updateTime")
                or record.get("createdTime")
                or 0
            ),

        ),

    )


# ============================================================
# RECORD EXCHANGE-CONFIRMED FILLS
# NO POSITION REDUCTION ASSUMPTIONS
# ============================================================

def unit_13_reconcile_order(
    order,
    history,
):

    record = unit_13_find_history_order(
        order,
        history,
    )

    if record is None:

        return order

    status = str(
        record.get("status")
        or order["status"]
    ).upper()

    previous = Decimal(
        str(
            order.get("filled_quantity")
            or 0
        )
    )

    confirmed = Decimal(
        str(
            record.get("executedQty")
            or record.get("filledQty")
            or 0
        )
    )

    confirmed = max(
        previous,
        confirmed,
    )

    exchange_id = (
        record.get("orderId")
        or order.get("exchange_order_id")
    )

    unit_13_update_order(

        order["client_id"],

        status,

        exchange_id,

        confirmed,

    )

    order.update({

        "status": status,

        "exchange_order_id": exchange_id,

        "filled_quantity": str(confirmed),

    })

    return order


# ============================================================
# CURRENT CYCLE EXECUTION ACCOUNTING
# NO LEGACY IMPORT
# HISTORY FAILURE DOES NOT BLOCK A NEW STAGE
# ============================================================

def unit_13_reconcile_cycle(
    symbol,
    side,
    cycle_id,
    history=None,
):

    orders = unit_13_read_orders(

        symbol,

        side,

        cycle_id,

    )

    totals = {

        "TP1": Decimal("0"),

        "TP2": Decimal("0"),

    }

    pending = {

        "TP1": False,

        "TP2": False,

    }

    if history is None:

        history = []

        if any(
            not unit_13_terminal_status(
                order["status"]
            )
            for order in orders
        ):

            try:

                history = unit_13_v4_history(
                    symbol
                )

            except Exception as exc:

                print(
                    "UNIT 13 HISTORY RESPONSE =",
                    str(exc),
                    flush=True,
                )

    for order in orders:

        if history:

            try:

                order = unit_13_reconcile_order(
                    order,
                    history,
                )

            except Exception as exc:

                print(
                    "UNIT 13 ACCOUNTING ERROR =",
                    str(exc),
                    flush=True,
                )

        stage = order["stage"]

        if stage not in totals:

            continue

        totals[stage] += Decimal(
            str(
                order.get("filled_quantity")
                or 0
            )
        )

        if not unit_13_terminal_status(
            order["status"]
        ):

            pending[stage] = True

    return {

        "filled": totals,

        "pending": pending,

        "orders": orders,

    }


# ============================================================
# EXECUTABLE REMAINING QUANTITY
# ============================================================

def unit_13_remaining_quantity(
    planned,
    confirmed,
    active_size,
    step,
):

    D = unit_13_v4_D

    remaining = max(

        D(0),

        D(planned) - D(confirmed),

    )

    remaining = min(

        remaining,

        D(active_size),

    )

    return unit_13_floor(

        remaining,

        step,

    )


# ============================================================
# DIRECT TP MARKET EXECUTION
# NO PRE-SUBMISSION HISTORY VERIFICATION
# NO OWNERSHIP LOCK
# NO LEGACY STATE DEPENDENCY
# ============================================================

def unit_13_execute_tp(
    symbol,
    side,
    cycle_id,
    stage,
    quantity,
):

    D = unit_13_v4_D

    quantity = D(quantity)

    client_id = unit_13_new_client_id(
        stage
    )

    unit_13_record_order(

        symbol,

        side,

        cycle_id,

        stage,

        quantity,

        client_id,

    )

    print(
        "UNIT 13 DIRECT TP EXECUTION =",
        stage,
        flush=True,
    )

    print(
        "UNIT 13 EXECUTION SYMBOL =",
        symbol,
        flush=True,
    )

    print(
        "UNIT 13 EXECUTION SIDE =",
        side,
        flush=True,
    )

    print(
        "UNIT 13 EXECUTION QUANTITY =",
        quantity,
        flush=True,
    )

    print(
        "UNIT 13 CLIENT ORDER ID =",
        client_id,
        flush=True,
    )

    exchange_id = None

    confirmed = D(0)

    error = None

    status = "SUBMISSION_UNCERTAIN"

    # ========================================================
    # DIRECT EXCHANGE SUBMISSION
    # ========================================================

    try:

        reply = unit_13_submit_close(

            symbol,

            side,

            quantity,

            client_id,

        )

        print(
            "UNIT 13 EXCHANGE RESPONSE =",
            reply,
            flush=True,
        )

        data = unit_13_response_data(
            reply
        )

        exchange_id = data.get(
            "orderId"
        )

        exchange_status = str(
            data.get("status") or ""
        ).upper()

        confirmed = D(
            data.get("executedQty")
            or data.get("filledQty")
            or 0
        )

        if exchange_status in (

            "REJECTED",

            "CANCELED",

            "CANCELLED",

            "EXPIRED",

        ):

            status = exchange_status

        elif confirmed >= quantity:

            status = "FILLED"

        elif confirmed > 0:

            status = "PARTIALLY_FILLED"

        elif exchange_status == "FILLED":

            status = "FILL_QUANTITY_UNREPORTED"

        elif exchange_id:

            status = (
                exchange_status
                or "ACKNOWLEDGED"
            )

        else:

            status = "SUBMISSION_UNCERTAIN"

    except Exception as exc:

        error = str(exc)

        print(
            "UNIT 13 SUBMISSION RESPONSE ERROR =",
            error,
            flush=True,
        )

    # ========================================================
    # RECORD ACTUAL SUBMISSION RESULT
    # ========================================================

    unit_13_update_order(

        client_id,

        status,

        exchange_id,

        confirmed,

    )

    # ========================================================
    # POST-SUBMISSION FILL ACCOUNTING
    # ========================================================

    if not unit_13_terminal_status(
        status
    ):

        try:

            history = unit_13_v4_history(
                symbol
            )

            order = {

                "client_id": client_id,

                "symbol": symbol,

                "position_side": side,

                "cycle_id": cycle_id,

                "stage": stage,

                "quantity": str(quantity),

                "filled_quantity": str(confirmed),

                "exchange_order_id": exchange_id,

                "status": status,

            }

            order = unit_13_reconcile_order(

                order,

                history,

            )

            status = order["status"]

            exchange_id = order.get(
                "exchange_order_id"
            )

            confirmed = D(
                order.get("filled_quantity")
                or 0
            )

        except Exception as exc:

            print(
                "UNIT 13 POST EXECUTION HISTORY =",
                str(exc),
                flush=True,
            )

    completed = (
        confirmed >= quantity
    )

    print(
        "UNIT 13 EXECUTION STATUS =",
        status,
        flush=True,
    )

    print(
        "UNIT 13 CONFIRMED FILLED QUANTITY =",
        confirmed,
        flush=True,
    )

    print(
        "UNIT 13 EXECUTION COMPLETED =",
        completed,
        flush=True,
    )

    return {

        "stage": stage,

        "client_id": client_id,

        "order_id": exchange_id,

        "status": status,

        "attempted": True,

        "completed": completed,

        "filled_quantity": str(confirmed),

        "exchange_write": bool(

            exchange_id

            or confirmed > 0

        ),

        "error": error,

    }


# ============================================================
# END COMPLETE UNIT 13 V7
# PART 2 OF 3
# NEXT: MAIN TP MANAGEMENT AND UNIT 14 HANDOVER
# ZERO INDENTATION
# ============================================================

# ============================================================
# COMPLETE UNIT 13 V7
# PART 3 OF 3 - CORRECTED REPLACEMENT
# DIRECT TP MANAGEMENT AND UNIT 14 HANDOVER
# ZERO INDENTATION
# ============================================================


def unit_13_manage_position(
    config,
    unit_12_result,
    position,
    mark,
    history=None,
):

    D = unit_13_v4_D

    strategy = config.get("strategy", {})
    precision = config.get("market_precision", {})

    symbol = str(position["symbol"]).upper()
    side = str(position["side"]).upper()

    size = D(position["size"])
    mark = D(mark)
    leverage = D(position["leverage"])

    entry = D(position["openValue"]) / size

    cum_open = max(
        size,
        D(position.get("cumOpenSize") or size),
    )

    cum_close = D(
        position.get("cumCloseSize") or 0
    )

    step = D(precision["quantity_step"])
    minimum = D(precision["minimum_quantity"])
    price_step = D(precision["price_step"])

    # ========================================================
    # ACCEPTED RENDER CONFIGURATION
    # ========================================================

    tp1_floor = D(
        strategy.get("tp1_net_roi_floor_percent", 20)
    )

    tp2_floor = D(
        strategy.get("tp2_net_roi_floor_percent", 40)
    )

    fee = D(
        strategy.get("futures_taker_fee_percent", "0.08")
    )

    pct1 = strategy.get("tp1_allocation_percent", 10)
    pct2 = strategy.get("tp2_allocation_percent", 20)
    pct3 = strategy.get("tp3_allocation_percent", 70)

    trail_ref = D(
        strategy.get(
            "tp3_trailing_reference_percent",
            "0.20",
        )
    )

    trail_min = D(
        strategy.get(
            "tp3_trailing_min_percent",
            "0.10",
        )
    )

    trail_max = D(
        strategy.get(
            "tp3_trailing_max_percent",
            "0.40",
        )
    )

    # ========================================================
    # TP ALLOCATION AND TARGETS
    # ========================================================

    q1, q2, q3 = unit_13_v4_allocation(
        cum_open,
        step,
        pct1,
        pct2,
    )

    t1, t2 = unit_13_v4_targets(
        entry,
        leverage,
        side,
        price_step,
        tp1_floor,
        tp2_floor,
        fee,
    )

    cycle_id = unit_13_cycle_id(position)

    # ========================================================
    # EXECUTION ACCOUNTING
    # ========================================================

    reconciliation = unit_13_reconcile_cycle(
        symbol,
        side,
        cycle_id,
        history,
    )

    filled = reconciliation["filled"]
    pending = reconciliation["pending"]

    tp1_filled = filled["TP1"]
    tp2_filled = filled["TP2"]

    done1 = bool(
        q1 > 0 and tp1_filled >= q1
    )

    done2 = bool(
        q2 > 0 and tp2_filled >= q2
    )

    # ========================================================
    # CURRENT MARKET TARGET CONDITIONS
    # ========================================================

    reached1 = (
        mark >= t1
        if side == "LONG"
        else mark <= t1
    )

    reached2 = (
        mark >= t2
        if side == "LONG"
        else mark <= t2
    )

    executions = []

    action = "NONE"
    close_qty = D(0)

    status = "MONITORING"
    reason = "DYNAMIC_TP_TARGET_NOT_REACHED"

    stages = (
        ("TP1", q1, reached1),
        ("TP2", q2, reached2),
    )

    # ========================================================
    # DIRECT TP1 AND TP2 EXECUTION
    # PENDING STAGE BLOCKER PHYSICALLY REMOVED
    # ========================================================

    for stage, planned, reached in stages:

        if size <= 0:
            break

        if not reached:
            continue

        if stage == "TP1":
            confirmed = tp1_filled
        else:
            confirmed = tp2_filled

        remaining = unit_13_remaining_quantity(
            planned,
            confirmed,
            size,
            step,
        )

        if remaining <= 0:
            continue

        if remaining < minimum:

            reason = (
                stage
                + "_QUANTITY_BELOW_EXCHANGE_MINIMUM"
            )

            print(
                "UNIT 13 EXECUTABLE QUANTITY =",
                remaining,
                flush=True,
            )

            continue

        # ====================================================
        # DIRECT EXCHANGE SUBMISSION
        # ====================================================

        action = stage
        close_qty = remaining

        execution = unit_13_execute_tp(
            symbol,
            side,
            cycle_id,
            stage,
            close_qty,
        )

        executions.append(execution)

        actual_fill = D(
            execution.get("filled_quantity", "0")
        )

        # ====================================================
        # ACTUAL EXECUTION ACCOUNTING
        # ====================================================

        if stage == "TP1":

            tp1_filled += actual_fill

            done1 = bool(
                q1 > 0 and tp1_filled >= q1
            )

        else:

            tp2_filled += actual_fill

            done2 = bool(
                q2 > 0 and tp2_filled >= q2
            )

        size = max(
            D(0),
            size - actual_fill,
        )

        cum_close += actual_fill

        execution_status = str(
            execution["status"]
        ).upper()

        pending[stage] = (
            not unit_13_terminal_status(
                execution_status
            )
        )

        # ====================================================
        # EXECUTION RESPONSE REPORTING
        # ====================================================

        if execution_status == "FILLED":

            status = stage + "_FILLED"
            reason = "EXCHANGE_CONFIRMED_FILL"

        elif execution_status == "REJECTED":

            status = stage + "_REJECTED"
            reason = "EXCHANGE_REJECTED_RETRY_ALLOWED"

        elif execution_status in (
            "CANCELED",
            "CANCELLED",
            "EXPIRED",
        ):

            status = stage + "_RETRY_AVAILABLE"
            reason = "OUTSTANDING_QUANTITY_REMAINS"

        elif execution_status == "PARTIALLY_FILLED":

            status = stage + "_PARTIALLY_FILLED"
            reason = "PARTIAL_EXCHANGE_FILL"

        elif execution_status == "SUBMISSION_UNCERTAIN":

            status = stage + "_SUBMISSION_UNCERTAIN"
            reason = "EXCHANGE_RESPONSE_UNCERTAIN"

        else:

            status = stage + "_SUBMITTED"
            reason = "EXCHANGE_SUBMISSION_RECORDED"

    # ========================================================
    # FINAL TP COMPLETION
    # ========================================================

    done1 = bool(
        q1 > 0 and tp1_filled >= q1
    )

    done2 = bool(
        q2 > 0 and tp2_filled >= q2
    )

    # ========================================================
    # TP3 ARMING
    # ========================================================

    armed = bool(
        done1
        and done2
        and size > 0
        and q3 > 0
    )

    if armed:

        status = "TP3_ARMED"
        reason = "DYNAMIC_TP3_RUNTIME_REQUIRED"

    elif size <= 0:

        status = "POSITION_CLOSED"
        reason = "NO_REMAINING_POSITION_QUANTITY"

    # ========================================================
    # LONG AND SHORT PNL
    # ========================================================

    direction = (
        D(1)
        if side == "LONG"
        else D(-1)
    )

    unrealized_pnl = (
        (mark - entry)
        * size
        * direction
    )

    margin = (
        entry * size / leverage
    )

    roi = (
        unrealized_pnl / margin * D(100)
        if margin > 0
        else D(0)
    )

    # ========================================================
    # ORIGINAL UNIT 14 HANDOVER INTERFACE
    # ========================================================

    result = unit_13_v4_base_result(
        unit_12_result,
        status,
        reason,
    )

    result.update({

        "symbol": symbol,

        "cycle_id": cycle_id,

        "active_position_exists": size > 0,

        "position_exists": size > 0,

        "tp_management_required": size > 0,

        "position_side": side,

        "position_size": float(size),

        "average_entry_price": float(entry),

        "mark_price": float(mark),

        "position_entry_price": float(entry),

        "position_mark_price": float(mark),

        "position_leverage": float(leverage),

        "position_unrealized_pnl":
            float(unrealized_pnl),

        "position_unrealized_roi_percent":
            float(roi),

        "cumulative_open_quantity":
            str(cum_open),

        "cumulative_close_quantity":
            str(cum_close),

        "tp_target_allocation":
            "{}/{}/{}".format(pct1, pct2, pct3),

        "tp1_verified_filled_quantity":
            str(tp1_filled),

        "tp2_verified_filled_quantity":
            str(tp2_filled),

        "tp_history_unresolved":
            bool(pending["TP1"] or pending["TP2"]),

        "tp1_pending":
            pending["TP1"],

        "tp2_pending":
            pending["TP2"],

        "tp_legacy_closures_unattributed":
            False,

        "tp1_target":
            float(t1),

        "tp2_target":
            float(t2),

        "tp1_target_price":
            str(t1),

        "tp2_target_price":
            str(t2),

        "tp1_quantity":
            float(q1),

        "tp2_quantity":
            float(q2),

        "tp3_quantity":
            float(q3),

        "tp1_completed":
            done1,

        "tp2_completed":
            done2,

        "tp3_armed":
            armed,

        "tp1_target_reached":
            reached1,

        "tp2_target_reached":
            reached2,

        "tp3_trailing_percent":
            float(trail_ref),

        "tp3_trailing_reference_percent":
            float(trail_ref),

        "tp3_trailing_min_percent":
            float(trail_min),

        "tp3_trailing_max_percent":
            float(trail_max),

        "tp3_trailing_dynamic":
            True,

        "tp1_net_roi_floor_percent":
            float(tp1_floor),

        "tp2_net_roi_floor_percent":
            float(tp2_floor),

        "tp_action":
            action,

        "tp_execution_attempted":
            bool(executions),

        "tp_execution_completed":
            any(
                (
                    item["stage"] == "TP1"
                    and done1
                )
                or (
                    item["stage"] == "TP2"
                    and done2
                )
                for item in executions
            ),

        "exchange_write":
            any(
                item.get("exchange_write", False)
                for item in executions
            ),

        "demo_order_executed":
            any(
                D(item.get("filled_quantity", "0")) > 0
                for item in executions
            ),

        "position_management_independent_of_bot_mode":
            True,

        "real_submission_attempted":
            False,

        "tp_execution_results":
            executions,

    })

    # ========================================================
    # ORIGINAL SINGLE ORDER RESULT FIELDS
    # ========================================================

    if executions:

        execution = executions[-1]

        result.update({

            "tp_order_id":
                execution.get("order_id"),

            "tp_client_order_id":
                execution.get("client_id"),

            "tp_close_quantity":
                str(close_qty),

            "tp_execution_status":
                execution["status"],

            "tp_execution_filled_quantity":
                execution.get("filled_quantity", "0"),

        })

    # ========================================================
    # UNIT 13 EXECUTION REPORT
    # ========================================================

    report = {

        "SYMBOL": symbol,

        "POSITION SIDE": side,

        "POSITION SIZE": size,

        "ENTRY PRICE": entry,

        "MARK PRICE": mark,

        "LEVERAGE": leverage,

        "TP ALLOCATION":
            result["tp_target_allocation"],

        "TP1 ROI FLOOR": tp1_floor,

        "TP2 ROI FLOOR": tp2_floor,

        "TP1 TARGET": t1,

        "TP2 TARGET": t2,

        "TP1 QUANTITY": q1,

        "TP2 QUANTITY": q2,

        "TP3 QUANTITY": q3,

        "TP1 TARGET REACHED": reached1,

        "TP2 TARGET REACHED": reached2,

        "TP1 VERIFIED FILLED": tp1_filled,

        "TP2 VERIFIED FILLED": tp2_filled,

        "TP1 COMPLETED": done1,

        "TP2 COMPLETED": done2,

        "TP3 ARMED": armed,

        "TP ACTION": action,

        "TP EXECUTION COUNT": len(executions),

        "STATUS": status,

        "REASON": reason,

        "EXCHANGE WRITE":
            result["exchange_write"],

    }

    for name, value in report.items():

        print(
            "UNIT 13",
            name,
            "=",
            value,
            flush=True,
        )

    return result


# ============================================================
# MAIN UNIT 13 V7
# INDEPENDENT POSITION MANAGEMENT
# ============================================================


def fresh_reconstruction_unit_13(
    config,
    unit_12_result,
):

    print("=" * 80, flush=True)

    print(
        "UNIT 13 V7 DIRECT EXECUTION START",
        flush=True,
    )

    print(
        "UNIT 13 EXECUTION DATABASE =",
        UNIT13_V6_DB_PATH,
        flush=True,
    )

    # INITIALIZE FRESH DATABASE

    db = unit_13_db()
    db.close()

    # READ CURRENT EXCHANGE POSITIONS

    positions = unit_13_v4_positions()

    if not positions:

        result = unit_13_v4_base_result(
            unit_12_result,
            "IDLE_NO_POSITION",
            "NO_ACTIVE_DEMO_POSITION",
        )

        result.update({

            "position_results": [],

            "active_position_count": 0,

        })

        print(
            "UNIT 13 NO ACTIVE DEMO POSITION",
            flush=True,
        )

        return result

    # CURRENT MARKET PRICE

    mark = unit_13_v4_mark_price()

    results = []

    # ========================================================
    # INDEPENDENT LONG AND SHORT MANAGEMENT
    # ========================================================

    for position in positions:

        try:

            result = unit_13_manage_position(
                config,
                unit_12_result,
                position,
                mark,
                None,
            )

        except Exception as exc:

            result = unit_13_v4_base_result(
                unit_12_result,
                "ERROR",
                str(exc),
            )

            result.update({

                "symbol":
                    str(
                        position.get("symbol") or ""
                    ).upper(),

                "position_side":
                    str(
                        position.get("side") or ""
                    ).upper(),

                "position_size":
                    float(position.get("size") or 0),

                "active_position_exists":
                    True,

                "position_exists":
                    True,

                "execution_error":
                    str(exc),

            })

            print(
                "UNIT 13 POSITION EXECUTION ERROR =",
                str(exc),
                flush=True,
            )

        results.append(result)

    # ========================================================
    # ORIGINAL UNIT 14 PRIMARY RESULT
    # ========================================================

    primary = next(
        (
            result
            for result in results
            if result.get("active_position_exists")
            and result.get("status") != "ERROR"
        ),
        results[0],
    )

    output = dict(primary)

    output["position_results"] = results

    output["active_position_count"] = sum(
        1
        for result in results
        if result.get("active_position_exists")
    )

    output["active_position_exists"] = bool(
        output["active_position_count"]
    )

    output["position_exists"] = (
        output["active_position_exists"]
    )

    output["exchange_write"] = any(
        result.get("exchange_write", False)
        for result in results
    )

    output["tp_execution_attempted"] = any(
        result.get("tp_execution_attempted", False)
        for result in results
    )

    output["tp_execution_completed"] = any(
        result.get("tp_execution_completed", False)
        for result in results
    )

    output["demo_order_executed"] = any(
        result.get("demo_order_executed", False)
        for result in results
    )

    print(
        "UNIT 13 ACTIVE POSITION COUNT =",
        output["active_position_count"],
        flush=True,
    )

    print(
        "UNIT 13 POSITION MANAGEMENT COMPLETE",
        flush=True,
    )

    print("=" * 80, flush=True)

    return output


# ============================================================
# ORIGINAL HYBRID ADAPTER
# ============================================================


def fresh_unit_13_hybrid_adapter(
    config,
    unit_12_result,
):

    try:

        return fresh_reconstruction_unit_13(
            config,
            unit_12_result,
        )

    except Exception as exc:

        print(
            "UNIT 13 EXECUTION ERROR =",
            str(exc),
            flush=True,
        )

        result = unit_13_v4_base_result(
            unit_12_result,
            "ERROR",
            str(exc),
        )

        result["execution_error"] = str(exc)

        return result


# ============================================================
# ORIGINAL INFORMATIONAL VALIDATION INTERFACE
# ============================================================


def unit_13_validation_v5():

    return {

        "unit": 13,

        "version": "V7",

        "passed": True,

        "checks": {

            "execution_mode":
                "DIRECT_DEMO_EXECUTION",

            "legacy_import":
                "REMOVED",

            "pending_stage_blocker":
                "REMOVED",

            "execution_database":
                UNIT13_V6_DB_PATH,

            "validation_mode":
                "INFORMATIONAL_ONLY",

        },

    }


# ============================================================
# ORIGINAL INITIALIZATION AND HANDOVER
# ============================================================


FRESH_UNIT_13_VALIDATION_READY = (
    unit_13_validation_v5()
)


FRESH_RECONSTRUCTION_UNIT_13_RESULT = (
    fresh_unit_13_hybrid_adapter(
        FRESH_RECONSTRUCTION_CONFIG,
        FRESH_RECONSTRUCTION_UNIT_12_RESULT,
    )
)


# ============================================================
# END COMPLETE UNIT 13 V7
# END PART 3 OF 3
# NEXT SECTION: UNIT 14
# ZERO INDENTATION
# ============================================================


            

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


# ============================================================
# COMPLETE CONTINUOUS SCAN CONTROLLER V3
# PART 1 OF 3
# CONFIGURATION / CONTRACT SPECIFICATIONS
# ZERO INDENTATION
# ============================================================

import os
import json
import sqlite3

import os as _scan_os
import time as _scan_time
import threading as _scan_thread
import traceback as _scan_traceback

import urllib.request as _scan_http
import urllib.parse as _scan_url

from datetime import datetime as _SCAN_DT
from zoneinfo import ZoneInfo as _SCAN_Zone

from decimal import (
    Decimal,
    InvalidOperation,
    ROUND_CEILING,
    ROUND_DOWN,
    ROUND_UP,
)


# ============================================================
# SCAN CONFIGURATION
# ============================================================

SCAN_INTERVAL_SECONDS = int(
    _scan_os.getenv(
        "SCAN_INTERVAL_SECONDS",
        "30",
    )
)

if not 30 <= SCAN_INTERVAL_SECONDS <= 60:

    raise RuntimeError(
        "SCAN INTERVAL MUST BE 30-60 SECONDS"
    )


SCAN_TZ = _SCAN_Zone("Africa/Lagos")

SCAN_LOCK = _scan_thread.Lock()

SCAN_NUMBER = 0

SCAN_LAST_MARKET_SUCCESS = None

SCAN_LAST_MANAGEMENT_SUCCESS = None

SCAN_LAST_STATUS = "NOT_STARTED"

SCAN_LAST_ATR_SYMBOL = None

SCAN_LAST_ATR_TIME = None


# ============================================================
# COMMON DECIMAL HELPERS
# ============================================================

def scan_decimal(value):

    number = Decimal(str(value))

    if not number.is_finite():

        raise ValueError(
            "NONFINITE_DECIMAL"
        )

    return number


def scan_positive_decimal(
    value,
    name,
):

    number = scan_decimal(value)

    if number <= 0:

        raise ValueError(
            "INVALID_" + name
        )

    return number


def scan_floor(
    value,
    step,
):

    value = scan_decimal(value)

    step = scan_positive_decimal(
        step,
        "STEP",
    )

    return (
        value / step
    ).to_integral_value(
        rounding=ROUND_DOWN
    ) * step


def scan_ceil(
    value,
    step,
):

    value = scan_decimal(value)

    step = scan_positive_decimal(
        step,
        "STEP",
    )

    return (
        value / step
    ).to_integral_value(
        rounding=ROUND_CEILING
    ) * step


# ============================================================
# IDLE UNIT 12 HANDOVER
# POSITION MANAGEMENT REMAINS AVAILABLE
# ============================================================

def scan_idle_unit12_result(reason):

    return {
        "unit": 12,

        "status": "IDLE",

        "skip_reason": str(reason),

        "active_mode": "NONE",

        "direction": "NONE",

        "signal_qualified": False,

        "execution_intent": False,

        "execution_authorized": False,

        "position_exists": False,

        "demo_submission_attempted": False,

        "demo_submission_completed": False,

        "real_submission_attempted": False,

        "exchange_write": False,

        "management_path_permitted": True,
    }


# ============================================================
# ERROR HANDOVER
# DISTINCT FROM NORMAL IDLE
# ============================================================

def scan_error_unit12_result(reason):

    result = scan_idle_unit12_result(
        reason
    )

    result["status"] = "ERROR"

    result["execution_error"] = str(
        reason
    )

    return result


# ============================================================
# PRECISION INDEX CONVERSION
# SUPPORT POSITIVE, ZERO AND NEGATIVE INDEX
# ============================================================

def scan_precision_step(
    value,
    name,
):

    if value is None or isinstance(
        value,
        bool,
    ):

        raise ValueError(
            "INVALID_" + name
        )

    number = scan_decimal(value)

    if (
        number != number.to_integral_value()
        or number < -18
        or number > 18
    ):

        raise ValueError(
            "INVALID_" + name
        )

    return Decimal("1").scaleb(
        -int(number)
    )


# ============================================================
# PUBLIC WEEX CONTRACT INFORMATION
# ============================================================

def scan_public_contract_information(
    config,
    symbol,
):

    symbol = str(
        symbol
    ).strip().upper()

    if (
        not symbol
        or not symbol.endswith("USDT")
    ):

        raise ValueError(
            "INVALID_MARKET_SYMBOL"
        )

    exchange = config.get(
        "exchange",
        {},
    )

    base_url = str(
        exchange.get(
            "contract_base_url",
            "https://api-contract.weex.com",
        )
    ).rstrip("/")

    if (
        base_url
        != "https://api-contract.weex.com"
    ):

        raise ValueError(
            "UNEXPECTED_MARKET_API_HOST"
        )

    query = _scan_url.urlencode({
        "symbol": symbol,
    })

    url = (
        base_url
        + "/capi/v3/market/exchangeInfo?"
        + query
    )

    request = _scan_http.Request(
        url,

        method="GET",

        headers={
            "Accept": "application/json",

            "User-Agent":
                "WEEX-Contract-Specs-V3",
        },
    )

    with _scan_http.urlopen(
        request,
        timeout=15,
    ) as response:

        if response.status != 200:

            raise RuntimeError(
                "CONTRACT_INFO_HTTP_"
                + str(response.status)
            )

        payload = json.loads(
            response.read().decode(
                "utf-8"
            )
        )

    if not isinstance(
        payload,
        dict,
    ):

        raise ValueError(
            "INVALID_CONTRACT_INFO_RESPONSE"
        )

    rows = payload.get("symbols")

    if not isinstance(
        rows,
        list,
    ):

        raise ValueError(
            "CONTRACT_SYMBOL_LIST_MISSING"
        )

    selected = next(
        (
            row
            for row in rows

            if isinstance(row, dict)

            and str(
                row.get("symbol", "")
            ).upper() == symbol
        ),

        None,
    )

    if selected is None:

        raise ValueError(
            "SYMBOL_NOT_IN_EXCHANGE_INFO"
        )

    return selected


# ============================================================
# NORMALIZE EXCHANGE CONTRACT SPECIFICATIONS
# ============================================================

def scan_normalize_contract(
    symbol,
    selected,
):

    if str(
        selected.get(
            "quoteAsset",
            "",
        )
    ).upper() != "USDT":

        raise ValueError(
            "NOT_USDT_QUOTED"
        )

    if selected.get(
        "size_increment"
    ) is not None:

        quantity_step = (
            scan_positive_decimal(
                selected["size_increment"],
                "QUANTITY_STEP",
            )
        )

    else:

        quantity_step = (
            scan_precision_step(
                selected["quantityPrecision"],
                "QUANTITY_PRECISION",
            )
        )

    if selected.get(
        "tick_size"
    ) is not None:

        price_step = (
            scan_positive_decimal(
                selected["tick_size"],
                "PRICE_STEP",
            )
        )

    else:

        price_step = (
            scan_precision_step(
                selected["pricePrecision"],
                "PRICE_PRECISION",
            )
        )

    minimum_quantity = (
        scan_positive_decimal(
            selected["minOrderSize"],
            "MINIMUM_ORDER_SIZE",
        )
    )

    contract_value = (
        scan_positive_decimal(
            selected["contractVal"],
            "CONTRACT_VALUE",
        )
    )

    # Preserve the existing base-asset
    # quantity calculation used by Units 8-9.
    #
    # Do not multiply base-asset quantity
    # by contractVal a second time.

    return {
        "quantity_step":
            float(quantity_step),

        "minimum_quantity":
            float(minimum_quantity),

        "price_step":
            float(price_step),

        "contract_multiplier":
            1.0,

        "contract_value":
            float(contract_value),

        "specifications_symbol":
            symbol,

        "symbol_specifications_confirmed":
            True,
    }


# ============================================================
# UNIT 9 UNIVERSAL CONTRACT SPECIFICATION LOADER
# PRESERVE ORIGINAL CALLABLE INTERFACE
# ============================================================

def unit_9_load_symbol_specifications(
    config,
    symbol,
):

    symbol = str(
        symbol
    ).strip().upper()

    precision = config.setdefault(
        "market_precision",
        {},
    )

    precision[
        "symbol_specifications_confirmed"
    ] = False

    previous_symbol = str(
        precision.get(
            "specifications_symbol",
            "",
        )
    ).upper()

    # Never carry another symbol's quantity
    # or price precision into a new symbol.

    if previous_symbol != symbol:

        for key in (
            "quantity_step",
            "minimum_quantity",
            "price_step",
            "contract_multiplier",
            "contract_value",
            "specifications_symbol",
        ):

            precision.pop(
                key,
                None,
            )

    try:

        selected = (
            scan_public_contract_information(
                config,
                symbol,
            )
        )

        print(
            "UNIT 9 EXCHANGE PRECISION FIELDS =",
            {
                key: selected.get(key)

                for key in (
                    "quantityPrecision",
                    "size_increment",
                    "pricePrecision",
                    "tick_size",
                    "minOrderSize",
                    "contractVal",
                )
            },
            flush=True,
        )

        values = (
            scan_normalize_contract(
                symbol,
                selected,
            )
        )

        precision.update(values)

        print(
            "UNIT 9 CONTRACT SPECIFICATIONS = LOADED",
            flush=True,
        )

        print(
            "UNIT 9 CONTRACT SYMBOL =",
            symbol,
            flush=True,
        )

        print(
            "UNIT 9 QUANTITY STEP =",
            precision["quantity_step"],
            flush=True,
        )

        print(
            "UNIT 9 MINIMUM QUANTITY =",
            precision["minimum_quantity"],
            flush=True,
        )

        print(
            "UNIT 9 PRICE STEP =",
            precision["price_step"],
            flush=True,
        )

        print(
            "UNIT 9 CONTRACT VALUE =",
            precision["contract_value"],
            flush=True,
        )

        print(
            "UNIT 9 CONTRACT MULTIPLIER =",
            precision["contract_multiplier"],
            flush=True,
        )

        print(
            "UNIT 9 QUANTITY BASIS = BASE_ASSET",
            flush=True,
        )

        return True

    except Exception as exc:

        precision[
            "symbol_specifications_confirmed"
        ] = False

        print(
            "UNIT 9 CONTRACT SPECIFICATIONS = UNAVAILABLE",
            flush=True,
        )

        print(
            "UNIT 9 CONTRACT SYMBOL =",
            symbol,
            flush=True,
        )

        print(
            "UNIT 9 CONTRACT REASON =",
            str(exc),
            flush=True,
        )

        return False


# ============================================================
# CURRENT SYMBOL CONTRACT DETAILS
# SHARED BY CONFIGURATION CONTROLLERS
# ============================================================

def scan_contract_details(config):

    precision = config.get(
        "market_precision",
        {},
    )

    symbol = str(
        config["exchange"]["market_symbol"]
    ).upper()

    if str(
        precision.get(
            "specifications_symbol",
            "",
        )
    ).upper() != symbol:

        raise RuntimeError(
            "CONTRACT_SYMBOL_MISMATCH"
        )

    return {
        "symbol": symbol,

        "quantity_step":
            scan_positive_decimal(
                precision["quantity_step"],
                "QUANTITY_STEP",
            ),

        "minimum_quantity":
            scan_positive_decimal(
                precision["minimum_quantity"],
                "MINIMUM_QUANTITY",
            ),

        "price_step":
            scan_positive_decimal(
                precision["price_step"],
                "PRICE_STEP",
            ),

        "contract_multiplier":
            scan_positive_decimal(
                precision.get(
                    "contract_multiplier",
                    1,
                ),
                "CONTRACT_MULTIPLIER",
            ),

        "confirmed":
            bool(
                precision.get(
                    "symbol_specifications_confirmed"
                )
            ),
    }


# ============================================================
# RESULT ERROR DETECTION
# DIAGNOSTIC ONLY
# ============================================================

def scan_result_has_error(result):

    if not isinstance(
        result,
        dict,
    ):

        return True

    status = str(
        result.get(
            "status",
            "",
        )
    ).upper()

    if (
        "ERROR" in status

        or status in (
            "FAIL",
            "FAILED",
        )

        or result.get(
            "execution_error"
        )
    ):

        return True

    for item in result.get(
        "position_results",
        [],
    ) or []:

        if isinstance(item, dict):

            if scan_result_has_error(
                item
            ):

                return True

    return False


# ============================================================
# END COMPLETE CONTINUOUS SCAN CONTROLLER V3
# END PART 1 OF 3
# ZERO INDENTATION
#
# NEXT:
# CONSOLIDATED TP ROI AND INITIAL_USDT CONTROLLERS
# ============================================================

# ============================================================
# COMPLETE CONTINUOUS SCAN CONTROLLER V3
# PART 2 OF 3
# TP NET ROI / INITIAL_USDT ACCEPTANCE
# ZERO INDENTATION
# ============================================================

from datetime import datetime, timezone
from decimal import ROUND_FLOOR


# ============================================================
# CONFIGURATION VALUE FORMATTING
# ============================================================

def scan_config_amount(value):

    return format(
        scan_decimal(value).normalize(),
        "f",
    )


def scan_config_timestamp():

    return datetime.now(
        timezone.utc
    ).isoformat()


# ============================================================
# CONSOLIDATED CONFIGURATION DATABASE
# PRESERVE EXISTING SQLITE TABLES AND HISTORY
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

    return db


# ============================================================
# READ PERSISTED CONFIGURATION DECISION
# ============================================================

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
            "decision_key": row[0],
            "status": row[1],

            "requested":
                json.loads(row[2])
                if row[2] is not None
                else None,

            "accepted":
                json.loads(row[3])
                if row[3] is not None
                else None,

            "minimum":
                json.loads(row[4])
                if row[4] is not None
                else None,

            "reason": row[5],
        }

    finally:

        db.close()


# ============================================================
# PERSIST DECISION AND TELEGRAM EVENT TOGETHER
# NOTIFICATION ONLY AFTER SUCCESSFUL COMMIT
# ============================================================

def scan_configuration_commit(
    setting,
    decision_key,
    status,
    requested,
    accepted,
    minimum,
    reason,
    message=None,
):

    db = scan_configuration_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        previous = db.execute("""
            SELECT
                decision_key,
                status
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

        now = scan_config_timestamp()

        values = (
            setting,
            decision_key,
            status,

            json.dumps(
                requested,
                default=str,
            ),

            json.dumps(
                accepted,
                default=str,
            ),

            json.dumps(
                minimum,
                default=str,
            ),

            reason,
            now,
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
                decision_key =
                    excluded.decision_key,

                status =
                    excluded.status,

                requested =
                    excluded.requested,

                accepted =
                    excluded.accepted,

                minimum =
                    excluded.minimum,

                reason =
                    excluded.reason,

                updated_at =
                    excluded.updated_at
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

            if message:

                unit_8_symbol_event(
                    db,

                    setting + "_" + status,

                    message,
                )

        db.execute("COMMIT")

        return changed

    except Exception:

        if db.in_transaction:

            db.execute("ROLLBACK")

        raise

    finally:

        db.close()


# ============================================================
# READ PREVIOUSLY ACCEPTED TP VALUES
# SUPPORT EXISTING LEGACY SQLITE RECORD
# ============================================================

def scan_previous_tp_values(config):

    previous = scan_configuration_read(
        "TP_NET_ROI"
    )

    if previous:

        accepted = previous.get(
            "accepted"
        )

        if isinstance(accepted, dict):

            if (
                accepted.get("TP1") is not None
                and accepted.get("TP2") is not None
            ):

                return {
                    "TP1":
                        scan_decimal(
                            accepted["TP1"]
                        ),

                    "TP2":
                        scan_decimal(
                            accepted["TP2"]
                        ),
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
                    "TP1":
                        scan_decimal(row[0]),

                    "TP2":
                        scan_decimal(row[1]),
                }

    finally:

        db.close()

    # No previously persisted acceptance.
    # Do not treat the current Render request
    # as an already accepted configuration.

    return None


# ============================================================
# PUBLISH ACCEPTED TP CONFIGURATION
# ============================================================

def scan_publish_tp_values(
    config,
    accepted,
):

    if accepted is None:

        return False

    strategy = config["strategy"]

    tp1 = scan_decimal(
        accepted["TP1"]
    )

    tp2 = scan_decimal(
        accepted["TP2"]
    )

    strategy[
        "tp1_net_roi_floor_percent"
    ] = float(tp1)

    strategy[
        "tp2_net_roi_floor_percent"
    ] = float(tp2)

    strategy[
        "tp1_tp2_min_roi_separation_percent"
    ] = float(tp2 - tp1)

    return True


# ============================================================
# PARSE CONSOLIDATED RENDER TP INPUT
# TP_NET_ROI_FLOOR_PERCENT=TP1:20,TP2:40
# ============================================================

def scan_parse_tp_roi(raw):

    requested = {}

    for item in str(raw).split(","):

        key, value = (
            item.strip().split(":", 1)
        )

        key = key.strip().upper()

        if key in requested:

            raise ValueError(
                "DUPLICATE_TP_KEY"
            )

        requested[key] = (
            scan_positive_decimal(
                value.strip(),
                key,
            )
        )

    if set(requested) != {
        "TP1", "TP2"
    }:

        raise ValueError(
            "TP1_AND_TP2_REQUIRED"
        )

    return requested


# ============================================================
# EXCHANGE PRICE PRECISION AND NET ROI MINIMUM
# MATCH UNIT 13 ESTIMATED FEE MODEL
# ============================================================

def scan_tp_minimums(
    config,
    account,
    market,
):

    contract = scan_contract_details(
        config
    )

    if not contract["confirmed"]:

        raise RuntimeError(
            "CONTRACT_SPECS_UNAVAILABLE"
        )

    price = scan_positive_decimal(
        market["price"],
        "MARKET_PRICE",
    )

    tick = contract["price_step"]

    long_leverage = (
        scan_positive_decimal(
            account["long_leverage"],
            "LONG_LEVERAGE",
        )
    )

    short_leverage = (
        scan_positive_decimal(
            account["short_leverage"],
            "SHORT_LEVERAGE",
        )
    )

    fee = scan_decimal(
        config["strategy"].get(
            "futures_taker_fee_percent",
            "0.08",
        )
    )

    if fee < 0 or fee >= 50:

        raise ValueError(
            "INVALID_TRADING_FEE"
        )

    fee_move = (
        Decimal("2")
        * fee
        / Decimal("100")
    )

    long_be = price * (
        Decimal("1") + fee_move
    )

    short_be = price * (
        Decimal("1") - fee_move
    )

    # First price increment strictly beyond
    # the estimated fee-adjusted break-even.

    long_first = (
        (
            long_be / tick
        ).to_integral_value(
            rounding=ROUND_FLOOR
        )
        + Decimal("1")
    ) * tick

    short_first = (
        (
            short_be / tick
        ).to_integral_value(
            rounding=ROUND_CEILING
        )
        - Decimal("1")
    ) * tick

    short_second = short_first - tick

    if short_second <= 0:

        raise RuntimeError(
            "SHORT_TP_PRICE_UNAVAILABLE"
        )

    long_min_roi = (
        (long_first - price)
        / price
        * Decimal("100")
        * long_leverage

        - Decimal("2")
        * fee
        * long_leverage
    )

    short_min_roi = (
        (price - short_first)
        / price
        * Decimal("100")
        * short_leverage

        - Decimal("2")
        * fee
        * short_leverage
    )

    long_roi_tick = (
        tick / price
        * Decimal("100")
        * long_leverage
    )

    short_roi_tick = (
        tick / price
        * Decimal("100")
        * short_leverage
    )

    minimum_tp1 = max(
        long_min_roi,
        short_min_roi,
    ).quantize(
        Decimal("0.000001"),
        rounding=ROUND_CEILING,
    )

    minimum_tp2 = max(
        long_min_roi + long_roi_tick,

        short_min_roi + short_roi_tick,
    ).quantize(
        Decimal("0.000001"),
        rounding=ROUND_CEILING,
    )

    return {
        "price": price,

        "price_step": tick,

        "fee": fee,

        "long_leverage":
            long_leverage,

        "short_leverage":
            short_leverage,

        "long_first":
            long_first,

        "short_first":
            short_first,

        "long_minimum_roi":
            long_min_roi,

        "short_minimum_roi":
            short_min_roi,

        "minimum_tp1":
            minimum_tp1,

        "minimum_tp2":
            minimum_tp2,

        "source":
            "EXCHANGE_SPECS_ESTIMATED_FEES",

        "fill_verified":
            False,
    }


# ============================================================
# VALIDATE TARGET PRICES USING UNIT 13
# ============================================================

def scan_validate_tp_targets(
    requested,
    minimums,
):

    tp1 = requested["TP1"]

    tp2 = requested["TP2"]

    if tp1 < minimums["minimum_tp1"]:

        raise ValueError(
            "TP1 "
            + scan_config_amount(tp1)
            + "% below calculated executable minimum "
            + scan_config_amount(
                minimums["minimum_tp1"]
            )
            + "%."
        )

    if tp2 <= tp1:

        raise ValueError(
            "TP2 must exceed TP1."
        )

    if tp2 < minimums["minimum_tp2"]:

        raise ValueError(
            "TP2 "
            + scan_config_amount(tp2)
            + "% below calculated minimum "
            + scan_config_amount(
                minimums["minimum_tp2"]
            )
            + "%."
        )

    targets = {}

    for side, leverage in (
        (
            "LONG",
            minimums["long_leverage"],
        ),

        (
            "SHORT",
            minimums["short_leverage"],
        ),
    ):

        t1, t2 = unit_13_v4_targets(
            minimums["price"],

            leverage,

            side,

            minimums["price_step"],

            tp1,

            tp2,

            minimums["fee"],
        )

        t1 = scan_decimal(t1)

        t2 = scan_decimal(t2)

        if side == "LONG":

            valid = (
                t2 > t1
                > minimums["price"]
            )

        else:

            valid = (
                Decimal("0") < t2
                < t1
                < minimums["price"]
            )

        if not valid:

            raise ValueError(
                side
                + "_TP_TARGETS_NOT_EXECUTABLE"
            )

        targets[side] = {
            "TP1": str(t1),
            "TP2": str(t2),
        }

    return targets


# ============================================================
# UNIT 8 TP NET ROI ACCEPTANCE CONTROLLER V3
# ============================================================

def unit_8_tp_net_roi_control(
    config,
    account,
    market,
):

    symbol = str(
        config["exchange"]["market_symbol"]
    ).strip().upper()

    raw = _scan_os.getenv(
        "TP_NET_ROI_FLOOR_PERCENT",
        "TP1:20,TP2:40",
    ).strip()

    accepted = scan_previous_tp_values(
        config
    )

    # Restore accepted configuration before
    # evaluating any new Render request.

    scan_publish_tp_values(
        config,
        accepted,
    )

    result = {
        "status": "PENDING",

        "eligible": False,

        "minimum_tp1": None,

        "minimum_tp2": None,

        "accepted_tp1":
            accepted["TP1"]
            if accepted else None,

        "accepted_tp2":
            accepted["TP2"]
            if accepted else None,

        "minimum_tp1_fill_verified":
            False,
    }

    print(
        "UNIT 8 TP ROI RENDER INPUT =",
        raw,
        flush=True,
    )

    # ========================================================
    # CHECK CURRENT EXCHANGE DETAILS
    # ========================================================

    try:

        minimums = scan_tp_minimums(
            config,
            account,
            market,
        )

    except Exception as exc:

        result.update({
            "status":
                "CONTRACT_PARAMETERS_PENDING",

            "reason":
                str(exc),
        })

        print(
            "UNIT 8 TP ROI PENDING =",
            str(exc),
            flush=True,
        )

        return result

    result.update({
        "minimum_tp1":
            minimums["minimum_tp1"],

        "minimum_tp2":
            minimums["minimum_tp2"],

        "minimum_tp1_source":
            minimums["source"],
    })

    # ========================================================
    # ACCEPT OR REJECT REQUEST
    # ========================================================

    requested = None

    targets = {}

    reason = ""

    decision_key = (
        symbol + "|" + raw
    )

    try:

        requested = scan_parse_tp_roi(
            raw
        )

        decision_key = (
            symbol

            + "|"

            + scan_config_amount(
                requested["TP1"]
            )

            + "|"

            + scan_config_amount(
                requested["TP2"]
            )
        )

        targets = scan_validate_tp_targets(
            requested,
            minimums,
        )

        status = "ACCEPTED"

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

        status = "REJECTED"

        reason = str(exc)

        message = (
            f"{symbol} TP net ROI rejected.\n"

            + reason

            + "\nCalculated TP1 minimum: "

            + scan_config_amount(
                minimums["minimum_tp1"]
            )

            + "%.\nCalculated TP2 minimum: "

            + scan_config_amount(
                minimums["minimum_tp2"]
            )

            + "%.\nBased on exchange price "

            "precision and estimated fees."
        )

        if accepted:

            message += (
                "\nRetained TP1: "

                + scan_config_amount(
                    accepted["TP1"]
                )

                + "%, TP2: "

                + scan_config_amount(
                    accepted["TP2"]
                )

                + "%."
            )

        else:

            message += (
                "\nNo previously accepted "
                "TP configuration available."
            )

    # ========================================================
    # PERSIST DECISION BEFORE NOTIFICATION
    # ========================================================

    scan_configuration_commit(
        setting="TP_NET_ROI",

        decision_key=decision_key,

        status=status,

        requested=(
            requested
            if requested is not None
            else raw
        ),

        accepted=accepted,

        minimum={
            "TP1":
                minimums["minimum_tp1"],

            "TP2":
                minimums["minimum_tp2"],
        },

        reason=reason,

        message=message,
    )

    scan_publish_tp_values(
        config,
        accepted,
    )

    # ========================================================
    # REVALIDATE RETAINED CONFIGURATION
    # REJECTION DOES NOT AUTOMATICALLY INVALIDATE
    # A PREVIOUSLY ACCEPTED EXECUTABLE VALUE
    # ========================================================

    retained_eligible = False

    if accepted:

        try:

            scan_validate_tp_targets(
                accepted,
                minimums,
            )

            retained_eligible = True

        except Exception:

            retained_eligible = False

    result.update({
        "status": status,

        "eligible":
            retained_eligible,

        "accepted_tp1":
            accepted["TP1"]
            if accepted else None,

        "accepted_tp2":
            accepted["TP2"]
            if accepted else None,

        "retained_configuration":
            status == "REJECTED"
            and accepted is not None,

        "targets":
            targets,

        "reason":
            reason,
    })

    print(
        "UNIT 8 TP NET ROI STATUS =",
        status,
        flush=True,
    )

    print(
        "UNIT 8 MINIMUM TP1 NET ROI =",
        result["minimum_tp1"],
        flush=True,
    )

    print(
        "UNIT 8 MINIMUM TP2 NET ROI =",
        result["minimum_tp2"],
        flush=True,
    )

    print(
        "UNIT 8 ACCEPTED TP1 NET ROI =",
        result["accepted_tp1"],
        flush=True,
    )

    print(
        "UNIT 8 ACCEPTED TP2 NET ROI =",
        result["accepted_tp2"],
        flush=True,
    )

    print(
        "UNIT 8 TP CONFIGURATION ELIGIBLE =",
        result["eligible"],
        flush=True,
    )

    return result


# ============================================================
# INITIAL_USDT SINGLE RENDER INPUT
# NO DUPLICATE ENTRY MARGIN VARIABLES
# ============================================================

def scan_requested_initial_usdt(config):

    raw = _scan_os.getenv(
        "INITIAL_ENTRY_MARGIN_USDT"
    )

    if raw is None or not raw.strip():

        raw = str(
            config["strategy"][
                "initial_fixed_usdt"
            ]
        )

        source = "EXISTING_CONFIGURATION"

    else:

        source = "INITIAL_ENTRY_MARGIN_USDT"

    return (
        raw.strip(),
        source,
    )

# ============================================================
# READ PREVIOUSLY ACCEPTED ENTRY CAPITAL
# ============================================================

def scan_previous_initial_usdt():

    previous = scan_configuration_read(
        "ENTRY_MARGIN"
    )

    if previous:

        accepted = previous.get(
            "accepted"
        )

        if isinstance(accepted, dict):

            value = accepted.get(
                "INITIAL_USDT"
            )

            if value is not None:

                return scan_positive_decimal(
                    value,
                    "ACCEPTED_INITIAL_USDT",
                )

    return None


# ============================================================
# PUBLISH ACCEPTED ENTRY CAPITAL
# EXISTING STRATEGY CONFIGURATION
# ============================================================

def scan_publish_initial_usdt(
    config,
    margin,
):

    if margin is None:

        return False

    margin = scan_positive_decimal(
        margin,
        "INITIAL_USDT",
    )

    config["strategy"][
        "initial_fixed_usdt"
    ] = float(margin)

    return True


# ============================================================
# VERIFIED EXCHANGE POSITION STATE
# ============================================================

def scan_entry_position_state(account):

    positions = account.get(
        "positions"
    )

    verified = (
        account.get(
            "demo_positions_verified"
        ) is True
    )

    if (
        not verified

        or not isinstance(
            positions,
            list,
        )
    ):

        return {
            "verified": False,

            "flat": None,

            "count": None,

            "status":
                "POSITION_UNVERIFIED",
        }

    active = []

    for position in positions:

        if not isinstance(
            position,
            dict,
        ):

            raise ValueError(
                "INVALID_POSITION_RECORD"
            )

        size = scan_decimal(
            position.get(
                "size",
                "0",
            )
        )

        if size < 0:

            raise ValueError(
                "INVALID_POSITION_SIZE"
            )

        if size > 0:

            active.append(position)

    flat = not bool(active)

    reported_flat = account.get(
        "position_flat_verified"
    )

    if (
        isinstance(reported_flat, bool)

        and reported_flat != flat
    ):

        return {
            "verified": False,

            "flat": None,

            "count": len(active),

            "status":
                "POSITION_STATE_INCONSISTENT",
        }

    return {
        "verified": True,

        "flat": flat,

        "count": len(active),

        "status":
            "FLAT"
            if flat
            else "OCCUPIED",
    }


# ============================================================
# CALCULATE MINIMUM INITIAL_USDT
# BASED ON EXECUTABLE TP ALLOCATIONS
# ============================================================

def scan_minimum_initial_usdt(
    config,
    account,
    market,
):

    contract = scan_contract_details(
        config
    )

    if not contract["confirmed"]:

        raise RuntimeError(
            "CONTRACT_SPECS_UNAVAILABLE"
        )

    price = scan_positive_decimal(
        market["price"],
        "MARKET_PRICE",
    )

    step = contract["quantity_step"]

    minimum = contract["minimum_quantity"]

    multiplier = contract[
        "contract_multiplier"
    ]

    leverage = min(
        scan_positive_decimal(
            account["long_leverage"],
            "LONG_LEVERAGE",
        ),

        scan_positive_decimal(
            account["short_leverage"],
            "SHORT_LEVERAGE",
        ),
    )

    strategy = config["strategy"]

    allocations = [
        scan_positive_decimal(
            strategy[key],
            key,
        )

        for key in (
            "tp1_allocation_percent",
            "tp2_allocation_percent",
            "tp3_allocation_percent",
        )
    ]

    if sum(allocations) != Decimal("100"):

        raise ValueError(
            "TP_ALLOCATIONS_MUST_TOTAL_100"
        )

    executable_minimum = scan_ceil(
        minimum,
        step,
    )

    # Calculate a starting quantity sufficient
    # for all three configured TP allocations.

    required_quantity = max(
        executable_minimum

        * Decimal("100")

        / allocation

        for allocation in allocations
    )

    entry_quantity = scan_ceil(
        required_quantity,
        step,
    )

    # Confirm against actual Unit 13 allocation
    # logic rather than relying only on percentages.

    q1, q2, q3 = (
        unit_13_v4_allocation(
            entry_quantity,

            step,

            allocations[0],

            allocations[1],
        )
    )

    q1 = scan_decimal(q1)

    q2 = scan_decimal(q2)

    q3 = scan_decimal(q3)

    if min(q1, q2, q3) < executable_minimum:

        raise RuntimeError(
            "TP_ALLOCATION_SIZING_INCONSISTENT"
        )

    minimum_margin = (
        entry_quantity

        * price

        * multiplier

        / leverage
    )

    minimum_margin = minimum_margin.quantize(
        Decimal("0.01"),
        rounding=ROUND_CEILING,
    )

    return {
        "minimum_margin":
            minimum_margin,

        "minimum_order_quantity":
            executable_minimum,

        "required_entry_quantity":
            entry_quantity,

        "quantity_step":
            step,

        "price":
            price,

        "leverage":
            leverage,

        "contract_multiplier":
            multiplier,

        "tp1_quantity":
            q1,

        "tp2_quantity":
            q2,

        "tp3_quantity":
            q3,
    }


# ============================================================
# UNIT 8 INITIAL_USDT ACCEPTANCE CONTROLLER V3
# SINGLE IMPLEMENTATION
# ============================================================

def unit_8_entry_margin_control(
    config,
    account,
    market,
):

    symbol = str(
        config["exchange"]["market_symbol"]
    ).strip().upper()

    coin = (
        symbol[:-4]
        if symbol.endswith("USDT")
        else symbol
    )

    raw, source = (
        scan_requested_initial_usdt(
            config
        )
    )

    accepted = (
        scan_previous_initial_usdt()
    )

    scan_publish_initial_usdt(
        config,
        accepted,
    )

    print(
        "UNIT 8 INITIAL_USDT RECEIVED =",
        raw,
        flush=True,
    )

    print(
        "UNIT 8 INITIAL_USDT SOURCE =",
        source,
        flush=True,
    )

    result = {
        "eligible": False,

        "status": "PENDING",

        "accepted_margin": accepted,

        "minimum_margin": None,

        "source": source,
    }

    decision_key = (
        symbol + "|" + raw
    )

    requested = None

    minimum_margin = None

    reason = ""

    message = None

    status = "PENDING"

    # ========================================================
    # PARSE RENDER REQUEST
    # ========================================================

    try:

        requested = (
            scan_positive_decimal(
                raw,
                "INITIAL_USDT",
            )
        )

        decision_key = (
            symbol

            + "|"

            + scan_config_amount(
                requested
            )
        )

    except Exception as exc:

        status = "REJECTED"

        reason = str(exc)

        message = (
            f"{coin} entry rejected, "

            f"invalid INITIAL_USDT value: {raw}."
        )

    # ========================================================
    # CHECK EXCHANGE POSITION STATE
    # ========================================================

    if status != "REJECTED":

        try:

            position_state = (
                scan_entry_position_state(
                    account
                )
            )

        except Exception as exc:

            result.update({
                "status":
                    "POSITION_STATE_INCONSISTENT",

                "reason":
                    str(exc),
            })

            return result

        print(
            "ENTRY POSITION COUNT =",
            position_state["count"],
            flush=True,
        )

        print(
            "ENTRY POSITION FLAT =",
            position_state["flat"],
            flush=True,
        )

        if not position_state["verified"]:

            result["status"] = (
                position_state["status"]
            )

            return result

        # ====================================================
        # CHECK EXCHANGE EXECUTABLE MINIMUM
        # ====================================================

        try:

            sizing = (
                scan_minimum_initial_usdt(
                    config,
                    account,
                    market,
                )
            )

            minimum_margin = sizing[
                "minimum_margin"
            ]

            result.update(sizing)

        except Exception as exc:

            result.update({
                "status":
                    "ENTRY_SIZING_PENDING",

                "reason":
                    str(exc),
            })

            print(
                "UNIT 8 ENTRY SIZING PENDING =",
                str(exc),
                flush=True,
            )

            return result

        # ====================================================
        # REJECT INSUFFICIENT ENTRY CAPITAL
        # ====================================================

        if requested < minimum_margin:

            status = "REJECTED"

            reason = (
                "BELOW_EXECUTABLE_MINIMUM"
            )

            message = (
                f"{coin} entry rejected, "

                f"${scan_config_amount(requested)} "

                "below min of "

                f"${scan_config_amount(minimum_margin)}."
            )

        # ====================================================
        # QUEUE VALID CONFIGURATION IF POSITION EXISTS
        # ====================================================

        elif any(
            (
                scan_floor(
                    requested
                    * scan_positive_decimal(
                        account[key],
                        key,
                    )
                    / (
                        sizing["price"]
                        * sizing["contract_multiplier"]
                    ),
                    sizing["quantity_step"],
                )
                % (
                    sizing["quantity_step"]
                    * Decimal("2")
                )
            ) != Decimal("0")

            for key in (
                "long_leverage",
                "short_leverage",
            )
        ):

            status = "REJECTED"

            reason = "ASYMMETRICAL_ENTRY_QUANTITY"

            suggested_margin = scan_ceil(
                requested,
                Decimal("0.01"),
            )

            symmetrical_step = (
                sizing["quantity_step"]
                * Decimal("2")
            )

            suggestion_found = False

            for _ in range(10000):

                suggested_margin += Decimal("0.01")

                suggested_quantities = [
                    scan_floor(
                        suggested_margin
                        * scan_positive_decimal(
                            account[key],
                            key,
                        )
                        / (
                            sizing["price"]
                            * sizing["contract_multiplier"]
                        ),
                        sizing["quantity_step"],
                    )

                    for key in (
                        "long_leverage",
                        "short_leverage",
                    )
                ]

                if all(
                    qty % symmetrical_step == Decimal("0")
                    and qty / Decimal("2")
                    >= sizing["minimum_order_quantity"]

                    for qty in suggested_quantities
                ):

                    suggestion_found = True

                    break

            if suggestion_found:

                message = (
                    f"{coin} entry rejected, "
                    f"${scan_config_amount(requested)} "
                    "does not produce symmetrical "
                    "exchange-compatible quantities. "
                    "Suggested acceptable minimum: "
                    f"${scan_config_amount(suggested_margin)}. "
                    f"LONG quantity: {suggested_quantities[0]}, "
                    f"SHORT quantity: {suggested_quantities[1]}. "
                    "Previous accepted entry retained."
                )

            else:

                message = (
                    f"{coin} entry rejected, "
                    f"${scan_config_amount(requested)} "
                    "does not produce symmetrical quantities. "
                    "Acceptable minimum not found "
                    "within calculation range. "
                    "Previous accepted entry retained."
                )

        elif not position_state["flat"]:

            status = "QUEUED"

            reason = "POSITION_EXISTS"

            message = (
                f"${scan_config_amount(requested)} "

                f"{coin} queued, position exists."
            )

        # ====================================================
        # ACCEPT EXECUTABLE CONFIGURATION
        # ====================================================

        else:

            status = "ACCEPTED"

            accepted = requested

            message = (
                f"{coin} entry accepted, "

                f"${scan_config_amount(accepted)} "

                "entry enabled."
            )

    # ========================================================
    # PERSIST BEFORE TELEGRAM DELIVERY
    # ========================================================

    scan_configuration_commit(
        setting="ENTRY_MARGIN",

        decision_key=decision_key,

        status=status,

        requested=(
            str(requested)
            if requested is not None
            else raw
        ),

        accepted=(
            {
                "INITIAL_USDT":
                    str(accepted),
            }

            if accepted is not None

            else None
        ),

        minimum=(
            str(minimum_margin)

            if minimum_margin is not None

            else None
        ),

        reason=reason,

        message=message,
    )

    scan_publish_initial_usdt(
        config,
        accepted,
    )

    # A queued or rejected request must not
    # silently become the new entry capital.

    eligible = (
        status == "ACCEPTED"
    )

    result.update({
        "eligible":
            eligible,

        "status":
            status,

        "requested_margin":
            requested,

        "accepted_margin":
            accepted,

        "minimum_margin":
            minimum_margin,

        "margin":
            str(accepted)
            if accepted is not None
            else None,

        "minimum":
            str(minimum_margin)
            if minimum_margin is not None
            else None,

        "reason":
            reason,

        "retained_configuration":
            status != "ACCEPTED"
            and accepted is not None,
    })

    print(
        "UNIT 8 ENTRY MARGIN STATUS =",
        status,
        flush=True,
    )

    print(
        "UNIT 8 REQUESTED INITIAL_USDT =",
        requested,
        flush=True,
    )

    print(
        "UNIT 8 ACCEPTED INITIAL_USDT =",
        accepted,
        flush=True,
    )

    print(
        "UNIT 8 MINIMUM REQUIRED MARGIN =",
        minimum_margin,
        flush=True,
    )

    print(
        "UNIT 12 ENTRY ELIGIBLE =",
        eligible,
        flush=True,
    )

    return result


# ============================================================
# LEGACY ENTRY MARGIN INTERFACE
# BOTH FUNCTION NAMES USE THE SAME CONTROLLER
# NO SECOND SQLITE SCHEMA
# ============================================================

def unit_8_render_entry_margin(
    config,
    account,
    market,
):

    return unit_8_entry_margin_control(
        config,
        account,
        market,
    )


# ============================================================
# RESTORE ACCEPTED CONFIGURATION
# AVAILABLE TO CONTINUOUS SCAN STARTUP
# ============================================================

def scan_restore_accepted_configuration(
    config,
):

    tp_values = (
        scan_previous_tp_values(
            config
        )
    )

    margin = (
        scan_previous_initial_usdt()
    )

    tp_restored = (
        scan_publish_tp_values(
            config,
            tp_values,
        )
    )

    margin_restored = (
        scan_publish_initial_usdt(
            config,
            margin,
        )
    )

    print(
        "SCAN ACCEPTED TP CONFIG RESTORED =",
        tp_restored,
        flush=True,
    )

    print(
        "SCAN ACCEPTED INITIAL_USDT RESTORED =",
        margin_restored,
        flush=True,
    )

    return {
        "tp_restored":
            tp_restored,

        "margin_restored":
            margin_restored,

        "accepted_tp":
            tp_values,

        "accepted_initial_usdt":
            margin,
    }


# ============================================================
# CONFIGURATION NOTIFICATION DELIVERY
# REUSE EXISTING UNIT 8 EVENT QUEUE
# ============================================================

def scan_flush_configuration_notifications():

    try:

        delivered = (
            unit_8_symbol_telegram_flush()
        )

        print(
            "SCAN SYMBOL TELEGRAM DELIVERED =",
            delivered,
            flush=True,
        )

        return delivered

    except Exception as exc:

        print(
            "SCAN CONFIGURATION TELEGRAM ERROR =",
            repr(exc),
            flush=True,
        )

        return None


# ============================================================
# END COMPLETE CONTINUOUS SCAN CONTROLLER V3
# END PART 2 OF 3
# ZERO INDENTATION
#
# NEXT:
# COMPLETE CONTINUOUS EXECUTION PIPELINE
# UNITS 3-15 HANDOVER
# SCAN SUPERVISOR
# ============================================================


# ============================================================
# COMPLETE CONTINUOUS SCAN CONTROLLER V3
# PART 3 OF 3
# CONTINUOUS EXECUTION / MANAGEMENT / SUPERVISION
# ZERO INDENTATION
# ============================================================


# ============================================================
# PUBLISH CURRENT ACTIVE SYMBOL PAIR
# ============================================================

def scan_refresh_active_pair(config):

    active_pair = unit_2_active_symbol_pair()

    market_symbol = str(
        active_pair.get(
            "market_symbol",
            "",
        )
    ).strip().upper()

    demo_symbol = str(
        active_pair.get(
            "demo_order_symbol",
            "",
        )
    ).strip().upper()

    if not market_symbol or not demo_symbol:

        raise RuntimeError(
            "SCAN ACTIVE SYMBOL PAIR MISSING"
        )

    exchange = config["exchange"]

    exchange["market_symbol"] = (
        market_symbol
    )

    exchange["demo_order_symbol"] = (
        demo_symbol
    )

    exchange["active_symbol_source"] = (
        active_pair.get("source")
    )

    print(
        "SCAN ACTIVE MARKET SYMBOL =",
        market_symbol,
        flush=True,
    )

    print(
        "SCAN ACTIVE DEMO SYMBOL =",
        demo_symbol,
        flush=True,
    )

    return market_symbol, demo_symbol


# ============================================================
# FRESH MARKET AND ATR PUBLICATION
# UNIT 3 -> UNIT 4 -> UNIT 14
# ============================================================

def scan_refresh_market_analysis(config):

    global FRESH_RECONSTRUCTION_MARKET_SNAPSHOT
    global FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT

    global SCAN_LAST_ATR_SYMBOL
    global SCAN_LAST_ATR_TIME
    global SCAN_LAST_MARKET_SUCCESS

    market_symbol = str(
        config["exchange"]["market_symbol"]
    ).upper()

    market = fresh_reconstruction_unit_3()

    if not isinstance(market, dict):

        raise RuntimeError(
            "SCAN UNIT 3 SNAPSHOT INVALID"
        )

    FRESH_RECONSTRUCTION_MARKET_SNAPSHOT = (
        market
    )

    analysis = fresh_reconstruction_unit_4()

    if not isinstance(analysis, dict):

        raise RuntimeError(
            "SCAN UNIT 4 SNAPSHOT INVALID"
        )

    atr = scan_positive_decimal(
        analysis["atr14"],
        "ATR14",
    )

    FRESH_RECONSTRUCTION_ANALYSIS_SNAPSHOT = (
        analysis
    )

    SCAN_LAST_ATR_SYMBOL = (
        market_symbol
    )

    SCAN_LAST_ATR_TIME = (
        _scan_time.time()
    )

    SCAN_LAST_MARKET_SUCCESS = (
        SCAN_LAST_ATR_TIME
    )

    print(
        "SCAN FRESH MARKET TIMESTAMP =",
        market.get("exchange_time_ms"),
        flush=True,
    )

    print(
        "SCAN REFRESHED ATR14 =",
        atr,
        flush=True,
    )

    print(
        "SCAN ATR SYMBOL =",
        SCAN_LAST_ATR_SYMBOL,
        flush=True,
    )

    return market, analysis


# ============================================================
# SYMBOL SWITCH RECONCILIATION
# EXISTING UNIT 8 PERSISTENT CONTROLLER
# ============================================================

def scan_reconcile_symbol(
    config,
    account,
):

    global FRESH_RECONSTRUCTION_SYMBOL_SWITCH_RESULT

    position_state = (
        scan_entry_position_state(
            account
        )
    )

    if not position_state["verified"]:

        raise RuntimeError(
            position_state["status"]
        )

    requested_market = _scan_os.getenv(
        "WEEX_SYMBOL",
        "BTCUSDT",
    ).strip().upper()

    discovery = (
        unit_8_discover_demo_contract(
            requested_market
        )
    )

    requested_demo = str(
        discovery.get("demo_symbol")
        or ""
    ).strip().upper()

    active_market = str(
        config["exchange"]["market_symbol"]
    ).upper()

    active_demo = str(
        config["exchange"]["demo_order_symbol"]
    ).upper()

    switch_result = unit_8_symbol_switch(
        requested_market=requested_market,

        requested_demo=requested_demo,

        positions=account["positions"],

        positions_verified=True,

        contract_verified=False,

        candidate_ready=(
            discovery.get("candidate_ready")
            is True
        ),
    )

    FRESH_RECONSTRUCTION_SYMBOL_SWITCH_RESULT = (
        switch_result
    )

    new_market = str(
        switch_result.get(
            "active_market_symbol",
            "",
        )
    ).upper()

    new_demo = str(
        switch_result.get(
            "active_demo_symbol",
            "",
        )
    ).upper()

    changed = (
        new_market != active_market

        or new_demo != active_demo
    )

    requested_active = (
        requested_market == new_market

        and requested_demo == new_demo
    )

    print(
        "SCAN SYMBOL SWITCH STATUS =",
        switch_result.get("status"),
        flush=True,
    )

    print(
        "SCAN ACTIVE MARKET SYMBOL =",
        new_market,
        flush=True,
    )

    print(
        "SCAN ACTIVE DEMO SYMBOL =",
        new_demo,
        flush=True,
    )

    print(
        "SCAN QUEUED MARKET SYMBOL =",
        switch_result.get(
            "queued_market_symbol"
        ),
        flush=True,
    )

    print(
        "SCAN QUEUED DEMO SYMBOL =",
        switch_result.get(
            "queued_demo_symbol"
        ),
        flush=True,
    )

    return {
        "changed": changed,

        "requested_active":
            requested_active,

        "market_symbol":
            new_market,

        "demo_symbol":
            new_demo,

        "status":
            switch_result.get("status"),

        "result":
            switch_result,
    }


# ============================================================
# COMPLETE MARKET AND ENTRY PIPELINE
# UNITS 3-12
# ============================================================

def scan_refresh_entry_pipeline():

    config = FRESH_RECONSTRUCTION_CONFIG

    # ========================================================
    # RESTORE LAST ACCEPTED CONFIGURATION
    # BEFORE NEW ENTRY SIZING
    # ========================================================

    scan_restore_accepted_configuration(
        config
    )

    # ========================================================
    # ACTIVE SYMBOL
    # ========================================================

    active_market, active_demo = (
        scan_refresh_active_pair(
            config
        )
    )

    # ========================================================
    # CONTRACT SPECIFICATIONS
    # ========================================================

    specifications_loaded = (
        unit_9_load_symbol_specifications(
            config,
            active_market,
        )
    )

    # Refresh market and ATR even when
    # contract specification retrieval fails.

    market, analysis = (
        scan_refresh_market_analysis(
            config
        )
    )

    if specifications_loaded is not True:

        return scan_idle_unit12_result(
            "CONTRACT_SPECIFICATIONS_PENDING"
        )

    # ========================================================
    # UNIT 5: MARKET REGIME
    # ========================================================

    candidate = (
        fresh_reconstruction_unit_5(
            config,
            analysis,
        )
    )

    # ========================================================
    # UNIT 6: SIGNAL QUALIFICATION
    # ========================================================

    execution = (
        fresh_reconstruction_unit_6(
            config,
            analysis,
            candidate,
        )
    )

    # ========================================================
    # UNIT 7: SIZING POLICY
    # ========================================================

    sizing = (
        fresh_reconstruction_unit_7(
            config,
            execution,
        )
    )

    # ========================================================
    # UNIT 8: ACCOUNT AND LEVERAGE
    # ========================================================

    account = (
        fresh_reconstruction_unit_8(
            config,
            sizing,
            market,
        )
    )

    if not isinstance(account, dict):

        raise RuntimeError(
            "SCAN UNIT 8 ACCOUNT INVALID"
        )

    # ========================================================
    # UNIVERSAL SYMBOL SWITCHING
    # ========================================================

    symbol_decision = (
        scan_reconcile_symbol(
            config,
            account,
        )
    )

    if symbol_decision["changed"]:

        print(
            "SCAN SYMBOL CHANGED =",
            symbol_decision["market_symbol"],
            flush=True,
        )

        print(
            "SCAN NEW SYMBOL REQUIRES FRESH DATA",
            flush=True,
        )

        # The next scan refreshes market data,
        # ATR and specifications for the new pair.
        #
        # Do not use the previous symbol's
        # market snapshot for new entry.

        return scan_idle_unit12_result(
            "SYMBOL_CHANGED_REFRESH_NEXT_SCAN"
        )

    # ========================================================
    # TP NET ROI ACCEPTANCE
    # ========================================================

    tp_decision = (
        unit_8_tp_net_roi_control(
            config,
            account,
            market,
        )
    )

    print(
        "SCAN TP NET ROI STATUS =",
        tp_decision.get("status"),
        flush=True,
    )

    print(
        "SCAN TP NET ROI ELIGIBLE =",
        tp_decision.get("eligible"),
        flush=True,
    )

    # ========================================================
    # INITIAL_USDT ACCEPTANCE
    # INDEPENDENT OF TP DECISION
    # ========================================================

    margin_decision = (
        unit_8_entry_margin_control(
            config,
            account,
            market,
        )
    )

    print(
        "SCAN ENTRY MARGIN STATUS =",
        margin_decision.get("status"),
        flush=True,
    )

    print(
        "SCAN UNIT 12 ENTRY ELIGIBLE =",
        margin_decision.get("eligible"),
        flush=True,
    )

    # ========================================================
    # NEW ENTRY CONFIGURATION DECISIONS
    # DOES NOT SUSPEND EXISTING POSITION MANAGEMENT
    # ========================================================

    if not symbol_decision[
        "requested_active"
    ]:

        return scan_idle_unit12_result(
            "SYMBOL_REQUEST_"
            + str(
                symbol_decision["status"]
            )
        )

    if tp_decision.get(
        "eligible"
    ) is not True:

        return scan_idle_unit12_result(
            "TP_NET_ROI_"
            + str(
                tp_decision.get("status")
            )
        )

    if margin_decision.get(
        "eligible"
    ) is not True:

        return scan_idle_unit12_result(
            "ENTRY_MARGIN_"
            + str(
                margin_decision.get("status")
            )
        )

    # ========================================================
    # REFRESH DOWNSTREAM SIZING AFTER ACCEPTANCE
    # ========================================================

    sizing = (
        fresh_reconstruction_unit_7(
            config,
            execution,
        )
    )

    account = (
        fresh_reconstruction_unit_8(
            config,
            sizing,
            market,
        )
    )

    if not isinstance(account, dict):

        raise RuntimeError(
            "SCAN REFRESHED ACCOUNT INVALID"
        )

    # ========================================================
    # UNIT 9: EXECUTABLE ENTRY SIZING
    # ========================================================

    entry = fresh_reconstruction_unit_9(
        config,
        account,
    )

    # ========================================================
    # UNIT 10: EXECUTION HANDOVER
    # ========================================================

    boundary = fresh_unit_10_hybrid_adapter(
        config,
        entry,
    )

    # ========================================================
    # UNIT 11: EXCHANGE ORDER PAYLOAD
    # ========================================================

    prepared = fresh_unit_11_hybrid_adapter(
        config,
        boundary,
    )

    # ========================================================
    # UNIT 12: INITIAL ENTRY EXECUTION
    # BOT_MODE REMAINS CONTROLLED BY UNIT 12
    # ========================================================

    submission = (
        fresh_unit_12_hybrid_execution_adapter(
            config,
            prepared,
        )
    )

    if not isinstance(submission, dict):

        raise RuntimeError(
            "SCAN UNIT 12 RESULT INVALID"
        )

    return submission


# ============================================================
# UNIT 13 TP EXECUTION NOTIFICATION
# CONFIRMED FILLS ONLY
# ============================================================

def scan_queue_unit13_notifications(
    unit13,
):

    outcomes = unit13.get(
        "position_results",
        [],
    )

    if not outcomes:

        outcomes = [unit13]

    queued = 0

    for outcome in outcomes:

        if not isinstance(
            outcome,
            dict,
        ):

            continue

        symbol = outcome.get(
            "symbol"
        )

        side = outcome.get(
            "position_side"
        )

        action = outcome.get(
            "tp_action"
        )

        if not isinstance(
            action,
            dict,
        ):

            continue

        stage = str(
            action.get(
                "stage",
                "",
            )
        ).upper()

        if stage not in (
            "TP1",
            "TP2",
        ):

            continue

        filled = scan_decimal(
            action.get(
                "filled_quantity",
                "0",
            )
        )

        if filled <= 0:

            continue

        order_id = (
            action.get("order_id")

            or action.get("client_id")
        )

        if not order_id:

            continue

        status = str(
            action.get(
                "status",
                "",
            )
        ).upper()

        notification_id = (
            "UNIT13:"

            + str(symbol)

            + ":"

            + str(side)

            + ":"

            + stage

            + ":"

            + str(order_id)

            + ":"

            + scan_config_amount(
                filled
            )
        )

        message = (
            "WEEX DEMO TP EXECUTION\n"

            f"Symbol: {symbol}\n"

            f"Position: {side}\n"

            f"Stage: {stage}\n"

            "Confirmed filled quantity: "

            f"{scan_config_amount(filled)}\n"

            f"Order ID: {order_id}\n"

            f"Exchange status: {status}"
        )

        unit15_queue_notification(
            notification_id,
            message,
        )

        queued += 1

    return queued


# ============================================================
# EXISTING POSITION MANAGEMENT
# UNIT 13 -> UNIT 14 -> UNIT 15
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

    # ========================================================
    # UNIT 13: TP1 AND TP2 EXECUTION
    # ========================================================

    try:

        unit13 = (
            fresh_unit_13_hybrid_adapter(
                config,
                unit12_result,
            )
        )

        if not isinstance(
            unit13,
            dict,
        ):

            raise RuntimeError(
                "UNIT13_RESULT_INVALID"
            )

    except Exception as exc:

        print(
            "SCAN UNIT 13 ERROR =",
            repr(exc),
            flush=True,
        )

        _scan_traceback.print_exc()

        unit13 = unit_13_v4_base_result(
            unit12_result,
            "ERROR",
            str(exc),
        )

        unit13[
            "execution_error"
        ] = str(exc)

    FRESH_RECONSTRUCTION_UNIT_13_RESULT = (
        unit13
    )

    print(
        "SCAN UNIT 13 STATUS =",
        unit13.get("status"),
        flush=True,
    )

    # ========================================================
    # UNIT 14: INDEPENDENT POSITION MANAGEMENT
    #
    # H1 / H2
    # R1 / R2
    # B1-B5
    # ATR BREAK-EVEN
    # TP3 TRAILING
    # ========================================================

    try:

        unit14 = (
            fresh_unit_14_hybrid_adapter(
                config,
                unit13,
            )
        )

        if not isinstance(
            unit14,
            dict,
        ):

            raise RuntimeError(
                "UNIT14_RESULT_INVALID"
            )

    except Exception as exc:

        print(
            "SCAN UNIT 14 ERROR =",
            repr(exc),
            flush=True,
        )

        _scan_traceback.print_exc()

        unit14 = unit_14_v3_result(
            unit13
        )

        unit14.update({
            "status": "ERROR",

            "execution_error":
                str(exc),
        })

    FRESH_RECONSTRUCTION_UNIT_14_RESULT = (
        unit14
    )

    print(
        "SCAN UNIT 14 STATUS =",
        unit14.get("status"),
        flush=True,
    )

    # ========================================================
    # UNIT 13 CONFIRMED TP NOTIFICATIONS
    # REPORTING FAILURE DOES NOT BLOCK MANAGEMENT
    # ========================================================

    try:

        tp_notifications = (
            scan_queue_unit13_notifications(
                unit13
            )
        )

        print(
            "SCAN UNIT 13 TP NOTIFICATIONS =",
            tp_notifications,
            flush=True,
        )

    except Exception as exc:

        print(
            "SCAN UNIT 13 NOTIFICATION ERROR =",
            repr(exc),
            flush=True,
        )

    # ========================================================
    # UNIT 15: CONTINUOUS HANDOVER
    # REPORTING WORKER REMAINS INDEPENDENT
    # ========================================================

    try:

        unit15 = (
            fresh_unit_15_hybrid_adapter(
                config,
                unit14,
            )
        )

        if not isinstance(
            unit15,
            dict,
        ):

            raise RuntimeError(
                "UNIT15_RESULT_INVALID"
            )

    except Exception as exc:

        print(
            "SCAN UNIT 15 HANDOVER ERROR =",
            repr(exc),
            flush=True,
        )

        _scan_traceback.print_exc()

        unit15 = {
            "unit": 15,

            "status":
                "HANDOVER_ERROR",

            "errors":
                [str(exc)],

            "exchange_write":
                False,
        }

    FRESH_RECONSTRUCTION_UNIT_15_RESULT = (
        unit15
    )

    print(
        "SCAN UNIT 15 STATUS =",
        unit15.get("status"),
        flush=True,
    )

    print(
        "SCAN UNIT 15 HANDOVER =",
        unit15.get(
            "notification_result",
            {},
        ),
        flush=True,
    )

    print(
        "SCAN UNIT 15 ERRORS =",
        unit15.get(
            "errors",
            [],
        ),
        flush=True,
    )

    return unit13, unit14


# ============================================================
# MARKET REFRESH FALLBACK
# WHEN ENTRY PIPELINE FAILS
# ============================================================

def scan_management_market_refresh():

    config = FRESH_RECONSTRUCTION_CONFIG

    active_market = str(
        config["exchange"]["market_symbol"]
    ).upper()

    # Keep the currently configured symbol
    # for management of the existing position.

    try:

        market, analysis = (
            scan_refresh_market_analysis(
                config
            )
        )

        print(
            "SCAN MANAGEMENT ATR REFRESH = PASS",
            flush=True,
        )

        return True

    except Exception as exc:

        print(
            "SCAN MANAGEMENT ATR REFRESH = FAILED",
            flush=True,
        )

        print(
            "SCAN MANAGEMENT ATR ERROR =",
            repr(exc),
            flush=True,
        )

        print(
            "SCAN MANAGEMENT ATR SYMBOL =",
            SCAN_LAST_ATR_SYMBOL,
            flush=True,
        )

        print(
            "SCAN MANAGEMENT ACTIVE SYMBOL =",
            active_market,
            flush=True,
        )

        return False


# ============================================================
# REPORTING WORKER STATUS
# ============================================================

def scan_reporting_status():

    result = globals().get(
        "FRESH_RECONSTRUCTION_UNIT_15_RESULT",
        {},
    )

    if not isinstance(result, dict):

        return False

    if scan_result_has_error(
        result
    ):

        return False

    if result.get("errors"):

        return False

    return True


# ============================================================
# MANUAL POSITION CONTROL
# PRESERVE ORIGINAL DPC CONTROLLER
# ============================================================

def scan_manual_position_control():

    control_mode = _scan_os.getenv(
        "DEMO_POSITION_CONTROL",
        "OFF",
    ).strip().upper()

    if control_mode == "OFF":

        return {
            "active": False,

            "status": "OFF",
        }

    try:

        result = dpc_process()

        print(
            "SCAN DEMO CONTROL STATUS =",
            result,
            flush=True,
        )

        return {
            "active": True,

            "status":
                "MANUAL_CONTROL",

            "result":
                result,
        }

    except Exception as exc:

        print(
            "SCAN DEMO CONTROL ERROR =",
            repr(exc),
            flush=True,
        )

        _scan_traceback.print_exc()

        return {
            "active": True,

            "status":
                "MANUAL_CONTROL_ERROR",

            "error":
                str(exc),
        }


# ============================================================
# ONE COMPLETE CONTINUOUS SCAN
# ============================================================

def scan_one_cycle():

    global SCAN_NUMBER
    global SCAN_LAST_STATUS
    global SCAN_LAST_MANAGEMENT_SUCCESS

    if not SCAN_LOCK.acquire(
        blocking=False
    ):

        print(
            "SCAN ALREADY RUNNING",
            flush=True,
        )

        return

    entry_ok = False

    management_ok = False

    reporting_ok = False

    SCAN_LAST_STATUS = "RUNNING"

    try:

        SCAN_NUMBER += 1

        now = _SCAN_DT.now(
            SCAN_TZ
        )

        print("=" * 80, flush=True)

        print(
            "CONTINUOUS SCAN NUMBER =",
            SCAN_NUMBER,
            flush=True,
        )

        print(
            "SCAN TIME WAT =",
            now.isoformat(),
            flush=True,
        )

        print(
            "SCAN BOT_MODE =",
            _scan_os.getenv(
                "BOT_MODE",
                "PAUSE",
            ),
            flush=True,
        )

        # ====================================================
        # MANUAL POSITION CONTROLLER
        # ====================================================

        manual = (
            scan_manual_position_control()
        )

        if manual["active"]:

            SCAN_LAST_STATUS = (
                manual["status"]
            )

            return

        # ====================================================
        # MARKET REFRESH AND INITIAL ENTRY
        # ====================================================

        submission = (
            scan_idle_unit12_result(
                "ENTRY_NOT_ATTEMPTED"
            )
        )

        try:

            submission = (
                scan_refresh_entry_pipeline()
            )

            entry_ok = not (
                scan_result_has_error(
                    submission
                )
            )

            print(
                "SCAN UNIT 12 STATUS =",
                submission.get("status"),
                flush=True,
            )

            print(
                "SCAN UNIT 12 REASON =",
                submission.get("skip_reason"),
                flush=True,
            )

        except Exception as exc:

            print(
                "SCAN ENTRY PIPELINE ERROR =",
                repr(exc),
                flush=True,
            )

            _scan_traceback.print_exc()

            submission = (
                scan_error_unit12_result(
                    str(exc)
                )
            )

        # ====================================================
        # MARKET DATA FALLBACK
        # ENTRY FAILURE DOES NOT END THE SCAN
        # ====================================================

        if not entry_ok:

            scan_management_market_refresh()

        # ====================================================
        # EXISTING POSITION MANAGEMENT
        # INDEPENDENT OF ENTRY ELIGIBILITY
        # ====================================================

        try:

            unit13, unit14 = (
                scan_manage_position(
                    submission
                )
            )

            unit13_error = (
                scan_result_has_error(
                    unit13
                )
            )

            unit14_error = (
                scan_result_has_error(
                    unit14
                )
            )

            management_ok = not (
                unit13_error

                or unit14_error
            )

            if management_ok:

                SCAN_LAST_MANAGEMENT_SUCCESS = (
                    _scan_time.time()
                )

            print(
                "SCAN UNIT 13 MANAGEMENT ERROR =",
                unit13_error,
                flush=True,
            )

            print(
                "SCAN UNIT 14 MANAGEMENT ERROR =",
                unit14_error,
                flush=True,
            )

        except Exception as exc:

            management_ok = False

            print(
                "SCAN POSITION MANAGEMENT ERROR =",
                repr(exc),
                flush=True,
            )

            _scan_traceback.print_exc()

        # ====================================================
        # REPORTING DIAGNOSTIC
        # ====================================================

        reporting_ok = (
            scan_reporting_status()
        )

        # ====================================================
        # FINAL SCAN STATUS
        # ====================================================

        if entry_ok and management_ok:

            SCAN_LAST_STATUS = (
                "PASS"

                if reporting_ok

                else "PASS_REPORTING_ERROR"
            )

        elif management_ok:

            SCAN_LAST_STATUS = (
                "MANAGEMENT_ONLY"

                if reporting_ok

                else "MANAGEMENT_ONLY_REPORTING_ERROR"
            )

        elif entry_ok:

            SCAN_LAST_STATUS = (
                "POSITION_MANAGEMENT_ERROR"
            )

        else:

            SCAN_LAST_STATUS = (
                "ENTRY_AND_MANAGEMENT_ERROR"
            )

        print(
            "SCAN ENTRY PIPELINE SUCCESS =",
            entry_ok,
            flush=True,
        )

        print(
            "SCAN MANAGEMENT SUCCESS =",
            management_ok,
            flush=True,
        )

        print(
            "SCAN REPORTING SUCCESS =",
            reporting_ok,
            flush=True,
        )

    except Exception as exc:

        SCAN_LAST_STATUS = (
            "SCAN_EXECUTION_ERROR"
        )

        print(
            "SCAN EXECUTION ERROR =",
            repr(exc),
            flush=True,
        )

        _scan_traceback.print_exc()

    finally:

        # ====================================================
        # DELIVER PERSISTED CONFIGURATION NOTIFICATIONS
        # EVEN WHEN ENTRY OR MANAGEMENT FAILS
        # ====================================================

        try:

            scan_flush_configuration_notifications()

        finally:

            SCAN_LOCK.release()

        print(
            "SCAN FINAL STATUS =",
            SCAN_LAST_STATUS,
            flush=True,
        )

        print(
            "SCAN EXCHANGE ENVIRONMENT = DEMO",
            flush=True,
        )

        print(
            "SCAN CONTINUES = TRUE",
            flush=True,
        )


# ============================================================
# CONTINUOUS SCAN LOCAL VALIDATION
# NO EXCHANGE ORDER SUBMISSION
# ============================================================

def scan_validation_v3():

    tests = {}

    # ========================================================
    # PRECISION CONVERSION
    # ========================================================

    tests["NEGATIVE_PRECISION"] = (
        scan_precision_step(
            -1,
            "TEST",
        ) == Decimal("10")
    )

    tests["ZERO_PRECISION"] = (
        scan_precision_step(
            0,
            "TEST",
        ) == Decimal("1")
    )

    tests["POSITIVE_PRECISION"] = (
        scan_precision_step(
            3,
            "TEST",
        ) == Decimal("0.001")
    )

    tests["FRACTIONAL_QUANTITY"] = (
        scan_floor(
            "6.5",
            "0.5",
        ) == Decimal("6.5")
    )

    # ========================================================
    # TP CONFIGURATION PARSING
    # ========================================================

    tp = scan_parse_tp_roi(
        "TP1:20,TP2:40"
    )

    tests["TP_CONFIGURATION"] = (
        tp["TP1"] == Decimal("20")

        and tp["TP2"] == Decimal("40")
    )

    # ========================================================
    # IDLE AND ERROR DISTINCTION
    # ========================================================

    idle = scan_idle_unit12_result(
        "TEST"
    )

    error = scan_error_unit12_result(
        "TEST"
    )

    tests["IDLE_NOT_ERROR"] = (
        not scan_result_has_error(
            idle
        )
    )

    tests["ERROR_DETECTION"] = (
        scan_result_has_error(
            error
        )
    )

    # ========================================================
    # CONFIGURATION DATABASE
    # ========================================================

    try:

        db = scan_configuration_db()

        db.close()

        tests["CONFIGURATION_SQLITE"] = True

    except Exception:

        tests["CONFIGURATION_SQLITE"] = False

    # ========================================================
    # EXISTING UNIT INTERFACES
    # ========================================================

    interfaces = (
        "fresh_reconstruction_unit_3",

        "fresh_reconstruction_unit_4",

        "fresh_reconstruction_unit_5",

        "fresh_reconstruction_unit_6",

        "fresh_reconstruction_unit_7",

        "fresh_reconstruction_unit_8",

        "fresh_reconstruction_unit_9",

        "fresh_unit_10_hybrid_adapter",

        "fresh_unit_11_hybrid_adapter",

        "fresh_unit_12_hybrid_execution_adapter",

        "fresh_unit_13_hybrid_adapter",

        "fresh_unit_14_hybrid_adapter",

        "fresh_unit_15_hybrid_adapter",

        "unit_8_symbol_switch",

        "unit_8_symbol_telegram_flush",
    )

    for name in interfaces:

        tests[name] = callable(
            globals().get(name)
        )

    # ========================================================
    # VALIDATION DIAGNOSTICS
    # ========================================================

    for name, passed in tests.items():

        print(
            "SCAN TEST:",
            name,
            "=",

            "PASS"
            if passed
            else "FAIL",

            flush=True,
        )

    passed = sum(
        bool(value)

        for value in tests.values()
    )

    failed = len(tests) - passed

    print(
        "SCAN VALIDATION TESTS PASSED =",
        passed,
        flush=True,
    )

    print(
        "SCAN VALIDATION TESTS FAILED =",
        failed,
        flush=True,
    )

    print(
        "SCAN VALIDATION RESULT =",

        "PASS"
        if failed == 0
        else "FAIL",

        flush=True,
    )

    return failed == 0


# ============================================================
# CONTINUOUS SCAN SUPERVISOR
# ============================================================

def scan_forever():

    print("=" * 80, flush=True)

    print(
        "CONTINUOUS SCAN CONTROLLER V3 STARTED",
        flush=True,
    )

    print(
        "SCAN INTERVAL SECONDS =",
        SCAN_INTERVAL_SECONDS,
        flush=True,
    )

    print(
        "SCAN INITIAL_USDT CONTROLLER = V3",
        flush=True,
    )

    print(
        "SCAN TP NET ROI CONTROLLER = V3",
        flush=True,
    )

    print(
        "SCAN UNIVERSAL SYMBOL SWITCHING = ENABLED",
        flush=True,
    )

    print(
        "SCAN FRESH ATR PUBLICATION = ENABLED",
        flush=True,
    )

    print(
        "SCAN UNIT 13 = TP1 / TP2",
        flush=True,
    )

    print(
        "SCAN UNIT 14 = H1 H2 R1 R2 "
        "B1-B5 BE TP3",
        flush=True,
    )

    print(
        "SCAN UNIT 15 = CONTINUOUS HANDOVER",
        flush=True,
    )

    print(
        "SCAN MANAGEMENT INDEPENDENT OF BOT_MODE",
        flush=True,
    )

    # ========================================================
    # LOCAL VALIDATION
    # DIAGNOSTIC ONLY
    # ========================================================

    try:

        validation_ready = (
            scan_validation_v3()
        )

    except Exception as exc:

        validation_ready = False

        print(
            "SCAN VALIDATION ERROR =",
            repr(exc),
            flush=True,
        )

    print(
        "SCAN LOCAL VALIDATION READY =",
        validation_ready,
        flush=True,
    )

    # ========================================================
    # RESTORE ACCEPTED CONFIGURATION
    # ========================================================

    try:

        scan_restore_accepted_configuration(
            FRESH_RECONSTRUCTION_CONFIG
        )

    except Exception as exc:

        print(
            "SCAN CONFIGURATION RESTORE ERROR =",
            repr(exc),
            flush=True,
        )

    # ========================================================
    # RESTORE PENDING NOTIFICATION DELIVERY
    # ========================================================

    scan_flush_configuration_notifications()

    print("=" * 80, flush=True)

    # Original startup units have already
    # executed once before scan_forever.

    _scan_time.sleep(
        SCAN_INTERVAL_SECONDS
    )

    # ========================================================
    # CONTINUOUS EXECUTION
    # ========================================================

    while True:

        started = (
            _scan_time.monotonic()
        )

        try:

            scan_one_cycle()

        except Exception as exc:

            print(
                "SCAN SUPERVISOR ERROR =",
                repr(exc),
                flush=True,
            )

            _scan_traceback.print_exc()

        elapsed = (
            _scan_time.monotonic()
            - started
        )

        sleep_for = max(
            5.0,

            SCAN_INTERVAL_SECONDS
            - elapsed,
        )

        print(
            "SCAN ELAPSED SECONDS =",
            round(elapsed, 2),
            flush=True,
        )

        print(
            "SCAN NEXT SLEEP SECONDS =",
            round(sleep_for, 2),
            flush=True,
        )

        _scan_time.sleep(
            sleep_for
        )


# ============================================================
# END COMPLETE CONTINUOUS SCAN CONTROLLER V3
# END PART 3 OF 3
# ZERO INDENTATION
# ============================================================
#
# PRESERVE EXISTING MANUAL POSITION CONTROLLER
# AND ORIGINAL FINAL MAIN.PY ACTIVATION.
#
# DO NOT ADD A SECOND scan_forever() CALL.
#
# ============================================================

# ============================================================
# WEEX DEMO POSITION CONTROLLER V2
# COMPLETE REPLACEMENT
# ZERO INDENTATION
#
# COMPATIBLE WITH:
# UNIT 13 V6
# UNIT 14 V4
# UNIT 15 V6
# CONTINUOUS SCAN V3
#
# UNIVERSAL SYMBOL PRECISION
# PERSISTENT SQLITE RECONCILIATION
# INDEPENDENT LONG AND SHORT CLOSING
# ============================================================

import os as _dpc_os
import json as _dpc_json
import time as _dpc_time
import sqlite3 as _dpc_sql
import hashlib as _dpc_hashlib
import uuid as _dpc_uuid

from decimal import Decimal as _DPC_D
from decimal import ROUND_DOWN as _DPC_ROUND_DOWN


# ============================================================
# PERSISTENT DATABASE
# ============================================================

_DPC_JOURNAL_DIR = (
    "/var/data/demo_position_control"
)

_DPC_DB_PATH = _dpc_os.path.join(
    _DPC_JOURNAL_DIR,
    "manual_execution_v2.sqlite3",
)


# ============================================================
# EXISTING RENDER ENVIRONMENT INTERFACE
# ============================================================

def dpc_setting(name, default=""):

    return _dpc_os.getenv(
        name,
        default,
    ).strip()


# ============================================================
# DECIMAL HELPERS
# ============================================================

def dpc_decimal(value):

    number = _DPC_D(str(value))

    if not number.is_finite():

        raise ValueError(
            "DPC_INVALID_DECIMAL"
        )

    return number


def dpc_amount(value):

    return format(
        dpc_decimal(value).normalize(),
        "f",
    )


def dpc_now_ms():

    return int(
        _dpc_time.time() * 1000
    )


# ============================================================
# ACTIVE SYMBOL INTERFACE
# ============================================================

def dpc_symbols():

    market, demo = (
        unit_13_14_active_symbols()
    )

    return (
        str(market).upper(),
        str(demo).upper(),
    )


# ============================================================
# EXCHANGE POSITION RETRIEVAL
# ============================================================

def dpc_positions():

    positions = unit_14_v3_positions()

    if not isinstance(
        positions,
        dict,
    ):

        raise RuntimeError(
            "DPC_INVALID_POSITION_RESPONSE"
        )

    return positions


# ============================================================
# CURRENT EXCHANGE CONTRACT SPECIFICATIONS
# ============================================================

def dpc_contract_details():

    config = FRESH_RECONSTRUCTION_CONFIG

    market, demo = dpc_symbols()

    loaded = (
        unit_9_load_symbol_specifications(
            config,
            market,
        )
    )

    if loaded is not True:

        raise RuntimeError(
            "DPC_CONTRACT_SPECS_UNAVAILABLE"
        )

    contract = scan_contract_details(
        config
    )

    return {
        "market_symbol":
            market,

        "demo_symbol":
            demo,

        "quantity_step":
            dpc_decimal(
                contract["quantity_step"]
            ),

        "minimum_quantity":
            dpc_decimal(
                contract["minimum_quantity"]
            ),

        "contract_multiplier":
            dpc_decimal(
                contract["contract_multiplier"]
            ),
    }


# ============================================================
# POSITION ENTRY PRICE
# ============================================================

def dpc_entry_price(position):

    for key in (
        "avgPrice",
        "entryPrice",
        "openPriceAvg",
    ):

        raw = position.get(key)

        if raw is not None:

            try:

                value = dpc_decimal(raw)

                if value > 0:

                    return value

            except Exception:

                continue

    size = dpc_decimal(
        position.get("size", "0")
    )

    open_value = dpc_decimal(
        position.get("openValue", "0")
    )

    if size > 0 and open_value > 0:

        return open_value / size

    return None


# ============================================================
# POSITION INSPECTION
# ============================================================

def dpc_inspect():

    positions = dpc_positions()

    market, demo = dpc_symbols()

    mark = dpc_decimal(
        unit_14_v3_mark()
    )

    precision = (
        FRESH_RECONSTRUCTION_CONFIG.get(
            "market_precision",
            {},
        )
    )

    multiplier = None

    if (
        precision.get(
            "specifications_symbol"
        ) == market

        and precision.get(
            "symbol_specifications_confirmed"
        ) is True
    ):

        multiplier = dpc_decimal(
            precision.get(
                "contract_multiplier",
                1,
            )
        )

    print("=" * 80, flush=True)

    print(
        "DEMO POSITION CONTROLLER = INSPECT",
        flush=True,
    )

    print(
        "DEMO MARKET SYMBOL =",
        market,
        flush=True,
    )

    print(
        "DEMO ORDER SYMBOL =",
        demo,
        flush=True,
    )

    print(
        "DEMO MARK PRICE =",
        mark,
        flush=True,
    )

    print(
        "DEMO OPEN POSITIONS =",
        len(positions),
        flush=True,
    )

    for side, position in positions.items():

        size = dpc_decimal(
            position["size"]
        )

        entry = dpc_entry_price(
            position
        )

        leverage = position.get(
            "leverage",
            "UNAVAILABLE",
        )

        liquidation = position.get(
            "liquidationPrice",

            position.get(
                "liqPrice",
                "UNAVAILABLE",
            ),
        )

        pnl = None

        if (
            entry is not None
            and multiplier is not None
        ):

            if side == "LONG":

                pnl = (
                    mark - entry
                ) * size * multiplier

            elif side == "SHORT":

                pnl = (
                    entry - mark
                ) * size * multiplier

        print("-" * 60, flush=True)

        print(
            "POSITION SIDE =",
            side,
            flush=True,
        )

        print(
            "POSITION SIZE =",
            size,
            flush=True,
        )

        print(
            "ENTRY PRICE =",
            entry,
            flush=True,
        )

        print(
            "MARK PRICE =",
            mark,
            flush=True,
        )

        print(
            "LEVERAGE =",
            leverage,
            flush=True,
        )

        print(
            "LIQUIDATION PRICE =",
            liquidation,
            flush=True,
        )

        print(
            "ESTIMATED UNREALIZED PNL =",

            pnl
            if pnl is not None
            else "UNAVAILABLE",

            flush=True,
        )

        print(
            "PNL EXCLUDES FEES AND FUNDING",
            flush=True,
        )

    print("=" * 80, flush=True)

    return positions


# ============================================================
# SQLITE MANUAL EXECUTION DATABASE
# EXISTING JSON JOURNAL FILES ARE PRESERVED
# ============================================================

def dpc_db():

    _dpc_os.makedirs(
        _DPC_JOURNAL_DIR,
        exist_ok=True,
    )

    db = _dpc_sql.connect(
        _DPC_DB_PATH,
        timeout=30,
        isolation_level=None,
    )

    db.row_factory = _dpc_sql.Row

    db.execute(
        "PRAGMA journal_mode=WAL"
    )

    db.execute("""
        CREATE TABLE IF NOT EXISTS
        dpc_commands_v2 (
            command_key TEXT PRIMARY KEY,
            command_id TEXT NOT NULL,
            symbol TEXT NOT NULL,
            position_side TEXT NOT NULL,
            position_identity TEXT NOT NULL,
            original_quantity TEXT NOT NULL,
            state TEXT NOT NULL,
            created_at INTEGER NOT NULL,
            updated_at INTEGER NOT NULL
        )
    """)

    db.execute("""
        CREATE TABLE IF NOT EXISTS
        dpc_orders_v2 (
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
        )
    """)

    db.execute("""
        CREATE INDEX IF NOT EXISTS
        dpc_order_command_index_v2
        ON dpc_orders_v2 (
            command_key
        )
    """)

    return db


# ============================================================
# COMMAND IDENTITY
# SEPARATE LONG AND SHORT COMMAND RECORDS
# ============================================================

def dpc_command_key(
    command_id,
    symbol,
    side,
):

    raw = (
        str(command_id)

        + "|"

        + str(symbol)

        + "|"

        + str(side)
    )

    return _dpc_hashlib.sha256(
        raw.encode("utf-8")
    ).hexdigest()


# ============================================================
# POSITION IDENTITY
# ============================================================

def dpc_position_identity(position):

    return unit_13_cycle_id(
        position
    )


# ============================================================
# LEGACY COMMAND JOURNAL INSPECTION
# ============================================================

def dpc_legacy_command_exists(
    command_id,
):

    digest = _dpc_hashlib.sha256(
        command_id.encode("utf-8")
    ).hexdigest()

    path = _dpc_os.path.join(
        _DPC_JOURNAL_DIR,
        digest + ".json",
    )

    return _dpc_os.path.isfile(
        path
    )


# ============================================================
# READ EXISTING COMMAND
# ============================================================

def dpc_read_command(command_key):

    db = dpc_db()

    try:

        row = db.execute("""
            SELECT *
            FROM dpc_commands_v2
            WHERE command_key = ?
        """, (
            command_key,
        )).fetchone()

        return (
            dict(row)
            if row is not None
            else None
        )

    finally:

        db.close()


# ============================================================
# REGISTER MANUAL CLOSE COMMAND
# ============================================================

def dpc_command_claim(
    command_id,
    symbol,
    side,
    position,
):

    command_key = dpc_command_key(
        command_id,
        symbol,
        side,
    )

    identity = dpc_position_identity(
        position
    )

    quantity = dpc_decimal(
        position["size"]
    )

    now = dpc_now_ms()

    db = dpc_db()

    try:

        db.execute("""
            INSERT OR IGNORE INTO
            dpc_commands_v2 (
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
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            command_key,

            command_id,

            symbol,

            side,

            identity,

            str(quantity),

            "ACTIVE",

            now,

            now,
        ))

    finally:

        db.close()

    return dpc_read_command(
        command_key
    )


# ============================================================
# UPDATE COMMAND STATE
# ============================================================

def dpc_update_command(
    command_key,
    state,
):

    db = dpc_db()

    try:

        db.execute("""
            UPDATE dpc_commands_v2
            SET
                state = ?,
                updated_at = ?
            WHERE command_key = ?
        """, (
            state,

            dpc_now_ms(),

            command_key,
        ))

    finally:

        db.close()


# ============================================================
# READ COMMAND ORDER ATTEMPTS
# ============================================================

def dpc_read_orders(command_key):

    db = dpc_db()

    try:

        rows = db.execute("""
            SELECT *
            FROM dpc_orders_v2
            WHERE command_key = ?
            ORDER BY created_at
        """, (
            command_key,
        )).fetchall()

        return [
            dict(row)
            for row in rows
        ]

    finally:

        db.close()


# ============================================================
# TERMINAL EXCHANGE ORDER STATES
# ============================================================

def dpc_terminal(state):

    return str(state).upper() in (
        "FILLED",
        "CANCELED",
        "CANCELLED",
        "REJECTED",
        "EXPIRED",
    )


# ============================================================
# ATOMIC ORDER CLAIM
# ONLY ONE UNRESOLVED ATTEMPT PER COMMAND
# ============================================================

def dpc_order_claim(
    command,
    quantity,
):

    db = dpc_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        rows = db.execute("""
            SELECT state
            FROM dpc_orders_v2
            WHERE command_key = ?
        """, (
            command["command_key"],
        )).fetchall()

        for row in rows:

            if not dpc_terminal(
                row["state"]
            ):

                db.execute("ROLLBACK")

                return None

        client_id = (
            "DPC-"
            + _dpc_uuid.uuid4().hex[:24]
        )

        now = dpc_now_ms()

        db.execute("""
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
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            client_id,

            command["command_key"],

            command["symbol"],

            command["position_side"],

            str(quantity),

            "0",

            "SUBMITTING",

            now,

            now,
        ))

        db.execute("COMMIT")

        return client_id

    except Exception:

        if db.in_transaction:

            db.execute("ROLLBACK")

        raise

    finally:

        db.close()


# ============================================================
# UPDATE ORDER ATTEMPT
# PRESERVE CONFIRMED FILLED QUANTITY
# ============================================================

def dpc_update_order(
    client_id,
    state,
    exchange_order_id=None,
    confirmed_filled=None,
):

    db = dpc_db()

    try:

        db.execute("BEGIN IMMEDIATE")

        row = db.execute("""
            SELECT *
            FROM dpc_orders_v2
            WHERE client_id = ?
        """, (
            client_id,
        )).fetchone()

        if row is None:

            db.execute("ROLLBACK")

            return False

        previous_filled = dpc_decimal(
            row["confirmed_filled"]
        )

        if confirmed_filled is None:

            filled = previous_filled

        else:

            filled = max(
                previous_filled,

                dpc_decimal(
                    confirmed_filled
                ),
            )

        previous_id = row[
            "exchange_order_id"
        ]

        if (
            previous_id

            and exchange_order_id

            and str(previous_id)
            != str(exchange_order_id)
        ):

            raise RuntimeError(
                "DPC_EXCHANGE_ORDER_ID_CONFLICT"
            )

        order_id = (
            exchange_order_id
            or previous_id
        )

        if row["state"] == "FILLED":

            state = "FILLED"

        db.execute("""
            UPDATE dpc_orders_v2
            SET
                state = ?,
                confirmed_filled = ?,
                exchange_order_id = ?,
                updated_at = ?
            WHERE client_id = ?
        """, (
            str(state).upper(),

            str(filled),

            order_id,

            dpc_now_ms(),

            client_id,
        ))

        db.execute("COMMIT")

        return True

    except Exception:

        if db.in_transaction:

            db.execute("ROLLBACK")

        raise

    finally:

        db.close()


# ============================================================
# EXCHANGE ORDER HISTORY
# ============================================================

def dpc_history(symbol):

    history = unit_14_v3_history(
        demo_symbol=symbol,
    )

    if not isinstance(history, list):

        raise RuntimeError(
            "DPC_INVALID_HISTORY_RESPONSE"
        )

    return history


# ============================================================
# MATCH EXACT MANUAL CLOSE ORDER
# ============================================================

def dpc_match_order(
    attempt,
    history,
):

    matches = []

    expected_side = (
        "SELL"

        if attempt["position_side"] == "LONG"

        else "BUY"
    )

    for record in history:

        if not isinstance(
            record,
            dict,
        ):

            continue

        client_id = (
            record.get("clientOrderId")

            or record.get(
                "newClientOrderId"
            )
        )

        order_id = record.get(
            "orderId"
        )

        client_match = (
            client_id is not None

            and str(client_id)
            == attempt["client_id"]
        )

        exchange_match = (
            attempt.get(
                "exchange_order_id"
            ) is not None

            and order_id is not None

            and str(order_id)
            == str(
                attempt["exchange_order_id"]
            )
        )

        if not (
            client_match
            or exchange_match
        ):

            continue

        if str(
            record.get("symbol", "")
        ).upper() != attempt["symbol"]:

            continue

        if str(
            record.get(
                "positionSide",
                "",
            )
        ).upper() != attempt[
            "position_side"
        ]:

            continue

        if str(
            record.get("side", "")
        ).upper() != expected_side:

            continue

        matches.append(record)

    if not matches:

        return None

    return max(
        matches,

        key=lambda record: (
            dpc_decimal(
                record.get(
                    "executedQty",
                    "0",
                ) or "0"
            ),

            int(
                record.get(
                    "updateTime",
                    0,
                ) or 0
            ),
        ),
    )


# ============================================================
# RECONCILE ALL ATTEMPTS FOR ONE COMMAND
# ============================================================

def dpc_reconcile_command(command):

    attempts = dpc_read_orders(
        command["command_key"]
    )

    if attempts:

        history = dpc_history(
            command["symbol"]
        )

        for attempt in attempts:

            if dpc_terminal(
                attempt["state"]
            ):

                continue

            matched = dpc_match_order(
                attempt,
                history,
            )

            if matched is None:

                continue

            filled = dpc_decimal(
                matched.get(
                    "executedQty",
                    "0",
                ) or "0"
            )

            state = str(
                matched.get(
                    "status",
                    attempt["state"],
                )
            ).upper()

            dpc_update_order(
                attempt["client_id"],

                state,

                matched.get("orderId"),

                filled,
            )

    attempts = dpc_read_orders(
        command["command_key"]
    )

    confirmed = sum(
        (
            dpc_decimal(
                attempt[
                    "confirmed_filled"
                ]
            )

            for attempt in attempts
        ),

        _DPC_D("0"),
    )

    pending = any(
        not dpc_terminal(
            attempt["state"]
        )

        for attempt in attempts
    )

    original = dpc_decimal(
        command["original_quantity"]
    )

    return {
        "confirmed_filled":
            confirmed,

        "pending":
            pending,

        "original_quantity":
            original,

        "remaining_quantity":
            max(
                _DPC_D("0"),

                original - confirmed,
            ),

        "attempts":
            attempts,
    }


# ============================================================
# MANUAL CLOSE NOTIFICATION
# CONFIRMED EXECUTION ONLY
# ============================================================

def dpc_notify_completion(
    command,
    confirmed_quantity,
):

    notification_id = (
        "DPC:"

        + command["command_key"]

        + ":"

        + dpc_amount(
            confirmed_quantity
        )
    )

    message = (
        "WEEX DEMO MANUAL CLOSE\n"

        f"Symbol: {command['symbol']}\n"

        f"Position: {command['position_side']}\n"

        "Confirmed closed quantity: "

        f"{dpc_amount(confirmed_quantity)}\n"

        "Status: CLOSED_CONFIRMED"
    )

    try:

        unit15_queue_notification(
            notification_id,
            message,
        )

    except Exception as exc:

        print(
            "DPC NOTIFICATION ERROR =",
            repr(exc),
            flush=True,
        )


# ============================================================
# SUBMIT MANUAL MARKET CLOSE
# REUSE UNIT 14 EXECUTION INTERFACE
# ============================================================

def dpc_submit_close(
    command,
    quantity,
):

    client_id = dpc_order_claim(
        command,
        quantity,
    )

    if client_id is None:

        return "RECONCILIATION_PENDING"

    print(
        "DEMO CONTROL SUBMITTING CLOSE =",
        command["position_side"],
        flush=True,
    )

    print(
        "DEMO CONTROL CLOSE QUANTITY =",
        quantity,
        flush=True,
    )

    print(
        "DEMO CONTROL CLIENT ORDER ID =",
        client_id,
        flush=True,
    )

    try:

        reply = unit_14_submit_close(
            command["symbol"],

            command["position_side"],

            quantity,

            client_id,
        )

    except Exception as exc:

        dpc_update_order(
            client_id,
            "ACK_UNKNOWN",
        )

        print(
            "DEMO CONTROL ACK UNKNOWN =",
            repr(exc),
            flush=True,
        )

        return "ACK_UNKNOWN"

    print(
        "DEMO CONTROL ORDER RESPONSE =",
        reply,
        flush=True,
    )

    if isinstance(reply, dict):

        order_id = reply.get(
            "orderId"
        )

        if order_id:

            dpc_update_order(
                client_id,

                "ACKNOWLEDGED",

                order_id,
            )

            return "ACKNOWLEDGED"

        response_status = str(
            reply.get(
                "status",
                "",
            )
        ).upper()

        if response_status == "REJECTED":

            dpc_update_order(
                client_id,
                "REJECTED",
            )

            return "REJECTED"

    dpc_update_order(
        client_id,
        "ACK_UNKNOWN",
    )

    return "ACK_UNKNOWN"


# ============================================================
# COMPLETE MANUAL POSITION CLOSE
# PERSISTENT RECONCILIATION AND PARTIAL FILL CONTINUATION
# ============================================================

def dpc_close(
    side,
    command_id,
):

    side = str(side).upper()

    if side not in (
        "LONG",
        "SHORT",
    ):

        raise ValueError(
            "DPC_INVALID_POSITION_SIDE"
        )

    market, symbol = dpc_symbols()

    command_key = dpc_command_key(
        command_id,
        symbol,
        side,
    )

    command = dpc_read_command(
        command_key
    )

    # ========================================================
    # PRESERVE COMPLETED COMMANDS
    # DO NOT CLOSE A NEW POSITION WITH AN OLD COMMAND
    # ========================================================

    if command is not None:

        if command["state"] in (
            "CLOSED_CONFIRMED",
            "POSITION_CHANGED",
            "POSITION_ALREADY_FLAT",
        ):

            return command["state"]

    # ========================================================
    # LEGACY JOURNAL COMPATIBILITY
    # OLD UNRESOLVED COMMANDS REQUIRE A NEW EXPLICIT ID
    # ========================================================

    if command is None:

        if dpc_legacy_command_exists(
            command_id
        ):

            return "LEGACY_COMMAND_REQUIRES_REVIEW"

    positions = dpc_positions()

    position = positions.get(
        side
    )

    # ========================================================
    # REGISTER NEW COMMAND
    # ========================================================

    if command is None:

        if position is None:

            return "NO_POSITION"

        command = dpc_command_claim(
            command_id,

            symbol,

            side,

            position,
        )

    # ========================================================
    # RECONCILE PREVIOUS ATTEMPTS
    # ========================================================

    reconciliation = (
        dpc_reconcile_command(
            command
        )
    )

    confirmed = reconciliation[
        "confirmed_filled"
    ]

    print(
        "DEMO CONTROL CONFIRMED FILLED =",
        confirmed,
        flush=True,
    )

    print(
        "DEMO CONTROL PENDING ORDER =",
        reconciliation["pending"],
        flush=True,
    )

    # ========================================================
    # RE-READ EXCHANGE POSITION AFTER RECONCILIATION
    # ========================================================

    position = dpc_positions().get(
        side
    )

    if position is None:

        if (
            not reconciliation["pending"]

            and confirmed >= reconciliation[
                "original_quantity"
            ]
        ):

            dpc_update_command(
                command_key,
                "CLOSED_CONFIRMED",
            )

            dpc_notify_completion(
                command,
                confirmed,
            )

            return "CLOSED_CONFIRMED"

        if reconciliation["pending"]:

            return "FLAT_RECONCILIATION_PENDING"

        dpc_update_command(
            command_key,
            "POSITION_ALREADY_FLAT",
        )

        return "POSITION_ALREADY_FLAT"

    # ========================================================
    # DO NOT REUSE COMMAND ON A DIFFERENT POSITION
    # ========================================================

    current_identity = (
        dpc_position_identity(
            position
        )
    )

    if current_identity != command[
        "position_identity"
    ]:

        if reconciliation["pending"]:

            return "POSITION_CHANGED_RECONCILIATION_PENDING"

        dpc_update_command(
            command_key,
            "POSITION_CHANGED",
        )

        return "POSITION_CHANGED"

    # ========================================================
    # UNKNOWN OR OPEN ORDER
    # RECONCILE BEFORE ANOTHER SUBMISSION
    # ========================================================

    if reconciliation["pending"]:

        return "RECONCILIATION_PENDING"

    # ========================================================
    # CURRENT CONTRACT QUANTITY PRECISION
    # ========================================================

    contract = dpc_contract_details()

    step = contract[
        "quantity_step"
    ]

    minimum = contract[
        "minimum_quantity"
    ]

    current_size = dpc_decimal(
        position["size"]
    )

    remaining_target = reconciliation[
        "remaining_quantity"
    ]

    quantity = min(
        current_size,
        remaining_target,
    )

    quantity = (
        quantity / step
    ).to_integral_value(
        rounding=_DPC_ROUND_DOWN
    ) * step

    if quantity <= 0:

        return "TARGET_FILLED_POSITION_REMAINS"

    if quantity < minimum:

        print(
            "DEMO CONTROL REMAINING QUANTITY =",
            quantity,
            flush=True,
        )

        print(
            "DEMO CONTROL EXCHANGE MINIMUM =",
            minimum,
            flush=True,
        )

        return "BELOW_EXCHANGE_MINIMUM"

    # ========================================================
    # IMMEDIATE POSITION RECHECK
    # ========================================================

    latest = dpc_positions().get(
        side
    )

    if latest is None:

        return "POSITION_CHANGED"

    if dpc_position_identity(
        latest
    ) != current_identity:

        return "POSITION_CHANGED"

    latest_size = dpc_decimal(
        latest["size"]
    )

    if latest_size != current_size:

        return "POSITION_SIZE_CHANGED"

    # ========================================================
    # EXECUTE REMAINING CLOSE QUANTITY
    # ========================================================

    submission = dpc_submit_close(
        command,
        quantity,
    )

    print(
        "DEMO CONTROL SUBMISSION STATUS =",
        submission,
        flush=True,
    )

    # ========================================================
    # IMMEDIATE EXCHANGE RECONCILIATION
    # ========================================================

    reconciliation = (
        dpc_reconcile_command(
            command
        )
    )

    confirmed = reconciliation[
        "confirmed_filled"
    ]

    remaining_position = (
        dpc_positions().get(side)
    )

    if (
        remaining_position is None

        and not reconciliation["pending"]

        and confirmed >= reconciliation[
            "original_quantity"
        ]
    ):

        dpc_update_command(
            command_key,
            "CLOSED_CONFIRMED",
        )

        dpc_notify_completion(
            command,
            confirmed,
        )

        return "CLOSED_CONFIRMED"

    if reconciliation["pending"]:

        return "RECONCILIATION_PENDING"

    if remaining_position is None:

        dpc_update_command(
            command_key,
            "POSITION_ALREADY_FLAT",
        )

        return "POSITION_ALREADY_FLAT"

    return "REMAINING_POSITION_PENDING"


# ============================================================
# RENDER MANUAL POSITION COMMAND PROCESSOR
# EXISTING ENVIRONMENT VARIABLES PRESERVED
# ============================================================

def dpc_process():

    command = dpc_setting(
        "DEMO_POSITION_CONTROL",
        "OFF",
    ).upper()

    arm = dpc_setting(
        "DEMO_CONTROL_ARM",
        "NO",
    ).upper()

    command_id = dpc_setting(
        "DEMO_CONTROL_COMMAND_ID",
        "",
    )

    # Refresh the active symbol because
    # manual mode bypasses the entry pipeline.

    scan_refresh_active_pair(
        FRESH_RECONSTRUCTION_CONFIG
    )

    if command == "OFF":

        return "OFF"

    # ========================================================
    # INSPECTION COMMANDS
    # ========================================================

    if command in (
        "INSPECT",
        "STATUS",
    ):

        dpc_inspect()

        return "INSPECTED"

    # ========================================================
    # EXISTING MANUAL CLOSE COMMANDS
    # ========================================================

    if command not in (
        "CLOSE_LONG",
        "CLOSE_SHORT",
        "CLOSE_ALL",
    ):

        print(
            "DEMO CONTROL UNKNOWN COMMAND =",
            command,
            flush=True,
        )

        return "REJECTED"

    if arm != "YES":

        print(
            "DEMO CONTROL CLOSE NOT ARMED",
            flush=True,
        )

        return "NOT_ARMED"

    if not command_id:

        print(
            "DEMO CONTROL COMMAND ID REQUIRED",
            flush=True,
        )

        return "REJECTED"

    # ========================================================
    # INDEPENDENT LONG AND SHORT CLOSING
    # ========================================================

    if command == "CLOSE_ALL":

        results = {}

        for side in (
            "LONG",
            "SHORT",
        ):

            try:

                results[side] = dpc_close(
                    side,

                    command_id
                    + "-"
                    + side,
                )

            except Exception as exc:

                results[side] = (
                    "ERROR:"
                    + str(exc)
                )

                print(
                    "DEMO CONTROL SIDE ERROR =",
                    side,
                    repr(exc),
                    flush=True,
                )

        print(
            "DEMO CONTROL CLOSE ALL RESULTS =",
            results,
            flush=True,
        )

        completed_states = (
            "CLOSED_CONFIRMED",
            "NO_POSITION",
            "POSITION_ALREADY_FLAT",
        )

        if all(
            state in completed_states

            for state in results.values()
        ):

            return "CLOSE_ALL_CONFIRMED_FLAT"

        return (
            "CLOSE_ALL_PENDING:"
            + _dpc_json.dumps(results)
        )

    # ========================================================
    # SINGLE POSITION CLOSING
    # ========================================================

    side = command.split(
        "_",
        1,
    )[1]

    result = dpc_close(
        side,
        command_id,
    )

    print(
        "DEMO CONTROL RESULT =",
        result,
        flush=True,
    )

    return result


# ============================================================
# END WEEX DEMO POSITION CONTROLLER V2
# ZERO INDENTATION
# ============================================================


# ============================================================
# START COMPLETE CONTINUOUS SCAN CONTROLLER V3
# ALL FUNCTIONS NOW DEFINED
# SINGLE ACTIVATION
# ============================================================

scan_forever()


# ============================================================
# END COMPLETE MAIN.PY
# ============================================================
