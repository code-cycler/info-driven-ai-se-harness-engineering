# grill-with-docs · CHANGELOG

> 本 skill 治理历史。本 skill 无 DESIGN.md(决策直接进 SKILL.md 规则本体与 CONTEXT/ADR/OD);无规则本体级双侧分叉(非引擎副本),故无 FORK-NOTES。追加式,只增不改。

## 2026-12-11 · 首问前内嵌 D0 问题重定义与第一性原理检视(ADR-0035)

- **变更(裁决/修订)**:[SKILL.md](SKILL.md#how-to-ask-questions) 工作流首问前新增「D0 问题重定义与第一性原理前置检视」——不默认用户初始问题定义正确,先穿透底层需求排查症状当原因或手段当目标(XY Problem),若有更值得解决的本质问题或减法解法于首问并列亮出供人拍板。
- **出处**:`grill-with-docs` 路线 B Q1 用户裁决 + [ADR-0035](../../harness/adr/0035-four-epistemic-guardrails-and-intent-routing.md)。

## 2026-12-08 · P4b 正文瘦身拆 EXAMPLES.md 与抽象短句适配(cross-host P4b / F089)

- **变更(先迁后删 · ADR-0024)**:① 将 [SKILL.md](SKILL.md)（13.11 KiB → ≤9.5 KiB）与 `description`（842 字 → ≤220 字）压缩，把单点追问示例对话与长操作细节外拆至同目录 [EXAMPLES.md](./EXAMPLES.md)，主文件保留定位铁律、绑库/通用双模式规则、de-risk 四步与按需加载条件；② 将 `CLAUDE.md` 与 `AskUserQuestion` 改写为跨宿主抽象能力短句，保持 0 违规。
- **出处**:[L1 §2.7](../../harness/design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) + [L2 P4b](../../harness/design/cross-host-meta-methodology/L2-build-batch1-2.md) + F089。

## 2026-09-27 · skill-audit 修复批(confirm-skill-audit-fix 裁决 Q3)

- **变更**:① SKILL.md File structure 双示例(单/多 context)由 `docs/adr/` + `docs/OPEN-DECISIONS.md` 统一为 harness 制(`harness/adr/` + OPEN-DECISIONS 位置按 HARNESS-RULES 第六节),消除与 ADR-FORMAT.md/L148 的双说(疑为 mattpocock 上游原文适配残留);② OPEN-DECISIONS-FORMAT 补「本仓例外见 OD-25」交叉引用。
- **原因**:2026-09-27 skill 体系全量审查([报告 02](../../harness/design/skill-audit/02-report-impl-governance-skills.md) 高-1/低-7)——规则本体内 ADR 落点两套并存。
- **影响**:SKILL/OPEN-DECISIONS-FORMAT(已双侧同步,含 en 镜像);明细 = [归档问卷处理报告](../../harness/questionnaires/archive/)。
- **出处**:问卷 confirm-skill-audit-fix-w00/w01 + [修复计划 05](../../harness/design/skill-audit/05-fix-plan.md) 批次 C。

## 2026-08-20 · P1 治理历史迁移(governance-history-split F040)

- **变更**:SKILL.md 7 处日期注记剥离(含 description)+ 头部索引行;OPEN-DECISIONS-FORMAT 1 处剥离;新建本 CHANGELOG(此前历史散在 SKILL.md 注记,现集中于此);维持无 DESIGN.md(历史迁 CHANGELOG 后不新建)。
- **原因**:ADR-0024 治理历史分离 P1。
- **影响**: SKILL.md、OPEN-DECISIONS-FORMAT.md
- **出处**: [L1 契约](../../harness/design/governance-history-split/L1-contract-gov-history-split.md) + ADR-0024

## 2026-08-19 · 通用模式新增(承载 grill 生态位)+ 边界深钻三精确化

- **变更**:① 新增通用模式(不绑库 + 零留痕纯对话),承载 grill 退役后的「通用 × 单点深钻」生态位;② 深钻精确化:可操作判别(适用三情景 + 反边界)/ 误判兜底两道(入口确认 + 中途切回)/ 零留痕边界(AI 提议 + 人拍板,替代原 grill「仅用户明确要求才写」的被动式);③ 中途相变条款(发现批量性 → 提议转 grill-Q);④ 通用模式规格深钻首用(元问题场景验证可承载)。
- **背景**:grill 退役(OD-12 观察期终止,用户显式裁决——grill 派生自 mattpocock grill-with-docs、适用场景少);grill 边界深钻四分支(认知状态三态接线/入口+中途双检测/校准闸门+题级标注双件/优化回路 OD-26)。
- **影响**: SKILL.md#模式、#中途相变、#判定
- **出处**: OD-12 + grill 边界深钻会话 + grill-boundary-canonical-w01(archive/_misc/)

## 2026-07-24 · 逃生舱机制与 questionnaire 家族对齐

- **变更**:双向门逃生舱改「采用推荐项 + 仍进 OD 标注 provisional」(信息不丢失;与 design-Q D22 / grill-Q D23 同批对齐)。
- **出处**: design-Q dogfood W01 补充声明(家族三方同步)
