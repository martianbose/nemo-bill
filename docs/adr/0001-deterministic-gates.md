# ADR-0001: Deterministic Validation Gates Over LLM Retries

- **Status:** Accepted
- **Artifact:** `evals/verify_invariants.py`, `evals/fixtures/sample_invoices.json`
- **Decision:** Reject or quarantine invoices failing subtotal+tax rounding, currency checks, or idempotency uniqueness instead of looping LLM retries.
