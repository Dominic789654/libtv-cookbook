# Recipe 06 — Talking head / narrated explainer

- **Status:** `source-checked`
- **Goal:** a presenter-led clip where voice, lip movement and captions agree.
- **Inputs:** script, presenter reference (or a generated character), voice choice.
- **Output:** 30–60s narrated clip with captions.

## Order of operations

Audio first, picture second. If you generate video first, you will cut the picture to fit the voice and lose lip-sync.

1. Finalize the script for **spoken** language: short sentences, no footnote-style clauses.
2. Generate the voice track. Check: total duration and per-sentence timing.
3. Split the script into sentence-level chunks with timecodes.
4. Generate or select the presenter reference; lock identity (see [Recipe 03](./03-character-consistency.md)).
5. Generate the talking shots per chunk. Check: mouth movement matches the chunk length; regenerate short chunks rather than stretching video.
6. Add captions from the final audio, not the draft script.
7. Cut pauses; keep natural breath. Do not fill every gap with B-roll.

## Pass criteria

- No sentence is visibly out of sync at the start or end.
- Captions match the spoken words, including numbers and names.
- The presenter does not change clothes mid-sentence.

## Failure modes

- **Lip-sync drifts after 10s** → generate shorter chunks and join; do not rely on one long generation.
- **Captions drift** → caption from the generated audio; TTS may read numbers differently.
- **Presenter blinks unnaturally** → regenerate the chunk; do not “fix” with speed changes.

## Cost notes

Voice is cheap relative to video. Iterate the script and voice before generating any talking footage.
