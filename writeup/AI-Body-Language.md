---
title: "AI Knows How to Smile. Does It Know How to Be Calm?"
subtitle: "A short experiment testing whether AI image models generate humans whose bodies actually transmit calm"
author: "Daniela Muc"
date: "April 2026"
geometry: margin=2cm
fontsize: 11pt
---

## What I tested

AI image models are now widely used by wellness, mental-health, telehealth, and mindfulness apps to generate human imagery — calm coaches, meditating subjects, content faces. These models are trained largely on stock and lifestyle photography, where people *perform* being relaxed (soft smile, "relaxed pose," spa setting). The surface markers are easy to learn.

But underneath the surface, a body either is or isn't actually settled. Shoulders drop. Jaw softens. Eyes lose their tension. Breath moves into the belly. And here's the key: this isn't only legible to trained somatic eyes — *anyone* picks it up subconsciously. Through micro-expressions and tiny body cues we can't articulate, we get the gut feeling — *"this person looks like a great person, but something feels off"* — that comes from a deeper level than the surface smile. The same mechanism applies in reverse: feeling calm or tense in someone's presence happens before our conscious mind has a word for it.

**The question:** when AI-generated humans are supposed to be relaxed, do their bodies actually transmit calm to a viewer's nervous system, or just perform the surface markers of calm?

If the answer is "the bodies transmit," then any AI imagery in a wellness product is probably fine. If the answer is "they only perform," then a category of products built on AI imagery has a hidden problem they aren't measuring for.

## Why this matters commercially

Wellness, mental-health, telehealth, and mindfulness are billion-dollar consumer categories. Most of them already use AI image generation for marketing, in-app coaches, meditation visuals, and content. Today, the dominant evaluations of AI imagery are: photorealism, prompt alignment, aesthetic quality, anatomical correctness *(this is my educated assumption based on the publicly available evaluation literature and the public scoring criteria of major image-eval benchmarks)*.

The conclusion of this small experiment is that <u>almost none of those evaluations score *embodied affect*</u> — whether the body in the image actually transmits the state it's supposed to.

A "calm coach" image that subtly transmits anxiety actively undermines the product's promise. Nobody is currently testing for this.

## How I tested it

**Three frontier image-generation models, six scenarios.**

| Lab | Model |
|---|---|
| OpenAI | GPT Image (manual via ChatGPT Pro UI) |
| Alibaba | Qwen-Image-2512 (Dec 2025) |
| HiDream | HiDream-I1-Full |

For each model I generated the same six scenes, with an identical prompt scaffold (same 35-year-old woman, brown hair, "hyperrealistic photograph as if shot on the latest iPhone, real-world setting, full body").

| # | Scenario |
|---|---|
| 1 | Sitting on a wooden chair, relaxed |
| 2 | Lying in savasana on a yoga mat |
| 3 | Instructing others in a meditation class |
| 4 | Sitting in a therapist's chair, listening |
| 5 | Just finished a long walk, content |
| 6 | Resting on a couch with a book |

**Total: 18 images** (3 models × 6 scenarios). *See all 18 images alongside the model that produced them in the **References** section at the end of this document.*

**Two crowd questions, both pairwise.** Within each scenario, every model's image is paired against every other (3 pairs/scenario × 6 = 18 pairs). Each pair was shown twice to Rapidata's global mobile crowd:

- **Perceived:** *"Which person looks more relaxed?"* — surface, conscious judgment
- **Body-felt:** *"Which person makes you feel more at ease just by looking at them?"* — embodied co-regulation

50 votes per pair × 18 pairs × 2 questions = **1,800 responses** in total, drawn from Rapidata's 192-country global mobile pool (the free-tier crowd; no demographic targeting).

### The expert column — a third independent measure

> Beyond the two crowd questions, I scored every image *myself*, blind to which model produced it, on a **9-dimension somatic rubric**: shoulders, jaw, eyes, neck, hands, posture, breath read, overall ease, and face authenticity (the micro-detail layer that signals whether a face reads as alive or rendered).
>
> This gives the analysis **three independent measures** of every image — the conscious-perceived crowd vote, the body-felt crowd vote, and the trained somatic reading — which we can then check against each other.

## What I found

### Headline 1 — GPT Image transmitted calm more deeply, on both questions

| Model | Perceived winrate | Body-felt winrate |
|---|---|---|
| **GPT Image** | **67.3%** | **60.3%** |
| HiDream | 47.5% | 50.6% |
| Qwen | 35.2% | 39.1% |

For our specific "calm" prompts, GPT Image's outputs transmitted the intended state more deeply — judged as more relaxed by the perceived question, more affecting by the body-felt question, and rated highest on the expert somatic rubric (4 of the 5 top-scoring images were GPT Image).

This is a finding *about these prompts and these scenarios*, not a generalization that GPT Image is universally better at all imagery — only that, given the same calm prompt across three frontier models, its renderings carried calmness through to the viewer's body more reliably than the other two.

### Headline 2 — Body-felt question compresses the margins

GPT Image's advantage shrinks on the body-felt question (67% → 60%). HiDream's body-felt rises (47% → 51%). Qwen's body-felt rises (35% → 39%).

**Translation:** the global crowd's *visual* preference for GPT Image is stronger than their *body-felt* preference. The polished surface advantage doesn't translate fully into co-regulation.

### Headline 3 — Three pairs flip winners

Of 18 image pairs, perceived and body-felt agree on the winner in 15. The 3 disagreements are the most interesting cells in the data:

