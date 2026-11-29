import locale
from decimal import Decimal

import pytest

from factory_proof import format_price


def _locale_available(name):
    try:
        locale.setlocale(locale.LC_NUMERIC, name)
        locale.setlocale(locale.LC_NUMERIC, 'C.utf8')
        return True
    except locale.Error:
        return False


def test_format_price_usd_basic():
    assert format_price(9.99, "USD") == "$9.99"


def test_format_price_usd_with_thousands_separator():
    assert format_price(1234.56, "USD") == "$1,234.56"


def test_format_price_jpy_zero_decimals():
    assert format_price(1000, "JPY") == "¥1,000"


def test_format_price_eur_symbol_before():
    assert format_price(1234.56, "EUR") == "€1,234.56"


def test_format_price_krw_zero_decimals():
    assert format_price(1234, "KRW") == "₩1,234"


def test_format_price_int_coerced_to_two_decimals():
    assert format_price(42, "USD") == "$42.00"


def test_format_price_float_trailing_zeros():
    assert format_price(0.1, "USD") == "$0.10"


def test_format_price_gbp():
    assert format_price(1234.56, "GBP") == "£1,234.56"


def test_format_price_negative_usd():
    assert format_price(-9.99, "USD") == "-$9.99"


def test_format_price_negative_eur():
    assert format_price(-1234.56, "EUR") == "-€1,234.56"


def test_format_price_negative_jpy():
    assert format_price(-500, "JPY") == "-¥500"


def test_format_price_negative_small_usd():
    assert format_price(-0.01, "USD") == "-$0.01"


def test_format_price_zero_no_minus():
    assert format_price(0, "USD") == "$0.00"


def test_format_price_negative_krw():
    assert format_price(-1000, "KRW") == "-₩1,000"


def test_format_price_negative_gbp():
    assert format_price(-1500.00, "GBP") == "-£1,500.00"


def test_currency_none_raises():
    with pytest.raises(TypeError, match="currency code must be a string"):
        format_price(9.99, None)


def test_currency_empty_raises():
    with pytest.raises(ValueError, match="empty or invalid"):
        format_price(9.99, "")


def test_currency_invalid_code_raises():
    with pytest.raises(ValueError, match="ZZZ"):
        format_price(9.99, "ZZZ")


def test_amount_none_raises():
    with pytest.raises(TypeError, match="amount must be a number"):
        format_price(None, "USD")


def test_amount_nan_raises():
    with pytest.raises(ValueError, match="finite number"):
        format_price(float("nan"), "USD")


def test_amount_inf_raises():
    with pytest.raises(ValueError, match="finite number"):
        format_price(float("inf"), "USD")


def test_amount_string_raises():
    with pytest.raises(TypeError, match="numeric type"):
        format_price("9.99", "USD")


def test_amount_complex_raises():
    with pytest.raises(TypeError, match="real numeric type"):
        format_price(1 + 2j, "USD")


def test_valid_call_still_works():
    assert format_price(9.99, "USD") == "$9.99"


def test_format_price_decimal_usd_preserves_two_decimals():
    assert format_price(Decimal("0.10"), "USD") == "$0.10"


def test_format_price_decimal_eur():
    assert format_price(Decimal("9.99"), "EUR") == "€9.99"


def test_format_price_decimal_trailing_zero():
    assert format_price(Decimal("0.30"), "USD") == "$0.30"


def test_format_price_decimal_jpy_zero_decimals():
    assert format_price(Decimal("1000.00"), "JPY") == "¥1,000"


def test_format_price_decimal_high_precision_rounding():
    assert format_price(Decimal("1.23456789"), "USD") == "$1.23"


def test_format_price_decimal_negative():
    assert format_price(Decimal("-5.00"), "USD") == "-$5.00"


def test_format_price_float_regression():
    result = format_price(0.1 + 0.2, "USD")
    assert isinstance(result, str)


@pytest.mark.skipif(not _locale_available('de_DE'), reason="de_DE locale not installed")
def test_format_price_locale_de_de():
    assert format_price(1234.56, 'EUR', locale='de_DE') == '€1.234,56'


def test_format_price_locale_default_no_argument():
    assert format_price(9.99, 'USD') == '$9.99'


def test_format_price_locale_invalid_raises():
    with pytest.raises(ValueError, match='xx_XX'):
        format_price(9.99, 'USD', locale='xx_XX')


@pytest.mark.skipif(not _locale_available('de_DE'), reason="de_DE locale not installed")
def test_format_price_locale_decimal_de_de():
    from decimal import Decimal
    assert format_price(Decimal('1234.56'), 'EUR', locale='de_DE') == '€1.234,56'


@pytest.mark.skipif(not _locale_available('ja_JP'), reason="ja_JP locale not installed")
def test_format_price_locale_jpy_ja_jp():
    assert format_price(1000, 'JPY', locale='ja_JP') == '¥1,000'


def test_format_price_zero_float():
    assert format_price(0.00, "USD") == "$0.00"


def test_format_price_zero_decimal():
    assert format_price(Decimal("0.00"), "USD") == "$0.00"


def test_format_price_large_value_usd():
    assert format_price(9999999.99, "USD") == "$9,999,999.99"


def test_format_price_large_value_usd_decimal():
    assert format_price(Decimal("9999999.99"), "USD") == "$9,999,999.99"


@pytest.mark.parametrize("amount,currency,expected", [
    (9.99, "USD", "$9.99"),
    (9.99, "EUR", "€9.99"),
    (1000, "JPY", "¥1,000"),
    (9.99, "GBP", "£9.99"),
    (1000, "KRW", "₩1,000"),
])
def test_format_price_covers_five_currencies(amount, currency, expected):
    assert format_price(amount, currency) == expected


def test_amount_decimal_nan_raises():
    with pytest.raises(ValueError, match="finite number"):
        format_price(Decimal("NaN"), "USD")


def test_amount_decimal_inf_raises():
    with pytest.raises(ValueError, match="finite number"):
        format_price(Decimal("Infinity"), "USD")


@pytest.mark.skipif(not _locale_available('de_DE'), reason="de_DE locale not installed")
def test_format_price_locale_negative_de_de():
    assert format_price(-1234.56, 'EUR', locale='de_DE') == '-€1.234,56'


@pytest.mark.skipif(not _locale_available('de_DE'), reason="de_DE locale not installed")
def test_format_price_locale_decimal_negative_de_de():
    assert format_price(Decimal('-1234.56'), 'EUR', locale='de_DE') == '-€1.234,56'
