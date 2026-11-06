# 决策下放日志(可审计队列 · 本仓)

> 每例 AI 自主决策一条,立即写入;只增不改;人随时可查,任务结束/retro 汇总回顾。
> 治理文件见 [delegation.md](./delegation.md);该文件不存在或 `enabled: false` 时本日志不应新增条目。
>
> **push 前语义人审(decision-unburden R8①)**:本日志全文纳入 push 前语义人审范围——与 commit message 同为脱敏扫描盲区(OD-1)的补偿防线;发布 DoD 增补两条之一。
> **条目义务(R8②)**:涉 commit 类(D1)的条目,其「决定」列不得复述脱敏映射词表内容;AI 写 commit 前自查词表,命中即转人审、不写白名单路径条目。

| 日期时间 | 决策类 | 决定 | 依据 | 可逆性 | 备注(收回/误判) |
|----------|--------|------|------|--------|------------------|
| 2026-11-05 | D1 commit message 措辞 | feat(harness): decision-unburden F076 M2 delegation 破冰批(主题行,全文见 git log f85dcc7 后继提交) | Conventional Commits 格式沿项目既有约定;提交粒度/是否提交经用户「开始实现」总授权,本批范围 = F076 feature_list steps 全落;写前自查脱敏映射词表零命中 | 高(git commit 可 amend/revert) | 首条(OD-23 首实例留痕);R8① 本表纳入 push 前语义人审 |
| 2026-11-05 | D1 commit message 措辞 | feat(harness): decision-unburden F080 治理收口(主题行,全文见 git log) | F077/F078/F079 三批同会话各一提交;F080 收口批 = CHANGELOG 中英双落+STATUS-LOG+树合并+终验六门;写前自查脱敏映射词表零命中 | 高(git commit 可 amend/revert) | 第二条;OD-23 首批三次运行窗口计数中 |
| 2026-11-07 | D3 TODO 条目化 | external-benchmark W00 批量区整包采纳 9 项条目化落盘(新块 4 行动行+挂账 c 证据补注;主清单 A1–A4 按补充声明「暂不决策」未条目化,待人重呈现) | W00 整包勾 = 人授权采纳;D3 白名单内(问题→行动→核验时机格式,写入对应块);条目增删/优先级决策未涉(异常处置 A 项转问人非 AI 自断) | 高(TODO 行可撤) | 首条 D3;白名单包确认整包启用(2026-11-05 启动面板)后首例;OD-23 窗口计数中 |
