# Getting started with LibTV

- **Status:** source-checked (official docs + public walkthroughs; not independently executed here)
- **Last checked:** 2026-12-08

This page is the mental model you need before touching a recipe. UI labels change; treat every label as “find the equivalent”.

## 1. What LibTV is

LibTV (liblib.tv) is LiblibAI's AI video platform. It is **not** a one-prompt video generator. It is an **infinite canvas with nodes**:

- **Nodes** do one thing: script, storyboard, character, image, video, audio, edit.
- **Edges** express dependency: an upstream node's output feeds a downstream node.
- **Changing upstream updates downstream** — this is the core difference from timeline editors.

If you only need one 5-second clip, a one-shot generator is faster. LibTV pays off when you need many shots, repeated revisions, or reusable templates.

## 2. Before you start

- Use the official site **www.liblib.tv**. Third-party “LibTV download” pages exist; do not install from them.
- Use a modern Chrome/Edge window. Infinite-canvas interactions are heavy in old or embedded browsers.
- Prepare a folder: script, character references, product photos, music, brand style. Everything must be fed through a node.
- Decide the target: **15 seconds, one clear ending**. “Just try it” produces unfocused shots.

## 3. The five node types

| Node | Role | Typical failure |
|---|---|---|
| Text | idea, prompt, narration | vague description → unusable image |
| Script | structured script / shot list | shot count and duration do not add up |
| Image | keyframes, characters, style anchors | character drifts across shots |
| Video | motion, transitions | clip too short, camera move wrong |
| Audio | voice, SFX, music | audio and picture out of sync |

Start with a **template**, not a blank canvas. Run one complete chain before editing the structure.

## 4. First 15-second project

1. **Pick a template** that already has script → storyboard → image → video → audio.
2. **Write one sentence**: who, where, what happens. No adjective pile-ups.
3. **Generate or adapt the script**; keep total duration exactly 15s.
4. **Storyboard**: 4–7 shots, 2–4s each. Check the sum.
5. **Lock a character reference** before generating frames (see Recipe 03).
6. **Generate keyframes** shot by shot; reject any shot where the character or product changes.
7. **Animate** approved keyframes only. Do not animate a frame you have not checked.
8. **Add voice/SFX**, then trim in the canvas or an external editor.
9. **Record**: LibTV version/date, credits spent, retries, and which shots failed.

Pass criteria: a stranger can describe the story after one viewing, and the main character looks the same in every shot.

## 5. The upstream/downstream habit

Before generating anything expensive, ask: *if this changes, what else must change?*

- Script change → storyboard → keyframes → video. Expect all downstream to update or need re-approval.
- Character reference change → every shot using it.
- Style reference change → every image, then every video.

If a change should **not** propagate, split it into a separate workflow branch instead of fighting the dependency (see Recipe 08).

## 6. What “抽卡” really costs

Quality is probabilistic. The budget is not “one generation per shot”; it is “generations until a usable shot”. Before a batch:

- Generate at the lowest quality that still tells you whether the shot works.
- Approve keyframes before animating.
- Log credits per **usable second**, not per generation.

See [Recipe 10](../workflows/10-credit-control.md).

## 7. Next

- [Recipe 01: first 15 seconds](../workflows/01-first-15s.md)
- [Prompts](../prompts/) — copy-paste templates
- [Troubleshooting](../troubleshooting/) — when a connection refuses to attach
- [Agent integration](../agents/) — batch through OpenClaw

> Unofficial community guide. LibTV and LiblibAI are trademarks of their owners.
