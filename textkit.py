"""Small text helpers. Only the Python standard library."""


def shorten(text: str, limit: int) -> str:
    """Return the text, cut to at most `limit` characters."""
    if limit < 0:
        raise ValueError("limit must not be negative")
    return text[:limit]
