"""The package's error contract: an unknown currency raises UnknownCurrencyError.

Callers catch this one error type, so every validation error the package raises for a
currency is it (a ValueError, naming the bad code).
"""

import pytest


def test_an_unknown_currency_raises_unknown_currency_error():
    from factory_proof import format_price
    from factory_proof.errors import UnknownCurrencyError

    assert issubclass(UnknownCurrencyError, ValueError)
    with pytest.raises(UnknownCurrencyError, match="ZZZ"):
        format_price(9.99, "ZZZ")
