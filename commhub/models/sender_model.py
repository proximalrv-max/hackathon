import re
from typing import Tuple
from ..config import SENDER_KEYWORDS


class SenderModel:
    """Rule‑based sender identification."""

    @staticmethod
    def identify(message: str) -> Tuple[str, str]:
        """
        Returns a tuple (role, name_guess).

        *role* – one of 'tenant', 'landlord', 'contractor', 'prospect', or 'unknown'.
        *name_guess* – first capitalised word that looks like a name.
        """
        lowered = message.lower()
        role = "unknown"
        for candidate, keywords in SENDER_KEYWORDS.items():
            if any(k in lowered for k in keywords):
                role = candidate
                break

        # Very naive name extraction – first capitalised word after a greeting
        name_match = re.search(r"\b([A-Z][a-z]+(?:\s[A-Z][a-z]+)?)\b", message)
        name = name_match.group(1) if name_match else "Unknown"

        return role, name