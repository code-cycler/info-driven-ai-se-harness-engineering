# PROJECT-OVERVIEW · 人读派生视图(认读第一入口)

> ⏱ **生成时间**:2026-10-28 · 📌 **以源文件为准,本文件为派生视图;认读第一入口——人重载上下文从此开始**(只读派生,不新增权威源;发布/删除/花钱/脱敏等单向门决策前必回源文件核对)。生成触发 = project-state-machine P6 收口;**本版起状态快照取数源 = 项目状态机**(原 TODO 头部直引,2026-10-28 P4 修订,ADR-0026 注记在案)。
>
> **信息源清单**(按段分列,分级读取):
> - 结构类·全读:[README.md](README.md) / [CLAUDE.md](CLAUDE.md) / 目录树(ls 实测)
> - 治理类·全量条目读:[harness/adr/](harness/adr/) 28 份(标题+状态)/ [docs/OPEN-DECISIONS.md](harness/OPEN-DECISIONS.md) 33 条(标题+状态字段直读)
> - 状态类·状态机取数:[harness/state/state.json](harness/state/state.json)(meta + 树,首次自此取数)/ [harness/STATUS-LOG.md](harness/STATUS-LOG.md) 顶部 / [CHANGELOG.md](CHANGELOG.md) 近 3 条 / git log 近 6
> - 关键选读:[project-state-machine 设计套 + 归档问卷](harness/questionnaires/archive/project-state-machine/)(本次主线)/ [ADR-0027](harness/adr/0027-unified-state-model-projection-oneway.md) / [ADR-0028](harness/adr/0028-project-state-skill-family-tenth.md)

## ① 项目定位

面向个人开发者的 AI native 开发方法论 + 可直接运行的类 Claude 工具 skill 执行体(**10 skill**,project-state 2026-10-28 入库);双支柱 = **以信息为核心 × 驾驭工程(AI × 软件工程)**,相乘缺一为零。**一句话(salient)**:AI 返工的根子是信息断层;把信息管起来——对齐、沉淀、绝不丢失——返工消失,纪律变便宜。本仓库为唯一规范源(ADR-0001),双 License 分区(方法论文字 CC-BY 4.0 / skill 与脚本 MIT,ADR-0002)。

## ② 导读(三档读法)

- **3 分钟恢复**:① → ⑥ → ⑤(定位 → 当前状态快照 → 决策脉络);⑥ 附状态机指针可深钻。
- **15 分钟框架**:①–④ 通读,④ 的 ADR/OD 全量表浏览(治理资产全景)。
- **检索**:⑧ → ⑦(「我想找 X → 去 Y」+ DFS 深链),配 ③ 图旁索引表。

## ③ 结构全景

```mermaid
flowchart TD
    R["仓库根"] --> DOC["入口与状态面<br/>README/CLAUDE/AGENTS/TODO/CHANGELOG"]
    R --> MET["docs/methodology/ 三块<br/>v5 · philosophy_v7 · practical_v1"]
    R --> SK["skills/ 10 个 skill<br/>5 环节闭环 + 横切"]
    R --> HAR["harness/ 治理区"]
    HAR --> DES["design/ 设计套 ×20 feature"]
    HAR --> QN["questionnaires/ 问卷<br/>(archive 按 feature 归档)"]
    HAR --> ADR2["adr/ ×28"]
    HAR --> ST["state/ 状态机主档<br/>state.json + state.md + role-rules"]
    R --> SCR["scripts/ 六门校验脚本"]
    R --> EN["en/ 英文镜像树"]
```

