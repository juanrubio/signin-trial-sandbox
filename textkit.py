"""Small text helpers. Only the Python standard library."""

import unicodedata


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


def wrap_text(text: str, width: int) -> str:
    """Wrap each line at word boundaries. Keep long words and empty lines."""
    if width < 1:
        raise ValueError("width must be at least 1")

    lines = []
    for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        words = []
        length = 0
        for word in line.split():
            if words and length + 1 + len(word) > width:
                lines.append(" ".join(words))
                words = []
                length = 0
            if words:
                length += 1
            words.append(word)
            length += len(word)
        lines.append(" ".join(words))
    return "\n".join(lines)


def slugify(text: str) -> str:
    """Return the lower-case words of the text, joined with a hyphen.

    A word is a run of letters, digits and combining marks.
    """
    kept = (c if unicodedata.category(c)[0] in "LMN" else " " for c in text.lower())
    return "-".join("".join(kept).split())


def unslugify(text: str) -> str:
    """Return the words of a hyphenated text, joined with one space."""
    return " ".join(text.replace("-", " ").split())


def truncate_words(text: str, count: int) -> str:
    """Return up to the first `count` words, joined with one space."""
    if count < 0:
        raise ValueError("count must not be negative")
    return " ".join(text.split()[:count])
