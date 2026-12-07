# Contributing

Thanks for improving the cookbook. This repo values **reproducibility over volume**.

## What belongs here

- A LibTV recipe that another person can rebuild: goal, inputs, node graph, prompts, model choices, failure modes.
- A correction to an existing recipe (UI changed, model renamed, step no longer works).
- A prompt template with variables and a known-good use case.
- A source-checked resource (official docs, a public walkthrough, an agent skill).

## What does not

- Link dumps with no explanation.
- “Best prompts” lists that were never run.
- Account sharing, credential resale, credit resale, or anything that violates LibTV's terms.
- Copyrighted film/TV clips, source lists, or piracy tooling.
- Claims marked `hands-on` without a real run.

## Recipe format

Create `workflows/NN-slug.md`:

```markdown
# Recipe: <name>

- **Status:** source-checked | hands-on | community
- **LibTV version / date:** <e.g. 2026-12 web, or “unknown”>
- **Goal:** one sentence
- **Inputs:** script / images / audio / references
- **Node graph:** text tree or a screenshot under assets/
- **Models:** image / video / audio
- **Prompts:** link to prompts/ or inline
- **Steps:** numbered, with the pass/fail check for each
- **Failure modes:** what breaks and how to detect it
- **Cost notes:** credits spent, retries, usable seconds (hands-on only)
```

For `hands-on`, add:

- Date and LibTV version/UI label you saw.
- Credits spent and number of retries.
- What you would change next time.
- A screenshot or exported still if possible (no copyrighted material).

## Verification levels

| Status | Meaning |
|---|---|
| `hands-on` | A contributor executed it and recorded date, version, credits, failures. |
| `source-checked` | Reconstructed from official docs or a public walkthrough; not executed here. |
| `community` | Third-party resource; linked for usefulness, not verified. |

Never upgrade a recipe to `hands-on` by inference. Run it.

## Pull requests

- One recipe or one logical change per PR.
- Keep descriptions factual; no “revolutionary”, “best-ever”.
- If a UI label changed, update every recipe that mentions it.
- Add the resource to `data/entries.json` only if it is a real, public URL and you checked it.

## Licensing

By contributing, you agree that code is MIT and documentation/recipes/prompts are CC0.
