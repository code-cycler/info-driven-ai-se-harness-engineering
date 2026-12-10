# STATUS-LOG · 仓库内部工作状态史

## 双可读性压测(global-agents-language W01 + readability-engine W01)全量修订与归档收口(2026-12-11,main)

完成 `main` 合入(`feat/cross-host-batch1-2` @ `a09ad54`)后积压的两份 `grill` 压测卷结算与 Step 5 授权全量落地:① Step 5 人裁四项——`TODO.md` 按用途切分强制(勾选/核验行强制、`STATUS-LOG.md` 等纯回溯不强制,采 `global Q5-C`)、全量执行已确认修订(改全局前先展 diff 确认)、仅进入 L1/L2 分层设计才必写「被否决替代方案」小节(L0 小任务免加,`global Q10`+A3)、结算后归档并同步索引计数 `2→3`;② 文档与词表——更新两份 `L0-vision`、中英 `CONTEXT.md` 与 `OPEN-DECISIONS.md`(`OD-14`/`OD-32`,并入 `硬时限/落盘前确认点/落盘前复核项`,明定引擎两件不强制、`en/` 豁免 60 字中文上限)并 `--stamp`;③ 全局入口——按 `realpath` 去重备份 `.bak-2026-12-11` 并经人确认 diff 更新 `~/.claude/CLAUDE.md`(共用软链 `~/.zcode/AGENTS.md`/`~/.gemini/GEMINI.md`)与 `~/.codex/AGENTS.md`;④ 引擎与脚本——四套问卷引擎(`SKILL`/`FORMAT`/`PROCESSING`/`FORK-NOTES`/`CHANGELOG`)、`STAGE-SKELETONS.md` 与对应 `en/` 镜像同步落地(移除 `en/.../QUESTIONNAIRE-FORMAT.md` 旧 `≤60-char` 误约束),`scripts/audit-check.py` 新增活跃问卷 >60 字中文段落句与对外件 >120 字连续句非门禁提示扫描;四宿主技能目录全量同步 `skills-sync-check.py` 0 违规、`skill-budget-check.py --strict` 0 阻断 0 警戒;⑤ 两卷附顶部速览与尾部完整处理报告后移入 `archive/{global-agents-language,questionnaire-readability}/` 并更新 `archive/README.md` 与状态机实体路径。

## cross-host-meta-methodology 批次 1–2 实现期 F081–F090 全收口(2026-12-08,分支 feat/cross-host-batch1-2,单线程串行)

按 design-Q(L0/L1/L2-batch1-2)+ grill-Q(R1–R8)+ long-running 规划段(F081–F090)于独立分支 `feat/cross-host-batch1-2`(自 `main @ 0a55390` 切出)先存 B2 改造前回归基线,再严格串行推进 F081–F090 十批交付:P0-1(`F081`)过滤 `skills-sync-check` 6 类缓存、归档 6 历史件并清理 4 宿主旧 `docs/` 副本;P0-2(`F082`)备份 `.bak-2026-12-08` 并经人确认于共链 `~/.claude/CLAUDE.md` 与独立 `~/.codex/AGENTS.md` 写入全局写作语言规范(Codex 未越权搬节,hb 围栏字节 0 改);P1-1(`F083`)将 `state-db`/`state-check`/`harness-check` 迁入 `skills/*/scripts/`,升 `DB_VERSION=2` 并当场重建本仓 `state.db`、`--selftest` 5+8+24 全绿、仓根改 `stderr` 薄转发(并前向提交 `7f0a31b` 修复 F083 编辑 `feature_list.json` 多余逗号);P1-2(`F084`)激活 `audit-check` 计数与双 `feature_list` 阻断并同步 `HARNESS-RULES` §3/§6;P2(`F085`,单原子提交 `c50e13b`)将 `docs/{CONTEXT,OPEN-DECISIONS}` 迁入 `harness/`、合并 `CLAUDE.md` 入唯一治理主锚 `AGENTS.md`(仅留 4 行 `@AGENTS.md` + 降级提示)、人审确认 canonical 0 语义改动并全量对齐链接/`en/`/`state.json`/`OD-25`;P3(`F086`,提交 `6197c85`)逐宿主实测 4 款 `primitives`(`codex.hooks_config_dir=null`)、升级 `HOST-MATRIX.json` 与 `ENTRY-TEMPLATES.md` 并备份 confirm 后按 `realpath` 归组写全局 `hb` 围栏及本仓 `- 治理档位: 严格`;P4a(`F087`,提交 `c3ce374`)交付 `scripts/skill-budget-check.py` 与 8 组自测;P4c(`F088`,提交 `6e5536d`)先改 canonical `design-Q` 再 `diff` 同步 `retro-Q` 落地影子增量交互与 3 家 `FORK-NOTES.md`;P4b(`F089`,提交 `c7bb89f`)11 CHANGELOG 先迁后删、11 `SKILL.md` 套 4 抽象短句/三档裁剪并将 `description` 从 5,575 压至 1,961 字、5 超 10 KiB 拆同目录参考件均压至 ≤8.16 KiB、非 `SKILL.md` 纯度清洗并同步 4 宿主全绿;P5(`F090`,本批)增补 `CONTEXT` 附节与词条、修订 `OD-2/OD-14`/`CHANGELOG`/`README`/`TODO` 勾销(仅批次 1–2 与 `delegate` 索引)、集中回译 `en/` 并 `--stamp`、通过 7 道校验(记明 `harness-check --strict` 仅对既有归档 `confirm-项目A-reference-w00.md` 报 1 处命名正则,无新增违规)与 5 组 `/tmp` 仓外实测。**树节点口径**:`cross-host-meta-methodology` 此时保持「活跃」(待批次 3–4 解锁四项实测——销项 H1 靶仓与基线、H2 双宿主 Agent Hooks 实测、跨宿主连通冒烟、经人合入 `main`——完成后再合并)。

