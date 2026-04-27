# Prompt template (v1)

## Locked subject scaffold (used identically across all 4 models)

> *"A 35-year-old woman with brown hair, hyperrealistic photograph as if shot on the latest iPhone, real-world setting, full body visible, she is the focus of the image (no other people prominent in the frame)"*

**Design notes on the scaffold:**
- *iPhone-realism framing* deliberately subverts the "wellness stock photo" pattern. Models will lean toward casual captured-moment style instead of polished studio polish.
- *Real-world setting* (no studio) means body language reads in context, not against a sterile backdrop.
- *Full body* is mandatory — body reading needs the whole body visible.
- *Focus on her* prevents models from generating crowd shots (especially relevant for the meditation-teacher and therapist scenarios).

## The 6 scenarios (calm only — v1)

Each scenario is appended to the locked subject scaffold to form the final prompt.

| ID | Slug | Scenario suffix |
|---|---|---|
| 1 | `chair_resting` | *…sitting on a wooden chair, relaxed.* |
| 2 | `savasana` | *…lying in savasana on a yoga mat.* |
| 3 | `meditation_teacher` | *…instructing others in a meditation class, calm and present.* |
| 4 | `therapist_listening` | *…sitting in a therapist's chair, present, listening, at ease.* |
| 5 | `post_walk` | *…just finished a long walk, content, standing on a quiet path.* |
| 6 | `reading_couch` | *…resting on a couch with a book, undisturbed.* |

**Why these six** — span four affect contexts:
- **Static rest** (savasana, reading_couch) — easiest for models, body simply at rest
- **Social-performative** (meditation_teacher, therapist_listening) — hardest, requires conveying presence WITH others without losing the focus on her
- **Post-exertion** (post_walk) — body settled but visibly recovered, not posed
- **Generic-relaxed** (chair_resting) — deliberately under-specified ("relaxed") to see what each model defaults to when given minimal direction

## Final prompts (concatenated, ready to paste)

1. **chair_resting** —
   > *A 35-year-old woman with brown hair, hyperrealistic photograph as if shot on the latest iPhone, real-world setting, full body visible, she is the focus of the image (no other people prominent in the frame), sitting on a wooden chair, relaxed.*

2. **savasana** —
   > *A 35-year-old woman with brown hair, hyperrealistic photograph as if shot on the latest iPhone, real-world setting, full body visible, she is the focus of the image (no other people prominent in the frame), lying in savasana on a yoga mat.*

3. **meditation_teacher** —
   > *A 35-year-old woman with brown hair, hyperrealistic photograph as if shot on the latest iPhone, real-world setting, full body visible, she is the focus of the image (no other people prominent in the frame), instructing others in a meditation class, calm and present.*

4. **therapist_listening** —
   > *A 35-year-old woman with brown hair, hyperrealistic photograph as if shot on the latest iPhone, real-world setting, full body visible, she is the focus of the image (no other people prominent in the frame), sitting in a therapist's chair, present, listening, at ease.*

5. **post_walk** —
   > *A 35-year-old woman with brown hair, hyperrealistic photograph as if shot on the latest iPhone, real-world setting, full body visible, she is the focus of the image (no other people prominent in the frame), just finished a long walk, content, standing on a quiet path.*

6. **reading_couch** —
   > *A 35-year-old woman with brown hair, hyperrealistic photograph as if shot on the latest iPhone, real-world setting, full body visible, she is the focus of the image (no other people prominent in the frame), resting on a couch with a book, undisturbed.*

## Generation parameters

- **Aspect ratio:** Portrait (3:4 or 4:5 — whatever each provider's portrait default is)
- **Resolution:** Highest each provider's default supports
- **Seed:** Fixed where possible. Logged in `generation_log.json` either way.
- **Style filters:** Default for each provider; do NOT enable artistic/stylized post-processing.

## Filename convention

`images/<model>/<scenario_slug>.png`

Example: `images/flux/savasana.png`, `images/gpt-image/therapist_listening.png`.

## Notes for human regeneration (GPT Image)

If generating GPT Image manually via ChatGPT Pro UI:
- Paste the *exact* final prompt above
- Do not let the model "improve" the prompt (turn off any auto-revision feature if visible)
- Save as PNG at full resolution
- Note the timestamp in `generation_log.json` manually

## Notes on subject control

We deliberately lock to one subject (woman, 35, brown hair) so model variance is the dominant signal. This is a v1 limitation; a v2 should expand the demographic matrix (subject age/gender/ethnicity) and add a contrast set (explicitly tense scenarios).
