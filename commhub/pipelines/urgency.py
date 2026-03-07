from typing import List, Dict
from ..models import UrgencyModel


def enrich_urgency(messages: List[Dict]) -> List[Dict]:
    """
    Compute an urgency score (0‑1) and add `urgency_score`.
    """
    for msg in messages:
        score = UrgencyModel.score(msg.get("body", "") + " " + msg.get("subject", ""))
        msg["urgency_score"] = score
    return messages