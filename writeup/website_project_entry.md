# Personal-website project entry

Drop-in TypeScript object for [src/content/projects.ts](file:///c:/Users/danie/Projects/personal_website_site/src/content/projects.ts), matching the existing 5-entry structure (oneLine / intro / techStack / metrics / learnings / tags).

Append this object to the `projects` array (after `elberly`):

```ts
{
  id: "embodied-affect-eval",
  title: "Embodied Affect Eval for AI image generation",
  oneLine:
    "A short experiment with three frontier AI image models. Two crowd questions (Rapidata), 1,800 votes, one somatic-rubric expert — measuring the gap between visual calm and felt calm.",
  intro:
    "My interest in somatics and embodied practices — neuroplasticity, body-based stress regulation, the way we read calm or tension in someone's body before we have words for it — and my curiosity to test Rapidata's human-feedback platform — specifically whether their 5-second mobile-crowd format could capture body-felt, pre-conscious judgments at scale rather than only the surface visual ones standard image-eval benchmarks measure — are the two threads behind this experiment. AI image generation is now used heavily by wellness, mental-health, and mindfulness apps, and I wanted to test whether the bodies in AI-generated 'calm' imagery actually transmit calm to a viewer's nervous system, or only perform the surface markers of it.\n\nI generated 18 images — three frontier image models (GPT Image, Qwen-Image-2512, HiDream-I1-Full) × six 'calm' scenarios (savasana, meditation teacher, therapist listening, post-walk, reading on a couch, sitting in a chair) — using an identical prompt scaffold across all three models. Then I ran two pairwise crowd questions on Rapidata: 'Which person looks more relaxed?' (perceived) and 'Which person makes you feel more at ease just by looking at them?' (body-felt). 1,800 votes from 192 countries on the free-tier global mobile pool. Plus a third independent measure: I scored every image myself, blind to which model produced it, on a 9-dimension somatic rubric — shoulders, jaw, eyes, neck, hands, posture, breath read, overall ease, face authenticity.\n\nGPT Image won both questions (67% perceived, 60% body-felt), and the expert rubric agreed — 4 of the 5 top-scoring images were GPT Image. But the body-felt question compressed margins, and three of the 18 pairs flipped winners between the two questions: when the visual judgment was tight, the body-felt response resolved it differently. Modest, directional support for the hypothesis that 'looks calm' and 'feels calm' aren't the same query — and a clear case that the standard image-eval criteria (photorealism, prompt alignment, aesthetic quality, anatomical correctness) leave embodied affect unmeasured.",
  period: "April 2026",
  externalLink: { label: "Repo, writeup, & dataset (GitHub)", url: "https://github.com/<you>/embodied-affect-eval" },
  techStack: [
    "Python 3",
    "Rapidata SDK (Compare orders)",
    "HuggingFace Inference Providers",
    "Qwen-Image-2512 (Alibaba)",
    "HiDream-I1-Full",
    "GPT Image (OpenAI)",
    "pandas + matplotlib",
    "pandoc + Chrome headless (PDF)",
  ],
  metrics: [
    { label: "Crowd sample", value: "1,800 votes · 192 countries" },
    { label: "Images tested", value: "18 (3 models × 6 scenes)" },
    { label: "Total spend", value: "~$5 (HF Inference credits)" },
  ],
  learnings: [
    "The phrasing of an affective question changes what it measures. 'Looks more relaxed' (observer) and 'makes you feel more at ease just by looking at them' (experiencer) sound similar but pull different signals out of the same image — the second shifts the annotator from judging the person to noticing their own felt response.",
    "Pairwise comparison is the right primitive for body-state judgments at scale. 1–5 ratings drown in scale-noise; pairwise gives clean signal because annotators don't need a calibrated scale. Rapidata's 5-second mobile-crowd format is uniquely well-fit to this — it captures pre-conscious body response before the analytical brain takes over.",
    "End-to-end use of Rapidata's Compare order API: submitting image pairs with private metadata, configuring per-pair vote counts, polling for completion, and parsing per-vote JSON with country and language attached. Two batches (perceived + body-felt), 36 distinct comparison orders, 1,800 responses returned in under an hour on the free tier.",
    "Layering an expert column on top of crowd data gives a third independent measure. The cross-check between crowd-perceived, crowd-body-felt, and trained-eye somatic rubric generalizes far beyond this experiment — useful structural pattern any time a domain expert can co-evaluate alongside a crowd.",
    "Mapped the practical landscape of AI image-generation APIs in the process — fal.ai, HuggingFace Inference Providers, ChatGPT Pro UI, Pollinations.ai. Each has different access patterns, pricing models, and quality tiers; learning where the free-tier walls fell was as instructive as the experiment itself.",
    "Pre-registering the experiment design (hypothesis, decision rule, what would count as evidence vs. not) before submitting any orders to Rapidata. Cheap discipline that paid off in keeping the analysis honest after the data came back.",
  ],
  tags: ["ai", "shipped"],
},
```

Section copy at the bottom of the file should also bump from "Five experiments" to "Six":

```ts
export const projectsSectionCopy = {
  eyebrow: "Personal AI Projects",
  title: "What I'm building",
  intro:
    "Six experiments testing the same bet — that one curious operator with the right AI tooling can build what used to take teams. Each is shipped, used, and instructive in different ways.",
};
```

## Notes on what changed vs the Crypto Trading Bot template

- **Intro is 3 paragraphs**, joined with `\n\n` newlines. Your existing intros are 1 paragraph. Two ways to render this on the site:
  1. Your `projects-section.tsx` already converts `\n\n` into paragraph breaks → this just works
  2. If it doesn't, the simplest fix is one line in the component: `intro.split('\n\n').map(p => <p>{p}</p>)`
  Tell me if you want me to look at the component code and adjust.
- **`metrics`** kept to 3 entries to match the visual rhythm of Crypto Trading Bot's "At a glance" panel.
- **`learnings`** has 6 bullets (Crypto Trading Bot has 4). Easy to trim — the bullets in priority order: 1, 3, 4 are the most distinctive; 2, 5, 6 are extras. Tell me if you want it cut.

## Things to fill in before publishing

- `https://github.com/<you>/embodied-affect-eval` → your real repo URL once pushed
- If you also want a video preview (you have `videoSrc` on three of the existing entries), we can record a 30-second screencap of the divergence chart or a side-by-side image comparison