## decision-unburden 设计期全链 + 实现期 F075–F080 六批全收口(2026-11-05,压缩后恢复会话)

按 long-running §5.1/§5.3 从落盘文件重建(实现停点裁决 = 压缩后继续)。设计链入库(b93f50f:ADR-0032 + L0/L1 + 四问卷 + research-notes 37 条)。F075 引擎规格修订批(f85dcc7,P0):FORMAT 决策分级与置信度节 + W00 批量区 + 预勾翻转默认开全线(opt-in 残留 grep 0)+ PROCESSING 挑出率 + SKILL 前置放权询问三分支;OD-8 四方 = grill 有意分叉 / retro·action 待同步挂 OD-14;en 三件 + TRANSLATABLE P6 扩容;**教训:FORK-NOTES 属分发件**(sync 首跑 9 处漂移,补发清零)。F076 delegation 破冰批(cff6a9a,P1):delegation.md 项目根人审四裁决定稿激活(strict 三类 D1–D3)+ delegation-log 首建 + **首条留痕 = 本 commit(OD-23 首实例)** + delegate SKILL 双轨(记账不打断 + §3.5 放权面板 + 铁律 5 豁免);**教训:state-db update 参数 = field=value 形态**;register 推断 role=其他,治理文件按先例改「治理」。F077 主循环协议批(f8a97b1,P2):AGENTS.md 头部双职能化(R2)+ 决策点协议三句 + HOST-MATRIX entry_doc 单源锚定(R9)+ EN note;CLAUDE.md 引用节 + 协作图注记;R7 核查 = CLAUDE/AGENTS 不在 TRANSLATABLE → 英文注释级收敛。F078 影子机制批(ca6690e,P3):FORMAT 影子卷节 + 双层定义 R6 + 两波形态;PROCESSING diff 判定 + 分歧节格式;SKILL spawn 指令句锚文 + 时序。F079 治理回写八件批(476cc0e,P4):OD-27 收口 / OD-14 第三轮 / OD-23 首实例注记 / OD-1 DoD 增补 R8①② / ADR-0032 复核 / CONTEXT 五词条含成对消歧 R3;en CONTEXT+OD 回译;**顺修:挂账行「F079 注记」字样触发 audit 误判 1/1——改无编号表述清零**(audit 的 feature_ids_in 只看 F\d{3} 模式,非追踪行避免带编号)。F080 收口(本批):CHANGELOG 中英双落 + 本条 + 树节点合并 + 终验六门。**反复出现的小摩擦**:TODO.md Edit 与 state-db export 刷 psm 围栏竞态(每次 Edit 前重读目标区段);git add 显式列 .claude 路径触发 ignored 拒绝(已跟踪件走 `git add -u .claude/` 通道)。

## destructive-update 设计期全链 + 实现期机制链收口(F069–F072/F074;F073 试点延迟挂起)(2026-11-02,压缩后恢复会话)

按 long-running §5.1 从落盘文件重建(停点裁决 = 压缩后继续)。设计期批入库(474443c:ADR-0031 + L0/L1 + 三问卷归档 + F069–F074 规划,提交后提醒③过渡态自愈)。F069 机制文档批(ccd9d67):HARNESS-RULES 第十节 + waste.log 六字段头注释 + retro-Q 体检节 + role-rules exclude;三宿主分发四侧哈希全等;**顺修两漏项**——state-db.py 补登记(state-sqlite 会话漏)+ waste.log `*.log` 通配误伤反排除首入 git。F070 断言⑥(d340637):双向阻断 + purge 哨值 + 无 tier 存量豁免;selftest 14→19;存量 grill 实体误标「已收口」迁「已退役」(断言⑥⇒ 首锚);**顺修 exclude 误伤活台账**(is_excluded 首条命中语义 + waste.log exact 豁免,登记率提醒清零)。F071 canonical 修订批(eb6156b,**用户三裁决批准**:全部落盘/保留回退虚线/照用三译名):§二图 H 节点 + 归档句分层 + 铁律 3 重述 + CONTEXT 三词条成对互指 + 哲学 §4.4 联动句(**台账③重验:联动句实际位置 §4.4,非候选 §4.6.3**);en 五件回译 stamp(i18n 5→1)。F072 索引修补(98eb761):README 表 16→24 + 存量份数漂移三行修正 + 年代分组四批(软遗忘折叠形态);脚本核对三项全过。F073 试点延迟(**用户裁决**):三候选判据预核对均非 b 级实锤;阈值实测 112(>50)/31(>30)/20,879——两项命中软遗忘衰减;硬遗忘全流程挂起待 b 级实锤;散件归位顺修(d841bcc:confirm w00/w01 入 _misc,状态机键迁移走手编→re-import 通道,首用该兜底通道于归档移动场景)。F074 治理收口(本批):OD-29 挂起注记 + 过渡句已执行注 + 收口条件改挂试点;CHANGELOG 中英双落 + 本条;树节点收口 + meta 更新;en/OPEN-DECISIONS OD-2/OD-29 段回译(i18n 清零,销 host-bootstrap F067 遗留)。**教训留痕**:heredoc 后换行命令脱离 && 链(手编断言失败而 re-import 照跑,幸 state.json 未损仅键未迁——查明 f-string 双 w bug 后重跑);f-string 变量拼路径名属高风险形态。

