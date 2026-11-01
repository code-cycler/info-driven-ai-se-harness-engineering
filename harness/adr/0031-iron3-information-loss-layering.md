# ADR-0031: 铁律 3「原始信息不丢失」语义分层——决策与理由永不丢,载体可退役

- 状态:accepted(2026-11-02,destructive-update design-Q L1-W00 #16 人显式勾选)
- 决策日期:2026-11-02

## 背景

铁律 3 自建仓起为绝对表述:「原始信息不丢失——已用问卷 `archive/`(只移不删);废弃文件归 `waste/` 不直接删除」。OD-29(2026-09-25 深钻)实证该表述使体系**只能单向膨胀**:方法论 §二信息生命周期止于「回溯」环节、329 实体 lifecycle 仅用「生效 / 已收口」两值(`已退役` 枚举规格在而零使用)、`waste/` 台账仅 1 条(grill 退役)、harness 20,179 行 md 单向增长。用户维护实感:重复功能(OD-8 引擎四副本 / OD-20 三文件双写 / OD-22 生态位重叠)只能增量补说明,无合法破坏整合路径。OD-29 重访触发⑤预设本 feature 席位,L0 定稿(2026-11-02,W00 21/21 全采)确立三原则。

## 决策

1. **铁律 3 由绝对表述改为分层表述**:**决策与理由永不丢**(每处破坏必须留可回溯的最小记录:台账条目 / ADR / 提交说明);**信息载体本体**(文字 / 文件)可按分对象矩阵策略降级、折叠、退役。铁律真正承重的是决策可追溯链(铁律 4「先验证再写」与问卷「唯一事实源」所依赖者),不是载体的物理永存。
2. **三档遗忘语义**(全局,不分对象):软遗忘(标记过期 / 降权 / 折叠,可逆)/ 硬遗忘(移出活文档区 + git 与退役台账留底,push 后单向)/ 彻底遗忘(连 git 历史也清,仅限脱敏 / 安全场景)。
3. **不可破坏清单(负空间)**:当前 canonical 正文 / ADR 的决策与理由 / 用户作答原文(问卷)/ 脱敏映射表,**永不硬遗忘**。
4. **AI 权限边界**:硬遗忘及以上 AI 永不自主执行(对齐 delegate 禁区 + ADR-0019);软遗忘 AI 可提议、人拍板。
5. 载体分工:分对象矩阵格值 / 断言⑥ / waste.log 六字段 / 阈值数字等契约细节归 [L1-contract](../design/destructive-update/L1-contract-destructive-update.md)(本 ADR 只锁定语义与原则,不重复格值——单点事实)。

## 替代方案(被否决)

- **维持绝对表述**:单向膨胀无解(OD-29 实证链),且「归 waste/ 不删除」在实践中等于永不退役(waste/ 仅 1 条使用)。
- **载体也永不退役(仅靠 git 历史兜底)**:git 可找回 ≠ 活文档区可读;AI 与人的有效上下文被过期内容持续占用,「可回溯」退化为「可考古」。
- **无差别允许删除**:切断决策可追溯链,违背铁律 4 与问卷「唯一事实源」;误伤风险无防线。

## 后果

- (+) 重复功能获得合法破坏整合路径(grill 退役先例从孤例升格为规程);活文档区可瘦身;采用者获得信息衰减治理主张(canonical)。
- (+) `retire` 原语(状态机既有占位)获得启用语义;断言⑥使退役操作受机械校验(对抗台账遗漏)。
- (−) 采用者需理解「什么能删什么不能」——边界重述必须同步进 CONTEXT 术语层与 CLAUDE.md,措辞经 canonical 审查(风险①对策)。
- (−) 破坏操作存在误伤风险——三重防线(三分级判定 + 不可破坏清单 + 回退路径必写)为义务性配套,不可裁剪。
- (−) 与既有绝对表述的文献(方法论 §二「归档只移不删,信息永不丢失」句 / CLAUDE.md 铁律 3)需同批修订,过渡期表述冲突由规范优先级裁决(冲突必显式说明)。

## 关联

- 来源:destructive-update [L0](../design/destructive-update/L0-vision-destructive-update.md) / [L1](../design/destructive-update/L1-contract-destructive-update.md) + [L1-W00](../questionnaires/archive/destructive-update/feature-destructive-update-L1-contract-w00.md) #16。
- 相关:[OD-29](../../docs/OPEN-DECISIONS.md)(触发⑤席位,收口条件挂本 feature 验收)、[ADR-0019](0019-methodology-nonnegotiable-guardrails.md)(单向门先停并留痕 + 人承担判断)、[ADR-0027](0027-unified-state-model-projection-oneway.md)(状态机 lifecycle 枚举承载)、[ADR-0029](0029-sqlite-write-medium-trust-anchor.md)(db 轨边界——台账不入 db 的选型依据)、[OD-1](../../docs/OPEN-DECISIONS.md)(彻底遗忘档的唯一场景)、[OD-12](../../docs/OPEN-DECISIONS.md)(grill 退役先例)。