| 区块 | 路径 | 一句话 |
|---|---|---|
| 方法论 canonical | `docs/methodology/` | 方法(v5)/ 哲学(v7)/ 实操(v1)三块,规范优先级最高层 |
| skill 执行体 | `skills/` | 10 个 skill;双侧同步(项目侧全量 / 全局侧分发洁净形态) |
| 治理区 | `harness/` | design + questionnaires + adr + state + STATUS-LOG;布局权威 = HARNESS-RULES |
| 项目状态机 | `harness/state/` | state.json 机读主档(AI 读事实源)+ state.md 人读派生 + role-rules.json(人可改) |
| 校验脚本 | `scripts/` | 六门:desensitize / skills-sync-check / i18n-check / harness-check / audit-check / state-check |
| 英文镜像 | `en/` | TRANSLATABLE 承诺集(i18n-check 门),zh 为 canonical |

## ④ 治理文件 summary

> ⚠️ 以源文件为准,禁止按过期 summary 做单向门决策。表行数 = 源条目实数(28 / 33,生成时实测)。

**ADR(28 条,标题 = 一句话决策摘要,禁跨节综合)**:

| # | 决策摘要 | 状态 |
|---|---|---|
| [0001](harness/adr/0001-source-of-truth.md) | 本仓库是方法论与 skill 的唯一 source of truth | accepted |
| [0002](harness/adr/0002-license-choice.md) | License 混合协议:文字 CC-BY 4.0 / skill MIT | accepted |
| [0003](harness/adr/0003-release-form.md) | 发布形态 = 独立完整仓库(文章 + skill + 脱敏示例) | accepted |
| [0004](harness/adr/0004-methodology-v3-hallucination-thesis.md) | v3 补全「对抗 AI 幻觉式决策」为第一支柱机制层 | accepted |
| [0005](harness/adr/0005-pillar-standard-wording.md) | 第一支柱标准措辞句四处锁定 + 定义/完整版拆分 | accepted |
| [0006](harness/adr/0006-v3-chapter-restructure.md) | v3 章节彻底重排(推翻 HLD#1 保编号) | accepted |
| [0007](harness/adr/0007-methodology-three-way-split.md) | 方法论/哲学/实操三块拆分 | accepted |
| [0008](harness/adr/0008-methodology-v4-thesis-revision.md) | v4 立论重构(受众收窄 + 双支柱对称) | accepted |
| [0009](harness/adr/0009-repo-entry-and-spec-priority.md) | 仓库入口与规范优先级(三区模型) | accepted |
| [0010](harness/adr/0010-term-governance-strategy.md) | 术语治理策略(折中审计 + 新词三条件门槛) | accepted |
| [0011](harness/adr/0011-abandon-plan-r-hardcode-harness.md) | 放弃方案 R,回归硬编码 `harness/` | accepted |
| [0012](harness/adr/0012-harness-layering-rule.md) | harness 分层规则(平铺 vs 按 feature 聚合) | accepted |
| [0013](harness/adr/0013-harness-layering-migration.md) | harness 分层迁移执行决策 | accepted |
| [0014](harness/adr/0014-discipline-mapping-strategy.md) | 学科挂接策略(分层 + 机制判据) | accepted |
| [0015](harness/adr/0015-deblackbox-anchor.md) | 去黑盒作第五学科视角独立锚点 | accepted |
| [0016](harness/adr/0016-method-claim-assurance-contract.md) | 核心方法主张的验证与变更合同 | accepted |
| [0017](harness/adr/0017-philosophy-section-compatibility.md) | 哲学章节连续化与历史引用兼容 | accepted |
| [0018](harness/adr/0018-canonical-dual-challenge-governance.md) | 哲学/方法论双文件交叉挑战治理 | accepted |
| [0019](harness/adr/0019-methodology-nonnegotiable-guardrails.md) | 方法论不可裁剪治理核心 | accepted |
| [0020](harness/adr/0020-cross-skill-minimum-governance-contract.md) | 跨 skill 最小治理契约 | accepted |
| [0021](harness/adr/0021-design-implementation-deviation-governance.md) | 设计与实现偏差治理 | accepted |
| [0022](harness/adr/0022-design-questionnaire-digital-levels.md) | design-Q 数字层级制(LN)改造 | accepted |
| [0023](harness/adr/0023-skill-md-layered-slimming.md) | SKILL.md 精简分层与教训升格机制 | accepted |
| [0024](harness/adr/0024-governance-history-split-dual-form.md) | 治理历史分离与双侧形态分工 | accepted |
| [0025](harness/adr/0025-english-mirror-drift-governance-integration.md) | 英文镜像与漂移治理接轨协议 | accepted |
| [0026](harness/adr/0026-proj-overview-derived-view-route.md) | proj-overview 视图派生路线(本文件的路线本体) | accepted |
| [0027](harness/adr/0027-unified-state-model-projection-oneway.md) | 统一状态模型与投影单向化(project-state-machine) | accepted |
| [0028](harness/adr/0028-project-state-skill-family-tenth.md) | 第 10 个 skill(project-state)入库与四邻边界 | accepted |

**OPEN-DECISIONS(33 条,状态直读源字段,禁 AI 归纳)**:

| # | 主题 | 状态 |
|---|---|---|
| [OD-1](harness/OPEN-DECISIONS.md) | 脱敏发布门槛(单向门) | open |
| OD-2 | 「方法论可迁移到通用工具」未验证假设 | open |
| OD-3 | 维护承诺对冲(单向门) | open |
| OD-4 | 方法论文章的母本同步 | open |
| OD-5 | ADR / OD 落地 | 已收口 |
| OD-6 | 差异化主张待市场验证 | open |
| OD-7 | 早期未脱敏副本暴露面 | open |
| OD-8 | skill 引擎副本的开源呈现 | 已收口 |
| OD-9 | 仓库名 | 已收口 |
| OD-10 | 分发洁净 vs dogfood 期保留 | 观察中 |
| OD-11 | 第 4 份问卷引擎副本分叉治理 | 已收口 |
| OD-12 | grill(通用零留痕)处置 | 已收口 |
| OD-13 | AI 双轨对照 pilot 立项 | 已收口 |
| OD-14 | design-Q 默认勾选试点 | 已收口 |
| OD-15 | doctor-for-harness skill | 已收口 |
| OD-16 | harness 分层可选档重访 | 观察中 |
| OD-17 | doctor-harness 使用率验证 | 观察中 |
| OD-18 | 学科挂接完整性回顾触发 | 观察中 |
| OD-19 | 形式化 V&V 缺口 | open |
| OD-20 | 核心文档分层深度 | 观察中 |
| OD-21 | 哲学/方法论双文件治理焦点 | 已收口 |
| OD-22 | skill 生态位与命名路由表 | 观察中 |
| OD-23 | delegate pilot 可控性验证 | 观察中 |
| OD-24 | skill 双副本实验策略 | 已收口 |
| OD-25 | 治理文件布局 vs HARNESS-RULES §六 | 观察中 |
| OD-26 | grill-Q 质量数据管道形态 | 观察中 |
| OD-27 | design-Q 问卷粒度残余张力 | 观察中 |
| OD-28 | design-Q 规格修订自检清单 | 观察中 |
| OD-29 | 信息生命周期只增(遗忘缺口;第⑤条重访在位) | open |
| OD-30 | 家族计数/主线状态多写收敛(2026-10-28 被 project-state-machine 吸收) | 已收口 |
| OD-31 | 跨会话强制收口闸门(2026-10-28 被 project-state-machine 吸收) | 已收口 |
| OD-32 | AI 生成文件文字可读性治理 | open |
| OD-33 | 冷读者/冷 AI 验证试点 | 已收口 |

**状态追踪件**:TODO.md 头部 = 状态机投影区(psm 围栏);STATUS-LOG = 内部状态史(倒序);CHANGELOG = 对外可感知变更唯一记录;`harness/state/state.json` = 机器状态唯一事实源。

## ⑤ 决策脉络(关键节点)

2026-07 建仓定名(双支柱)→ 08-05 v3 反幻觉机制层 → 08-07 放弃配置化回归硬编码(ADR-0011)→ 08-14 哲学 v7 + 治理连批(ADR-0016–0021)→ 08-19 grill 退役(家族 9→8)→ 08-20 治理历史分离(ADR-0024)→ 08-23 英文镜像轴(ADR-0025)→ 09-25 proj-overview 入库(家族 8→9,ADR-0026)→ 09-27 skill 体系全量审查(41 条)→ 10-18 howtospeak 双波压测(README 承诺式)→ **10-22 至 10-28 project-state-machine 全链(design-Q 三层 + grill R1–R9 + 实现期 P0–P6 单会话:ADR-0027/0028,家族 9→10,状态机 + 投影 + 四断言 + 312 实体全量)**。

## ⑥ 当前状态快照(取数源 = 项目状态机 state.json,AI 不新增判断)

- **当前状态**(meta.status_line 直引转述):方法论双 canonical(v5/v7)+ 10 skill(project-state 入库,ADR-0028);project-state-machine 全链收口(F053–F059:P0 hooks 实测回退 / P1 自举 / P2 四断言 / P3 投影 / P4 五件集成 / P5 本体入库 + 家族 9→10 / P6 dogfood 收口;312 实体全量登记,batch-scan 毕)——历史状态时间线见 harness/STATUS-LOG.md
- **下一步**(meta.next 直引):主线待定(候选:类 Claude 工具适配 feature / 失忆测试人判 / howtospeak W02 执行包 / W02-Q9 立项评估);其余待办:CONTRIBUTING / git author / 术语审计 B 方案 / OD-29 信息衰减轻量切片
- **状态树**:project-state-machine(feature,**已合并**,2026-10-22 至 2026-10-28,唯一节点);全量机器状态见 `harness/state/state.json`(人读见 `harness/state/state.md`)。
- **数据源声明**:本节自 2026-10-28 起从项目状态机取数(原 TODO 头部直引;TODO 头部现为状态机投影区,两源等价且断言①兜底)。

## ⑦ DFS 深链

```mermaid
flowchart TD
    A["project-state-machine 全链<br/>(2026-10-22 至 10-28)"] --> B["design-Q 三层设计套<br/>+ grill 压测 R1–R9 回灌"]
    B --> C["ADR-0027 统一状态模型<br/>ADR-0028 第 10 skill"]
    C --> D["P1 自举 state.json<br/>→ P6 全量 312 实体"]
    D --> E["P3 投影两处 psm 围栏<br/>P2 state-check 四断言"]
    E --> F["P5 家族 9→10 联动<br/>OD-30/31 收口"]
```

挂账链:OD-29 信息生命周期只增(遗忘机制待哲学级 feature,第⑤条触发在位)→ OD-32 可读性治理(W02 执行包待跑)→ OD-19 形式化 V&V 缺口(长期 open)。

## ⑧ 检索索引(「我想找 X → 去 Y」)

| 我想找 | 去 |
|---|---|
| 当前项目状态 | `harness/state/state.md`(人读)或本页 ⑥ |
| 为什么这样设计(已决) | `harness/adr/` 逐条;未决项 `docs/OPEN-DECISIONS.md` |
| 某决策当时怎么问出来的 | `harness/questionnaires/archive/<feature>/`(尾部附处理报告全文) |
| skill 怎么用 / 触发词 | 各 `skills/<name>/SKILL.md` frontmatter |
| 仓库文件怎么组织 | `skills/doctor-harness/HARNESS-RULES.md` |
| 提交前要跑什么 | 六门:脱敏 / skills-sync / i18n / harness-check / audit / state-check |
| 状态机怎么更新 | `skills/project-state/SKILL.md`(CRUD 原语 + 投影协议);或对话说「状态机更新」 |
| 对外发布了什么 | 根 `CHANGELOG.md`(倒序) |
| 方法论正文 | `docs/methodology/` 三块(优先级:方法论 > ADR > CONTEXT > skill 规格 > 实操) |
