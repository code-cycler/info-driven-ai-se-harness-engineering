# STATUS-LOG · 仓库内部工作状态史

## cross-host-meta-methodology 批次 4 ①+② 落地与 Antigravity 实测收口（F097–F099, 2026-12-18, main）

在本仓以 `Antigravity` 为主试宿主完整跑通 `design-Q` → `grill-Q` → `/compact` → `long-running-agent` 闭环并落地批次 4 前半段对象层补位（`F097–F099` 串行提交）：① `design-Q` 第 1–2 步与 `WORKFLOW-DETAILS.md §7` 接入非治理棕地源码反提（与入口校准合停、标准/严格直出 `CONTEXT.md` 并委托 `proj-overview` 刷新双视图、轻量仅进对话与 `L0`、禁建 `current/` 且不碰 `HARNESS-RULES §8`），同步接入 `host-bootstrap` 步 7 桥接与 `project-state`/`RETRO-SKELETONS §5` 微钩（`F097`）；② 一次性合并升级 `long-running-agent/SKILL.md`（控制在 `8719 B ≤ 9420 B`）对齐 `name`/`created_at`/`verification` 四键与 §6 客观验证强制门控及 §7 严格/标准档总览刷新，并联动 `MULTI-WORKTREE.md §2` 与 `HOOKS-GUIDE.md L25` 禁 `HB_SKIP_TESTS=1` 旁路（`F098`）；③ 仅改动的 5 家 skill 追加项目侧 `CHANGELOG.md`，补译 4 件 `en/skills/*/SKILL.md` 并 `--stamp`，完成 4 宿主同步与 5 组脚本 `--selftest` 及 `gate.py check --verbose` 8/8 PASS。**Antigravity 实测四要素**：宿主 = `Antigravity`（`~/.agents/skills/`）、模型与思考强度 = `Google Gemini Hydrogen`（`extra high`）、已验能力 = 原生 `ask_question` + 只读 `research` 子代理红队评审与上下文压缩交接全闭环、诚实边界 = 本仓无外部应用级测试套件，`.agents/hooks.json` 仍标 `unverified` 未实测运行，且尚缺外部真实多模块业务仓多宿主实战（`OD-2` 保持 `open`、`cross-host-meta-methodology` 树保持「活跃」、`TODO` 批次 3/4 保持 `[ ]`）。

## human-context-ergonomics 第一批热修（F091–F096）收口与准备赴双宿主真仓实战（2026-12-17, main）

基于 2026-12-14 `proj-overview v3` 失忆测试实证完成 L0/L1 设计与 6 卷归档（`e871125`），随后严格串行交付 `F091–F096`（全批净增减行数维持为负）：立 [ADR-0037](adr/0037-human-context-ergonomics-and-overview-split.md) 与正典过渡声明并完成 `state.json`/`TODO.md` 去黑话（`F091`，保留批次 3 待真仓核验）；将 `audit-check.py` 升级为五项明文保鲜指纹配 `--selftest` 7/7 全绿（`F092`）；将 `PROJECT-OVERVIEW.md` 重构为极简快速入门、`.html` 升级为跨 6 页点击徽章高亮字典（`F093`）；同步双 `SKILL`、`ENTRY-TEMPLATES` 1A/1B 四意图自纠偏、`README`/`en/` 与四宿主技能（`F094`）；备份 `.bak-2026-12-17` 并经人逐份确认 diff 刷新共链 `~/.claude/CLAUDE.md` 与 `~/.codex/AGENTS.md`（`F095`）；完成 `batch-scan`、浏览器 Q5 检索实测与新老仓全局规则对照核验，待 `OD-1` 人审推送后立即携 `Antigravity` + `ZCode` 进真实业务仓跑通跨宿主闭环并在第二批凭实证重估 `OD-22` 与正典同步。

## 本仓 Git Hooks 实装与脱敏脚本假绿前滚修复(2026-12-12,main)

完成 `f93ed55` 推送至 `origin/main` 并于本仓装入 `.git/hooks/{pre-commit,pre-push}`(原 `.git/hooks/commit-msg` 校验和不变)。实测新装 `pre-commit` 输出暴露两个隐性问题:① [h2-hooks-probe-evidence.md](design/cross-host-meta-methodology/h2-hooks-probe-evidence.md) 第 13 行留有 1 处本地家目录绝对路径;② [scripts/desensitize.py](../scripts/desensitize.py) 检查模式命中后仍返回 `0`,致使 `gate.py check` 误报 `[PASS]`。经人授权 A1 前滚修复后:改写探查文档为波浪线路径 `` `~/.local/bin/claude` ``,修复 `desensitize.py` 检查模式命中退出 `1` 并新增 `--selftest`(4/4 绿)、空键过滤与最长优先匹配;先以未改文档反测验证 `pre-commit`、`gate.py` 与 `pre-push` 均真实阻断(`rc=1`),修复后 8 门与双钩子全绿通过。

## 推送 main 与 cross-host 批次 3(双层门禁模板 + H2 四宿主 Hooks 探测)(2026-12-11,main)

完成 `df2cbf4` 经 `OD-1` 人审推送至 `origin/main` 后，按用户指示先行推进 `cross-host-meta-methodology` 批次 3 模板与 `H2` 多宿主探针：① [h2-hooks-probe-evidence.md](design/cross-host-meta-methodology/h2-hooks-probe-evidence.md) 记录 Claude Code `2.1.281`(`settings.json` 8 事件 `verified`)、Antigravity(核实应用内置 `agy-customizations/docs/hooks.md` 顶层具名 hook 键 + camelCase + `exit 0 deny JSON` 契约，标 `unverified` 待新会话触发)、ZCode(`verified`)与 Codex(`null`)实测结果并同步 `state.json` `host` 档案；② 落地 `skills/host-bootstrap/hook-templates/git/{pre-commit,pre-push}`、无损安装器 `scripts/install-git-hooks.py`(`--selftest` 3/3 全绿)、原生增强目录 `hook-templates/agents/`(`guard_common.py` + 三宿主适配器自测全过)与按需文档 `HOOKS-GUIDE.md`，同步接入 `SKILL.md`/`HOST-MATRIX.json`、`en/` 并分发至 4 宿主；③ 隔离 `/tmp` 跨宿主仓实测 `git hooks` 拦截与放行生效，待人提供真实业务靶仓接入 `H1` 与本仓 `.git/hooks/` 安装确认后推进批次 4。

## 全局诊断与三路线演进(ADR-0034 / 0035 / 0036)全量落地(2026-12-11,main)

基于用户全局批判(人读与 AI 读混杂、掌控视图压缩过度且 BFS/DFS 失真、治理冗余与「第一性原理 / 质疑问题 / 二阶影响 / 反方压测」四提示词缺口),经多轮 `grill-with-docs` 深钻定调并在本仓顺序落地三路线改造:① 路线 A([ADR-0034](adr/0034-dual-modality-info-architecture-and-overview-v3.md)):建立冷热与双模三分野,`TODO.md`(634 行→31 行)与 `OPEN-DECISIONS.md`(拆为 20 活项 + 16 条 `OPEN-DECISIONS-ARCHIVE.md`)完成热剥离,`state-db.py` 精简 `state.md` 去掉全量路径长表,重写 `proj-overview` v3 取消硬上限并生成全新 `PROJECT-OVERVIEW.md` + 自包含 `PROJECT-OVERVIEW.html`(`desensitize.py` 扩展扫 `*.html`);② 路线 B([ADR-0035](adr/0035-four-epistemic-guardrails-and-intent-routing.md)):正典 `methodology_v5` / `philosophy_v7`、`practical_v1`、`README`、`CONTEXT` 与 6 个问答/执行 skill 完成 `D0` 问题重定义、第一性原理排障、`D9` 二阶演化影响、复杂度对冲、有据红队影子及四意图导览同步修订(`skill-budget-check.py --strict` 0 阻断);③ 路线 C([ADR-0036](adr/0036-governance-slimming-gate-and-engine-fences.md)):立 `scripts/gate.py`(`check`/`sync-engine`/`sync-skills`),修 `audit-check.py` `F` 编号误报正则,将 `.claude/{feature_list.json,claude-progress.txt}` 迁入 `harness/`,收敛 `i18n-check.py` 至对外面并将 3 份内部英文译本按硬遗忘迁入 `waste/en/`(`waste.log` 留痕 + `state-db.py retire` 首次实演),四套问卷引擎公共段接入 `<!-- engine-common:* -->` 围栏并向 4 宿主完成同步,最终经 `gate.py check` 与状态机投影完成全仓收口。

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

---

## 附:TODO.md 历史已完成批次完整冷归档(2026-07-28 至 2026-12-11,ADR-0034 冷热剥离)

> 本附节完整承接自项目根 `TODO.md` 剥离出的历史已完成批次与演进流水(原文保留、相对链接对齐 `harness/` 基准,守护铁律 3 原始信息零丢失)。

### 已完成(2026-07-28 建仓)

- ✅ 定名 `info-driven-ai-se-harness-engineering`(双支柱方向:信息驱动 × AI+软件工程 = 驾驭工程)
- ✅ 本地建仓 + 目录结构 + README / LICENSE(双协议) / .gitignore
- ✅ 复制 7 个核心方法论 skill + methodology_v2 + 归档问卷
- ✅ 脱敏脚本 [scripts/desensitize.py](../scripts/desensitize.py) + 机械脱敏(skills 39 处 + v2 3 处,**脚本 0 命中**)
- ✅ methodology_v2 订正(3 处立论改写 + v1 断链处理)
- ✅ ADR-0001/0002/0003 + OD-1～9 + CONTEXT 迁移(脱敏重写、重编号)

### 待办(新会话 design-Q 起点)

#### 🟣 cross-host-meta-methodology:跨工具元方法架构升级路线图(2026-12-06 grill-with-docs 九题深钻定调,ADR-0033)

> 来源:2026-12-06 `/grill-with-docs` 跨工具与元方法全面诊断 + Q1–Q9 决策树人审裁决,架构锚点已落 [ADR-0033](adr/0033-cross-host-meta-methodology-architecture.md)、[CONTEXT.md](CONTEXT.md) 与 [OD-2](OPEN-DECISIONS.md)。目标:把本项目从「Claude Code 绑定的文档治理仓」升级为兼容 Claude Code / ZCode / Codex / Antigravity 等多工具、可独立分发到各类业务项目的通用元方法。2026-12-06 启动 design-Q 全四批次总设计(slug = `cross-host-meta-methodology`,L0+L1+L2 三层多文件,前置放权整包启用 D1–D3);L0-W00 18/18 全采纳(4 单向门显式确认 + 补充声明纳入「影子机制交互优化」),影子一致率 5/18≈28%(揪出 4 处实质纠偏与 2 条整体遗漏盲点);因连续 4 波零取消,L0-W01 切换「不预勾」对照一轮。

- [x] **L0-vision W00 作答 + 初稿落盘 + 归档毕**(2026-12-06:18/18 全采纳,4 条单向门显式确认;补充声明新增「影子机制交互优化」入范围;[L0 初稿](design/cross-host-meta-methodology/L0-vision-cross-host-meta-methodology.md) 落盘 + [W00 与影子卷](questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L0-vision-w00.md) 归档 + archive 索引同步) → 核验:✅ L0 七必含框架在位,待 W01 收口 5 个动态盲点后过 L0 层闸门
- [x] **L0-vision W01 正式问卷收口 + L0 层闸门毕**(2026-12-08:6 题不预勾对照轮——Q1-C/Q1.1-C 影子双入口交互落 design-Q+retro-Q / Q2-C 在途小批分流吸收 / **Q3-A 非推荐:本仓 docs/CONTEXT·OD 迁 harness/ 并合并双入口** / **Q4-A 非推荐:仅锁红线①②,其余 6 项下放 L1/L2** / Q5-D L2 按批次拆两份+en 双轨回译 + 吸收影子盲点 2/3,盲点 1 三宿主共链留 L1;推荐率 4/6=67% 打破连续 4 波零取消惯性;L0 层闸门无补充定稿,自检命中 4/5 确认进 L1 + 两份 L2,L1 W00 继续不预勾) → 核验:✅ [L0 定稿](design/cross-host-meta-methodology/L0-vision-cross-host-meta-methodology.md) ⏳ 清零 + W01 双件归档 + 树节点活跃
- [x] **L1-contract 契约层设计与层闸门毕**(2026-12-08:W00 不预勾单波收口——主清单 12/12 + 批量区 7/7 + 尾部改采影子 9/9 + 源码实测盲点 5/5 全部显式勾选;新影子增量交互 dogfood 一次成功;六必含全覆盖 + 12 项硬约束 🔒 + 7 组被否决选型;L1 层闸门无补充定稿,3 条单向门最终措辞复核确认) → 核验:✅ [L1 定稿](design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) + W00 双件归档
- [x] **L2-build-batch1-2 构建层设计与层闸门毕**(2026-12-08:W00 不预勾单波收口——主清单 11/11 + 批量区 6/6 + 尾部改采影子 9/9 + 源码盲点 5/5 全显式勾选,按 L1 §2.11 线性覆写规则以影子升级版为准;拆 10 条串行独立可测 feature P0-1 至 P5 + 7 门终验 + 5 组仓外实测 + Batch 3–4 四项解锁闸门;L2 层闸门无补充定稿) → 核验:✅ [L2-batch1-2 定稿](design/cross-host-meta-methodology/L2-build-batch1-2.md) + 三层设计套齐 + 8 份问卷全归档
- [x] **design-Q 收尾面板四裁决**(2026-12-08):单线程串行(无 worktree)/ dogfood 随 P5 内建 5 组 `/tmp` 仓外实测同步验证(免单开轮)/ **接受 `grill-questionnaire` 单波对抗压测**(对象 = L0 + L1 + L2-batch1-2 三层设计套)/ **压测毕衔接 `long-running-agent` 规划段**(反推 10 条 feature 落盘,暂不动代码) → 核验:✅ design-Q 三层全链收口,转 grill-Q
- [x] **grill-Q 压测三层设计套 + R1–R8 回灌毕**(2026-12-08:代码库绑定模式单波 8 题全答——Q1–Q7 全 C、Q8-B 非推荐,0 跑偏 0 逃生舱,D1–D8 全覆盖 + S1–S10 全审视;分层授权 R1–R4/R7 + ⚠ R5/R6/R8 全部落地回灌 L0/L1/L2-batch1-2,[归档压测卷](questionnaires/archive/cross-host-meta-methodology/grill-cross-host-meta-methodology-w01.md)) → 核验:✅ write→review 闭环毕
- [x] **long-running 规划段落盘**(2026-12-08:从压测回灌后的 [L2-build-batch1-2](design/cross-host-meta-methodology/L2-build-batch1-2.md) 精确反推 [feature_list](../.claude/feature_list.json) **F081–F090** 共 10 条串行独立可测功能项——F081 P0-1 同步过滤与 6 文件清理 / F082 P0-2 全局写作规范 / F083 P1-1 三脚本入包与安全重建 / F084 P1-2 计数回迁与规则同步 / F085 P2 本仓原子标准化与双入口合并 / F086 P3 矩阵实测与围栏落地 / F087 P4a 预算门禁脚本 / F088 P4c 影子交互引擎与 3 家分叉 / F089 P4b 11 Skill 瘦身解耦与非主文件纯度 / F090 P5 速查附节+集中回译+7 门终验+5 组仓外实测;树节点 links 回填断言④过;不动任何实现代码,停在实现停点待人裁决) → 核验:✅ feature_list 总 90 条(F081–F090 均 passes:false) + 全门绿
- [x] **批次 1 · 跨工具原语解耦与自包含打包(底座毕,2026-12-08 F081–F086/F088–F090)**:① `HOST-MATRIX.json` 拆分 `entry_doc` 三字段并填实 `zcode`/`claude-code`/`codex`/`antigravity` 四宿主静态 `primitives`,`ENTRY-TEMPLATES.md` 收口 4 组抽象短句单源与 `realpath` 归组 `hb` 围栏模板 ② 11 个分发版 `SKILL.md` 清零单一工具硬编码(`AskUserQuestion`/`SendMessage`/`/compact`/`CLAUDE.md` 等),改写抽象意图与纯文本降级路径 ③ `state-db`/`state-check`/`harness-check` 迁入 `skills/*/scripts/`(`--repo-root`/动态 `role-rules.json`/`DB_VERSION=2`/双 `feature_list` 阻断),仓根降为 `stderr` 薄转发,`audit-check` 恢复家族计数 ④ `skills/` 断链与缓存过滤修复(4 宿主 `skills-sync-check` 0 违规)、本仓 `docs/{CONTEXT,OPEN-DECISIONS}` 原子迁 `harness/` 且 `AGENTS.md`/`CLAUDE.md` 单源合并 → 核验:✅ 4 宿主同步 0 违规 + `/tmp` 5 组仓外独立脚本实测全绿
- [x] **批次 2 · SKILL.md 机械预算门禁 + 项目三档治理声明 + 影子增量(毕,2026-12-08 F087–F090)**:① 新增 `scripts/skill-budget-check.py`(`--strict` 0 阻断 0 警戒 + 8 组自测):11 条 `description` 由 5,575 字压至 1,961 字(≤2,400),5 份超 10 KiB `SKILL.md` 拆参考件压至 4.7–8.16 KiB,11 份 `CHANGELOG.md` 先迁后删,非 `SKILL.md` 纯度清洗 ② 项目 `hb` 围栏新增 `- 治理档位:`(本仓=严格),全家族嵌入轻量/标准/严格三档裁剪表 ③ `design-Q`/`retro-Q` 落地影子双入口增量区+3 级解析优先级与 3 家 `FORK-NOTES.md`、`CONTEXT.md` 附节与 `en/` 集中回译 → 核验:✅ 终验门 + `/tmp` 空项目轻量推演与四宿主 `hb` 渲染全绿(**批次 3–4 解锁四项硬实测待做**:销项 H1 靶仓与基线、H2 双宿主 Agent Hooks 实测、跨宿主连通冒烟、人审决定本批合入 `main`)
- [ ] **批次 3 · 双层确定性门禁落地(承接「hook 轨立项」)**:① 底线层 = 全工具通用的 `git hooks`(`pre-commit` / `pre-push`)+ 独立 CLI 校验器(强跑脱敏、断言与项目测试),提供一键安装指引并入 `host-bootstrap` ② 可选增强层 = 为支持原生 Agent Hooks 的宿主(Claude Code / ZCode / Antigravity 等)提供可选模板,专注会话中途拦截(`--no-verify` / 禁区写入 / Stop 收口提醒) → 核验:至少在 2 个不同宿主下实测 git hooks 拦截生效 + 无原生 hooks 宿主平滑降级
- [ ] **批次 4 · 对象层补位与真实代码仓跨宿主实战(关闭 OD-2 路径)**:① 补「棕地源码反提」前置步骤并入既有接入流程(不增第 12 个 skill、不建 `current/` 活文档层) ② feature 合并收口加入刷新 `PROJECT-OVERVIEW.md` 与 `CONTEXT.md` 的触发/提醒机制(解决派生视图长期滞后) ③ 合并挂账 b:将 `long-running-agent` 默认产物从 `.claude/` 迁至 `./harness/` 并补最小客观验证条款(真实构建/测试命令与退出码证据、禁改断言凑通过) ④ 选一个真实业务代码仓在 ≥2 个宿主(如 Claude Code + Antigravity / Codex)跑通完整闭环 → 核验:真实代码仓多宿主实战报告落盘 + 回评并推进 OD-2 收口

#### 🟣 global-agents-language:全局 AGENTS.md 写作语言规范(2026-11-07 design-Q L0 定稿,单层交付)

> 来源:用户发起「全局 AGENTS.md 优化方向,痛点 = skill 生成文档 AI 不说人话,反馈看不懂后改大白话才好转」。= OD-32 触发②的正式立项(全局侧,闸门裁定「全局为主 + OD-32 联动注记」)。L0-W00 18/18 全采(主清单 11 + 批量区 7 整包;影子一致率 8/13≈62%,3 条框架新论点采纳并入);层闸门无补充,单层定稿。[L0 层文件](design/global-agents-language/L0-vision-global-agents-language.md) 含新节全文草稿(唯一措辞权威)。**与 external-benchmark 块「问卷引擎可读性更新批·立项候选」的关系 = 互补不重复**:本批落全局底线(读者用途制分档 + skill 输出同受约束),该候选①(CONTEXT 可读性基线增补)立项时引用本批结论对齐,勿另立冲突表述。

- [x] **实施批(顺序执行毕,2026-12-08 P0-2 / grill R5 按 realpath 独立落地)**:①备份 `` `~/.claude/CLAUDE.md` ``（`~/.zcode/AGENTS.md` 与 `~/.gemini/GEMINI.md` 软链共用）与 `` `~/.codex/AGENTS.md` `` → `.bak-2026-12-08` ②两文件均于首行后写入「AI 写作语言规范」新节全文 ③按实态条件顺改仅存在 `# skill 触发边界` 的 `` `~/.claude/CLAUDE.md` `` 两处滞后（`harness/questionnaires/archive/` ×2 + `L0-vision → L1-contract → L2-build` LN 制，不越权搬运至 Codex） → 核验:✅ L0 验收 1–5 全绿（hb 围栏字节 0 改动）;待下方 dogfood 验收 6
- [x] **grill W01 压测落盘与全局入口更新毕**(2026-12-11:人裁 TODO 按用途切分 / 全量修订 / 仅 L1·L2 写被否决替代方案 / 归档;L0 与 CONTEXT 中英更新;全局两实体存 `.bak-2026-12-11` 并经人确认 diff 写入;问卷归档 `archive/global-agents-language/`) → 核验:✅ 压测 10 题闭环 + 4 宿主软链不断 + 问卷入 archive
- [ ] **dogfood 验证(验收 6)**:下次任一 skill 产出问卷/层文件/处理报告按新规范自检后交付 → 核验:工件过三条规则 + 报告含质量信号计数 + 用户未再喊「说人话」(失效信号未触发则闭环)

#### 🟣 external-benchmark:外部基准调研改进批(2026-11-07 W00 批量区整包采纳落盘;主清单 A1–A4 按补充声明「暂不决策」待人重呈现)

> 来源:design-Q 轻量管道 dogfood(delegate 白名单包整包启用首跑)。三线调研 47 条 + 6 源核实,[research-notes](design/external-benchmark/research-notes.md);影子卷首跑:一致率 8/13≈62%,抓出出题方与已决事项冲突 1 例(OD-29)——影子机制(F078)有效性首证。**可读性事件**:主清单被反馈「不知道在讲什么,描述太模糊」(OD-32 触发②命中注记;批量区表格形态可读——同文件内形态差 = 可读性归因线索)。

