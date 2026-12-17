---
name: host-bootstrap
description: Environment bootstrap guidance (11th skill, cross-cutting tool type). Performs capability probing, skills distribution, hb-fence entry-doc injection, and usage guide for target host environments via greenfield/brownfield modes and HOST-MATRIX.json. Triggers: "environment bootstrap", "install onto a host", "host adaptation".
lang: en
en-source: skills/host-bootstrap/SKILL.md
zh-hash: 5d4aa63c3187
---

[中文](../../../skills/host-bootstrap/SKILL.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

<what-to-do>

Install this repository's methodology skill family onto a target host environment and hand new adopters a working starting point. Clear three-neighbor boundary — outward landing (this skill) / inward governance (`doctor-harness`) / probing authority (`project-state`).

## Iron rules

1. **AI never decides for the human** — one-way-door actions (writing global entry docs / overwrite upgrades / adding an unknown host to the matrix) require confirm + diff preview released by the human.
2. **Never touch outside fences** — existing entry-doc content is only appended/merged; project content lives inside `<!-- hb:begin/end -->` fences (distinct from `psm` state-machine fences).
3. **Sediment immediately** — update the installation list on every step; never leave probes, gaps, or decisions only in chat context.
4. **No original information is lost** — overwrite upgrades record diff summaries; semantic drift triggers the rescue protocol; skipped items leave a "not done" record.
5. **Data, not logic** — host differences live strictly in `HOST-MATRIX.json` (zero product names in prose); capability truth belongs to the `project-state` host profile (**never write `state.json` directly here**).

## Five-file layout

| File | Scope | Responsibility |
|---|---|---|
| `SKILL.md` | Synced all hosts | Main flow & decision rules |
| `HOST-MATRIX.json` | Synced all hosts | Seed matrix data (`entry_doc` split + static `primitives`) |
| `ENTRY-TEMPLATES.md` | Synced all hosts | Global/project `hb` fence templates + 4 abstract phrases + initial-state branches |
| `HOOKS-GUIDE.md` | Synced all hosts | Two-layer deterministic gates, `.local` coexistence & optional Agent Hooks (load on demand) |
| `hook-templates/` | Synced all hosts | Cross-tool `git/{pre-commit,pre-push}` baseline templates & native `agents/` templates |
| `scripts/install-git-hooks.py` | Synced all hosts | Non-destructive git-hooks installer (`core.hooksPath` guard & `--chain-existing`) |
| `DESIGN.md` | Repo only | Design decision records |
| `CHANGELOG.md` | Repo only | Governance history |

## Dual mode & triage

**Brownfield if any of the 3 sources hits**: ① project/user skills dir contains family skills; ② entry doc contains `hb` fence; ③ `project-state` host profile exists. None → greenfield (7-step full chain); brownfield enters at any step (usually Steps 4–5).

## Seven-step main flow

1. **Mode triage** — probe the 3 sources and record in the probing report.
2. **Capability probing** — query `project-state` for `hooks`/`subagent`/`skill`; if host absent from matrix, run the Unknown-Host Protocol; select fallback tier (no hooks → DoD 3-question check; no subagent → main agent scans alone; absent state machine → report in probing report only).
3. **Granularity selection** — **Minimal slice** (5 skills: `design-questionnaire` / `grill-questionnaire` / `long-running-agent` / `retro-questionnaire` / `action-questionnaire`, **recommended for new adopters**), **Core tier** (+ `doctor-harness` / `project-state` / `proj-overview`), or **Full tier** (all 11 skills), or custom combination.
4. **Distribute skills** — per matrix `skills_paths` (symlink preferred, copy fallback logged; `project: null` skipped & recorded); **first-install vs upgrade**: clean diff against repo `main` updates safely with diff summary; hand-edited semantic drift triggers rescue prompt instead of silent overwrite.
5. **Entry documents** — resolve `entry_doc` (`global_path`/`project_name`/`level`): for globals, resolve `realpath` first to group shared hosts (injecting the cross-project 4-intent self-correction prompt inside `hb` fences without breaking shared symlinks; preview diff + confirm before write); for projects, inject per initial-state branch and emit `- 治理档位: 轻量 | 标准 | 严格` (**preserve existing user tier on upgrade**; target real anchor if `@` thin pointer exists).
   - **Default heuristic when undeclared (downgrade-only)**: `harness/state/state.json` or root `delegation.md` → `strict`; else `harness/design/` or `feature_list.json` → `standard`; else → `lightweight`.
   - **Optional two-layer deterministic gates (`git hooks` baseline + native enhancements)**: when human confirms enabling pre-commit/pre-push checks, read [HOOKS-GUIDE.md](../../../skills/host-bootstrap/HOOKS-GUIDE.md) and preview first with `python3 <this-skill-dir>/scripts/install-git-hooks.py --repo-root <project-root> --dry-run` (never overwrite existing hooks silently or reset `core.hooksPath`).
6. **Land 3 artifacts** — write probing report / installation list / usage guide to `<project-root>/harness/bootstrap/`.
7. **Usage guide** — tailor per adopter vs migrator in the target user's language; for brownfield repos with source code but no `harness/design/` or `CONTEXT.md`, point next-step guidance directly to `design-questionnaire` to extract minimum glossary and entry run commands.

## Decision rules

- **Unknown-host protocol**: absent from matrix → scan dirs/entry files + ask human (`entry_doc` / `skills` dir) → human confirms → write `HOST-MATRIX.json` starting `unverified`, promote to `verified` after live probe, and log in installation list.
- **Failure tri-split**: missing host → protocol (never guess); symlink fail → copy fallback + note; confirm rejected → mark skipped & continue.
- **Upgrade reminder (copy-installed hosts)**: report outdated head vs source repo (`git pull` + re-copy or switch to symlink).
- **i18n**: generated `bootstrap/` docs follow the target environment's user language and never enter repo `TRANSLATABLE`.

</what-to-do>
