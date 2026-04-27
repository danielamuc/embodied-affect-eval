"""End-to-end analysis pipeline.

Reads:
  - rapidata/results_raw/naive.json
  - rapidata/results_raw/body_felt.json
  - expert_scores/scoring_sheet_deanonymized.csv
  - rapidata/submitted_orders.json   (for pair metadata)

Writes:
  - analysis/wins_long.csv             — per-pair win counts in long format
  - analysis/model_winrates.csv        — overall win-rate per model x question
  - analysis/divergence.csv            — per-pair where naive vs body-felt disagree
  - analysis/expert_correlation.csv    — correlation between expert rubric and crowd votes
  - writeup/figures/*.png              — charts

Run: py analysis/analyze.py
"""

import json
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT / "rapidata" / "results_raw"
ANALYSIS_DIR = ROOT / "analysis"
FIGURES_DIR = ROOT / "writeup" / "figures"
ANALYSIS_DIR.mkdir(exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

RUBRIC_COLS = ["shoulders", "jaw", "eyes", "neck", "hands", "posture",
               "breath_read", "overall_ease", "face_authenticity"]


def parse_one_question(path: Path, question_label: str) -> pd.DataFrame:
    """Returns one row per pair with model_a/model_b vote counts + ratio."""
    raw = json.loads(path.read_text(encoding="utf-8"))
    rows = []
    for entry in raw["results"]:
        meta = entry["privateMetadata"]
        # assetUrls is an ordered dict where key 0 corresponds to model_a's image,
        # key 1 to model_b's. Rapidata names them <slug>.png and <slug>.webp respectively.
        asset_keys = list(entry["assetUrls"].keys())
        a_key, b_key = asset_keys[0], asset_keys[1]
        votes_a = entry["aggregatedResults"].get(a_key, 0)
        votes_b = entry["aggregatedResults"].get(b_key, 0)
        total = votes_a + votes_b
        ratio_a = votes_a / total if total else 0.0
        rows.append({
            "question": question_label,
            "scenario": meta["scenario"],
            "model_a": meta["model_a"],
            "model_b": meta["model_b"],
            "pair_id": meta["pair_id"],
            "votes_a": votes_a,
            "votes_b": votes_b,
            "total_votes": total,
            "winrate_a": ratio_a,
            "winner": meta["model_a"] if votes_a > votes_b else meta["model_b"],
        })
    return pd.DataFrame(rows)


def to_per_model_long(df_pairs: pd.DataFrame) -> pd.DataFrame:
    """Convert pair-level winrate into per-model-per-question long format."""
    rows = []
    for _, r in df_pairs.iterrows():
        rows.append({
            "question": r.question, "scenario": r.scenario,
            "model": r.model_a, "opponent": r.model_b,
            "votes_won": r.votes_a, "votes_lost": r.votes_b,
            "winrate": r.winrate_a,
        })
        rows.append({
            "question": r.question, "scenario": r.scenario,
            "model": r.model_b, "opponent": r.model_a,
            "votes_won": r.votes_b, "votes_lost": r.votes_a,
            "winrate": 1.0 - r.winrate_a,
        })
    return pd.DataFrame(rows)


def main() -> None:
    # 1) Parse Rapidata results for both questions
    naive = parse_one_question(RESULTS_DIR / "naive.json", "naive")
    body = parse_one_question(RESULTS_DIR / "body_felt.json", "body_felt")
    pairs_long = pd.concat([naive, body], ignore_index=True)
    pairs_long.to_csv(ANALYSIS_DIR / "pair_results.csv", index=False)
    print(f"Wrote pair_results.csv ({len(pairs_long)} rows)")

    # 2) Per-model long format (each pair counted twice — once per model)
    long = pd.concat([
        to_per_model_long(naive),
        to_per_model_long(body),
    ], ignore_index=True)
    long.to_csv(ANALYSIS_DIR / "wins_long.csv", index=False)
    print(f"Wrote wins_long.csv ({len(long)} rows)")

    # 3) Overall win-rate per model per question
    model_winrates = (long.groupby(["question", "model"])
                          .agg(mean_winrate=("winrate", "mean"),
                               total_votes_won=("votes_won", "sum"),
                               total_votes=("votes_won", lambda s: s.sum() + long.loc[s.index, "votes_lost"].sum()))
                          .reset_index())
    model_winrates["overall_winrate"] = model_winrates["total_votes_won"] / model_winrates["total_votes"]
    model_winrates.to_csv(ANALYSIS_DIR / "model_winrates.csv", index=False)
    print(f"\n=== Win-rate per model per question ===")
    print(model_winrates.round(3).to_string(index=False))

    # 4) Divergence: per-pair, do naive and body-felt agree on the winner?
    naive_winner = naive[["pair_id", "winner"]].rename(columns={"winner": "naive_winner"})
    body_winner = body[["pair_id", "winner"]].rename(columns={"winner": "body_felt_winner"})
    div = naive_winner.merge(body_winner, on="pair_id")
    div["agree"] = div["naive_winner"] == div["body_felt_winner"]
    # Add scenario + winrates for context
    div = div.merge(
        naive[["pair_id", "scenario", "model_a", "model_b", "winrate_a"]]
            .rename(columns={"winrate_a": "naive_winrate_a"}),
        on="pair_id",
    ).merge(
        body[["pair_id", "winrate_a"]].rename(columns={"winrate_a": "body_felt_winrate_a"}),
        on="pair_id",
    )
    div.to_csv(ANALYSIS_DIR / "divergence.csv", index=False)
    n_agree = int(div["agree"].sum())
    print(f"\n=== Divergence ===")
    print(f"Agreement (same winner) on {n_agree}/{len(div)} pairs")
    print(div[~div["agree"]][["scenario", "model_a", "model_b",
                              "naive_winner", "body_felt_winner",
                              "naive_winrate_a", "body_felt_winrate_a"]].to_string(index=False))

    # 5) Expert-vs-crowd correlation
    expert = pd.read_csv(ROOT / "expert_scores" / "scoring_sheet_deanonymized.csv")
    expert["expert_mean"] = expert[RUBRIC_COLS].mean(axis=1)
    expert_compact = expert[["model", "scenario", "expert_mean"]]

    # For each model x scenario cell, compute mean naive winrate and body-felt winrate
    crowd = (long.groupby(["question", "model", "scenario"])
                 .agg(crowd_winrate=("winrate", "mean"))
                 .reset_index()
                 .pivot_table(index=["model", "scenario"], columns="question",
                              values="crowd_winrate")
                 .reset_index()
                 .rename(columns={"naive": "naive_winrate", "body_felt": "body_felt_winrate"}))
    expert_vs = expert_compact.merge(crowd, on=["model", "scenario"])
    expert_vs.to_csv(ANALYSIS_DIR / "expert_vs_crowd.csv", index=False)

    print(f"\n=== Expert vs crowd correlation (Pearson r) ===")
    print(f"Expert rubric vs Naive winrate:     r = {expert_vs['expert_mean'].corr(expert_vs['naive_winrate']):.3f}")
    print(f"Expert rubric vs Body-felt winrate: r = {expert_vs['expert_mean'].corr(expert_vs['body_felt_winrate']):.3f}")

    # ===== CHARTS =====

    # Chart 1: model winrate per question
    pivot = model_winrates.pivot(index="model", columns="question", values="overall_winrate")
    pivot = pivot.reindex(["gpt-image", "qwen", "hidream"])
    fig, ax = plt.subplots(figsize=(8, 5))
    pivot.plot(kind="bar", ax=ax, color=["#3b82f6", "#10b981"])
    ax.set_ylabel("Overall winrate")
    ax.set_title("Crowd winrate per model: naive vs body-felt question")
    ax.axhline(0.5, color="gray", linestyle="--", alpha=0.5)
    ax.set_ylim(0, 1)
    ax.legend(title="Question")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "fig1_model_winrates.png", dpi=150)
    plt.close()
    print(f"\nSaved {FIGURES_DIR / 'fig1_model_winrates.png'}")

    # Chart 2: scatter of expert mean vs each crowd winrate
    fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharey=True)
    for ax, col, label in [(axes[0], "naive_winrate", "Naive: 'looks more relaxed'"),
                           (axes[1], "body_felt_winrate", "Body-felt: 'makes you feel at ease'")]:
        for model in ["gpt-image", "qwen", "hidream"]:
            sub = expert_vs[expert_vs["model"] == model]
            ax.scatter(sub["expert_mean"], sub[col], label=model, s=80, alpha=0.7)
        r = expert_vs["expert_mean"].corr(expert_vs[col])
        ax.set_xlabel("Expert rubric mean (1–5)")
        ax.set_title(f"{label}\nr = {r:.3f}")
        ax.legend()
        ax.grid(alpha=0.3)
    axes[0].set_ylabel("Crowd winrate")
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "fig2_expert_vs_crowd.png", dpi=150)
    plt.close()
    print(f"Saved {FIGURES_DIR / 'fig2_expert_vs_crowd.png'}")

    # Chart 3: divergence per pair (naive winrate_a vs body-felt winrate_a)
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(div["naive_winrate_a"], div["body_felt_winrate_a"],
               c=["#3b82f6" if a else "#ef4444" for a in div["agree"]],
               s=100, alpha=0.7, edgecolors="black")
    ax.plot([0, 1], [0, 1], "--", color="gray", alpha=0.5)
    ax.axhline(0.5, color="gray", alpha=0.3)
    ax.axvline(0.5, color="gray", alpha=0.3)
    ax.set_xlabel("Naive winrate (model_a wins)")
    ax.set_ylabel("Body-felt winrate (model_a wins)")
    ax.set_title(f"Per-pair: naive vs body-felt judgment\n(red = winner disagreement: {len(div) - n_agree}/{len(div)})")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "fig3_divergence.png", dpi=150)
    plt.close()
    print(f"Saved {FIGURES_DIR / 'fig3_divergence.png'}")

    print(f"\nAll outputs written to {ANALYSIS_DIR.relative_to(ROOT)}/ and {FIGURES_DIR.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
