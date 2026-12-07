# Recipe 04 — Change upstream without regenerating everything

- **Status:** `source-checked`
- **Goal:** edit a line of script and keep every approved shot that is still valid.
- **Inputs:** an existing graph with approved keyframes.
- **Output:** a new version branch with a minimal diff.

## The habit

Before editing, duplicate the workflow (version branch). LibTV propagates changes downstream; you want to choose what re-runs, not discover it after a batch.

## Steps

1. Duplicate the current graph and name it `v2-<change>`.
2. Change **one** upstream field (a line, a shot duration, a character detail). Do not mix unrelated edits.
3. Look at every downstream node and mark: **keep**, **re-approve**, **regenerate**.
4. Re-run only the marked nodes. Approved keyframes that are still consistent stay.
5. Compare v1 and v2 side by side at the same timestamps.
6. If the change should not touch the rest of the film, split it into a separate branch instead (see [Recipe 08](./08-style-jump.md)).
7. Record what propagated and what did not; this becomes the recipe's failure-mode section.

## Pass criteria

- The diff is explainable in one sentence.
- No untouched shot silently changed.
- Credits spent are proportional to the change, not the whole film.

## Failure modes

- **Everything re-ran** → the changed node feeds the whole graph; branch instead of editing in place.
- **Nothing re-ran** → the downstream node was not actually linked; check the edge.
- **Two versions look identical but one is worse** → compare at the same frame, not the poster frame.

## Cost notes

Version branches are cheaper than undo. A duplicate graph costs nothing; a full re-render does.
