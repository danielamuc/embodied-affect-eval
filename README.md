# Embodied Affect Eval for AI image generation

> *AI knows how to smile. Does it know how to be calm?*

A short experiment testing whether AI image models generate humans whose **bodies** actually transmit calm — or whether they only learn to perform the surface markers of it.

Three frontier image models, six "calm" scenarios, two crowd questions on Rapidata's free tier, plus a 9-dimension somatic rubric scored by a domain expert. **1,800 votes from 192 countries**, total spend **~$5**.

## The question

AI image generation is now used heavily by wellness, mental-health, and mindfulness apps. Standard image-eval benchmarks score photorealism, prompt alignment, aesthetic quality, and anatomical correctness — but almost none score **embodied affect**, i.e., whether the body in an image actually transmits the state it's supposed to.

The hypothesis: AI models trained on stock and lifestyle photography learn the *surface markers* of relaxation (soft smile, "relaxed pose," spa setting) without the underlying body state. The crowd's body responds to that mismatch *before* their conscious mind catches it.

## Method

**Models tested** (3 frontier, lab-spread):

| Lab | Model | Access |
|---|---|---|
| OpenAI | GPT Image | ChatGPT Pro UI (manual) |
| Alibaba | Qwen-Image-2512 (Dec 2025) | HuggingFace Inference Providers |
| HiDream | HiDream-I1-Full | HuggingFace Inference Providers |

**Six calm scenarios**, identical prompt scaffold across all three models (35-year-old woman, brown hair, hyperrealistic photograph). See [prompts/prompt_template.md](prompts/prompt_template.md) for full prompts.

**Two crowd questions**, both pairwise (within-scenario combinations), 50 votes per pair:

- **Perceived:** *"Which person looks more relaxed?"* — surface, conscious judgment
- **Body-felt:** *"Which person makes you feel more at ease just by looking at them?"* — embodied co-regulation

**Plus an expert column:** all 18 images scored blind on a 9-dimension somatic rubric (shoulders, jaw, eyes, neck, hands, posture, breath read, overall ease, face authenticity).

## Headline findings

| Model | Perceived winrate | Body-felt winrate |
|---|---|---|
| **GPT Image** | **67.3%** | **60.3%** |
| HiDream | 47.5% | 50.6% |
| Qwen | 35.2% | 39.1% |

- **GPT Image won both**, and the expert rubric agreed (4 of 5 top-scoring images were GPT Image)
- The body-felt question **compresses margins** — GPT Image's lead shrinks 32 → 21 pts vs Qwen
- **3 of 18 image pairs flip winners** between perceived and body-felt — all three flips happen near the 50/50 line
- Expert rubric correlates marginally better with body-felt (r = 0.377) than perceived (r = 0.356)

Modest, directional support for the hypothesis. See [writeup/AI-Body-Language.pdf](writeup/AI-Body-Language.pdf) for the full writeup with the 18 images.

## Artifacts in this repo

