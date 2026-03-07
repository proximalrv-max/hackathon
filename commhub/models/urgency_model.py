import re
from typing import float
from ..config import URGENCY_KEYWORDS


class UrgencyModel:
    """Simple keyword‑based urgency scorer (0‑1)."""

    @staticmethod
    def score(message: str) -> float:
        lowered = message.lower()
        score = 0.0

        for level, keywords in URGENCY_KEYWORDS.items():
            weight = {"high": 1.0, "medium": 0.5, "low": 0.2}[level]
            if any(k in lowered for k in keywords):
                score = max(score, weight)

        # Bonus: presence of dates/times like "today", "tomorrow", "24h"
        if re.search(r"\b(today|tomorrow|24h|hour|minute)\b", lowered):
            score = max(score, 0.6)

        return round(score, 2)