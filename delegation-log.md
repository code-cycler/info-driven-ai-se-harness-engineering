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
| 2026-11-07 | D1 commit message 措辞 | feat(harness): external-benchmark 调研改进批——delegate dogfood 全链首跑收口(主题行,全文见 git log fce0ec1) | 用户「提交改进并retro」显式授权提交;本批范围 = 调研改进批全部产物(10 文件);写前 R8② 自查脱敏映射词表 14 键值 0 命中(脚本化对照);i18n/脱敏/state 三门前置全绿 | 高(git commit 可 amend/revert) | 第三次运行(OD-23 首批三次运行窗口第 2 运行日,累计 D 类 3 条);同会话 D1+D3 双类首现 |
| 2026-11-07 | D2 问卷归档 | external-benchmark 三件(W00/W00-shadow/retro-w01)移入 archive/external-benchmark/(新建子目录);README 表同步含 decision-unburden 行顺修(此前漏登 4 份)+ 2026-11 批新分组;state 手编迁移+re-import | retro 处理毕即归档 = retro-Q 流程内置步骤 + 既有惯例;D2 白名单内;README 同步义务按 HARNESS-RULES 第十节⑤;处理报告随归档交付,有异议可移回(只移未删) | 高(文件可移回) | 首条 D2;OD-23 窗口计数中(三次运行 D1/D2/D3 全类首现);顺修发现:decision-unburden 归档时 README 漏登 4 份 = D2 同步义务漂移实例 |
| 2026-11-07 | D1 commit message 措辞 | feat(harness): external-benchmark retro 收口——范式级裁决与行动项六件落盘(主题行,全文见 git log 833855e) | 用户三答第 3 项显式授权提交;范围 = retro 产物 11 文件;陌生文件 global-agents-language 两件经用户确认归属后保持 untracked 未纳入;写前 R8② 自查词表 0 命中 | 高(git commit 可 amend/revert) | 第五条;retro 收口提交;log 本条自身留工作树随下批入库(沿 F076 先例) |
| 2026-11-07 | D3 TODO 条目化 | global-agents-language 新块 2 行动行落 TODO 待办区首(实施批 4 步顺序执行 + dogfood 验证;块头含与 external-benchmark「问卷引擎可读性更新批候选」互补不重复注记) | W00 18/18 全采 + 落盘确认面板人裁「确认按清单落盘」= 人授权采纳;D3 白名单内(问题→行动→核验时机格式,写入对应 feature 块);条目增删/优先级/跨块移动未涉 | 高(TODO 行可撤) | D3 第二例;OD-23 窗口计数中 |
| 2026-11-07 | D2 问卷归档 | global-agents-language 两件(W00 + W00-shadow)移入 archive/global-agents-language/(新建子目录);尾部处理报告全文 + 顶部归档摘要已附;archive/README 表同步新子目录行(建子目录与入表同一动作,第十节⑤) | 处理毕且落盘确认人无异议即归档 = design-Q 流程内置步骤 + 既有惯例;D2 白名单内;归档时机 = 层闸门通过(2026-11-07 用户裁决「无补充,L0 定稿」)后即刻 | 高(文件可移回) | D2 第二例;OD-23 窗口计数中;影子卷随主问卷同批归档(F078 规格) |
| 2026-11-20 | D3 TODO 条目化 | questionnaire-readability 立项候选行转正式块(块头 + 3 行动行:实施批照 L0 清单 1–8 / dogfood 形态验证含 4 数据点指向 / 预勾设防观察行);OD-32·OD-14 注记与 L0 层文件为问卷落盘常规映射,非 D3 范围 | W00 主清单 5/5 + 批量区 B7 整包勾 = 人授权采纳;D3 白名单内(问题→行动→核验时机格式,写入对应 feature 块);条目增删/优先级未涉 | 高(TODO 行可撤) | D3 第三例;OD-23 窗口计数中;白名单包 2026-11-20 启动面板再次整包启用 |
| 2026-11-20 | D2 问卷归档 | questionnaire-readability 两件(W00 + W00-shadow)移入 archive/questionnaire-readability/(新建子目录);尾部处理报告全文 + 实施批自纠注记已附;archive/README 表同步新行(第十节⑤);state 文本级迁移+re-import+已收口 | 层闸门通过(2026-11-20 用户「无补充,单层定稿」)+ 实施批执行毕即归档 = design-Q 流程内置步骤 + global-agents-language 先例;D2 白名单内;影子卷随主问卷同批归档(F078 规格) | 高(文件可移回) | D2 第三例;OD-23 窗口计数中;同批 D3 第二例(本波双类) |
| 2026-11-20 | D1 commit message 措辞 | feat(harness): questionnaire-readability 问卷引擎可读性更新批——范式裁决落地与 OD-14 正式回评(主题行,全文见 git log 2a4f104) | 收尾面板用户裁决「现在提交」显式授权;范围 = 本批全部产物 + 并行批 global-agents-language 落盘件与 grill 活动卷(message 内已注明);写前 R8② 自查词表非空键值 0 命中(脚本化,排除空值键误报一次) | 高(git commit 可 amend/revert) | 第十一条;终验六门前置全绿;log 本条自身留工作树随下批入库(沿 F076 先例) |
| 2026-12-06 | D1 常规本地 commit 与 message 措辞 | feat(host-bootstrap): 新增 Antigravity 宿主矩阵条目并纳入 4 锚同步校验(主题行,全文见 git log e4fa7f6) | 用户 `/delegate` 权限面板显式授权分 2 个 commit 先交组 B(3 文件:HOST-MATRIX/CHANGELOG/既往 delegation-log),组 C 活动问卷留工作区;写前 R8② 自查脱敏词表 7 非空键值 0 命中;skills-sync(4 宿主)/desensitize 前置全绿 | 高(git commit 可 amend/revert) | 第十二条;未 push(禁区);随紧邻的 Commit 2 一起入库 |
| 2026-12-06 | D1 常规本地 commit 与 message 措辞 | docs(adr): 落盘 ADR-0033 跨工具元方法架构裁决与 D1 commit 白名单扩权(主题行,全文见 git log c610b7c) | 用户 `/delegate` 权限面板显式授权交组 A(ADR-0033/CONTEXT·OD-2 中英/TODO/状态机三件)并同批落盘扩大后的 D1 白名单(delegation.md + Changelog)+ 第十二条 log(11 文件),组 C 活动问卷保持不提交;写前 R8② 自查脱敏词表 7 非空键值 0 命中;六门前置全绿 | 高(git commit 可 amend/revert) | 第十三条;未 push(禁区);log 本条自身留工作树随下批入库(沿 F076 先例) |

