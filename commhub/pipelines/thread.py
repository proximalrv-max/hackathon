from collections import defaultdict
from typing import List, Dict


def group_by_thread(messages: List[Dict]) -> List[Dict]:
    """
    Attach a `thread_messages` list to each message containing all
    messages that share the same `thread_id`.
    """
    threads = defaultdict(list)
    for msg in messages:
        threads[msg["thread_id"]].append(msg)

    # Enrich each message with the full thread context (sorted by timestamp)
    for msg in messages:
        thread = sorted(threads[msg["thread_id"]], key=lambda m: m["timestamp"])
        msg["thread_messages"] = thread
    return messages