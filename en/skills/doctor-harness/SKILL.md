---
name: doctor-harness
description: Harness evolution-governance skill managing project-root harness/ (design/questionnaires/adr) layering authority, directory migration, compliance validation, and evolution logs. Harness files strictly live under harness/. Triggers: "where does this go", harness validation, LN migration.
lang: en
en-source: skills/doctor-harness/SKILL.md
zh-hash: c40f23b38f39
---

[中文](../../../skills/doctor-harness/SKILL.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

> Governance history: see this skill directory's `CHANGELOG.md` in the project repository (project side only); intentional forks: see `FORK-NOTES.md` in this directory (absent = no rule-body fork).

<what-to-do>

Handle **evolution governance** of the harness zone (`<project-root>/harness/`): authoritative organization rules + migration + validation + traceability. Harness files belong strictly under `harness/`, layered by feature/topic subfolders, **never polluting the project root**.

## Iron rules (inviolable)

1. **AI never decides for the human** — humans decide rule changes and whether migrations run; the agent proposes plans and reports checks.
2. **Organize only, never modify unilaterally** — surface findings and suggestions without rearranging unauthorized directories; migrations run as explicit DoD tasks initiated by humans.
3. **No original information is lost** — moves preserve history (`git mv`, no deletions, unchanged filenames, no rearranging existing archive layouts).
4. **Single rules authority** — `HARNESS-RULES.md` is the sole authority; skills cite it rather than inlining copies.
5. **Never overturn ADR-0011** — layering governs internal `harness/` organization; the hardcoded `harness/` root remains fixed.

## Main flow

### 0. Trigger & scoping

- **Manual trigger**: "layer harness", "validate harness", "where should this file go", or when `design/` / naming / archive structure drifts.
- **Identify task type** (single or combined): ① organization rules (`HARNESS-RULES.md`), ② directory migration, ③ layout validation, ④ evolution trace, ⑤ LN layer migration (`VISION/HLD/LLD` → `L<N>-*.md`, §7–8), ⑥ legacy project normalization (8-step flow §8), ⑦ governance-history layout (`CHANGELOG/FORK-NOTES/DOGFOOD-LOG/STATUS-LOG`, §9 / ADR-0024).

### 1. Authoritative rules

- Read [HARNESS-RULES.md](../../../skills/doctor-harness/HARNESS-RULES.md) covering: layering criteria for `design/<feature>/`, sub-module ownership criteria, questionnaire filename regexes + exemptions, archive subfolder rules, LN design naming + head guide blocks, legacy normalization flow, and §9 governance-history separation (`CHANGELOG` repo-only / `FORK-NOTES` synced / `DOGFOOD-LOG` global-only / `STATUS-LOG`).
- Gaps require a human-approved update to `HARNESS-RULES.md` + `CHANGELOG.md`.

### 2. Migration flow (reorganization + link regression check)

Execute the 7 steps in [MIGRATION-FLOW.md](../../../skills/doctor-harness/MIGRATION-FLOW.md):
1. Plan target layout → 2. Move via `git mv` → 3. Recompute relative links → 4. Verify 0 broken links → 5. Run `harness-check.py` (0 violations) → 6. Sync `SKILL.md` references → 7. Record in `CHANGELOG.md`.

### 3. Layout compliance validation

- **Script**: `python3 <this-skill-dir>/scripts/harness-check.py [--repo-root <project-root>] [--strict] [--json]` (locate via global `hb` fence `installed skills → <user-skills-dir>`) — runs 4 checks (questionnaire naming regex, contiguous ADR numbering, archive placement, LN `check_ln_design`), unconditionally printing a `design/` layering report for human review.
- **Triggers**: mandatory as migration DoD; optional manually/pre-release; in lightweight tier projects without `harness/`, do not force creation. Present findings for human decision.

### 4. Evolution trace & state linkage

- Append every migration/rule change to repo-side `skills/doctor-harness/CHANGELOG.md` (date + change + reason).
- When `project-state` is active (skip in lightweight tier): batch `register`/`update` changed history/archive files and track path renames.

## Family division of labor

| skill | Scenario | Relation to `doctor-harness` |
|---|---|---|
| `design-Q` / `grill-Q` / `retro-Q` / `action-Q` | Questionnaires / stress-testing / retro / confirmation | Land paths obey `HARNESS-RULES.md` by reference |
| `long-running-agent` | Multi-session execution | Rebuilds context from `harness/questionnaires/archive/` |
| `delegate` | Decision delegation | Cross-cutting; harness organization defaults to non-delegable |

</what-to-do>

<supporting-info>

- Authoritative rules: [HARNESS-RULES.md](../../../skills/doctor-harness/HARNESS-RULES.md)
- Migration flow: [MIGRATION-FLOW.md](../../../skills/doctor-harness/MIGRATION-FLOW.md)
- Evolution log (repo side only): `skills/doctor-harness/CHANGELOG.md`; global field trace `DOGFOOD-LOG.md` (private)
- Self-contained validator: `python3 <this-skill-dir>/scripts/harness-check.py --repo-root <project-root> [--strict]` (run directly against any repo without copying scripts)
- Skill design records (repo side only): `skills/doctor-harness/DESIGN.md` & `harness/design/doctor-harness/`
- Decisions: ADR-0011, ADR-0012, ADR-0013

</supporting-info>
