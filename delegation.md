---
enabled: true         # 2026-11-05 人审定稿激活(AskUserQuestion 四裁决:D1–D3 确认/禁区确认/定稿即激活)
mode: strict          # strict(白名单语义,默认) | full(排除集语义,OD-13 双轨对照专用,本仓不启用)
defer_counters: {}    # 防打扰衰减计数器(机器可写字段,豁免见下 R4 注记);proposal/enable 各键 0 起步
project: info-driven-ai-se-harness-engineering
created: 2026-11-05
---

# 决策类下放治理文件(本仓)

## 一页速览(2026-11-07,retro external-benchmark Q10 裁决)

这个文件管一件事:**哪些决策 AI 可以自己拿主意,哪些必须问你**。

- **目前放行三类**:①单批收口时的常规本地 git commit 与 commit message 措辞(D1,含暂存本批改动与写日志;陌生/跨批文件仍必问,push 永不下放);②把处理完的问卷移进归档目录(D2);③把已经定下的事写成 TODO 条目(D3)。AI 每自己做一次,都会在 [delegation-log.md](./delegation-log.md) 里记一笔,你随时可查。
- **除这三类外,其他决策都先问你**。尤其永远不放行:发布 / 删除 / 花钱 / 脱敏 / 改方法论正典 / 增减 skill,以及所有「该不该做」的判断本身(见下方禁区清单)。
- **想收回**:直接说,或把 frontmatter `enabled` 改为 `false`(全部收回)。白名单增减类目只能由你发起。

> 本文件是 AI 决策下放的唯一事实源。清单外事项 AI 只有建议升级权,无自分类权。
> 清单变更只能人发起,并必须在 Changelog 留痕。禁区优先于白名单。
> 配套日志:[delegation-log.md](./delegation-log.md)(每例 AI 自主决策一条,只增不改)。

**机器可写豁免(decision-unburden 压测 R4)**:frontmatter `defer_counters` 为**机器可写字段**(事件计数语义,非清单变更)——delegate 铁律 5「清单变更只能人发起」与 Changelog 义务对其**显式豁免**;人可手改归零(归零 = 显式意志,机器不覆写人改值)。计数器语义:`proposal` = 提议起草被拒计数(3 次内静默,第 4 次重置再提醒);`enable` = 「本次不用」连续计数(连续 3 次 → 静默 3 次启动后再问)。

**落位(decision-unburden 压测 R10)**:本仓按 delegate skill 探测路径契约落**项目根**(「项目根有 delegation.md」三条件接口契约);不迁 `harness/` 的取舍理由见 decision-unburden L1 §M2-1(迁移 = 改 skill 探测规格,超 feature 范围)。

**来源**:decision-unburden F076 破冰批(OD-23 首实例);白名单三类 = L1 §M2-2 参数(收回条件阈值差异反映三类可逆性/误判可见性差异)。

## 可下放决策类(白名单,strict 模式)

| # | 决策类 | 范围/约束 | 收回触发条件 | 状态 |
|---|--------|-----------|--------------|------|
| D1 | 常规本地 commit 与 message 措辞 | 单批收口且前置检查全绿时,可自主暂存**仅限本批改动的文件**、按 Conventional Commits 拟定措辞并执行本地 `git commit`(同时逐例写 delegation-log);**工作区存在陌生/跨批未提交文件时的归属与拆分粒度仍必问人**;**`git push` / rebase / reset / amend 历史提交仍在永不下放禁区**;脱敏门(`scripts/desensitize.py .` 0 命中)不跳过;**AI 写 commit 前自查脱敏映射词表(`scripts/desensitize_map.local.json`,本地 gitignored),命中即不上白名单路径、转人审(R8②;commit message 是脱敏扫描盲区,OD-1)** | **人改写措辞或撤销提交 1 次即 suspended**(单次即信号) | active |
| D2 | 问卷归档操作 | 已处理问卷移入 `harness/questionnaires/archive/`(含既有子目录惯例,archive/README 表同步义务);只移不删;**归档时机判断(何时算处理毕)仍问人** | **归档错位 1 次(移错目录/链接断)即 suspended**(错位代价即时可见) | active |
| D3 | TODO 条目化 | 把已决事项条目化进 TODO.md(问题 → 行动 → 核验时机格式,写入对应 feature 块);**条目的增删/优先级/跨块移动决策仍问人** | **人撤销或改写 AI 条目累计 2 次即 suspended**(条目化质量主观,单次不改判,两次成势) | active |

