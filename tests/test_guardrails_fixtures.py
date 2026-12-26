import json
from decimal import Decimal
from pathlib import Path
from src.stage3_guardrails.validator import validate_invoice_guardrails

ROOT = Path(__file__).resolve().parents[1]

def _load(name: str) -> dict:
    return json.loads((ROOT / "data/sample_invoices" / name).read_text(encoding="utf-8"))

def test_valid_fixture():
    d = _load("valid_myr.json")
    res = validate_invoice_guardrails([Decimal(x) for x in d["line_totals"]], Decimal(d["tax_rate"]), Decimal(d["declared_total"]), d["currency"], d["tin"])
    assert res.is_valid and res.errors == []

def test_drift_fixture():
    d = _load("rounding_drift.json")
    res = validate_invoice_guardrails([Decimal(x) for x in d["line_totals"]], Decimal(d["tax_rate"]), Decimal(d["declared_total"]), d["currency"], d["tin"])
    assert not res.is_valid and any(e.startswith("ERR_TOTAL_MISMATCH") for e in res.errors)

def test_quarantine_fixture():
    d = _load("quarantine_no_po.json")
    res = validate_invoice_guardrails([Decimal(x) for x in d["line_totals"]], Decimal(d["tax_rate"]), Decimal(d["declared_total"]), d["currency"], d["tin"])
    assert not res.is_valid and "ERR_TIN_FORMAT" in res.errors and "ERR_NO_LINE_ITEMS" in res.errors
