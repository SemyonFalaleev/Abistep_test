from decimal import ROUND_HALF_UP, Decimal

TWOPLACES = Decimal("0.01")

def to_cents(x: Decimal | int | str | float) -> Decimal:
    return (Decimal(str(x))).quantize(TWOPLACES, rounding=ROUND_HALF_UP)