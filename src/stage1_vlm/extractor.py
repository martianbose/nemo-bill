from dataclasses import dataclass

@dataclass(frozen=True)
class ExtractedInvoice:
    invoice_id: str
    currency: str
    declared_total: float

def extract_invoice_stub(payload: dict) -> ExtractedInvoice:
    return ExtractedInvoice(str(payload["invoice_id"]), str(payload.get("currency", "MYR")).upper(), float(payload["declared_total"]))
