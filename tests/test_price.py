from factory_proof import format_price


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