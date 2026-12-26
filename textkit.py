"""Small text helpers. Only the Python standard library."""


def shorten(text: str, limit: int) -> str:
    """Return the text, cut to at most `limit` characters."""
    if limit < 0:
        raise ValueError("limit must not be negative")
    return text[:limit]


def title_case(text: str) -> str:
    """Uppercase the first letter of each whitespace-separated word."""
    result = []
    first_letter = True
    for char in text:
        if char.isspace():
            first_letter = True
        elif first_letter and char.isalpha():
            char = char.upper()
            first_letter = False
        result.append(char)
    return "".join(result)


def word_count(text: str) -> int:
    """Return the number of words, separated by any white space."""
    return len(text.split())


def is_blank(text: str) -> bool:
    """Return True if the text is empty or contains only whitespace."""
    return not text or text.isspace()


def count_lines(text: str) -> int:
    """Return the number of lines. A final line ending adds no line."""
    return len(text.splitlines())


def reverse_words(text: str) -> str:
    """Return the words in the opposite order, joined with one space."""
    return " ".join(reversed(text.split()))
