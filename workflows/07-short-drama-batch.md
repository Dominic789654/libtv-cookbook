# Recipe 07 — Short-drama batch production with an agent

- **Status:** `source-checked`
- **Goal:** produce many short shots from a structured shot list without hand-clicking every node.
- **Inputs:** episode list, character assets, shot-list JSON, OpenClaw + `libtv-skills`.
- **Output:** generated shots per episode, with a QC gate before video credits are spent.

## Prerequisites

- LibTV account and credits.
- [OpenClaw](https://github.com/openclaw/openclaw) and the official [`libtv-skills`](https://github.com/libtv-labs/libtv-skills).
- A shot list as data, not prose. See [prompts](../prompts/) for the storyboard table → JSON pattern.

## Shot-list schema (minimum)

```json
{
  "episode": "ep01",
  "shots": [
    {"id": "s01", "sec": 3, "shot": "wide", "action": "hero enters", "character": "lead", "prompt": "..."}
  ]
}
```

## Steps

1. Freeze the script and shot list **before** any generation.
2. Batch-generate **keyframes only**. Do not let the agent animate yet.
3. Human QC: approve/reject each frame; record the reason. Reject on identity drift, wrong product, broken hands, unreadable text.
4. Re-run only rejected frames with a corrected prompt or reference.
5. Batch-animate approved frames in small groups (5–10 shots), not the whole episode.
6. Spot-check the first and last second of every clip.
7. Assemble and log credits per episode.

## Guardrails

- Set a hard credit ceiling per episode; stop the batch when hit.
- Require human approval between keyframes and video.
- The agent must never change character assets or publish/share a canvas without approval.
- Log every prompt and model choice; “the agent did it” is not a reproducible recipe.

## Failure modes

- **Agent drifts from the shot list** → pass the JSON as the source of truth and reject prose-only instructions.
- **Batch produces 50 unusable frames** → QC gate was skipped; restore it.
- **Credits vanish overnight** → no ceiling; add one.

## Cost notes

The QC gate is the cost control. Keyframes are cheaper than video; never animate an unapproved batch.
