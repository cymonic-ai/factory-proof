_CURRENCY_CONFIG = {
    "USD": ("$", 2),
    "EUR": ("€", 2),
    "GBP": ("£", 2),
    "JPY": ("¥", 0),
    "KRW": ("₩", 0),
}


def format_price(amount, currency):
    symbol, decimals = _CURRENCY_CONFIG[currency]
    amount = float(amount)
    if amount < 0:
        return f"-{symbol}{abs(amount):,.{decimals}f}"
    return f"{symbol}{amount:,.{decimals}f}"