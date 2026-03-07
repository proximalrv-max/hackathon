#!/usr/bin/env python3
"""
CLI entry point – runs the full pipeline on the sample data
and prints a concise summary for each message.
"""

import argparse
from pathlib import Path
from .pipelines import (
    ingest_messages,
    group_by_thread,
    enrich_sender,
    enrich_urgency,
    add_recommendation,
)
from .utils.logger import logger


def run_pipeline(source: Path):
    logger.info("Ingesting messages from %s", source)
    msgs = ingest_messages(source)

    logger.info("Grouping by thread")
    msgs = group_by_thread(msgs)

    logger.info("Identifying senders")
    msgs = enrich_sender(msgs)

    logger.info("Scoring urgency")
    msgs = enrich_urgency(msgs)

    logger.info("Generating recommendations")
    msgs = add_recommendation(msgs)

    # Pretty‑print a summary table
    print("\n=== Communication Digest ===")
    for m in msgs:
        print(f"\nMessage ID   : {m['id']}")
        print(f"Sender       : {m['sender_role'].title()} ({m['sender_name']})")
        print(f"Urgency      : {m['urgency_score']}")
        print(f"Recommendation: {m['recommended_action']}")
        print("-" * 40)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the Property‑Manager Communication Hub")
    parser.add_argument(
        "--data",
        type=Path,
        default=Path(__file__).parent / "data" / "sample_messages.json",
        help="Path to JSON file containing raw messages",
    )
    args = parser.parse_args()
    run_pipeline(args.data)