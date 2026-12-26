# NeMo-Bill System Architecture

```mermaid
flowchart LR
    INV["Invoices / PDFs"] --> DOC["LayoutLMv3 / Donut"]
    ERP["PO / GRN / ERP State"] --> FAP["Flow-Adhering Planner"]
    DOC --> FAP --> NORM["Schema & Currency Normalizer"] --> TAX["Tax & Rounding Engine"] --> LHDN["LHDN Validation Gate"]
    LHDN -->|Pass| LEDGER["Idempotent Ledger Commit"]
    LHDN -->|Quarantine| AUDIT["Exception Queue"]
```
