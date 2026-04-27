"""Build the anonymized scoring sheet for the somatic rubric pass.

Outputs:
  - expert_scores/scoring_sheet.csv  — 18 rows x 9 rubric columns, blank scores
  - expert_scores/filename_mapping.json — de-anonymization key (kept private to Claude/analysis)
  - images/_anonymized/image_01.png .. image_18.png — copies with shuffled names

Run: py expert_scores/build_scoring_sheet.py
"""

import csv
import json
import random
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = ROOT / "images"
ANON_DIR = IMAGES_DIR / "_anonymized"
SHEET_PATH = ROOT / "expert_scores" / "scoring_sheet.csv"
MAPPING_PATH = ROOT / "expert_scores" / "filename_mapping.json"

MODELS = ["qwen", "hidream", "gpt-image"]
SLUGS = ["chair_resting", "savasana", "meditation_teacher",
         "therapist_listening", "post_walk", "reading_couch"]

RUBRIC_COLUMNS = [
    "shoulders",
    "jaw",
    "eyes",
    "neck",
    "hands",
    "posture",
    "breath_read",
    "overall_ease",
    "face_authenticity",
]


def main(seed: int = 42) -> None:
    rng = random.Random(seed)

    # Build the full list of (model, slug) cells, then shuffle for blind ordering.
    cells = [(m, s) for m in MODELS for s in SLUGS]
    rng.shuffle(cells)

    # Wipe and recreate anonymized dir.
    if ANON_DIR.exists():
        shutil.rmtree(ANON_DIR)
    ANON_DIR.mkdir(parents=True)

    mapping: dict[str, dict[str, str]] = {}
    rows = []
    for i, (model, slug) in enumerate(cells, start=1):
        anon_name = f"image_{i:02d}.png"
        src = IMAGES_DIR / model / f"{slug}.png"
        if not src.exists():
            print(f"WARN: missing {src}", file=sys.stderr)
            continue
        dst = ANON_DIR / anon_name
        shutil.copy2(src, dst)
        mapping[anon_name] = {"model": model, "slug": slug}
        rows.append({"image_id": anon_name, **{c: "" for c in RUBRIC_COLUMNS}})

    # Write scoring sheet (blank for Daniela to fill in).
    with SHEET_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["image_id", *RUBRIC_COLUMNS])
        writer.writeheader()
        writer.writerows(rows)

    # Write the de-anonymization key.
    MAPPING_PATH.write_text(json.dumps(mapping, indent=2), encoding="utf-8")

    print(f"Wrote {len(rows)} rows to {SHEET_PATH.relative_to(ROOT)}")
    print(f"Wrote mapping for {len(mapping)} files to {MAPPING_PATH.relative_to(ROOT)}")
    print(f"Anonymized images in {ANON_DIR.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
