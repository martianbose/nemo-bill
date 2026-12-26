from dataclasses import dataclass

@dataclass(frozen=True)
class PlanDecision:
    invoice_id: str
    route: str

def plan_resolution(invoice_id: str, has_po_match: bool) -> PlanDecision:
    return PlanDecision(invoice_id, "deterministic_gate" if has_po_match else "quarantine")
