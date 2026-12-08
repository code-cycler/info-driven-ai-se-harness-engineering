---
name: proj-overview
description: Human-readable project-mastery view generator. Scans project structure, governance, and functional surfaces to overwrite PROJECT-OVERVIEW.md (first-reading entry with 8 sections, ADR/OD summaries, vertical BFS/DFS mermaid graphs), adding no authority. Triggers: "project map", "regenerate project view", "I'm lost".
lang: en
en-source: skills/proj-overview/SKILL.md
zh-hash: 38d8f415c5f4
---

[中文](../../../skills/proj-overview/SKILL.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

> Governance history: see this skill directory's `CHANGELOG.md` in the project repository (project side only); intentional forks: see `FORK-NOTES.md` in this directory (absent = no rule-body fork).

<what-to-do>

Generate a project-mastery overview **for humans** — the **first-reading entry** where human context reloads begin. Whereas harness files serve rigorous AI context reconstruction, this artifact serves human comprehension as a strictly read-only derived view without freehand invention.

## Positioning & boundaries

- **Cross-cutting generator**: outside the 5-stage main loop; pure generation — never initiates interactive structured questioning.
- **Single derived view**: adds no authority, does not participate in precedence arbitration, and **source files always govern** (`primary entry doc` targets AI sessions / `README` targets adopters / `PROJECT-OVERVIEW.md` targets broad human orientation).
- **Three-tier governance trimming**: `strict` triggers refresh reminders at feature merge closeout; `standard` generates manually on demand; `lightweight` skips.
- **No takeover of live logs**: active tracking stays in `TODO`/`CHANGELOG`/`STATUS-LOG`; summaries go stale whenever source files move. Never authorize one-way-door decisions (publish/delete/spend/desensitize) from stale summaries — verify source files first.

## Four-step main flow

1. **Layered scan (never full deep-read)**: read structural roots (`README`, primary entry doc like `AGENTS.md`, tree); read headers of `CONTEXT`/`design/` indexes + **all ADRs/ODs** (title + status/decision opener for 1-line summary); read key `N` mainline files inferred from recent commits/status docs.
2. **Extract**: two node kinds (functional/structural, artifact/info) and three edge kinds (contains, depends, flows/triggers). Fetch status snapshot **verbatim at generation time** from `harness/state/state.json` (`meta.status_line` / `next` + mainline tree node) without inventing conclusions; if state machine is absent, cite status-file header / `git log` and flag noticeable mismatch to human instead of ghost-writing.
3. **Organize in fixed 8 sections**: ① Positioning → ② Reading guide (3/15 min/lookup) → ③ Structural panorama (BFS graph + zone index table) → ④ Governance summaries → ⑤ Decision timeline → ⑥ Status snapshot → ⑦ DFS deep chains → ⑧ Task-driven lookup index.
4. **Render**: Markdown + vertical mermaid blocks; keep short IDs in graphs and relative markdown links in adjacent index tables.

## Output specification (hard constraints)

- **Path**: `<project-root>/PROJECT-OVERVIEW.md`, overwritten cleanly on manual invocation.
- **Header trio**: timestamp + source-file inventory + explicit "source files govern / first-reading entry" banner.
- **Reading guide**: 3–5 lines mapping 3-minute recovery (`①⑥⑤`), 15-minute framing, and lookup (`⑧⑦`).
- **Summary rules**: lead with staleness warning; 3-column ADR table (exact decision opener, spot-check 3 on build) & 3-column OD table (direct status read, no AI inference); row count must equal exact source count.
- **Graph spec**: every diagram `flowchart TD` (never `direction LR` inside subgraphs); 1 BFS overview ≤30 nodes; 3–5 dynamic DFS chains ≤30 nodes each; 2–12 total graphs.
- **No hard line cap**: self-check fact sections against sources and narrative sections ≤15 lines; freshness relies on the header trio.

## Ergonomics, style & self-check

- Progressive disclosure: overview → structure index → deep file#section anchors; keep cognitive ergonomics anchored to `CONTEXT.md`.
- Forbidden style: metaphors, literary fluff, emotional adjectives; use standard SE terms only.
- One-off self-check on generation: confirm 8 sections, 0 `direction LR`, exact table row counts, relative links present, verify mermaid rendering in temp browser HTML and clean up; optional 3-day amnesia test (3 core questions answered in ≤15 min).

</what-to-do>
