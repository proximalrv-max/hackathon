from typing import List, Dict
from ..models import SenderModel


def enrich_sender(messages: List[Dict]) -> List[Dict]:
    """
    Add `sender_role` and `sender_name` fields to each message.
    """
    for msg in messages:
        role, name = SenderModel.identify(msg.get("body", "") + " " + msg.get("subject", ""))
        msg["sender_role"] = role
        msg["sender_name"] = name
    return messages