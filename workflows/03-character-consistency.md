# Recipe 03 — Character consistency

- **Status:** `source-checked`
- **Goal:** keep the same face, hair, wardrobe and silhouette across shots.
- **Inputs:** 1–3 clear reference images, a short character sheet.
- **Output:** a reusable character asset node referenced by every shot.

## The rule

Consistency is an **asset problem**, not a prompt problem. If the character is described only in text, every shot re-invents the face. Put the character in an upstream node and link it into every image node.

## Steps

1. Build a **character sheet**: front, 3/4, profile; neutral expression; consistent lighting.
2. Write a short identity block: age range, face shape, hair, wardrobe, distinguishing marks, palette. Keep it identical everywhere.
3. Create a character/reference node and attach the sheet. This is the single source of truth.
4. For each shot, link the character node into the image node; add only the shot-specific action and camera.
5. On a close-up, use the focus/region tool to select the face from a previous approved frame instead of re-describing it.
6. Check shots 1, middle, and last side by side before animating.
7. Store the sheet and identity block in the project so the next episode starts from the same asset.

## Pass criteria

- Same face shape, hairline, wardrobe and palette in every shot.
- No shot relies on a different seed “looking close enough”.
- A stranger can tell it is the same character without context.

## Failure modes

- **Face drifts on wide shots** → wide shots need the reference too; do not rely on “small face, nobody notices”.
- **Wardrobe changes** → the identity block is being paraphrased; paste it verbatim.
- **Reference image fights the style** → separate the character asset from the style reference; lock identity first, then apply style.

## Cost notes

Fixing a drifting character after animation is the most expensive failure. Approve all keyframes before spending video credits.
