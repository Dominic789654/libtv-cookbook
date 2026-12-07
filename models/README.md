# Model notes

**No prices here.** LibTV's model lineup, availability and credit costs change; the in-app selector is the source of truth. This page is about **what each family is for**, and how to benchmark it yourself.

## Families you will see (public materials, 2026-12)

| Family | Type | Commonly used for | Watch out for |
|---|---|---|---|
| Seedream (e.g. 5.0) | Image | keyframes, product shots, detailed scenes | strong detail can fight a stylized character ref |
| Lib Nano (Pro) | Image | fast iteration, character frames | check identity at full size, not thumbnail |
| Seedance (e.g. 2.0) | Video | image-to-video, camera moves | motion strength can break a locked face |
| Kling (3.0 / O3) | Video | cinematic motion, human action | can “improve” the frame in ways that break continuity |
| Wan (e.g. 2.6) | Video | general image-to-video | verify aspect/resolution before a batch |
| Hailuo | Video | expressive motion, short clips | short usable range; trim tails |
| Vidu / PixVerse | Video | stylized motion, fast drafts | draft quality is not final quality |
| Midjourney / Niji | Image | style frames, mood boards | not a character-consistency tool by itself |

> Names and versions are examples from public material. If the selector shows a different version, trust the selector.

## How to benchmark a model for your project

Use the **same** approved keyframe, prompt and duration; change only the model.

Record:

1. Attempts until a usable clip.
2. Credits spent.
3. Usable seconds after trimming.
4. Identity drift (yes/no) at the start and end.
5. Motion artifacts (hands, face, text).
6. Cost per usable second = credits ÷ usable seconds.

Run at least 3 shots per model (a close-up, a wide, and one with fast motion). One lucky clip is not a benchmark.

## Selection heuristics

- **Character close-up** → the model that preserves identity, not the one with the prettiest texture.
- **Wide establishing shot** → cheaper model is often fine; identity matters less.
- **Fast action** → prioritize motion coherence; expect more retries.
- **Text/product label** → generate the plate, add text in the editor; models still warp labels.
- **Draft pass** → cheapest model that answers “does the shot work?”; final pass on the best model.

## Reporting

If you publish a benchmark, include: date, plan tier, model/version label, prompt, attempts, credits, usable seconds, and a still. Without those, it is an ad, not a measurement.