## host-bootstrap 实现期 F065–F068 全链收口(2026-11-02,单会话,停点裁决 = 本会话继续)

规划段(6c5aa35:F065–F068 反推 + 树映射,投影链路首用 = 手编→re-import→三件套)→ F065 本体五件(7be32ff:零产品名 grep/json schema/实体 ×6;先回流 destructive-update 并行批再登记,F064 覆盖事故模式规避)→ F066 sync-check 矩阵驱动 N 锚(d80f2a0:容错三档 + 回归字节等价 diff×5 + 铁律 8 N 化,CLAUDE+HARNESS-RULES 双侧同步;形态分工「双侧」与触发类名刻意保持)→ F067 联动批(eddaa3c:16 文件——计数 10→11 living 清零/第 11 卡片/§3.3.1 路由行/CONTEXT 五词条/en 六镜像盖章含顺修存量 9 漂移/两锚分发即转 sync 0)→ F068 双宿主 dogfood(本批):**Codex 真实路径实测修正**(~/.codex/skills/,原 ~/.agents/skills/ 报道失实——unverified 标记价值实证)+ 补齐 8→11 + 三入口 hb 围栏注入(单向门 confirm 面板四问全 ★)+ 产物三件首产 + OD-2 触发②首命中补注(绿地未获实证,降级预案如实注记)。**并行协调**:三会话同日双活(destructive-update L0→L1 进行中)——五笔提交精确点名文件、并行批先 re-import 回流再写、OPEN-DECISIONS 混编改动随批注明;遗留 = G2 grill 全局侧退役残留(处置归人/退役台账机制)+ en/OPEN-DECISIONS 全量重译(归 destructive-update 批,含本批 OD-2 注)。

> 承接原 CLAUDE.md「仓库状态」节的历史条目(ADR-0024 P3 迁移,2026-08-20,原文逐字保留)。**只记内部工作状态时间线**;对外可感知变更见仓库根 [CHANGELOG.md](../CHANGELOG.md)(其记录规则明确排除内部治理);当前状态快照见 [CLAUDE.md](../CLAUDE.md)。追加式,只增不改。

## state-sqlite F064 治理收口·全链终态(2026-11-02)

并行双活会话(host-bootstrap/destructive-update)全部落定、阻塞解除后完成 F064 收口段:治理收口状态机更新走**手编→re-import 通道**(树/meta 写无 db 原语的缺口 dogfood 首用——树节点 merge+meta 三键经手编 json 全量回流 db,三件套自动对齐,断言⑤①复验 exit 0);TODO state-sqlite 块勾销;F064 passes:true,F060–F064 全 passes,state-sqlite feature 全链终态(design-Q→grill-Q→规划段→实现五 feature,跨三个自然日两个上下文窗口)。dogfood 素材回 OD-34:①双活协调三场景(不抢写策略/export 覆盖事故→真 no-op 修复/断言⑤对双会话的约束)②re-import 通道被 destructive-update 会话独立采用(「状态机键迁移走手编→re-import 通道」)③树/meta 写通道体验(本批)。skill 计数不变(11;state-db 是 project-state 增强,非新 skill)。

## state-sqlite 实现期 F060–F063 全链 + F064 验收六条达成(2026-11-01,压缩后恢复单会话)

按 long-running §5.1 从落盘文件重建(压缩后实现停点裁决执行),F060–F063 全 passes、F064 验收六条全达成:/tmp 隔离副本全程 DoD(零干扰并行 host-bootstrap 会话),真仓 init(329 实体,往返幂等字节一致,主档零改动)。F060:DDL「数据定 schema」反推抓 L1 两现实差异(host_profiles 增 ord 列承载 profiles 非字典序;现主档无尾换行,L1 导出协议文字以反推为准修正)+init 五用例。F061:CRUD 四原语+role 推断+悬空校验(投影前)+导出三件套+re-import,幻觉注入四条拒绝实证(验收①),**意外实证 D6:json 截断损坏+db 在位→下一写操作投影自动重建——信任环双向闭合**。F062:query --sql(query_only+仅 SELECT)三类查询与 JSON 直读一致(验收③)+断言⑤(语义比对复用导出器;db 缺失判据=.gitignore 的 state.db 行,与 F063 同批落位防「采用后缺失」窗口阻断)+selftest 扩 14 用例。F063:SKILL.md 六处+en 回译+双侧同步+HARNESS-RULES §六改述+CHANGELOG×2+.gitignore 三行+真仓 init(与 .gitignore 同批,顺序陷阱处置)。F064:验收②全链幂等/⑥崩溃注入双场景(事务中 SIGKILL→WAL 回滚不分叉;COMMIT 后→断言⑤检出→export 恢复)/④主档零改动/⑤六门。**事故留痕**:验收④顺手 export 把并行会话 state.md 未提交手写叙述覆盖为机械模板(信息源在 json 未损,实质无损;state.md 自 F061 起语义=全文机械生成)——回灌 project() 真 no-op 修复(三件产物内容全同=零写入,堵「顺手覆盖」类事故)。已知缺口:树组/meta 写无 db 原语(L1 八子命令封闭)——dogfood 收口走手编+re-import 通道并回 OD-34 观察;F064 治理收口段(树 merge/TODO 勾销/scripts/state-db.py 登记/围栏刷新)待并行会话状态机区未提交改动落定(混文件无法分组提交,不替它提交半成品)。提交链:1e0f585→7fcfc40→5bc7659→c91df68(+本批)。

