---
name: project-state
description: Project state machine (cross-cutting infrastructure type, 10th in the skill family). Uses harness/state/state.json as the machine-readable master (the AI's fact source), uniformly managing file-level entity state (role/lifecycle/freshness dimensions) + the evolution state tree (feature/stage/branch, unique mainline pointer) + host capability profiles; CRUD in two primitive groups (entity group register/query/update/retire/batch-scan + tree group fork/merge/suspend/kill); one-way projection into the TODO header and CLAUDE status section (psm fences); assertions live in scripts/state-check.py. Does exactly four things: state model + CRUD + assertions + probing — no view rendering (proj-overview's domain), no layout governance (doctor-harness's domain), no execution orchestration (long-running's domain). Triggers: "state machine update", "state backfill", "state drift", "register files", "state query", "batch registration". Spec authority: the L1 contract (in this repository); ADR-0027/0028.
lang: en
en-source: skills/project-state/SKILL.md
zh-hash: ebcb5712a3f0
---

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

<what-to-do>

Maintain the project's unified state model: file-level entity state + evolution state tree + host profiles — one master, one-way projection, assertions as backstop.

## Iron rules

1. **The AI makes no judgment calls for the human** — state is factual record; judgment-bearing transitions (kill/suspend/merge adjudication) are triggered by process events (layer gates / stage close-outs) or by the human; the AI only executes and leaves a trail.
2. **Record and assert only; never modify sources** — entity file contents are untouched; drift repair touches only the carriers' fenced zones (file-to-file drift) or escalates to human adjudication (file-to-reality drift, ADR-0016 semantics).
3. **Never touch outside the fences** — inside the `<!-- psm:begin/end -->` fences of the projection carriers (TODO header / CLAUDE status section), hand edits are forbidden (assertion ① backstops); the human-written zones outside fences are untouched.
4. **Sediment immediately, never batch** — state-machine updates happen in the same batch as the events that produce the state (aligning with design-Q/long-running's existing iron rules); there is no periodic regeneration.
5. **No raw information is lost** — retire is a marker, not physical deletion; killed tree branches record a death snapshot; git is the version history — the master keeps no events log (commits are the change history).

## Master structure (harness/state/, dual-track)

- `state.json` machine-readable master: four top-level keys — `meta` (schema_version / generated-at / status_line / next) / `entities` (keys = file relative paths, **path-sorted**) / `tree` (nodes sorted by id + the mainline pointer) / `host` (three-capability profiles). **Stable key order is a hard constraint** (shrinks the git merge-conflict surface).
- `state.db` SQLite write medium (optional track, [ADR-0029](../../../harness/adr/0029-sqlite-write-medium-trust-anchor.md)): the sole constrained write entry for CRUD — schema CHECK enums / primary-key uniqueness / dangling-reference checks **mechanically reject hallucinated values at the write entry** (countering the "AI-written md trustworthiness" problem without relying on AI self-discipline); state.json is mechanically exported by `state-db.py` (overwriting; the sole master and the triple contract — git-diff readability / hand-edit fallback / lock-free merging — all preserved). Commands always exist, no explicit switch: adoption is expressed by usage (a small project not using it = naturally not enabled; a large project enables it); carried by `.gitignore` (binaries stay out of git; rebuildable from state.json in git).
- `state.md` human-readable derivation: generated overwriting (entity table + tree mermaid + host table); `role-rules.json` role-inference rules (order = priority, human-editable). On the db track, state.md/fence regeneration is carried by export's post-write projection.
- freshness is not stored: mechanical state derives from git on demand; semantic override declarations (e.g. PROJECT-OVERVIEW defers to source files) go in the entity's `freshness_note`.

## CRUD primitives (operations are state transitions)

**Entity group** (object = files; db track = via `python3 scripts/state-db.py`, the constrained write entry with mandatory post-write triple projection; projects without the db = the AI edits state.json directly, same source as the hand-edit fallback channel):
- `register <path>` register a new file (role inferred per role-rules; lifecycle defaults to "active"; a nonexistent file = hallucinated path, rejected)
- `query <path|role|lifecycle>` single entity / filter by dimension / tree queries; the db track adds `query --sql "SELECT ..."` (query_only read-only connection, SELECT only) — SQL filtering / aggregation / large-inventory scans
- `update <path> <field=value>` update state fields (including lifecycle transitions: draft → active → closed → retired; field whitelist role/lifecycle/freshness_note)
- `retire <path>` retirement marker (not physical deletion — forgetting is deferred, OD-29 item ⑤)
- `batch-scan` bulk backfill (end of session / legacy restructuring; assertion ③'s unregistered list is its input; a subagent can carry it; rejection details go into the report)
- `re-import` (db track) fully flows a hand-edited state.json back into the db; refused and escalated if the db has unexported transactions (guards against overwriting and losing writes)

**Tree group** (object = workflow units; four states = active/merged/suspended/abandoned):
- `fork` (open a branch; worktree start = fork; logical branches decouple from git physical branches)
- `merge` (into the mainline, recording the merge point; **a layer gate passing / a stage closing = merge**)
- `suspend` / `kill` (an abandoned branch records a **death snapshot**: post-hoc testable, reconstructable from git/TODO)

Multi-session concurrency: lock-free, git merges; a json conflict itself is the escalation-to-human signal (db track: after merging, `state-db.py re-import` flows back). The human's write channel is dual: initiate in conversation (the main path; the AI executes update and leaves a trail) or hand-edit state.json (transparent fallback; tools tolerate it and re-sort keys; the db track flows back via re-import).

## Projection protocol (one-way: state machine → carriers)

First phase, two carriers: the `TODO.md` header + the `CLAUDE.md` status section. Inside the fence, fixed content: the pointer line (full state in state.json / human-readable in state.md) + the self-declaration line (generation timestamp · state.json governs) + the current-status line (meta.status_line) + the next-step line (meta.next). Projection updates trigger **on the same event** as state-machine updates; db-track note: fence (and state.md) refresh is carried by `state-db.py`'s post-write projection (triple set = atomic state.json replace + state.md regeneration + both fences; timestamp = generated_at, single source). Entry-document adaptation: projection landing follows the host AI's default entry document (ZCode routes via AGENTS.md to CLAUDE.md / Claude Code = CLAUDE.md; cross-tool differences belong to the adaptation feature).

## Assertions and drift repair

`python3 scripts/state-check.py`: ① derived-zone consistency (blocking) ② family-count single source, read-side (reminder) ③ session-change registration rate (reminder) ④ feature_list ↔ tree mapping (blocking) ⑤ db ↔ state.json consistency (blocking, db track): semantic comparison detects divergence (hand edits not flowed back / db not projected / crash window); db missing = a reminder guiding init (escalates to blocking once `.gitignore` declares state.db); db corrupted = blocking, guiding init rebuild; exit `0/1/2` = all pass / reminders only / blocking findings. Drift bifurcation: **file-to-file drift** (fenced zone vs master) → the state machine is authoritative, auto-repair the carrier leaving a trail; **file-to-reality drift** (master vs project reality) → ADR-0016's "suspected-invalid → suspend adoption → human adjudication", suspending the relevant assertions pending the human.

## Three initialization modes and capability probing

- Greenfield: built alongside L0 during design-Q; governed brownfield: doctor-harness legacy restructuring + backfill (missing items `<!-- 待补 -->`, never ghost-written); ungoverned brownfield: minimum = one status inventory.
- Probing, three capability bits: **hooks** (event set + runner effectiveness) / **subagent** (dispatchable) / **skill** (mechanism); host profiles cached in host; probe once at initialization, manually re-probe on environment change. Degradation matrix: no hooks → the three DoD questions; no subagent → the main agent self-scans; none at all → pure DoD. **Note: "event exists" ≠ "runner works" — ZCode desktop has seven events in the docs but the runner was measured not to fire (2026-10-28 field evidence in this repo's design suite, p0-hooks-evidence.md); the hook track is degraded to mainline carrying, with the fixture left in place for plug-in re-verification.**

</what-to-do>
