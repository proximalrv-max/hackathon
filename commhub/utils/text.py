import re


def clean_whitespace(text: str) -> str:
    """Collapse multiple spaces, newlines, and trim."""
    return re.sub(r"\s+", " ", text).strip()