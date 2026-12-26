from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP

@dataclass(frozen=True)
class GuardrailResult:
    is_valid: bool
    computed_total: Decimal

def validate_invoice_totals(line_totals: list[Decimal], tax_total: Decimal, declared_total: Decimal, tol: Decimal = Decimal("0.05")) -> GuardrailResult:
    computed = (sum(line_totals, Decimal("0.00")) + tax_total).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return GuardrailResult(abs(computed - declared_total) <= tol, computed)
