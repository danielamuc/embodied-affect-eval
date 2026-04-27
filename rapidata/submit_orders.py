"""Submit two batches of pairwise comparisons to Rapidata.

Batch 1 — Naive:        "Which person looks more relaxed?"
Batch 2 — Body-felt:    "Which person makes you feel more at ease just by looking at them?"

Both batches use the same 18 pairs (within-scenario combinations of 3 models × 6 scenarios).

Run with --dry-run to print what would be submitted without actually submitting.
Run without flags to submit live.
"""

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from itertools import combinations
from pathlib import Path

from dotenv import load_dotenv
from rapidata import RapidataClient

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

IMAGES_DIR = ROOT / "images"
ORDER_RECORD_PATH = ROOT / "rapidata" / "submitted_orders.json"

SLUGS = ["chair_resting", "savasana", "meditation_teacher",
         "therapist_listening", "post_walk", "reading_couch"]
MODELS = ["qwen", "hidream", "gpt-image"]
RESPONSES_PER_PAIR = 50

NAIVE_INSTRUCTION = "Which person looks more relaxed?"
BODY_FELT_INSTRUCTION = "Which person makes you feel more at ease just by looking at them?"


def build_pairs() -> list[tuple[str, str, str, str, str]]:
    """Return list of (slug, model_a, model_b, path_a, path_b) for all 18 within-scenario pairs."""
    pairs = []
    for slug in SLUGS:
        for m_a, m_b in combinations(MODELS, 2):
            path_a = IMAGES_DIR / m_a / f"{slug}.png"
            path_b = IMAGES_DIR / m_b / f"{slug}.png"
            assert path_a.exists(), f"missing {path_a}"
            assert path_b.exists(), f"missing {path_b}"
            pairs.append((slug, m_a, m_b, str(path_a), str(path_b)))
    return pairs


def submit_one_batch(client: RapidataClient, name: str, instruction: str,
                     pairs: list[tuple[str, str, str, str, str]]) -> str:
    datapoints = [[p[3], p[4]] for p in pairs]
    metadata = [
        {
            "scenario": p[0],
            "model_a": p[1],
            "model_b": p[2],
            "pair_id": f"{p[0]}/{p[1]}_vs_{p[2]}",
        }
        for p in pairs
    ]
    print(f"\nSubmitting '{name}' with {len(datapoints)} pairs ...")
    order = client.order.create_compare_order(
        name=name,
        instruction=instruction,
        datapoints=datapoints,
        responses_per_datapoint=RESPONSES_PER_PAIR,
        private_metadata=metadata,
    ).run()
    order_id = order.id
    print(f"  order_id: {order_id}")
    return order_id


def main(dry_run: bool) -> None:
    pairs = build_pairs()
    print(f"Built {len(pairs)} pairs from {len(SLUGS)} scenarios x C({len(MODELS)},2) within-scenario combinations.")
    print(f"Per-pair vote target: {RESPONSES_PER_PAIR}")
    print(f"Total responses planned: {len(pairs)} pairs x 2 questions x {RESPONSES_PER_PAIR} votes = {len(pairs) * 2 * RESPONSES_PER_PAIR}")
    print()

    print("Pair list:")
    for i, (slug, m_a, m_b, _, _) in enumerate(pairs, start=1):
        print(f"  {i:2d}. {slug:25s}  {m_a} vs {m_b}")

    if dry_run:
        print("\n(dry-run: not submitting)")
        return

    client = RapidataClient(
        client_id=os.environ["RAPIDATA_CLIENT_ID"],
        client_secret=os.environ["RAPIDATA_CLIENT_SECRET"],
    )

    naive_order_id = submit_one_batch(
        client, "Body Language Eval — Naive", NAIVE_INSTRUCTION, pairs,
    )
    body_felt_order_id = submit_one_batch(
        client, "Body Language Eval — Body-Felt", BODY_FELT_INSTRUCTION, pairs,
    )

    record = {
        "submitted_at_utc": datetime.now(timezone.utc).isoformat(),
        "naive": {"order_id": naive_order_id, "instruction": NAIVE_INSTRUCTION},
        "body_felt": {"order_id": body_felt_order_id, "instruction": BODY_FELT_INSTRUCTION},
        "pairs": [{"scenario": p[0], "model_a": p[1], "model_b": p[2]} for p in pairs],
        "responses_per_pair": RESPONSES_PER_PAIR,
    }
    ORDER_RECORD_PATH.write_text(json.dumps(record, indent=2), encoding="utf-8")
    print(f"\nWrote order IDs to {ORDER_RECORD_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--dry-run", action="store_true", help="Don't submit, just preview")
    args = p.parse_args()
    main(dry_run=args.dry_run)
