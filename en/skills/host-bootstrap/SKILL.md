---
name: host-bootstrap
description: Environment bootstrap guidance (cross-cutting tool type, 11th in the skill family). Installs this methodology's skill family onto a target host environment — a trinity of porting (host capability adaptation probing), installation (skills distribution + global/project entry-doc injection), and guidance (usage guide); the primary audience is new adopters of this methodology. Dual mode — greenfield (seven-step full chain) / brownfield (health-check, gap list, patch-up; enterable at any step); host differences are carried by the HOST-MATRIX.json seed matrix (data-not-logic; unknown hosts go through a probe-and-ask protocol); entry docs are injected inside hb fences, never reusing the psm prefix. Triggers: "environment bootstrap", "install onto a host", "new-environment onboarding", "host adaptation", "reinstall health-check", "port the methodology". Spec authority: the L1 contract (in this repository); ADR-0030.
lang: en
en-source: skills/host-bootstrap/SKILL.md
zh-hash: f58da6be506a
---

<what-to-do>

Install this repository's methodology skill family onto a target host environment, and hand new adopters a working starting point. Three-neighbor boundary — outward landing (this skill) / in-repo governance (doctor-harness) / probing authority (project-state).

## Iron rules

1. **The AI never decides for the human** — one-way-door actions (writing the global entry doc / overwrite upgrades / entering an unknown host into the matrix) always require confirm + a diff preview, released by the human.
2. **Never touch outside the fences** — existing entry-doc content is only appended to / merged, never overwritten; this project's content lives only inside `<!-- hb:begin/end -->` fence regions (kept separate from the state machine's psm fences; the two prefixes are never reused across).
3. **Sediment immediately** — the installation list is updated with every step; probing results, gaps, and decisions never linger in session context.
4. **No original information is lost** — overwrite upgrades always leave a diff summary; semantic drift goes through the rescue protocol and asks the human; skipped items get an explicit "not done" record.
5. **Data, not logic** — host differences live only in HOST-MATRIX.json (zero product names in the body); the sole authority for capability bits = the project-state host profile — probing goes through its primitives, and **this skill never writes the state-machine master directly**.

## Five files

| File | Side | Duty |
|---|---|---|
| SKILL.md | both sides identical | this file (main flow + decision rules) |
| HOST-MATRIX.json | both sides identical | seed-matrix data (schema in L1 §2.1) |
| ENTRY-TEMPLATES.md | both sides identical | entry-doc templates + hb fences + three initial-state branches |
| DESIGN.md | project side only | design decision record |
| CHANGELOG.md | project side only | governance history |

## Dual mode and triage

**Three triage sources; brownfield if any one hits**: ① the target host's skills directory contains a skill of this project; ② an hb marker region exists in the entry doc; ③ a project-state host profile exists. None hits = greenfield. Greenfield runs the seven-step full chain; brownfield enters at any step (the health-check entry is usually at steps 4–5).

## Seven-step main flow

1. **Mode triage** — probe the three sources; results go into the probing report.
2. **Capability probing** — the three capability bits (hooks/subagent/skill) are read from the host profile via project-state probing primitives; if the matrix has no entry for the host → unknown-host protocol (§ decision rules); the degradation matrix sets the tier (no hooks → carried by DoD three questions; no subagent → the main agent scans itself; none at all → pure DoD; no state machine → probe the three bits directly, results go into the probing report only, not archived).
3. **Granularity ask-the-human** — three tiers: minimal slice (five skills: design-questionnaire / grill-questionnaire / long-running-agent / retro-questionnaire / action-questionnaire, the main-path loop — **recommended for new adopters**) / core tier (add doctor-harness / project-state / proj-overview) / full family; custom combinations allowed.
4. **Skills distribution** — per the matrix's skills_paths (user is mandatory; project null → skip and note it in the installation list); symlink first, degrade to copy on failure (noted in the list); **first-install vs upgrade split**: target absent = first install, install directly; target present → diff first — a version diff with source = this repo's main → normal overwrite under the git-recoverable principle, leaving a diff summary in the installation list; a non-version semantic drift (hand-edit traces) → rescue protocol: present the diff and ask, never silently overwrite.
5. **Entry docs** — locate per the matrix's entry_doc; template + hb fence-region write; writing the global layer always requires confirm + diff preview beforehand; three initial-state branches (absent / empty → create skeleton + fence; symlink → follow realpath, skip with a record if refused).
6. **Three artifacts to disk** — probing report / installation list / usage guide → the target project root `harness/bootstrap/` (merge if harness/ exists, create otherwise).
7. **Usage guide** — one guide, tailored by audience: new adopters (triggers + minimal slice + next-step suggestions) / migrators (how to merge with existing configuration); language follows the target environment's user.

## Decision rules

- **Unknown-host protocol**: not found in the matrix → probe (scanning common directories / entry-doc names) + ask the human (entry-doc name? skills directory?) → after the human confirms, **write into the matrix on the spot** (starting unverified, upgraded to verified once probing completes); new entries are noted in the installation list.
- **Three failure paths**: host missing from the matrix → unknown-host protocol (never guess); symlink failure → degrade to copy + note in the list; confirm refused → skip that item with a "not done" record, the flow continues without aborting.
- **Upgrade-reminder duty** (copy-installed hosts): during health-checks / patch-ups, compare the source version recorded in the matrix vs this repo's HEAD → if behind, the first line of the gap list prompts "git pull then re-copy, or switch to a symlink"; symlink installs are exempt. In multi-anchor environments, after any anchor updates, the next health-check (brownfield) automatically re-verifies all anchors; continuous monitoring is not this skill's duty (not a daemon) — lag tolerance is the user's choice.
- **i18n duty**: installation artifacts such as the usage guide follow the target environment's user language and do not enter this repository's translation whitelist.

</what-to-do>
