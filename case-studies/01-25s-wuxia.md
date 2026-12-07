# Case 01 — 25-second wuxia short

- **Status:** `source-based` (public walkthrough; not independently executed here)
- **Source:** Tencent News review, 2026-03 — <https://view.inews.qq.com/a/20260319A05XAY00>
- **Reported inputs:** one prompt + a local reference still from a wuxia film
- **Reported output:** ~25-second short, multiple shots, consistent period style

## Reconstructed graph

```
Text (one-sentence brief + style reference instruction)
  └─ Script (25s)
       └─ Storyboard
            ├─ Image A (period style ref, character asset)
            │    └─ Video A (cinematic motion)
            └─ Image B (separate style branch: flowers / color explosion)
                 └─ Video B
                      └─ Edit (hard cut between A and B)
```

## Decisions worth copying

1. **Reference still, not adjectives.** The source used a film frame as the style anchor; the prompt described the task, not the whole look.
2. **Two branches for a hard style jump.** When the next scene was too different, the creator started a second branch instead of forcing one chain. See [Recipe 08](../workflows/08-style-jump.md).
3. **Face focus for emotion.** A close-up used the region/focus tool on the previous face instead of re-describing it.
4. **Trim inside the video node.** The source notes trimming a 5-second generation down to the usable seconds before assembly.
5. **A deliberate hard cut.** The transition was carried by a match in motion/meaning, not by a morph.

## What the source does not establish

- Exact model settings, seeds, or credit cost.
- Whether every shot used the same character reference.
- Reproducibility across LibTV versions.

## If you reproduce it

Record: date/version, reference image rights, model per shot, attempts, credits, usable seconds. Do not use a copyrighted film frame in a published work; use a licensed or generated style reference.
