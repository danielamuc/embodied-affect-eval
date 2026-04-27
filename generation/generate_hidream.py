"""Generate HiDream-I1 (latest open frontier) via HuggingFace Inference Providers."""

import os
import sys
import time

from huggingface_hub import InferenceClient

from _common import PROMPTS, ASPECT_RATIOS, image_path, log_generation


MODEL = "hidream"
HF_MODEL_ID = "HiDream-ai/HiDream-I1-Full"


def _client() -> InferenceClient:
    return InferenceClient(token=os.environ["HF_TOKEN"], timeout=300)


def generate_one(slug: str, prompt: str) -> dict:
    out = image_path(MODEL, slug)
    width, height = ASPECT_RATIOS[slug]
    print(f"  [{MODEL}/{slug}] requesting {HF_MODEL_ID} {width}x{height} ...", flush=True)
    last_err = None
    for attempt in range(6):
        try:
            client = _client()
            img = client.text_to_image(
                prompt,
                model=HF_MODEL_ID,
                width=width,
                height=height,
            )
            img.save(out)
            print(f"    saved -> {out.relative_to(out.parent.parent.parent)}", flush=True)
            log_generation(
                MODEL, slug, prompt,
                provider="huggingface_inference",
                hf_model=HF_MODEL_ID,
                width=width, height=height,
            )
            return {"path": str(out)}
        except Exception as e:
            last_err = e
            wait = 30 * (attempt + 1)  # 30, 60, 90, 120, 150, 180s back-off
            print(f"    attempt {attempt + 1} failed: {type(e).__name__}; retry in {wait}s", flush=True)
            if attempt < 5:
                time.sleep(wait)
    raise last_err  # type: ignore[misc]


def generate_all() -> None:
    for slug, prompt in PROMPTS.items():
        generate_one(slug, prompt)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        slug = sys.argv[1]
        if slug not in PROMPTS:
            print(f"Unknown slug: {slug}. Options: {list(PROMPTS)}")
            sys.exit(1)
        generate_one(slug, PROMPTS[slug])
    else:
        generate_all()
