import json
from pathlib import Path
from src.stage2_agents.planner import plan_resolution

ROOT = Path(__file__).resolve().parents[1]
TYPE_MAP = {"string": str, "boolean": bool, "array": list, "object": dict}

def _assert_schema(doc: dict, schema: dict) -> None:
    for req in schema.get("required", []):
        assert req in doc, f"missing required key: {req}"
    props = schema.get("properties", {})
    for key, spec in props.items():
        if key not in doc:
            continue
        expected = TYPE_MAP.get(spec.get("type"))
        if expected:
            assert isinstance(doc[key], expected), f"{key} expected {expected.__name__}"
        if spec.get("type") == "array" and spec.get("items", {}).get("type") == "string":
            assert all(isinstance(x, str) for x in doc[key])

def test_all_sample_invoices_match_schema():
    schema = json.loads((ROOT / "data/schemas/invoice.schema.json").read_text(encoding="utf-8"))
    samples = sorted((ROOT / "data/sample_invoices").glob("*.json"))
    assert samples, "no sample invoices found"
    for path in samples:
        doc = json.loads(path.read_text(encoding="utf-8"))
        _assert_schema(doc, schema)

def test_planner_quarantine_includes_guardrail_errors():
    decision = plan_resolution("INV-QUAR-003", has_po_match=False, guardrail_errors=["ERR_TIN_FORMAT", "ERR_NO_LINE_ITEMS"])
    assert decision.route == "quarantine"
    assert "ERR_MISSING_PO_MATCH" in decision.errors
    assert "ERR_TIN_FORMAT" in decision.errors
    assert "ERR_NO_LINE_ITEMS" in decision.errors
