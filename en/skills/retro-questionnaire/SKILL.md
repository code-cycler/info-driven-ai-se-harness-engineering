---
name: retro-questionnaire
description: Batch-questionnaire retrospective engine reading five sources to generate methodology 4 sections + harness health-check + Action Items questionnaire, landing into host docs/retro/ and TODO.md before archiving. Triggers: "do a retro", "retro this", stage DoD passed.
lang: en
en-source: skills/retro-questionnaire/SKILL.md
zh-hash: 3b8f76a67099
---

[中文](../../../skills/retro-questionnaire/SKILL.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

> Governance history: see this skill directory's `CHANGELOG.md` in the project repository (project side only); intentional forks: see `FORK-NOTES.md` in this directory (absent = no rule-body fork).

<what-to-do>

Turn retrospectives from ad-hoc self-discipline into a triggered, structured loop: five-source reading → generate retro questionnaire → user answers → land retro doc & `TODO.md` → archive. Reuses the local engine copies from `design-questionnaire` (intentional forks declared in `FORK-NOTES.md`). **Target is always the host project** (all inputs read from and all artifacts written into the host repo).

## Iron rules

1. **Record only, never decide** — document architectural deviations objectively; humans initiate downstream design/ADR changes.
2. **AI never decides for the human** — option lists are candidate cause hypotheses; user `✍️` custom answers govern true root causes.
3. **Sediment immediately** — write retro doc, `TODO.md`, and archive promptly once processed.
4. **No raw information is lost** — questionnaire is source of truth; verbal speed-answers transcribed verbatim; move to archive, never delete.
5. All engine iron rules inherit from `PROCESSING-RULES.md` & `QUESTIONNAIRE-FORMAT.md`.

## Triggers

- **Proactive proposal**: when stage DoD passes, invoke the host's structured-questioning primitive (or numbered plain-text options + escape hatch) to propose a retrospective.
- **Manual**: "retro this", "do a retro" anytime.
- **Shelved / abandoned project**: record a two-line post-hoc death snapshot from objective repo state (`feature_list` / `TODO` / `git`).

## Main flow

1. **Five-source reading (strict contract)**: ① stage design docs (`HLD`/`LLD`/`DoD`); ② `git log` (skip explicitly with note in non-git repos — never fabricate); ③ unfinished `TODO.md` items; ④ prior retro Action Items; ⑤ valuable user interactions/insights.
   - Run the pre-probe loop before authoring questions: read current status (`progress`/`feature_list`/commits), verify factual claims against git/code/docs, capture additional discrepancies, and persist discoveries immediately.
2. **Generate retro questionnaire**: apply [RETRO-SKELETONS.md](../../../skills/retro-questionnaire/RETRO-SKELETONS.md) and [QUESTIONNAIRE-FORMAT.md](../../../skills/retro-questionnaire/QUESTIONNAIRE-FORMAT.md) into host `harness/questionnaires/retro-<topic>-w<NN>.md` (`HARNESS-RULES.md` layering). For ≤ 3 questions, skip file creation and ask inline via host's structured-questioning primitive (or numbered plain-text list + escape hatch). Gather objective stats for the harness health-check section (skip entire section cleanly if host lacks `harness/` or uses `lightweight` governance tier).
   - **Shadow generation & dispatch (per wave; three-tier scaled)**: **default off in `lightweight` tier (run only if requested); in `standard`/`strict`, run parallel + hard deadline** — deliver main questionnaire immediately ("shadow in progress"), generate de-biased shadow version, and dispatch an independent read-only subagent (or isolated main-session pass when unavailable); diff list, tail incremental adoption / blind-spot checkboxes, and 3-level resolution priority obey `PROCESSING-RULES.md` (**hard deadline = before write-to-disk confirmation**; on 10-min timeout run 1 synchronous retry, else mark "shadow absent" and proceed; single consolidated confirmation if late). Subagent instruction (**evidence-backed adversarial red team**): `"你是独立反方评审(有据红队),零主会话上下文;输入 = 去倾向化问卷 + CONTEXT 术语表 + 已定稿层文件;先假设出题方隐含的主流归因或行动方案是错误的或治标不治本的,站在最强反对者与极简主义者立场寻找反例、二阶维护代价与减法替代方案,再重新评估给出最终立场与一句理由..."` (must cite concrete evidence, never oppose groundlessly). Archive shadow alongside main questionnaire.
3. **User answers**: offline edit or verbatim-transcribed chat reply; wait until user announces "done answering".
4. **Process & land** ([PROCESSING-RULES.md](../../../skills/retro-questionnaire/PROCESSING-RULES.md)):
   - Write `docs/retro/<topic>_vN.md` (`_vN` increments; 4 sections + optional health-check + Action Items);
   - Append action items to host `TODO.md` (`problem → action → verification timing`) and `register` wave artifacts when `project-state` is enabled in non-lightweight tiers;
   - Present processing report (self-check readability rules and record quality-signal counts beforehand) and archive questionnaire in `harness/questionnaires/archive/` with full report appended.
5. **Termination & handoff**: normally 1 wave (add supplementary wave only if unresolved threads remain). New feature-grade Action Items feed back into `design-questionnaire`, `grill-questionnaire`, or `action-questionnaire`.

</what-to-do>

<supporting-info>

- Retro skeleton template (4 sections + health check + Action Items): [RETRO-SKELETONS.md](../../../skills/retro-questionnaire/RETRO-SKELETONS.md)
- Engine copies (sync/fork tracked in `FORK-NOTES.md`): [QUESTIONNAIRE-FORMAT.md](../../../skills/retro-questionnaire/QUESTIONNAIRE-FORMAT.md), [PROCESSING-RULES.md](../../../skills/retro-questionnaire/PROCESSING-RULES.md)
- Skill design records (repo side only): `harness/design/retro-questionnaire/` & `DESIGN.md`

</supporting-info>