| 2026-12-06 | D2 问卷归档 | cross-host-meta-methodology L0-W00 两件(主卷 + -shadow 卷)追加顶部归档摘要与尾部处理报告全文后移入 archive/cross-host-meta-methodology/(新建子目录),同步更新 archive/README.md 子目录一览表(新增 2026-12 批,份数 2) | 用户于 L0-W00 落盘确认面板显式确认落盘与归档,且启动面板已整包启用 D1–D3 白名单;D2 白名单内操作,只移不删并履行 HARNESS-RULES 第十节⑤ README 同步义务 | 高(文件可移回) | 第十四条;D2 第四例;影子卷随主卷同批归档 |
| 2026-12-06 | D3 TODO 条目化 | TODO.md cross-host-meta-methodology 块头更新设计启动说明并新增 L0-W00 已完成项 + L0-W01 收口待办项(未增删/重排原四批次项) | 用户已确认 W00 落盘及进入 W01 正式问卷,且启动面板已整包启用 D1–D3 白名单;D3 白名单内(问题→行动→核验时机格式写入对应块) | 高(TODO 行可撤) | 第十五条;D3 第四例;未涉优先级或跨块移动 |

| 2026-12-08 | D2 问卷归档 | cross-host-meta-methodology L0-W01 两件(主卷 + -shadow 卷)追加顶部归档摘要与尾部处理报告全文后移入 archive/cross-host-meta-methodology/,同步更新 archive/README.md 份数 2→4 | 用户于 L0 层闸门显式确认无补充定稿过闸并批准按白名单归档;D2 白名单内操作,只移不删并同步 README 索引 | 高(文件可移回) | 第十六条;D2 第五例;L0 两波四件全归档 |
| 2026-12-08 | D3 TODO 条目化 | TODO.md cross-host-meta-methodology 块勾销 L0-W01 收口项并新增 L1-contract 契约层待办行(未增删/重排原四批次项) | 用户已通过 L0 层闸门并确认进 L1 契约层,启动面板已整包启用 D1–D3 白名单;D3 白名单内写入对应块 | 高(TODO 行可撤) | 第十七条;D3 第五例 |

| 2026-12-08 | D2 问卷归档 | cross-host-meta-methodology L1-W00 两件(主卷 + -shadow 卷)追加顶部归档摘要与尾部处理报告全文后移入 archive/cross-host-meta-methodology/,同步更新 archive/README.md 份数 4→6 | 用户于 L1 层闸门显式确认无补充定稿过闸并批准按白名单归档;D2 白名单内操作,只移不删并同步 README 索引 | 高(文件可移回) | 第十八条;D2 第六例;L1 单波双件归档 |
| 2026-12-08 | D3 TODO 条目化 | TODO.md cross-host-meta-methodology 块勾销 L1-contract 项并新增 L2-build-batch1-2 待办行(未增删/重排原四批次项) | 用户已通过 L1 层闸门并确认进 L2-build-batch1-2,启动面板已整包启用 D1–D3 白名单;D3 白名单内写入对应块 | 高(TODO 行可撤) | 第十九条;D3 第六例 |