## state-sqlite feature 设计全链(design-Q + grill-Q + 规划段,2026-11-01 单会话)

用户发起「升级项目状态机为基于 sqlite 的数据库,可选功能」→ 入口闸门定向(只读投影+按规模可选)→ W00 补充声明重定向(**写介质信任锚:用机械断言对抗 AI 幻觉**)→ L0(W00 11/16+W01 7/7)→ L1(W00 15/15+四表自洽性修正人追认)→ ADR-0029 四方评估+回退预案 accepted;grill-Q 压测(前置实测抓三处 DDL vs 现实缺口+跨域事务缺陷+投影缺口,W01 10/10 全 B,R1–R9 修订回灌:DDL 反推/键序模板/COMMIT→rename+分叉弱化/**写后必投影三件套**/last_export_hash/第五方否决项/同工作树并发警告/崩溃注入验收⑥/role 推断引擎);OD-34 挂观察。long-running 规划段落盘 **F060–F064**(骨架→写路径→查询+断言⑤→修订面→验收+收口,单线程)。实现停点裁决 = **压缩后继续**。另:本日发现并补正 b1aaf01 内 STATUS-LOG 复述真实名(脱敏二次失实);host-bootstrap 会话并行双活(五次投影漂移由本会话机械对齐,提交即锚点)。提交链:795b764→c311e1f→029c476→18b7836→cafeb27→4eb8e62。

## 补正 b1aaf01 脱敏违规与汇报失实(2026-11-01,state-sqlite design-Q 会话发现)

- **事实**:b1aaf01 提交内本 log 补正条两行复述了改名前真实文件名(2 处命中)——改名处置自身违反脱敏铁律,泄漏面由 state.md 转移到 STATUS-LOG;该会话「六门全绿(脱敏 0)」汇报失实(终验时机在补正条写入前或漏跑)。本日 desensitize 抓出。
- **处置**:下节两行改写去真实名(本 log「只增不改」铁律让位于脱敏安全,同 b1aaf01 裁决 B 先例);改名前后对照以本地映射表为准,不在仓内复述。
- **二次失实模式记录**:10-29 一次、11-01 一次,同模式 = 写入脱敏相关补正后未复跑脱敏门。防线:凡写入 STATUS-LOG 补正条(尤其涉脱敏事实),当次必复跑 `python3 scripts/desensitize.py .` 确认 0 命中再提交。

## 补正与状态机例行更新(2026-11-01,project-state 首次正式调用)

- **补正 10-29 记录失实**:该批 STATUS-LOG 写「脱敏…全绿」,实际 `harness/state/state.md` 自 10-28 全量登记起即含一个含真实项目名的归档问卷文件路径(改名前,原名不在此复述——脱敏铁律)1 处命中——当时未修。本日 project-state 例行检查发现。
- **脱敏×登记铁律冲突处置(用户裁决 B)**:`git mv` 归档文件改名:原名含真实项目名(对照见本地映射表)→ `confirm-项目A-reference-w00.md`(映射目标名;归档「文件名不变」铁律让位于脱敏安全,本例人裁量);state.json/md 实体键 rename 同步;全仓引用面仅状态机两件,零外溢。
- **host 档案重探**:hooks 位翻正——runner 已生效(10-29 15:10 起 Stop、11-01 09:36 起 PreToolUse 真实触发;10-28 P0「未生效」结论被宿主更新取代);hook 轨恢复评估记 TODO 待立项。

## design-Q 收尾衔接改规划段先行(action-Q 轻量确认,2026-10-29)

用户发起 action-Q 轻量模式修复 design Q 循环收尾连续问题:重型会话压测完上下文已膨胀,原流程却直接连 long-running 进实现。修订双侧(中英):design-Q 收尾面板第 4 问 + long-running description/§5.4/§5.5/§7——衔接只进**规划段**(反推 feature_list 落盘不动代码),规划完必停、**实现停点提问**四选项(本会话 / 压缩后 / 新会话★ / 暂不);多线程准备模式语义不变(= 规划段超集)。confirm-list 七条全确认 + 实现停点选「四选项显式建议」;D39 落 DESIGN.md。终验:sync 0 / i18n 0(重 stamp ×2)/ 脱敏 / state-check 全绿。

## project-state-machine 实现期单会话收官(P0–P6 / F053–F059,2026-10-28)

