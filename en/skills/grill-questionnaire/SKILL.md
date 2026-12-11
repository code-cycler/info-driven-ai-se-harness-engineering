---
name: grill-questionnaire
description: Batch-questionnaire stress-testing of existing plans, ADRs, or design drafts. Leads Wave 1 with strongest opponent falsification upfront, then challenges key claims across 9 fixed dimensions (incl. second-order & long-term evolution). Codebase-bound default; findings only, never edits artifacts. Triggers: "stress-test", "review this", "pick holes".
lang: en
en-source: skills/grill-questionnaire/SKILL.md
zh-hash: 7d2f5cc1ea62
---

[中文](../../../skills/grill-questionnaire/SKILL.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

> Governance history: see this skill directory's `CHANGELOG.md` in the project repository (project side only); intentional forks: see `FORK-NOTES.md` in this directory (absent = no rule-body fork).

<what-to-do>

Convert "one-by-one adversarial grilling" into multi-wave batch questionnaires: inspect an existing **artifact** (plan, decision, ADR draft, architecture proposal, or design draft), generate concrete challenge questions along fixed adversarial dimensions, parse offline answers, log artifact holes in the processing report, and persist domain/risk findings immediately.

## Iron rules (inviolable)

1. **AI never decides for the human** — present ★recommendations and tradeoffs; choosing belongs to the human.
2. **Findings only — never edit the artifact directly** — put artifact holes/blind spots into the processing report only; **never patch the target artifact** without explicit human authorization at Step 5.
3. **The escape hatch is never re-asked** — ticking 🤔 invokes the de-risking protocol ([PROCESSING-RULES.md](../../../skills/grill-questionnaire/PROCESSING-RULES.md)); routing a blocking question to deep dive is triage, not re-asking.
4. **Sediment immediately, no batching** — persist qualifying ADRs, one-way door risks (`OPEN-DECISIONS.md`), and glossary terms (`CONTEXT.md`) right after each wave.
5. **No raw information is lost** — questionnaire file is source of truth; verbal quick-answers transcribed verbatim; archive moved, never deleted.
6. **Verify before challenging (codebase mode)** — verify quoted contradictions against actual files before writing them into questions.

## Main flow

### 0. Trigger & scoping

- **Manual / proactive**: triggered explicitly ("stress-test", "pick holes") or proposed via host's structured-questioning primitive (or numbered plain-text options + escape hatch) at the close of `design-questionnaire`.
- **Mode selection**:
  - **Codebase-bound (default)**: checks artifact-vs-reality contradictions (D7) and terminology consistency (D8). **Greenfield submode**: D7 checks against existing design docs/ADRs/constraints (`D1–D9` active; report notes code absent).
  - **Pure-logic mode**: runs `D1–D6` & `D9` only into an independent review report without writing `CONTEXT`/`ADR`/`OD`, advising re-test when project context exists.
- **Batch vs single-point check**: if the input is actually one unformed dependency-chained decision, confirm via structured questioning whether to switch to `grill-with-docs`.

### 1. Read, verify & entry-calibration gate

- Extract the **key-claim list** (decisions, assumptions, interfaces/constraints, acceptance criteria), scaling exploration breadth by project governance tier (lightweight checks core claims; standard/strict full scan).
- Read project main entry doc (`AGENTS.md` or host-convention entry doc), `CONTEXT.md`, ADRs, `OPEN-DECISIONS.md`, `TODO.md`, and relevant code; optionally dispatch read-only explorer subagents (or isolated main-session passes if unavailable) returning verified fact+source tuples.
- **Entry-calibration gate (hard stop, exempt in lightweight tier)**: present **artifact understanding summary + key-claim list + stress-test focus** and confirm via structured questioning before generating the questionnaire.
- **On-demand loading**: load [GRILL-DETAILS.md](../../../skills/grill-questionnaire/GRILL-DETAILS.md) for external-dep pre-probing, large-artifact chunking, or lightweight execution proposals.

### 2. Generate questionnaire

- **Strongest adversary falsification upfront (mandatory in Wave 1)**: before writing local patch questions, **first assume the artifact's whole proposal is flawed or over-engineered** from the strongest opponent & minimalist stance, hunting falsifying evidence, fatal counterexamples, edge collapses, and "do-nothing/do-less" alternatives; if any counterexample or simpler path holds, promote it as Wave 1 Q1 (prevents stress-testing from degenerating into surface polishing).
- **Sources**: fixed 9 dimensions ([GRILL-SKELETON.md](../../../skills/grill-questionnaire/GRILL-SKELETON.md) D1–D9; D1–D6 & D9 in pure logic) + artifact challenges + blind spots. Format per [QUESTIONNAIRE-FORMAT.md](../../../skills/grill-questionnaire/QUESTIONNAIRE-FORMAT.md), write to `harness/questionnaires/grill-<slug>-w<NN>.md` (`HARNESS-RULES.md` layering), cap 10 questions/wave.
- **Small-wave threshold**: if ≤ 3 questions, skip file creation and ask directly via host's structured-questioning primitive (or numbered plain-text list + escape hatch) keeping ★ + 🤔, appending verbatim summary to the latest archived questionnaire.
- **Mandatory self-check counters**: verify equal counts of `'🤔 我定不了'`, `'❌ 这题跑偏'`, and `'✍️ 自定义: ____'` equal to total question count before delivery (max 1 ★recommendation per question).

### 3. User answers

- Offline file editing or verbatim-transcribed chat answers; wait until user states "done answering".

### 4. Process & land

- Parse per [PROCESSING-RULES.md](../../../skills/grill-questionnaire/PROCESSING-RULES.md):
  - **Artifact defects / blind spots / alternatives** → **processing report** ("artifact revision proposals", flagging **⚠** on one-way doors / security / wording changes); **never alter artifact**.
  - **Sedimentable items** → ADR (3 conditions) to `harness/adr/`, one-way doors / risks to `OPEN-DECISIONS.md`, terminology to `CONTEXT.md` (pure-logic writes review report to global notes only).
- 🤔 triggers de-risking (escalation to `grill-with-docs` detailed in [GRILL-DETAILS.md](../../../skills/grill-questionnaire/GRILL-DETAILS.md)); output report (coverage + quality signals) and archive questionnaire with full report appended.

### 5. Termination & revision-authorization gate (hard stop)

- Stop when `D1–D6/D9` covered (plus `D7–D8` in codebase mode) + all key claims inspected + blind spots cleared + escape hatches in OD; present coverage matrix and review list.
- **Proactive revision authorization (hard stop)**: never wait silently — ask via host's structured-questioning primitive (or numbered plain-text options + escape hatch): ① Execute all non-⚠ revisions (**⚠ items confirmed individually**), ② Selective execution, ③ Defer (logged in TODO/report), ④ 🤔 Unsure → most reversible slice first. Load tiered authorization & optional dogfood details from [GRILL-DETAILS.md](../../../skills/grill-questionnaire/GRILL-DETAILS.md).

## Division of labor within the family

| | grill-questionnaire | grill-with-docs | design-questionnaire | retro-questionnaire |
|---|---|---|---|---|
| Scenario | Adversarial stress-test of existing artifact | Implementation single-point deep dive | Generative layered design | Stage/project retrospective |
| Interaction | Multi-wave offline questionnaire | One-by-one Q&A | preview + multi-wave | Multi-wave offline questionnaire |
| Output | Report (no patching) + ADR/OD/CONTEXT | CONTEXT/ADR/OD | LN docs/ADR/OD/CONTEXT | retro doc + TODO |

**Closed loop**: `design-Q` draft → `grill-Q` stress-test → authorized revisions / OD / ADR → implementation.

</what-to-do>

<supporting-info>

- Probing, chunking, triage & tiered authorization (load on demand): [GRILL-DETAILS.md](../../../skills/grill-questionnaire/GRILL-DETAILS.md)
- Stress-test 9-dimension skeleton: [GRILL-SKELETON.md](../../../skills/grill-questionnaire/GRILL-SKELETON.md)
- Questionnaire format (engine copy, intentional forks in `FORK-NOTES.md`): [QUESTIONNAIRE-FORMAT.md](../../../skills/grill-questionnaire/QUESTIONNAIRE-FORMAT.md)
- Parsing & landing rules (engine copy): [PROCESSING-RULES.md](../../../skills/grill-questionnaire/PROCESSING-RULES.md)
- Skill design records (project side only): repo `skills/grill-questionnaire/DESIGN.md`

</supporting-info>
