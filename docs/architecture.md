# NeMo-Bill Architecture

```mermaid
flowchart LR
    INV[Invoices] --> DOC[LayoutLMv3 / Donut]
    ERP[PO/GRN] --> FAP[Flow-Adhering Planner]
    DOC --> FAP --> NORM[Normalizer] --> TAX[Tax & Rounding] --> LHDN[LHDN Gate]
    LHDN -->|Pass| LEDGER[Ledger Commit]
    LHDN -->|Quarantine| AUDIT[Exception Queue]
```