| 2026-12-08 | D2 问卷归档 | cross-host-meta-methodology L2-build-batch1-2 W00 两件(主卷 + -shadow 卷)追加顶部归档摘要与尾部处理报告全文后移入 archive/cross-host-meta-methodology/,同步更新 archive/README.md 份数 6→8 | 用户于 L2 层闸门显式确认无补充定稿过闸并批准按白名单归档;D2 白名单内操作,只移不删并同步 README 索引 | 高(文件可移回) | 第二十条;D2 第七例;三层设计套 4 波 8 件问卷全归档 |
| 2026-12-08 | D3 TODO 条目化 | TODO.md cross-host-meta-methodology 块勾销 L2-build-batch1-2 项并记三层设计套收口状态(未增删/重排原四批次项) | 用户已通过 L2 层闸门,启动面板已整包启用 D1–D3 白名单;D3 白名单内写入对应块 | 高(TODO 行可撤) | 第二十一条;D3 第七例 |

| 2026-12-08 | D2 问卷归档 | cross-host-meta-methodology grill-W01 追加顶部归档摘要与尾部处理报告全文后移入 archive/cross-host-meta-methodology/,同步更新 archive/README.md 份数 8→9 | 用户已通过 grill-Q 分层授权面板确认 R1–R8 修订并无异议,启动面板已整包启用 D1–D3 白名单;D2 白名单内操作,只移不删并同步 README 索引 | 高(文件可移回) | 第二十二条;D2 第八例;设计+压测 9 份问卷全归档 |
| 2026-12-08 | D3 TODO 条目化 | TODO.md cross-host-meta-methodology 块勾销 grill-Q 压测项并追加 long-running 规划段落盘记录(F081–F090,未增删/重排原四批次项) | 用户已批准压测修订与收尾面板 A4 衔接规划段,D3 白名单内写入对应块 | 高(TODO 行可撤) | 第二十三条;D3 第八例 |

| 2026-12-08 | D1 常规本地 commit 与 message 措辞 | docs(design): 落盘 cross-host-meta-methodology 三层设计套、压测修订与 F081–F090 规划(主题行,全文见 git log 0a55390) | 用户于 §5.4 实施停点与提交确认面板显式授权本地提交本批 19 文件(设计套 3 件/归档问卷 9 件/archive README/feature_list/状态机 2 件/CLAUDE/TODO/既往 delegation-log)并排除历史未跟踪文件 grill-questionnaire-readability-engine-w01.md;写前 R8② 脚本化自查脱敏词表 7 非空顶层键(12 词条)0 命中;脱敏/audit/i18n/skills-sync/state 五门前置全绿 | 高(git commit 可 amend/revert) | 第二十四条;未 push(禁区);log 本条自身留工作树随下批入库(沿 F076 先例) |
| 2026-12-08 | D1 常规本地 commit 与 message 措辞 | feat(harness): F081 P0-1 收口——验证通过、进度留痕与状态更新(主题行,全文见 git log) | 仅暂存 F081 收口三件(feature_list/claude-progress/本日志);前序保史点 3565d4d 经人确认先提交,4 宿主全局 docs/ 副本比对 6/6 全等后清理并同步 retro-Q SKILL.md;skills-sync(4 宿主)/i18n/audit/harness(无新增违规)/desensitize 前置全绿;写前 R8② 脚本化自查脱敏词表 0 命中 | 高(git commit 可 amend/revert) | 第二十五条;未 push(禁区);排除既有未跟踪可读性压测卷 |
| 2026-12-08 | D1 常规本地 commit 与 message 措辞 | feat(harness): F082 P0-2 global-agents-language 独立落地与 TODO 勾销(主题行,全文见 git log) | 仅暂存 F082 收口四件(TODO/feature_list/claude-progress/本日志);全局两入口改前已存 .bak-2026-12-08 备份且经人 confirm 两份独立 diff 写入,hb 围栏字节 0 改动、Codex 未越权搬节;五门前置全绿;写前 R8② 脚本化自查脱敏词表 0 命中 | 高(git commit 可 amend/revert;全局有 .bak 备份) | 第二十六条;未 push(禁区);排除既有未跟踪可读性压测卷 |
