---
mode: feature
wave: 0
stage: L0-vision
created: 2026-12-14
status: archived
---

# 问卷 L0-vision W00-shadow · 独立反方评审版

> **致独立反方评审（有据红队）**：本卷已剥离出题方预勾、★ 推荐与推荐理由，仅保留各决策点语义锚点与来源出处。请先假设主清单隐含的改造方案存在过度设计或更简替代，凭仓内真实文件/代码证据逐条给出独立立场（可否决、可合并、可提更简解）及整体遗漏盲点；严禁无据为反而反。

## 主清单决策点（待独立立场评估）

1. **正典对称建模**（影响：方法论与哲学两份 canonical 文档）：是否需要在 `methodology_v5` 与 `philosophy_v7` 补入「人脑短上下文与低带宽」对称模型？〔哲学 §五 / 方法论 §二 / CONTEXT.md〕
2. **11 个 skill 的前后台分层与低频成员处置**（影响：`OD-22`、`OD-17` 与 skill 生态位路由表）：如何处理人前可见入口与 `grill-with-docs` 等低频 skill（保留、降格退隐还是合并/退役）？〔OD-22 / OD-17 / methodology_v5 §3.3.1〕
3. **目标与受众定位**：本轮重构以「人脑短工作记忆（`4±1` 组块）、低带宽、易遗忘」为一等硬约束，服务个人开发者跨宿主恢复与日常操作。〔2026-12-14 失忆测试反馈〕
4. **掌控总览（`proj-overview`）信息分层结构**：如何重新切分 `PROJECT-OVERVIEW.md` 与 `.html` 中「3 分钟驾驶舱」与「`36` 份 ADR / `20` 条 OD 全量检索区」的承载关系？〔ADR-0034 / Q3·Q5 实测〕
5. **分流判据调整（`action-Q` vs `design-Q`）**：是否取消面向人的「按修改文件数量」分流判据，与 AI 出题侧「跨文件联动 `≥5` 处」分级彻底拆开？〔Q4 反馈 / CLAUDE.md / QUESTIONNAIRE-FORMAT.md〕
6. **意图分类统一与 `BFS` 拓扑纠偏**：是否消除 `README`（4 类）与 `PROJECT-OVERVIEW`（6 类）分类冲突，并消除 `L1` 四域（`SUB1–4`）横向箭头引起的层级错觉？〔README / PROJECT-OVERVIEW.md〕
7. **范围不做什么（边界止损）**：是否冻结 `state.db` 底层重写，不新增第四本正文，不无限期推迟 `Antigravity` 与 `ZCode` 真实仓批次 4 实战？〔state-sqlite / TODO.md〕
8. **验收标准**：隔期失忆复测耗时 `≤15 分钟` 与 `Q5` 决策定位过关、无未解缩写、非 ADR 总览保鲜告警生效、`gate.py check` 全绿，是否充分且可测？〔TODO.md / audit-check.py〕
9. **复杂度对冲与 `kill` 叫停出口**：所列减法对冲项与任意闸门可叫停机制，是否真能防止本轮改造产生新的规则膨胀或半途废墟？〔philosophy_v7 §五 / OD-35〕

## 批量区要点（待独立立场评估）

- **B1** 总览保鲜检测范围调整（`scripts/audit-check.py` 检查非 ADR 演进时点）。〔audit-check.py〕
- **B2** HTML 交互看板跳转与默认折叠交互细节（`PROJECT-OVERVIEW.html`）。〔PROJECT-OVERVIEW.html〕
- **B3** 与 `Antigravity` + `ZCode` 真实靶仓（`CHMM` 批次 4）的推进衔接节奏。〔TODO.md〕
- **B4** 对外英文镜像同步范围维持 `ADR-0036` 既有收窄白名单不变。〔ADR-0036〕
