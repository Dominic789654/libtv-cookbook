# Troubleshooting

UI labels change. Find the equivalent control; the cause is usually structural, not a bug.

## A connection will not attach

**Cause:** type mismatch. A text output cannot feed an image input; an image cannot feed an audio input.
**Fix:** check both ends' input/output types. Edges also have direction — drag from upstream to downstream.

## The character changes between shots

**Cause:** the character exists only in the prompt, not as an upstream asset.
**Fix:** create a character/reference node and link it into every image node. Paste the identity block verbatim. See [Recipe 03](../workflows/03-character-consistency.md).

## The grid looks great, the single frame looks wrong

**Cause:** the grid is a low-resolution contact sheet; detail is invented at full size.
**Fix:** regenerate each chosen cell at full resolution with a shot-specific prompt. Never crop a grid cell for the final video.

## Changing one line re-rendered the whole film

**Cause:** the edited node is upstream of everything.
**Fix:** duplicate the graph into a version branch, or split the film into two branches at the cut. See [Recipe 04](../workflows/04-upstream-change.md) and [Recipe 08](../workflows/08-style-jump.md).

## Lip-sync drifts after ~10 seconds

**Cause:** one long generation accumulates timing error.
**Fix:** generate sentence-level chunks and join them; caption from the final audio.

## Audio and picture do not line up

**Cause:** picture was cut to the draft script, not the generated voice.
**Fix:** lock voice first, then cut picture to the waveform. Add 2–4 frame audio fades at cuts.

## Credits disappear faster than expected

**Cause:** animating unapproved keyframes, or retrying with the same prompt.
**Fix:** keyframe approval gate; stop rule after N attempts; log credits per usable second. See [Recipe 10](../workflows/10-credit-control.md).

## Export looks different from the preview

**Cause:** resolution, fps, or color space changed at export.
**Fix:** match the project settings; check on a phone and a desktop before publishing.

## The model “improves” the frame and breaks continuity

**Cause:** the video model reinterprets the image.
**Fix:** lower motion strength, shorten the clip, or use a model that preserves the source frame. Regenerate the keyframe rather than fixing in video.

## The workflow cannot be reused next episode

**Cause:** it lives as clicks, not as a documented graph.
**Fix:** write the recipe (node graph, prompts, model choices) and store character/product assets with it. That is what this repo is for.
