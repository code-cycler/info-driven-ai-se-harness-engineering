---
name: proj-overview
description: Human-readable dual project-mastery view generator. Splits read-only outputs into a minimalist .md quick-starter and an exhaustive .html offline dictionary stamped with a 5-field plaintext freshness fingerprint; supports cross-tab badge search without artificial caps. Triggers: "project map", "project panorama", "regenerate project view", "re-orient", "I'm lost".
lang: en
en-source: skills/proj-overview/SKILL.md
zh-hash: b7c80009bf32
---

[中文](../../../skills/proj-overview/SKILL.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

> Governance history: see this skill directory's `CHANGELOG.md` in the project repository (project side only); intentional forks: see `FORK-NOTES.md` in this directory (absent = no rule-body fork).

<what-to-do>

Generate **dual project-mastery views for humans — the first-reading entry where human context reloads and global orientation begin**. Under dual-context ergonomics, machine ledgers serve exact AI retrieval, while human working memory is brief and low-bandwidth. Therefore, both formats split roles cleanly: `.md` serves as a 5-minute quick-starter and `.html` serves as the exhaustive offline project dictionary, strictly read-only with **no artificial caps on nodes, chains, or lines**.

## Positioning & boundaries

- **Cross-cutting tool**: outside the 5-stage loop; pure generation — never initiates interactive questionnaires.
- **Role-split, same-source read-only views** (`PROJECT-OVERVIEW.md` + self-contained `PROJECT-OVERVIEW.html`): add no authority, never arbitrate precedence, and **source files govern** (primary entry doc routes AI / `README` serves new adopters / `.md` rebuilds human mental models in 5 minutes / `.html` answers exhaustive ADR/OD/module lookups).
- **Five-field plaintext fingerprint & milestone freshness**: `strict`/`standard` tiers refresh both views when phases close, ADRs or active ODs change, evolution-tree status shifts, or non-history files in distributed skills change (`lightweight` skips on demand). Stamp the exact same header comment in both files:
  `<!-- overview-fingerprint: mainline=<id>;tree=<id:status,...>;adr=<N>:<max>;od=<N>;skills=<dirs>:<dist_files> -->`
  where `mainline`/`tree` come from state JSON (sorted by node id; empty/none if absent), `adr` is decided ADR count and max number, `od` is active OD count, and `skills` is skill-dir count plus non-history (`CHANGELOG.md`/`DESIGN.md` excluded) distributed file count — never hardcode repo-private script names.
- **Source-anchored synthesis**: link every judgment and trade-off to source evidence (no invention without sources); verify primary sources before one-way doors (publish/delete/spend/desensitize).

## Four-step main flow

1. **Panorama scan**: read entry/README docs, core specs/scripts, glossary, all ADRs (conflict/decision/rejected/constraint), all active ODs (blocker/placeholder/revisit trigger), live TODOs, and state ledger.
2. **Dual-traversal modeling**: **BFS** (abstract layered architecture and lateral couplings, never a physical folder tree) and **DFS** (end-to-end running mechanism chains from trigger to disk/validation gates, never a chronological diary).
3. **Generate `PROJECT-OVERVIEW.md` (5-minute quick-starter, no hard line cap)**:
   - ① Header banner, 5-field fingerprint, and pointer stating live progress is NOT duplicated statically here (link `TODO.md` & primary entry doc);
   - ② One-sentence thesis and 3 core guardrails;
   - ③ Acronym-free 3-tier `flowchart TD` diagram (`L0 -> L1 domains -> L2 mechanisms`, no invented codes or `direction LR`) + 4-line plain mechanism chain summary + core folder lookup table;
   - ④ Unified 4 natural-intent cards (`Think clearly` / `Poke holes` / `Get it built` / `See the whole board`) + direct links to `TODO.md`, `PROJECT-OVERVIEW.html`, `CONTEXT.md`, and logs. **Never** dump full ADR/OD tables or static next-step lists into `.md`.
4. **Generate `PROJECT-OVERVIEW.html` (exhaustive offline project dictionary)**:
   - Self-contained zero-build SPA carrying the identical 5-field fingerprint; Cockpit shows live status and links directly to `TODO.md` (no static next-steps copy); expands full BFS tables, DFS chains, collapsible ADR/OD cards, and milestones;
   - Map all skills strictly to the canonical 4 intents (drop legacy 6-category labels and file-count thresholds);
   - Global search scans `.card`/`tr`/`details` across all tabs (skipping outer wrapper `.card`s containing nested items), adds `.search-hit` outlines, and renders **clickable per-tab hit badges** in the top banner (switch tab and scroll only on human click, never mid-typing).

## Triggers & self-check

- Each trigger overwrites both views; prose follows human readability rules (short plain sentences, gloss jargon on first mention, zero empty metaphors).
- Self-check: identical 5-field fingerprint in both headers; `.md` has zero full ADR/OD tables, zero static next-steps, and 0 `direction LR` hits; `.html` drops static next-steps, classifies all skills under the 4 intents, and switches tabs cleanly on badge click; both files pass desensitization with 0 hits.

</what-to-do>
