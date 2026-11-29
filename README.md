# Abacus — progress blocks for status messages

Abacus holds `progress-display`, an optional Agent Skill: it makes an agent end its status messages with a progress block, so you always see where the whole job stands.

> **Status: stub / work in progress.** The skill's rules are not written yet; `skills/progress-display/SKILL.md` is a placeholder. Nothing here is released.

## What it will do

- **Every status message ends with the block**, including messages that ask a question or request approval.
- **Header:** done/total with a scope word (steps, fixes, items), a fixed-width 20-cell bar, the percent, and the current state.
- **Checklist:** one line per item, `✓` done, `●` in progress or waiting, `○` not started.
- **Short replies:** a very short reply with no work list carries the header line alone.

Intended shape (illustrative; the final format is defined by the skill once written):

```
2/5 steps [████████░░░░░░░░░░░░] 40% · Editing files…
  ✓ Read the request
  ✓ Plan the change
  ● Edit the files
  ○ Run the checks
  ○ Report the result
```

The path through these parts is drawn in [flow-map.md](flow-map.md), with every unwritten part marked as missing.

## Install

Not installable yet. Once written, the skill follows the [Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md`. Put `skills/progress-display/` wherever your host discovers skills.

### With MAO

Planned: [multi-agent-orchestration](https://github.com/Gamebreack/multi-agent-orchestration) (MAO) `mao-setup` will offer the skill as an optional y/N install, like its other optional skills. This is not wired into `mao-setup` yet.

## Repository layout

| Path | What |
|---|---|
| `skills/progress-display/SKILL.md` | the skill (stub) |
| `scripts/validate.py`, `tests/` | standard-library validator and its tests |
| `flow-map.md` | the intended flow, three diagrams |

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) covers checks, hooks, versioning and releases; changes are listed in [CHANGELOG.md](CHANGELOG.md). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md). Licensed under [MIT](LICENSE).
