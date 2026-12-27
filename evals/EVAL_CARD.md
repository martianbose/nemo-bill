# NeMo-Bill Eval Card

- **Fixtures:** `evals/fixtures/golden_invoices.json` (passing) and `evals/fixtures/sample_invoices.json` (negative fixture `inv-002`).
- **Blind spots:** No live OCR/layout variance, multi-currency FX rates, or production PII.
- **Disclaimer:** Non-clinical, non-advisory reference harness.
- **Reproduce:** `python3 -m unittest discover -s tests -v`
