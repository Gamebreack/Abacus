# Flow map — from a status to a progress block

The path through the `progress-display` skill, from A (agent has a status to send) to B (reader sees the message). The source is `skills/progress-display/SKILL.md`; the [README](README.md) gives the overview.

Renders on GitHub and claude.ai; VS Code needs a Mermaid extension.

> **Status:** reviewed by a fresh agent; not rendered. Every stage below exists in `skills/progress-display/SKILL.md`. There is no code to run: the skill is instructions the agent follows. First release: v0.1.0. `mao-setup` offers it as an optional skill once that change lands in MAO; until then, installing it is a manual copy.
> Lines: solid = exists · red dashed or red band = missing · dotted = optional or read-only · "no code yet" (or "not described") box = missing stage · grey = outside the target · light grey dashed box = side path

## 1. What happens

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","primaryTextColor":"#1b221e","lineColor":"#8a968f","clusterBkg":"transparent","clusterBorder":"#b7c0ba","titleColor":"#5d6962","edgeLabelBackground":"#ffffff"},"flowchart":{"curve":"basis","nodeSpacing":22,"rankSpacing":30,"padding":14,"htmlLabels":true,"subGraphTitleMargin":{"top":6,"bottom":14}}}}%%
flowchart TD
    A["<b>Agent has a status</b><br/>during multi-step work"]
    B["<b>Reader</b><br/>sees the message"]

    subgraph F1["Phase 1 · Decide"]
        S1["<b>Bottom line first</b><br/>short message, then the block"]
        S2["<b>Work list or not</b><br/>list known, or a very short reply"]
    end

    subgraph F2["Phase 2 · Build the block"]
        S3["<b>Header</b><br/>done/total, 20-cell bar, percent, state"]
        S4["<b>Checklist</b><br/>one ✓ ● ○ line per item"]
        S5["<b>Header line only</b><br/>short reply, no work list"]
    end

    subgraph F3["Phase 3 · Keep it true"]
        S6["<b>Stable order</b><br/>update every turn, say list changes"]
    end

    A -->|"status"| S1
    S1 -->|"then"| S2
    S2 -->|"work list"| S3
    S3 -->|"then"| S4
    S2 -.->|"no list"| S5
    S4 -->|"block"| S6
    S5 -->|"header"| B
    S6 -->|"message"| B

    classDef ext fill:#e7eae8,stroke:#8a968f,color:#1b221e
    classDef side fill:#f4f5f4,stroke:#b7c0ba,color:#1b221e,stroke-dasharray:4 3
    classDef p1 fill:#dbe8f6,stroke:#4a7fb5,color:#1b221e
    classDef p2 fill:#fbefd2,stroke:#c3962c,color:#1b221e
    classDef p3 fill:#d8eee2,stroke:#3f8f68,color:#1b221e
    class A,B ext
    class S1,S2 p1
    class S3,S4 p2
    class S5 side
    class S6 p3
```

| Phase | In one line |
|---|---|
| Decide | End every status message with the block, also one that asks a question or approval; bottom line first, block in a plain code block. |
| Build the block | Header with bar math (done means verified done), then one ✓ ● ○ line per item; a very short reply gets the header line alone. |
| Keep it true | Same order each turn; when items are added or dropped, update the total and say so. |

## 2. Who talks to whom

The skill instructs the agent; the agent, not the skill, writes and sends the message. Colors here only tell who is who.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","primaryTextColor":"#1b221e","lineColor":"#8a968f","edgeLabelBackground":"#ffffff"},"flowchart":{"curve":"basis","nodeSpacing":36,"rankSpacing":44,"padding":14,"htmlLabels":true}}}%%
flowchart TD
    SK["<b>progress-display</b><br/>the skill"]
    AG["<b>Agent</b><br/>any host that loads skills"]
    RD["<b>Reader</b><br/>the user"]

    SK -->|"rules"| AG
    AG -->|"message and block"| RD

    classDef ext fill:#e7eae8,stroke:#8a968f,color:#1b221e
    classDef front fill:#ffffff,stroke:#3d4a43,color:#1b221e,stroke-width:1.5px
    classDef ours fill:#ffffff,stroke:#1b221e,color:#1b221e,stroke-width:2px
    class AG ext
    class RD front
    class SK ours
```

## 3. The life of one status message

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","actorBkg":"#e7eae8","actorBorder":"#8a968f","actorTextColor":"#1b221e","actorLineColor":"#c3cbc6","signalColor":"#5d6962","signalTextColor":"#1b221e","sequenceNumberColor":"#ffffff","noteBkgColor":"#f1f3f1","noteBorderColor":"#b7c0ba","noteTextColor":"#1b221e"},"sequence":{"mirrorActors":false,"messageMargin":24,"boxMargin":8,"actorMargin":40,"messageFontSize":15,"actorFontSize":15,"noteFontSize":14}}}%%
sequenceDiagram
    autonumber
    participant SK as progress-display
    participant AG as Agent
    participant RD as Reader
    SK-)AG: rules, loaded for a status message
    AG->>AG: writes the bottom line
    AG->>AG: counts verified-done items, builds header and checklist
    AG->>RD: sends the message ending with the block
    AG->>AG: next turn: updates the block, same order
```

## Where it lives

| Phase | Path |
|---|---|
| Decide, Build the block, Keep it true | `skills/progress-display/SKILL.md` |
| Checks | `scripts/validate.py`, `tests/` |

When the flow changes, the map changes in the same PR.

Updated 2026-11-29 · Abacus main d97cdba
