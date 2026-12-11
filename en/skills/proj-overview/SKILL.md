---
name: proj-overview
description: Human-readable dual project-mastery view generator. Scans structure, governance, mechanisms, and code without artificial caps to generate read-only PROJECT-OVERVIEW.md (progressive folding) and PROJECT-OVERVIEW.html (interactive zoomable board): layered architecture BFS + end-to-end mechanism DFS + source-anchored synthesis. Triggers: "project map", "project panorama", "regenerate project view", "re-orient", "I'm lost".
lang: en
en-source: skills/proj-overview/SKILL.md
zh-hash: 7c5dde26a4ce
---

[中文](../../../skills/proj-overview/SKILL.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

> Governance history: see this skill directory's `CHANGELOG.md` in the project repository (project side only); intentional forks: see `FORK-NOTES.md` in this directory (absent = no rule-body fork).

<what-to-do>

Generate **dual project-mastery views for humans — the first-reading entry where human context reloads and global orientation begin**. Under the dual-modality information architecture, state ledgers and audit trails serve exact AI retrieval, while these deliverables build human mental models: strictly read-only derived views with **no artificial hard caps on nodes, chains, layers, or lines**, expanding naturally by real architecture complexity and taming load via progressive disclosure and interactive zooming.

## Positioning & boundaries

- **Cross-cutting tool**: outside the 5-stage main loop; pure generation — never triggers interactive structured questioning.
- **Same-source dual read-only views** (`PROJECT-OVERVIEW.md` + self-contained offline single-page `PROJECT-OVERVIEW.html`): add no authority, never participate in precedence arbitration, and **source files govern** (primary entry doc targets AI session routing / `README` targets adopters / these views target deep human grasp of global architecture, trade-offs, and mechanisms).
- **Milestone freshness & three-tier governance trimming**: `strict` and `standard` must refresh both views when phases/features close, ADRs change, or family modules shift (minor daily commits need no forced rebuild; validators emit non-blocking staleness advisories only); `lightweight` skips or generates manually on demand.
- **Source-anchored structured synthesis**: **abolishes mechanical "verbatim first-sentence copy / no cross-section synthesis" truncation** in favor of **source-anchored structured synthesis** (every claim and trade-off links to source evidence; invention without sources is forbidden), conveying architectural rationale, conflict context, and active constraints; authorize one-way doors (publish/delete/spend/desensitize) only after checking primary source files.

## Four-step main flow

1. **Tiered panorama scan (cover reality, no arbitrary trimming)**:
   - Structural & entry surface: `README`, project primary entry doc (e.g. `AGENTS.md`), tree, and core module entries;
   - Mechanism & code surface: module/skill core specs, key scripts, or core business flows;
   - Governance & decision surface: `CONTEXT.md` concepts, **all ADRs** (read conflict background, decision, rejected alternatives, and consequences), **all active `OPEN-DECISIONS.md` entries** (including placeholders and revisit triggers);
   - State & evolution surface: project state machine (`harness/state/state.json`, if enabled) or open `TODO.md` items, plus recent `CHANGELOG.md` / `STATUS-LOG.md` heads.
2. **Dual-traversal modeling & source-anchored synthesis (core correction)**:
   - **BFS (breadth-first · layered spatial architecture topology, never a physical folder tree)**: expand top-down from `L0 system mission & core invariants` → `L1 subsystem functional domains and lateral dependencies/constraints` → `L2 module capability groups, I/O & niche boundaries` (add `L3+` if true complexity demands it; physical folders sit only in an auxiliary lookup table).
   - **DFS (depth-first · end-to-end running mechanism chains, never a chronological diary)**: pierce top-to-bottom from triggers down to on-disk artifacts, scripts, and assertion gates along core business flows, permission/delegation control flows, state-write & anti-drift chains, and active mainline/blocker trees; chain count matches actual core mechanisms with no cap.
   - **Decision-flesh synthesis**: extract the trio "what conflict/pain it solves + why alternatives were rejected + hard constraints imposed now" for ADRs, and "blocker + current reversible placeholder + concrete revisit trigger" for active ODs; extract current position and immediate next action faithfully from `state.json` or open `TODO.md`.
3. **Organize in 8 cognitive-progression sections**:
   ① Positioning & core soul (one-sentence thesis, core invariants & three-entry split) → ② Reading guide (3-min cockpit / 15-min architecture / problem lookup) → ③ Current cockpit snapshot (current state, next first action, active tree & blockers) → ④ BFS layered architecture panorama (multi-level topology graphs + capability matrix + folder table) → ⑤ DFS end-to-end mechanism chains (vertical flow graphs + stop/artifact anchors) → ⑥ Governance & decisions panorama (thematic clusters + native `<details>` collapsible tables for all ADRs & active ODs; closed cold archive referenced by count and link only) → ⑦ Key evolution milestones (concise causal turning points) → ⑧ Problem-oriented lookup index ("I want to find/edit/verify X → go to Y").
4. **Dual-format same-source rendering**:
   - **`PROJECT-OVERVIEW.md`** (repo root, git-tracked): render all Mermaid diagrams vertically via `flowchart TD` (never `direction LR` inside subgraphs), paired with native `<details><summary>` folding so top-level skeletons read in one screen while git diffs stay clean.
   - **`PROJECT-OVERVIEW.html`** (repo root, git-tracked): self-contained offline single-page interactive board (zero external build chain; inline clean styles + filter/zoom scripts) supporting tabs (Cockpit / BFS zoom topology / DFS mechanism chains / searchable & filterable ADR/OD cards / lookup index).

## Output spec & ergonomics

- **Header trio**: generation timestamp + source coverage inventory + "source files govern; dual read-only first-reading entry" banner.
- **Zero artificial numeric caps**: abolish per-graph node caps, total graph caps, DFS chain caps, and line caps; manage cognitive load via three progressive-disclosure levers — ① top-level high-cohesion chunks (e.g. four intents/subsystems), ② `<details>` folding in Markdown, and ③ tabs/zoom/search/filters in HTML.
- **Prose & readability**: follow human-mandatory readability norms — clear short sentences, plain-language gloss on first mention of specialized terms, no empty literary metaphors, and relative source links grounding every claim.

## Triggers & self-check

- Triggers live in frontmatter; every invocation overwrites both `PROJECT-OVERVIEW.md` and `PROJECT-OVERVIEW.html` cleanly.
- Post-generation check: all 8 sections present; 0 `direction LR` hits in `.md`; BFS is truly abstract layered architecture + lateral couplings; DFS is truly end-to-end mechanism chains; ADR/active-OD counts match source files with trade-offs/triggers intact; both `.md` and `.html` pass project desensitization scan with 0 hits.
- Amnesia test (human criterion): after days away, read either view alone and answer in ≤15 min "how the system fits together / where key decision trade-offs sit / what the immediate next first action is".

</what-to-do>