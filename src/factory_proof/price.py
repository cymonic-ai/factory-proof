import math
from decimal import Decimal

from factory_proof.errors import UnknownCurrencyError

_CURRENCY_CONFIG = {
    "USD": ("$", 2),
    "EUR": ("€", 2),
    "GBP": ("£", 2),
    "JPY": ("¥", 0),
    "KRW": ("₩", 0),
}


def format_price(amount, currency):
    if amount is None:
        raise TypeError("amount must be a number")
    if isinstance(amount, complex):
        raise TypeError("amount must be a real numeric type")
    if not isinstance(amount, (int, float, Decimal)):
        raise TypeError("amount must be a numeric type (int, float, or Decimal)")
    if isinstance(amount, (float, Decimal)) and (math.isnan(amount) or math.isinf(amount)):
        raise ValueError("amount must be a finite number")
    if currency is None:
        raise TypeError("currency code must be a string")
    if currency == "":
        raise ValueError("currency code is empty or invalid")
    if currency not in _CURRENCY_CONFIG:
        raise UnknownCurrencyError(f"'{currency}' is not a valid ISO 4217 currency code")
    symbol, decimals = _CURRENCY_CONFIG[currency]
    if isinstance(amount, Decimal):
        quantized = amount.quantize(Decimal(10) ** -decimals)
        if amount < 0:
            return f"-{symbol}{float(abs(quantized)):,.{decimals}f}"
        return f"{symbol}{float(quantized):,.{decimals}f}"
    amount = float(amount)
    if amount < 0:
        return f"-{symbol}{abs(amount):,.{decimals}f}"
    return f"{symbol}{amount:,.{decimals}f}"