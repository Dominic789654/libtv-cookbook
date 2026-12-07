# Recipe 02 — 9/25-grid storyboard

- **Status:** `source-checked`
- **Goal:** explore shot options cheaply before committing to individual frames.
- **Inputs:** a script or a single reference image.
- **Output:** a chosen set of shots promoted to individual image nodes.

## Idea

LibTV's image node exposes grid tools (commonly 9-grid and 25-grid, plus story/angle variants). A grid is a **contact sheet**, not a deliverable: use it to choose angles, then regenerate the chosen shots at full size.

## Steps

1. Create an image node from the script or reference.
2. Open the slash menu (`/`) in the image node and pick a 9-grid storyboard option.
3. Generate one grid. Check: each cell is a distinct shot, not nine variations of the same angle.
4. Pick 2–4 cells worth keeping. Note the cell index and why.
5. Promote each chosen cell into its own image node; regenerate at full resolution with a specific prompt.
6. If continuity across many shots is needed, try a 25-grid pass **after** the 9-grid, not instead of it.
7. Only then animate the approved full-size frames.

## Pass criteria

- The grid contains at least two genuinely different camera angles.
- Chosen cells survive full-size regeneration without changing character/wardrobe.
- No final video frame is a cropped grid cell.

## Failure modes

- **Nine near-identical cells** → the prompt lacks camera/angle diversity; add “wide / medium / close / over-the-shoulder” and a lighting direction.
- **Grid looks great, singles look wrong** → the grid is low-resolution and hides detail; always regenerate at full size.
- **Character drift between cells** → attach the character reference before generating the grid.

## Cost notes

Grids are for selection, not final output. Budget one grid per scene, then full-size only for chosen shots.
