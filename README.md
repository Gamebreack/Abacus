# Abacus — progress blocks for status messages

Abacus holds `progress-display`, an optional Agent Skill: it makes an agent end its status messages with a progress block, so you always see where the whole job stands.

> **Status: skill written, not released.** `skills/progress-display/SKILL.md` holds the rules. It is not yet wired into `mao-setup`, and nothing here is tagged or released.

## What it does

- **Every status message ends with the block**, including messages that ask a question or request approval.
- **Header:** done/total with a scope word (steps, fixes, items), a fixed-width 20-cell bar, the percent, and the current state.
- **Checklist:** one line per item, `✓` done, `●` in progress or waiting, `○` not started.
- **Short replies:** a very short reply with no work list carries the header line alone.

Example (the skill defines the exact format and the bar math):

```
2/5 steps [████████░░░░░░░░░░░░] 40% · Editing files…
  ✓ Read the request
  ✓ Plan the change
  ● Edit the files
  ○ Run the checks
  ○ Report the result
```

The path through these parts is drawn in [flow-map.md](flow-map.md).

## Install

The skill follows the [Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md`. Manual install: copy `skills/progress-display/` into the skills folder your agent harness reads.

### With MAO

Planned: [multi-agent-orchestration](https://github.com/Gamebreack/multi-agent-orchestration) (MAO) `mao-setup` will offer the skill as an optional y/N install, like its other optional skills. This is not wired into `mao-setup` yet.

## Repository layout

| Path | What |
|---|---|
| `skills/progress-display/SKILL.md` | the skill |
| `scripts/validate.py`, `tests/` | standard-library validator and its tests |
| `flow-map.md` | the flow, three diagrams |

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) covers checks, hooks, versioning and releases; changes are listed in [CHANGELOG.md](CHANGELOG.md). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md). Licensed under [MIT](LICENSE).