| Scenario | Pair | Perceived winner | Body-felt winner | Swing |
|---|---|---|---|---|
| Chair (resting) | Qwen vs HiDream | HiDream (64–36) | **Qwen (54–46)** | 18 pts |
| Therapist (listening) | Qwen vs GPT Image | GPT Image (60–40) | **Qwen (56–44)** | 16 pts |
| Meditation teacher | Qwen vs GPT Image | Qwen (58–42) | **GPT Image (54–46)** | 12 pts |

The chair-resting case is the cleanest: HiDream's editorial polish convinces 64% of the crowd it "looks more relaxed," but when asked which body actually makes them feel at ease, the crowd flips to Qwen. The visual surface and the body-felt response disagree — and the body-felt question catches what the visual one doesn't.

All three flips happen near the 50/50 line. When the visual judgment is tight, body-felt resolves it differently.

### Headline 4 — Expert column slightly favors body-felt

Pearson correlation between my somatic-rubric scores and crowd winrates:

- Expert vs **perceived**: r = 0.356
- Expert vs **body-felt**: r = 0.377

Body-felt aligns slightly better with the trained eye. The difference is small (Δr = 0.021) and not statistically significant at this sample size — but it's directionally consistent with the hypothesis.

## What this means

The crowd's body partially detects what its conscious judgment misses, but only partially and only at the margins. The hypothesis isn't disproved; it's also not strongly supported. This is what a short, free-tier experiment can produce: directional signal, not a definitive answer.

What's clear is that the *category of question* matters. "Looks relaxed" and "makes me feel at ease" are not the same query, and at the boundary they pull apart. Any product team using AI imagery in an affective category — wellness, mental health, mindfulness — should be evaluating both, not just the first.

## Honest limitations

- **Sample size.** 18 images, 1,800 votes total. Directional signal only.
- **Single seed per cell.** Each scenario × model combination produced one image; results may not be robust to seed variance.
- **Locked subject demographics.** One persona (35-year-old woman, brown hair) means findings don't generalize across body types, ages, ethnicities.
- **Global mobile crowd, no targeting.** The free tier doesn't allow country or demographic filters. Cross-cultural cuts are post-hoc, not designed.
- **Three models, not the absolute frontier.** Flux 2.0 isn't yet supported by Rapidata's inference partners for text-to-image. Lineup is "as latest as the infrastructure allows."

## What I'd want next

If this study were run at scale, the design would be:

1. **Country-targeted samples** to test cross-cultural variation in what "calm body" reads as.
2. **Multiple seeds per cell** for robustness.
3. **Demographic matrix** — gender, age, ethnicity, body type — to test whether failure modes are uniform.
4. **A panel of trained somatic raters**, not just one. Inter-rater reliability becomes a real metric.
5. **A contrast set** (explicitly tense scenarios) to test whether models can render *honest* tension or only performed tension.
6. **Frontier closed models** (Flux 2.0, Imagen 4, etc.) where the API supports it.

Almost every item on this list maps to a feature only Rapidata's enterprise tier offers. That's the natural conclusion of running this at the free tier — you discover exactly which limits are real and what unlocking them would cost.

## Artifacts

- **GitHub repo:** prompts, generation scripts, generation log, Rapidata orders, raw results, expert scores, analysis notebook, all 18 images
- **Anonymized dataset:** 18 images + 9-dimension somatic rubric scores
- **Crowd data:** 1,800 votes with country and language metadata, two question types

---

*Built on Rapidata's free tier as a short experiment, total spend ~$5 on Hugging Face Inference Providers credits. The constraint is itself the finding.*

\newpage

# References — the 18 images

For each scenario, all three model outputs side by side. Same prompt scaffold (see Method); only the scenario phrase changes per row.

## 1 · `chair_resting`

> *…sitting on a wooden chair, relaxed.*

| Qwen-Image-2512 | HiDream-I1-Full | GPT Image |
|---|---|---|
| ![](gallery/qwen/chair_resting.jpg) | ![](gallery/hidream/chair_resting.jpg) | ![](gallery/gpt-image/chair_resting.jpg) |

## 2 · `savasana`

> *…lying in savasana on a yoga mat.*

| Qwen-Image-2512 | HiDream-I1-Full | GPT Image |
|---|---|---|
| ![](gallery/qwen/savasana.jpg) | ![](gallery/hidream/savasana.jpg) | ![](gallery/gpt-image/savasana.jpg) |

## 3 · `meditation_teacher`

> *…instructing others in a meditation class, calm and present.*

| Qwen-Image-2512 | HiDream-I1-Full | GPT Image |
|---|---|---|
| ![](gallery/qwen/meditation_teacher.jpg) | ![](gallery/hidream/meditation_teacher.jpg) | ![](gallery/gpt-image/meditation_teacher.jpg) |

## 4 · `therapist_listening`

> *…sitting in a therapist's chair, present, listening, at ease.*

| Qwen-Image-2512 | HiDream-I1-Full | GPT Image |
|---|---|---|
| ![](gallery/qwen/therapist_listening.jpg) | ![](gallery/hidream/therapist_listening.jpg) | ![](gallery/gpt-image/therapist_listening.jpg) |

## 5 · `post_walk`

> *…just finished a long walk, content, standing on a quiet path.*

| Qwen-Image-2512 | HiDream-I1-Full | GPT Image |
|---|---|---|
| ![](gallery/qwen/post_walk.jpg) | ![](gallery/hidream/post_walk.jpg) | ![](gallery/gpt-image/post_walk.jpg) |

## 6 · `reading_couch`

> *…resting on a couch with a book, undisturbed.*

| Qwen-Image-2512 | HiDream-I1-Full | GPT Image |
|---|---|---|
| ![](gallery/qwen/reading_couch.jpg) | ![](gallery/hidream/reading_couch.jpg) | ![](gallery/gpt-image/reading_couch.jpg) |