> **建议升级候选(§4.5 其余三类,留 retro 扩权,本批不下放)**:文件命名与版本号递增 / 格式排版 / CHANGELOG·STATUS-LOG 追加——出现于「待放权清单」记账,放权面板(F076 后 delegate SKILL 双轨)处理。
> mode: full 不启用(OD-13 双轨对照专用形态)。

## 永不下放清单(禁区)

- **安全关键**:认证、授权、加密、输入校验、密钥处理、权限/Policy 配置、**脱敏映射表任何操作**——必须由人逐行审查。
- **合并/发布**:合并签字、发布放行、push、review 批准、**发布 DoD 全项**(含 delegation-log 全文 push 前语义人审,R8①)。
- **产品意图**:方法论 canonical 修订(VISION/架构方向/铁律)、L0/L1 层文件修订、ADR 决策。
- **删除类**:文件删除、数据删除、不可逆清理。
- **单向门全枚举**(与 design-Q 决策分级一致):发布 / 删除 / 花钱 / 脱敏 / canonical 修订 / skill 家族增减。
- **自分类**:把清单外事项自行归入某决策类。
- **判断权**:产品/工程/安全/合并四类判断权永不下放(delegate 铁律 1)。

## 待放权清单(记账,建议升级的候补队列)

> AI 遇到白名单外的重复决策类 → 在此**记账不打断**(字段:类名/范围建议/收回条件建议/已出现次数/首次出现日期);≥4 项触发放权面板批量处理,≤3 项 AskUserQuestion 快问;放权面板处理后**清条目并记 Changelog**(decision-unburden L1 §M2-3/§M2-4)。

| 类名(建议) | 范围建议 | 收回条件建议 | 已出现次数 | 首次出现日期 |
|---|---|---|---|---|
| long-running 治理收尾固定项(TODO 勾销 / CHANGELOG·STATUS-LOG 追加) | 已决事项的收尾登记动作,非新决策(范围 = long-running 治理收尾固定项清单) | 人撤销或改写累计 2 次(同 D3 阈值) | 1 | 2026-11-07 |

> 记账来源:retro external-benchmark Q9a 裁决(decision-unburden 挂账 a,原 W00#7/#17);≥4 项触发放权面板,现为 1 项,不触发。

## 整体开关

- frontmatter `enabled: false` → 全部问人。
- frontmatter `mode: full` → 白名单反转为排除集(未列禁区即默认可执行);底线(禁区 + 发布/付费/对外传播/删除数据四类 + 判断权)不变,留痕不变。本仓不启用。
- 切换只能人发起,记 Changelog。

## Changelog

| 日期 | 变更 | 发起 | 原因 |
|------|------|------|------|
| 2026-11-05 | 初始枚举定稿并激活(D1–D3 三类,strict;禁区清单确认;enabled → true) | 人 | decision-unburden F076 破冰批,OD-23 首实例;人审四裁决 = D1/D2/D3 逐类确认 + 禁区确认 + 定稿即激活 |
| 2026-11-07 | 头部增「一页速览」(呈现层,不动白名单/禁区);待放权清单记账一行(long-running 收尾固定项) | 人(retro Q10/Q9a 裁决,AI 执行) | retro external-benchmark:用户反馈文卷杂乱无索引;速览 = 大白话范式(retro Q3/Q4 裁决)首次应用 |
| 2026-12-06 | 扩大 D1 范围:从「仅 commit message 措辞」扩为「单批收口常规本地 commit(含暂存本批改动)+ message 措辞」;陌生/跨批文件仍必问,push/改写历史仍在禁区;收回条件扩为「人改写或撤销 1 次即停」 | 人(`/delegate` 权限面板裁决,AI 执行) | 降低单批收口重复确认摩擦,同时保留陌生文件与 push 单向门红线 |