- [x] **主清单 A1–A4 决策毕**(2026-11-07 大白话重呈现面板四裁决:#A1 采纳(纯记录,已落 OD-29 备料注记+候选切片)/#A2 采纳(体量判据行,已落用户级全局路由表)/#A3 采纳(断言候选三评,已落本块行动行)/#A4 **案一**(回评观察,不立即加门槛——抽样式门槛留待回评数据触发,记 OD-14 试点段);首次呈现因描述可读性不足按补充声明「暂不决策」转重呈现(OD-32 触发②命中注记在档)) → 核验:✅ 四项裁决全落盘
- [ ] **沉淀草稿区实践先行(#B2)**:下次问卷处理报告直接附 ADR/OD/CONTEXT diff 草稿(含目标文件与插入位置),试一次再定是否进规格 → 核验:下次 design-Q/retro-Q 处理报告
- [ ] **EARS 试写(#B7)**:下次 L0 起草验收标准时按 WHEN/IF/THEN 句式试写一次,回评后再定是否进 FORMAT → 核验:下次 L0 问卷
- [ ] **机械断言候选三评(#A3 采纳)**:①TODO 追踪行 F 编号格式 lint(decision-unburden 治理回写批 audit 误判实例——非追踪行避免出现 F 编号字样)②OD 状态字段枚举与日期完整性③ADR 相对链接存活——逐项评估进 harness-check/audit-check(断言失败消息带修复指引,OpenAI 先例;不引入 CI;「谁来 lint 检查脚本自身」记已知缺口注记) → 核验:断言批实现时
- [ ] **awesome 收录行动(#B10)**:方法论稳定段后提交 awesome-spec-driven-development / awesome-claude-code 收录(OD-6 市场验证路径;脱敏门先行) → 核验:方法论稳定段
- [x] **delegate 文卷索引(retro Q10 裁决 = c 两者都要,2026-11-07)**:①delegation.md 头部「一页速览」已随 retro 落盘 ✓ ②delegate SKILL 索引节(`## 文卷速查索引`)已于 2026-12-08 F089 落盘并同步 4 宿主与 CHANGELOG ✓ → 核验:✅ 双端索引齐备(在途小批收口)
- [ ] **long-running-agent 默认文件位置改 `./harness/`(挂账 b,retro Q9b 裁决立行)**:skill 规格层(`SKILL.md` 默认路径 `harness/{feature_list.json,progress.txt}` + 单行 `<!-- compat: -->`)已于 2026-12-08 跨宿主底座改造先行落地;真实仓实例迁移与 `verification` 客观验证条款留批次 4 闭环 → 核验:批次 4 实现时
#### 🟣 questionnaire-readability:问卷引擎可读性更新批(2026-11-20 W00 主清单 5/5+批量区 7/7 全采+小波一裁,L0 单层定稿)

> 来源:external-benchmark retro 范式级裁决(Q3/Q4 大白话范式 + 补充声明三条)+ 影子整体批评(影子三家缺位)。[L0 层文件](design/questionnaire-readability/L0-vision-questionnaire-readability.md) 含全部修订条文草稿(唯一措辞权威)。影子一致率 9/12=75%,3 条分歧全吸收(影子时序第三方案胜出);补充声明格式反馈 = dogfood 首个形态数据点(长文本表格观感不佳 → 后续主清单改分段)。

- [x] **实施批(照 L0 实施清单 1–8 执行毕)**(2026-11-20 提交 2a4f104 实已落地、2026-12-08 P0-1 逐条复核补勾):CONTEXT 分档制 / design-Q 三件(文风三规则+自包含+解析两条+出题自核+影子时序并行版) / retro-Q 预勾翻转+影子接入 / action+grill 共享修订+观察项 / 四家 CHANGELOG / OD-32·OD-14 注记 / state / 4 宿主分发 / 归档 → 核验:✅ L0 验收 9 条全中 + skills-sync-check 0 违规
- [x] **readability-engine W01 压测与引擎同步毕**(2026-12-11:引擎两件入不强制档 / `en/` 豁免 60 字上限并修正英文误写 / 影子 10 分钟超时补跑与缺席兜底 / 出题自核加关键词 grep OD / 表格仅「来源」列豁免代号上限 / `audit-check.py` 增 60 字与 120 字非门禁扫描 / 四家引擎与 `en/` 同步 4 宿主 / 问卷归档 `archive/questionnaire-readability/`) → 核验:✅ sync-check 0 / budget-check --strict 0 / i18n-check 0 / audit-check exit 0
- [ ] **dogfood 形态验证(#B7,持续采集)**:「并列信息优先表格」暂不写死 FORMAT;采集「看不懂/太绕」反馈按形态计数——已录 4 数据点(L0「dogfood 形态数据」节:短条目表格正反馈 ×2 / 长段落决策卡失败 / 长文本塞表格观感差);下次 design-Q 问卷主清单改**分段形态**采集 → 核验:数据够人裁决时
- [ ] **预勾设防观察(连续 3 波零取消警告已发,记 OD-14;2026-12-11 Q5-D 升格必做)**:`cross-host` L0-W01 已完成一次不预勾对照轮,后续下波再零取消则**强制**关闭预勾一轮对照,`retro-Q` 运行 3 次复盘后强制再评 → 核验:下次 `retro-Q`/`design-Q` 处理报告与第 3 次复盘日落节点



> 来源:用户发起「本项目人决策负担太重」→ 谱系讨论后裁决采用方案①(问卷决策分级,文字标签)②(预勾 opt-in → 默认开,限双向门)③(本仓 delegation.md 破冰,OD-23)+ 指示调研外部先例完善 delegate(插入主循环 + 问卷家族循环开始前放权询问)。外部调研 37 条已留档 [research-notes.md](design/decision-unburden/research-notes.md)。三层问卷全链:L0-W00 22/23 + L0-W01 六题 + L1-W00 **18/18 全采**;**W00 补充声明(L1)定位扩展**:本项目面向一切类 Claude Code 工具,通用治理主锚 = AGENTS.md,按工具选默认文件。

- [x] **W01 作答 + 处理毕**(2026-11-04:Q1-D 检测三分支+防打扰衰减 / Q1.1-B 起草提议锚 L0 层闸门 / Q2-B 影子 diff / Q2.1-B 中立背景包 / Q2.2-B 全波次(非 ★,知情接受 token 翻倍,成本回评挂 OD-14) / Q3-B 放权双轨;补充声明三条全落 S6——subagent 版问卷去 ★ 去推荐理由去排序锚定,允许创造性回答(可多选/合成选项),定位 = 独立第二意见而非拟人模拟;双问卷归档 + state 355 实体全绿) → 核验:✅ L0 定稿 ⏳ 清零 + state-check 无提醒
- [x] **L0 层闸门 + 树节点毕**(2026-11-04:无补充过闸;自检①③命中加 L1 与 W00#2 一致;decision-unburden 树节点建立 status=活跃,mainline 切换,note 含 L1 入口校准沿闸门第二问) → 核验:✅ state 355/树 5 全绿
- [x] **L1-contract 契约层定稿**(2026-11-04:W00 **18/18 全采**→无 W01 直接定稿(全采先例);[L1-contract-decision-unburden.md](design/decision-unburden/L1-contract-decision-unburden.md) 六必含全覆盖——模块四件 M1–M4/接口契约十条(🔒硬约束六:分级判据/批量区格式/delegation.md schema/收回条件参数/主循环协议节/双版问卷+diff 判定)/选型五组含被否决/部署三宿主+分发洁净/ADR-0032 识别/实现批六步;**补充声明修正要点 11**:协议节主锚 AGENTS.md(通用,类 CC 工具默认读)——CLAUDE.md 为 Claude Code 入口,入口结构完整分治为演进方向不混批) → 核验:✅ 六必含 + 补充声明两件全落 + state 357 无提醒
- [x] **grill-Q 压测 + 修订执行毕**(2026-11-05:单波 10 题 10/10 全采★,零逃生舱零跑偏,D1–D8 全覆盖+关键声明 10/10 审视;压测修订 R1–R10 全执行(用户授权,R8 ⚠安全两条全采纳:delegation-log 纳入 push 前语义人审 + AI commit 前词表自查转人审);L0 四处/L1 六处修订在档,[归档问卷](questionnaires/archive/decision-unburden/grill-decision-unburden-w01.md)处理报告含 R1–R10 清单) → 核验:✅ write→review 闭环毕 + state 359 全绿
- [x] **long-running 规划段落盘**(2026-11-05:从 L1 六步反推 [feature_list](../.claude/feature_list.json) **F075–F080**——F075 M1 引擎规格修订批 / F076 M2 delegation 破冰批(含人审定稿)/ F077 M3 主循环协议批(AGENTS.md 正文+声明修订 R2)/ F078 M4 影子机制批 / F079 治理回写八件批 / F080 收口+终验六门;单线程串行依赖链;树节点 links 回填断言④过;**实现停点裁决 = 压缩后继续**(/compact 后从落盘文件重建:F075 起 + L1 六步 + 本块)) → 核验:✅ feature_list 总 80 条 + state 359 全绿
- [x] **F075 M1 引擎规格修订批毕**(2026-11-05 压缩后恢复会话,P0;①FORMAT 新增「决策分级与置信度标注」节——四级文字标签 🔴🟡🟢⚪ 文字在前+判据两条(单向门六项完整枚举/跨文件联动 ≥5 处)+误判 ≥2 次强制升中风险不回降(R5 判据锚人显式行为:批量区挑出经 W01 人改非默认 或 W00 留空人裁与默认相反)+W00 模板新增「低风险批量区」节(无勾选框+整包确认勾+`挑出:#BN` 语法)+规则 2/13/16 置信度引用与批量区;②预勾翻转 opt-in 默认关→**默认开**(OD-14 第三轮,ADR-0032;FORMAT 规则 13/16+两模板作答规则+PROCESSING 设防节+SKILL preview/作答/统计行全线,opt-in 残留 0;单向门原文保留+三设防保留);③批量区挑出率并入取消率统计(设防 1/3 扩展);④SKILL「delegate 白名单接口」重写为**前置放权询问三分支**(无→提议起草锚 L0 层闸门/有且 enabled→问白名单包确认/有但 disabled→静默)+defer_counters.proposal·enable 防打扰衰减(各 3 次静默第 4 次重置,文件缺位期退化每会话至多一次)+grill-Q 例外注记,替换「人当次会话明示」被动条件;⑤OD-8 四方——grill-Q 有意分叉(预勾维持 opt-in 关,防压测被默认值殖民)/retro-Q·action-Q 待同步注记挂 OD-14 试点回评,四份 CHANGELOG+三份 FORK-NOTES 留痕;⑥en 三件回译(SKILL 更新 df84d42eb571+FORMAT/PROCESSING 新建 c6c8efb0179d/ef9c52cb79a9)+TRANSLATABLE P6 扩容) → 核验:✅ grep 九项全中(四级标签 ×15/批量区/默认开三件/置信度/误判判据/六项枚举/放权询问/分叉/opt-in 残留 0)+ sync 0(三宿主分发含 FORK-NOTES 三份)+ i18n 0(en 20 件)+ 脱敏 0 + state 361 全绿
- [x] **F076 M2 delegation 破冰批毕**(2026-11-05,P1;①delegation.md 起草落**项目根**(R10:沿 delegate 探测路径契约,不迁 harness/ 理由见 L1 §M2-1)——frontmatter 三字段(enabled/mode:strict/defer_counters 空对象)+白名单三类 D1 commit 措辞(人改写 1 次即停+R8② 写 commit 前自查脱敏映射词表命中即转人审)/D2 问卷归档(错位 1 次即停+README 表同步义务)/D3 TODO 条目化(累计 2 次即停)(L1 §M2-2 阈值差异=可逆性/误判可见性)+禁区(安全关键含脱敏映射表/合并发布含 push 与发布 DoD/产品意图含 canonical·L0·L1·ADR/删除类/单向门六项全枚举/自分类/判断权)+待放权清单节(§4.5 其余三类为建议升级候选)+R4 机器可写豁免注记;②delegation-log.md 首建(五字段表头+R8① push 前语义人审注记+R8② 条目义务);③**人审定稿 AskUserQuestion 四裁决全确认**(D1/D2/D3 逐类+禁区+定稿即激活)→ enabled: true + Changelog 首条(发起=人);④delegate SKILL 双轨修订——§2 建议升级改**记账不打断**+新增 §3.5 放权面板(≥4 项批量面板三态/≤3 项快问,触发=retro·任务结束·层闸门)+铁律 5 defer_counters 豁免+R8② 词表自查+文件约定表/模板同步(defer_counters 字段+待放权清单节);⑤en 回译 delegate SKILL(0806ee087a47)+三宿主分发(SKILL+模板);⑥delegation-log **首条留痕**(D1 本批 commit=OD-23 首实例,词表自查零命中)) → 核验:✅ grep schema 字段/三收回条件/记账面板/豁免/词表三文件全中 + sync 0 + i18n 0 + 脱敏 0 + state 363(delegation 双件 role=治理)
- [x] **F077 M3 主循环协议批毕**(2026-11-05,P2;①AGENTS.md 头部声明修订——「路由文件,零内容 = 零漂移」→「**通用治理主锚 + 仓库入口路由**」双职能(R2:面向一切类 CC 工具,跨工具通用治理节落此文件,防「零内容」自相矛盾文件入库)+ 新增「决策点协议」节**正文三句**(查 delegation.md 存在且 enabled → 白名单内且 active 自主执行+立即写 log / 白名单外·禁区问人+建议升级记账不打断 / 缺失或开关关全部问人)+ **HOST-MATRIX entry_doc 单源锚定**(R9:按工具选默认文件的数据源 = host-bootstrap HOST-MATRIX.json entry_doc,claude-code→CLAUDE.md,zcode/codex→AGENTS.md;新宿主走未知宿主协议不新造映射)+ EN note 注释级;②CLAUDE.md——「决策点协议」引用节(指向 AGENTS.md 主锚,含与铁律 1 关系句:白名单 = 人预先显式批准,自主执行仍在人授权框架)+ 协作图 DEL 节点注记协议入口 + 落盘速查表 delegate 行补 defer_counters·待放权清单 + EN note;③R7 核查 = CLAUDE/AGENTS **不在 TRANSLATABLE 清单** → 镜像义务按 L1 收敛条款自动收敛为英文注释级(EN note 两处),不凭空扩大翻译面) → 核验:✅ grep 协议三句(全部问人/立即写/记账不打断)+双职能声明+entry_doc 锚定句全中 + 链接目标在位 + i18n 0 + 脱敏 0 + state 363
- [x] **F078 M4 影子机制批毕**(2026-11-05,P3;①FORMAT 新增「影子卷(第二意见代答)」节——`-shadow.md` 命名同波编号+**去倾向化双层定义**(R6:结构性倾向必去 = ★·推荐理由·推荐后置排序→选项语义自然序;信息性材料保留 = 利弊注释·出题依据;绝对中立不可实现→可操作化 = 去结构锚定+影子被告知材料性质)+两波形态(W01+ 去逃生舱留自由书;W00 主清单与批量区均**隐去默认倾向列**只留决策点+来源)+影子卷随主问卷同批归档;命名行/归档行同步;②PROCESSING 新增**diff 判定节**——实质立场比对(影子立场与主 agent 默认/推荐不同 或 影子提出未列新论点 = 分歧;表述差异不算)+「影子分歧」节四列格式(题号/影子立场/人默认/一句差异)附录主问卷尾部人先看后答+一致率/分歧率回 OD-14/OD-13;③SKILL 新增「影子卷生成与 spawn」节——时序链(主问卷→影子卷→spawn→diff 附录→才交付人)+**R6 指令句锚文**(独立评审/零主会话上下文/中立背景包=去倾向问卷+CONTEXT+已定稿层文件/不强制单选可多选可合成可自由书/选项注释与出题依据为出题方陈述可质疑可不理会)+全波次(W00 与 W01+)+token 成本翻倍知情注记;④en 三件同批回译(e204e59d2d35/cd258cf80e15/906bc3a8c7de)+三宿主分发;⑤CHANGELOG 留痕) → 核验:✅ grep 六组全中(-shadow ×2/双层定义 ×2/diff 判定/指令句/时序/全波次三件)+ sync 0 + i18n 0 + 脱敏 0 + state 363;试点两 feature 实证 = 后续自然使用(验收 9 后半,非本批 DoD)
- [x] **F079 治理回写八件批毕**(2026-11-05,P4;①**OD-27 → 已收口**(状态改定+✅收口段:载体 = ADR-0032 + F075/F076;残余张力由分级机制消解——批量区使 init 场景从逐条问收敛整包勾+前置放权询问覆盖无文件场景;原三触发关切由挑出率设防/OD-23 pilot/CONTEXT 成对消歧承接);②**OD-14 第三轮修订**(预勾翻转记录+ADR-0032 承载摇摆史+新设防指标:批量区挑出率并入取消率+影子一致率+重访触发增补:design-Q 试点两 feature 回评四指标+token 成本收益,retro-Q/action-Q 同步随评);③**OD-23 首实例注记**(观察中保持——本仓 delegation.md 定稿激活+log 首条 cff6a9a;「首批三次运行」计时起点 2026-11-05;retro 数据路径:升级问人率/事后否决率/误判收回/疲劳对比;关联补 ADR-0032+delegation.md 链接);④**OD-1 发布 DoD 增补两条**(R8①:delegation-log 全文纳入 push 前语义人审;R8②:AI 写 commit 前自查脱敏映射词表命中即转人审);⑤ADR-0032 状态复核毕(accepted+相对链接全在位);⑥**CONTEXT 新增「决策减负术语」节五词条**(决策分级四级标签/automation bias·橡皮图章含 Felt 外推边界注记 R1/LOA·L4-L5 分界/放权询问/**单向门清单↔永不下放清单成对消歧** R3:同源枚举两层用途——前者出题分级判据后者下放禁区判定);⑦log 首批=F076 已落+research-notes 已随设计链入库(b93f50f);⑧retro-Q 挂账候选 a 注记(经待放权清单记账);en 回译 CONTEXT(ebbc85b5347d)+OPEN-DECISIONS(7166ddcdc78c)四条增补段) → 核验:✅ grep 五词条+成对消歧 ×3+OD 三修订+DoD 增补全中 + i18n 0 + 脱敏 0 + state 363
- [x] **F080 治理收口毕**(2026-11-05,P5;CHANGELOG 中英双落(决策减负机制链四段条目:design-Q 六变化/delegate 双轨/治理结构 AGENTS 双职能+决策点协议+delegation 首实例/术语与决策记录)+STATUS-LOG 追加全批状态史;树节点 decision-unburden → **合并**(ended 2026-11-05,note 全链记录;mainline 保留指向最近合并主线);meta status_line/next 更新(OD-14 两 feature 回评/OD-23 三次运行窗口/挂账 abc);delegation-log 第二条留痕(F080 commit,D1);终验六门复跑全绿) → 核验:✅ sync 0 / i18n 0(en 22 件)/ harness 0 / 脱敏 0 / state 363 无提醒 / audit 0(顺修:挂账行「F079 注记」字样触发 audit 误判,改无编号表述清零)
- [x] **实现批义务(验收 10 条,L0 已定;执行序 = L1 六步)**:①~~M1 引擎规格修订~~(F075 毕)→ ②~~delegation.md 起草+人审定稿~~(F076 毕,log 首条已随批兑现)→ ③~~AGENTS.md/CLAUDE.md/en 协议节~~(F077 毕)→ ④~~影子机制~~(F078 毕)→ ⑤~~治理回写八件~~(F079 毕)→ ⑥~~终验六门~~(F080 毕) → 核验:✅ 验收 10 条全达成(1 分级判据/2 批量区/3 预勾翻转+grill 分叉/4 置信度/5 delegation 双件+发布 DoD 两增补/6 协议节+AGENTS 声明/7 前置放权询问/8 治理八件/9 影子规格(试点实证=后续自然使用)/10 放权双轨)+ 六门
- [ ] **挂账候选(本 feature 不做,留 retro 评估;治理回写批注记:retro-Q 体检节衰减候选清单输出时逐项触及)**:a. long-running 治理收尾固定项(TODO 勾销/CHANGELOG·STATUS-LOG 追加)进白名单候选(W00#7/#17;经 delegation.md「待放权清单」记账 → 放权面板处理);b. **long-running-agent 默认文件位置改为 `./harness/` + 后续拓展治理**(L1-W00 补充声明用户指示);~~c. 仓库入口结构完整分治(CLAUDE.md 主文档/AGENTS.md 路由 → 按工具分治,本 feature 只落协议节主从)~~(**✅ 2026-12-08 已随 cross-host-meta-methodology P2 销项**:规范正文与围栏单源合并至唯一治理主锚 [AGENTS.md](../AGENTS.md),[CLAUDE.md](../CLAUDE.md) 缩为 `@AGENTS.md` + 降级指令薄指针;外部证据备料 2026-11-07,external-benchmark #B3:OpenAI AGENTS.md 约 100 行地图制 / agents.md 开放标准生态定位「轻量地图」/ GitHub 2500 仓「专家论」——见 [research-notes](design/external-benchmark/research-notes.md) B2/B1/A2 条) → 核验:retro 触及(仅剩 a/b)

#### 🟣 destructive-update:破坏式更新 / 可遗忘能力(机制链全收口 2026-11-02:design-Q 两层 + grill + F069–F072/F074;F073 试点延迟挂起待 b 级实锤)

> 来源:用户发起「信息不可丢失原则下基本只有增量,实际项目应允许破坏式更新,重复功能需破坏整合,多维度考量」。= [OD-29](OPEN-DECISIONS.md) 触发⑤席位承接(语义已裁:三档遗忘 + 不可破坏清单 + AI 权限边界,注记在 OD-29)。定模:feature 模式 L0+L1 两层多文件,slug = destructive-update;L0-W00 21/21 全采零留空,无 W01 直接定稿 [L0-vision-destructive-update.md](design/destructive-update/L0-vision-destructive-update.md)。**事实修正(W00#14 处理时核实)**:lifecycle 枚举在规格层(project-state-machine L1 契约)与脚本层(state-db.py CHECK)均已含「已退役」,仅数据层零使用——状态机侧工作 = 启用 `retire` 原语 + 补退役↔台账断言,非扩展枚举;state-sqlite DDL 无需改。

- [x] **L1-contract 契约层定稿**(2026-11-02:W00 19/19 全采零留空→无 W01 直接定稿;六必含全——矩阵八类格值 / 断言⑥双向阻断 / waste.log 六字段 / 三档流程表 / 被否决×3 / 宿主三步指引;[ADR-0031](adr/0031-iron3-information-loss-layering.md) 落盘 accepted——铁律 3 语义分层:决策与理由永不丢,载体可退役) → 核验:✅ [L1-contract-destructive-update.md](design/destructive-update/L1-contract-destructive-update.md) + 两波问卷全归档 + L0 验收 1
- [x] **L1 层闸门 + design-Q 收尾面板四裁决**(2026-11-02:无补充;**单线程串行** / **试点即 dogfood**(L1 部署节奏②内建,免单独 dogfood 轮) / **grill-Q 压测接受**(对象 = L0/L1 + ADR-0031,接 write→review 闭环) / **压测毕接 long-running 规划段**(从 L1 修改清单八件反推 feature_list,不写实现代码;规划完停点四选项人裁决)) → 核验:✅ 裁决记录在案(本行 + 树 note);**design-Q 两层全链收口**
- [x] **long-running 规划段落盘**(2026-11-02:F069 机制文档批(HARNESS-RULES 十节+waste.log 六字段+retro-Q 体检节+waste/ 前缀排除)→ F070 断言⑥+存量迁移(state-check 双向阻断+哨值校验+grill 实体误标修正)→ F071 canonical 修订批(⚠ §二图+铁律 3+CONTEXT 成对+哲学句+en,前置重验台账③)→ F072 索引修补 → F073 试点即首检(retire 首用+验证性找回+体检节首验)→ F074 治理收口;单线程串行,总 74 条;树节点映射回填断言④) → 核验:✅ feature_list.json F069–F074 + 停点四选项待人裁决
- [x] **F069 机制文档批毕**(P0,2026-11-02:HARNESS-RULES 增第十节「退役治理」(waste/ 布局 + 断言⑥台账一致 + 状态机排除双防线 + 软遗忘折叠规范 + 归档索引同步义务;引 ADR-0031 与 L1 契约,不重复格值)+ waste.log 头部六字段格式注释(存量 grill 条目五字段历史豁免)+ retro-Q RETRO-SKELETONS 增「harness 体检节」(规模三件 + 阈值比对 + 衰减候选清单,SKILL 联动四处)+ role-rules.json waste/ 规则改 exclude 形态 + state-db.py is_excluded 双防线(batch-scan 跳过 / register 拒绝);三宿主分发(~/.claude + ~/.codex + ~/.zcode 四侧哈希全等)+ doctor-harness/retro-Q 双 CHANGELOG 留痕;顺修 state-sqlite 会话登记漏项 scripts/state-db.py 补登记,348 实体) → 核验:✅ grep「退役治理」×1 +「体检」×2 + sync-check 0 违规 + 脱敏 0 + state-check exit 0 + is_excluded 六断言全过(含 wasteland 前缀边界)+ batch-scan 幂等 348/0 + register waste/ 双拒绝 exit 2 实测
- [x] **F070 断言⑥ + 存量迁移毕**(P1,2026-11-02:state-check.py 增断言⑥【阻断】——(⇒) lifecycle=已退役 ⇒ waste.log 必有匹配条目(锚 = 条目 path 旧路径 / dest 落位前缀匹配,覆盖存量 waste/ 新路径键形态);(⇐) tier∈{hard,purge} 条目 ⇒ 双锚(path 与 dest 前缀下实体若登记必已退役,台账 waste.log 自身除外)+ purge 条目 rollback 必为哨值 none(不可回退,脱敏级);无 tier 存量条目历史豁免(⇐ 不校验,# 注释行跳过);selftest 14→19 用例(⑥ ×5:正/缺台账/哨值/双锚/豁免);**存量迁移**:waste/skills/grill/SKILL.md 误标「已收口」→「已退役」(grill Q1 实测修正,断言⑥⇒ 首个真实锚点);waste/waste.log 补登记(治理/生效,349 实体)——顺修 exclude 规则误伤活台账:is_excluded 改首条命中语义 + role-rules 加 exact 豁免条目,登记率提醒清零) → 核验:✅ selftest 19/19 全绿 + 真仓 exit 0(⑥ 激活态:已退役实体 ↔ 台账 dest 匹配实测过)+ 迁移后实体核对在案 + ①–⑤ 回归无回归
- [x] **F071 canonical 修订批毕**(P2,2026-11-02,⚠ canonical 审查通道已走:AskUserQuestion 三裁决 = **全部批准落盘 / 保留回退虚线 / 照用三译名**,批准记录在本行):① methodology_v5 §二生命周期图「回溯」后增「♻ 退役/衰减」节点(含「误判回退(台账 rollback 演练)」虚线 H→G)+ 归档句分层化(「决策与理由永不丢失」+ 载体可退役 + 不可破坏清单句)+ 修订记录行;② CLAUDE.md 铁律 3 分层重述(引 ADR-0031 + L1 契约 + waste.log 台账链接);③ CONTEXT 三词条成对入表(三档遗忘[处置维度]↔判定三级[诊断维度]首句互指 + 不可破坏清单,grill W01-Q9 成对消歧裁决落地);④ philosophy_v7 §4.4 归档问卷项分层补述(**前置重验台账③:联动句实际位置 = §4.4 审计装置清单,非原候选 §4.6.3**——计数同步表述不含信息主张)+ 修订记录;⑤ en 同批回译五件(CONTEXT/v5/philosophy/retro SKILL[F069 补译]+ stamp;全部版本内修订不升版) → 核验:✅ grep×4 命中 + i18n 5→1(剩 1 = en/OPEN-DECISIONS host-bootstrap 既有遗留归 F074)+ 脱敏 0 + state-check exit 0
- [x] **状态机启用 + 断言**(F070 毕:断言⑥双向阻断进 state-check 且绿[19 selftest 用例 + 真仓 exit 0];存量 grill 实体迁「已退役」= 断言⑥⇒ 首个真实锚点;`retire` **命令**首用随 F073 挂起——存量迁移走 update,retire 原语幂等待试点首用) → 核验:L0 验收 3 部分达成(断言✓/retire 命令挂起)
- [x] **waste.log 泛化**(F069 毕:六字段头注释 + tier 语义 + purge 哨值 + 存量豁免;F070 顺修 *.log 通配误伤反排除首入 git)+ **试点延迟**(用户裁决 2026-11-02:三候选均非 b 级,挂起待实锤;台账六字段首条与回退演练届时产出) → 核验:L0 验收 4 部分达成(格式✓/首条挂起)/ 验收 5 挂起
- [x] **F072 索引修补毕**(P3,2026-11-02:README 表 16→24 行全量补齐(designq-digital-levels / governance-history-split / i18n-support / human-project-view / proj-overview-v2 / host-bootstrap / state-sqlite / destructive-update 八目录;含描述行)+ 存量份数漂移修正三行(_misc 10→17 / methodology 10→12 / philosophy-v5 4→9)+ 年代分组四批(2026-08-08 建仓批 10 / 08-10–08-25 批 7 / 09-25–09-26 批 2 / 10-18–11-02 近期活跃批 5,分组行 = 软遗忘年代折叠形态,分组依据 = git 首现日)+ 头部同步义务注记(引 HARNESS-RULES 第十节⑤)) → 核验:✅ 脚本核对三项全过(目录数 24=24 / 份数 24 行逐行全对 / 分组行 4)+ 规则锚 grep 命中 + state-check exit 0 + 脱敏 0
- [x] **F073 试点延迟裁决落盘**(P4,2026-11-02 AskUserQuestion:候选判据预核对 = OD-20 B3/C5/C7 属 a 级双写(L1 反例锚)/ 问卷压缩属软遗忘(F072 年代折叠已部分承接)/ canonical 历史属软遗忘低优先且版本谱系不硬遗忘——**三候选均非 b 级实锤**;阈值实测 112/31/20,879 两项命中触发软遗忘;用户裁决「试点延迟」:硬遗忘全流程(retire 命令首用 + waste.log 六字段首条 + 验证性找回演练 + 体检节首验)延迟至真实 b 级实锤(判定三级三条件全中 + 人显式裁决触发),OD-29 收口条件改挂试点;顺修散件归位 confirm-skill-audit-fix w00/w01 裸根违规入 _misc,d841bcc) → 核验:✅ OD-29 挂起注记 + 过渡句已执行注落盘 + feature_list F073 注记挂起
- [ ] **F073 试点(挂起,待 b 级实锤)**:判定三级 b 条件三全中 + 人显式裁决触发 → 独立小批走全流程(判据核对 → 移 waste/ + retire 首用 → 台账六字段首条 → 验证性找回演练 → 试点 retro 体检节首验 → 阈值校准回评 → OD-29 收口) → 核验:L0 验收 3/4/5 届时达成
- [x] **全仓联动 + OD-29 注记**(F071 毕:铁律 3 分层 + CONTEXT 三词条成对互指 + 哲学 §4.4 联动句 + en 五件回译,用户三裁决批准;F074 毕:OD-29 机制链收口注 + 过渡句已执行注 + 试点延迟改挂收口条件) → 核验:L0 验收 6 ✓ / 验收 7 = 注记态(收口挂试点)
- [x] **state-sqlite 联动**(断言⑥已进 state-check 且全绿(F070,含 db 轨语义比对不涉——断言⑥只读 json 与台账);其 F062 断言⑤侧无冲突实证;retire 启用告知随 F073 挂起;本项目侧注记毕,其会话侧 TODO 已在 destructive-update F070 批时挂入) → 核验:L0 验收 8 ✓(联动条目挂双方在案)
- [x] **host-bootstrap 并行协调**(双活期实现:其 F065–F068 先收口(9f97868)后本会话进 F069+;重叠文件 CLAUDE/CONTEXT/skills 三宿主零竞争——F071 修订批单会话执行,host-bootstrap 遗留 G2/en-OD 重译如实承接[en-OD 本批落,G2 归人];「先同步再实验」OD-24 全程未违) → 核验:✅ 修订批无同文件双批冲突

#### 🟣 state-sqlite:状态机 SQLite 写介质信任锚(全链收口 2026-11-02:F060–F064 毕,L0 验收六条全达成,树已 merge)

> 来源:用户发起「升级项目状态机为基于 sqlite 的数据库,相当于一个可选功能」。入口闸门已确认(2026-11-01):定位 = **只读查询投影**(第三派生载体,ADR-0027 单向化延伸,主档与三重契约不动)、「可选」= 按项目规模分级采用、L0+L1 两层多文件;环境实测毕(python 3.12.9 + sqlite3 3.54.0 最小程序跑通,建库/查询/二进制头实证)。全链完成:design-Q L0+L1 + grill-Q R1–R9 回灌 + long-running F060–F064(验收六条全达成);dogfood 有效性观察 = OD-34。

- [x] **L0 W00 作答 + 处理毕**(2026-11-01:11/16 采纳;#2/#5/#10/#12/#13 转 W01;**补充声明引出方向重定向**——「用机械断言对抗 AI 幻觉」把 feature 从查询投影升格为信任架构;#4 条件项随 #2 留空激活:持久 `.db` 治理面成立) → 核验:✅ W00 归档 + 处理报告在档;L0 文件定稿随 W01 毕
- [x] **L0 W01 作答 + 处理毕**(2026-11-01:7/7 全采 ★推荐,零逃生舱——Q1 写介质信任锚定案 / Q1.1 全原语经 db + re-import / Q2 断言⑤ + hook 轨联动 / Q3 验收五条 / Q4 中等增量 / Q5 风险四条 / Q6 ADR-0029 四方评估 + 回退预案) → 核验:✅ [L0-vision-state-sqlite.md](design/state-sqlite/L0-vision-state-sqlite.md) 七节定稿 + OD-34 双侧挂入 + ADR-0029 识别毕(L1 收口)
- [x] **L0 层闸门通过 → L1 启动**(2026-11-01:无补充 + 维持 L0+L1 不加 L2,五信号仅⑤命中) → 核验:✅ 闸门记录入树 note
- [x] **L1-contract W00(15/15 采纳)→ L1 定稿 + 层闸门通过**(2026-11-01:六必含全;**四表自洽性修正人追认**——W00#4「三表」丢 host 违 L0 验收②,上层契约优先修为四表;ADR-0029 落盘 accepted) → 核验:✅ [L1-contract-state-sqlite.md](design/state-sqlite/L1-contract-state-sqlite.md) + [ADR-0029](adr/0029-sqlite-write-medium-trust-anchor.md)
- [x] **design-Q 收尾面板四裁决**(2026-11-01):单线程(无 worktree)/ dogfood 随实现内建(首用即 dogfood,结果回 OD-34)/ **grill-Q 压测接受**(write→review 闭环)/ 压测后接 long-running **规划段**(从 L1 反推,规划完必停四选项) → 核验:✅ 裁决记录在案(本行 + 树 note)
- [x] **grill-Q 压测 L0/L1 设计套**(2026-11-01:前置实测四项抓三处 DDL vs 现实缺口 + 跨域事务缺陷 + 投影缺口;W01 10 题 10/10 全采 ★,0 跑偏 0 逃生舱;**R1–R9 修订全部执行**(用户授权):DDL 反推/键序模板/COMMIT→rename+分叉弱化/写后必投影三件套/last_export_hash/ADR 第五方否决项/同工作树并发警告/崩溃注入验收第 6 条/role 推断引擎;Q9 = 暂不进 CONTEXT(ADR-0029 单点权威)) → 核验:✅ 问卷归档 + 三工件修订在案 + 六门回归
- [x] **long-running 规划段落盘**(2026-11-01:F060 骨架/bootstrap(DDL 反推)→ F061 写路径(CRUD+role 推断+导出三件套+re-import)→ F062 查询+断言⑤ → F063 规格修订面(SKILL+en/HARNESS-RULES/.gitignore)→ F064 验收六条 demo+治理收口;单线程串行依赖链;树节点 feature_list 映射 F060–F064 回填,断言④过) → 核验:✅ feature_list 总 64 条 + 实现停点四选项待人裁决
- [x] **F060–F062 实现毕**(2026-11-01 压缩后恢复会话,/tmp 隔离副本全程 DoD 零干扰并行双活):F060 DDL「数据定 schema」反推抓 L1 两现实差异(host_profiles ord 列承载非字典序 profiles 键序/现主档无尾换行——均回灌 L1 文字)+init 五用例(往返幂等字节一致);F061 CRUD 四原语+role 推断+悬空校验(投影前)+导出三件套+re-import——幻觉注入四条拒绝实证(非法 lifecycle·CHECK/重复路径·PK/幻觉文件路径·存在性加强/悬空引用·投影前),**意外实证 D6:json 截断损坏+db 在位→下一写操作投影自动重建,信任环双向闭合**;F062 query --sql(query_only+仅 SELECT)三类查询与 JSON 直读一致+断言⑤(语义比对复用导出器;db 缺失判据=.gitignore 的 state.db 行)+selftest 扩 14 用例 → 核验:✅ 各 feature DoD 全绿(1e0f585/7fcfc40/5bc7659)
- [x] **F063 规格修订面+真仓 init 毕**(2026-11-01:SKILL.md 六处[主档结构双轨/CRUD 经 db/query --sql/re-import/断言⑤/投影三件套注记]+en 同批回译 stamp+双侧同步+project-state CHANGELOG;HARNESS-RULES §六类目改述[state.db=写介质非派生物]+doctor-harness CHANGELOG 双侧;**.gitignore 三行与真仓 init 同批落位**(顺序陷阱:先 ignore 后 init 的窗口 = 断言⑤「采用后缺失」阻断),329 实体往返幂等主档零改动) → 核验:✅ 六门绿(sync 0/i18n 0/脱敏 0/harness 0/audit 0/state 提醒③仅 state-db.py 未登记过渡态)(c91df68)
- [x] **F064 验收六条 demo+治理收口毕**(2026-11-02 阻塞解除[并行双活会话全部落定]后续段:验收②全链往返幂等/⑥崩溃注入双场景[事务中真 SIGKILL→WAL 回滚不分叉=安全侧;COMMIT 后→断言⑤检出→export 恢复,三步脚本可验]/④主档零改动/⑤六门/①③ F061/F062 引证;**export 覆盖事故回灌真 no-op 修复**(三件产物内容全同=零写入,合 L1 字面);CHANGELOG 中英双落+STATUS-LOG;治理收口走 **手编→re-import 通道 = 树/meta 写缺口 dogfood 首用**(断言⑤/① 复验 exit 0);scripts/state-db.py 登记由 destructive-update F069 批顺修;树节点 merge + meta 更新 + 问卷 links 指归档路径) → 核验:✅ F064 passes:true + 六门终验 + 双活协调素材(不抢写策略/断言⑤约束双方)回 OD-34(b7c86f5+本批)

#### 🟣 host-bootstrap:类 Claude 工具适配·环境落地引导 skill(全链收口 2026-11-02:F065–F068 毕 + 双宿主 dogfood,树已 merge)

> 来源:用户发起(基于 landscape-audit_v1 同类比对调研 + 下方适配实据条;点名工具 zcode / claude code / codex / dsh / pi / hermes)。入口闸门 + 定模已确认(2026-11-01):范围 = **三合一**(移植·宿主能力适配 + 落装·skills 分发与入口文档 + 引导·使用指引);工具名单 = AI 先调研公开工具(快照已入 [W00 出题依据](questionnaires/archive/host-bootstrap/feature-host-bootstrap-L0-vision-w00.md):codex 机制较全,dsh / pi / hermes 未确认项显式标注);层数 = L0+L1 默认 + L2 五信号拍板,多文件;slug = host-bootstrap(对齐 project-state「宿主」术语)。W00 处理毕(17/18 采纳;#3 触发词转 W01——补充声明:绿地/棕地双模式 + **主受众 = 新采纳本方法论的用户**)。

- [x] **L0 W00 作答 + 处理毕**(2026-11-01:17/18 采纳,单向门气质 2 条均显式确认;补充声明两层处置 → W01-Q1/Q3;未验证假设台账 3 项在档) → 核验:✅ W00 归档 + 处理报告在档;L0 文件定稿随 W01 毕
- [x] **L0 W01 作答 + 处理毕**(2026-11-01:4/4 全采 ★推荐,零逃生舱——Q1 绿地/棕地双模式·探测自动判别 / Q2 粒度三档·启动问人 / Q3 指引双档一体·按受众裁剪 / Q4 体检基准 = main HEAD 可指定) → 核验:✅ [L0-vision-host-bootstrap.md](design/host-bootstrap/L0-vision-host-bootstrap.md) 七节定稿 + ⏳ 清零 + W00/W01 全归档
- [x] **L0 层闸门通过 → 加 L2 三层全链**(2026-11-01:无补充;五信号②③⑤命中,人拍板加 L2——sync-check 代码改造需回归 DoD + 双宿主 dogfood 天然分阶段) → 核验:✅ 裁决记录入树 note
- [x] **L1-contract W00 作答 + 处理毕 → L1 定稿**(2026-11-01:15/15 全采,零留空零逃生舱,无 W01(state-sqlite 先例);#4 内含开放措辞裁决 = Codex skills 路径标 unverified(2026-04 回归报道,L2 实测销项)) → 核验:✅ [L1-contract-host-bootstrap.md](design/host-bootstrap/L1-contract-host-bootstrap.md) 六必含全覆盖 + [ADR-0030](adr/0030-host-bootstrap-skill-family-eleventh.md) 落盘(accepted)
- [x] **L1 层闸门通过 → L2-build 启动**(2026-11-01:无补充;同面板确认四阶段拆分方向 P0–P3) → 核验:✅ 裁决记录入树 note
- [x] **L2-build W00 作答 + 处理毕 → L2 定稿**(2026-11-01:14/14 全采,零留空零逃生舱,无 W01——三层 W00 全采模式;四阶段 P0 本体/P1 多锚改造/P2 联动批/P3 双宿主 dogfood,每阶段 DoD 脚本化含 P1 回归等价验证;#14 收尾面板预适配 = dogfood 问免(P3 内建)) → 核验:✅ [L2-build-host-bootstrap.md](design/host-bootstrap/L2-build-host-bootstrap.md) 五必含全覆盖 + 设计套三层齐 + 五份问卷全归档
- [x] **L2 层闸门通过 + design-Q 收尾面板四裁决**(2026-11-01:无补充;**单线程串行** / **grill-Q 压测接受**(对象 = 三层设计套 + ADR-0030,接 write→review 闭环) / **压测毕接 long-running 规划段**(单线程;从 L2 四阶段反推 feature_list,不写实现代码,规划完停点问衔接);dogfood 问免 = P3 内建(#14 预适配)) → 核验:✅ 裁决记录在案(本行 + 树 note);**design-Q 三层全链收口**
- [x] **grill-Q 压测设计套毕**(2026-11-01 单波 10 题收口,[grill-host-bootstrap-w01](questionnaires/archive/host-bootstrap/grill-host-bootstrap-w01.md):10/10 全采 ★推荐,0 逃生舱 0 跑偏;D1–D8 全覆盖;**D7 硬矛盾 2**——①sync-check 已双路径硬编码(F053/P0),L1 §2.3「单值→锚列表」前提失效 → 重定义「硬编码→矩阵驱动」 ②矩阵 capabilities 与 host 档案 schema 不同构 → 矩阵瘦身单源化;轻 2(五处计数实为十处 / TRANSLATABLE glob 自动覆盖)+ D8 术语零词条五补 + D1/D2/D4/D5 六条;**初版问卷格式违规被用户退回一次**(agent 未读 grill-Q FORMAT 原文,修正后交付,归因记 OD-26 provisional)) → 核验:✅ 处理报告在档 + D1–D8 覆盖矩阵在档
- [x] **压测修订 9 条执行毕**(2026-11-01 用户授权「立即执行全部(⚠Q7 除外)」:Q1 重定义矩阵驱动化 / Q2 矩阵瘦身删 capabilities / Q3 grep 清单七处进 DoD / Q4 glob 表述 / Q6 project 可空 / Q8 容错三档 / Q9 三初态 / Q10 滞后容忍显式化 / Q5 落为 P2 义务登记) → 核验:✅ 五项 grep 全过(「单值→锚列表」清零 / capabilities 删净 / 七处在 DoD / 容错三档 L2+ADR / ADR 修正注记 ×2)
- [x] **⚠Q7 逐条确认毕**(2026-11-01 AskUserQuestion:确认两分语义,落 L1 §一模块①) → 核验:✅ L1 模块表含两分语义 + 修正注记;**write→review 闭环全链完成(design-Q 三层 + grill-Q 单波 + 修订 10/10)**
- [x] **long-running 规划段落盘**(2026-11-02:从 L2 四阶段反推 feature_list——F065 本体五件(矩阵三种子/首装 vs 升级两分/三初态分支)→ F066 sync-check 矩阵驱动 N 锚(容错三档 + 铁律 8「N 侧」)→ F067 双侧同步 + 家族 10→11 联动批(七处 grep 清单 + CONTEXT 五词条 + en 镜像)→ F068 双宿主 dogfood(ZCode 棕地 / Codex 绿地降级预案 + OD-2 回写 + 治理收口);单线程串行依赖链;F 编号顺延自 state-sqlite F060–F064;树节点 feature_list 映射 F065–F068 回填,断言④过;投影链路首用 = 手编 state.json → re-import → 三件套对齐) → 核验:✅ feature_list 总 68 条 + **实现停点裁决 = 本会话继续(2026-11-02,F065 即起)**
- [x] **F065 本体编写毕**(P0,2026-11-02:[skills/host-bootstrap/](../skills/host-bootstrap/) 五件入库——SKILL.md(双模式七步主流程 + 决策规则,正文零产品名)/ HOST-MATRIX.json(三种子:zcode·verified / claude-code·verified / codex·unverified[user 路径 2026-04 回归报道,F068 实测销项;project=null])/ ENTRY-TEMPLATES.md(hb 围栏 + 三行自声明 + 三初态分支)/ DESIGN.md(决策表 D1–D16)/ CHANGELOG.md(首条入库);实体登记 6 条(五件 + 目录);并行协调 = destructive-update 批先 re-import 回流再登记,F064 覆盖事故模式规避) → 核验:✅ DoD 全绿——五件齐 + json.load 过 + schema 枚举全过 + SKILL.md 零产品名 grep 0 命中 + 脱敏 0 + state-check exit 0(提醒② 11≠10 = F067 预期过渡态);**过渡态在案:skills-sync-check 报全局侧缺失 = F067 分发前预期**
- [x] **F066 sync-check 多锚改造毕**(P1,2026-11-02:[scripts/skills-sync-check.py](../scripts/skills-sync-check.py) 锚点解析三层——`--anchors` 显式覆盖 > 矩阵驱动(verified 宿主;unverified 跳过 + stderr 注记,codex 首例)> 回退双路径;容错三档(缺失→回退+提示 / json 损坏→回退+stderr 警告 / schema 非法→回退+stderr 警告);来源诊断一律 stderr,stdout 报告面保字节等价;铁律 8 N 化 = CLAUDE.md 两处 + HARNESS-RULES 载体表一行(双侧同步 `~/.claude` + `~/.zcode` 拷贝后 diff 一致;形态分工「双侧」与触发类名刻意保持);doctor-harness CHANGELOG 留痕) → 核验:✅ DoD 四项——默认矩阵驱动/`--anchors` 双锚/三档回退输出均与双路径基准 **stdout 字节一致**(diff 空 ×5)+ check-only 零写调用 + 矩阵还原完好
- [x] **F067 双侧同步 + 家族 10→11 联动批毕**(P2,2026-11-02:全局侧两锚(~/.claude + ~/.zcode)分发三件 → sync-check 即转 **0 违规**;living 计数 10→11 全量落位(README ×7/CLAUDE ×2[围栏内随 meta]/CONTEXT/practical/philosophy §4.6.3/methodology §3.3.1 + 修订记录双 canonical 版本内修订留痕);结构增位 = 第 11 卡片 + 速查表行 + 协作图节点(README M→N / CLAUDE HB)+ §3.3.1 路由行(zh+en)+ CONTEXT 家族成员;**CONTEXT 五词条**(宿主/落装/种子矩阵/绿地模式 四新增 + 棕地销「待人确认」注,grill Q5 裁决);en 六镜像同步盖章含顺修存量 9 计数漂移;TODO 适配实据条收口(①入口→矩阵 entry_doc ②sync 锚→多锚改造 ③hooks→host 档案);顺修 CONTEXT 速查表 project-state 缺位行) → 核验:✅ 五门绿(sync 0/harness 0/state 0[342 实体]/脱敏 0/living 计数 grep 清零)+ i18n 剩 1 条 = destructive-update 会话 OD 回译义务(归其处理,非本批)
- [x] **F068 双宿主 dogfood + 治理收口毕**(P3,2026-11-02:**ZCode 棕地体检**(判据 2/3 命中,差距 G1 全局围栏/G4 项目围栏补齐,G2 `~/.zcode/skills/grill` 退役残留记录归人)+ **Codex 现实棕地降级**(原计划绿地,8 skill 已在位——L2-P3 降级预案如实注记):真实路径实测修正 `~/.agents/skills/`→`~/.codex/skills/`(**unverified 标记价值实证**,人确认升 verified)+ 补齐三缺 8→11 + 入口注入;单向门 confirm 面板四问全 ★推荐;产物三件首产 [harness/bootstrap/](bootstrap/);OD-2 触发②「有人尝试移植」首次命中补注入档(状态保持 open——绿地与外部宿主反馈仍缺);L0 验收五条核验表在[探测报告](bootstrap/探测报告.md)(①部分达成如实注记,②③④⑤全过);治理收口四件全落(CHANGELOG 中英双落 + STATUS-LOG + 本块勾销 + 树 merge F065–F068)) → 核验:✅ 六门绿 + 矩阵三副本一致 + **host-bootstrap feature 全链完成(design-Q→grill-Q→规划→F065–F068,一次会话连续)**

#### 🟣 project-state-machine:项目状态机(design-Q L0 进行中,2026-10-22)

> 来源:用户发起——状态记录类设计(proj-overview / CHANGELOG / TODO / STATUS-LOG / feature_list)统一为一个足够抽象的项目状态机:文件级实体状态(每个文件兜底)+ git 式演进状态树(主线/分支)+ CRUD 嵌入 design-Q 循环或 hook 自动化。入口闸门四问全确认(框架三要素 / 通用机制+dogfood / 分层复用 git / 三层多文件);W00(20/21 采纳,#7 记录义务分层被推翻 → 全文件强制记录)+ W01(六题)处理毕,L0 定稿 [L0-vision-project-state-machine.md](design/project-state-machine/L0-vision-project-state-machine.md)(⏳ 清零);OD-30 / OD-31 挂收口衔接(设计落地后回写);OD-29 第⑤条新增遗忘机制推迟注记;问卷归档 [project-state-machine/](questionnaires/archive/project-state-machine/)(W00 已归档;W01 处理毕待归档)。

- [x] **L0-W01 六题作答与处理**(2026-10-22:Q1 三重触发 / Q2 分级拦截 / Q4 两态 + 采用度子级 / Q6 能力探测抽象均采 ★推荐;Q5 五场景全确认;Q3 遗忘机制用户裁决推迟哲学级 feature → 占位「本 feature 不设计遗忘」+ OD-29 第⑤条重访触发;CONTEXT 英文对照加 3 条译名待人确认:项目状态机 / 棕地 / 采用度)→ 核验:✅ L0 七节定稿、⏳ 清零、OD-29 注记在位
- [x] **L0 层闸门通过 → L1-contract 启动**(2026-10-22 闸门 AskUserQuestion:无补充;hook 验证裁决 = L1 标注未验证假设 + L2 P0 实配实测)→ 核验:✅ L0 七节定稿、W00/W01 归档、harness-check exit=0
- [x] **L1-contract W00–W01 处理毕**(2026-10-22:W00 21/21;W01 Q1–Q5 采 ★推荐——两组原语 / 四顶层 + 键序稳定 / 漂移修复两分法 / git 冲突即信号 / 新建 state-check.py + Q6 裁决立 [ADR-0027](adr/0027-unified-state-model-projection-oneway.md)(统一状态模型与投影单向化)+ [ADR-0028](adr/0028-project-state-skill-family-tenth.md)(第 10 个 skill 入库与四邻边界);CONTEXT「两类漂移」节加修复路径分流;⏳ 六点全清)→ 核验:✅ L1 六必含全覆盖 + 两 ADR 在位
- [x] **L1 层闸门通过 → L2-build 启动**(2026-10-22 闸门 + L2 入口校准同面板:无补充 + 七阶段拆分方向确认)→ 核验:✅ L1 六必含全覆盖、ADR-0027/0028 在位、W00/W01 归档
- [x] **L2-build W00 处理毕 + 层闸门通过**(2026-10-22:19/20 采纳,#19 按补充声明定稿「不强制会话数,long-running 用户发起」;L2 落盘 [L2-build-project-state-machine.md](design/project-state-machine/L2-build-project-state-machine.md)——七阶段 + DoD + 依赖链;**design-Q 三层全链收口**,收尾面板裁决见下)→ 核验:✅ 设计套三层齐 + 五份问卷归档 + harness-check exit=0
- [x] **实现期(用户发起 long-running 承载,P0–P6 单会话收官)**:P0 hooks 实测(销台账 2 项)→ P1 状态机核心(自举首登记)→ P2 state-check.py → P3 投影写入 → P4 集成修订五件 → P5 本体 + 家族 9→10 联动 → P6 dogfood 收口(OD-30/31 回写);每阶段四门回归 → 核验:L2 每阶段 DoD + 终验六门;**收尾面板裁决(2026-10-22):单线程串行 / dogfood 跳过(P1+P6 已内建)/ grill-Q 压测接受(接 write→review 闭环)/ feature_list 草稿已代拟(F053–F059,发起时直接用)**;**P0 完成(F053 ✅,2026-10-28)**:台账②事件集销项(ZCode 七事件 ⊂ Claude Code 事件集);台账①Stop 实配销项(实测结论 = **ZCode 桌面版当前版本 hooks runner 未生效**,三重证据,实配留位作即插复验样本)→ step6 回退执行:hook 轨降级、CRUD 主线 = skill 流程内嵌、SessionStart 断言改宿主条件性、L1 契约不返工;sync-check 双路径修订 + 证据归档 [p0-hooks-evidence.md](design/project-state-machine/p0-hooks-evidence.md) + 四门绿 → 下一步 P1(F054);**P1 完成(F054 ✅,2026-10-28)**:前置 HARNESS-RULES §六 `harness/state/` 类目增补(双侧同步 + doctor-harness CHANGELOG)→ [state.json](state/state.json)(四顶层 + 键序稳定断言 ✓,28 实体自举首登记,[role-rules.json](state/role-rules.json) 规则推断)+ [state.md](state/state.md) 派生(实体表逐一对应)+ host 档案(P0 实测值)+ 树首节点(主线指针)+ DoD 断言全绿 + 四门绿 → 下一步 P2(F055);**P2 完成(F055 ✅,2026-10-28)**:[state-check.py](../scripts/state-check.py) 四断言(①围栏一致性·阻断 / ②计数单源·提醒 / ③登记率·提醒 / ④feature_list↔树·阻断)+ exit 0/1/2 实证 + 内建自测 T1–T10 全绿;真实仓库 exit=1(仅预期过渡提醒);断言③首跑即抓 3 未登记文件(状态机自证);L1/L2 张力按 L1 裁决:audit 计数段并行兜底至 P6(L2 对齐注记在位);audit 顺手修区间引用粒度缺陷;四门 + audit 全绿 → 下一步 P3(F056);**P3 完成(F056 ✅,2026-10-28)**:两处 psm 围栏落地(TODO 头部 + CLAUDE.md 状态节,原人写行语义全量并入投影,信息不丢失)+ 断言①转绿 + diff 证据 [p3-projection-evidence.md](design/project-state-machine/p3-projection-evidence.md)(人读性 AI 核对,人复核留 P6)+ 入口文档 AGENTS/CLAUDE 登记(35 实体)→ **本行所在的 TODO 头部「当前状态/下一步」与 CLAUDE 状态节自本条起为状态机投影区,更新走对话发起或手编 state.json,禁手改围栏内** ;**P4 完成(F057 ✅,2026-10-28)**:五件集成修订(design-Q 状态机更新子步 / long-running 治理收尾④ / retro-Q 同步登记 / doctor-harness 联动 / proj-overview 快照源改状态机 + ADR-0026 注记),引擎零改动 + 双侧同步 + en 五份回译;**P5 完成(F058 ✅,2026-10-28)**:project-state 本体五件入库(家族第 10 个,ADR-0028)+ 家族 9→10 全仓联动(CLAUDE/philosophy/practical/README/§3.3.1/CONTEXT/en 五镜像)+ 全局侧分发 + 五门绿 + 61 实体 → 下一步 P6(F059);**P6 完成(F059 ✅,2026-10-28)**:自举验收 7 项演示全过 + 全量 batch-scan 312 实体 + 树 fork→merge + OD-30/31 收口(audit 计数段迁移删除,断言②转准 state-check exit 0)+ 治理收尾四件(CHANGELOG 中英双落 / STATUS-LOG / PROJECT-OVERVIEW 首次从状态机取数重生成)+ **终验六门全绿**——F053–F059 全 7/7 passes,feature 收口 ✅
- [ ] **hook 轨立项(正式候选;P0 回退通道命中 2026-11-01 + state-sqlite L0-W01 Q2-C 升级 2026-11-01)**:宿主 hooks 已上线(10-29 起 Stop / PreToolUse 真实触发,`/tmp/zcode-stop-hook.log` 证据;host 档案已重探翻正)→ 候选三件(state-sqlite 落地后比对源含 db ↔ json ↔ git 三方):① SessionStart 断言选装(`.zcode/config.json` 挂 state-check.py,P0 已评估可行,轻量)② Stop 自动登记轨(hook 轨 CRUD,涉 skill 规格面)③ **feature_list 并发写防线**(2026-11-02 挂入,三会话并行复盘裁决:同工作树多会话无 git 锁,未提交窗口重叠时后写覆盖前写 = 追加静默丢失;本次 F053–F074 编号顺延零损失靠提交即锚点纪律+错峰,非机制保证;断言④仅覆盖「树引用先行登记」场景)——①的自然扩展:SessionStart 比对 feature_list 与 git HEAD,「上次会话的追加消失」即报警;③与①可同批做) → 行动:由用户发起——①可直接做,②走 design-Q/修订批 → 核验:①装后新会话启动即见断言速查输出;② dogfood 一个会话的自动登记率
- [x] **类 Claude 工具适配 feature(用户裁决:下个 feature,TODO 级)**:本项目不再强绑定 Claude Code(ZCode),适配所有类 Claude 工具(默认有子代理 / skill / hook 等功能),针对软件差异设计一个适配 skill → 行动:本 feature L1 契约的环境探测做成「能力探测」抽象(W01-Q6),不硬编码产品名,为适配 feature 预留接口;适配 feature 本体由用户发起时另立 design-Q → 核验:L1 落盘时检查能力探测抽象在位;适配 feature 立项时回看本条。**已积累适配实据(2026-10-22,grill-project-state-machine W01)**:① 各工具 AI 默认读**入口文档**不同(ZCode = AGENTS.md / Claude Code = CLAUDE.md,Q1 ✍️)——指针 / 投影落点须随宿主入口适配;② skills-sync-check.py 全局侧锚定 `~/.claude/skills/` 与现环境 `~/.zcode/skills/` 漂移(Q8,本 feature P0 加核对);③ hooks 事件集差异(ZCode 七事件无 SessionEnd,实证;Claude Code 事件集 L2-P0 已实测 = 严格超集,差异表见 [p0-hooks-evidence.md](design/project-state-machine/p0-hooks-evidence.md) 第 2 节)。**已立项(2026-11-01,回看义务执行)**:本 feature = host-bootstrap(design-Q L0 进行中,见上块);立项回看完成——能力探测抽象在位已核(project-state SKILL.md「初始化三模式与能力探测」节),三条实据已入 W00 出题依据;「能力探测抽象在位」二次核验随 host-bootstrap L1 契约对接时执行。**收口注记(2026-11-02,F067)**:三条实据均获承载位——①入口文档差异 → 种子矩阵 entry_doc;②sync 锚漂移 → 多锚改造(F066 毕);③hooks 事件集差异 → host 档案(能力位唯一权威);能力探测抽象二次核验 ✓(host-bootstrap L1 §2.5 对接 project-state,不重造)
- [x] **压测工件修订建议 9 条(grill-project-state-machine W01,2026-10-22)**:R1–R9 用户裁决「立即执行全部」已执行毕,逐条 grep 核验 11 处全中(L0 两处 / L1 四处 / ADR-0027 回退预案 / L2 三处含 P0 第三·四项与 P4·P5 联动补项);可沉淀项两条(OD-31 注记 + CONTEXT 消歧)已即时落盘 → 核验:✅ grep 11/11 在位;write→review 闭环完成(design-Q 三层 + grill-Q 单波收口 + R1–R9 回灌)

#### 🟣 Winston《How to Speak》透镜压测产出(grill-Q howtospeak W01,2026-10-18)

> 来源:[grill-howtospeak-w01](questionnaires/archive/howtospeak/grill-howtospeak-w01.md)(透镜 = MIT OCW《How to Speak》;表达/验证/介质三组攻击面,D1–D8 全开;10 题:9 采 ★推荐 + Q8 推翻推荐选 D 推迟;0 逃生舱 0 跑偏)。补充声明新需求(AI 生成文件文字可读性治理)已立 [OD-32](OPEN-DECISIONS.md);冷验证试点立 [OD-33](OPEN-DECISIONS.md);课程概念已入 [CONTEXT「外源透镜概念分立」节](CONTEXT.md)(译名待人确认)。⚠ 项 = 措辞裁量 / canonical 审查,批量授权不含、须逐条确认。

- [x] **README 赋能承诺 + 贡献式收尾**(Q1-D + Q10-B①;2026-10-18 用户批准草案执行):「这是什么」加 salient 引用块 + 赋能承诺句;最小采用切片节首加承诺句;「备注」前加「你现在拿到了什么」节 + 目录行 → 核验:✅ 三处 grep 命中(en 镜像同步本批执行)
- [x] **salient idea README 高亮**(Q5-B;2026-10-18 用户批准草案执行):「这是什么」双支柱前引用块「AI 返工的根子是信息断层;把信息管起来——对齐、沉淀、绝不丢失——返工消失,纪律变便宜。」;CONTEXT 词条已指向落地句 → 核验:✅ README 高亮句与 CONTEXT 词条一致
- [x] **失忆测试立即执行**(Q3-D·C 部分;**2026-10-18 完成收口:首轮三问两达 = 部分过**(主线 ✓ / ADR-0011 ✓ / 下一步 △)→ 一轮迭代(PO §6 加「现在做」行)→ 复验通过 = **两轮迭代内通过**;结果与发现全录 [skills/proj-overview/DESIGN.md](../skills/proj-overview/DESIGN.md)「dogfood 修订」节;v2 唯一实证锚获首份人判证据) → 核验:✅ DESIGN.md 回填 + 复验结论 + 超窗销项
- [x] **验证拖欠治理规则**(Q3-D·B 部分,2026-10-18 落地):TODO 维护纪律①「验收类条目超窗 >30 天 → 标注超窗天数并降级记 OD」已落文件头;失忆测试条目已标注超窗 22 天 → 核验:✅ 纪律句在位 + 条目带超窗标注(执行部分 = 规则;立即执行部分见失忆测试条目,人执行)
- [ ] **TODO 已完成块滚动归档纪律**(Q9-C;纪律句已落头部 2026-10-18,N=5 默认可调,待首次执行):✅ 块满 5 条即压缩入 STATUS-LOG/归档,主文件只留活动项与索引 → 核验:首次滚动归档执行后 TODO 行数下降且索引在位
- [ ] **W02-Q3 术语定义前置存量补齐**(Q3-B 硬规则,规则已落 CONTEXT 术语治理节):对外件每术语首现处内联括注——分批:先 README + methodology_v5,再 philosophy_v7 + practical_v1;en 镜像同批 → 核验:抽 10 术语首现处均带括注/链接;i18n 0 违规
- [ ] **W02-Q4 audit-check 句长信号**:对外件集报告 >120 字连续句(排除含分号/括注结构句),标注「提示非门禁」 → 核验:audit-check 输出含句长信号行且不阻断
- [ ] **W02-Q5 proj-overview 输出文风锚试点**(Q5-E,✍️ 裁决):SKILL.md 加「输出文风约束」——句式三约束(短句优先 / 一句一义 / 禁未登记隐喻)+ 指针引用 CONTEXT 文风三原则(防双写)+ 关键处短句重述变通;双侧同步;dogfood 一轮后评估扩散到 design-Q / grill-Q / retro-Q → 核验:sync-check 0 违规 + 下次生成 PROJECT-OVERVIEW 时文风约束被遵守
- [ ] **W02-Q8 难懂采集三通道**(Q8-B):① issue 模板加「哪部分难懂」可选问(随 CONTRIBUTING 立项最小建);② retro 骨架「出问题与原因假设」候选原因加「文档难懂」(retro-q SKILL + RETRO-SKELETONS 双侧同步);③ 冷读者通道常态化(与 OD-33 裁决联动) → 核验:三通道各自在位
- [ ] **W02-Q9 skill 主观能动性条款候选**(✍️ 新诉求,超出可读性范围):「各司其职 + 主动发现问题上报 + 突发情况兜底」是否为 9 skill 通用条款 → design-Q 立项评估(涉及全部 SKILL.md 双侧同步,大改) → 核验:立项裁决记录
- [ ] **W02-Q7 方法论阅读路线**(Q7-B,⚠ canonical):顶部补「阅读路线」≤6 行(主线一段 + 各章一句);与介质自觉小节(W01 Q7)同批过 canonical 审查 → 核验:方法论顶部阅读路线在位 + 修订记录行
- [x] **冷 AI 双试点**(Q2-E/Q4-E,[OD-33](OPEN-DECISIONS.md);2026-10-18 两份试点均通过,结果回填 OD-33;**三选一裁决 = 轻量机制化**(canonical 升版前跑复述 / README 大改后跑入口测试,checklist 提醒级,非硬 DoD 门)) → 核验:✅ 结果回填 + 裁决落 OD-33 + CONTEXT 词条更新
- [x] **方法论「介质自觉」小节**(W01 Q7-B,⚠ canonical;2026-10-18 用户批准草案执行:落 §五 引言后粗体标题段,不动 5.1–5.5 编号;随机介质单点权威 / 线性介质节点重申 / 派生介质以源为准 + 对应实践收拢;修订记录行已加,人审 + 用户批准 = canonical 审查通道) → 核验:✅ 方法论 grep「介质自觉」命中 + 修订记录行在位
- [ ] **案例叙事层评估**(Q8-D 推迟 + ✍️ 自定义「记TODO」):等三文件层级化治理落定(OD-20 裁决 + B3/C5/C7 收敛)后评估是否加「三个真实返工故事」助记层(标注「助记层,非证据」保三区分野) → 核验:三文件层级化收口时本条显式回访

#### 🟡 哲学 v7 挑战一修复包(推进受挫谱系,grill-with-docs 深钻,2026-09-09)

> 来源:用户发起「挑战本项目的哲学」→ 游离挑战报告(八条,项目根 `philosophy-v7-challenge-report_2026-09-08.md`)→ 挑战一深钻四问裁决:谱系化+锚定子类 / 三字段事件制 / 补测式死亡快照 / 完整落盘。CONTEXT 术语节 + 生存者偏差注 + retro-Q 触发场景已随本深钻落盘;下述 canonical 修订**未执行**(哲学是 canonical 成员,需 canonical 审查:grill-Q 压测或人逐行审 + 用户批准,见 CONTEXT「canonical 审查」条)。

- [ ] **哲学 L83 代理指标段升级**(canonical 修订候选):「返工率/返工工时占比」泛称 → 三字段采集格式(深度[重构型/缝补型]+粗归因四选一+可选耗时),与 CONTEXT「推进受挫谱系」节对齐 → 核验:canonical 审查通过后 grep 哲学「三字段」命中
- [ ] **哲学 L85 MC-01 补数据源指向**(canonical 修订候选):「可能反例包括返工由需求漂移、AI 能力边界或集成意外主导;若反例连续出现」补一句「反例识别数据源 = 返工事件粗归因字段(CONTEXT 推进受挫谱系节)」→ 核验:同上
- [ ] **哲学三层模型症状层谱系注记**(canonical 修订候选):§一 或方法论 §1.1 三层模型处加注「症状层锚定概念 = 返工,系顶层概念『推进受挫』(含搁置/放弃/返工三结局)的可测量子类」→ 核验:同上
- [ ] **三字段事件制首次实测**(依赖 canonical 修订或直接以 CONTEXT 定义为准):下次本项目/宿主项目 retro 时按三字段采集返工事件,验证字段可判定性 → 核验:首份含三字段采集的 retro 文档存在
- [ ] **英文译名确认**:CONTEXT 对照表 2026-09-09 新增 5 条译名(agent 起草:progression stall / rework event / three-field event scheme / frustrated death / natural death / post-hoc death snapshot)→ 核验:用户确认或改译后删「待人确认」注

#### 🟢 human-project-view:proj-overview skill(F049–F051 全绿 2026-09-25;**v2 规格升级 2026-09-26——设计+压测闭环,F052 实现中**;失忆测试以 v2 为准)

> 来源:哲学 v7 挑战报告挑战三(元系统膨胀)正面回应——用户发起 design-Q feature(动机 = harness 文件人读/AI 读双职责冲突:AI 读需严谨详细,人读需认知友好)。设计套 [L0](design/human-project-view/L0-vision-human-project-view.md) + [L1](design/human-project-view/L1-contract-proj-overview.md) + [L2](design/human-project-view/L2-build-proj-overview-phases-dod.md);问卷四份归档 [human-project-view/](questionnaires/archive/human-project-view/);挑战报告 #三 反馈行已填。核心定位 = 只读派生视图层(不减文件、不加权威源,判据「减的负荷 > 加的负荷」)。
> 收尾面板裁决(2026-09-23):单线程串行;dogfood 内建(P1 = 本仓库首生成 + 失忆测试);**先 grill-Q 压测设计套再实现**;压测完成 → long-running 衔接(从 L2 反推 feature_list)。

- [x] **grill-Q 压测设计套**(收尾面板③;2026-09-23 完成,[grill-human-project-view-w01](questionnaires/archive/human-project-view/grill-human-project-view-w01.md) 10 题全采纳:D1–D8 全覆盖,两处 D7 硬矛盾实锤——HTML「L2 可选」无落点 / 快照源未通用化;产出 [ADR-0026](adr/0026-proj-overview-derived-view-route.md)(推翻设计期「不立 ADR」)+ 9 项修订建议全授权执行完毕,零逃生舱零跑偏)→ 核验:✅ 处理报告产出,修订项全处理
- [x] **P0 skill 编写**(2026-09-25 F049 ✅:SKILL.md 53 行 + 文风术语表 + DESIGN/CHANGELOG + 全局侧分发洁净同步)→ 核验:✅ L2 P0 DoD 全绿(wc/grep/sync-check 0)
- [x] **P1 首次生成 dogfood**(2026-09-25 F050 ✅:v1 视图 135 行 + 一次性规格自检 + 漂移自检分支首次触发)→ 核验:✅ L2 P1 DoD 全绿
- [ ] **失忆测试(隔 ≥3 天用户执行,以 v2 为准)**:只读 PROJECT-OVERVIEW,≤15 分钟答三问(当前主线/关键决策所在文件/下一步),全达=过、两达=部分过记回评;失败路径 = 两轮迭代内通过,否则降级定位并记 OD。**测试窗自 v2 生成日重算(v1 的 ≥09-28 预约作废;三分钟导读档覆盖三问)** ⏰ **已超窗 22 天(2026-10-18 标注;>30 天降级记 OD,维护纪律①首次适用)** → 核验:结果回写 skills/proj-overview/DESIGN.md「v2 修订」节(含反馈模板三问)
- [x] **P2 全仓联动同步**(2026-09-25 完成,F051:十处联动全落地——HARNESS-RULES 新类目/方法论 §3.3.1 加行+修订记录行/README 六处/CLAUDE 三处/CONTEXT 两处/根 CHANGELOG 中英双落/STATUS-LOG/双侧同步/en 四份回译 stamp;四门终验全绿)→ 核验:✅「8 个核心 skill」全仓 0 命中 / 脱敏 0 / sync 0 / i18n 0(en 16)/ harness exit=0
- [x] **proj-overview-v2 设计 + grill-Q 压测闭环**(2026-09-26:L0+L1 两层,设计套 [harness/design/proj-overview-v2/](design/proj-overview-v2/);grill W01 九题([归档](questionnaires/archive/proj-overview-v2/))——8 采推荐 + Q7 推翻(「认读第一入口」进 CONTEXT)+ Q4 自定义(OD 状态字段修源);13 项修订全执行含 ⚠ 两项:方法论 §3.3.1 行同步 / OD 29 条状态补齐;核心裁决 = 受众任何开发者 / 认读第一入口 / 行数无上限+派生性质即约束 / summary 全量(ADR 摘要取材约束+OD 状态直读)/ 导读三档 / 八段式 / 全竖向图)→ 核验:✅ 处理报告 + 修订全落盘
- [x] **F052 v2 实现四步**(L1 契约:① SKILL.md 五处修订 + en 回译 + 双侧同步 → ② ADR-0026 修订注记 + 挑战报告 #三 v2 注记 → ③ 产物八段式重生成 + 分型自检 + ADR 摘要抽 3 条人快审 + 逐图渲染验证 → ④ 治理收尾(根 CHANGELOG 中英双落 / README:129·CLAUDE.md:68·en 两镜像描述同步 / skill CHANGELOG / STATUS-LOG)+ 四门终验)→ 核验:L1 DoD 全绿 ✅(2026-09-26 四步全链,见 STATUS-LOG/commit 654e489)
- [ ] **v2 观察项**:① 新人视角测试(失忆测试通过后评估是否升正式验收);② 规模重访触发(ADR>50 或视图>800 行 → 评估年代折叠) → 核验:触发命中时
- [ ] **canonical 修订候选(缓行项)**:「harness 文件人读/AI 读职责分野」论述进哲学/方法论 → 核验:独立 canonical 审查(grill-Q 压测或人逐行审 + 用户批准)通过后执行;重访触发 = v2 失忆测试通过(实践证据成立;v2 已实证到「入口级对称」,证据链 +1)

#### ✅ i18n 支持(英文镜像首期完成:2026-08-22 立项 → 2026-08-26 收官;扩面另立)

> 来源:用户发起「本仓库 i18n 支持:首选语言中文、支持英语、单独文件夹治理、与中文同步、重点关注漂移治理,接轨既有漂移治理资产(铁律 8 / OD-8 / OD-24 / ADR-0024 / skills-sync-check),范围全仓库,镜像翻译」。全库纯中文(230 .md / 23,576 行),无任何 i18n 基础设施。= 重访 readme-revamp「不做英文 README(未来可选项)」已决项。

- ✅ **首期收官(F044–F048 全绿)**:设计套 [harness/design/i18n-support/](design/i18n-support/)+ [ADR-0025](adr/0025-english-mirror-drift-governance-integration.md)。全链:P1 机制 + P2 README(d44a622…33fb967)→ P3 五件 en 镜像(290b2c1…484e24a;七步②.5 实证)→ P4 八件 SKILL.md(b6c7c37…71e7795;gwd 特例 + 裁决 A/B)→ **P5 CHANGELOG 全译 + L0 验收七条终验全过**(①②③ = i18n 五类 0;④ 脱敏 0;⑤ sync 0;⑥ 过期检出二次实测;⑦ en 清点 = TRANSLATABLE 全集 15 件集合相等)。**en 镜像树 15 件 / 术语对照 80 条 / 四门全绿贯穿**;增量协议生效(新 CHANGELOG 条目双落)。
- ⏭ **首期后扩面另立(用户发起时新开块)**:retro 文档 / OD 全量 / archive 翻译纳入 = 改 TRANSLATABLE 白名单 + 同批交付翻译(L2 §4);长期负担回访点 = CHANGELOG 逐条追译(L1 §4.3,W00 #15 已显式暴露)。
- ✅ **既有已决项重访留痕**(L0 #22,P1 已落,2026-08-23):① readme-revamp L0 设计文档该行重访注记 ✓;② 根 CHANGELOG「i18n 立项」条目 ✓ → 核验:两处 grep 命中各 1
- ✅ **scripts/i18n-check.py**(L0 #14 + L1 §2 硬约束,P1 已落,2026-08-23):三检查五类输出 + TRANSLATABLE 随阶段扩容白名单 + EN_NATIVE 豁免;T1–T7 自测全绿(含 L0 验收⑥ 检出可演示);四门全绿
- ✅ **L1 判定项已关闭**(2026-08-23):archive 未进白名单 = 当前无翻译义务(后续迭代纳入须改白名单 + 同批交付);同步标记 = 内容 hash(SHA-256 前 12 位)

#### 🟡 skill 家族形态修订(grill-Q skill-family W01 产出,2026-08-19)

> 来源:[grill-skill-family-w01](questionnaires/archive/_misc/grill-skill-family-w01.md)(10 题裁决;焦点 = 轻任务过度准备 / grill 合并提案 / 精炼判据 / 哲学符合度)。grill 合并提案被否(维持 [OD-12](OPEN-DECISIONS.md),提问方法论第 5 份隐性副本进 [OD-8](OPEN-DECISIONS.md) 治理);核心发现 = 哲学已预判过度准备风险(元原则失败模式表)但 skill 规格层未承接(无轻重分级、无轻量模式、无轻任务下限)。

- [x] **轻量模式规范起草**(Q4-B + Q3/Q4 自定义):三问卷 skill(action-Q / grill-Q / design-Q)已加「轻量模式」节——调研分级(轻任务只读 CLAUDE.md + 直接涉及代码区)+「轻量执行提议」(AI 提议、人拍板,AI 无自裁权)+ 轻量管道(小波直问 / 免归档)+「初步结论先行 + 人工轻验证」条款(与 OD-13 / OD-19 同构)。✅ 2026-08-19 双侧同步完成
- [x] **action-Q 铁律 3 措辞对齐**(Q5-C):铁律 3 已收窄至 description 三口径(多文件 / 多决策 / 涉外部依赖)+ 四判据落地细则附注(单文件 + git 可回退 + 不涉网络/付费/删除 + 无新决策,全客观才豁免)。✅ 2026-08-19 双侧同步完成
- [x] **SKILL.md 分层迁移**(Q8-A,依据 [ADR-0023](adr/0023-skill-md-layered-slimming.md)):样板迁移完成(design-Q dogfood 过程叙述收拢);**全量迁移评估为低收益、缓行**——实测 9 skill 日期注记多为规则出处不可分割,纯过程叙述 < 5%,ADR-0023 主要价值 = 升格机制 + 新增教训归位纪律。存量分层随各 skill 自然大修顺带做(顺手收敛)。✅ 2026-08-19 评估落盘 design-Q DESIGN.md
- [x] **专门「skill 家族使用体验 retro」**(Q10-A):已完成——[skill-family-experience_v1.md](../docs/retro/skill-family-experience_v1.md)(7 题解析:在用 7 / 低频 grill+delegate / 走形式=都不 / 轻任务「流程耗时>>任务」实证 / 价值最大=grill-Q / 可退役=delegate+grill 走 OD 重访 / 结论=形态合理+需裁剪并存)。✅ 2026-08-19;裁剪清单见下两条 + 补充声明(维度可见性)已落 CONTEXT
- [ ] **轻量模式 dogfood 验证**(retro Action Item):下次轻任务自然触发时验证轻量模式是否切中「流程耗时 >> 任务」痛点 → 核验:真实轻任务后回评
- [ ] **delegate 使用率重访**(retro Action Item):delegate 走 [OD-23](OPEN-DECISIONS.md)(首批三次运行或 30 天窗口)→ 核验:OD 触发条件命中时
- [x] **grill 退役**(2026-08-19 用户显式裁决,派生自 mattpocock grill-with-docs、适用场景少):grill 已归 `waste/skills/grill/`(双侧,可回退)+ waste.log;生态位由 grill-with-docs 通用模式承接;全仓活文档同步(CLAUDE/README/CONTEXT/方法论/哲学 §版本内修订),家族 9→8;[OD-12](OPEN-DECISIONS.md) 观察期终止转正式退役。✅ 2026-08-19
- [ ] **五处分工冗余顺手收敛**(Q7-C,不立项):任一处因其他原因修订时,顺手核对 CLAUDE.md 协作图 / CONTEXT skill 家族节 / 方法论 §3.3.1 路由表 / §4.3 两族表 / 各 SKILL.md 内嵌分工表五处对齐(铁律 7 同款策略)

#### 🟡 grill 边界与跑偏治理修订包(grill-with-docs 深钻,2026-08-19)

> 来源:grill-with-docs 绑库深钻「grill-Q vs grill-with-docs 场景区分 / 误用切换 / 跑偏兜底 / 优化机制」。四分支裁决:**G1 认知状态三态接线**(主缺口;G2 判据自指 / G3 中途相变 / G4 冲突裁决全认并存,分别由校准闸门 / 相变协议 / 优先级句承接)+ **入口+中途双检测** + **校准闸门与题级 ❌ 标注双件** + **优化回路走既有三回路**(处理报告质量信号节 → retro 聚合 → ADR-0023 升格;[OD-26](OPEN-DECISIONS.md) provisional 内嵌、台账推迟)。斯多葛视角不落盘(对话层,用户裁决)。
> skill 规格层已授权「包一全授权」落地(2026-08-19):grill-Q SKILL(族间自检 / 入口校准闸门 / 阻塞性逃生舱分流 / 质量信号节)+ FORMAT 规则 15(❌ 专属分叉)+ PROCESSING-RULES(❌ 解析 + ≥2 停波回炉)+ DESIGN(有意分叉声明)+ with-docs SKILL(反向相变条款)+ [CONTEXT](CONTEXT.md)(认知状态三态)。双侧同步 + skills-sync-check 0 违规。

- ✅ **canonical 复压批次(包二)**(2026-08-19 完成,[grill-boundary-canonical-w01](questionnaires/archive/_misc/grill-boundary-canonical-w01.md),9 题:8 采纳 ★推荐 + Q8 推翻推荐 → 项目 CLAUDE.md 同步三态;0 逃生舱 0 ❌;自定义 3 条 + 补充声明 2 条全处理):哲学 §3.1 加「认知状态」行(Q7 保持「两族共管」)+ 方法论 §4.1 接线句(含存疑从重·启发式·学习场景边界)/ §4.3 优先级句(门型>形态;认知状态>可预知性;AI 提议人确认)/ §3.3.1 指针注 / §八 第 25 条(三态机械分类)+ 两文件头修订记录行 + 项目 CLAUDE.md 三态落(速查表指针行 + 协作图节点注)+ CONTEXT 三态补三条边界。版本内修订不升版;OD-4 母本同步累计一笔(仓库外)
- ✅ **dogfood 验证(首次,本波复压即首次真实使用)**:入口校准闸门执行(1 轮确认通过,本次零跑偏——机制在位,未拦到反例,有效性待更多样本)/ ❌ 标注在位未触发(0/9 被标)/ 质量信号节已进处理报告 / 族间自检执行并引用三态(输入已成形,未触发转深钻);**阻塞性分流未遇触发场景,留自然回访** → 后续核验:分流条款首次触发时回评
- 🔶 **harness 文档治理历史分离**(复压补充声明①,用户裁决「1+2」)→ **design-Q feature(governance-history-split)设计套完成(2026-08-20,L0+L1 两层全链 + 收尾面板)**:范围三域(skill 体系 + harness/design/ 层文件 + CLAUDE.md 仓库状态节,TODO 历史块排除);核心裁决 = 注记全迁(推翻 2026-08-19 缓行评估)/ 双侧常态性形态分工(全局=分发洁净开箱:SKILL.md+引擎+FORK-NOTES,无 DESIGN/CHANGELOG;项目=车间完整)/ 载体三件(skill CHANGELOG 仅项目侧 + FORK-NOTES 双侧一致 + harness/STATUS-LOG 内部状态史)/ sync-check 历史层类规则 + EXCEPTIONS 清空 / 增量协议五类触发 + ADR-0023 升格衔接。设计套 [L0](design/governance-history-split/L0-vision-scope-acceptance.md) + [L1](design/governance-history-split/L1-contract-gov-history-split.md) + [ADR-0024](adr/0024-governance-history-split-dual-form.md) + OD-10/24/8 联动注已落;问卷 4 份归档 [governance-history-split/](questionnaires/archive/governance-history-split/)。**下一步(收尾面板裁决)**:① ~~grill-Q 压测设计套~~ **✅ 已完成(2026-08-20,[grill-gov-history-split-w01](questionnaires/archive/governance-history-split/grill-gov-history-split-w01.md) 单波收口:10 题 9 采推荐 + Q10 推翻,0 逃生舱/0 跑偏;两处已核实硬矛盾 = 全局侧非 git 删除语义 + 外部实证条目归宿冲突;10 项修订全授权已执行——L0 验收 5 改「迁移自身事件即首验」+ L1 九处(删除前置检查 ⚠/DOGFOOD-LOG 双载体 ⚠/引擎头部拆分/锚点更新义务/「规则本体」定义/索引行头部/根 CHANGELOG 义务/TODO 头部压缩/FORK-NOTES 条目级精简)+ ADR-0024 补 Q2 特例与压测回灌注)** → ② long-running 单线程串行执行:P0 协议落盘(HARNESS-RULES 第九节 + sync-check 类规则 + **DOGFOOD-LOG 白名单登记**)→ P1 skill 域 → P2 design 域 → P3 CLAUDE.md 域(+ TODO 头部压缩顺手项)→ P4 全局侧重整(**走删除前置检查:每删前 diff,不一致先抢救**)+ 三脚本验收 + 根 CHANGELOG 记一条(迁移即 dogfood 载体,验收 5 = 本 feature 自身事件入 CHANGELOG 抽查)→ 核验:L0 验收六条 + migration-map_v1 对照
- ⏳ **grill-with-docs 分工/命名重估**(复压补充声明②,用户裁决转单点深钻):with-docs 批量功能已被 grill-Q 取代,生态位剩单点深钻 + 通用模式,名实关系重估(触 OD-22 重访:作者主动重估,与 OD-12 grill 退役同权)→ 核验:深钻会话发起时

#### 🟠 v3 设计修订项(grill-Q v3-design W01 产出)

> 来源:grill-Q 压测 v3 设计套(VISION/HLD/LLD),12 题全采纳。挖出设计期盲点,回灌 HLD/LLD。
> ✅ **已执行(2026-07-29)**:9 项修订全部落 [HLD_v2](design/hld_v2.md) / [LLD_v2](design/lld_v2.md);Q2+Q12 → [ADR-0005](adr/0005-pillar-standard-wording.md);Q3 章节策略 → **彻底重排**,[ADR-0006](adr/0006-v3-chapter-restructure.md)。归档问卷 [grill-methodology-v3-design-w01](questionnaires/archive/methodology/grill-methodology-v3-design-w01.md)。
> ✅ **已落地(2026-07-29,long-running 会话 001)**:9 项随 v3 起草全部实现并 DoD 验证(grep 证据见 `.claude/claude-progress.txt`)。

- ✅ **HLD#11 标准措辞按 [ADR-0005](adr/0005-pillar-standard-wording.md) 修订**:定义版(CONTEXT/README/CLAUDE)+ 完整版(v3§2.1),核心子串四处 grep 一致
- ✅ **HLD#9 三层立论模型表加因果方向**(Q1):v3 §2.1 表头「层(因果方向 ↓)」+ ↓导致/↓表现 行
- ✅ **HLD#1 章节策略**(Q3):**结论 = 彻底重排**(用户定夺,见 [ADR-0006](adr/0006-v3-chapter-restructure.md));v3 章节按新立论重排,锚点全量重写
- ✅ **LLD 加 §2.1 改写回归 DoD**(Q4):LLD_v2 L4 已加;v3 grep 验证「有效上下文/120k/400k/双支柱」全在
- ✅ **LLD#7 v3 文件头写完整谱系**(Q5):v1 单支柱 → v2 双支柱 → v3 补机制层 + 推导链
- ✅ **LLD 补 §十一 失败模式表更新**(Q6):v3 §十一 #19–22(三层误读 / 双靶子失衡 / (a)(b) 混淆 / 标准句脱节)
- ✅ **LLD#12 DoD 脚本具体化**(Q7+Q8):核心子串 grep + 章节清单核对 + § 引用 Python 校验,均已在 v3 发布门执行
- ✅ **LLD#13 回归 DoD 措辞修正**(Q9):LLD_v2 已修;v3 按「内容不丢」执行关键概念 grep 全过
- ✅ **HLD#8 CONTEXT 术语清单扩展**(Q10+Q11):CONTEXT 新增「第一支柱术语分层(v3)」节,8 术语全部落盘标层级

#### 🔴 methodology_v3 起草工作包(grill-Q W01 产出 · ADR-0004)

> 来源:grill-Q 压测 methodology_v2([W01](questionnaires/archive/methodology/grill-methodology-v2-w01.md)),D7 核心发现——第一支柱立论实质偏离作者本意,「AI 幻觉式决策」机制层缺席。详见 [ADR-0004](adr/0004-methodology-v3-hallucination-thesis.md)。
> ⚠️ **实现规格以 [LLD_v2](design/lld_v2.md) 为准**(P0 章节设计 → P1–P4,5 阶段);本块为 ADR-0004 时期的初始拆分,章节策略已升级为彻底重排(ADR-0006)。

- ✅ **升 methodology_v3,补全第一支柱机制层**(ADR-0004 决策 1,2026-07-29 完成):
  - ✅ 两类信息断层(v3 §1.2:人与人 → AI 替代角色挂 §6.2;人与AI → 问答对齐挂第五章),返工框架保留为症状层
  - ✅ §2.1 正面因果立论:「背景缺失 → AI 在信息真空中的幻觉式自作主张决策 → 返工。问答逐步对齐需求,是对抗此机制的直接手段」(blockquote 独立引用形式,DoD Q8 核验通过)
  - ✅ §2.1/§7.6 过载对策链:design-Q 沉淀落盘 → /compact 压缩;点明「缺失 vs 过载两环节不矛盾」
  - ✅ §5.1 (a)(b) 盲区小节,grill 锚定 (b);§十二 加背景缺失自查项
  - ✅ 双靶子:vibe coding 主叙事限 §一 + 立论挂接点,传统 SDLC 原位保留为对照(grill-with-docs 压测定案)
- ✅ **CONTEXT.md 同步**(ADR-0004 决策 3,2026-07-29):第一支柱换 ADR-0005 定义版;8 术语分层清单落盘
- ✅ **README.md / 项目 CLAUDE.md 开篇同步**(2026-07-29):双支柱表述与 v3 一致;另修复 CLAUDE.md 两处——导航节 v2→v3 链接、脱敏映射真实名复述(脱敏门 2 命中 → 0)
- ✅ **OD-4 母本同步**(2026-08-01 执行,commit b16328e):作者另外两个仓库副本均已标注「开发副本,以 v3 为准」(仓库外动作)
- ✅ **v3 起草驱动方式抉择**(2026-07-29):design-Q 设计套 + long-running-agent 起草 + grill-with-docs 压测 P0 章节大纲,未裸写;**遗留可选质量门:grill-Q 压测 v3 成稿**

#### 其他待办

- ✅ **harness-check.py 问卷命名正则补 LN 制支持**(2026-08-20,readme-revamp feature 首个 LN 制问卷触发;2026-09-25 随 human-project-view 实现期基线修复执行):init/feature 正则已加 LN 层名支持(`L\d+-[a-z0-9-]+`),11 条既存告警全消 → 核验:✅ 修正后 harness-check 对 LN 制问卷 0 告警(exit=0)
- ⏳ **术语全面审计(B 方案)**(2026-08-05,repo 级设计 vision Q4 自定义入档):v4 术语折中审计落地后执行——逐术语判定保留/合并/删除/换学科标准词,CONTEXT 重写,方法论全文 + skill 规格同步(人因工程/软件工程/运筹学学科对接)。**扩围(2026-08-18,grill-Q first-principles W01 Q10 用户裁决 A)**:审计对象从领域术语扩至**元词汇**(支柱/学科/视角/环节/闭环/契约/纪律/装置/锚点/层级/切片)——治术语的体系自己的元词汇零定义,「第四学科视角」更名史即歧义实害;逐元词判定保留/合并/删除,与领域术语同批出审计报告

#### 🔴 repo 级设计落地执行(2026-08-05 设计完成,规格 = [LLD](design/repo/L2-build-repo-phases-dod.md))

> 来源:repo 级 design-Q(vision→hld→lld 全流程,参考「项目A」架构;设计套 = VISION/HLD/LLD + 问卷 4 份)。规格见 [harness/design/repo/](design/repo/)。P1–P5 已由 long-running 执行(commit: cb68950 / cb04faf / 9686a61 / 1e2ee28 / 6bd7aed),每阶段 DoD 全绿(脱敏 0 / 断链仅豁免 / 内容不丢)。

- ✅ **P1 harness 区迁移 + 链接改造**(2026-08-05):docs/design/ + docs/questionnaires/ → harness/(git mv);129 处字符串替换 + 相对链接重算;5 skill 落盘路径同步;断链 96 → 7 豁免
- ✅ **P2 术语判定表 + CONTEXT 更新**(2026-08-05):8 术语全保留(学科参照注记)+ 新词三条件门槛;ADR-0005 核查无替换无需修订
- ✅ **P3 方法论 + 哲学 v4 内容修订**(2026-08-05):§零 受众收窄个人 / §2.2 机制层对称化(无护栏 → 劣化)/ 哲学三学科化(§一 人因、§六 软工、§七 运筹新节)/ v3 归档 archive/ / 全库 v4 链接
- ✅ **P4 实操同步 + 入口**(2026-08-05):CLAUDE.md 瘦身 6 节(规范优先级唯一权威处)+ AGENTS.md 零内容路由 + README 三区模型与发布说明;实操文件无受众表述无需改(压测 Q9)
- ✅ **P5 ADR + 归档**(2026-08-05):ADR-0008/0009/0010 落地;v3 移 archive/ + 谱系更新
- ⏳ **P6 发布门 + dogfood**(进行中):① OD-4 母本同步——**已执行**(2026-08-05,7 处副本标注「开发副本,以 v4 为准」,复核发现 07-30 标注因清理丢失已重标,证据入 OD-4);② 语义人审(含 git 提交信息,OD-1 ②);③ dogfood——实操文件一次真实轻量修订任务按新规范走通(**验收 = 用户实际执行**,压测 Q11)

- ✅ **脱敏语义人审**(OD-1 ②,2026-08-01 完成):subagent×4 全文遍历执行(归档问卷 / docs+根 / skills+scripts / git 层),占位通顺度与语义指纹均审;发现与修复见🟡节两条 ✅;遗留 git author 身份与历史指纹两项决策(见下)
- ⏳ **design-questionnaire 正式设计**:vision → HLD → LLD。本批 [ADR](adr/) / [OD](OPEN-DECISIONS.md) 作输入
- ✅ **远程仓库建立 + push**(2026-07-29):[code-cycler/info-driven-ai-se-harness-engineering](https://github.com/code-cycler/info-driven-ai-se-harness-engineering),首次推送 2 个 commit(建仓全量 + long-running 工件);push 前 OD-1 三道门全绿(脚本 0 命中 / 语义人审已过 / 映射表外置)
- ⏳ **CONTRIBUTING + issue 模板**(OD-3):experimental 维护声明落地
- ⏳ **skill 内容审校**:复制的 7 skill 是否完整;引擎副本漂移(OD-8)是否需在 skill 区 README 说明
- ⏳ **可迁移性单点深钻**(可选):对 OD-2 逐 skill 盘 Claude Code 依赖,产出「理念 vs 执行依赖」清单(用 grill-with-docs)
- ✅ **methodology_v3 三块拆分执行**(2026-08-04 完成,ADR-0007 + [HLD](design/hld-methodology-separation.md),long-running-agent 驱动):三文件迁移(methodology_v3.md 678 行 / philosophy_v1.md / practical_v1.md,28 块回归验证内容不丢)+ 问题引子段 + 17 处跨文件 § 引用改造 + §7.4-7.6 移实操 + action-Q 机制论述(候选③消项)+ 导航 4 处 + 回归 DoD 全绿(章节 22 项/核心子串 14 项/链接 81 个)+ 脱敏门 0 命中;**验收信号(压测 Q10):拆分落地后首次实操文件修订走轻量流程(免 OD-4/四处锁定)成功走通——待观察**
- ⏳ **引擎副本 §8.8 旧锚点漂移处置**(ADR-0007 知识发现,2026-08-03):三份 QUESTIONNAIRE-FORMAT(grill-Q:83 / design-Q:131 / retro-Q:82)引「方法论 §8.8」为 v2 旧锚点,v3 已无此节——更新为 v3 对应节或改为不标节号

#### 🟢 行动前细节确认 skill(grill-Q W01 压测产出,2026-07-30)

> 来源:[grill-preaction-confirm-skill-w01](questionnaires/archive/preaction-confirm/grill-preaction-confirm-skill-w01.md),15 题全答(11 勾选 + 4 自定义)。压测对象:复用 design-Q 引擎 + 阈值 ≤2→4 + preview 保留的行动前确认 skill 提案。
> 核验时机:skill 创建完成时,核对其 DESIGN.md 是否含全部 15 题裁决 + dogfood 跳过理由;同步启动时核对 7→8 六处文件。

- ✅ **创建新 skill**(2026-07-30):[skills/action-questionnaire/](../skills/action-questionnaire/)——SKILL.md + 引擎副本×2(含 W00 节改 confirm-list)+ DESIGN.md(15 题裁决全录 + 被否决项 + 漂移声明 + dogfood 范围);脱敏门 0 命中。15 题裁决落实:① 独立新 skill;② 阈值 ≤4(经验估值待校准);③ preview 更名 confirm-list 改确认式;④ confirm-list 为主、正式题波兜底;⑤ 铁律 2 环境现实验证;⑥ 归档留痕 + 三条件升格;⑦ 非正式行动写操作默认确认;⑧ delegate 显式声明继承白名单才豁免;⑨ 隐式骨架六要素终止判据;⑩ 不嵌入 long-running、feature 级转出提醒;⑪ 1 轻量 dogfood 案例作同步门槛;⑫ 引擎第 4 份副本含 W00 节 + 有意分叉声明(OD-11)
- ✅ **命名定 `action-questionnaire`**(2026-07-30,Q14 自定义「action *」解读为 action 前缀 + 问卷族后缀;改目录名双向门可逆)
- ✅ **canonical 同步(7→8)**(2026-08-03,confirm-canonical-sync-7to8-w00 全确认执行):门槛 2026-07-31 已过(action-Q 首案例,见下节🟡);6 文件 7 处全部落地——methodology_v3(§快速上手/§8.3 分类表加「确认」行)、README×2、CLAUDE.md、CONTEXT.md、ADR-0003、OD-2 计数重测(Ask 18 / sub 4);连带修订:CLAUDE.md 状态节刷新至 2026-08-03、OD-13 触发②「第 8 个」措辞、README/v3/CLAUDE 三处 mermaid 图补 action-Q 节点

#### 🟡 skill 家族生态位分析产出(action-Q 首次 dogfood,2026-07-30/31)

> 来源:[confirm-skill-niche-overlap-w00](questionnaires/archive/_misc/confirm-skill-niche-overlap-w00.md)。结论:7(+1) skill 无真重叠(三件套 = 连续体 + 交互轴分工);grill 家族不可替代性退守三残差(深依赖链 / 即时反馈偏好 / 零留痕)。
> 本 dogfood 案例同时是上节「canonical 同步(7→8)」的门槛案例——D-1 回修完成 + DESIGN.md 记录后门槛过关。
> 核验时机:F1–F4 下次修订对应文件时逐项核对;F6 以 grill-Q 压测完成清单为准。

- ⏳ **F1 grill / grill-with-docs SKILL.md 路由表补 grill-Q**(pasted-plan 场景无路由;grill 的 supporting-info 仅对比 with-docs)——挂 OD-12(grill 处置重估时一并处理)
- ✅ **F2 grill-Q description「同用途不同交互」措辞修订** —— 2026-08-01 被 R5 吸收执行(80/20 层位表述替换)
- ✅ **F3 v3 §5.3 两族表落盘行拆分 grill vs with-docs** —— 2026-08-01 被 R2 吸收执行(落盘行拆分 + 「判断成本层位」行新增)
- ✅ **F4 v3 §8.3 触发词表补「计划评审」裁决轴** —— 2026-08-01 被 R7 吸收执行(二八判据分流)
- ⏳ **F6 重估 §5.2 / 合并 grill 家族** → 转 grill-Q 压测(W01 已生成);**2026-07-31 W01 作废**(用户裁决):「合并」框架被「grill-Q 原初设计意图(80/20 原则 + 忠于 with-docs 问卷化演进,减少判断成本)」取代,由「生态位区分」行动承接([confirm-grill-niche-distinguish-w00](questionnaires/archive/_misc/confirm-grill-niche-distinguish-w00.md))
- ✅ **D-1 回修 action-Q PROCESSING-RULES 补充声明第四类**(2026-07-31 完成:解析规则 3 + FORMAT 规则 12 补「用户先验结论 → 待验证假设」;repo + 用户级双副本同步;头部分叉声明 #4 + DESIGN.md 有意分叉 #6;用户小波裁决「只改 action-Q」,canonical 未动)
- ✅ **R1–R9 生态位区分文档修订(深度 A)**(2026-08-01,[confirm-grill-niche-doc-revisions-w00](questionnaires/archive/_misc/confirm-grill-niche-doc-revisions-w00.md) 全勾确认):80/20 判断成本原则落 v3(§5.2 保留段改写 / §5.3 两族表层位行+落盘行+选择原则 / §4.2 环节 2 层位与交接 / §8.3 触发词二八分流 / 附录 C 续行)+ CONTEXT Grill 家族节 + grill-Q & with-docs description 层位正名 + grill-Q DESIGN.md 原初原则补记;skill 三文件双副本同步;脱敏扫描发现 OD-4 既有真实名命中(见下,非本次引入)
- ✅ **脱敏门修复(2026-08-01,用户授权选项①+③)**:OD-4 行 47 真名改占位 + tip 提交 amend(b16328e,信息+内容同修;OD-1/OD-12 随 amend 并入);提交内与工作区复扫均 0 命中。流程改进已落:OD-1 占位方案 ② 纳入「git 提交信息」人审(扫描盲区,本次即实例)
- ✅ **脱敏语义人审(subagent×4 全文遍历,2026-08-01)**:🔴0 阻断;技术栈指纹(真实库名/内部 ADR 编号)4 处泛化、取证指针 1 处弱化、单字母「A」正字「作者」、ADR-0001 描述词 2 处删除;方法论 v2 移入 archive/ + 3 处断链修复
- ⏳ **git author 身份决策**(人审遗留):已推送 5 提交携带作者邮箱(QQ 号)+ handle(handle 在脱敏映射表内);选项:接受现状 / 改 git config 止血未来提交 / 历史改写 + 强推(单向门级,破 fork/clone)。建议至少做 config 止血
- ⏳ **已推送历史中的语义指纹**:skills 技术栈细节与 OD-7「另一公开项目」链已随首次推送公开(本轮已 fix-forward);历史是否改写与上一项一并决策

#### 🔵 AI 双轨对照 pilot + 问卷默认勾选试点(grill-Q ai-autonomy W01/W02 压测产出,2026-08-01)

> 来源:[grill-ai-autonomy-w01](questionnaires/archive/ai-autonomy/grill-ai-autonomy-w01.md)+ [w02](questionnaires/archive/ai-autonomy/grill-ai-autonomy-w02.md),共 18 题全答,0 逃生舱。压测对象:用户双轨构想(影子模式 + 冠军挑战者)与 skill 改动提案。裁决落 [OD-13](OPEN-DECISIONS.md)(双轨 pilot 立项,含 W02 补正)/ [OD-14](OPEN-DECISIONS.md)(默认勾选试点,5 条边界)。
> 核验时机:各行动完成后,核对是否满足 OD-13/OD-14 的边界条款(单向门豁免 / 选项排序 / 取消率设防 / 禁区保留 / mode: full 底线不变)。

- ✅ **shadow pilot skill 创建 + 首轮 dogfood**(2026-08-01 创建;2026-08-03 首轮反馈沉淀):`~/.claude/skills/shadow/`(SKILL.md + DESIGN.md)——先影子后真实、影子 = 自动 dogfood 不设 N、subagent 仅双轨、权限 = delegate `mode: full` 排除集、验收 = 事前 DoD + 端到端测试 + 人仲裁、日志脱敏(绝对路径 → `~`,相对路径引用允许)。**暂不入家族**(OD-13,家族化 = OD-13 重访触发②);仓库 skills/ 暂不放置(pilot 期不进入分发面)。首轮 dogfood(DOGFOOD 沙盒 shapez-game-test):**「AI 自评可玩 ≠ 人类可玩」实证 + 价值定位调为模板/demo + 升级条件化(人试玩通过)**,数据落 OD-13
- ✅ **design-Q 默认勾选试点执行**(2026-08-01,用户授权执行):QUESTIONNAIRE-FORMAT(W00 预勾 + 选项排序 + 问题级排序 + 单向门豁免)+ PROCESSING-RULES(默认勾选设防节:取消率 / 确认点 / 3 波零取消回退)+ SKILL.md(W00 段/作答/统计);用户级 + 仓库级双副本同步(脱敏差异保持);只改 canonical,四副本同步留 OD-8 重访(OD-14)
- ✅ **delegate 多模式执行**(2026-08-01,用户授权执行):SKILL.md「全权模式(mode: full)」节(白名单反转排除集,底线 + 留痕不变)+ delegation-template.md frontmatter `mode` 字段 + 实测条款「实测(只读)可自主、归类仍交人/入排除集」;双副本同步(OD-13 W02 Q3/Q4)
- ✅ **日志脱敏规则**:已落 shadow SKILL.md 铁律 5 + 落盘表(绝对路径 → `~`,不进公开仓库)(OD-13)

#### 🟣 design-Q skill 规格整理(grill-Q skill-spec-revamp W01 压测产出,2026-08-06)

> 来源:[grill-skill-spec-revamp-w01](questionnaires/archive/skill-spec-revamp/grill-skill-spec-revamp-w01.md),11 题(9 认定/部分认定 + 1 不认定 Q9 + 0 逃生舱)。压测对象:design-Q skill 规格整理设计套([VISION](design/skill-spec-revamp/VISION.md) / [HLD](design/skill-spec-revamp/HLD.md) / [LLD](design/skill-spec-revamp/LLD.md))。D1–D8 全覆盖(D3 预审:HLD H2 被否决项充分)。9 项为**设计套(工件)修订建议**——修订完善后进 long-running 实现(P1–P4)。
> 核验时机:设计套修订执行后逐项核对;long-running 实现前设计套须含全部修订。
> **✅ 9 项全执行(2026-08-06/08-07)**:Q3/Q5/Q6/Q1+Q10/Q2/Q4/Q8/Q11 → [LLD](design/skill-spec-revamp/LLD.md)(重写整合,🔧 标注)+ [HLD](design/skill-spec-revamp/HLD.md)/[VISION](design/skill-spec-revamp/VISION.md)(Q6 回灌);下述各项 ⏳ 已随本次执行落地(等价 ✅)。**✅ Q7(retro 落点 + 路径区分)grill-with-docs 深钻定案**——retro 文档项目固有 docs/retro/、落盘根边界 = design/questionnaires/adr 三件、skill 内部 vs 宿主路径区分规则,结论落 LLD 2.6。

- ⏳ **Q3 long-running 改动遗漏**(D5+D7,认定):LLD 补 long-running SKILL.md 改动(§5.3 读归档问卷路径配置化)+ HLD/LLD 对齐——long-running 确读归档(已核实 §5.3),非仅 .claude/feature_list
- ⏳ **Q5 P3 diff 0 vs OD-8**(D4+D7,认定):LLD P3 DoD 界定「diff 0 仅指落盘映射节,不含各副本有意分叉区(action-Q 小波阈值/confirm-list、grill-Q stage 标记)」——防 P3 执行破坏 OD-8
- ⏳ **Q6 无 CLAUDE.md 项目**(D5,认定):方案 R SKILL.md 路径决定第 1 步加「CLAUDE.md 不存在则跳过声明识别,直接默认 harness/ + 落盘前确认」
- ⏳ **Q7 retro 落点 + 路径区分**(D5+D7,认定 + 耦合项):① retro 复盘文档落点归属定(项目固有 docs/retro/ 还是 harness/);② 四副本同步规则补「只改宿主项目落盘路径,skill 自己 SKILL.md/DESIGN.md 引用的 skill 目录内部 docs/ 不动」——**建议转 grill-with-docs 单点深钻(用户标注耦合项)**
- ⏳ **Q1+Q10 声明关键词漏读**(D1+D2,部分认定):SKILL.md 关键词清单标注「非穷举,确认点兜底」+ 落盘前确认提示「未命中声明,将用默认 harness/(显示命中/未命中哪条关键词)」
- ⏳ **Q2 最小必含形式主义**(D1,部分认定):STAGE-SKELETONS 头部反简化声明强调「约束内容非仅结构(可被实现期直接执行,非占位/非『见后』)」
- ⏳ **Q4 确认疲劳**(D4,部分认定):每波处理报告顶部标注「落盘根 = X(首次确认于 Wnn)」,用户每波可见可纠
- ⏳ **Q8 机制回归可验证性**(D6,部分认定):机制回归补可脚本化子检查(生成测试问卷后 grep frontmatter 字段齐全 / grep 🤔 逃生舱每题在位),人跑 + 脚本核
- ⏳ **Q11 落盘根定义显式化**(D8,部分认定):「落盘根」在 design-Q PROCESSING-RULES 落盘映射节显式定义(已隐含),四副本同步扩散;不进 CONTEXT(skill 机制词)
- ✅ **Q9 P4 跨项目验证**(D6,不认定):L5 已说「临时沙盒」,执行时自定即可,无需 LLD 细化

#### ⚪ design-Q 未验证假设生命周期管理(2026-08-07,action-Q 确认)

> 来源:[confirm-design-q-unverified-assumptions-w00](questionnaires/archive/_misc/confirm-design-q-unverified-assumptions-w00.md)(W00 15 条确认 + 小波:复用前重验扩散到 action-Q)。缺口:design-Q 验证纪律锚定「出题时」,构想 / 需求随问卷演进,早期未实测信息可能在下一阶段成为规划支撑。机制已落:design-Q SKILL.md §1(台账 + 复用前重验)+ §5(闸门汇报)+ DESIGN.md D27–D30;action-Q SKILL.md 第 1 步(复用前重验)+ DESIGN.md 扩散记录;双副本同步。
> 核验时机:后续真实 design-Q 流程中 dogfood——核对台账落点(处理报告节)与闸门汇报是否如规格运转;机制覆盖度不足或形式主义冒头时回修订。

- ✅ **机制落盘**(2026-08-07):design-Q + action-Q SKILL.md / DESIGN.md 双副本同步完成
- ⏳ **dogfood 验证**:首次真实 design-Q 流程走新机制(台账收集 → 闸门汇报),核对可执行性

#### 🟤 harness 文件管理规格压测(grill-Q harness-file-mgmt W01 产出,2026-08-08)

> 来源:[grill-harness-file-mgmt-w01](questionnaires/archive/harness-file-mgmt/grill-harness-file-mgmt-w01.md),14 题(用户以补充声明定向,未逐题勾选)。压测对象:skill 家族 harness 文件管理规格(ADR-0011 硬编码 + 各 SKILL.md 落盘路径)。**用户裁决(补充声明)**:① harness 文件严格归 `harness/` 父级 + 父级下子文件夹分层,**不污染项目根**;② 设计 doctor-for-harness skill 处理演进中的文件迁移/规范;③ 格式反馈:单波次上限 10、直接问答上限 3。
> 立项见 [OD-15](OPEN-DECISIONS.md)。核验时机:✅ 4 项全部执行,逐项核对落地。

- ✅ **doctor-for-harness skill 设计**(2026-08-08,commit 7310dd0):设计套 VISION/HLD/LLD + ADR-0012/0013 + OD-15 更新;分层落地作为其第一个治理任务
- ✅ **harness 分层迁移执行**(2026-08-08,F019,commit 5a0221a):design/ 已天然分层(ADR-0012 判定句确认),本次实为确认 + 归档链接修复(9 处层级链接 + 3 处豁免)
- ✅ **harness 分层落地**(2026-08-08,commit c825e75):41 份归档按 feature/主题迁入 10 子目录(methodology/repo-design/skill-spec-revamp/doctor-harness/skills-harness-consistency/ai-autonomy/preaction-confirm/merge-grill-family/harness-file-mgmt/_misc)+ [archive/README.md](questionnaires/archive/README.md) 索引;HARNESS-RULES 第四节「存量不挪」→「允许整批迁移」;断链回归 0 新增 + harness-check 0 违规
- ✅ **格式反馈落地**(2026-08-08,commit 630fe85):单波次上限 10、小波阈值 ≤3 四副本统一(OD-11 分叉修订)+ MIGRATION-FLOW 迁移流程文档

#### 🟠 doctor-for-harness 设计套压测(grill-Q doctor-harness W01 产出,2026-08-08)

> 来源:[grill-doctor-harness-w01](questionnaires/archive/doctor-harness/grill-doctor-harness-w01.md),10 题全认定(A)。压测对象:doctor-harness 设计套(VISION/HLD/LLD + ADR-0012/13)。可沉淀项已落 [OD-16](OPEN-DECISIONS.md)(可选档重访)/ [OD-17](OPEN-DECISIONS.md)(使用率验证)。下述 7 项**工件修订建议已全部执行**(2026-08-08,用户授权,commit 2629e2f)。
> 核验时机:✅ 已执行,逐项核对落地。

- ✅ **Q1+Q8 校验脚本补 design/ report 模式**:harness-check.py 加 report_design_layout(列裸放/子目录现状,不判对错);HLD 选型表补 report 被否决项
- ✅ **Q2 LLD「四节」→「五节」**:LLD 三处 + DoD grep 同步
- ✅ **Q3 ADR-0013/LLD 回灌 F019 实证**:补「design/ 已天然分层,本次实为确认 + 归档链接修复」
- ✅ **Q4 豁免清单同步义务**:harness-check.py EXEMPT_PREFIXES 注释 + HARNESS-RULES 第三节
- ✅ **Q6 HARNESS-RULES 归属校验归属明示**:第二节补「各 skill 落盘前执行,doctor-harness 只给判据」
- ✅ **Q7 dogfood 通过定义**:doctor-harness DESIGN.md 补定义(F019 符合)
- ✅ **Q10 HARNESS-RULES 补「布局合规」定义**:第五节补(脚本可查三检查 + 分层人工判据)

#### ✅ 哲学 v4 系统工程视角压测修订包(grill-Q philosophy-v4 W01 产出,2026-08-10,已执行)

> 来源:[grill-philosophy-v4-w01](questionnaires/archive/methodology/grill-philosophy-v4-w01.md),10 题(9 题选 C 推荐 + Q7 澄清为「新开精简小节」),0 逃生舱。压测对象:哲学 v4(canonical),从运筹学 / 人因工程 / 软件工程三学科视角压测。**10 项哲学修订建议已全部执行(用户授权,2026-08-10)**:philosophy_v4.md 8 处 + methodology_v5.md 2 处(§2.1 两套尺度 + §5.2 题量同步);CONTEXT 学科注记 2 处;无新增 ADR/OD(Q9 复用 OD-13)。验证:旧措辞全改 / 新增内容在位 / 脱敏门 0 命中 / 历史 archive 母本不动。
> 核验时机:✅ 已执行;遗留 = OD-4 母本同步(见下)。

- ✅ **Q1 80/20 降格表述**(运筹/D1):哲学 §7.1「运筹学注脚」→「经验启发式(类 Pareto,非定理,无量化模型)」+ 诚实标注事后补述
- ✅ **Q2「决策并行化」措辞精确化**(运筹/D7+D8):哲学 §1.3「决策本身被并行化」→「减少 LLM 串行往返;判断仍逐题串行」
- ✅ **Q3「规划成本可忽略」软化带阈值**(运筹/D1+D4):核心论断 →「相对返工通常较小,但随深度边际递增,过阈值产生形式主义」
- ✅ **Q4 情境意识 / 心智模型拆分双挂**(人因/D8):哲学 §一 拆分双挂;CONTEXT 学科注记已落
- ✅ **Q5 有效上下文两套尺度**(人因/D1):methodology §2.1 + CONTEXT 区分 token 尺度 vs 人认知负荷,标注不可换算
- ✅ **Q6 返工归因加限定 + 被否决项**(软工/D1+D3):哲学 §1.2「信息断层是主要归因」+ 被否决归因(AI 能力边界 / 需求漂移 / 集成意外)
- ✅ **Q7 AI 能力天花板盲点**(软工/D5,澄清为「新开精简小节」):哲学 §一 新增 §1.4「信息流转框架的边界:AI 能力天花板」
- ✅ **Q8 题量数字修正(确凿)**(软工/D7):哲学 §1.3 + 失败模式表「10–15」→「上限 10」+ methodology §5.2 同步(历史 archive 母本不动)
- ✅ **Q9 shadow 双轨 pilot 状态标注**(运筹/D4):哲学 §7.2 加「状态注:pilot 阶段,首轮实证 AI 自评 ≠ 人类可用,价值待定,非已验证方法」
- ✅ **Q10 核心论断代理指标 + 学科挂接诚实标注**(软工/D6):核心论断补代理指标(返工率 / 工时作 retro 自评项)+ 顶部学科挂接标注阐述性借用非经验证
- ⏳ **OD-4 母本同步(仓库外动作,待用户执行)**:W01 + W02 两批 v4 内部修订(未升 v5,共 philosophy 15 处 + methodology 3 处 + CONTEXT 2 处),作者其他位置的 v4 副本内容与本仓库 v4 漂移;需重审 OD-4 策略——同步改副本 或 接受漂移至 v5。属仓库外动作,agent 不代执行。

#### ✅ 哲学 v4 压测 W02(§六分工表 + §6.2,2026-08-10,已执行)

> 来源:[grill-philosophy-v4-w02](questionnaires/archive/methodology/grill-philosophy-v4-w02.md),8 题全选 C,0 逃生舱。补压 W01 未审视的 §六分工表 + §6.2 AI 替代角色。**8 项已全部执行**(用户授权):philosophy 7 处 + methodology §十 1 处。无新增 ADR/OD/CONTEXT(Q2 复用 delegate/OD-13,Q5/Q7 指向 §七 + delegate)。验证:8 处在位 / 脱敏 0 / harness-check 0 违规。
> 核验时机:✅ 已执行;OD-4 母本同步并入上一节同一条(本批同属 v4 内部修订)。

- ✅ **W02-Q1 代码审查签字权**(软工/D1+D7):分工表代码审查行 人✅签字权 / AI✅辅助发现问题 + 图例脚注
- ✅ **W02-Q2 白名单单向门风险**(软工/D2):分工表后加「误纳入单向门类(删除/发布/付费/对外传播)+ 禁区清单防线(见 delegate/OD-13)」
- ✅ **W02-Q3 上下文管理拆分**(人因/D1+D8):分工表行拆「决定给人✅ / 执行(检索·压缩·加载)给 AI✅」
- ✅ **W02-Q4 分工表图例脚注**(软工/D6):✅主导 / 辅助 / 执行 / 审阅 / 签字权 最小操作定义
- ✅ **W02-Q5 §6.2 红利来源精确化**(运筹/D1+D5):「消除人际等待与传递失真 vs 单人多任务」+ 单人串行约束
- ✅ **W02-Q6 §6.2 被否决项**(软工/D3):补「保留人工角色 / 部分替代(关键判断仍人)」
- ✅ **W02-Q7 §6.2 单人认知负荷代价**(人因/D4):「判断密度全压单人 → 对策 80/20 分层 + delegate 下放」
- ✅ **W02-Q8 §十「1–2 人」→ 个人开发者**(软工/D7,确凿):与 v4 受众收窄同步

#### 🔶 哲学 v5 立论重构(grill-Q discipline-mapping W01 补充声明,2026-08-10)

> 来源:[grill-discipline-mapping-w01](questionnaires/archive/methodology/grill-discipline-mapping-w01.md) **补充声明**:用户提议「开新版哲学文件(philosophy_v5)+ 安全科学升支柱级 + 强调去 AI 黑盒」。这超出 grill-Q(压测)范围,是 **design-Q 级(生成式立论设计)**。grill-Q W01 的 10 项决策(分层策略 / 机制判据 / CONTEXT 学科地图 / OD 回顾)已落 [ADR-0014](adr/0014-discipline-mapping-strategy.md) + [CONTEXT「项目学科地图」节](CONTEXT.md) + [OD-18](OPEN-DECISIONS.md);Q1 哲学挂接 + Q3 元原则注记等哲学正文修订**不在 v4 落地,转 v5**。
> 核验时机:v5 design-Q 设计套产出后,按 P3(类比 v3→v4)执行。

- ✅ **grill-with-docs 深钻「去 AI 黑盒」立论锚点完成**(2026-08-10,6 点结晶):① 黑盒=三层次(过程不透明 / 依据不可追溯 / 结果不可独立验证);② 与第一支柱正交(独立维度);③ 风险=三坏后果(潜伏沉积 / 失控放大 / 信任劫持);④ 对策=统合已有可审计装置 + 形式化 V&V 缺口留 [OD-19](OPEN-DECISIONS.md);⑤ 度=弹性边界(WAI 定底线 / WAD 留空间);⑥ 过程模型术语冲突=区分命名(STAMP 用全称「安全控制过程模型」)。结晶落 [CONTEXT「AI 黑盒」节](CONTEXT.md) + [OD-19](OPEN-DECISIONS.md)。


#### 🟢 retro · designq-digital-levels Action Items(2026-08-17,首份 retro)

> 来源:[retro-designq-digital-levels_v1](../docs/retro/designq-digital-levels_v1.md)(9 题 0 逃生舱 + 2 条规格反馈即时回修)。

- ⏳ **AI-1 方法论/CONTEXT 同步 LN 词汇**:methodology_v5 §3.2 环节表 + §四 对照表仍写 vision/hld/lld 三阶段 → 补 LN 制对齐(轻量修订或并入 v6;CONTEXT「方法论文档三块」等节同查)→ 下次 canonical 修订时
- ⏳ **AI-2 存量 5 套 + 7 裸放件迁 LN**:doctor-harness 批量迁移(repo/ 已演练)→ 完成后 harness-check 0 违规
- ⏳ **AI-3 迁移引用扫描补相对路径模式**:HARNESS-RULES/MIGRATION-FLOW 补一句 → 下次迁移执行时核对(本仓教训:跨套 `../repo/HLD.md` 字面量漏网)
- ⏳ **AI-4 插层协议自然回访**:已入 ADR-0022 后果节 → 首个真实插层案例出现时
- ✅ **AI-5 LN 层内组织 + 表述充分性**:规格反馈已即时回修 STAGE-SKELETONS(两侧)——功能相近/篇幅小者合,大功能分节;完整句表述防简略语 → 后续层文件产出时核对

#### 🔷 philosophy_v5 design-Q(feature-philosophy-v5,2026-08-10 进行中)

> 来源:grill-Q discipline-mapping + grill-with-docs 去黑盒深钻 → design-Q v5。设计套 [harness/design/philosophy-v5/](design/philosophy-v5/)。完整档 vision→hld→lld。
> 核验时机:各阶段闸门 + v5 起草后 DoD。

- ✅ **vision 阶段完成**:W00 全采纳(15/15)+ W01 小波(2 题);[VISION](design/philosophy-v5/VISION.md) 落盘
- ✅ **hld 阶段完成**:W00 全采纳(16/16);[HLD](design/philosophy-v5/HLD.md) 落盘 + [ADR-0015](adr/0015-deblackbox-anchor.md)(去黑盒独立锚点)
- ✅ **lld 阶段完成**:W00 全采纳(12/12);[LLD](design/philosophy-v5/LLD.md) 落盘(起草 6 步 P1–P6 + §八 七小节 + DoD)
- ✅ **设计套压测完成**(grill-Q philosophy-v5-design W01):10 题全 C;10 项设计套修订执行(HLD 4 + LLD 6,write→review 闭环);归档 [grill-philosophy-v5-design-w01](questionnaires/archive/philosophy-v5/grill-philosophy-v5-design-w01.md)
- ✅ **起草 philosophy_v5 完成**(2026-08-11,long-running,commit 530d0f4):LLD P1–P5 落地(顶部声明 / §八 新增 / §2.2·§十一 注脚 / 元原则表 / canonical 切换);**P6 = OD-4 母本同步(仓库外)仍 ⏳**,见文件头「下一步主线」

#### 🔶 grill-Q philosophy-v5 成稿压测修订包(2026-08-13,**已全部执行**)

> 来源:[grill-philosophy-v5-w01](questionnaires/archive/philosophy-v5/grill-philosophy-v5-w01.md)(10 题:Q1 选 A 改名「第四学科视角」,Q2–Q10 全 C;0 逃生舱;补充声明「关键术语采用中英文」= 修订句中学科关键术语中英文并置)。2026-08-13 用户授权全部执行。
> 核验(2026-08-13 执行后):living 文档旧名 0 残留(留痕/历史记录除外)+ 脱敏门 0 命中 + harness-check 0(exit=0)+ 新增 ADR/OD 链接目标在位。

- ✅ **Q1 改名包「第五 → 第四学科视角」**(用户选 A,推翻推荐 C):philosophy_v5 顶部 + §8.2;ADR-0015 文首更名注记(原文保留);ADR-0014 v5 待定节注记;CLAUDE.md 5 处;README 2 处;CONTEXT 4 处;**设计套(harness/design/philosophy-v5/)与归档问卷 4 份 = 历史原貌不改**
- ✅ **Q2 §8.1 L3 双向精确化**:客观裁决源(oracle:编译 / 测试 / E2E)存在但常 AI 自写(嵌套黑盒,OD-13 实证);判断类产出只能人审;CONTEXT L3 定义同步
- ✅ **Q3 §8.4「黑盒被打开」→「黑盒被制衡,未被完全打开」**(L1 零对策 + 留痕 = AI 自陈);CONTEXT 对策方向同步
- ✅ **Q4 §8.5 末补最小代理指标**(retro 抽查决策依据可重建性,与 §一 同级)
- ✅ **Q5 §8.5 补 WAD 跨主体限定句**(AI 灵活调整含幻觉补全风险;WAD 仅限纯执行 / 可逆;批量留痕 = 有界潜伏窗口,retro 收口)
- ✅ **Q6 §8.3 信任劫持条补循环承认 + 缓解组合**(80/20 压成本 + WAI 底线 + retro 复核;底线 creep 靠 retro 识别)
- ✅ **Q7 §8.4 装置清单补 retro 复盘 + long-running 留痕**(CONTEXT 对策方向同步)
- ✅ **Q8 §八 引言补 ADR-0014/0015 链接行**(立锚决策与被否决项可追溯)
- ✅ **Q9 WAI/WAD 全称**:CONTEXT 注记 + §8.5 首现带全称(Work-As-Imagined / Work-As-Done)+「弥合 WAD 缝隙」→「弥合 WAI–WAD 缝隙」
- ✅ **Q10 §8.3「致灾」语境映射**(= 单向门事故:误删 / 误发布 / 付费 / 外泄)+「dysfunctional 交互致灾」→「系统层交互失控致灾」
- ✅ **TODO 卫生**:「起草 philosophy_v5」改 ✅(P1–P5 落地,P6 = OD-4 母本同步仍 ⏳ 见文件头);「三文件」块内重复条目销项改 ✅
- 观察项(仅记录):① 设计压测 Q4 示例「元原则表点名 Reason 潜伏条件」实际未执行(现为合并行、已指向 §八,可辩护);② methodology §5.2 标题「一问一达」疑为「答」typo(属方法论工件,改会破锚点,转方法论修订时一并评估)——**2026-08-13 W02 Q10 裁决修理,见下块**

#### ✅ grill-Q philosophy-v5 成稿压测 W02 修订包(2026-08-13,已执行)

> 来源:[grill-philosophy-v5-w02](questionnaires/archive/philosophy-v5/grill-philosophy-v5-w02.md)(10 题全选 ★推荐项 + 提问波 2 题,0 逃生舱,补充声明空)。焦点:修订后复压 + 跨文件一致性 + 治理空白。2026-08-13 用户授权「立即执行全部」。
> 核验(2026-08-13 执行后):修订点 9 项 grep 全中 / 旧表述清零(「一问一达」「2–3 倍」「可以忽略不计」「考量三方」「只用 grill-Q + VISION」living 0 残留)/ 锚点新 slug 4 处一致 / 脱敏 0 / harness-check exit=0。

- ✅ **Q1 §1.2 口径对齐 +「2–3 倍」软化**(D7+D1):「可以忽略不计」→「通常较小」(同核心论断);「2–3 倍」→「数倍(经验量级)」
- ✅ **Q2 §6.2 DevOps 行补单向门指向**(D2+D4):「(部署执行属单向门类,防线见 §6.1 白名单脚注)」
- ✅ **Q3 CONTEXT Grill 家族节补 action-Q**(D7+D8,处理时即刻落盘):批量问卷族第四成员 + confirm-list 注记;哲学 §7.1 不动
- ✅ **Q4 §8.1 三 bullet 补 L1/L2/L3 标签**(D8);CONTEXT「①②③ = L1/L2/L3」注记(处理时即刻落盘)
- ✅ **Q5 §8.5 代理指标补静默期变体**(D4+D6):「若本周期无 AI 决策故障,随机抽一例近期 AI 决策做重建抽查」
- ✅ **Q6 元原则表引擎漂移行「三方」→「四方(design-Q/grill-Q/retro-Q/action-Q)」**(D7)
- ✅ **Q7 元原则原型流程言明**(D5+D1):「原型项目可精简为:手写 VISION + grill-Q 压测(跳过 design-Q 三阶段)」
- ✅ **Q8 CONTEXT 补「canonical 审查」定义**(D8+D6,处理时即刻落盘);哲学顶部措辞不动
- ✅ **Q9 发布后修订留痕纪律**(D2+D3+D5):顶部新增「修订记录」行(一行一级;W01 9 处首例补记 + 本批 10 处)
- ✅ **Q10 methodology §5.2 标题 typo + 锚点同步**(D7+D8):「一问一达」→「一问一答」;锚点同步实改 3 处(哲学 2 + practical 1,比问卷估计多 1 处);living 清零(TODO/问卷留痕除外)
- ✅ **小波 Q1 嵌套黑盒对策挂接**(提问波「两侧各补一句」):§8.4 缺口注记补「人审测试本身 + 人试玩验收(OD-13 升级仲裁)」+ §6.1 E2E 行注「(测试若 AI 自写 = 嵌套黑盒,人审/试玩兜底,见 §8.1 L3)」
- ✅ **小波 Q2 元原则「双人团队」不修**(提问波,选不修):条件句与 §零「1–5 人可参考」兼容,数字非承重墙;避免引入跨文件 § 引用

#### ✅ grill-Q philosophy-v5 成稿压测 W03(2026-08-13,已执行;问卷待归档)

> 来源:[grill-philosophy-v5-w03](questionnaires/archive/philosophy-v5/grill-philosophy-v5-w03.md),10 题全答,0 逃生舱,0 自定义。焦点:W02 执行后的跨文件冲突、概念边界与当前工作树发布状态。用户于 2026-08-13 授权执行全部修订。
> 核验(2026-08-13 执行后):Q1–Q10 修订项已落 living 文档;脱敏 0 命中;harness-check exit=0;旧活措辞清零。问卷处理摘要已归档。

- ✅ **Q1 OD-4 canonical 口径收口**:当时占位方案改为 methodology_v4 + philosophy_v5;历史拆分叙述降为历史裁决;重访触发更新为任一 canonical 成员升版、母本变化或同步策略变化。当前 canonical 哲学文件后来由 v6 接替,现已由 v7 接替;见本文件对应版本条目。
- ✅ **Q2 五环节衔接统一**(用户选 B,非推荐 C):统一为 `design-Q → grill-Q → dogfood → long-running → retro-Q`,同时保留 retro 可任意插入的横切说明,同步 methodology / CONTEXT / README。
- ✅ **Q3 WAD 留痕边界**:哲学 §8.5 改为执行路径可灵活,但已发生的自主决策不得延迟留痕;批量或事后记录仅限非自主决策或预先声明的抽样。
- ✅ **Q4 审计装置状态诚实化**:哲学 §8.4 将「项目已有」改为「项目已定义/可用」,并区分启用与 dogfood 验证状态。
- ✅ **Q5 量化修辞证据边界**:哲学 §1.2 保留「数倍」与「一小时 / 三天」作为作者经验性示例,明确非项目测量结论,并连接返工率 / 返工工时占比代理指标。
- ✅ **Q6 CONTEXT 与哲学术语统一**:新增「判断性决策 / 纯执行类决策」定义,哲学核心句改为「AI 不能自主做判断性决策」。
- ✅ **Q7 Safety-II 跨主体边界**:哲学 §8.5 将 WAD 限定为按批准规格调整执行细节,明确不把人的情境适应能力归因给 AI;Safety-II 只作边界启发,不作因果证明。
- ✅ **Q8 修订状态语义拆分**:哲学头部只记录已提交 / 已发布版本;工作树执行记录留在 TODO / 问卷处理摘要。
- ✅ **Q9 L3 最小验证分流**:哲学补分层原则,实操文件补最低验证表:AI 自写 oracle、用户可玩产物、单向门操作要求人审 / 试玩 / 确认,纯执行可逆项允许抽样复核。
- ✅ **Q10 按用户裁决保留具体名**:哲学 §8.4 保留 `Code Review 人审(pr-review「AI 永不 approve」)`,并注明本仓库当前没有同名 active skill,具体工具由实操层接入。
- ✅ **Q7 深水区候选暂不触发**:本轮已将 Safety-II 适用范围收窄为边界启发;若后续仍需论证其对 AI 执行者的理论适用性,再转 `grill-with-docs` 单点深钻。

#### 🔶 三文件层级化治理(宪法→基本法→地方法)— v5 后单独立项

> 来源:philosophy-v5 vision W01 小波补充声明(2026-08-10)。三文件规模不对称:方法论 704 行(基本法)远超哲学 186(宪法)+ 实操 192(地方法);实操停 v1。用户裁决:先内容审计 + 单独立项(不进 v5)。
> 核验时机:v5 完成后立项。

- ✅ **方法论内容审计完成(2026-08-14,Q4-B 执行)**:subagent 审计 + 主 agent 抽查核实,报告落 [methodology-audit_v1](design/methodology-audit_v1.md)。结论:778 行中 A 维(越界上浮)≈35 行 / B 维(越界下沉,§六与全局 CLAUDE.md **逐字级重复**为大头)≈55 行 / C 维(三文件重复,80/20 六处、偏差治理五处)≈28 行 / D 维(内部冗余,两张传统对照表 60–70% 重复)≈43 行;严格执行 ≈620 行。**OD-20 证据结论**:语义冲突极少(1 处已修),主体是「重复但措辞一致」+ **同步漂移已实证**(v5/v7 重编号后 15+ 处链接文字未同步,已修复)——痛点定性 = 「单点事实多处双写导致同步漂移」;是否分层重组属 design-Q 裁决,与 feature-designq-digital-levels 层间裁决同源互输入。若维持最小切片:B3/C5/C7 三类高危双写点优先收敛。
- ✅ **审计实锤修复(2026-08-14,确凿修正类)**:① 实操「8 个 skill」→ 9 个 + §8.3 表补 doctor-harness 行;② v5/v7 重编号后链接**显示文字**未同步 15+ 处(哲学 5 处 / 实操 6 处 / v5 自身 4 处,升版脚本只换锚点不换文字的盲区);③ §5.4「小型团队」→「个人开发者」;④ 附录 D 章节名 v3→v5;⑤ 附录 C 补 v4→v5 段。复扫验证残留清零。
- ⏳ **三文件层级规则**:明确每层职责边界(宪法=原则 / 为什么;基本法=框架 / 怎么做;地方法=操作 / 怎么用),禁止越界——**输入已就绪**(audit_v1 A/B 维清单),待 OD-20 裁决后立项
- ⏳ **实操 v1 按需轻量修订**:非 canonical、非版本对齐(OD-21 裁决;2026-08-14 W01 Q6 措辞修正;本轮已顺手修 8→9 + 编号残留)
- ⏳ **立项方式**:audit_v1 证据在手,design-Q(治理设计)路径已明确(W01 Q4-B 裁决链)
- ✅ **philosophy_v5 立论重构**(2026-08-11 完成,commit 530d0f4;与上行「起草 philosophy_v5」同义,历史重复条目销项):① 安全科学作为**第四学科视角**(时称「第五」,2026-08-13 更名)进哲学顶部挂接;② 「去 AI 黑盒」立论;③ v4→v5 升版(OD-4 母本同步仍 ⏳,见文件头「下一步主线」)
- ✅ **「第五支柱」已澄清(2026-08-10)**:= **第五学科视角**(安全科学进哲学顶部学科挂接,非第三支柱,不改双支柱结构)

#### 🔶 grill-Q philosophy-v5 对标同级仓库 W04(2026-08-13,处理完成;Q1/Q10 分层深度待决)

> 来源:[grill-philosophy-v5-w04](questionnaires/archive/philosophy-v5/grill-philosophy-v5-w04.md)。10 题全答,0 异常,0 逃生舱;Q1 自定义追问「权威分层是什么学科的知识」已在处理报告解释。Q1 选择完整 Level 1/2/3 与 Q10 选择最小治理切片互相冲突,已进 [OD-20](OPEN-DECISIONS.md),未静默裁决。
> 已即时落盘:[ADR-0016](adr/0016-method-claim-assurance-contract.md) 核心主张验证/变更合同;[CONTEXT](CONTEXT.md) harness 术语边界与证据状态/范围。

- ⏳ **方法不变量**:抽取 6–10 条核心不变量,每条补稳定 ID、违反症状、最小证据、例外边界、唯一权威;核验时机 = 首批验证卡完成时。
- ⏳ **最小验证卡**:为核心主张记录适用范围、反例、代理指标、独立证据、阈值/重访条件;核验时机 = 首轮方法论 dogfood / retro。
- ⏳ **方法级失败处理骨架**:把「影响范围 → 暂停不可逆动作 → 保留事实/副作用 → 恢复/回滚 → 复盘更新」转成哲学修订建议,由用户另行授权后执行;核验时机 = 下一次 canonical 修订。
- ⏳ **核心主张变更清单**:canonical 或不可逆治理变化前记录唯一权威、受影响引用/skill、不变量影响、验证和当前/提交/发布状态;核验时机 = 下一次 canonical 修订。
- ⏳ **AI 替代角色措辞收窄**:把「替代角色」明确为替代可结构化执行任务与等待链,补能力前提和失败升级路径;核验时机 = 下一次哲学 canonical 修订。
- ⏳ **三文件层级审计**:完成既有方法论/哲学/实操文件的越界与重复审计,据此再处理 OD-20 的完整分层 vs 最小切片问题;核验时机 = 审计报告完成。

#### ✅ feature-philosophy-governance · 将 Harness 治理经验纳入哲学(2026-08-13)

> 来源:[feature-philosophy-governance-lld-w00](questionnaires/archive/philosophy-v5/feature-philosophy-governance-lld-w00.md),用户 opt-in 采纳 6/6 默认,并补充要求检查文章结构。落盘前已核对哲学 §八 的递进:定义 → 风险 → 装置 → 弹性边界 → 方法治理合同 → 元原则。

- ✅ **哲学 §8.6 方法治理合同**:纳入最小治理切片、唯一权威、主张 → 不变量 → 验证卡、失败状态与恢复边界、规范/实现/证据分离四点。
- ✅ **范围边界**:明确不复制同级对标仓库的完整 Level 1/2/3 运行时架构,具体状态、接口、测试矩阵和执行记录留在 skill / 实操 / `harness/`。
- ⏳ **后续验证**:首批方法不变量与验证卡仍待建立;核验时机 = 首轮方法论 dogfood / retro。完整文档层级是否展开仍由 OD-20 管理。

#### ✅ philosophy_v6 · 哲学治理进化升级(2026-08-13)

> 来源:基于 v5 的结构评审与用户授权。v5 保留为历史版本,[philosophy_v6](../docs/methodology/archive/philosophy_v6.md) 曾成为 current canonical,后由 v7 接替;本次不复制同级对标仓库的完整 Level 1/2/3,继续遵守 ADR-0016 与 OD-20 的最小治理切片边界。

- ✅ **行文主线**:顶部补「信息断层 → 返工 → 分工 → 判断资源配置 → 黑盒治理 → 方法论治理」阅读路线;§一→§六、§六→§七、§七→§八、§8.5→§8.6 补过渡句。
- ✅ **治理对象澄清**:§8.6 更名为「方法论自身的治理闭环:从主张到证据」,明确前文治理 AI 执行不透明,本节治理方法论漂移、误读与伪验证。
- ✅ **状态一致性**:新增统一模板「主张 → 适用范围 → 当前状态 → 最小证据 → 失效信号 → 重访条件」,并同步 [CONTEXT](CONTEXT.md)。
- ✅ **学科治理映射**:新增系统/需求工程、认识论/测量科学、配置管理/QMS、认知科学/HCI、知识管理/组织学习、信息安全/威胁建模、形式化方法、控制论/决策理论的「学科 → 治理机制 → 最小产物 → 进入条件」路线图;明确不是八个强制流程。
- ✅ **版本与入口**:AGENTS、CLAUDE、README、methodology_v4、practical_v1、CONTEXT、OPEN-DECISIONS 已切换 v6;v5 移入 `docs/methodology/archive/`。
- ⏳ **后续验证**:首批 6–10 条方法不变量和验证卡仍待建立;先执行系统/需求工程、认识论/测量科学、配置管理/QMS 三行最小切片;核验时机 = 首轮方法论 dogfood / retro。信息安全、形式化方法、控制论等按风险与数据触发。

#### 🔶 grill-Q philosophy-v6 W01(2026-08-14,已答;W02 澄清中)

> 来源:[grill-philosophy-v6-w01](questionnaires/archive/philosophy-v6/grill-philosophy-v6-w01.md)。本轮 10 题已作答,无逃生舱,但 Q9 单选多勾;同时发现问卷自身多题存在「选项正文」与「★推荐理由」语义错位,受影响题不作猜测,统一转 W02 重出。原始问卷已处理并归档,答复与处理摘要保留原貌。

- **Q1 明确方向**:用户选择 v7 起将哲学正文改为连续独立编号,同时保留旧章节映射与兼容锚点;兼容策略细节受 Q8 题面歧义影响,转 W02 澄清。
- **Q2–Q8、Q10**:虽有勾选,但推荐项的理由与对应选项正文不一致,无法确认用户采纳的是选项正文还是理由指向的另一选项;不静默解释,逐题转 W02 正确题面重出。
- **Q9**:A、B 同时勾选,属于单选冲突,转 W02 澄清「路线图保留」与「前三行增加进入/退出模板」二者是否合并。
- **补充声明**:用户提出「收窄到哲学与方法论,让两者各自演进又相互挑战」。已新增 [OD-21](OPEN-DECISIONS.md),暂不删除、合并或重命名实操文件;W02 新增该结构治理契约题。
- **问卷质量行动**:W02 重出题目时修正推荐项与理由错位;后续出题自检需同时检查「推荐标记所在选项」与「推荐理由描述的方案」一致。

#### ✅ grill-Q philosophy-v6 W02(2026-08-14,处理完成;正文修订已授权并执行)

> 来源:[grill-philosophy-v6-w02](questionnaires/archive/philosophy-v6/grill-philosophy-v6-w02.md)。10 题全答,0 逃生舱,0 自定义,0 单选冲突。W01 的题面歧义已逐题澄清,本轮覆盖 D1–D8 与动态双文件治理议题;不再生成 W03。

- ✅ **Q1**:哲学 v7 顶部补「论证骨架与跨文件入口」,不复制方法论正文。
- ✅ **Q2**:增加判断性决策 / 纯执行类决策的最小判别表与反例;基础术语已存在于 CONTEXT,本轮已补判别契约。
- ✅ **Q3**:采用最小方法级状态协议;已补入 [ADR-0016](adr/0016-method-claim-assurance-contract.md) 的实施边界,不建完整状态机或恢复 API。
- ✅ **Q4**:首批不变量与验证卡在建立前标为「目标治理能力 / 未验证」;不以 ADR 接受替代能力验证。
- ✅ **Q5**:保留无阈值代理指标作为反思提示,暂不新增测量契约,不把哲学变成度量规范。
- ✅ **Q6**:在哲学 §4.6 首次比较同级仓库的位置增加 harness 术语边界。
- ✅ **Q7**:v7 连续编号保留历史映射、兼容别名 / 重定向说明,历史问卷与 ADR 不重写;已记录 [ADR-0017](adr/0017-philosophy-section-compatibility.md)。
- ✅ **Q8**:前三类学科治理映射增加最小进入 / 退出模板;具体行动仍待首批治理切片执行。
- ✅ **Q9**:哲学 v7 增加 current 状态注,允许带已知缺口,并区分目标治理、未验证、反思提示与开放问题。
- ✅ **Q10**:采用哲学 + 方法论 canonical 对等双文件,各自演进且每次 canonical 修订要求另一方交叉审查或 grill-Q 一致性检查;实操保留为非 canonical,已记录 [ADR-0018](adr/0018-canonical-dual-challenge-governance.md) 与 [OD-21](OPEN-DECISIONS.md)。
- ✅ **用户授权后修订包**:用户选择“1”后已全部执行:哲学 v7 连续编号与跨文件导航;CONTEXT 最小判别表与例子;§4.6 harness 边界;v7 current 已知缺口状态说明;前三行学科治理进入 / 退出模板;代理指标反思边界;入口文档与历史文件归档。

#### ✅ philosophy_v7 · 哲学连续章节与双文件交叉治理(2026-08-14)

> 来源:grill-Q philosophy-v6 W01/W02;用户选择“1”授权执行全部修订。v6 已移入 `docs/methodology/archive/`,W01/W02 已移入 `harness/questionnaires/archive/philosophy-v6/`。

- ✅ **连续章节与独立入口**:正文统一为 §一至§五;顶部保留旧 v3 → v7 映射、跨文件阅读路线与 [ADR-0017](adr/0017-philosophy-section-compatibility.md) 兼容策略。
- ✅ **治理边界与状态诚实化**:§4.6 增加方法论 harness / 运行时 harness 边界;方法不变量与验证卡标为目标治理/未验证;current 明确不等于全部已验证。
- ✅ **最小切片边界**:前三行学科治理映射获得进入/退出模板;代理指标只作反思提示,不新增测量契约或自动验收门;完整 Level 1/2/3 继续由 [OD-20](OPEN-DECISIONS.md) 管理。
- ✅ **双文件治理**:哲学与 methodology_v4 作为 canonical 对等双文件,各自演进并相互交叉审查;实操保留为非 canonical,见 [ADR-0018](adr/0018-canonical-dual-challenge-governance.md) / [OD-21](OPEN-DECISIONS.md)。
- ⏳ **后续验证**:首批方法不变量、验证卡与前三行模板的 dogfood 证据仍待建立;执行窗口 = 首轮方法论 dogfood / retro。

#### ✅ grill-Q philosophy-v7 W01(2026-08-14,处理完成;W02 动态压测)

> 来源:[grill-philosophy-v7-w01](questionnaires/archive/philosophy-v7/grill-philosophy-v7-w01.md)。10 题全选 C,0 逃生舱,0 自定义,0 单选冲突。W01 结论:保留哲学立论,但把证据、状态、不可裁剪边界和双文件交叉挑战转成最小可核验治理动作;正文修订已由 W02 收尾授权并执行。

- ✅ **Q5 术语收口**:CONTEXT 将「AI 黑盒三层次合一」改为「三个相互独立、可叠加的不透明维度」,明确任一维度的证据不能替代另外两个维度。
- ✅ **Q9 治理决策**:新增 [ADR-0019](adr/0019-methodology-nonnegotiable-guardrails.md),确定四项不可裁剪核心:人承担判断与最终确认、单向门先停并留痕、L3 独立验证、冲突不得静默覆盖。
- ✅ **Q10 双文件边界**:[ADR-0018](adr/0018-canonical-dual-challenge-governance.md)补充「方法论自包含 = 可独立执行流程与操作规范」判据,纳入后续交叉审查。
- ✅ **Q1**:已在哲学 §1.3 建立 `MC-01` 信息断层 → 返工最小验证卡,包含适用范围、返工定义、基线 / 窗口、反例和重访条件;卡片与证据模板见 [方法论治理最小切片](design/methodology-governance/LLD.md),仍待下游 dogfood。
- ✅ **Q2**:哲学 §2.2 已将「AI 替代角色」收窄为结构化执行 / 等待链,明确不替代目标、风险、验收、接口、责任和签字权。
- ✅ **Q3**:哲学 §3.1 与方法论 §4.3.1 已增加最小路由表,按依赖链、即时反馈、可逆性 / 风险、现实绑定和能否离线分流;80/20 已明确不是时间配额。
- ✅ **Q6**:哲学 §4.4 已盘点审计装置四类状态,为每类给出本仓库最小证据入口和下游接入缺口。
- ✅ **Q7**:已建立 `MC-02` 判断权、`MC-03` L3 assurance、`MC-04` canonical 交叉挑战三张首批验证卡,并接入覆盖矩阵;首轮 dogfood / retro 仍待执行。
- ✅ **Q8**:ADR-0018 与治理最小切片已定义双文件交叉挑战最小记录,包含变更类型、受影响主张 / 引用 / skill、唯一权威、证据状态、缺口和回退 / 重访条件。
- ✅ **补充声明动态问题**:已由 W02 处理;结论与后续行动见下节。

#### ✅ grill-Q philosophy-v7 W02(2026-08-14,处理完成;正文修订已执行;无 W03)

> 来源:[grill-philosophy-v7-w02](questionnaires/archive/philosophy-v7/grill-philosophy-v7-w02.md)。10 题全答,0 自定义;Q3 选择逃生舱,按降风险协议暂采推荐方案;无新增补充声明。本轮覆盖 W01 提出的 skill 生态、设计-实现偏差、delegate 控制、证据前置、测试强度和边缘失败模式。

- ✅ **Q1/Q2/Q10**:保留九个 skill,先建立每个 skill 的最小生态位卡、四项不可裁剪核心及高风险路径的最小覆盖矩阵、跨 skill 最小契约;暂不新增第十个总控 skill。已记录 [ADR-0020](adr/0020-cross-skill-minimum-governance-contract.md)。
- ✅ **Q3**:保留现有命名,先用唯一权威路由表补偿歧义;已按逃生舱协议写入临时开放决策 [OD-22](OPEN-DECISIONS.md),重复误触发证据出现后再重命名。
- ✅ **Q4**:局部实现优化允许在实现记录 / retro 留痕;改变目标、约束、风险、接口或验收的偏差必须暂停不可逆动作、更新 canonical 设计并重新交叉挑战。已记录 [ADR-0021](adr/0021-design-implementation-deviation-governance.md)。
- ✅ **Q5/Q6**:delegate 保持 opt-in / 默认关闭,先做 1–2 类低风险可逆 pilot,定义使用、收回、纠正、日志完整度信号并进行故障注入 / 撤销演练;已记录 [OD-23](OPEN-DECISIONS.md)。
- ✅ **Q7**:已把“工具 / 代码行为 / 外部依赖 / 不可逆动作”的风险触发证据前置纳入方法论 §4.3.2 与 CONTEXT;未核实事实标记未验证,高风险动作暂停。
- ✅ **Q8**:已将风险分层最低 assurance 写入哲学 §4.1 / §4.4 与方法论 §9.3.1,并同步 [OD-19](OPEN-DECISIONS.md):测试证据标范围,AI oracle 人审,可玩产物 / 单向门人试玩或确认,高风险或反例信号再升级。
- ✅ **Q9**:已在方法论 §4.3.2 与哲学 §4.6.3 建立设计、压测、dogfood / 测试、retro 间的最低失败模式交接;未覆盖边界必须显式标注并回灌为规则或验证卡。
- ✅ **收尾**:W01/W02 已覆盖 D1–D8、原始关键声明与动态盲点;用户选择”1”后已执行本轮 canonical 正文修订与治理最小切片,不再生成 W03。剩余工作仅是首轮真实案例 dogfood / retro 验证,不能以文档存在替代验证。

#### ✅ design-Q 数字层级改造(grill-Q W01 Q3-A 立项;**2026-08-17 全链闭环,F027–F034 全绿**)

> 来源:[grill-methodology-improvement-w01](questionnaires/archive/_misc/grill-methodology-improvement-w01.md) Q3-A + 自定义 + 补充声明(2026-08-14)。参照系 = 同级对标仓库(Level 1/2/3 三阅读视角)。
> **✅ 设计套完成(2026-08-14/16,commit 34139c0)**:[VISION](design/designq-digital-levels/VISION.md)(机制要点 21 + 设计原则 4 + 验收可核验化)+ [HLD](design/designq-digital-levels/HLD.md)(协议集五件/停点双模式/被否决 8)+ [LLD](design/designq-digital-levels/LLD.md)(八阶段 doctor 优先序);grill 压测 10 题闭环(引擎全面修订 Q1-C/双向同步 Q2-C/⑤双签/验收可核验化;Q3 逃生舱 provisional);归档问卷 4 份。范围扩容 = design-Q + doctor-harness + long-running(默认单 agent,多 agent 拓展用 Claude Code SendMessage 通信)。
> **✅ 实现完成(2026-08-17,单线程串行)**:P0 同步→P1 backup→P2 doctor(外部项目实测验收)→P3 design-Q→P4 引擎四副本→P5 long-running 双模式→P6(案例 1 ✅ + repo/ 套迁移演练 ✅;案例 2 用户裁决跳过——插层低频难触发,留自然回访)→P7 回灌 + [ADR-0022](adr/0022-design-questionnaire-digital-levels.md) + OD-24 收口。commits: 80a18c3…a9086be(14 个);retro-Q 待跑。:P0 双向同步 → P1 backup → **P2 doctor 先行(用户优先测试)** → P3 design-Q 主改造 → P4 引擎四副本 → P5 long-running → P6 DOGFOOD 双案例 → P7 回灌 + retro;预估 3–4 工作会话;过程信号即时留痕(压测补充声明)。
> 核验时机:改造版 DOGFOOD 实测通过(OD-24 回灌)后销项;ADR-0022(编号待实施时取)随 P2/P3 落盘。

#### 🟠 dogfood 最优先 + 定义消歧(grill-Q methodology-improvement W01 Q7-A,2026-08-14)

> 来源:同上 Q7 选 A(冻结新机制新增,F006 dogfood 设最优先)+ 补充声明执行场裁决(全局实验 skill + DOGFOOD 实测 + 本项目 backup = [OD-24](OPEN-DECISIONS.md))。
> **冻结边界(Q7-A)**:除确凿修正(Q5/Q6)与已裁决立项(design-Q 改造 / Q9 裁定 / Q10 落盘)外,新增治理机制一律降级「待 dogfood 后评估」。

- ⏳ **dogfood 定义消歧(动态盲点)**:现存两个定义——① F006 原定义 = 实操文件一次真实轻量修订任务(用户验收,repo 设计压测 Q11);② [methodology-governance LLD L5](design/methodology-governance/LLD.md) = 一个真实低风险可回退案例走完五环节 + MC-01～04 逐卡填证据。两者范围不同;**执行前裁决:一次 dogfood 同时覆盖(实操修订作为五环节案例载体)还是分两次跑**
- ⏳ **F006 dogfood 执行**:DOGFOOD 项目实测;涉 design-Q 改造则以改造后全局实验版承载;逐卡填 MC-01～04 证据入口;retro 按 L5 DoD 三种结论(证据支持 / 保持未验证 / 发现失效进恢复路径)收口。**升级(2026-08-18,grill-Q first-principles W01 Q1 裁决)**:下次 canonical 升版(方法论 v6 / 哲学 v8)的硬 DoD 增加「MC-01 有第一份真实证据(dogfood 案例可小)」——修订-验证优先级倒置的矫正,消除「验证永远明天」
> 核验时机:dogfood 完成后逐卡核验证据入口;「冻结边界」自即日起生效,retro 复核冻结是否被执行。

#### 🔴 第一性原理压测修订包(grill-Q first-principles W01,2026-08-18)

> 来源:[grill-first-principles-w01](questionnaires/grill-first-principles-w01.md)。压测对象 = 哲学 v7 + 方法论 v5(双 canonical),透镜 = 第一性原理,D1–D8 全覆盖。10 题:Q1–Q9 全采纳 ★推荐 D,**Q10 用户裁决 A(全量元词汇审计)推翻推荐 D**;0 逃生舱;1 自定义(LN 制实测反馈);1 格式反馈(补充声明)。可沉淀项已即时落盘:OD-18 降频(Q4)/ OD-20 补反向引用扫描(Q7)/ 本文件 B 方案扩围(Q10)。下述为**工件修订建议,待用户授权执行**。
> 核验时机:各项执行后逐项核对;Q1 验证门在下一次 canonical 升版时强制核验。

- ✅ **Q2 MC 卡补「模型行为假设」字段**:MC-01~04 各补「主张成立依赖哪些模型行为前提」(与既有「失效信号」配对 = 公理租约条款;如「AI 不会说我不知道」依赖当前代际无默认不确定性表达)
- ✅ **Q3 ADR-0019 补澄清注记**:第一条拆两层——「责任恒定于人(伦理,不可裁剪)+ 执行判断质量门槛可随工具调整(经验,delegate pilot 数据决定)」;不改决策本身,消除与 delegate `mode: full` 演进的表面冲突
- ✅ **Q4 CONTEXT 学科地图头部标注**:明示「阐述性装饰,立论逻辑不依赖本表」(OD-18 降频已即时落盘 ✓)
- ✅ **Q5 README(或方法论 §零)补「最小采用切片」**:新用户从 0 跑通第一个闭环需读的文件清单(≤3 文件起步);本仓库治理成本 ≠ 采用者成本,采用成本显式化
- ✅ **Q6 方法论 §3.2/§3.4 LN 制同步**:环节 1 表格(「L0-vision 恒在,L1+/L2 按需增层,旧 VISION/HLD/LLD 为别名」)+ §3.4 映射表 + 环节 5 补 long-running 双模式一句——销 retro AI-1
- ✅ **Q7 修三处引用漂移**:① CONTEXT「5 环节闭环」节「methodology_v5 §四」→「§三」;② CLAUDE.md 协作 mermaid 图补 dogfood 节点;③ CONTEXT Grill 家族节「哲学 §7.1」注记补「(v7 起为 §3.1)」(OD-20 反向扫描已即时落盘 ✓)
- ✅ **Q8 方法论 §3.1/§3.3 补环节-正交消歧句**:「环节 = 主路径默认时序位;正交 = 可任意环节插入;dogfood/retro/grill-Q/delegate 兼具两者,双重身份是设计特性而非矛盾」
- ✅ **Q9 CONTEXT 证据状态节补「N=1 单主体」限定**:节首加一行(全部证据产自单一作者 + AI,独立人审当前不可满足,以外部 issue/PR/采用反馈为代理证据源)+ 哲学「独立人审」字样处加同义指向
- ✅ **✍️Q6-custom LN 制实测反馈回灌**(新需求,证据 = 2d rts 项目):当前 LN 默认三层且同一层常同时负责多个任务 → 信息被省略、可能丢失;应改为「**默认每层负责一个功能,L0 恒 vision,仅当某部分内容明显较少时才合并**」→ ADR-0022 / design-Q STAGE-SKELETONS 修订候选;执行方式(轻量修订 vs action-Q 确认清单)执行前定
- ✅ **格式反馈(补充声明)引擎修订候选**:QUESTIONNAIRE-FORMAT 模板示例(★推荐在 A 位 + 🤔 后跟 ✍️)与规则 13 选项排序(🤔 倒数第二 → ★推荐最后)不一致——「✍️ 自定义行遗漏」的结构性根源,本轮 10 题全漏即实证;修法 = 模板示例更新为规则 13 顺序并显式把 ✍️ 定为题目最后一位;涉四副本引擎(design-Q/grill-Q/retro-Q/action-Q)同步考量(OD-8/OD-11)

##### W02 补充波(2026-08-18 同日收口,T1–T5 全采纳 ★推荐)

> 来源:[grill-first-principles-w02](questionnaires/archive/methodology/grill-first-principles-w02.md)(5 题全 D,0 逃生舱)。用户授权「全部执行并收口」。
> ✅ **已执行**:T1 方法论 §1.1 补 120k/400k 来源分级标注(作者经验值,无系统测量);T2 方法论 §八 + 哲学元原则表加清单证据分级注(实证/预防/经验三类);T3 方法论 §零补「小改动/配置调整」行 + 未列举类型默认兜底句;T4 CONTEXT 证据状态节补验收侧负荷已知缺口注(重访触发与 OD-19② 共用);T5 CONTEXT 立 canonical 升版判据(结构性变化才升版)+ W01/W02 追溯标注。验证:脱敏 0 / harness-check 0。第一性原理压测两波闭环,覆盖矩阵见 W02 归档尾部。

#### 🟣 grill 系列 skill 压测修订包(grill-with-docs grill-skills,2026-08-19)

> 来源:grill-with-docs 单点深钻会话(对话内压测,无问卷文件)。压测对象 = grill / grill-with-docs / grill-questionnaire 三 skill + 家族层机制,透镜 = 第一性原理 × 项目哲学(嵌套黑盒自指 / 不可替代性验证 / 信任劫持 / 完备性 / 生态位)。5 深水区全裁决(全采 ★推荐,0 逃生舱):**A** AI 同源出题限定(CONTEXT 证据状态节)/ **B** MC-05 验证卡(governance LLD)/ **C** 分层授权门槛(grill-Q SKILL.md 双侧)/ **D** 维度集完整性重访触发(GRILL-SKELETON 双侧)/ **E** grill 生态位重估(OD-12 关闭:保留)。除下述 1 项外均已即时落盘;验证:skills-sync 0 违规 / 脱敏 0 命中 / harness-check 0。

- 🔶 **MC-05 计数钩子接进 grill-Q 处理报告格式**:MC-05 最小证据要求处理报告区分「(b) 类发现」vs「一致性发现」并分别计数——该要求当前只在 governance LLD,grill-Q 的 PROCESSING-RULES(处理报告格式)未承载;涉四副本引擎(design-Q/grill-Q/retro-Q/action-Q)同步考量(OD-8/OD-11),随下次引擎修订窗口一并做,不单独动引擎。核验时机:下次 grill-Q 压测的处理报告应出现两类计数。
