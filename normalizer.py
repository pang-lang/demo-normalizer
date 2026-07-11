"""Identifier normalization helpers."""


def normalize_identifier(value: str) -> str:
    """Return a normalized identifier suitable for URLs and package keys."""
    return value.replace("_", "-").replace(".", "-")
