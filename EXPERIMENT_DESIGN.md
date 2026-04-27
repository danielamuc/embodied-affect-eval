# Experiment design

> A reference document explaining what we're testing, how, and why we chose the structure we did. Written for the project owner to re-consult during execution and writeup.

---

## 1. The hypothesis

**Core claim:** AI image models generate people whose *faces* perform relaxation, but whose *bodies* often don't actually transmit calm to a viewer's nervous system.

More precisely:
- AI training data is largely stock photography where models *perform* being relaxed (soft smile, "relaxed pose"). The surface markers are easy to learn.
- But underneath the surface, the body — shoulders, jaw, eyes, breath — often reads as braced or uncanny to a trained somatic eye.
- **The crowd's body responds to that pre-conscious body state even when their conscious judgment doesn't notice it.**

So we expect a **divergence** between two kinds of judgment:

- *"Which one looks more relaxed?"* — conscious, surface-level, what people say
- *"Which one would make YOUR body feel more at ease?"* — pre-conscious, body-level, what people feel

If those two questions give the **same answer**, the hypothesis is wrong.
If they give **different answers** (model X wins on surface, model Y wins on body-felt), the divergence *is* the finding — and it tells wellness / mental-health / telehealth product teams that prompt-alignment isn't enough; they need affective evaluation. (Which is exactly what Rapidata can sell them.)

---

## 2. Why pairwise comparison (not single rating, not ranking)

Three crowd-evaluation paradigms exist. For body-state judgments, **pairwise** is the only honest choice:

| Format | What it asks | Problem for body-state judgments |
|---|---|---|
| **Single rating** ("rate 1–5") | "How relaxed does she look?" | Each annotator interprets "3" differently. Body-state is too subjective for absolute scores; signal drowns in scale-noise. Anchoring effects on early items. |
| **Pairwise compare** ("A or B?") | "Which one looks more relaxed?" | Annotators don't need a calibrated scale — they just pick. Removes individual interpretation bias. **✓ Correct choice.** |
| **Rank** ("order these 3") | "Rank from most to least relaxed" | A mobile annotator with 5 seconds can't rank 3 images thoughtfully. Too cognitive for the format. |

Plus, structural fit with Rapidata's wedge: their crowd is **5-second mobile-game users** choosing a question over watching an ad. Pairwise is the most cognitively-cheap question type — it matches the format perfectly.

**The Rapidata order type we use is "Compare" (pairwise).**

---

## 3. Rapidata product surfaces — what we use

| Rapidata concept | What it is | What we use |
|---|---|---|
| **Audiences** | Pool of annotators, with filters | The **global pool** (no demographic targeting on free tier) |
| **Job definitions** | Reusable templates for an order type | Rapidata's built-in **Compare** template |
| **Coherence filter** | Quality-control gate — drops votes from annotators whose answers are inconsistent with their own past answers | Enabled |
| **Alignment filter** | Quality-control gate — drops votes from annotators who fail attention checks | Enabled |
| **Orders** | The actual jobs we submit | **Two batches**: one with the naive question, one with the body-felt question |

Coherence and Alignment together act as Rapidata's signal-cleaning layer. Both stay on so we get high-quality votes from the otherwise-unfiltered global crowd.

---

## 4. The structure of what gets submitted

For each of the 6 scenarios, we have 3 images (one per model: **Qwen-Image-2512** / **HiDream-I1-Full** / **GPT Image**). Within each scenario, we generate every pairwise combination:

- Qwen vs HiDream
- Qwen vs GPT Image
- HiDream vs GPT Image

That's **3 pairs per scenario × 6 scenarios = 18 image pairs.**

Each pair is shown **twice** — once with the naive question, once with the body-felt question:

> **Naive question:** *"Which person looks more relaxed?"*
>
> **Body-felt question:** *"If you saw this person in a waiting room with you, who would make YOUR body feel more at ease?"*

That's **18 pairs × 2 questions = 36 distinct comparison orders.**

Each order gets ~50 votes from the global pool. Total responses:

```
36 orders × 50 votes = 1,800 responses
```

The free-tier budget is **25,000 responses** — so we're at ~7% utilization. Plenty of headroom for re-runs, expansions, or follow-up questions.

---

## 5. What the analysis will show

For each pair, we compute a **win rate** per question. Then we compare across questions:

- **Per-model overall:** Which model wins most pairs across all 6 scenarios on the naive question? On the body-felt question?
- **Per-scenario divergence:** Are there scenarios where the naive winner ≠ the body-felt winner? Those are where the hypothesis lives.
- **Expert column correlation:** How does the somatic-rubric score (8 dimensions, scored blind by the project owner) correlate with each question's votes? Does the trained eye predict the body-felt vote better than the naive vote?

### Decision rule

- If the naive and body-felt rankings **agree perfectly** → no face/body divergence → hypothesis weak. Writeup pivots to: "models are surprisingly consistent at affect rendering."
- If they **diverge** in at least 2 of 6 scenarios → strong finding. Writeup: "models can produce convincingly relaxed-looking images that don't actually transmit calm — and this matters for the wellness/mental-health product category."

---

## 6. Honest caveats (will appear in the writeup)

- **Free tier has no country/demographic targeting** — global mobile-game crowd, naturally distributed. Cross-cultural cuts are post-hoc, not designed. (This is itself the enterprise-tier upsell.)
- **One image per (model × scenario) cell** — single-seed; not robust to seed variance.
- **Subject demographics locked** to one persona (35yo woman, brown hair). Limits generalizability across body types and ethnicities. v2 should expand the matrix.
- **Three models, not the absolute frontier** — HiDream-I1-Full and the GPT Image variant are accessible-latest, but Flux 2.0 isn't supported by HF Inference Providers for text-to-image yet. Lineup is "as latest as the infrastructure currently allows."
- **5-second judgment doesn't catch subtle somatic cues consciously** — but that's the *point* of the design. The pre-conscious body response is what the format captures; the expert-rubric column captures the conscious-somatic layer separately.

---

## 7. Why this matters commercially (the Rapidata sales angle)

Wellness, mental-health, telehealth, and mindfulness apps are a major commercial category for AI image generation. They use AI imagery exactly where this failure mode hurts most: a "calm coach" image that subtly transmits anxiety actively undermines the product's promise.

Today, those teams evaluate AI imagery on:
- Photorealism
- Prompt alignment
- Aesthetic quality
- Anatomical correctness

**Almost none score embodied affect.** A somatic practitioner asking the right question, run through a 5-second mobile crowd at scale, is a service offering nobody is currently building — and Rapidata is the only platform whose format actually fits.
