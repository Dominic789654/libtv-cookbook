#!/usr/bin/env python3
"""Render a portable LibTV recipe into an import prompt, a checklist, or JSON.

Usage:
  python3 tools/libtv_import.py import/examples/15s-product.json --format prompt
"""
import argparse
import json
import pathlib
import sys

REQUIRED = ("title", "goal", "duration", "aspect", "shots", "nodes", "edges")


def load(path):
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    missing = [k for k in REQUIRED if k not in data]
    if missing:
        raise SystemExit(f"recipe missing required fields: {', '.join(missing)}")
    total = sum(float(s.get("sec", 0)) for s in data["shots"])
    if abs(total - float(data["duration"])) > 0.01:
        raise SystemExit(f"shot durations sum to {total}, expected {data['duration']}")
    ids = {n["id"] for n in data["nodes"]}
    for a, b in data["edges"]:
        if a not in ids or b not in ids:
            raise SystemExit(f"edge references an unknown node: {a} -> {b}")
    return data


def prompt(d):
    lines = [
        "You are operating LibTV (liblib.tv). Build the canvas described below.",
        "Do not publish, share, or invite anyone. Do not spend video credits before the keyframe checkpoint.",
        "",
        f"TITLE: {d['title']}",
        f"GOAL: {d['goal']}",
        f"DURATION: {d['duration']}s | ASPECT: {d['aspect']} | STYLE: {d.get('style','(unspecified)')}",
    ]
    if d.get("characters"):
        lines.append("ASSETS: " + "; ".join(d["characters"]))
    lines += ["", "NODES:"]
    for n in d["nodes"]:
        lines.append(f"- {n['id']} [{n['type']}] {n.get('role','')}".rstrip())
    lines += ["", "EDGES (upstream -> downstream):"]
    for a, b in d["edges"]:
        lines.append(f"- {a} -> {b}")
    lines += ["", "SHOTS:"]
    for s in d["shots"]:
        lines.append(f"- {s['id']}: {s['sec']}s, {s.get('framing','')}, {s['action']}")
    if d.get("prompts"):
        lines += ["", "PROMPT SEEDS:"]
        for k, v in d["prompts"].items():
            lines.append(f"- {k}: {v}")
    lines += ["", "CHECKPOINTS:"]
    for c in d.get("checkpoints", []):
        lines.append(f"- {c}")
    lines += [
        "",
        "EXECUTION ORDER: (1) create nodes and edges; (2) fill text/script; (3) generate keyframes only;",
        "(4) stop and report a contact sheet with shot ids and credits spent; (5) wait for human approval before video.",
    ]
    if d.get("notes"):
        lines += ["", "NOTES:"] + [f"- {n}" for n in d["notes"]]
    return "\n".join(lines)


def markdown(d):
    out = [f"# {d['title']}", "", d["goal"], "",
           f"- Duration: {d['duration']}s", f"- Aspect: {d['aspect']}", f"- Style: {d.get('style','—')}", ""]
    if d.get("characters"):
        out += ["## Assets", ""] + [f"- {c}" for c in d["characters"]] + [""]
    out += ["## Nodes", "", "| id | type | role |", "|---|---|---|"]
    out += [f"| {n['id']} | {n['type']} | {n.get('role','')} |" for n in d["nodes"]]
    out += ["", "## Edges", ""] + [f"- {a} → {b}" for a, b in d["edges"]]
    out += ["", "## Shots", "", "| id | sec | framing | action |", "|---|---|---|---|"]
    out += [f"| {s['id']} | {s['sec']} | {s.get('framing','')} | {s['action']} |" for s in d["shots"]]
    out += ["", "## Checkpoints", ""] + [f"- [ ] {c}" for c in d.get("checkpoints", [])]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("recipe")
    ap.add_argument("--format", choices=["prompt", "markdown", "json"], default="prompt")
    a = ap.parse_args()
    d = load(a.recipe)
    if a.format == "prompt":
        print(prompt(d))
    elif a.format == "markdown":
        print(markdown(d))
    else:
        print(json.dumps(d, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
