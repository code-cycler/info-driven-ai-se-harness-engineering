# 项目状态机 · 人读派生视图(state.md)

> **派生声明**:本文件由 [state.json](state.json) 覆盖式生成(生成器 = project-state state-db.py export,写后投影),以 state.json 为准;批间时序以 git 提交序为准。机械状态(最后提交距今)不入档,查询时从 git 实时派生——本表不展示。规格依据 = project-state 规格;role 推断规则见 [role-rules.json](role-rules.json)(人可改)。

## 概览

- 实体 **398** 个(时点 = 2026-12-11T00:30:29+08:00)
- role 分布:归档 139 / 设计套 89 / 代码 65 / 治理 43 / 镜像 23 / 其他 15 / 方法论 canonical 9 / 脚本 8 / 核心状态 5 / 问卷 2
- 状态树:节点 6,主线指针 = `cross-host-meta-methodology`(活跃);活跃:cross-host-meta-methodology;前链 decision-unburden/destructive-update/host-bootstrap/project-state-machine/state-sqlite 已合并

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
| CLAUDE.md | 治理 | 生效(P2 降为 @AGENTS.md 跨平台薄指针(正文与围栏单源合并至 AGENTS.md)) |
| LICENSE | 其他 | 生效 |
| PROJECT-OVERVIEW.md | 核心状态 | 生效(以源文件为准(只读派生视图,L1 语义覆盖声明例)) |
| README.md | 其他 | 生效 |
| TODO.md | 核心状态 | 生效 |
| delegation-log.md | 治理 | 生效(F076 delegation-log 首建,R8①② 义务注记) |
| delegation.md | 治理 | 生效(F076 delegation 破冰:OD-23 首实例,D1-D3 strict 人审定稿激活) |
| docs/LICENSE | 其他 | 生效 |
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
| docs/retro/external-benchmark-dogfood_v1.md | 其他 | 生效 |
| docs/retro/skill-family-experience_v1.md | 其他 | 生效 |
| en/CHANGELOG.md | 镜像 | 生效 |
| en/README.md | 镜像 | 生效 |
| en/docs/LICENSE | 镜像 | 生效 |
| en/docs/methodology/methodology_v5.md | 镜像 | 生效 |
| en/docs/methodology/philosophy_v7.md | 镜像 | 生效 |
| en/docs/methodology/practical_v1.md | 镜像 | 生效 |
| en/harness/CONTEXT.md | 镜像 | 生效 |
| en/harness/OPEN-DECISIONS.md | 镜像 | 生效 |
| en/skills/action-questionnaire/SKILL.md | 镜像 | 生效 |
| en/skills/delegate/SKILL.md | 镜像 | 生效 |
| en/skills/design-questionnaire/PROCESSING-RULES.md | 镜像 | 生效(F075 en 镜像新建入 TRANSLATABLE(P6 扩容)) |
| en/skills/design-questionnaire/QUESTIONNAIRE-FORMAT.md | 镜像 | 生效(F075 en 镜像新建入 TRANSLATABLE(P6 扩容)) |
| en/skills/design-questionnaire/SKILL.md | 镜像 | 生效 |
| en/skills/doctor-harness/SKILL.md | 镜像 | 生效 |
| en/skills/grill-questionnaire/SKILL.md | 镜像 | 生效 |
| en/skills/grill-with-docs/SKILL.md | 镜像 | 生效 |
| en/skills/host-bootstrap/ | 镜像 | 生效 |
| en/skills/host-bootstrap/SKILL.md | 镜像 | 生效 |
| en/skills/long-running-agent/SKILL.md | 镜像 | 生效 |
| en/skills/proj-overview/SKILL.md | 镜像 | 生效 |
| en/skills/project-state/ | 镜像 | 生效 |
| en/skills/project-state/SKILL.md | 镜像 | 生效 |
| en/skills/retro-questionnaire/SKILL.md | 镜像 | 生效 |
| harness/CONTEXT.md | 治理 | 生效 |
| harness/OPEN-DECISIONS.md | 治理 | 生效 |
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
| harness/adr/0029-sqlite-write-medium-trust-anchor.md | 治理 | 生效 |
| harness/adr/0030-host-bootstrap-skill-family-eleventh.md | 治理 | 生效 |
| harness/adr/0031-iron3-information-loss-layering.md | 治理 | 生效 |
| harness/adr/0032-decision-tiering-default-delegation.md | 治理 | 生效 |
| harness/adr/0033-cross-host-meta-methodology-architecture.md | 治理 | 生效 |
| harness/bootstrap/ | 其他 | 生效 |
| harness/bootstrap/使用指引.md | 其他 | 生效 |
| harness/bootstrap/探测报告.md | 其他 | 生效 |
| harness/bootstrap/落地清单.md | 其他 | 生效 |
| harness/design/VISION.md | 设计套 | 生效 |
| harness/design/cross-host-meta-methodology/L0-vision-cross-host-meta-methodology.md | 设计套 | 生效 |
| harness/design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md | 设计套 | 生效 |
| harness/design/cross-host-meta-methodology/L2-build-batch1-2.md | 设计套 | 生效 |
| harness/design/decision-unburden/ | 设计套 | 生效 |
| harness/design/decision-unburden/L0-vision-decision-unburden.md | 设计套 | 生效 |
| harness/design/decision-unburden/L1-contract-decision-unburden.md | 设计套 | 生效 |
| harness/design/decision-unburden/research-notes.md | 设计套 | 生效 |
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
| harness/design/destructive-update/L0-vision-destructive-update.md | 设计套 | 生效 |
| harness/design/destructive-update/L1-contract-destructive-update.md | 设计套 | 生效 |
| harness/design/doctor-harness/HLD.md | 设计套 | 生效 |
| harness/design/doctor-harness/LLD.md | 设计套 | 生效 |
| harness/design/doctor-harness/VISION.md | 设计套 | 生效 |
| harness/design/external-benchmark/research-notes.md | 设计套 | 生效(external-benchmark 调研档案:三线47条+6源核实;同构互证/反方边界两节(B8/B9 采纳编排)) |
| harness/design/feature-skills-harness-consistency/HLD.md | 设计套 | 生效 |
| harness/design/feature-skills-harness-consistency/LLD.md | 设计套 | 生效 |
| harness/design/global-agents-language/L0-vision-global-agents-language.md | 设计套 | 生效 |
| harness/design/governance-history-split/CHANGELOG.md | 设计套 | 生效 |
| harness/design/governance-history-split/L0-vision-scope-acceptance.md | 设计套 | 生效 |
| harness/design/governance-history-split/L1-contract-gov-history-split.md | 设计套 | 生效 |
| harness/design/governance-history-split/migration-map_v1.md | 设计套 | 生效 |
| harness/design/hld-methodology-separation.md | 设计套 | 生效 |
| harness/design/hld_v1.md | 设计套 | 生效 |
| harness/design/hld_v2.md | 设计套 | 生效 |
| harness/design/host-bootstrap/L0-vision-host-bootstrap.md | 设计套 | 生效 |
| harness/design/host-bootstrap/L1-contract-host-bootstrap.md | 设计套 | 生效 |
| harness/design/host-bootstrap/L2-build-host-bootstrap.md | 设计套 | 生效 |
| harness/design/human-project-view/L0-vision-human-project-view.md | 设计套 | 生效 |
| harness/design/human-project-view/L1-contract-proj-overview.md | 设计套 | 生效 |
| harness/design/human-project-view/L2-build-proj-overview-phases-dod.md | 设计套 | 生效 |
| harness/design/i18n-support/L0-vision-i18n-support.md | 设计套 | 生效 |
| harness/design/i18n-support/L1-contract-en-mirror-governance.md | 设计套 | 生效 |
| harness/design/i18n-support/L2-build-i18n-phases-dod.md | 设计套 | 生效 |
| harness/design/landscape-audit_v1.md | 设计套 | 生效(一次性调研报告(2026-11-01 快照,star 数等外部事实会漂移)) |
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
| harness/design/questionnaire-readability/L0-vision-questionnaire-readability.md | 设计套 | 生效(问卷引擎可读性更新批 L0 定稿(2026-11-20 W00 全采+小波);含全部修订条文草稿(唯一措辞权威)+dogfood 形态数据 4 点) |
| harness/design/readme-revamp/L0-vision-readme-first-impression.md | 设计套 | 生效 |
| harness/design/repo/L0-vision-repo-design.md | 设计套 | 生效 |
| harness/design/repo/L1-contract-repo-architecture.md | 设计套 | 生效 |
| harness/design/repo/L2-build-repo-phases-dod.md | 设计套 | 生效 |
| harness/design/retro-questionnaire/VISION.md | 设计套 | 生效(2026-12-08 P0-1 从 skills/retro-questionnaire/docs/ 保史迁入(历史只读)) |
| harness/design/retro-questionnaire/hld_v1.md | 设计套 | 生效(2026-12-08 P0-1 从 skills/retro-questionnaire/docs/ 保史迁入(历史只读)) |
| harness/design/skill-audit/01-report-questionnaire-skills.md | 设计套 | 生效 |
| harness/design/skill-audit/02-report-impl-governance-skills.md | 设计套 | 生效 |
| harness/design/skill-audit/03-report-global-docs.md | 设计套 | 生效 |
| harness/design/skill-audit/04-root-cause-and-governance.md | 设计套 | 生效 |
| harness/design/skill-audit/05-fix-plan.md | 设计套 | 生效 |
| harness/design/skill-spec-revamp/HLD.md | 设计套 | 生效 |
| harness/design/skill-spec-revamp/LLD.md | 设计套 | 生效 |
| harness/design/skill-spec-revamp/VISION.md | 设计套 | 生效 |
| harness/design/state-sqlite/L0-vision-state-sqlite.md | 设计套 | 生效 |
| harness/design/state-sqlite/L1-contract-state-sqlite.md | 设计套 | 生效 |
| harness/questionnaires/archive/README.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-action-q-sync-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-canonical-sync-7to8-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-design-q-unverified-assumptions-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-dogfood-feedback-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-grill-niche-distinguish-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-grill-niche-doc-revisions-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-pregou-switch-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-skill-audit-fix-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-skill-audit-fix-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-skill-harness-sink-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-skill-niche-overlap-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-skills-sync-mechanism-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-testing-preflight-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/confirm-项目A-reference-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/grill-boundary-canonical-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/grill-design-q-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/grill-methodology-improvement-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/grill-skill-family-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/_misc/retro-skill-family-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/ai-autonomy/grill-ai-autonomy-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/ai-autonomy/grill-ai-autonomy-w02.md | 归档 | 已收口 |
| harness/questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L0-vision-w00-shadow.md | 归档 | 已收口 |
| harness/questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L0-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L0-vision-w01-shadow.md | 归档 | 已收口 |
| harness/questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L0-vision-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L1-contract-w00-shadow.md | 归档 | 已收口 |
| harness/questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L1-contract-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L2-build-batch1-2-w00-shadow.md | 归档 | 已收口 |
| harness/questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L2-build-batch1-2-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/cross-host-meta-methodology/grill-cross-host-meta-methodology-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/decision-unburden/ | 归档 | 生效 |
| harness/questionnaires/archive/decision-unburden/feature-decision-unburden-L0-vision-w00.md | 归档 | 生效 |
| harness/questionnaires/archive/decision-unburden/feature-decision-unburden-L0-vision-w01.md | 归档 | 生效 |
| harness/questionnaires/archive/decision-unburden/feature-decision-unburden-L1-contract-w00.md | 归档 | 生效 |
| harness/questionnaires/archive/decision-unburden/grill-decision-unburden-w01.md | 归档 | 生效 |
| harness/questionnaires/archive/designq-digital-levels/feature-designq-digital-levels-hld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/designq-digital-levels/feature-designq-digital-levels-lld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/designq-digital-levels/feature-designq-digital-levels-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/designq-digital-levels/grill-designq-digital-levels-design-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/designq-digital-levels/retro-designq-digital-levels-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/destructive-update/feature-destructive-update-L0-vision-w00.md | 归档 | 生效 |
| harness/questionnaires/archive/destructive-update/feature-destructive-update-L1-contract-w00.md | 归档 | 生效 |
| harness/questionnaires/archive/destructive-update/grill-destructive-update-w01.md | 归档 | 生效 |
| harness/questionnaires/archive/doctor-harness/feature-doctor-harness-hld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/doctor-harness/feature-doctor-harness-lld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/doctor-harness/feature-doctor-harness-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/doctor-harness/feature-doctor-harness-vision-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/doctor-harness/grill-doctor-harness-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/external-benchmark/feature-external-benchmark-L0-vision-w00-shadow.md | 归档 | 已收口(影子卷+影子答卷(一致率8/13,抓出与OD-29裁决冲突1例=影子机制有效性首证)) |
| harness/questionnaires/archive/external-benchmark/feature-external-benchmark-L0-vision-w00.md | 归档 | 已收口(external-benchmark W00(轻量单层,预勾默认开+影子首跑;status: pending→作答毕,主清单待重呈现决策)) |
| harness/questionnaires/archive/external-benchmark/retro-external-benchmark-dogfood-w01.md | 归档 | 生效 |
| harness/questionnaires/archive/global-agents-language/feature-global-agents-language-L0-vision-w00-shadow.md | 归档 | 生效 |
| harness/questionnaires/archive/global-agents-language/feature-global-agents-language-L0-vision-w00.md | 归档 | 生效 |
| harness/questionnaires/archive/global-agents-language/grill-global-agents-language-w01.md | 归档 | 已收口(2026-12-11 grill W01 10题全采/自定义Q10并入archive(A1 TODO按用途/A2全量/A3 L1·L2才加替代方案节/A4归档)) |
| harness/questionnaires/archive/governance-history-split/feature-governance-history-split-L0-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/governance-history-split/feature-governance-history-split-L0-vision-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/governance-history-split/feature-governance-history-split-L1-contract-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/governance-history-split/grill-gov-history-split-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/grill-questionnaire/grill-own-design-w01.md | 归档 | 已收口(2026-12-08 P0-1 从 skills/grill-questionnaire/docs/ 保史迁入) |
| harness/questionnaires/archive/harness-file-mgmt/grill-harness-file-mgmt-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/host-bootstrap/feature-host-bootstrap-L0-vision-w00.md | 归档 | 生效 |
| harness/questionnaires/archive/host-bootstrap/feature-host-bootstrap-L0-vision-w01.md | 归档 | 生效 |
| harness/questionnaires/archive/host-bootstrap/feature-host-bootstrap-L1-contract-w00.md | 归档 | 生效 |
| harness/questionnaires/archive/host-bootstrap/feature-host-bootstrap-L2-build-w00.md | 归档 | 生效 |
| harness/questionnaires/archive/host-bootstrap/grill-host-bootstrap-w01.md | 归档 | 生效 |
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
| harness/questionnaires/archive/questionnaire-readability/feature-questionnaire-readability-L0-vision-w00-shadow.md | 问卷 | 已收口(questionnaire-readability W00 影子卷+影子答卷(一致率 75%,3 分歧全吸收,时序第三方案胜出)) |
| harness/questionnaires/archive/questionnaire-readability/feature-questionnaire-readability-L0-vision-w00.md | 问卷 | 已收口(questionnaire-readability W00(2026-11-20 答毕处理中);表格形态首测,补充声明格式反馈=B7 首个数据点) |
| harness/questionnaires/archive/questionnaire-readability/grill-questionnaire-readability-engine-w01.md | 归档 | 已收口(2026-12-11 grill W01 10题结算入archive(引擎两件不强制/en豁免60字/影子超时兜底/同主题OD检索/日落必做/60字扫描;Q6依A1采global Q5-C)) |
| harness/questionnaires/archive/readme-revamp/feature-readme-revamp-L0-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/readme-revamp/grill-readme-revamp-l0-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/repo-design/feature-repo-design-hld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/repo-design/feature-repo-design-hld-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/repo-design/feature-repo-design-lld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/repo-design/feature-repo-design-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/repo-design/feature-repo-design-vision-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/repo-design/grill-repo-design-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/retro-questionnaire/hld-w01.md | 归档 | 已收口(2026-12-08 P0-1 从 skills/retro-questionnaire/docs/ 保史迁入) |
| harness/questionnaires/archive/retro-questionnaire/vision-w01.md | 归档 | 已收口(2026-12-08 P0-1 从 skills/retro-questionnaire/docs/ 保史迁入) |
| harness/questionnaires/archive/retro-questionnaire/vision-w02.md | 归档 | 已收口(2026-12-08 P0-1 从 skills/retro-questionnaire/docs/ 保史迁入) |
| harness/questionnaires/archive/skill-spec-revamp/feature-skill-spec-revamp-hld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/skill-spec-revamp/feature-skill-spec-revamp-hld-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/skill-spec-revamp/feature-skill-spec-revamp-lld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/skill-spec-revamp/feature-skill-spec-revamp-lld-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/skill-spec-revamp/feature-skill-spec-revamp-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/skill-spec-revamp/feature-skill-spec-revamp-vision-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/skill-spec-revamp/grill-skill-spec-revamp-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/skills-harness-consistency/feature-skills-harness-consistency-hld-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/state-sqlite/feature-state-sqlite-L0-vision-w00.md | 归档 | 生效 |
| harness/questionnaires/archive/state-sqlite/feature-state-sqlite-L0-vision-w01.md | 归档 | 生效 |
| harness/questionnaires/archive/state-sqlite/feature-state-sqlite-L1-contract-w00.md | 归档 | 生效 |
| harness/questionnaires/archive/state-sqlite/grill-state-sqlite-w01.md | 归档 | 生效 |
| harness/state/role-rules.json | 治理 | 生效 |
| harness/state/state.json | 治理 | 生效 |
| harness/state/state.md | 治理 | 生效 |
| philosophy-v7-challenge-report_2026-09-08.md | 其他 | 生效 |
| scripts/audit-check.py | 脚本 | 生效 |
| scripts/desensitize.py | 脚本 | 生效 |
| scripts/harness-check.py | 脚本 | 生效 |
| scripts/i18n-check.py | 脚本 | 生效 |
| scripts/skill-budget-check.py | 脚本 | 生效(P4a 新建 11 skill 预算与纯度门禁脚本(8 组自测通过)) |
| scripts/skills-sync-check.py | 脚本 | 生效 |
| scripts/state-check.py | 脚本 | 生效 |
| scripts/state-db.py | 脚本 | 生效 |
| skills/action-questionnaire/ACTION-DETAILS.md | 代码 | 生效 |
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
| skills/design-questionnaire/WORKFLOW-DETAILS.md | 代码 | 生效 |
| skills/doctor-harness/CHANGELOG.md | 代码 | 生效 |
| skills/doctor-harness/DESIGN.md | 代码 | 生效 |
| skills/doctor-harness/HARNESS-RULES.md | 代码 | 生效 |
| skills/doctor-harness/MIGRATION-FLOW.md | 代码 | 生效 |
| skills/doctor-harness/SKILL.md | 代码 | 生效 |
| skills/doctor-harness/scripts/harness-check.py | 代码 | 生效 |
| skills/grill-questionnaire/CHANGELOG.md | 代码 | 生效 |
| skills/grill-questionnaire/DESIGN.md | 代码 | 生效 |
| skills/grill-questionnaire/FORK-NOTES.md | 代码 | 生效 |
| skills/grill-questionnaire/GRILL-DETAILS.md | 代码 | 生效 |
| skills/grill-questionnaire/GRILL-SKELETON.md | 代码 | 生效 |
| skills/grill-questionnaire/PROCESSING-RULES.md | 代码 | 生效 |
| skills/grill-questionnaire/QUESTIONNAIRE-FORMAT.md | 代码 | 生效 |
| skills/grill-questionnaire/SKILL.md | 代码 | 生效 |
| skills/grill-with-docs/ADR-FORMAT.md | 代码 | 生效 |
| skills/grill-with-docs/CHANGELOG.md | 代码 | 生效 |
| skills/grill-with-docs/CONTEXT-FORMAT.md | 代码 | 生效 |
| skills/grill-with-docs/EXAMPLES.md | 代码 | 生效 |
| skills/grill-with-docs/OPEN-DECISIONS-FORMAT.md | 代码 | 生效 |
| skills/grill-with-docs/SKILL.md | 代码 | 生效 |
| skills/host-bootstrap/ | 代码 | 生效 |
| skills/host-bootstrap/CHANGELOG.md | 代码 | 生效 |
| skills/host-bootstrap/DESIGN.md | 代码 | 生效 |
| skills/host-bootstrap/ENTRY-TEMPLATES.md | 代码 | 生效 |
| skills/host-bootstrap/HOST-MATRIX.json | 代码 | 生效 |
| skills/host-bootstrap/SKILL.md | 代码 | 生效 |
| skills/long-running-agent/CHANGELOG.md | 代码 | 生效 |
| skills/long-running-agent/MULTI-WORKTREE.md | 代码 | 生效 |
| skills/long-running-agent/SKILL.md | 代码 | 生效 |
| skills/proj-overview/CHANGELOG.md | 代码 | 生效 |
| skills/proj-overview/DESIGN.md | 代码 | 生效 |
| skills/proj-overview/SKILL.md | 代码 | 生效 |
| skills/project-state/ | 代码 | 生效 |
| skills/project-state/CHANGELOG.md | 代码 | 生效 |
| skills/project-state/DESIGN.md | 代码 | 生效 |
| skills/project-state/FORK-NOTES.md | 代码 | 生效 |
| skills/project-state/SKILL.md | 代码 | 生效 |
| skills/project-state/scripts/state-check.py | 代码 | 生效 |
| skills/project-state/scripts/state-db.py | 代码 | 生效 |
| skills/retro-questionnaire/CHANGELOG.md | 代码 | 生效 |
| skills/retro-questionnaire/DESIGN.md | 代码 | 生效 |
| skills/retro-questionnaire/FORK-NOTES.md | 代码 | 生效 |
| skills/retro-questionnaire/PROCESSING-RULES.md | 代码 | 生效 |
| skills/retro-questionnaire/QUESTIONNAIRE-FORMAT.md | 代码 | 生效 |
| skills/retro-questionnaire/RETRO-SKELETONS.md | 代码 | 生效 |
| skills/retro-questionnaire/SKILL.md | 代码 | 生效 |
| waste/skills/grill/SKILL.md | 归档 | 已退役 |
| waste/waste.log | 治理 | 生效 |

