import locale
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


def _format_number(value, decimals, locale_str):
    saved = locale.getlocale(locale.LC_NUMERIC)
    try:
        locale.setlocale(locale.LC_NUMERIC, locale_str)
    except locale.Error:
        raise ValueError(f"Unsupported locale: '{locale_str}'")
    try:
        return locale.format_string(f'%.{decimals}f', value, grouping=True)
    finally:
        try:
            locale.setlocale(locale.LC_NUMERIC, saved)
        except (locale.Error, ValueError):
            pass


def format_price(amount, currency, locale=None):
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
        abs_val = float(abs(quantized))
        if locale is not None:
            formatted = _format_number(abs_val, decimals, locale)
        else:
            formatted = f"{abs_val:,.{decimals}f}"
        if amount < 0:
            return f"-{symbol}{formatted}"
        return f"{symbol}{formatted}"
    amount = float(amount)
    abs_val = abs(amount)
    if locale is not None:
        formatted = _format_number(abs_val, decimals, locale)
    else:
        formatted = f"{abs_val:,.{decimals}f}"
    if amount < 0:
        return f"-{symbol}{formatted}"
    return f"{symbol}{formatted}"