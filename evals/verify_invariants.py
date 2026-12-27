import json
import sys
from pathlib import Path

def verify_invoices(path: Path) -> dict:
    records = json.loads(path.read_text())
    seen_keys = set()
    passed = 0
    failures = []

    for rec in records:
        key = rec.get("idempotency_key")
        subtotal = sum(item["qty"] * item["unit_price"] for item in rec["lines"])
        expected_total = round(subtotal + rec["tax"], 2)
        actual_total = round(rec["total"], 2)

        dup = key in seen_keys
        seen_keys.add(key)

        if not dup and expected_total == actual_total and rec.get("currency"):
            passed += 1
        else:
            failures.append({
                "id": rec.get("id"),
                "expected_total": expected_total,
                "actual_total": actual_total,
                "duplicate_key": dup,
            })

    total = len(records)
    rate = (passed / total) if total else 0.0
    return {"total": total, "passed": passed, "pass_rate": round(rate, 4), "failures": failures}

if __name__ == "__main__":
    fixture = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("evals/fixtures/sample_invoices.json")
    report = verify_invoices(fixture)
    print(json.dumps(report))
    sys.exit(0 if report["passed"] == report["total"] else 1)
