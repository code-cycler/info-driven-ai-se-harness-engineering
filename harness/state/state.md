# 项目状态机 · 人读派生视图(state.md)

> **派生声明**:本文件由 [state.json](state.json) 覆盖式生成,以 state.json 为准;生成时间 2026-11-01 09:45(+08:00);生成触发 = P6 全量 batch-scan + 树节点 merge(F059 收口)。机械状态(最后提交距今)不入档,查询时从 git 实时派生——本表不展示。规格源:[L1 契约](../design/project-state-machine/L1-contract-project-state.md);role 推断规则见 [role-rules.json](role-rules.json)(人可改)。

## 概览

- 实体 **312** 个(全量 batch-scan 毕,2026-10-28;全文件强制记录落地)
- role 分布:归档 102 / 设计套 69 / 代码 57 / 治理 35 / 镜像 19 / 其他 10 / 方法论 canonical 9 / 脚本 6 / 核心状态 5
- 状态树:节点 1,主线指针 = `project-state-machine`(**已合并**,2026-10-22 至 2026-10-28)

## 实体状态表

| 路径 | role | lifecycle |
|---|---|---|
| .claude/claude-progress.txt | 其他 | 生效 |
| .claude/feature_list.json | 核心状态 | 生效 |
| .gitignore | 其他 | 生效 |
| .zcode/config.json | 其他 | 生效 |
| .zcode/hooks/stop-echo.sh | 其他 | 生效 |
| AGENTS.md | 治理 | 生效 |
| CHANGELOG.md | 核心状态 | 生效 |
| CLAUDE.md | 治理 | 生效 |
| LICENSE | 其他 | 生效 |
| PROJECT-OVERVIEW.md | 核心状态 | 生效(以源文件为准(只读派生视图,L1 语义覆盖声明例)) |
| README.md | 其他 | 生效 |
| TODO.md | 核心状态 | 生效 |
| docs/CONTEXT.md | 治理 | 生效 |
| docs/LICENSE | 其他 | 生效 |
| docs/OPEN-DECISIONS.md | 治理 | 生效 |
| docs/methodology/archive/methodology_v2.md | 方法论 canonical | 生效 |
| docs/methodology/archive/methodology_v3.md | 方法论 canonical | 生效 |
| docs/methodology/archive/methodology_v4.md | 方法论 canonical | 生效 |
| docs/methodology/archive/philosophy_v4.md | 方法论 canonical | 生效 |
| docs/methodology/archive/philosophy_v5.md | 方法论 canonical | 生效 |
| docs/methodology/archive/philosophy_v6.md | 方法论 canonical | 生效 |
| docs/methodology/methodology_v5.md | 方法论 canonical | 生效 |
| docs/methodology/philosophy_v7.md | 方法论 canonical | 生效 |
| docs/methodology/practical_v1.md | 方法论 canonical | 生效 |
| docs/retro/designq-digital-levels_v1.md | 其他 | 生效 |
| docs/retro/skill-family-experience_v1.md | 其他 | 生效 |
| en/CHANGELOG.md | 镜像 | 生效 |
| en/README.md | 镜像 | 生效 |
| en/docs/CONTEXT.md | 镜像 | 生效 |
| en/docs/LICENSE | 镜像 | 生效 |
| en/docs/OPEN-DECISIONS.md | 镜像 | 生效 |
| en/docs/methodology/methodology_v5.md | 镜像 | 生效 |
| en/docs/methodology/philosophy_v7.md | 镜像 | 生效 |
| en/docs/methodology/practical_v1.md | 镜像 | 生效 |
| en/skills/action-questionnaire/SKILL.md | 镜像 | 生效 |
| en/skills/delegate/SKILL.md | 镜像 | 生效 |
| en/skills/design-questionnaire/SKILL.md | 镜像 | 生效 |
| en/skills/doctor-harness/SKILL.md | 镜像 | 生效 |
| en/skills/grill-questionnaire/SKILL.md | 镜像 | 生效 |
| en/skills/grill-with-docs/SKILL.md | 镜像 | 生效 |
| en/skills/long-running-agent/SKILL.md | 镜像 | 生效 |
| en/skills/proj-overview/SKILL.md | 镜像 | 生效 |
| en/skills/project-state/ | 镜像 | 生效 |
| en/skills/project-state/SKILL.md | 镜像 | 生效 |
| en/skills/retro-questionnaire/SKILL.md | 镜像 | 生效 |
| harness/STATUS-LOG.md | 核心状态 | 生效 |
| harness/adr/0001-source-of-truth.md | 治理 | 生效 |
| harness/adr/0002-license-choice.md | 治理 | 生效 |
| harness/adr/0003-release-form.md | 治理 | 生效 |
| harness/adr/0004-methodology-v3-hallucination-thesis.md | 治理 | 生效 |
| harness/adr/0005-pillar-standard-wording.md | 治理 | 生效 |
| harness/adr/0006-v3-chapter-restructure.md | 治理 | 生效 |
| harness/adr/0007-methodology-three-way-split.md | 治理 | 生效 |
| harness/adr/0008-methodology-v4-thesis-revision.md | 治理 | 生效 |
| harness/adr/0009-repo-entry-and-spec-priority.md | 治理 | 生效 |
| harness/adr/0010-term-governance-strategy.md | 治理 | 生效 |
| harness/adr/0011-abandon-plan-r-hardcode-harness.md | 治理 | 生效 |
| harness/adr/0012-harness-layering-rule.md | 治理 | 生效 |
| harness/adr/0013-harness-layering-migration.md | 治理 | 生效 |
| harness/adr/0014-discipline-mapping-strategy.md | 治理 | 生效 |
| harness/adr/0015-deblackbox-anchor.md | 治理 | 生效 |
| harness/adr/0016-method-claim-assurance-contract.md | 治理 | 生效 |
| harness/adr/0017-philosophy-section-compatibility.md | 治理 | 生效 |
| harness/adr/0018-canonical-dual-challenge-governance.md | 治理 | 生效 |
| harness/adr/0019-methodology-nonnegotiable-guardrails.md | 治理 | 生效 |
| harness/adr/0020-cross-skill-minimum-governance-contract.md | 治理 | 生效 |
| harness/adr/0021-design-implementation-deviation-governance.md | 治理 | 生效 |
| harness/adr/0022-design-questionnaire-digital-levels.md | 治理 | 生效 |
| harness/adr/0023-skill-md-layered-slimming.md | 治理 | 生效 |
| harness/adr/0024-governance-history-split-dual-form.md | 治理 | 生效 |
| harness/adr/0025-english-mirror-drift-governance-integration.md | 治理 | 生效 |
| harness/adr/0026-proj-overview-derived-view-route.md | 治理 | 生效 |
| harness/adr/0027-unified-state-model-projection-oneway.md | 治理 | 生效 |
| harness/adr/0028-project-state-skill-family-tenth.md | 治理 | 生效 |
| harness/design/VISION.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/HLD.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/LLD.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/VISION.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/changesets/P2-CHANGES.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/changesets/P2-doctor-HARNESS-RULES.patch | 设计套 | 生效 |
| harness/design/designq-digital-levels/changesets/P2-doctor-SKILL.patch | 设计套 | 生效 |
| harness/design/designq-digital-levels/changesets/P3-CHANGES.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/changesets/P3-designq-SKILL.patch | 设计套 | 生效 |
| harness/design/designq-digital-levels/changesets/P3-designq-STAGE-SKELETONS.patch | 设计套 | 生效 |
| harness/design/designq-digital-levels/changesets/P4-CHANGES.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/changesets/P5-CHANGES.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/changesets/P5-longrunning-SKILL.patch | 设计套 | 生效 |
| harness/design/designq-digital-levels/global-backup/EXEMPT-fingerprints.txt | 设计套 | 生效 |
| harness/design/designq-digital-levels/global-backup/README.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/global-backup/design-questionnaire/DESIGN.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/global-backup/design-questionnaire/PROCESSING-RULES.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/global-backup/design-questionnaire/QUESTIONNAIRE-FORMAT.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/global-backup/design-questionnaire/SKILL.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/global-backup/design-questionnaire/STAGE-SKELETONS.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/global-backup/doctor-harness/DESIGN.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/global-backup/doctor-harness/HARNESS-RULES.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/global-backup/doctor-harness/MIGRATION-FLOW.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/global-backup/doctor-harness/SKILL.md | 设计套 | 生效 |
| harness/design/designq-digital-levels/global-backup/long-running-agent/SKILL.md | 设计套 | 生效 |
| harness/design/doctor-harness/HLD.md | 设计套 | 生效 |
| harness/design/doctor-harness/LLD.md | 设计套 | 生效 |
| harness/design/doctor-harness/VISION.md | 设计套 | 生效 |
| harness/design/feature-skills-harness-consistency/HLD.md | 设计套 | 生效 |
| harness/design/feature-skills-harness-consistency/LLD.md | 设计套 | 生效 |
| harness/design/governance-history-split/CHANGELOG.md | 设计套 | 生效 |
| harness/design/governance-history-split/L0-vision-scope-acceptance.md | 设计套 | 生效 |
| harness/design/governance-history-split/L1-contract-gov-history-split.md | 设计套 | 生效 |
| harness/design/governance-history-split/migration-map_v1.md | 设计套 | 生效 |
| harness/design/hld-methodology-separation.md | 设计套 | 生效 |
| harness/design/hld_v1.md | 设计套 | 生效 |
| harness/design/hld_v2.md | 设计套 | 生效 |
| harness/design/human-project-view/L0-vision-human-project-view.md | 设计套 | 生效 |
| harness/design/human-project-view/L1-contract-proj-overview.md | 设计套 | 生效 |
| harness/design/human-project-view/L2-build-proj-overview-phases-dod.md | 设计套 | 生效 |
| harness/design/i18n-support/L0-vision-i18n-support.md | 设计套 | 生效 |
| harness/design/i18n-support/L1-contract-en-mirror-governance.md | 设计套 | 生效 |
| harness/design/i18n-support/L2-build-i18n-phases-dod.md | 设计套 | 生效 |
| harness/design/lld_v1.md | 设计套 | 生效 |
| harness/design/lld_v2.md | 设计套 | 生效 |
| harness/design/methodology-audit_v1.md | 设计套 | 生效 |
| harness/design/methodology-governance/LLD.md | 设计套 | 生效 |
| harness/design/philosophy-v5/HLD.md | 设计套 | 生效 |
| harness/design/philosophy-v5/LLD.md | 设计套 | 生效 |
| harness/design/philosophy-v5/VISION.md | 设计套 | 生效 |
| harness/design/proj-overview-v2/L0-vision-proj-overview-v2.md | 设计套 | 生效 |
| harness/design/proj-overview-v2/L1-contract-proj-overview-v2.md | 设计套 | 生效 |
| harness/design/project-state-machine/L0-vision-project-state-machine.md | 设计套 | 生效 |
| harness/design/project-state-machine/L1-contract-project-state.md | 设计套 | 生效 |
| harness/design/project-state-machine/L2-build-project-state-machine.md | 设计套 | 生效 |
| harness/design/project-state-machine/p0-hooks-evidence.md | 设计套 | 生效 |
| harness/design/project-state-machine/p3-projection-evidence.md | 设计套 | 生效 |
| harness/design/readme-revamp/L0-vision-readme-first-impression.md | 设计套 | 生效 |
| harness/design/repo/L0-vision-repo-design.md | 设计套 | 生效 |
| harness/design/repo/L1-contract-repo-architecture.md | 设计套 | 生效 |
| harness/design/repo/L2-build-repo-phases-dod.md | 设计套 | 生效 |
| harness/design/skill-audit/01-report-questionnaire-skills.md | 设计套 | 生效 |
| harness/design/skill-audit/02-report-impl-governance-skills.md | 设计套 | 生效 |
| harness/design/skill-audit/03-report-global-docs.md | 设计套 | 生效 |
| harness/design/skill-audit/04-root-cause-and-governance.md | 设计套 | 生效 |
| harness/design/skill-audit/05-fix-plan.md | 设计套 | 生效 |
| harness/design/skill-spec-revamp/HLD.md | 设计套 | 生效 |
| harness/design/skill-spec-revamp/LLD.md | 设计套 | 生效 |
| harness/design/skill-spec-revamp/VISION.md | 设计套 | 生效 |
| harness/questionnaires/archive/README.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-action-q-sync-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-canonical-sync-7to8-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-design-q-unverified-assumptions-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-dogfood-feedback-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-grill-niche-distinguish-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-grill-niche-doc-revisions-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-项目A-reference-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-pregou-switch-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-skill-harness-sink-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-skill-niche-overlap-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-skills-sync-mechanism-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-testing-preflight-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/grill-boundary-canonical-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/grill-design-q-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/grill-methodology-improvement-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/grill-skill-family-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/retro-skill-family-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/ai-autonomy/grill-ai-autonomy-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/ai-autonomy/grill-ai-autonomy-w02.md | 归档 | 已收口 |
| harness/questionnaires/archive/confirm-skill-audit-fix-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/confirm-skill-audit-fix-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/designq-digital-levels/feature-designq-digital-levels-hld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/designq-digital-levels/feature-designq-digital-levels-lld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/designq-digital-levels/feature-designq-digital-levels-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/designq-digital-levels/grill-designq-digital-levels-design-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/designq-digital-levels/retro-designq-digital-levels-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/doctor-harness/feature-doctor-harness-hld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/doctor-harness/feature-doctor-harness-lld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/doctor-harness/feature-doctor-harness-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/doctor-harness/feature-doctor-harness-vision-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/doctor-harness/grill-doctor-harness-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/governance-history-split/feature-governance-history-split-L0-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/governance-history-split/feature-governance-history-split-L0-vision-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/governance-history-split/feature-governance-history-split-L1-contract-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/governance-history-split/grill-gov-history-split-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/harness-file-mgmt/grill-harness-file-mgmt-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/howtospeak/grill-howtospeak-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/howtospeak/grill-howtospeak-w02.md | 归档 | 已收口 |
| harness/questionnaires/archive/human-project-view/feature-human-project-view-L0-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/human-project-view/feature-human-project-view-L0-vision-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/human-project-view/feature-human-project-view-L1-contract-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/human-project-view/feature-human-project-view-L2-build-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/human-project-view/grill-human-project-view-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/i18n-support/feature-i18n-support-L0-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/i18n-support/feature-i18n-support-L1-contract-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/i18n-support/feature-i18n-support-L2-build-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/i18n-support/grill-i18n-support-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/merge-grill-family/grill-merge-grill-family-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/methodology/feature-methodology-separation-hld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/methodology/feature-methodology-v3-hld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/methodology/feature-methodology-v3-lld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/methodology/feature-methodology-v3-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/methodology/grill-discipline-mapping-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/methodology/grill-first-principles-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/methodology/grill-first-principles-w02.md | 归档 | 已收口 |
| harness/questionnaires/archive/methodology/grill-methodology-separation-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/methodology/grill-methodology-v2-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/methodology/grill-methodology-v3-design-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/methodology/grill-philosophy-v4-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/methodology/grill-philosophy-v4-w02.md | 归档 | 已收口 |
| harness/questionnaires/archive/philosophy-v5/feature-philosophy-governance-lld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/philosophy-v5/feature-philosophy-v5-hld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/philosophy-v5/feature-philosophy-v5-lld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/philosophy-v5/feature-philosophy-v5-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/philosophy-v5/grill-philosophy-v5-design-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/philosophy-v5/grill-philosophy-v5-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/philosophy-v5/grill-philosophy-v5-w02.md | 归档 | 已收口 |
| harness/questionnaires/archive/philosophy-v5/grill-philosophy-v5-w03.md | 归档 | 已收口 |
| harness/questionnaires/archive/philosophy-v5/grill-philosophy-v5-w04.md | 归档 | 已收口 |
| harness/questionnaires/archive/philosophy-v6/grill-philosophy-v6-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/philosophy-v6/grill-philosophy-v6-w02.md | 归档 | 已收口 |
| harness/questionnaires/archive/philosophy-v7/grill-philosophy-v7-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/philosophy-v7/grill-philosophy-v7-w02.md | 归档 | 已收口 |
| harness/questionnaires/archive/preaction-confirm/grill-preaction-confirm-skill-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/proj-overview-v2/feature-proj-overview-v2-L0-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/proj-overview-v2/feature-proj-overview-v2-L0-vision-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/proj-overview-v2/feature-proj-overview-v2-L1-contract-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/proj-overview-v2/grill-proj-overview-v2-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/project-state-machine/feature-project-state-machine-L0-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/project-state-machine/feature-project-state-machine-L0-vision-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/project-state-machine/feature-project-state-machine-L1-contract-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/project-state-machine/feature-project-state-machine-L1-contract-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/project-state-machine/feature-project-state-machine-L2-build-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/project-state-machine/grill-project-state-machine-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/readme-revamp/feature-readme-revamp-L0-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/readme-revamp/grill-readme-revamp-l0-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/repo-design/feature-repo-design-hld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/repo-design/feature-repo-design-hld-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/repo-design/feature-repo-design-lld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/repo-design/feature-repo-design-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/repo-design/feature-repo-design-vision-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/repo-design/grill-repo-design-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/skill-spec-revamp/feature-skill-spec-revamp-hld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/skill-spec-revamp/feature-skill-spec-revamp-hld-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/skill-spec-revamp/feature-skill-spec-revamp-lld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/skill-spec-revamp/feature-skill-spec-revamp-lld-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/skill-spec-revamp/feature-skill-spec-revamp-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/skill-spec-revamp/feature-skill-spec-revamp-vision-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/skill-spec-revamp/grill-skill-spec-revamp-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/skills-harness-consistency/feature-skills-harness-consistency-hld-w00.md | 归档 | 已收口 |
| harness/state/role-rules.json | 治理 | 生效 |
| harness/state/state.json | 治理 | 生效 |
| harness/state/state.md | 治理 | 生效 |
| philosophy-v7-challenge-report_2026-09-08.md | 其他 | 生效 |
| scripts/audit-check.py | 脚本 | 生效 |
| scripts/desensitize.py | 脚本 | 生效 |
| scripts/harness-check.py | 脚本 | 生效 |
| scripts/i18n-check.py | 脚本 | 生效 |
| scripts/skills-sync-check.py | 脚本 | 生效 |
| scripts/state-check.py | 脚本 | 生效 |
| skills/action-questionnaire/CHANGELOG.md | 代码 | 生效 |
| skills/action-questionnaire/DESIGN.md | 代码 | 生效 |
| skills/action-questionnaire/FORK-NOTES.md | 代码 | 生效 |
| skills/action-questionnaire/PROCESSING-RULES.md | 代码 | 生效 |
| skills/action-questionnaire/QUESTIONNAIRE-FORMAT.md | 代码 | 生效 |
| skills/action-questionnaire/SKILL.md | 代码 | 生效 |
| skills/delegate/CHANGELOG.md | 代码 | 生效 |
| skills/delegate/DESIGN.md | 代码 | 生效 |
| skills/delegate/SKILL.md | 代码 | 生效 |
| skills/delegate/templates/delegation-log-template.md | 代码 | 生效 |
| skills/delegate/templates/delegation-template.md | 代码 | 生效 |
| skills/design-questionnaire/CHANGELOG.md | 代码 | 生效 |
| skills/design-questionnaire/DESIGN.md | 代码 | 生效 |
| skills/design-questionnaire/PROCESSING-RULES.md | 代码 | 生效 |
| skills/design-questionnaire/QUESTIONNAIRE-FORMAT.md | 代码 | 生效 |
| skills/design-questionnaire/SKILL.md | 代码 | 生效 |
| skills/design-questionnaire/STAGE-SKELETONS.md | 代码 | 生效 |
| skills/doctor-harness/CHANGELOG.md | 代码 | 生效 |
| skills/doctor-harness/DESIGN.md | 代码 | 生效 |
| skills/doctor-harness/HARNESS-RULES.md | 代码 | 生效 |
| skills/doctor-harness/MIGRATION-FLOW.md | 代码 | 生效 |
| skills/doctor-harness/SKILL.md | 代码 | 生效 |
| skills/grill-questionnaire/CHANGELOG.md | 代码 | 生效 |
| skills/grill-questionnaire/DESIGN.md | 代码 | 生效 |
| skills/grill-questionnaire/FORK-NOTES.md | 代码 | 生效 |
| skills/grill-questionnaire/GRILL-SKELETON.md | 代码 | 生效 |
| skills/grill-questionnaire/PROCESSING-RULES.md | 代码 | 生效 |
| skills/grill-questionnaire/QUESTIONNAIRE-FORMAT.md | 代码 | 生效 |
| skills/grill-questionnaire/SKILL.md | 代码 | 生效 |
| skills/grill-questionnaire/docs/questionnaires/archive/grill-own-design-w01.md | 代码 | 生效 |
| skills/grill-with-docs/ADR-FORMAT.md | 代码 | 生效 |
| skills/grill-with-docs/CHANGELOG.md | 代码 | 生效 |
| skills/grill-with-docs/CONTEXT-FORMAT.md | 代码 | 生效 |
| skills/grill-with-docs/OPEN-DECISIONS-FORMAT.md | 代码 | 生效 |
| skills/grill-with-docs/SKILL.md | 代码 | 生效 |
| skills/long-running-agent/CHANGELOG.md | 代码 | 生效 |
| skills/long-running-agent/SKILL.md | 代码 | 生效 |
| skills/proj-overview/CHANGELOG.md | 代码 | 生效 |
| skills/proj-overview/DESIGN.md | 代码 | 生效 |
| skills/proj-overview/SKILL.md | 代码 | 生效 |
| skills/project-state/ | 代码 | 生效 |
| skills/project-state/CHANGELOG.md | 代码 | 生效 |
| skills/project-state/DESIGN.md | 代码 | 生效 |
| skills/project-state/FORK-NOTES.md | 代码 | 生效 |
| skills/project-state/SKILL.md | 代码 | 生效 |
| skills/retro-questionnaire/CHANGELOG.md | 代码 | 生效 |
| skills/retro-questionnaire/DESIGN.md | 代码 | 生效 |
| skills/retro-questionnaire/FORK-NOTES.md | 代码 | 生效 |
| skills/retro-questionnaire/PROCESSING-RULES.md | 代码 | 生效 |
| skills/retro-questionnaire/QUESTIONNAIRE-FORMAT.md | 代码 | 生效 |
| skills/retro-questionnaire/RETRO-SKELETONS.md | 代码 | 生效 |
| skills/retro-questionnaire/SKILL.md | 代码 | 生效 |
| skills/retro-questionnaire/docs/VISION.md | 代码 | 生效 |
| skills/retro-questionnaire/docs/design/hld_v1.md | 代码 | 生效 |
| skills/retro-questionnaire/docs/questionnaires/archive/hld-w01.md | 代码 | 生效 |
| skills/retro-questionnaire/docs/questionnaires/archive/vision-w01.md | 代码 | 生效 |
| skills/retro-questionnaire/docs/questionnaires/archive/vision-w02.md | 代码 | 生效 |
| waste/skills/grill/SKILL.md | 归档 | 已收口 |

