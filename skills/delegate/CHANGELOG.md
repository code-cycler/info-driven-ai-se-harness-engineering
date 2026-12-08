# delegate · CHANGELOG

> 本 skill 治理历史。本 skill 不复用问卷引擎,无规则本体级分叉,故无 FORK-NOTES。追加式,只增不改。

## 2026-12-08 · 跨宿主抽象短句与顶部文卷索引接入(cross-host P4b / F089)

- **变更(先迁后删 · ADR-0024)**:① [SKILL.md](SKILL.md) 压缩 `description` 至 ≤220 字、顶部新增 5 行「文卷速查索引」节(`delegation-template.md` / 禁区判据 / 放权面板 / 日志路径 / 按治理档位裁剪)、将 `CLAUDE.md` 与 `AskUserQuestion` 改写为跨宿主抽象能力短句;② [templates/delegation-template.md](templates/delegation-template.md) L40 的 `AskUserQuestion` 改写为抽象提问能力短句。
- **原因**:`cross-host-meta-methodology` L2 P4b + 在途小批「delegate 文卷索引」落盘。
- **出处**:[L1 §2.7/§四](../../harness/design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) + [L2 P4b](../../harness/design/cross-host-meta-methodology/L2-build-batch1-2.md) + F089。

## 2026-11-05 · 建议升级改记账 + 放权面板双轨 + defer_counters 豁免(decision-unburden F076)

- **变更**:①§2 建议升级从「即时向人提议」改为**记账不打断**(delegation.md「待放权清单」节追加,自然停点处理);②新增 §3.5 放权面板双轨(≥4 项批量面板复用 W00 preview 形态三态:整包确认/逐条挑出/整包否决;≤3 项 AskUserQuestion 快问;触发点 = retro/任务结束/层闸门);③铁律 5 补 defer_counters 机器可写豁免(R4:事件计数语义非清单变更,人可手改归零);④§2 白名单自主执行补 commit 措辞类词表自查义务(R8②:命中即转人审,commit message 是脱敏扫描盲区);⑤文件约定表补 defer_counters 与待放权清单;⑥模板 frontmatter 补 `defer_counters: {}` + 新增「待放权清单」节(schema 同步);⑦本仓首实例落位:项目根 delegation.md(D1–D3 strict,人审四裁决定稿激活)+ delegation-log.md。
- **原因**:decision-unburden 全链(L0 验收 5 + L1 §M2-1–§M2-4;OD-23 首实例;R4/R8/R10 压测修订)。
- **出处**: [L1-contract](../../harness/design/decision-unburden/L1-contract-decision-unburden.md) / [ADR-0032](../../harness/adr/0032-decision-tiering-default-delegation.md) / feature F076

## 2026-09-27 · skill-audit 修复批(confirm-skill-audit-fix 裁决)

- **变更**:① 反馈回路落点「『决策下放』OD 条目」悬空引用改显式「OD-23(delegate pilot 与可控性验证)」×6 处(SKILL ×2/DESIGN ×3/本文件 ×1)——核实结论:skill 本体出自宿主项目 grill-questionnaire 压测(2026-07-25),OD-23 出自 grill-philosophy-v7-w02 Q5/Q6,两条来源各自成立,OD-23 侧已补注;② delegation-template Changelog 示例「D1–D5」→「D1–D7」(与白名单实数一致);③ SKILL 引号错配修复。
- **原因**:2026-09-27 skill 体系全量审查([报告 02](../../harness/design/skill-audit/02-report-impl-governance-skills.md) 中-3/低-1/低-2);按名解析不到的 OD 引用。
- **影响**:SKILL/DESIGN/templates(已双侧同步);明细 = [归档问卷处理报告](../../harness/questionnaires/archive/)。
- **出处**:问卷 confirm-skill-audit-fix-w00/w01 + [修复计划 05](../../harness/design/skill-audit/05-fix-plan.md) 批次 C + A13 核实结论。

## 2026-08-20 · P1 治理历史迁移(governance-history-split F040)

- **变更**:SKILL.md 4 处日期剥离(来源行/preview 迁移节压缩为现行规则/full 模式出处/实测条款)+ 头部索引行;DESIGN.md 表内日期剥为 round 出处、round 1 详录压缩、漂移声明历史更新条迁本 CHANGELOG。
- **原因**:ADR-0024 治理历史分离 P1。
- **影响**: SKILL.md、DESIGN.md
- **出处**: [L1 契约](../../harness/design/governance-history-split/L1-contract-gov-history-split.md) + ADR-0024

## 2026-08-01 · full 模式 + 实测条款(grill-Q ai-autonomy 压测)

- **变更**:① `mode: full` 全权模式(delegation.md 开关,白名单语义反转排除集;供「AI 全权自治」双轨对照 OD-13 使用;底线与留痕不变);② 实测条款新纪律:「AI 先实测(只读)可自主执行;实测后的决策归类仍交人,或归入 full 排除集」——解决「AI 先实测再判定」与「AI 无自分类权」的张力;③ delegation-template.md 加 mode 字段。
- **出处**: grill-Q ai-autonomy W01/W02(archive/ai-autonomy/)+ OD-13

## 2026-07-27 · dogfood round 2(项目B 实现期)

- **变更**:G11(D7 工程判断作模板候选行默认 disabled——项目B D7 stage0 单点未偏离但无留痕证据、无边界事件;待 round 3 定性)+ G12(log 存在性检查机制:init 同创空 log + 回顾检查条数,零条目须显式说明——项目B「规范完好、执行失效」实证);G6 注同步为 W00 语义(round 1 漂移声明描述的旧版 preview 已过时)。
- **出处**: 项目B dogfood round 2(宿主项目归档)

## 2026-07-25 · 创建 + dogfood round 1(项目C 设计期)

- **变更**:① 创建:宿主项目 grill-questionnaire W01 压测用户提案「下放部分简单决策权给 AI」的产物——G1–G5(白名单机制/治理文件与日志分离/项目根位置/双层收回/禁区优先);② round 1 关键发现:delegation-log 0 条(根因 = 决策面错位:设计期判断在问卷作答,白名单覆盖实现期,尚未被真正测试)/「触发流程不确定」属实(design-Q 0 处 delegate 引用 → G9 契约化 + G10 放权时机定 vision 闸门)/preview 全程零触发(→ G6 superseded,迁移为 design-Q 强制步骤)/design-Q 缺环境现实验证步骤(→ design-Q 增补);③ 下轮度量四项(判断轮次数/preview 预答率/log 条数/逃生舱使用率)。
- **出处**: 宿主项目归档问卷 + OD-23(delegate pilot 与可控性验证)
