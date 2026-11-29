# Flow map — from a status to a progress block

The path through the `progress-display` skill as its [README](README.md) describes it, from A (agent has a status) to B (reader). The README is the only source, and it lists the parts without an order. The order is not defined until the skill is written, so each part below is joined only to A and B and no stages are chained.

Renders on GitHub and claude.ai; VS Code needs a Mermaid extension.

> **Status:** draft — not reviewed (no fresh reviewer available when written; not rendered). Only the skill stub exists (`skills/progress-display/SKILL.md`: frontmatter and a placeholder body), so every stage is missing. Nothing else is committed yet.
> Lines: solid = exists · red dashed or red band = missing · dotted = optional or read-only · "no code yet" (or "not described") box = missing stage · grey = outside the target · light grey dashed box = side path

## 1. What happens

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","primaryTextColor":"#1b221e","lineColor":"#8a968f","clusterBkg":"transparent","clusterBorder":"#b7c0ba","titleColor":"#5d6962","edgeLabelBackground":"#ffffff"},"flowchart":{"curve":"basis","nodeSpacing":22,"rankSpacing":30,"padding":14,"htmlLabels":true,"subGraphTitleMargin":{"top":6,"bottom":14}}}}%%
flowchart TD
    A["<b>Agent has a status</b><br/>a message is about to be sent"]
    B["<b>Reader</b><br/>sees the message"]

    subgraph F1["Named in the README · order not defined yet"]
        S1["<b>Block ends every message</b><br/>no code yet"]
        S2["<b>Header</b><br/>no code yet"]
        S3["<b>Checklist</b><br/>no code yet"]
        S4["<b>Header line only</b><br/>no code yet"]
    end

    %% 0: missing
    A -->|"in"| S1
    %% 1: missing
    A -->|"in"| S2
    %% 2: missing
    A -->|"in"| S3
    %% 3: missing
    A -->|"in"| S4
    %% 4: missing
    S1 -->|"out"| B
    %% 5: missing
    S2 -->|"out"| B
    %% 6: missing
    S3 -->|"out"| B
    %% 7: missing
    S4 -->|"out"| B

    classDef ext fill:#e7eae8,stroke:#8a968f,color:#1b221e
    classDef p1 fill:#dbe8f6,stroke:#4a7fb5,color:#1b221e
    class A,B ext
    class S1,S2,S3,S4 p1
    linkStyle 0,1,2,3,4,5,6,7 stroke:#c0392b,stroke-width:2.5px,stroke-dasharray:6 4
```

| Stage | In one line |
|---|---|
| Block ends every message | Also when it asks a question. **No code yet.** |
| Header | done/total, 20-cell bar, percent, state. **No code yet.** |
| Checklist | one ✓ ● ○ line per item. **No code yet.** |
| Header line only | short reply, no work list. **No code yet.** |

## 2. Who talks to whom

The skill is meant to instruct the agent; the agent, not the skill, writes and sends the message. Colors here only tell who is who.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","primaryTextColor":"#1b221e","lineColor":"#8a968f","edgeLabelBackground":"#ffffff"},"flowchart":{"curve":"basis","nodeSpacing":36,"rankSpacing":44,"padding":14,"htmlLabels":true}}}%%
flowchart TD
    SK["<b>progress-display</b><br/>stub skill"]
    AG["<b>Agent</b><br/>any host that loads skills"]
    RD["<b>Reader</b><br/>the user"]

    %% 0: missing
    SK -->|"rules"| AG
    %% 1: missing
    AG -->|"message and block"| RD

    classDef ext fill:#e7eae8,stroke:#8a968f,color:#1b221e
    classDef front fill:#ffffff,stroke:#3d4a43,color:#1b221e,stroke-width:1.5px
    classDef ours fill:#ffffff,stroke:#1b221e,color:#1b221e,stroke-width:2px
    class AG ext
    class RD front
    class SK ours
    linkStyle 0,1 stroke:#c0392b,stroke-width:2.5px,stroke-dasharray:6 4
```

## 3. The life of one status message

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","actorBkg":"#e7eae8","actorBorder":"#8a968f","actorTextColor":"#1b221e","actorLineColor":"#c3cbc6","signalColor":"#5d6962","signalTextColor":"#1b221e","sequenceNumberColor":"#ffffff","noteBkgColor":"#f1f3f1","noteBorderColor":"#b7c0ba","noteTextColor":"#1b221e"},"sequence":{"mirrorActors":false,"messageMargin":24,"boxMargin":8,"actorMargin":40,"messageFontSize":15,"actorFontSize":15,"noteFontSize":14}}}%%
sequenceDiagram
    autonumber
    participant SK as progress-display
    participant AG as Agent
    participant RD as Reader
    rect rgba(192, 57, 43, 0.10)
        SK-)AG: rules (missing · stub only)
        AG->>AG: forms the header and the checklist
        AG->>RD: sends the message ending with the block
    end
```

All steps are missing: only the stub exists.

## Where it lives

| Stage | Path |
|---|---|
| All stages | `skills/progress-display/SKILL.md` (stub) |
| Checks | `scripts/validate.py`, `tests/` |

When the flow changes, the map changes in the same PR.

Updated 2026-11-29 · Abacus main (no commits yet)
