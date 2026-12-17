---
name: long-running-agent
description: Constraint system for multi-session engineering tasks: incremental delivery, harness/feature_list.json and progress.txt persistence, end-to-end test gates (passes:true), clean Git commits, and design-Q plan-first handoff. Supports single-agent and multi-worktree (MULTI-WORKTREE.md).
lang: en
en-source: skills/long-running-agent/SKILL.md
zh-hash: a8e9c89242c5
---

[中文](../../../skills/long-running-agent/SKILL.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

> Governance history: see this skill directory's `CHANGELOG.md` in the project repository (project side only); intentional forks: see `FORK-NOTES.md` in this directory (absent = no rule-body fork).

# long-running-agent (Multi-Session Engineering Constraint System)

> Distilled from Anthropic's *"Effective harnesses for long-running-agents"*; **cross-host engineering constraints**, unbound to any single coding tool — context compression and multi-agent transport use host-agnostic abstractions.

## 1. Problems solved

Across long-horizon tasks spanning context windows, agents tend to attempt too much leaving half-finished code, declare completion prematurely, mark `passes: true` without end-to-end verification, or lose context across sessions. Countermeasures: **incremental work** (one feature per single-worktree session), **disk artifacts** (`progress.txt` + `feature_list.json`), **clean git state**, and **end-to-end verification**.

## 2. Project files & layout

```
project/
├── harness/
│   ├── feature_list.json      # Feature specs & pass state
│   └── progress.txt           # Session logs (newest on top)
├── src/
├── tests/
└── .git/
```

<!-- compat: 兼容读旧路径 .claude/feature_list.json 与 .claude/claude-progress.txt (若旧目录已存在可原地续写,新项目一律落 harness/) -->

- **No init scripts** (`init.sh`/`init.bat` banned); use the repo's existing toolchain (`README` / `Makefile` / build scripts).

## 3. Feature list & progress spec

- **`feature_list.json` fields**: `id` (unique string, e.g., `FEAT-001`; full JSON examples in [MULTI-WORKTREE.md](../../../skills/long-running-agent/MULTI-WORKTREE.md)), `category` (`functional`/`ui`/`api`/`performance`/`security`), `priority` (`high`/`medium`/`low`), `name` (compatible with legacy `description`), `steps` (E2E steps), `passes` (boolean — `true` ONLY after full tests pass), `last_tested` (ISO 8601), `created_at` (ISO 8601), `verification` (object|null with 4 keys: `command`/`exit_code`/`verified_at`/`evidence`), `notes`.
- **`progress.txt` top-prepend**: prepend newest session on top with `SESSION`, `Time` (ISO 8601), `Completed Tasks`, `Modified Files`, `Git Commits`, `Issues Encountered`, and `Next Plan`.

## 4. Unified startup & context reconstruction

Every session follows one checklist (creating `feature_list.json` & initial commit only when absent on first session):

1. **Verify workspace (`pwd`)** — edit strictly inside the target working directory.
2. **Rebuild context from disk** (never trust memory): read `harness/progress.txt` (or legacy compat path), `git log --oneline -10`, `feature_list.json`; if `design-Q` artifacts exist (`L0-vision-*` + LN files + `harness/questionnaires/archive/`), **derive features from the lowest build-semantics layer** (or L0 verifiable acceptance items for single-layer projects; `HARNESS-RULES.md` defines layout).
3. **Verify baseline environment** — run existing toolchain startup & smoke tests first.
4. **Pick highest-priority `passes: false` item** — implement code, add tests, run full E2E checks.
5. **Update state & commit** — flip `passes: true` only when green, prepend `progress.txt`, and commit per repo conventions.

### Context recovery & design handoff

- **Context compression / reset**: `invoke host context-compression mechanism or start a fresh session and rebuild from disk files`; disk artifacts are always ground truth.
- **Plan-first handoff & stop gate**: after `design-questionnaire` and `grill-questionnaire`, run **planning phase only** (derive `feature_list.json`, zero code edits; if multi-worktree was selected, run preparation mode). Once persisted, **STOP** and prompt via host's structured-questioning primitive (or numbered plain-text fallback):
  `① Continue implementation in this session` / `② Compress context then continue` / `③ Implement in a new session (★Recommended, cleanest context)` / `④ Do not proceed yet`.
- **Multi-worktree load trigger**: load [MULTI-WORKTREE.md](../../../skills/long-running-agent/MULTI-WORKTREE.md) ONLY when the user picks parallel multi-worktree execution or asks for failure-recovery playbooks.

## 5. Incremental discipline, commits & triggers

- **One feature per single-worktree session**: parallel execution requires human-approved task packages ([MULTI-WORKTREE.md](../../../skills/long-running-agent/MULTI-WORKTREE.md)).
- **Clean code & commits**: follow the project's main entry doc conventions (`AGENTS.md` / contributing guide); default `<type>(<scope>): <description>`.
- **Trigger contract**: propose after `grill-questionnaire` declines or completes; once declined, never nag again during implementation (manual invocation works anytime from disk).

## 6. End-to-end gating & prohibitions

Code → write tests → unit/integration/E2E → manual spot check → mark `passes: true` only if all pass (otherwise keep `false` + `notes`). **Objective verification & pre-commit review**: tasks with executable check commands MUST populate non-empty `verification` (`command` non-empty and genuine `exit_code == 0`, with `verified_at` and `evidence`) when flipping `passes: true`; verify `git diff` before commit to ensure existing assertions were never weakened or skipped (and never bypass via `HB_SKIP_TESTS=1`). **First-Principles root-cause troubleshooting iron rule**: when encountering test failures, regressions, or environment faults, trace down the causal chain from first principles to locate and fix the deepest mechanistic gap; masking surface symptoms, hardcoding bypasses, or weakening test assertions to fake green runs is strictly forbidden. Prohibited: weakening `steps`/test assertions, marking `passes: true` untested or without `verification`, bypassing tests via `HB_SKIP_TESTS=1`, deleting features, or mixing multiple features in one single-worktree session. Detailed failure recovery lives in [MULTI-WORKTREE.md](../../../skills/long-running-agent/MULTI-WORKTREE.md) §3.

## 7. Quick checklists & three-tier closeout governance

- **Start**: `pwd` → `progress.txt` → `feature_list.json` → design docs → `git log -10` → baseline tests → 1 feature.
- **Close**: tests pass → clean code → update `feature_list.json` → top-prepend `progress.txt` → git commit → report.

| Governance tier | Closeout obligations |
|---|---|
| **strict** | All items: ① tick `TODO.md`; ② append root `CHANGELOG.md` (adopter-visible) + `STATUS-LOG.md`; ③ update skill `CHANGELOG.md` (if changed); ④ sync `project-state` tree node + entity registration (preserving `feature_list.json`/`progress.txt` compatibility); ⑤ sync `CONTEXT.md` and delegate `proj-overview` refresh of `PROJECT-OVERVIEW.md`/`.html` |
| **standard** | Keep `feature_list.json`, `progress.txt`, `TODO.md` / root `CHANGELOG.md`; recommend updating `CONTEXT.md` and refreshing overview dual views on demand; skip `STATUS-LOG.md` & forced state-machine registration |
| **lightweight** | `feature_list.json` & `progress.txt` optional by task size; skip `STATUS-LOG.md`, skill `CHANGELOG.md`, overview refresh & state machine |

**Mandatory enforcement**: never skip startup rebuild, never multi-feature inside a single worktree, never mark `passes: true` untested, always leave clean git state and clear disk handoff artifacts.
