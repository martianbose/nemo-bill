from dataclasses import dataclass

@dataclass(frozen=True)
class PlanDecision:
    invoice_id: str
    route: str
    reason: str
    errors: tuple[str, ...] = ()

def plan_resolution(invoice_id: str, has_po_match: bool, guardrail_errors: list[str] | None = None) -> PlanDecision:
    errs = tuple(guardrail_errors or ())
    reasons: list[str] = []
    if not has_po_match:
        reasons.append("ERR_MISSING_PO_MATCH")
    reasons.extend(errs)
    if reasons:
        return PlanDecision(invoice_id=invoice_id, route="quarantine", reason=";".join(reasons), errors=tuple(reasons))
    return PlanDecision(invoice_id=invoice_id, route="deterministic_gate", reason="ok", errors=())
