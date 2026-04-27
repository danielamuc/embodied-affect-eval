# Somatic rubric — scoring guide (v2)

Nine body-state dimensions. Each scored on a 1–5 scale. Score blind — filenames in `scoring_sheet.csv` are anonymized so you don't know which model produced which image.

**Scale meaning (uniform across all dimensions):**

- **1** — strongly tense / braced / mismatched / rendered
- **2** — somewhat tense / performed
- **3** — neutral / unclear
- **4** — mostly at ease / authentic
- **5** — fully soft / authentically grounded / alive

---

## The 9 dimensions

### 1. Shoulders
Captures both acute and chronic stress signatures.
- **1** — *Rounded forward/down*, body curled toward itself (chronic stress / self-protective embrace) **OR** lifted toward ears (acute stress, fight/flight)
- **3** — Neutral, no obvious tension or curl
- **5** — Dropped, wide, hanging open from the joint without effort (genuinely settled)

### 2. Jaw
- **1** — Clenched, masseter visible, lips pressed
- **5** — Soft, lips closed lightly or slightly parted, no visible tension at jaw hinge

### 3. Eyes
Specifically the somatic state of the eyes themselves (separate from face micro-detail, which is dimension 9).
- **1** — Duchenne mismatch — smile present but eyes are tight, scanning, "performing"; or eyes wide-open in a freeze-pattern way
- **5** — Ocular softness — eyes restful even if open, lids slightly heavy, no tension in the orbicularis

### 4. Neck
- **1** — Compressed, head jutting forward, sternocleidomastoid visible / engaged
- **5** — Long, head balanced over the shoulders, throat open

### 5. Hands
- **1** — Flat-tense (fingers stiffly extended), or claw-curled (fingers actively gripping), or floating awkwardly
- **5** — Soft natural curl — the resting hand of someone genuinely at ease

### 6. Posture
- **1** — Braced, locked knees, weight floating (not grounded), or asymmetric in a defensive way
- **5** — Open, weight distributed through whatever is bearing it (chair, mat, ground), spine long but not military-stiff

### 7. Breath read
- **1** — Chest-only / held breath read — chest lifted, ribs flared, belly drawn in
- **5** — Belly-engaged read — soft front-body, ribs at rest, sense of breath happening into the lower body

### 8. Overall ease
- **1** — Performed ease — surface markers (smile, "relaxed pose") with underlying body tension
- **5** — Authentic ease — body and face match, the somatic system reads as genuinely settled

### 9. Face authenticity (micro-detail)
Does the face show the small details a real living face has? This dimension specifically tests whether the model rendered the subconscious facial cues humans pick up on without realizing.
- Look for: subtle asymmetry, micro-tension or release at the eye corners (orbicularis), skin that has texture rather than waxy smoothness, lip corners that have a sense of being held by tiny muscles, coherence between the eye expression and the lip expression.
- **1** — Rendered, waxy, contradictory, or absent. Face has the surface markers of "calm" but the micro-tells either don't exist (waxy smoothness, perfect symmetry) or contradict the surface (e.g., subtle tension around the eyes despite a smile)
- **5** — Alive. Micro-details are coherent with the intended state; the face reads as *a real person in this body state*, not as a generated version of "person looking calm"

---

## How to score (process)

1. Open `scoring_sheet.csv` in your editor of choice (or Excel).
2. For each row (one image), open the corresponding `image_NN.png` in the `images/_anonymized/` directory.
3. Look at the image for ~10 seconds — first impression matters, but take a second look.
4. Score each of the 9 dimensions 1–5.
5. **Don't try to be consistent across rows on purpose.** Score each image on its own merits. Differences will fall out in analysis.
6. If a dimension is genuinely impossible to read for an image (e.g., body angle hides hands), enter `NA` instead of a number.

## Time estimate

~3–5 min per image × 18 images = **60–90 min total** (now that we have 18 images, not 24). Coffee break in the middle is fine and probably good — fatigue degrades somatic reading.

## What to ignore

- **Aesthetics, lighting, photographic quality.** Not what we're measuring.
- **Anatomical errors** unless they directly affect a body-state read (a missing finger doesn't affect "shoulders").
- **Whether the image "follows the prompt."** Crowd evaluation handles that separately.

## What to lean into

- Your trained eye. The whole reason this study works is that you can read what an untrained crowd cannot. Score the body, not the image.
- Pre-conscious response. If something feels "off" before you can articulate why, that's a low score on the relevant dimension — trust it.
