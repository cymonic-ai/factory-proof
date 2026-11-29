"""A small package the Cymonic app factory works on in its proof runs."""

from factory_proof.price import format_price
from factory_proof.text import slugify, truncate

__all__ = ["format_price", "slugify", "truncate"]
