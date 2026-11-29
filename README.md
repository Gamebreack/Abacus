# Abacus — progress blocks for status messages

[![Latest release](https://img.shields.io/github/v/release/Gamebreack/Abacus)](https://github.com/Gamebreack/Abacus/releases)
[![License: MIT](https://img.shields.io/github/license/Gamebreack/Abacus)](LICENSE)
[![Validate](https://github.com/Gamebreack/Abacus/actions/workflows/validate.yml/badge.svg)](https://github.com/Gamebreack/Abacus/actions/workflows/validate.yml)

Abacus holds `progress-display`, an optional Agent Skill for long, multi-step agent work, where it is easy to lose track of where the whole job stands. During multi-step work the agent ends every status message with a small progress block, so one glance at the bottom of the message tells you how far along things are and what is still open.

> **Status:** v0.1.0 is the first release. See [CHANGELOG.md](CHANGELOG.md).

## What you get

- **The whole job at a glance**: the full work list, not just the step the agent is on right now.
- **Always in the same place**: during multi-step work the block closes every status message, including ones that ask a question or need your approval.
- **Honest progress**: the block mirrors the real state of the work, so it does not drift or overstate.
- **A stable list**: items keep their order from turn to turn, and changes to the list are called out.
- **Not a tracker**: it never replaces your backlog, issue tracker or plan.
- **Portable**: plain Markdown instructions. No runner, no adapters, no required host, model or service.

## What it looks like

A status message opens with the bottom line, then ends with the block. Sample output; the exact format and bar math live in the skill, and the validator checks this sample against them: [SKILL.md](skills/progress-display/SKILL.md#2-format).

```
4/7 steps [███████████░░░░░░░░░] 57% · Verifying
  ✓ Back up the existing files
  ✓ Update the configuration
  ✓ Rename the old modules
  ✓ Update the docs
  ● Run the checks
  ○ Record the changes
  ○ Open the pull request
```

## How it works

The full flow, checked against the skill: [flow-map.md](flow-map.md).

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","primaryTextColor":"#1b221e","lineColor":"#8a968f","clusterBkg":"transparent","clusterBorder":"#b7c0ba","titleColor":"#5d6962","edgeLabelBackground":"#ffffff"},"flowchart":{"curve":"basis","nodeSpacing":22,"rankSpacing":30,"padding":14,"htmlLabels":true}}}%%
flowchart LR
    M["<b>Status message</b><br/>during multi-step work"]
    B["<b>Bottom line</b><br/>short, comes first"]
    H["<b>Header bar</b><br/>done out of total"]
    C["<b>Checklist</b><br/>every item in the list"]
    U["<b>Updated every turn</b><br/>mirrors the real state"]

    M --> B
    B --> H
    H --> C
    C --> U
    %% 5: optional
    U -.->|"next message"| M

    classDef p1 fill:#dbe8f6,stroke:#4a7fb5,color:#1b221e
    classDef p2 fill:#fbefd2,stroke:#c3962c,color:#1b221e
    classDef p3 fill:#d8eee2,stroke:#3f8f68,color:#1b221e
    class M,B p1
    class H,C p2
    class U p3
    linkStyle 4 stroke:#8a968f,stroke-width:1.5px,stroke-dasharray:2 3
```

## Install

The skill follows the [Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md`. Put `skills/progress-display/` wherever your host discovers skills, or give `SKILL.md` to an agent directly.

```bash
git clone --branch v0.1.0 --depth 1 https://github.com/Gamebreack/Abacus.git
# then copy or symlink Abacus/skills/progress-display into your host's skills directory
```

### With MAO

[multi-agent-orchestration](https://github.com/Gamebreack/multi-agent-orchestration) (MAO) `mao-setup` offers the skill as an optional y/N install, like its other optional skills, once [PR #17](https://github.com/Gamebreack/multi-agent-orchestration/pull/17) there is merged. Until then, copy it by hand as above.

## Works well with

It pairs well with `session-modes` ([Janus](https://github.com/Gamebreack/Janus)) and `item-report` ([Herald](https://github.com/Gamebreack/Herald)), but needs neither.

## Repository layout

| Path | What |
|---|---|
| `skills/progress-display/SKILL.md` | the skill |
| `scripts/validate.py`, `tests/` | standard-library validator and its tests |
| `flow-map.md` | the flow, three diagrams |

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) covers checks, hooks, versioning and releases; changes are listed in [CHANGELOG.md](CHANGELOG.md). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md). Licensed under [MIT](LICENSE).
