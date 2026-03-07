import json
from pathlib import Path
from typing import List, Dict


def ingest_messages(source_path: Path) -> List[Dict]:
    """
    Load raw messages from a JSON file.
    Expected format per entry:
    {
        "id": "<unique id>",
        "timestamp": "2026-03-07T09:12:00Z",
        "subject": "...",
        "body": "...",
        "thread_id": "<optional thread identifier>"
    }
    """
    with source_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    # Normalise keys
    for msg in data:
        msg.setdefault("thread_id", msg["id"])  # fallback to self‑id
    return data