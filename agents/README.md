# Agent integration

LibTV exposes an agent path through the official [`libtv-skills`](https://github.com/libtv-labs/libtv-skills) package. This page describes a safe batch pattern; it does not replace the official docs.

## What you need

- LibTV account with credits.
- [OpenClaw](https://github.com/openclaw/openclaw) (or another agent runtime that can load the skill).
- The official skill package: `libtv-labs/libtv-skills`.

## Minimal flow

1. Install/load `libtv-skills` in your agent runtime.
2. Give the agent a **structured** brief: episode id, shot list JSON, character asset paths, target duration, aspect, credit ceiling.
3. Run **keyframes only** first.
4. Human QC: approve/reject each frame with a reason.
5. Run video only for approved frames, in small batches.
6. Log prompts, model choices, credits and rejected shots.

## Example instruction

```text
Use the LibTV skill. Project: ep01, 9:16, 45s, ceiling 800 credits.
Inputs: ./assets/lead-sheet.png, ./data/ep01-shots.json.
Step 1: generate keyframes for all shots, do not animate.
Step 2: stop and report a contact sheet with shot ids and credits spent.
Do not modify character assets. Do not share the canvas. Do not publish.
```

The two-step instruction is deliberate: it creates a review gate before the expensive step.

## Guardrails

- **Credit ceiling** per run; stop when hit.
- **No publishing/sharing** without explicit approval.
- **No credential handling** in prompts; use the runtime's secret store.
- **Log everything** needed to reproduce: model/version, prompt, seed if exposed, attempts, credits.
- **Fail closed**: if the shot list is malformed, stop; do not guess.

## What not to automate

- Final creative approval.
- Character identity changes.
- Payments, account settings, or credit purchases.
- Uploading third-party copyrighted footage.

## Status

This page is `source-checked`: the official skill exists and exposes an agent path; the exact CLI/API shape may change. Check the skill's README before building a pipeline.
