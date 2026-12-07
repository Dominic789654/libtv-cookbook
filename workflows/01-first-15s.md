# Recipe 01 — First 15 seconds

- **Status:** `source-checked` (public walkthroughs; not independently executed here)
- **LibTV version / date:** web, 2026-12 (UI may change)
- **Goal:** run one complete chain — script → storyboard → image → video → audio → cut — without starting from a blank canvas.
- **Inputs:** one-sentence idea, optional character reference, optional music.
- **Output:** a 15-second clip with a clear beginning and ending.

## Node graph

```
Text (idea)
  └─ Script (15s, 4–7 shots)
       ├─ Image (keyframe per shot)
       │    └─ Video (animate approved frames)
       └─ Audio (voice / SFX / music)
            └─ Edit (trim, join, export)
```

Start from an official template that already has these nodes; duplicate it before editing.

## Steps

1. **Write one sentence** — who, where, what happens. Check: someone else can restate the image.
2. **Generate the script** with an explicit total duration of 15s. Check: shot durations sum to 15s.
3. **Storyboard 4–7 shots**, 2–4s each. Reject shots that repeat the same framing.
4. **Lock a character/product reference** before generating frames. See [Recipe 03](./03-character-consistency.md).
5. **Generate keyframes** one shot at a time. Check: face/wardrobe/product identical to the reference.
6. **Animate only approved keyframes.** Check: motion matches the shot's purpose (reveal / reaction / transition).
7. **Add audio**: voice first, then SFX, then music. Check: narration fits the shot lengths.
8. **Trim in the canvas** (or export and fine-cut externally). Check: no dead air at the head or tail.
9. **Record** version/date, credits, retries, and which shots were rejected.

## Failure modes

- **Template looks nothing like your idea** → keep the graph, replace the text node; do not rebuild from zero.
- **Shots do not add up** → fix the script node before touching images.
- **Character changes at shot 3** → the reference was not upstream of every image node; re-link it.
- **Video looks different from the approved frame** → do not “fix in video”; regenerate the frame or lower motion strength.

## Cost notes

Do not batch-animate until keyframes are approved. Log credits per **usable second**; a 15-second film with 6 shots may need 2–4 attempts per shot. See [Recipe 10](./10-credit-control.md).
