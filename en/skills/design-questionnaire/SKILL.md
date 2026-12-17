---
name: design-questionnaire
description: Batched questionnaire design for project init and major features. Produces multi-wave Markdown questionnaires (ticks + escape hatch + custom) and lands answers by LN layer into harness/design/, ADRs, OPEN-DECISIONS, and CONTEXT. Triggers: "init design", "new feature design", "create questionnaire".
lang: en
en-source: skills/design-questionnaire/SKILL.md
zh-hash: 0370ee266260
---

[中文](../../../skills/design-questionnaire/SKILL.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

> Governance history: see this skill directory's `CHANGELOG.md` in the project repository (project side only); intentional forks: see `FORK-NOTES.md` in this directory (absent = no rule-body fork).

<what-to-do>

Convert "one-by-one Q&A" into multi-wave Markdown questionnaires: each wave emits a structured questionnaire for offline answers (or verbatim chat replies), parses item by item to disk, and loops within each layer until nothing remains unexamined.

## Iron rules (inviolable)

1. **AI never decides for the human** — present ★recommendations and tradeoffs; choosing belongs strictly to humans.
2. **Never re-ask escape hatches** — ticking 🤔 triggers the de-risking protocol ([PROCESSING-RULES.md](../../../skills/design-questionnaire/PROCESSING-RULES.md)); never rephrase to pressure the user.
3. **Sediment immediately, never batch** — write layer docs, ADRs, `OPEN-DECISIONS.md`, and `CONTEXT.md` right after each wave.
4. **No raw information is lost** — the questionnaire file is source of truth; verbal speed-answers transcribe verbatim; move processed files to archive (never delete).
5. **Verify before questioning** — confirm quoted facts against primary source or hands-on probes; never pose questions from hearsay.
6. **Layer gates require human approval** — agent checks intra-layer convergence via coverage checklists; layer transitions and final closing require explicit human sign-off.

## Main flow

### 0. Trigger & scoping

- **Determine mode**: `init` (greenfield from zero) or `feature` (existing project, applying feature trimming in [STAGE-SKELETONS.md](../../../skills/design-questionnaire/STAGE-SKELETONS.md) with mandatory codebase discovery). If missing initial seed, ask the user for a "one-line idea + motive" rather than inventing vision prose.
- **LN layer mapping**: `L0-vision` (goal layer, always present), `L1-contract`, `L2-build`, plus optional `L3+` (`L<N>-<slug>.md`; legacy `VISION/HLD/LLD` only exempted in legacy stocks). Legacy layout migration belongs to `doctor-harness`.
- **Layer count & form**: confirm via host's structured-questioning primitive (if unavailable, list numbered plain-text options with an escape hatch and wait for reply):
  - **Layers**: L0 is mandatory; L0 5-signal self-check advises adding L1/L2 (single-layer small delivery valid; medium/large defaults to L0/L1/L2).
  - **Structure**: multi-file (per-layer W00) vs single-file multi-section (single combined W00).

### 1. Discovery & verification

- Read project main entry doc (`AGENTS.md` or host-convention entry doc), `TODO.md` (if present), and existing `harness/` governance files (`CONTEXT.md`, `adr/`, `OPEN-DECISIONS.md`, `design/`).
- For non-greenfield repos, optionally dispatch 1–3 **independent read-only explorer subagents** (or run isolated main-session passes when native subagents are unavailable) returning structured fact+source tuples; verify every cited fact directly.
- **Brownfield source extraction** (triggered when source code exists without `harness/design/` and `CONTEXT.md`): read-only extract minimum glossary + entry run commands, confirm merged into Step 2 calibration, and land per 3 tiers (**load [WORKFLOW-DETAILS.md](../../../skills/design-questionnaire/WORKFLOW-DETAILS.md) §7**).
- **On-demand loading**: whenever external dependencies require compile/call probing, lightweight draft-first mode applies, or unverified assumptions need cross-wave ledger tracking, **load [WORKFLOW-DETAILS.md](../../../skills/design-questionnaire/WORKFLOW-DETAILS.md) §1–3**.

### 2. Generate questionnaire

- **Entry-calibration gate (incl. `D0` problem-reframing check; exempt in lightweight tier)**: before generating each layer's W00, first run **`D0` underlying-need trace** — separate preset means/symptoms from underlying real needs to catch `XY Problem` or additive patching; then confirm via host structured-questioning primitive (or numbered plain-text fallback) the **project understanding summary + content corpus profile + current-layer design focus** (include the brownfield extraction summary if triggered; surface any deeper reframing or subtractive option side-by-side in the same interaction, zero extra turns).
- **W00 preview (mandatory per layer, never combined with W01)**: emit `<layer>-w00.md` first (main high/medium-risk list + low-risk batch zone, except single-file multi-section form); pre-tick `[x]` defaults on by default unless user specifies「不预勾」, **never pre-ticking one-way doors** (publish/delete/spend/desensitize/canonical revision/skill-family change); leave blank or picked-out items route into W01; omit 🤔 in W00; keep supplementary box; process W00 before authoring W01.
- **Pre-delegation check & parallel shadow review**: inspect `<project-root>/delegation.md` (3 branches) and spawn parallel de-biased shadow review (hard deadline before write-to-disk confirmation) — **load [WORKFLOW-DETAILS.md](../../../skills/design-questionnaire/WORKFLOW-DETAILS.md) §4–5**; format & resolution specs in [QUESTIONNAIRE-FORMAT.md](../../../skills/design-questionnaire/QUESTIONNAIRE-FORMAT.md) and [PROCESSING-RULES.md](../../../skills/design-questionnaire/PROCESSING-RULES.md).
- **Three-tier governance trimming**: `strict` runs full workflow (W00 + shadow + ledger + state machine); `standard` runs normal pipeline; `lightweight` permits L0 single-layer, skips shadow & file archive (summary in chat) and skips mandatory state-machine registration, while keeping Iron rule 5 & dependency verification.
- **Conflict self-check & landing**: cross-check default recommendations against current OD/ADR cited in this wave, then grep `OPEN-DECISIONS.md` by wave topic keywords to include relevant entries in the self-check scope (omit default and flag conflicts for human ruling); compose from [STAGE-SKELETONS.md](../../../skills/design-questionnaire/STAGE-SKELETONS.md) + blind spots using [QUESTIONNAIRE-FORMAT.md](../../../skills/design-questionnaire/QUESTIONNAIRE-FORMAT.md) to `harness/questionnaires/<stage>-w<NN>.md` (`feature-<slug>-` prefix in feature mode, layout per `doctor-harness` `HARNESS-RULES.md`).
- **Question cap & small-wave threshold**: max 10 questions/wave (`a`/`b` splits); if **≤ 3 questions**, skip file creation and ask inline via structured-questioning primitive (keeping ★ + 🤔), recording summary in processing report and latest archived questionnaire tail.

### 3. User answers

- File editing or verbatim-transcribed chat speed-answers; wait for user's "done answering".

### 4. Process & land

- Parse via [PROCESSING-RULES.md](../../../skills/design-questionnaire/PROCESSING-RULES.md) and write immediately: LN docs to `harness/design/<feature>/`, ADRs to `harness/adr/`, `CONTEXT.md`, `OPEN-DECISIONS.md`, and `<project-root>/TODO.md`; read `TODO.md` before each wave/gate.
- Route 🤔 to de-risking without re-asking; self-check readability rules before outputting the processing report and log W00 cancel/pick-out metrics, W00 presence verification, and quality-signal counts.
- Archive processed questionnaire (`status: archived` → `harness/questionnaires/archive/`); register artifacts and merge tree node in `harness/state/state.json` if enabled (exempt in `lightweight`).

### 5. Loop & termination (LN layer gates)

- **Convergence**: full skeleton coverage + 0 dynamic blind spots + all escape hatches in `OPEN-DECISIONS.md`; otherwise `wave+1`.
- **Layer gate**: present coverage checklist + downstream unverified-assumption list, confirm "Anything else to add to this layer?" via structured-questioning primitive; L0 gate executes **L0 5-signal check** and **activates `delegation.md`**; reopen only impacted layers upon upstream contract changes.
- **🛑 Closing stop point: single multi-question panel (mandatory stop)**: after the final layer closes and output links are listed, run one consolidated panel covering 4 handoff choices (multi-worktree start, optional dogfood verification, `grill-questionnaire` stress-test, and planning-only `long-running-agent` handoff) — **load [WORKFLOW-DETAILS.md](../../../skills/design-questionnaire/WORKFLOW-DETAILS.md) §6**.

## Division of labor vs `grill` / `grill-with-docs`

| Dimension | design-questionnaire | grill / grill-with-docs |
|---|---|---|
| Scenario | Init & feature design (batch) | Implementation ambiguity / plan review (single-point) |
| Interaction | Multi-wave offline/batch | One-by-one Q&A |
| Persistence | LN docs / ADR / OD / CONTEXT | CONTEXT / ADR / OD |
| Stop rule | Coverage list + layer gate | Shared understanding |

Recommend `grill-with-docs` in the processing report for entangled deep-water single points, returning afterward to the questionnaire loop.

</what-to-do>

<supporting-info>

- Procedural details (pre-probe, lightweight, assumption ledger, delegation check, shadow dispatch, closing panel): [WORKFLOW-DETAILS.md](../../../skills/design-questionnaire/WORKFLOW-DETAILS.md)
- Questionnaire format spec (engine): [QUESTIONNAIRE-FORMAT.md](../../../skills/design-questionnaire/QUESTIONNAIRE-FORMAT.md)
- Parsing & landing rules (engine): [PROCESSING-RULES.md](../../../skills/design-questionnaire/PROCESSING-RULES.md)
- Layer skeletons (LN templates): [STAGE-SKELETONS.md](../../../skills/design-questionnaire/STAGE-SKELETONS.md)
- Skill design records (project side only): repo `skills/design-questionnaire/DESIGN.md`

</supporting-info>
