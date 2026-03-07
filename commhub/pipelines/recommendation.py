from typing import List, Dict
from ..models import ActionModel


def add_recommendation(messages: List[Dict]) -> List[Dict]:
    """
    Produce a short `recommended_action` string for each message.
    The `topic` is a very naive extraction – first sentence of the body.
    """
    for msg in messages:
        body = msg.get("body", "")
        # Grab first sentence as a quick “topic”
        topic = body.split(".")[0] if "." in body else body[:60] + "..."
        action = ActionModel.recommend(
            role=msg.get("sender_role", "unknown"),
            name=msg.get("sender_name", "Unknown"),
            topic=topic.strip()
        )
        msg["recommended_action"] = action
    return messages