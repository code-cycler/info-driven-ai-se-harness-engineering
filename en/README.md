---
lang: en
en-source: README.md
zh-hash: 7e9ac91cb076
---
[中文](../README.md) · **English**

> **Translation notice** — This is a translation of the Chinese repository. The Chinese text is canonical; in case of conflict, the Chinese version governs. 译本说明:本文件为译本,中文原文为权威,冲突以中文为准([ADR-0025](../harness/adr/0025-english-mirror-drift-governance-integration.md))。

# info-driven-ai-se-harness-engineering

> **Information as the Core × Engineering Mastery (AI + Software Engineering)** — a personal, AI-native development methodology plus ready-to-run skill executables.

> ⚠️ **experimental · maintained by one person · no guarantee of response**. This is one developer's experience written up and shared, not an official framework. Both the methodology and the skills are still evolving. Issues are welcome, but responses are not guaranteed.

![License](https://img.shields.io/badge/license-CC--BY%204.0%20(docs)%20+%20MIT%20(skills%2Fscripts)-lightgrey) ![Claude Code](https://img.shields.io/badge/runs%20on-Claude%20Code-purple) ![Status](https://img.shields.io/badge/status-experimental-orange)

## Table of contents

- [What this is](#what-this-is)
- [Why this one (differentiation)](#why-this-one-differentiation)
- [Quick start: the skill workflow](#quick-start-the-skill-workflow)
- [The 11 core skills](#the-11-core-skills)
- [Tool boundaries (read this first)](#tool-boundaries-read-this-first)
- [Repository structure (three-zone model)](#repository-structure-three-zone-model)
- [License](#license)
- [Changelog](#changelog)
- [What you now have](#what-you-now-have)
- [Notes](#notes)
- [English mirror tree](#english-mirror-tree)
- [Epilogue: a question never asked aloud (2026-10-18)](#epilogue-a-question-never-asked-aloud-2026-10-18)

## What this is

An AI-native development methodology for **individual developers**, plus a **family of Claude Code skills** that turns it into an executable process.

> **In one sentence**: the root of AI rework is the information gap; manage the information — align, persist, never lose — and rework disappears while discipline gets cheap.

> **Empowerment promise**: after reading this page and running your first loop via the "minimal adoption slice", you will have — a complete workflow that counters "self-directed AI rework", plus the 11 ready-to-run skills that drive it.

Two pillars (multiplied together — either one at zero makes the product zero):

1. **Information as the Core** — working with AI is, in essence, information flow. The bottlenecks are the quality and quantity of effective context, and the fight against AI's hallucinated self-directed decisions in an information vacuum. The whole workflow is designed around information management: precise feeding, timely sedimentation, zero loss.
2. **Engineering Mastery = AI × Software Engineering** — AI is the accelerator; software engineering discipline (design-first, TDD, code review, ADRs, retrospectives) is the skeleton. AI makes discipline cheaper; discipline makes AI more reliable.

## Why this one (differentiation)

Most comparable work is either "articles only" or "framework only":

- **Articles only**: the reasoning is well explained, but there is no runnable executable — you know the *why*, not how to run it.
- **Framework only**: it runs, but it doesn't tell you why it is designed this way — it works, but you don't know where its boundaries are.
- **External reference**: Anthropic's recent "[AI-Native SDLC Playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)" is structurally aligned with this methodology on "humans write intent, AI runs the middle, machine-verifiable outputs, traceability throughout" (industry-level convergent evolution) — but it targets teams, uses serial interview-style interaction, and defaults to broad delegation. This methodology targets individuals, uses batch questionnaires, and defaults to narrow, auditable delegation.
- **Landscape comparison** (2026-11-01): a systematic external comparison (GitHub Spec Kit / BMAD-METHOD / SuperClaude / Anthropic Playbook / AWS Kiro / Memory Bank family) confirms the industry has converged on "spec-first + Markdown artifacts + humans at the gates + versioned traceability"; batch-questionnaire interaction, the grill adversarial stress-test stage, and minimal + auditable delegation are unique to this project (full report: [harness/design/landscape-audit_v1.md](../harness/design/landscape-audit_v1.md), Chinese).

This repository is **methodology + ready-to-run skill executables** in one — the articles explain why, the skills let you actually run it. (This positioning awaits market validation; see [OD-6](../harness/OPEN-DECISIONS.md).)

## Quick start: the skill workflow

Install: copy (or symlink) `skills/<skill-name>/` into `~/.claude/skills/` (user-level, available in all projects) or a project's `.claude/skills/`, then trigger in Claude Code via `/skill-name` or natural language:

```mermaid
flowchart TD
    A["💡 An idea"] --> B["🏗️ /design-questionnaire<br/>D0 reframing + multi-wave questionnaire → design<br/>→ LN layered design (L0-vision first, layers on demand) / ADRs"]
    B --> C["🔍 /grill-questionnaire<br/>Wave-1 falsification + 9-dimension stress test"]
    C --> D["🐶 dogfood self-verification<br/>(not a skill · built-in mechanism, tool/process products, embedded at each stage's close)"]
    D --> E["⚡ /long-running-agent<br/>cross-session implementation → feature_list all green"]
    E --> F["📊 /retro-questionnaire<br/>retrospective sedimentation + Action Items"]
    F -.->|new ideas / lessons| A

    G["🎯 /grill-with-docs<br/>single-point deep dive during implementation (Q&A, incl. general mode)"] -.->|insert at any stage| E
    H["⚙️ /delegate<br/>delegating pure-execution decisions (cross-cutting)"] -.-> B
    H -.-> C
    H -.-> E
    I["📋 /action-questionnaire<br/>detail confirmation before actions<br/>(lightweight prelude + standalone small-action entry)"] -.->|before implementation| E
    J["🩺 /doctor-harness<br/>harness evolution governance (layering/migration/validation/traceability)"] -.->|governance of design products| B
    K["🗺️ /proj-overview<br/>human mastery view split<br/>(.md quick-starter + .html dictionary)"] -.->|lost-and-recover / re-orient| A
    L["⚙️ /project-state<br/>project state machine (entities + tree + projection + assertions)<br/>(state infrastructure, cross-cutting)"] -.->|state update / drift repair| E
    M["🚀 /host-bootstrap<br/>environment bootstrap (install / health-check / guide)<br/>(cross-cutting tool type, outward)"] -.->|new environment adopts the family| N["🌐 target host environment"]
```

**Main path = five-stage loop**: design-Q → grill-Q → dogfood → long-running → retro-Q; grill-with-docs / delegate / action-Q / doctor-harness / proj-overview / project-state / host-bootstrap are cross-cutting and can be inserted at any stage (host-bootstrap faces new environments, outward).

Handoff protocol: design-Q proactively proposes a grill-Q stress test at its close; grill-Q proposes entering long-running for implementation at its close; grill-with-docs (including general mode) and delegate can be inserted at any stage; action-Q is a lightweight prelude — before a design produced by design-Q enters implementation, and before action items from grill-Q / retro-Q land, you can first align on action details. Products and trigger timing of each stage: methodology file [§3](../docs/methodology/methodology_v5.md), practice file [§8.3](../docs/methodology/practical_v1.md).

**Updating**: symlink install → `git pull` follows automatically; copy install → re-copy and overwrite (diff first if you have local customizations). To see whether `skills/` changed and when to re-copy, check [CHANGELOG.md](../CHANGELOG.md).

### Minimal adoption slice

> What you get after running your first loop: the full path from idea to delivery (design → stress test → implementation → retrospective) genuinely walked through once, with every decision leaving a trace.

To run your first loop on a new project from zero, you only need 3 things — ① this README (two pillars and the main path) ② [practical_v1.md §8.3](../docs/methodology/practical_v1.md) (skill timing table) ③ `skills/` (copy into `~/.claude/skills/` and go; or say "host-bootstrap environment bootstrap" to the AI and let it guide installation and health-checks). The methodology / philosophy / practice trio is for deeper reading on demand, not a prerequisite for adoption; this repository's governance system (ADRs / ODs / archived questionnaires / CONTEXT) is the production workshop of the methodology — adopters do not need to replicate it.

### Four natural intents at a glance (minimal human entry)

Pick the entry by what you want to do right now — no need to memorize all 11 names:

| What you want | Trigger first | Core output |
|---|---|---|
| **Think clearly** | `design-questionnaire` / `action-questionnaire` / `grill-with-docs` | D0 problem reframing check, LN layered designs, glossary & decision records |
| **Poke holes** | `grill-questionnaire` | Wave-1 strongest counter-case falsification + D1–D9 gap report (never edits artifacts) |
| **Get it built** | `long-running-agent` / `delegate` | `harness/{feature_list.json,progress.txt}` + `delegation-log.md` |
| **See the whole board** | `proj-overview` / `project-state` / `doctor-harness` / `host-bootstrap` / `retro-questionnaire` | Dual MD/HTML overviews, `state.json` assertions, health-checks & retro improvements |

## The 11 core skills

The 11 skills form a five-stage loop plus cross-cutting members (see the diagram above). Each card: positioning / triggers / products / core dimensions or mechanisms.

### /action-questionnaire — detail confirmation before informal actions (confirmation list, lightweight prelude)

- **Triggers**: "align on this", "confirm the details", "preflight"; before multi-file write operations / actions involving external dependencies
- **Products**: confirmation results archived to `harness/questionnaires/archive/`; meets three conditions → promoted to ADR; one-way doors / major risks → OPEN-DECISIONS; term conflicts → CONTEXT
- **Core dimensions**: implicit six-element skeleton (goal / input / output / constraints / boundaries / dependencies) + real-environment verification

### /design-questionnaire — one idea → layered design (generative design)

- **Triggers**: "help me design this", "initialize the project design", "new feature design"
- **Products**: LN layered design files (L0-vision goal layer always present, L1+ added on demand; legacy VISION/HLD/LLD accepted as aliases) + ADRs + OPEN-DECISIONS + CONTEXT
- **Core dimensions**: layered skeletons (L0-vision always + L1+/L2 on demand) + real-environment verification + unverified-assumption ledger

### /grill-questionnaire — stress-test existing artifacts, Wave-1 falsification + 9 adversarial dimensions

- **Triggers**: "stress-test", "review this", "find the holes"; stress-testing plans / ADRs / design drafts
- **Products**: findings → processing report (artifact revisions require human authorization — never edits artifacts directly); decisions / risks / terms worth sedimenting → ADR / OPEN-DECISIONS / CONTEXT
- **Core dimensions**: Wave-1 strongest counter-case falsification upfront + fixed 9 dimensions — D1 unstated assumptions / D2 one-way doors / D3 alternatives / D4 failure modes / D5 blind spots / D6 verifiability / D7 contradictions with reality / D8 terminology consistency / D9 second-order & long-term evolution effects

### /grill-with-docs — deep-dive on single ambiguities during implementation (one question at a time)

- **Triggers**: single-point deep dives during implementation: "is this technical choice sound?"; codebase-bound design review, plan review (point-by-point, immediate)
- **Products**: codebase-bound mode → CONTEXT / ADR / OPEN-DECISIONS updates; general mode (carries the retired grill's scenarios) → pure dialogue, zero persistence
- **Core dimensions**: no fixed skeleton (pure follow-up questioning); codebase-bound mode adds domain-vocabulary challenge / code cross-verification; general mode leaves no trace

### /retro-questionnaire — retrospective sedimentation for stages / projects

- **Triggers**: "retro this stage", "do a retrospective"; proactively proposed after a stage's DoD verification passes
- **Products**: `docs/retro/<topic>_vN.md` retrospective docs + TODO.md action items
- **Core dimensions**: methodology's four sections (what went well / what went wrong and hypothesized causes / architectural drift / what was learned) + Action Items

### /long-running-agent — constraint system for long, multi-session projects

- **Triggers**: multi-session / long-horizon projects, work spanning context windows; design-Q hands off into implementation
- **Products**: `harness/feature_list.json` (feature tracking; legacy `.claude/feature_list.json` compat) + `harness/progress.txt` (cross-session progress; legacy `.claude/claude-progress.txt` compat)
- **Core mechanism**: feature_list tracking (`passes:true` only after end-to-end tests pass) + progress file against session amnesia + clean git state

### /delegate — governance for delegating pure-execution decisions (pilot)

- **Triggers**: "delegate", "hand over decisions"; when pure-execution decisions are frequent
- **Products**: project-root `delegation.md` (whitelist / forbidden zones / switch) + `delegation-log.md` (append-only log)
- **Core mechanism**: whitelist + forbidden-zone list + per-item revocation conditions + per-case logging; judgment-type decisions are never delegated

### /doctor-harness — harness evolution governance (layering / migration / validation / traceability)

- **Triggers**: "where does this file go"; harness layout / migration / validation; legacy LN migration
- **Products**: harness/ zone organization + [HARNESS-RULES.md](../skills/doctor-harness/HARNESS-RULES.md) (rules authority) + [harness-check.py](../skills/doctor-harness/scripts/harness-check.py) validation (repo-root [scripts/harness-check.py](../scripts/harness-check.py) is a thin `stderr` compatibility forwarder)
- **Core mechanism**: layering rules as the authority + migration tools / flows + layout compliance validation + evolution traceability

### /proj-overview — human-readable dual project-mastery views (cross-cutting tool type, read-only derived)

- **Triggers**: "project map", "project panorama", "I'm lost", "re-orient", "regenerate project view"
- **Products**: `PROJECT-OVERVIEW.md` (5-minute minimalist quick-starter with acronym-free 3-tier map & 4-intent cards) and `PROJECT-OVERVIEW.html` (exhaustive offline project dictionary with cross-tab `.search-hit` badge navigation) at project root; expands by real complexity (no artificial node/chain/line caps); overwrite regeneration
- **Core mechanism**: dual-context split + dual-modality architecture — `.md` rebuilds mental models quickly, `.html` answers full ADR/OD/skill lookups, static next-steps defer to `TODO.md`, and a 5-field plaintext header fingerprint triggers non-blocking advisories on structural/decision shifts; source files govern

### /project-state — project state machine (cross-cutting infrastructure type, unified state model)

- **Triggers**: "state machine update", "state backfill", "state drift", "register files", "state query", "batch registration"
- **Products**: `harness/state/` (state.json machine-readable master + state.md human-readable derivation + role-rules.json inference rules); one-way projection into the TODO header and AGENTS status section (psm fences, no hand edits); assertions via [skills/project-state/scripts/state-check.py](../skills/project-state/scripts/state-check.py) (repo-root `scripts/state-check.py` is a thin `stderr` compatibility forwarder)
- **Core mechanism**: file-level entity state (role/lifecycle + git-derived freshness) + the evolution state tree (unique mainline pointer) + host capability probing; CRUD in two primitive groups embedded in design-Q / long-running / retro-Q / doctor-harness main flows; does exactly four things — state model + CRUD + assertions + probing (ADR-0028)

### /host-bootstrap — environment bootstrap guidance (cross-cutting tool type, outward)

- **Triggers**: "environment bootstrap", "install onto a host", "new-environment onboarding", "host adaptation", "reinstall health-check", "port the methodology"
- **Products**: three artifacts in the target project root `harness/bootstrap/` (probing report / installation list / usage guide) + entry-doc injection inside `hb` fences (carrying the compact cross-project 4-intent self-correction prompt)
- **Core mechanism**: seed-matrix driven (HOST-MATRIX.json; unknown-host probe-and-ask protocol) + dual mode (greenfield full chain / brownfield health-check) + first-install vs upgrade split; outward-facing — doctor-harness governs inward, project-state is the probing authority (ADR-0030)

### Skill question / confirmation dimensions at a glance

Dimensions = the angles at which each skill questions or confirms with you; names and authoritative definitions live in CONTEXT.

> **Authority = [CONTEXT "提问维度速查"](../harness/CONTEXT.md); this table is an overview — on drift, CONTEXT governs.**


| skill | core dimensions | skeleton source |
| --- | --- | --- |
| design-questionnaire | D0 problem reframing check + layered skeletons (L0 includes complexity offset) + real-environment verification + unverified-assumption ledger + evidence-backed red-team shadow | [STAGE-SKELETONS.md](../skills/design-questionnaire/STAGE-SKELETONS.md) |
| grill-questionnaire | Wave-1 falsification upfront + fixed 9 stress dimensions D1–D9 (incl. second-order & long-term evolution effects) | [GRILL-SKELETON.md](../skills/grill-questionnaire/GRILL-SKELETON.md) |
| action-questionnaire | lightweight D0 symptom/means check + implicit six-element skeleton (goal / input / output / constraints / boundaries / dependencies) + real-environment verification | each SKILL.md, "提取与核实" section |
| retro-questionnaire | methodology's four sections + harness health-check + Action Items + evidence-backed red-team shadow | [RETRO-SKELETONS.md](../skills/retro-questionnaire/RETRO-SKELETONS.md) |
| grill-with-docs | first-question D0 problem reframing check + no fixed skeleton (pure follow-up, single-point deep dive); codebase-bound mode adds domain-vocabulary challenge / code cross-verification; general mode leaves no trace | [SKILL.md](../skills/grill-with-docs/SKILL.md) |
| long-running / delegate / doctor-harness / proj-overview / project-state / host-bootstrap | non-questioning (constraint system / delegation governance / harness governance / human-readable view generation / state machine / environment bootstrap) | each SKILL.md |

## Tool boundaries (read this first)

- The **methodology's ideas** (two pillars / five-stage loop / the Grill decision method) are tool-agnostic and **portable** to any AI programming workflow.
- The **skills' cross-host architecture ([ADR-0033](../harness/adr/0033-cross-host-meta-methodology-architecture.md), decoupled in Batches 1–2)**: all 11 distributable `SKILL.md` files strip tool-specific names (`AskUserQuestion`, `SendMessage`, `/compact`, hardcoded `CLAUDE.md`) in favor of host-agnostic capability intents and plain-text fallbacks; per-host primitive mappings live in `host-bootstrap`'s seed matrix ([HOST-MATRIX.json](../skills/host-bootstrap/HOST-MATRIX.json)) and are injected into global `hb` fences, while state/validation scripts are self-contained inside `skills/*/scripts/`.
- **Empirical cross-host boundary**: verified across Claude Code / ZCode / Codex / Antigravity for `realpath`-grouped bootstrap installation, global/project `hb`-fence injection, byte-identical `skills-sync-check` parity, and 5 `/tmp` out-of-repo isolated script tests; full closed-loop execution on a real multi-module business codebase across multiple hosts (the closing condition for [OD-2](../harness/OPEN-DECISIONS.md)) runs in Batches 3–4, and external adaptation feedback is welcome.

## Repository structure (three-zone model)

```
docs/methodology/    methodology articles (CC-BY 4.0) — methodology_v5 + philosophy_v7 are current
harness/CONTEXT.md   glossary / harness/adr/ architecture decision records / harness/OPEN-DECISIONS.md open decisions
harness/design/      AI-process products: design doc suites (per feature/topic subdirectories: repo/ doctor-harness/ skill-spec-revamp/ etc.)
harness/questionnaires/ used-questionnaire archive (archive/ per feature/topic subdirectories + README index)
skills/              the 11 core methodology skills (MIT)
scripts/             desensitization check / harness validation and other tools
CHANGELOG.md         repository-level external change log (moved out of the README "release notes" section, 2026-08-20)
```

Zoning rule: **content = project files (docs/); decision records and process products (glossary / ADRs / open decisions / design docs / questionnaires) = harness files; executables and tools (skills/ scripts/) = root-level products**. Entry files (AGENTS.md single governance anchor / CLAUDE.md thin pointer / README) stay at the repository root by tool convention and serve as routing and entry carriers.

> **Directory migration notice (2026-12-08)**: effective 2026-12-08, `docs/CONTEXT.md` and `docs/OPEN-DECISIONS.md` moved into `harness/` (with English mirrors moving from `en/docs/` into `en/harness/`), aligning with `HARNESS-RULES` §6 and closing [OD-25](../harness/OPEN-DECISIONS.md); dual-entry normative prose merged into [AGENTS.md](../AGENTS.md), leaving [CLAUDE.md](../CLAUDE.md) as an `@AGENTS.md` thin pointer. Historical used questionnaires under `harness/questionnaires/archive/` remain read-only without rewriting historical paths.

## License

- `docs/` (methodology text): **CC-BY 4.0** (attribution; see [docs/LICENSE](../docs/LICENSE)). English files under `en/docs/` are translations of the Chinese originals under the same CC-BY 4.0 terms, with attribution to this repository and a note of translation changes.
- `skills/` and `scripts/` (configuration / code): **MIT** (see [LICENSE](../LICENSE)). Translated files under `en/skills/` carry the same MIT terms.

## Changelog

Repository-level external changes: see [CHANGELOG.md](../CHANGELOG.md) (Chinese).

## What you now have

> A portable AI-native development methodology (two pillars) + 11 install-and-go skills + a minimal adoption path starting from 3 files. Next step: go back to "Quick start" and run one loop on a real, small requirement.

## Notes

- This repository is the **single source of truth** for this methodology and its skills. The author has earlier development copies (not desensitized); this repository governs ([ADR-0001](../harness/adr/0001-source-of-truth.md)).
- The full methodology is split into three parts ([ADR-0007](../harness/adr/0007-methodology-three-way-split.md)): [methodology_v5.md](../docs/methodology/methodology_v5.md) (methodology · how, self-contained) / [philosophy_v7.md](../docs/methodology/philosophy_v7.md) (philosophy · why, v7 continuous sections and dual-file governance) / [practical_v1.md](../docs/methodology/practical_v1.md) (practice · how to use, non-canonical lightweight revisions); methodology_v5 + philosophy_v7 are current; [methodology_v4](../docs/methodology/archive/methodology_v4.md) / [methodology_v3](../docs/methodology/archive/methodology_v3.md) / [v2](../docs/methodology/archive/methodology_v2.md) / [philosophy_v4](../docs/methodology/archive/philosophy_v4.md) / [philosophy_v5](../docs/methodology/archive/philosophy_v5.md) / [philosophy_v6](../docs/methodology/archive/philosophy_v6.md) are retained as historical versions.

## English mirror tree

English translations live under `en/`, mirroring the Chinese paths one-to-one (`en/<path>` ↔ `<path>`). The Chinese originals are canonical; each mirror file records the source fingerprint (`zh-hash`) checked by [scripts/i18n-check.py](../scripts/i18n-check.py). Current coverage (expanding per phase, [ADR-0025](../harness/adr/0025-english-mirror-drift-governance-integration.md)):

- ✅ `en/README.md` — this file
- ✅ `en/harness/CONTEXT.md`, `en/docs/methodology/` (methodology_v5 / philosophy_v7 / practical_v1) — external reading surfaces kept synced (internal `OPEN-DECISIONS.md` and engine spec mirrors retired to `waste/en/` per [ADR-0036](../harness/adr/0036-governance-slimming-gate-and-engine-fences.md))
- ✅ `en/skills/*/SKILL.md` (8 translated skill guides; `grill-with-docs` carries English body verbatim + residual Chinese translated)
- ✅ `en/CHANGELOG.md` — external release log mirror

## Epilogue: a question never asked aloud (2026-10-18)

On 2026-10-18, the author asked the collaborating AI one question:

> Among all the problems we have discussed over and over, is there a deeper one I keep circling around but have never actually asked aloud?

After reading this repository's own records (the philosophy challenge report / every open decision / the archived questionnaires), the AI surfaced the question —

**"Can I actually trust you?"** Not at the everyday scale of "is this output correct", but the epistemological one: every device for verifying the AI — questionnaires, stress tests, audit scripts, even the very report that challenged this philosophy — was written by the AI; the controller's process model is written by the controlled object (challenge #2 of the [philosophy v7 challenge report](../philosophy-v7-challenge-report_2026-09-08.md), unanswered since 2026-09-08).

Three pieces of supporting evidence, all from this repository's own records:

1. Nearly all eleven skills are trust devices — questionnaires extract candor, grill attacks plans, delegate leashes autonomy, doctor audits the harness, long-running fights amnesia, proj-overview translates for humans, host-bootstrap moves the family into new homes; months of output, almost nothing but trust infrastructure.
2. Of the three most fatal challenges in the challenge report, the two with device-shaped answers (#1 operationalization, #3 governance bloat) were picked up — answered with a rework taxonomy and a derived overview view respectively; the only one without a device-shaped answer, #2 (the self-referential human-review loop), has an empty feedback row to this day.
3. This trust has exactly one final exam — use this harness to actually deliver something at the object level. The exam was taken once ([OD-13](../harness/OPEN-DECISIONS.md), DOGFOOD, verdict: "AI self-assessed playable ≠ actually playable by humans") and never taken again.

It could not be asked because it has **no device-shaped answer**: each time it was approached, the hand reached for familiar tools — another round of stress testing, one more check script — building to dodge a question that building cannot answer. And the final loop: even "what should I ask" was outsourced to the very object under suspicion; this question itself is the live scene of the reversed information gap it describes (challenge #5). Whether the answer is right is for the author to judge outside the channel — human judgment first.
