from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
import re

TIN_RE = re.compile(r"^(?:C|IG|OG|SG|TC)?\d{9,12}$")
ALLOWED_CURRENCIES = {"MYR", "USD", "SGD", "EUR", "GBP"}
ALLOWED_TAX_RATES = {Decimal("0.00"), Decimal("0.06"), Decimal("0.08"), Decimal("0.10")}

@dataclass(frozen=True)
class GuardrailResult:
    is_valid: bool
    computed_total: Decimal
    errors: list[str]

def validate_tin(tin: str) -> bool:
    return bool(TIN_RE.match(tin.strip().upper()))

def validate_invoice_guardrails(line_totals: list[Decimal], tax_rate: Decimal, declared_total: Decimal, currency: str = "MYR", tin: str = "C1234567890", tol: Decimal = Decimal("0.05")) -> GuardrailResult:
    errors: list[str] = []
    curr = currency.strip().upper()
    if curr not in ALLOWED_CURRENCIES:
        errors.append(f"ERR_CURRENCY:{curr}")
    if not validate_tin(tin):
        errors.append("ERR_TIN_FORMAT")
    if tax_rate not in ALLOWED_TAX_RATES:
        errors.append(f"ERR_TAX_RATE:{tax_rate}")
    if not line_totals:
        errors.append("ERR_NO_LINE_ITEMS")
    subtotal = sum(line_totals, Decimal("0.00"))
    tax_amount = (subtotal * tax_rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    computed = (subtotal + tax_amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if abs(computed - declared_total) > tol:
        errors.append(f"ERR_TOTAL_MISMATCH:{computed}!={declared_total}")
    return GuardrailResult(not errors, computed, errors)

def validate_invoice_totals(line_totals: list[Decimal], tax_total: Decimal, declared_total: Decimal, tol: Decimal = Decimal("0.05")) -> GuardrailResult:
    errors: list[str] = []
    if not line_totals:
        errors.append("ERR_NO_LINE_ITEMS")
    computed = (sum(line_totals, Decimal("0.00")) + tax_total).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if abs(computed - declared_total) > tol:
        errors.append(f"ERR_TOTAL_MISMATCH:{computed}!={declared_total}")
    return GuardrailResult(not errors, computed, errors)
