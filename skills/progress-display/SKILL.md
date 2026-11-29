---
name: progress-display
description: "End status messages with a progress block: a header bar plus a checklist of every item in the work list. Load it for any status message during multi-step work, including messages that ask a question or request approval, and whenever you report progress on a work list."
---

# Progress display

Keep the reader oriented on the whole job. End every status message during multi-step work with a progress block that covers the entire work list, not just the current item.

## 1. When to show the block

- End every status message during multi-step work with the block. That includes messages that ask a question or request approval.
- Update the block every turn so it mirrors the real state.
- Put a short bottom-line message first, then the block in a plain code block, so the bar aligns in a monospace font.
- A very short status reply, with no list worth showing, carries the header line alone.

## 2. Format

```
2/6 steps [███████░░░░░░░░░░░░░] 33% · Editing files…
  ✓ Back up the existing files
  ✓ Update the configuration
  ● Rename the old modules
  ○ Update the docs
  ○ Record the changes
  ○ Run the checks
```

**Header:** `<done>/<total> <scope word> [<bar>] <percent>% · <current action or state>`

- Scope word: `steps`, `fixes`, `items`, or a milestone label such as `M1`.
- Bar: exactly 20 cells between `[` and `]`, `█` for done, `░` for remaining.
- State after ` · `: the current action or condition, for example `Editing files…`, `Verifying`, `Holding`, `Waiting for you`, `Done`.

**Bar math:**

- Filled cells = round(done / total × 20), rounding halves up.
- Percent = round(done / total × 100), rounding halves up.
- Total 0: show `0/0`, an empty bar and `0%`.
- Count an item as done only when it is verified done, not when it has started.

**Item lines:** one per item, indented two spaces.

- `✓` done.
- `●` in progress or waiting.
- `○` not started.
- Keep the item text short. A few words of state may follow after a colon, for example `● Run the checks: waiting for approval`.

## 3. Keep the list stable

- Keep items in the same order from turn to turn.
- When items are added or dropped, update the total and say so in the message, for example "Added one step, so the total is now 7."

## 4. Don't

- Don't show only the current item.
- Don't mark an item done before it is.
- Don't let the block drift from the real state of the work.

## What this skill is not

It is not a task tracker. The block mirrors the real state of the work. It does not replace the project's backlog, issue tracker or plan.