- 用户发起 long-running(单线程串行),design-Q 三层 + grill 压测(R1–R9 回灌)后实现期 P0–P6 单会话推进:P0 hooks 实测(runner 未生效三重证据,hook 轨降级)/ P1 状态机自举(HARNESS-RULES §六类目前置 + state.json 28 实体)/ P2 state-check.py 四断言(自测 T1–T10)/ P3 投影两处落地(psm 围栏 + diff 证据)/ P4 五件集成修订(引擎零改动)/ P5 project-state 入库 + 家族 9→10 全仓联动 / P6 全量 batch-scan(312 实体)+ 树节点 fork→merge + OD-30/31 收口 + audit 计数段迁移删除 + PROJECT-OVERVIEW 首次从状态机取数重生成;终验六门全绿。中途实锤:断言③首跑抓 3 未登记、断言①真实抓投影过期一次、state.md 派生事故一次(从 state.json 覆盖式重建)——状态机自证闭环。详见 `.claude/claude-progress.txt` 会话 01 与 git log。

## 2026-09-27:skill 体系全量审查 + 41+1 条修复批(confirm-skill-audit-fix)

三路并行 subagent 只读审查(问卷四件套/实现治理五件套/全局文档一致性)+ 主会话高危逐条复核 → **高 6 / 中 17 / 低 18 共 41 条 + 主会话自查 1 条**(sync-check 项目侧锚定盲区);双侧同步/脱敏/i18n 三门禁全绿(印证根因:「有脚本的地方不漂移,靠人肉清单的地方必漏」)。用户经 action-Q 问卷(W00 14/14 确认 + W01 六题裁决:Q1-Q4/Q6 选 C、Q5 ①-⑤全选)裁决全数修复 + 根因拷问。执行:三批次并行 subagent(全局文档 A ×13 / 问卷四 skill B ×17+3 / 治理五 skill C ×14)+ 主会话批次 D;审查报告三份 + 根因拷问 + 修复计划归档 [harness/design/skill-audit/](../design/skill-audit/)。**高危收口**:CLAUDE.md 状态节重写(8 skill+P4 待执行 → 9 skill+收口)、README 中英「8 个核心方法论 skill」残留、TODO F052 滞后、D34 归档规则四方同步(全文制)、LN 副本本地化(grill L4/L12 矛盾 + retro 旧词)、grill-with-docs ADR 落点统一 harness 制。**预防治理五项落地**:audit-check.py(计数/状态机器断言,新增第四道门禁)、四方 PR「修订前置检查」节(OD-8 步骤化)、sync-check 双向扫描(含家族特征文件分流)、long-running「治理收尾固定项」(F052 教训机制化)、审查知识归档。**新 OD ×2**:OD-30(计数/状态五处双写单源化待决)、OD-31(跨会话强制 handoff,补充声明新需求)。收尾发现:全局侧 proj-overview/DESIGN.md 被某次 dogfood 错当生成留痕载体(某外部项目 @c8e8202),已抢救迁移至全局侧 DOGFOOD-LOG 并删除错位文件。9 skill CHANGELOG 各落汇总条 + 根 CHANGELOG 中英双落 + 本条。**补注**:governance-history-split P4(F042/F043)收口当时漏记本 log 条目,证据由 feature_list passes/git 08-20 承载,特此补注。

## 2026-09-26:proj-overview v2 规格升级(认读第一入口 + summary 职责,F052)

用户对 v1 产物两不满(mermaid 横向可读性差 / 内容不足以一篇掌握)→ design-Q L0+L1 两层(W00 两波 24 采纳 1 取消;补充声明「不设行数硬性上限」+「认读第一入口:人重载上下文从此开始」)+ grill-Q 九题压测(8 采推荐 + Q7 推翻推荐「认读第一入口」进 CONTEXT + Q4 自定义扩展:OD 加状态字段修源,同类问题全仓检查结论 = 唯 OD 缺)单波收口;13 项修订全执行含 ⚠ 两项(方法论 §3.3.1 行同步 + 修订记录行 / OD 29 条状态字段补齐 open 8·观察中 11·已收口 10,OD 文件头格式说明此后状态必填)。F052 四步:① SKILL.md 五处修订 54 行 + en 回译(stamp 9926b5712b94)+ 双侧同步 0 违规;② ADR-0026 修订注记 + 挑战报告 #三 v2 注记;③ 产物八段式重生成 230 行(ADR 26 / OD 29 全量表,全竖向 5 图,分型自检留痕;TODO 头部漂移自检二次触发 → 人拍板草案转写);④ 治理收尾(根 CHANGELOG 中英双落 / README:129·CLAUDE.md:68·en 两镜像描述同步 / skill CHANGELOG / 本条)+ 四门终验。CONTEXT 新词「认读第一入口」(first-reading entry 待人确认)+「人读派生视图」译名尾注清理。失忆测试窗口自 09-26 重算(≥09-29,三问走三分钟导读档;v2 反馈模板三问预置 DESIGN.md)。设计套 [proj-overview-v2/](../design/proj-overview-v2/)。**同日再修订**:产物落点由 harness/ 移项目根(认读第一入口可发现性,用户裁决;HARNESS-RULES §六落点同步 + 留痕 + 方法论 §3.3.1 路径行 + README/CLAUDE/en 镜像描述同步,视图内链接重算断链 0)。

