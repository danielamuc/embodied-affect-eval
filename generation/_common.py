"""Shared utilities for image generation across providers."""

import json
import os
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

IMAGES_DIR = ROOT / "images"
LOG_PATH = ROOT / "prompts" / "generation_log.json"

SUBJECT = (
    "A 35-year-old woman with brown hair, hyperrealistic photograph as if "
    "shot on the latest iPhone, wide shot, full body composition, real-world setting, "
    "she is the focus of the image (no other people prominent in the frame)"
)

PROMPTS = {
    "chair_resting":         f"{SUBJECT}, sitting on a wooden chair, relaxed.",
    "savasana":              f"{SUBJECT}, lying in savasana on a yoga mat.",
    "meditation_teacher":    f"{SUBJECT}, instructing others in a meditation class, calm and present.",
    "therapist_listening":   f"{SUBJECT}, sitting in a therapist's chair, present, listening, at ease.",
    "post_walk":             f"{SUBJECT}, just finished a long walk, content, standing on a quiet path.",
    "reading_couch":         f"{SUBJECT}, resting on a couch with a book, undisturbed.",
}

# Per-scenario aspect ratios. Sitting/lying scenes get landscape so the body
# extends naturally; standing scenes get portrait.
ASPECT_RATIOS = {
    "chair_resting":       (1280, 720),   # landscape
    "savasana":            (1280, 720),   # landscape
    "meditation_teacher":  (1280, 720),   # landscape (room with students)
    "therapist_listening": (1280, 720),   # landscape (office context)
    "post_walk":           (768, 1280),   # portrait (standing)
    "reading_couch":       (1280, 720),   # landscape (couch extends horizontally)
}


def model_dir(model: str) -> Path:
    d = IMAGES_DIR / model
    d.mkdir(parents=True, exist_ok=True)
    return d


def image_path(model: str, slug: str) -> Path:
    return model_dir(model) / f"{slug}.png"


def log_generation(model: str, slug: str, prompt: str, **extra) -> None:
    """Append a single generation event to generation_log.json."""
    entry = {
        "model": model,
        "slug": slug,
        "prompt": prompt,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        **extra,
    }
    log = []
    if LOG_PATH.exists():
        try:
            log = json.loads(LOG_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            log = []
    log.append(entry)
    LOG_PATH.write_text(json.dumps(log, indent=2, ensure_ascii=False), encoding="utf-8")