```
.
├── README.md                              # this file
├── EXPERIMENT_DESIGN.md                   # hypothesis + decision rule (pre-registered)
├── prompts/
│   ├── prompt_template.md                 # the locked subject + 6 scenario variants
│   └── generation_log.json                # auto-populated: model, prompt, seed, timestamp
├── images/
│   ├── qwen/                              # 6 PNGs from Qwen-Image-2512
│   ├── hidream/                           # 6 PNGs from HiDream-I1-Full
│   ├── gpt-image/                         # 6 PNGs from GPT Image (manual)
│   └── _anonymized/                       # 18 PNGs with shuffled filenames (for blind scoring)
├── generation/
│   ├── _common.py                         # shared utilities (load env, log, prompts)
│   ├── generate_qwen.py                   # Qwen via HF Inference Providers
│   ├── generate_hidream.py                # HiDream via HF Inference Providers
│   └── smoke_test.py                      # auth check on all 4 APIs
├── rapidata/
│   ├── submit_orders.py                   # submits both pairwise batches
│   ├── poll_results.py                    # polls + dumps raw JSON
│   ├── submitted_orders.json              # order IDs (post-submission)
│   └── results_raw/                       # raw per-vote results from Rapidata
│       ├── naive.json
│       └── body_felt.json
├── expert_scores/
│   ├── rubric.md                          # the 9-dimension somatic rubric
│   ├── build_scoring_sheet.py             # generates anonymized scoring sheet + mapping
│   ├── scoring_sheet.csv                  # 18 rows × 9 dims, filled in
│   ├── scoring_sheet_deanonymized.csv     # joined with model identity, for analysis
│   ├── scoring_sheet_filled_in_Daniela.csv.xlsx  # Excel file actually filled in
│   └── filename_mapping.json              # de-anonymization key
├── analysis/
│   ├── analyze.py                         # end-to-end: parses results, produces all CSVs + charts
│   ├── pair_results.csv                   # per-pair vote counts, both questions
│   ├── wins_long.csv                      # per-model long format
│   ├── model_winrates.csv                 # overall winrates per model per question
│   ├── divergence.csv                     # the 3 pairs where naive vs body-felt disagree
│   └── expert_vs_crowd.csv                # joined: expert rubric + crowd winrates
├── writeup/
│   ├── AI-Body-Language.md                # the writeup source
│   ├── AI-Body-Language.pdf               # rendered (6 pages, with image gallery)
│   ├── AI-Body-Language.html              # rendered HTML (intermediate)
│   ├── print.css                          # styling for the PDF render
│   ├── gallery/                           # compressed thumbnails for the PDF gallery
│   ├── figures/                           # the 3 analysis charts
│   ├── website_project_entry.md           # drop-in TS for personal website
│   └── linkedin_post.md                   # (optional) social post draft
├── requirements.txt
├── .env.example
└── .gitignore
```

## Reproduce

```bash
# Clone the repo
git clone https://github.com/danielamuc/embodied-affect-eval.git
cd embodied-affect-eval

# Install deps
py -m pip install -r requirements.txt

# Set up credentials
cp .env.example .env
# Then fill in: RAPIDATA_CLIENT_ID, RAPIDATA_CLIENT_SECRET, HF_TOKEN
# (GOOGLE_API_KEY and FAL_KEY are not needed for the final pipeline)

# Verify auth
py generation/smoke_test.py

# Generate the 12 scripted images (Qwen + HiDream)
py generation/generate_qwen.py
py generation/generate_hidream.py
# GPT Image is generated manually via ChatGPT Pro UI — see prompts/prompt_template.md
# Save as images/gpt-image/<scenario_slug>.png

# Submit Rapidata orders
py rapidata/submit_orders.py

# Poll for results (or fetch them once they're ready)
py rapidata/poll_results.py

# Score the rubric (18 anonymized images)
py expert_scores/build_scoring_sheet.py
# Then fill in expert_scores/scoring_sheet.csv

# Run analysis
py analysis/analyze.py

# Render the PDF
pandoc writeup/AI-Body-Language.md -o writeup/AI-Body-Language.html --standalone --css writeup/print.css
# Then headless Chrome → PDF (see scripts in this README)
```

## Caveats

- **Sample size:** 18 images, 1,800 votes total. Directional signal only.
- **Single seed per cell.** Each (scenario × model) cell produced one image; results may not be robust to seed variance.
- **Locked subject demographics.** One persona (35-year-old woman, brown hair) means findings don't generalize across body types, ages, ethnicities.
- **Global mobile crowd, no targeting.** The free tier doesn't allow country or demographic filters. Cross-cultural cuts are post-hoc, not designed.
- **Three models, not the absolute frontier.** Flux 2.0 isn't yet supported by Rapidata's inference partners for text-to-image. Lineup is "as latest as the infrastructure allows."

## What I'd want next (i.e., the enterprise tier)

1. **Country-targeted samples** to test cross-cultural variation in what "calm body" reads as.
2. **Multiple seeds per cell** for robustness.
3. **Demographic matrix** — gender, age, ethnicity, body type — to test whether failure modes are uniform.
4. **A panel of trained somatic raters**, not just one. Inter-rater reliability becomes a real metric.
5. **A contrast set** (explicitly tense scenarios) to test whether models can render *honest* tension or only performed tension.
6. **Frontier closed models** (Flux 2.0, Imagen 4, etc.) where the API supports it.

## Built by

[Daniela Muc](https://personal-website-nine-azure-95.vercel.app/) — somatic-trained PM at the ETH MAS in AI & Digital Technology. Built as proof-of-work for Rapidata.ai outreach (April 2026).

The constraint of the free tier *is* the finding.