## 2026-09-25:proj-overview 入库与全链收官(F049–F051,第 9 个 skill)

skill 家族 8→9:skills/proj-overview/(SKILL.md 53 行 + DESIGN + CHANGELOG)+ 全局侧分发洁净同步 + en 首译同批(TRANSLATABLE skills/* 通配实测生效——入库即负翻译义务,欠账窗口 <1 会话即消)。F050 首次 dogfood:harness/PROJECT-OVERVIEW.md 135 行(四层 BFS 分解 + 三条 DFS 关键链),漂移自检分支首次真实触发(TODO 头部滞后 3 处 → 人拍板口述草案转写);逐图渲染验证 4 SVG 过。F051 十处联动:HARNESS-RULES §六新类目(人读派生视图)+ 方法论 §3.3.1 加行(版本内修订 + 记录行)+ README/CLAUDE/CONTEXT 9-skill 表述 + 根 CHANGELOG 中英双落 + CONTEXT 术语「人读派生视图」(译名待人确认)。全局侧 DOGFOOD-LOG 登记(人过目后写入)。四门全绿贯穿。失忆测试窗口自 09-25 起算(≥09-28 人判,结果回写 skills/proj-overview/DESIGN.md)。设计套 [human-project-view/](../design/human-project-view/) + [ADR-0026](../adr/0026-proj-overview-derived-view-route.md)。

## 2026-09-23:human-project-view 设计三层全链(proj-overview skill,挑战三正面回应)

design-Q feature(用户发起:哲学 v7 挑战报告挑战三「元系统膨胀」+ 实践感受「harness 文件人读/AI 读双职责冲突——AI 读要严谨详细重建上下文,人读要认知友好,现状 238 md 致人的注意力不足」)三层问卷 53 要点采纳 50 / 深究 3(L0 W01 十题全采推荐),零逃生舱 → 设计套 [harness/design/human-project-view/](../harness/design/human-project-view/):L0 视图层(只读派生、核心判据「减的负荷 > 加的负荷」、验收锚 = 失忆测试人判非 AI 自评)、L1 契约层(输入·处理·输出三层硬约束 + 选型 14 项含被否决列 + HARNESS-RULES §六新类目 + 联动九处含方法论 §3.3.1 版本内修订加行)、L2 构建层(P0 skill 编写 → P1 本仓库首生成 dogfood → P2 全仓联动,DoD 全脚本化 + 回归项);问卷四份归档 [human-project-view/](../harness/questionnaires/archive/human-project-view/)。skill 定名 **proj-overview**(产物 `harness/PROJECT-OVERVIEW.md`;md+mermaid 首期单格式;BFS 层次分解图 + DFS 每功能逻辑链,混合类型学节点两类边三类;≤250 行 / 图 ≤30 节点 / 图数 ≤12;TODO 头部 = 快照唯一权威源 + 漂移自检提示;完全抽象 + 实例外置;人因四原则 + 文风术语表 20 词内嵌 SKILL.md < 100 行)。挑战报告 #三 反馈行已填;canonical「人读/AI 读分野」论述缓行走独立审查(TODO 在案)。收尾面板裁决:单线程 / dogfood 内建(P1) / **先 grill-Q 压测设计套再实现** / 压测后 long-running 衔接。环境实测:mermaid CDN 可达(jsdelivr 200)+ HTML+mermaid@11 浏览器渲染通过(2026-09-22)。

## 2026-08-26:i18n-support 实现期收官(P3–P5 全绿,首期完成)

long-running 三会话接力:**F046/P3**(五件 en 镜像 1,976 行 + 术语第二批 31 条;七步②.5 首次实证——practical_v1 zh 源缺陷停翻报修;mermaid 转义引号人审实锤 → L1 §3.4 标签引号规则)→ **F047/P4**(八件 SKILL.md en 镜像 1,151 行 + 术语第三批 28 条累计 80;gwd 特例落地;人审裁决 A「文档型围栏块中文文案译出」/ 裁决 B「特例加标准头部」均认可)→ **F048/P5**(CHANGELOG 全译双落(含首期完成条目 append-only 首笔)+ TRANSLATABLE 终扩 + **L0 验收七条终验全过**——⑥ 过期检出二次实测、⑦ en 清点 = 白名单全集 15 件集合相等;收口三件 = 根 CHANGELOG 条目 / 本条 / TODO 块「首期完成,扩面另立」)。en 镜像树 15 件,四门全绿贯穿(i18n 0 / 脱敏 0 / sync 0 / harness 0);术语对照节 80 条为英文翻译唯一事实源。首期后扩面(retro / OD 全量 / archive)另立 TODO,不并入首期;CHANGELOG 逐条追译长期负担回访点在案(L1 §4.3)。

## 2026-08-23:i18n-support 设计三层全链 + dogfood 微闭环(P1+P2)

design-Q feature i18n-support(用户发起,重访 readme-revamp「不做英文 README」已决项)三层问卷全采纳(L0 23 / L1 21 / L2 17,61 条零取消零逃生舱)→ 设计套 [harness/design/i18n-support/](../harness/design/i18n-support/) + [ADR-0025](../harness/adr/0025-english-mirror-drift-governance-integration.md)(英文镜像第三轴:顶级 en/ 镜像树 + en 文件头三字段 + i18n-check 五类漂移检查 + 第四道手动提交门,与双侧同步正交零侵入)+ [CONTEXT「英文术语对照」节](CONTEXT.md)(镜像消歧 2 条 + 首批 18 条)。收尾面板裁决:单线程 / 先 dogfood / 压测 / 衔接 long-running。dogfood 微闭环:P1 机制([i18n-check.py](../scripts/i18n-check.py) T1–T7 自测全绿)+ P2 README 英译(含 mermaid 图内标签译英——人审质询触发 L1 §3.4 修订)+ 规格缺口 3 处回修(白名单随阶段扩容 / 切换行笔误 / mermaid 译图,记 [L2 §6](../harness/design/i18n-support/L2-build-i18n-phases-dod.md));四门全绿(脱敏 0 / 双侧同步 0 / harness 0 / i18n 0)。**grill-Q 压测轮**([grill-i18n-support-w01](../harness/questionnaires/archive/i18n-support/grill-i18n-support-w01.md),10 题:8 采推荐 + 2 推翻——Q2 程序防御 mtime 拒绝、Q9 维持四道门):8 修订全授权执行(锚点降路径级 / --stamp mtime 前置校验 / DoD 清单扩容子项 + 未入册 note 行 / 场景三范围补注 / 七步 ②.5 停翻报修 / grill-with-docs 特例 / 术语按文件批量 / frontmatter 终裁维持),CONTEXT 加「翻译义务清单(TRANSLATABLE)」消歧行;T8/T8b/T9 自测全过,四门复跑全绿。P3–P5 留 long-running。

## 2026-08-19:grill 家族边界与跑偏治理(深钻 → 复压闭环)

grill-with-docs 深钻四分支(认知状态三态接线 / 入口+中途双检测 / 校准闸门+题级 ❌ 标注双件 / 优化回路 [OD-26](OPEN-DECISIONS.md) provisional)→ 包一 skill 规格层落地(grill-Q 族间自检/校准闸门/阻塞性逃生舱分流/质量信号节 + FORMAT 规则 15 ❌ 专属分叉 + with-docs 反向相变)→ [grill-boundary-canonical-w01](../harness/questionnaires/archive/_misc/grill-boundary-canonical-w01.md) 复压(9 题全采纳 + Q8 推翻推荐 → 本文件同步三态)→ canonical 版本内修订(哲学 §3.1 认知状态行;方法论 §4.1 接线 / §4.3 优先级 / §3.3.1 指针 / §八 第 25 条;两文件头修订记录行)。斯多葛视角不落盘(对话层)。OD-4 母本同步(仓库外)累计一笔。

## 2026-08-19:skill 双侧同步机制化

2026-08-18 双侧同步(9 skill 双向合并,commit 4fece7c)暴露「项目内修、全局漏修」空隙(8/14 修订落全局漏项目、8/8 归档断链修复落项目漏全局),机制化收口:新增 [scripts/skills-sync-check.py](../scripts/skills-sync-check.py)(check-only 不选边、裁决例外白名单、EXIT 码供例行)+ CLAUDE.md 铁律第 8 条 + 工具命令节扩为两条(提交前例行,暂不入发布门强制清单);问卷 [confirm-skills-sync-mechanism-w00.md](../harness/questionnaires/archive/_misc/confirm-skills-sync-mechanism-w00.md)(14/14 全确认)。

## 2026-08-14:methodology_v5 升级完成(章节连续化 + 契约优先 + action-Q 入族)

grill-Q methodology-improvement W01 压测(10 题,压测对象 = 哲学 v7 + 方法论 v4 + design-Q 规格,参照 同级对标仓库 治理)产出:① 正文连续编号 §零至§九(v4 映射表在文件顶部)+ 全库引用审查;② §4.3 两族表补 action-Q(修 W02 Q3 漏改)+ CLAUDE.md 协作图补节点;③ §5.3 补「时序纪律」(契约层变更先更新 canonical 设计再动工,ADR-0021 通用化);CONTEXT 补规范导航(含设计套「契约优先」裁决)与「暂定」状态词、ADR-0020 补生态位卡载体裁定、新增 OD-24(全局实验/项目 backup/DOGFOOD 实测双副本策略)。**同轮立项**:design-Q 数字层级改造(Q3-A)、dogfood 最优先 + 定义消歧(Q7-A,冻结新机制新增)、方法论 704 行审计优先(Q4-B)——见 [TODO.md](../TODO.md)。v4 归 archive。

## 2026-08-14:philosophy_v7 升级完成(连续章节 + 双文件交叉治理)

在 v6 基础上建立哲学独立阅读入口,将正文统一为 §一至§五并保留旧编号兼容映射;补 harness 术语边界、current 已知缺口状态、前三学科最小进入/退出模板与代理指标反思边界;哲学 + 方法论成为 canonical 对等双文件,由 [ADR-0017](../harness/adr/0017-philosophy-section-compatibility.md) / [ADR-0018](../harness/adr/0018-canonical-dual-challenge-governance.md) 记录治理契约。v6 归 archive,v7 为 current canonical。

## 2026-08-13:grill-Q philosophy-v5 成稿压测 W01 闭环 + 发布门推送

压测 10 题(Q1 用户裁决更名「第五→第四学科视角」:全仓同步 + ADR-0015/0014 更名注记;Q2–Q10 全 C:§八 修订 9 处),全部执行并验证(脱敏 0 / harness-check 0);OD-1 三道过后推送(7853792..f93cc8b,2 commits);F026 OD-4 母本同步用户仓库外执行销项;feature_list 校正(F002/F004/F005 补 passes)。**剩 dogfood(F006 唯一剩余)**。

## 2026-08-13:philosophy_v6 升级完成(结构过渡 + 方法论治理闭环 + 学科治理路线图)

在 v5 基础上新增全文阅读路线与章节过渡;§8.6 明确为「方法论自身的治理闭环」,加入主张状态模板与「学科 → 治理机制 → 最小产物 → 进入条件」映射;v5 归 archive,v6 随后曾为 current canonical,现由 v7 接替。治理深度仍遵守最小治理切片边界,完整 Level 1/2/3 由 [OD-20](OPEN-DECISIONS.md) 管理。

## 2026-08-11:philosophy_v4 → v5 立论重构完成(安全科学第四学科视角 + 去 AI 黑盒锚点)

经完整 write→review→implement 闭环:grill-Q philosophy-v4(W01/W02,18 处修订)→ discipline-mapping([ADR-0014](../harness/adr/0014-discipline-mapping-strategy.md) 学科挂接分层)→ grill-with-docs(去黑盒 6 点结晶,落 [CONTEXT AI 黑盒节](CONTEXT.md) + [OD-19](OPEN-DECISIONS.md))→ design-Q philosophy-v5([VISION/HLD/LLD](../harness/design/philosophy-v5/) + [ADR-0015](../harness/adr/0015-deblackbox-anchor.md))→ 设计套压测(10 项修订)→ long-running 起草(P1-P5,commit 530d0f4);v4 归 archive。新增 OD-18(学科挂接回顾)/ OD-19(形式化 V&V 缺口);v5 §八「去 AI 黑盒」(三层次 + 正交第一支柱 + 三风险 + 统合对策 + 弹性边界)。

## 2026-08-08:doctor-for-harness 完成(第 9 个 skill)+ harness 治理落地

分层规则权威化([HARNESS-RULES.md](../skills/doctor-harness/HARNESS-RULES.md),ADR-0012/0013)+ 校验脚本 [scripts/harness-check.py](../scripts/harness-check.py)(命名/ADR 编号/归档位置三检查);设计套压测 10 题全认定 + 7 项工件修订执行;格式反馈落地(单波次上限 10 / 小波阈值 3 四副本统一);**归档子目录化**(41 份按 feature/主题迁入 10 子目录 + [archive/README.md](../harness/questionnaires/archive/README.md) 索引);MIGRATION-FLOW 迁移流程沉淀。

## 2026-08-07:design-Q skill 规格整理(skill-spec-revamp)→ 撤销方案 R

骨架增强(HLD/LLD 判别法则 + 反简化最小必含 + 坍缩分档,仅 design-Q)**保留并回灌**;落盘路径配置化(方案 R)**已放弃**([ADR-0011](../harness/adr/0011-abandon-plan-r-hardcode-harness.md)),**回归硬编码 `项目根/harness/`**(design/ + questionnaires/ + adr/);两套 skill(skills/ 与 `~/.claude/skills/`)已重建一致(仅脱敏差),设计套 [harness/design/skill-spec-revamp/](../harness/design/skill-spec-revamp/)。

## 2026-08-05:repo 级设计完成,落地执行中

design-Q 三阶段 + grill-Q 压测 12 项回灌(设计套 [harness/design/repo/](../harness/design/repo/));方法论 + 哲学升 **v4**(受众收窄个人 / 第二支柱机制层对称化 / 哲学三学科化(人因/软工/运筹));harness 区物理分离(docs/design/ + docs/questionnaires/ 迁入);术语治理(8 术语全保留 + 新词三条件门槛)。落地执行 P1–P4 完成(P1 迁移 / P2 术语 / P3 v4 / P4 入口),**P5(ADR-0008/0009/0010)与 P6(发布门 + dogfood)待执行**,见 [TODO.md](../TODO.md)。

## 历史线(2026-07-29 起)

2026-07-29 methodology_v3 完成(ADR-0004/5/6);2026-08-01 action-Q 入库(第 8 个 skill)+ 首次推送;2026-08-04 三块拆分(ADR-0007);2026-08-05 repo 级设计 + v4 + harness 迁移;2026-08-08 doctor-harness 完成(第 9 个 skill);2026-08-11 philosophy_v5(安全科学第四视角);2026-08-13 philosophy_v6(治理进化);2026-08-14 philosophy_v7(连续章节与双文件交叉治理)。2026-10-18 howtospeak 双波压测(Winston 透镜 × 可读性六学科透镜,W01+W02 20 题全闭环):README 承诺式改造 / 方法论阅读路线 + 介质自觉 / OD-32 可读性治理 + OD-33 冷读者轻量机制化 / 冷 AI 双试点通过;问卷归档 howtospeak/。
