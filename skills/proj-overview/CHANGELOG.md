# CHANGELOG · proj-overview

> 治理历史（仅项目侧持有，ADR-0024 历史层）；全局侧为分发洁净形态（仅 SKILL.md）。

## 2026-12-17 · 人机双上下文分治：`.md` 快速入门与 `.html` 全字典分家 + 五项指纹([ADR-0037](../../harness/adr/0037-human-context-ergonomics-and-overview-split.md))
- **变更**:改写 [SKILL.md](SKILL.md) 将 `.md` 收敛为 5 分钟极简快速入门（禁长表与静态下一步）、`.html` 定位全覆盖离线字典（跨全页命中徽章、打字不自动跳页、四意图对齐），并写入跨仓通用五项明文保鲜指纹（禁硬编码仓内私有脚本名）。
- **出处**:2026-12-14 失忆测试实证与 `human-context-ergonomics` L0/L1 设计定稿；经 `en/` 回译并同步四宿主。

## 2026-12-11 · v3 架构级重构:双格式无上限、真分层 BFS/机制穿透 DFS 与有源提炼(ADR-0034)

- **变更(裁决/修订)**:① 废除每图 30 节点、3–5 条链、12 张图、15 行叙述等全部人为数字上限,改为按项目真实架构复杂度自然展开;② 纠偏 BFS 为系统抽象层级与同层子系统横向依赖拓扑,纠偏 DFS 为端到端运行机制穿透链(业务流/权限流/状态校验流/当前阻塞树);③ 将「只抄首句、禁跨节综合」升级为「有源结构化提炼(必锚源文件、禁无源脑补)」,用 `<details>` 渐进折叠承载 ADR 冲突权衡三要素与活体 OD 触发条件;④ 启用项目根 `PROJECT-OVERVIEW.md` + 自包含离线交互看板 `PROJECT-OVERVIEW.html` 双格式同批生成入库,接入阶段收口与 ADR/模块增减里程碑保鲜。
- **影响**:[SKILL.md](SKILL.md) 全文 / [DESIGN.md](DESIGN.md#v3-重大重构2026-12-11adr-0034)。
- **出处**:`grill-with-docs` 路线 A 深钻 Q1–Q5 用户显式裁决(`1+3，但是不设具体数量上限` + 双件入库扩扫 `.html` 脱敏) + [ADR-0034](../../harness/adr/0034-dual-modality-info-architecture-and-overview-v3.md)。

## 2026-12-08 · 跨宿主纯度迁移与三档治理提示(cross-host P4b / F089)

- **变更(先迁后删 · ADR-0024)**:自 [SKILL.md](SKILL.md) 剥离历史日期(`2026-09-26`/`2026-10-28`)与 `CLAUDE.md`/`AskUserQuestion` 硬编码（历史时间线均留存于本 CHANGELOG 既有条目），压缩 `description` 至 ≤220 字，接入三档治理裁剪提示（轻量跳过 / 标准按需 / 严格合并收口强制提醒刷新）。
- **出处**:[L1 §2.7–§2.8](../../harness/design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) + [L2 P4b](../../harness/design/cross-host-meta-methodology/L2-build-batch1-2.md) + F089。

## 2026-09-27 · skill-audit 修复批(仅历史条目笔误,无规则本体变更)

- 历史条目笔误修正:「问卷五份归档」→「问卷 4 份」(实测归档 4 份)。规则本体本次未改;全局侧错位写入 DESIGN.md 的外部项目生成留痕已抢救迁移至全局侧 DOGFOOD-LOG.md 并删除该错位文件(详见 [归档问卷处理报告](../../harness/questionnaires/archive/))。
- 出处:[修复计划 05](../../harness/design/skill-audit/05-fix-plan.md) 批次 C(C14)+ 主会话收尾发现。

## 2026-09-26 · v2 规格升级(认读第一入口 + summary 职责)

- 来源:proj-overview-v2 feature(design-Q L0+L1 两层 + grill-Q 九题压测闭环,设计套 [proj-overview-v2/](../../harness/design/proj-overview-v2/);问卷 4 份归档 [proj-overview-v2/](../../harness/questionnaires/archive/proj-overview-v2/))。
- SKILL.md 五处修订(图方向全 TD / summary 规格(ADR 摘要取材约束 + OD 状态直读)/ 行数条款替换(派生性质即约束 + 分型自检)/ 导读三档 / description 认读第一入口),54 行守 <100;en 镜像回译 + 双侧同步。
- DESIGN.md 加「v2 修订」节(裁决摘要 + dogfood 反馈模板三问);ADR-0026 版本内修订注记;产物八段式重生成(230 行)。
- 同日落点修订:产物移至项目根 `PROJECT-OVERVIEW.md`(用户裁决,认读第一入口可发现性;HARNESS-RULES §六同步;链接重算断链 0)。

## 2026-09-25 · F049/P0 入库

- 首版入库：SKILL.md（< 100 行唯一规格载体）+ DESIGN.md（设计指针 + 裁决摘要）+ CHANGELOG.md（本文件）。
- 来源：human-project-view feature 设计套（design-Q 三层 + grill-Q 压测修订，[ADR-0026](../../harness/adr/0026-proj-overview-derived-view-route.md)）；实现 = long-running F049/P0。
- 全局侧同步：`~/.claude/skills/proj-overview/SKILL.md`（分发洁净，仅 SKILL.md）。
