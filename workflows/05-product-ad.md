# Recipe 05 — 15-second product ad

- **Status:** `source-checked`
- **Goal:** a 15-second vertical ad with a hook, one proof point, and a CTA.
- **Inputs:** product photos, brand colors, one benefit, landing page.
- **Output:** 15s / 9:16 master + 1:1 and 16:9 crops.

## Structure (15s)

| Time | Beat | What must be true |
|---|---|---|
| 0–3s | Hook | a problem, a surprising visual, or a bold claim |
| 3–11s | Proof | product in use; one measurable benefit |
| 11–15s | CTA | brand, offer, where to act |

Do not spend 10 seconds on a logo animation.

## Node graph

```
Text (brief) → Script (3 beats) → Image (product asset + 3 keyframes)
                                  └─ Video (product motion + human reaction)
                                       └─ Audio (VO + SFX + music)
                                            └─ Edit (captions, CTA end card)
```

## Steps

1. Write the brief: audience, one benefit, one objection, CTA.
2. Lock a **product asset** (clean packshot) and use it in every shot; do not let the model redesign the packaging.
3. Keyframe the three beats. Check: the product label is readable at phone size.
4. Animate only the proof shot; hooks can be a still with motion graphics.
5. Add captions; most feed viewing is muted. Check: the benefit is readable without sound.
6. End card: brand + offer + QR/URL, held for at least 2 seconds.
7. Export the master, then crop; re-check safe areas for each ratio.

## Failure modes

- **Product morphs** → the packshot was described in text instead of referenced; attach the asset.
- **Hook is a logo** → replace with the problem or the result.
- **CTA disappears under UI overlays** → keep it inside the platform's safe area.

## Cost notes

The proof shot carries the ad; spend retries there. Hooks can be cheaper stills + motion.
