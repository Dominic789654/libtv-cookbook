# Recipe 08 — Style jump without breaking the film

- **Status:** `source-checked`
- **Goal:** cut from one visual world to a completely different one without forcing a single chain to carry both styles.
- **Inputs:** two style references, one storyboard.
- **Output:** two branches joined in the edit.

## Why not one chain

If a style reference sits upstream of the whole film, changing it for the final scene also changes every earlier shot. Split the film into two branches and join at the cut.

## Steps

1. Mark the **cut point** in the script. Everything before is branch A, everything after is branch B.
2. Duplicate the graph; name them `A-<style>` and `B-<style>`.
3. Give each branch its own style reference and palette. Keep the **character asset** shared if the character continues.
4. Generate and approve each branch independently.
5. Join at the cut: match motion direction, not just color. A hard cut works when the movement continues.
6. Add one audio bridge (whoosh, music hit, or a line of VO) across the cut if the jump feels accidental.
7. Check the join at 1x speed on a phone, not frame-by-frame on a monitor.

## Pass criteria

- The cut reads as intentional, not as a rendering error.
- The character is still recognizable across the cut (if it is the same character).
- No earlier shot changed when branch B's style changed.

## Failure modes

- **Everything changed when B changed** → the branches share an upstream style node; separate it.
- **Cut feels random** → add a motion or audio bridge.
- **Two styles, one muddy look** → the style refs are too similar; make them distinct or commit to one.

## Cost notes

Two branches double the graph, not necessarily the cost: each branch only renders its own shots.