## 演进状态树

```mermaid
flowchart TD
    MAIN["主线 mainline"] --> CROSS_HOST_META_METHODOLOGY["cross-host-meta-methodology<br/>feature · 活跃<br/>2026-12-06 至 …"]
    MAIN["主线 mainline"] --> DECISION_UNBURDEN["decision-unburden<br/>feature · 合并<br/>2026-11-04 至 2026-11-05"]
    MAIN["主线 mainline"] --> DESTRUCTIVE_UPDATE["destructive-update<br/>feature · 合并<br/>2026-11-02 至 2026-11-02"]
    MAIN["主线 mainline"] --> HOST_BOOTSTRAP["host-bootstrap<br/>feature · 合并<br/>2026-11-01 至 2026-11-02"]
    MAIN["主线 mainline"] --> PROJECT_STATE_MACHINE["project-state-machine<br/>feature · 合并<br/>2026-10-22 至 2026-10-28"]
    MAIN["主线 mainline"] --> STATE_SQLITE["state-sqlite<br/>feature · 合并<br/>2026-11-01 至 2026-11-02"]
```

| id | 类型 | 标题 | 状态 | 起止 | 链接 |
|---|---|---|---|---|---|
| cross-host-meta-methodology | feature | 跨工具元方法架构总改造——原语解耦、自包含打包、预算门禁、三档治理、双层钩子与影子交互(ADR-0033) | 活跃(主线) | 2026-12-06 至 — | [设计套](../design/cross-host-meta-methodology) · [问卷](../questionnaires/archive/cross-host-meta-methodology) · [ADR-0033](../adr/0033-cross-host-meta-methodology-architecture.md) · [TODO 块](../../TODO.md) |
| decision-unburden | feature | 决策减负——分级出题+预勾默认开+delegate 破冰与深化(OD-13/14/23/27 四联承接) | 合并 | 2026-11-04 至 2026-11-05 | [设计套](../design/decision-unburden) · [问卷](../questionnaires/archive/decision-unburden) · [ADR-0032](../adr/0032-decision-tiering-default-delegation.md) · [TODO 块](../../TODO.md) |
| destructive-update | feature | 破坏式更新/可遗忘能力(OD-29 触发⑤席位承接:三档遗忘×分对象矩阵×触发判定×流程权限) | 合并 | 2026-11-02 至 2026-11-02 | [设计套](../design/destructive-update) · [问卷](../questionnaires/archive/destructive-update) · [ADR-0031](../adr/0031-iron3-information-loss-layering.md) · [TODO 块](../../TODO.md) |
| host-bootstrap | feature | 类 Claude 工具适配·环境落地引导 skill(家族第 11 成员候选) | 合并 | 2026-11-01 至 2026-11-02 | [设计套](../design/host-bootstrap) · [问卷](../questionnaires/archive/host-bootstrap) · [ADR-0030](../adr/0030-host-bootstrap-skill-family-eleventh.md) · [TODO 块](../../TODO.md) |
| project-state-machine | feature | 项目状态机(统一状态模型 + 投影单向化,ADR-0027/0028) | 合并 | 2026-10-22 至 2026-10-28 | [设计套](../design/project-state-machine) · [问卷](../questionnaires/archive/project-state-machine) · [ADR-0027](../adr/0027-unified-state-model-projection-oneway.md) · [ADR-0028](../adr/0028-project-state-skill-family-tenth.md) · [TODO 块](../../TODO.md) |
| state-sqlite | feature | 状态机 SQLite 查询投影(只读派生·按项目规模可选采用) | 合并 | 2026-11-01 至 2026-11-02 | [设计套](../design/state-sqlite) · [问卷](../questionnaires/archive/state-sqlite) · [ADR-0029](../adr/0029-sqlite-write-medium-trust-anchor.md) · [TODO 块](../../TODO.md) |

注:各节点全轨迹与死亡快照说明见 state.json 树节点 note。

## 宿主能力档案(host)

| 宿主 | hooks | subagent | skill | 证据 |
|---|---|---|---|---|
| zcode | {'events_documented': ['SessionStart', 'UserPromptSubmit', 'PreToolUse', 'PermissionRequest', 'PostToolUse', 'PostToolUseFailure', 'Stop'], 'runner': '已生效(2026-11-01 复验:10-29 15:10 起 /tmp/zcode-stop-hook.log 出现真实 Stop 触发记录,11-01 09:36 起 PreToolUse 亦触发——宿主更新后 runner 上线;10-28 P0 实测「未生效」结论已被新事实取代)', 'has_SessionEnd': False, 'has_SubagentStop': False} | True | True | harness/design/project-state-machine/p0-hooks-evidence.md |
| claude-code | {'events': '超集(含 SessionEnd/SubagentStop/Notification/PreCompact 等,2026-10-28 官方文档核对)', 'runner': '在用(用户全局 settings.json 现配 Notification/PermissionRequest)'} | True | True | harness/design/project-state-machine/p0-hooks-evidence.md |
| unknown | 全降级:DoD 三问承载(L1 降级矩阵) | — | — | — |
