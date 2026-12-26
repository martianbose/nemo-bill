from decimal import Decimal
from src.stage1_vlm.extractor import extract_invoice_stub
from src.stage2_agents.planner import plan_resolution
from src.stage3_guardrails.validator import validate_invoice_totals

def test_flow():
    inv = extract_invoice_stub({"invoice_id": "INV-1", "currency": "myr", "declared_total": "106.00"})
    assert plan_resolution(inv.invoice_id, True).route == "deterministic_gate"
    res = validate_invoice_totals([Decimal("100.00")], Decimal("6.00"), Decimal("106.00"))
    assert res.is_valid

def test_quarantine_route_without_po_match():
    plan = plan_resolution("INV-2", has_po_match=False)
    assert plan.route == "quarantine"

def test_total_mismatch_fails_guardrail():
    res = validate_invoice_totals([Decimal("100.00")], Decimal("6.00"), Decimal("150.00"))
    assert not res.is_valid

def test_empty_line_items_fails_guardrail():
    res = validate_invoice_totals([], Decimal("0.00"), Decimal("10.00"))
    assert not res.is_valid