## 演进状态树

```mermaid
flowchart TD
    MAIN["主线 mainline"] --> PSM["project-state-machine<br/>feature · 已合并<br/>2026-10-22 至 2026-10-28"]
```

| id | 类型 | 标题 | 状态 | 起止 | 链接 |
|---|---|---|---|---|---|
| project-state-machine | feature | 项目状态机(统一状态模型 + 投影单向化,ADR-0027/0028) | 合并 | 2026-10-22 至 2026-10-28 | [设计套](../design/project-state-machine/) · [问卷归档](../questionnaires/archive/project-state-machine/) · TODO 块 · feature_list F053–F059 |

注:fork 2026-10-22 → merge 2026-10-28(六门全绿收口);全轨迹与死亡快照说明见 state.json 树节点 note。

## 宿主能力档案(host)

| 宿主 | hooks | subagent | skill | 证据 |
|---|---|---|---|---|
| zcode(当前) | 文档七事件 / **runner 已生效**(2026-11-01 复验:10-29 起 Stop/PreToolUse 真实触发;10-28 实测「未生效」被宿主更新取代);无 SessionEnd、SubagentStop | ✅ | ✅ | [p0-hooks-evidence.md](../design/project-state-machine/p0-hooks-evidence.md) |
| claude-code | 事件集超集(含 SessionEnd/SubagentStop 等);runner 在用 | ✅ | ✅ | 同上(第 2 节) |
| 未知宿主 | 全降级:DoD 三问承载(L1 降级矩阵) | — | — | L1 契约 |
