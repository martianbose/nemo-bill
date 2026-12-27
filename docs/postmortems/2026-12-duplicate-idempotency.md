# Postmortem: Duplicate Idempotency & Rounding Drift

- **What broke:** Retried billing payloads with mismatched `total` (`inv-002`) passed naive extraction.
- **How tests caught it:** `tests/test_evals.py` asserts failure detection on `sample_invoices.json` and pass on `golden_invoices.json`.
- **Invariant added:** Exact `round(subtotal + tax, 2)` and `idempotency_key` uniqueness checks.
