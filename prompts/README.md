# Prompt templates

Copy, replace `{{variables}}`, keep the structure. These are starting points, not magic words. Every template assumes you already locked a character/product reference — prompting cannot fix a missing asset.

## 1. Storyboard table (script → shots)

```text
You are a short-form video director. Turn the brief into a shot list that can be generated shot by shot.

Brief:
- Topic: {{topic}}
- Duration: {{total_seconds}}s
- Aspect: {{9:16 / 16:9}}
- Audience/platform: {{platform, audience}}
- Key message: {{one sentence}}
- Style: {{visual style}}
- Must avoid: {{constraints}}

Rules:
1. Split the duration into 2–4s shots; shot durations must sum exactly to {{total_seconds}}.
2. Every shot must have a distinct purpose: hook, establish, action, reaction, proof, transition, CTA.
3. Output a Markdown table with columns: shot | sec | framing | camera move | action | image prompt (EN) | dialogue/VO | SFX.
4. Image prompts must include subject, wardrobe/product, environment, light direction, lens/framing, style.
5. Include a continuity list: character refs, product refs, palette, props that must repeat.
6. The first 3 seconds must contain the hook; do not open with a logo.
```

## 2. Image prompt skeleton

```text
{{shot type}} of {{subject}}, {{action/pose}}, wearing {{wardrobe}}, in {{environment}},
{{time of day}}, {{light direction and quality}}, {{lens and framing}},
{{style/medium}}, {{palette}}, {{film grain/texture}},
consistent with the attached character/product reference
```

Keep the identity block **verbatim** across shots. Change only the shot-specific clauses.

## 3. Motion prompt (image → video)

```text
Animate the attached frame. Camera: {{static / slow push-in / pan left / handheld}}.
Subject motion: {{one clear action}}. Secondary motion: {{hair, fabric, steam, dust}}.
Duration: {{seconds}}s. Keep the face and wardrobe identical to the reference.
No cuts, no text overlays, no morphing.
```

One action per clip. If you need two actions, use two clips.

## 4. Negative prompt

```text
extra fingers, deformed hands, warped face, identity change, wardrobe change,
text artifacts, watermark, logo distortion, duplicate subject, jump cut,
flicker, morphing, oversaturated skin, plastic skin, inconsistent lighting
```

Add product-specific negatives (label warping, packaging color shift).

## 5. Character sheet prompt

```text
Character reference sheet, same person in three views: front, 3/4, profile.
Neutral expression, neutral pose, plain background, even studio lighting.
{{age range}}, {{face shape}}, {{hair}}, {{eyes}}, {{distinguishing marks}},
wearing {{wardrobe}}, palette {{colors}}.
No stylization, no accessories not listed, no text.
```

## 6. Caption / SRT formatting

```text
Rewrite the final spoken audio into caption lines:
- Max 2 lines per caption, max 16 Chinese characters or 42 Latin characters per line.
- Split at natural pauses, never mid-phrase.
- Keep numbers and product names exactly as spoken.
- Output SRT with timestamps from the provided audio.
```
