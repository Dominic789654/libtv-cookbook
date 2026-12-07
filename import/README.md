# Lightweight import

There is no documented public “import this canvas” API. So import here means **a small, portable recipe file that an agent or a human can rebuild in LibTV in one pass** — not a private API, not a credential, not a browser script.

## Three ways to use a recipe

1. **Agent import (fastest).** OpenClaw + the official [`libtv-skills`](https://github.com/libtv-labs/libtv-skills). Feed the generated prompt; the agent creates the nodes and links them. It stops before spending video credits.
2. **Manual import.** Open the generated checklist and build the node graph by hand. Good for learning and for reviewing an agent's work.
3. **Share-link import.** If the author published a canvas share link (view/duplicate), open it in LibTV and duplicate it. Permissions vary; do not assume you can copy.

## Format

A recipe is one JSON file:

```json
{
  "title": "15s product launch",
  "goal": "Hook → proof → CTA in 15 seconds",
  "duration": 15,
  "aspect": "9:16",
  "style": "clean tech, blue-violet",
  "characters": ["lead (sheet.png)"],
  "shots": [
    {"id": "s1", "sec": 3, "framing": "close-up", "action": "product wakes up"}
  ],
  "nodes": [
    {"id": "n1", "type": "text", "role": "brief"},
    {"id": "n2", "type": "script", "role": "3-beat script"}
  ],
  "edges": [["n1", "n2"]],
  "prompts": {"image": "...", "video": "..."},
  "checkpoints": ["approve keyframes before video"],
  "notes": []
}
```

See [recipe.schema.json](./recipe.schema.json) and [examples/15s-product.json](./examples/15s-product.json).

## Generate the import payload

```bash
python3 tools/libtv_import.py import/examples/15s-product.json --format prompt
python3 tools/libtv_import.py import/examples/15s-product.json --format markdown
python3 tools/libtv_import.py import/examples/15s-product.json --format json
```

`--format prompt` prints a paste-ready instruction for LibTV Agent / OpenClaw. It contains a hard stop after keyframes, so the expensive step still needs a human.

## Safety

- Never put an access key or password in a recipe file.
- The generated prompt forbids publishing or sharing the canvas.
- A recipe is a plan, not a license: check the rights to every reference image, product and song.
- If the recipe references a share link, respect its permissions and the author's license.
