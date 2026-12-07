# Case 02 — First 15-second film

- **Status:** `source-based`
- **Source:** LibTV 7-step guide (third-party), 2026 — <https://libtv-ai.com.cn/tutorial.html>
- **Reported approach:** start from an official template, run one 15-second chain, then change structure

## Reconstructed graph (six node roles)

```
1 Script      one sentence → structured script
2 Storyboard  script → shot list
3 Character   description/reference → reusable asset
4 Image       storyboard + character → keyframes
5 Video       keyframes → motion
6 Cut         join, trim, export
```

## Decisions worth copying

1. **Template first.** The guide is explicit: do not start from a blank canvas; run an existing flow to learn how edges behave.
2. **One 15-second target.** A bounded duration forces the shot count and exposes timing errors early.
3. **Check types before connecting.** Most “the line won’t attach” cases are text→image or image→audio mismatches.
4. **Human mode before agent mode.** Learn the steps manually before handing the graph to an agent.
5. **Assets folder.** References, wardrobe, music are prepared before the canvas, not discovered mid-flow.

## What to verify yourself

- Current template names and node labels.
- Whether the character node is shared or duplicated per shot.
- Export settings (resolution/fps) versus the preview.

## Upgrade path

Run it, then replace this file's status with `hands-on`, the date/version, credits, and the three things that broke.
