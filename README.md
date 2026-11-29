# Abacus — progress blocks for status messages

Abacus holds `progress-display`, an optional Agent Skill: it makes an agent end its status messages with a progress block, so you always see where the whole job stands.

> **Status: skill written, not released.** `skills/progress-display/SKILL.md` holds the rules. It is not yet wired into `mao-setup`, and nothing here is tagged or released.

## What it does

It ends each status message with a block: a header line with a 20-cell bar, then one checklist line per item. The exact format, bar math and short-reply case live in one place, [`skills/progress-display/SKILL.md`](skills/progress-display/SKILL.md); the path through them is drawn in [flow-map.md](flow-map.md).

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
