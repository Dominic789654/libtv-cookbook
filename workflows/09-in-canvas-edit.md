# Recipe 09 — In-canvas rough cut before export

- **Status:** `source-checked`
- **Goal:** throw away unusable seconds before exporting to a full editor.
- **Inputs:** generated clips, even if they are 5s and only 2s are usable.
- **Output:** a rough assembly with clean handles.

## Steps

1. Watch every clip once at 1x and mark the usable range. AI clips often have a strong start and a drifting tail.
2. Trim in the video node (or the canvas editor) to the usable range. Keep 4–6 frames of handle on each side for transitions.
3. Order shots against the audio beat. Do not cut on every beat; cut when the information changes.
4. Remove any shot that does not advance the story, even if it is beautiful.
5. Export an assembly with consistent resolution/fps. Do not mix frame rates in the rough cut.
6. Do color/audio finishing in an external editor. The canvas cut is for structure, not final grading.

## Pass criteria

- No clip shows its drift tail.
- Total duration matches the target.
- Handles exist where a transition will be added.

## Failure modes

- **Cut feels jumpy** → missing handles; re-trim with more room.
- **Audio pops at cuts** → cut picture on motion, audio on zero-crossings; add a 2–4 frame fade.
- **Export looks different from preview** → check resolution/fps/color space before exporting.

## Cost notes

Trimming is free. Re-generating a clip because the tail drifted is not; trim first, regenerate only if the usable range is under 1.5s.
