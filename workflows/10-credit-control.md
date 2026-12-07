# Recipe 10 — Credit control: cost per usable second

- **Status:** `source-checked`
- **Goal:** know what a finished second actually costs before scaling a batch.
- **Inputs:** a test scene, a credit log.
- **Output:** a per-project budget and a stop rule.

## The metric

Do not track “credits per generation”. Track:

```
cost_per_usable_second = credits_spent / seconds_that_survive_the_cut
```

A cheap model with a 20% usable rate can be more expensive than a strong model with a 60% usable rate.

## Steps

1. Pick one representative shot (the hardest one, not the easiest).
2. Generate **keyframes only** at the lowest quality that still answers “does this shot work?”.
3. Count attempts until approval; record credits.
4. Animate one approved frame; count attempts until usable; record credits.
5. Compute cost per usable second for that shot type.
6. Multiply by the shot count; add 30% for retries and revisions.
7. Set a hard ceiling per episode and a stop rule: if a shot exceeds N attempts, change the prompt/reference, not the seed.

## Log template

| Date | Shot | Model | Attempts | Credits | Usable sec | Cost/sec | What changed |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Failure modes

- **Budget blown on the last 10%** → the stop rule was missing; change the approach at N attempts.
- **Cheap model looks cheaper but is not** → measure usable rate, not sticker price.
- **Batch approved by vibe** → no log; you cannot improve what you did not record.

## Cost notes

This repo does not publish prices — they change and vary by plan. Publish **your** measurements with the date and plan tier.
