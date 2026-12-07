<p align="center">
  <img src="assets/logo.svg" alt="LibTV Cookbook" height="88">
</p>

# LibTV Cookbook

**Reproducible recipes for LibTV (liblib.tv): script → storyboard → image → video → audio → cut.**

LibTV is LiblibAI's AI video platform built on an infinite canvas and node workflows. This repo is an **unofficial** cookbook: each recipe states its inputs, node graph, prompts, failure modes, and verification status. It is not a link dump and not affiliated with LiblibAI.

[简体中文](./README.zh-CN.md) · [Site](https://dominic789654.github.io/libtv-cookbook/) · [Start here](./docs/getting-started.md) · [Recipes](./workflows/) · [Prompts](./prompts/) · [Models](./models/)

> **Status legend**
> `hands-on` — run and verified by a contributor, with date and version.
> `source-checked` — reconstructed from official docs or a public walkthrough; not independently executed.
> `community` — third-party resource; useful but unverified.
>
> **No recipe is marked `hands-on` yet.** If you run one, open a PR with your version, credits spent, and what broke.

## What this collects

- **Tutorials** from Bilibili, Zhihu, WeChat, blogs and CSDN — each labeled by platform, level and topic.
- **Demos** worth watching, with the reason each one is useful.
- **Importable recipes** — one JSON file that becomes a paste-ready prompt for LibTV Agent or OpenClaw + `libtv-skills`.

This is not another link dump: every tutorial says what it covers, every demo says what to learn, and every recipe can be rebuilt.

## Import in 30 seconds

```bash
python3 tools/libtv_import.py import/examples/15s-product.json --format prompt
```

Paste the output into LibTV Agent (or OpenClaw with the official skill). It builds the nodes and stops before spending video credits.

[How import works](./import/README.md) · [Tutorials](https://dominic789654.github.io/libtv-cookbook/tutorials.html) · [Demos](https://dominic789654.github.io/libtv-cookbook/demos.html)

## Why this exists

Most LibTV tutorials stop at “register → click a template → generate”. The hard parts are elsewhere:

- **Cross-shot consistency** — the same character changes face and wardrobe at shot 17.
- **Upstream edits** — one script change invalidates the whole storyboard.
- **Cost control** — “抽卡” burns credits faster than the edit.
- **Handoff** — the workflow lives in one project and cannot be reused.

This cookbook treats a workflow as a **versioned artifact**: prompts, node types, model choices, and known failure modes live together.

## Start here

1. [Getting started](./docs/getting-started.md) — node types, first 15-second project, what “changing upstream updates downstream” actually means.
2. [Recipe 01: first 15 seconds](./workflows/01-first-15s.md) — the minimum complete chain.
3. [Prompts](./prompts/) — storyboard table, image prompt skeleton, motion prompt, negative prompt, character sheet.
4. [Troubleshooting](./troubleshooting/) — connection type mismatches, character drift, audio sync, credit burn.

## Recipes

| # | Recipe | Goal | Status |
|---|--------|------|--------|
| 01 | [First 15 seconds](./workflows/01-first-15s.md) | One complete chain, no blank canvas | source-checked |
| 02 | [9/25-grid storyboard](./workflows/02-grid-storyboard.md) | Explore shots before committing | source-checked |
| 03 | [Character consistency](./workflows/03-character-consistency.md) | Reusable character asset across shots | source-checked |
| 04 | [Upstream edits](./workflows/04-upstream-change.md) | Change one line without regenerating everything | source-checked |
| 05 | [15s product ad](./workflows/05-product-ad.md) | Hook → proof → CTA in 15 seconds | source-checked |
| 06 | [Talking head](./workflows/06-talking-head.md) | Script, voice, lip-sync, captions | source-checked |
| 07 | [Short-drama batch](./workflows/07-short-drama-batch.md) | Agent-driven batch production | source-checked |
| 08 | [Style jump](./workflows/08-style-jump.md) | Two workflows, one film | source-checked |
| 09 | [In-canvas rough cut](./workflows/09-in-canvas-edit.md) | Trim before exporting | source-checked |
| 10 | [Credit control](./workflows/10-credit-control.md) | Measure cost per usable second | source-checked |

## Resources

- [20+ verified resources](./data/entries.json) — official links, agent skills, open-source alternatives, model families, guides.
- [Model notes](./models/) — what each family is good for; **no invented prices**, measure your own.
- [Agent integration](./agents/) — run workflows through OpenClaw and the official `libtv-skills`.
- [Case reconstructions](./case-studies/) — three public walkthroughs, rebuilt as node graphs and marked `source-based`.

## Contributing

Recipes and corrections are welcome. Read [CONTRIBUTING.md](./CONTRIBUTING.md). The one rule that matters: **do not mark a recipe `hands-on` unless you actually ran it**, and include the LibTV version/date and credits spent.

## License

- Code and site generator: [MIT](./LICENSE)
- Documentation, recipes and prompts: [CC0 1.0](./LICENSE-DOCS)

LibTV, LiblibAI, Seedream, Seedance, Kling, Wan, Hailuo, Vidu and other names are trademarks of their owners. This is an independent community project.
