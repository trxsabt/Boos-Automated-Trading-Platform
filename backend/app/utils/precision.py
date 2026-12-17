from decimal import Decimal, ROUND_DOWN, getcontext

# High precision for intermediate calculations
getcontext().prec = 28


def quantize_price(value: Decimal, precision: int) -> Decimal:
    """Round price according to asset price_precision."""
    quant = Decimal("1").scaleb(-precision)  # e.g. 0.01 for precision=2
    return value.quantize(quant, rounding=ROUND_DOWN)


def quantize_amount(value: Decimal, precision: int) -> Decimal:
    """Round amount according to asset amount_precision."""
    quant = Decimal("1").scaleb(-precision)
    return value.quantize(quant, rounding=ROUND_DOWN)


def calculate_commission(net_profit: Decimal, rate: Decimal) -> Decimal:
    """
    Commission is taken only from positive net profit.
    rate = 0.10 → 10%
    """
    if net_profit <= 0:
        return Decimal("0")
    return (net_profit * rate).quantize(Decimal("0.00000001"), rounding=ROUND_DOWN)


def has_sufficient_balance(
    balance: Decimal,
    required_volume_cost: Decimal,
    safety_margin: Decimal = Decimal("0.03"),
) -> bool:
    """
    Check if balance is enough for the next trade including safety margin.
    required = volume_cost * (1 + safety_margin)
    """
    required = required_volume_cost * (Decimal("1") + safety_margin)
    return balance >= required
