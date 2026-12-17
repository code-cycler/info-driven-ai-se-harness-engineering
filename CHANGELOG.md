# 更新日志(CHANGELOG)

> 仓库级对外变更的唯一记录(自 README「发布说明」节迁入,2026-08-20)。

> **记录规则**:本节是仓库级对外变更的唯一记录——凡**采用者可感知**的变更(skill 行为 / 产物结构 / 方法论内容)必记,纯仓库内部治理(问卷归档、链接修复等)不记。倒序排列。skill 无独立版本号,这里是感知 `skills/` 变更的唯一窗口。

## 跨工具棕地源码反提、合并刷新微钩与 `verification` 客观验证门控（2026-12-18, cross-host 批次 4 ①+②）

- **`design-questionnaire` / `host-bootstrap` 接入棕地源码反提与联动微钩**:在 `design-questionnaire` 第 1 步与 `WORKFLOW-DETAILS.md §7` 新增非治理棕地源码反提流程(与第 2 步入口校准合停确认,标准/严格档直出最小词汇表与入口运行命令至 `CONTEXT.md` 并委托 `proj-overview` 刷新 `PROJECT-OVERVIEW.md`/`.html`,轻量档仅入对话与 `L0`,严禁新建 `current/` 且不替代 `doctor-harness` 存量结构改造);在 `host-bootstrap` 步 7 `使用指引`、`project-state` 树 `merge` 与 `retro-questionnaire` `RETRO-SKELETONS.md §5` 补齐对应桥接与新鲜度核查微钩,同步更新 `en/` 镜像与四宿主目录。
- **`long-running-agent` 客观验证门控与 `HB_SKIP_TESTS=1` 防旁路升级**:在 `long-running-agent/SKILL.md`(保持 `≤9.2 KiB`)与 `MULTI-WORKTREE.md` 中将任务记录对齐 `name`/`created_at`/`verification` 四键(`command`/`exit_code`/`verified_at`/`evidence`),强制可执行验证条目置 `passes: true` 前必须真实跑出 `exit_code == 0` 且提交前审校 `git diff` 禁删改弱化测试断言;在 §6 与 `host-bootstrap/HOOKS-GUIDE.md` 禁止借 `HB_SKIP_TESTS=1` 等旁路跳过失败测试凑绿,并在严格/标准档收尾接入 `CONTEXT.md` 与总览双视图刷新,同步更新 `en/` 镜像与四宿主目录。

## 人机双上下文分治、总览分家与全局四意图纠偏（2026-12-17, ADR-0037）

- **`proj-overview` 双格式职责分家与跨页徽章搜索([ADR-0037](harness/adr/0037-human-context-ergonomics-and-overview-split.md))**:重写 `PROJECT-OVERVIEW.md` 为四段极简快速入门（含五项明文保鲜指纹、去缩写三层图与四意图卡），升级 `PROJECT-OVERVIEW.html` 为全覆盖离线字典（全 6 页 `.search-hit` 外框 + 可点击分页命中徽章，打字绝不跳页，静态下一步直指 `TODO.md` 并统一 11 技能四意图口径）；同步更新 `skills/proj-overview/SKILL.md` 及 `en/` 镜像（总净改动行数下降）。
- **`host-bootstrap` 全局入口跨项目四意图自纠偏与状态去黑话**:[ENTRY-TEMPLATES.md](skills/host-bootstrap/ENTRY-TEMPLATES.md) 与 [SKILL.md](skills/host-bootstrap/SKILL.md) 将全局 `hb` 围栏路由原地升级为跨新老项目通用的四意图自纠偏提示（替代按文件数分流门槛），[scripts/audit-check.py](scripts/audit-check.py) 改用五项明文指纹取代 `st_mtime`（新增 `--selftest` 7/7 绿），状态机摘要与 `TODO.md` 同步完成白话化并赴四宿主同步。

## 脱敏门禁非零退出修复与自测补强(2026-12-12)

- **修复 [scripts/desensitize.py](scripts/desensitize.py) 检查模式退出码漏洞**:检查模式(`--check` 或默认无参)命中敏感词时由原先返回 `0` 改为返回退出码 `1`,消除 `gate.py check` 仅凭进程退出码误判 `[PASS]` 的假绿隐患;同步过滤映射表空键、按词条长度降序构造正则并新增 `--selftest`(4/4 用例)与 `--check` 互斥参数。

## 跨宿主双层确定性门禁与多宿主原生 Hooks 模板(2026-12-11,cross-host 批次 3)

- **`host-bootstrap` 新增跨工具 Git Hooks 底线与无损安装器([HOOKS-GUIDE.md](skills/host-bootstrap/HOOKS-GUIDE.md))**:在 `skills/host-bootstrap/` 下新增 `hook-templates/git/{pre-commit,pre-push}` 与自包含安装脚本 `scripts/install-git-hooks.py`。按项目治理档位自动裁切快检与全检,安装前强守护 `core.hooksPath` 并支持既有钩子 `.local` 链式接管及 `--uninstall` 还原,明确底线脚本绝不替代 `OD-1` 人工语义复审。
- **可选原生 Agent Hooks 增强模板与 `H2` 诚实分级**:新增 `skills/host-bootstrap/hook-templates/agents/`(`guard_common.py` 共用拦截规则 + Claude Code `verified`、ZCode `verified`、Antigravity `unverified` 三组适配器,Codex 保持 `hooks_config_dir: null` 降级底线);细化 [HOST-MATRIX.json](skills/host-bootstrap/HOST-MATRIX.json) Antigravity 配置路径并在 [SKILL.md](skills/host-bootstrap/SKILL.md) 第 5 步接入 `--dry-run` 安装预览提示。

## 双模信息架构、四认知护栏与治理瘦身(2026-12-11,ADR-0034–0036)

- **冷热与双模三分野 + `proj-overview` v3 双视图([ADR-0034](harness/adr/0034-dual-modality-info-architecture-and-overview-v3.md))**:`TODO.md` 收口为仅保留未完 `- [ ]` 与观察项的热入口(完成历史滚动沉入 `STATUS-LOG.md`),`OPEN-DECISIONS.md` 拆分为 20 条活项与 16 条已收口冷归档(`OPEN-DECISIONS-ARCHIVE.md`),`state.md` 仅印分布与需关注实体;重写 `proj-overview` 取消节点/链条/行数硬上限,纠偏 BFS(抽象分层与横向耦合)与 DFS(端到端机制穿透链),新增有源提炼与 `<details>` 折叠,并同源生成 `PROJECT-OVERVIEW.md` 与离线交互单页看板 `PROJECT-OVERVIEW.html`(`desensitize.py` 扩展扫描 `*.html`)。
- **认知与压测四护栏入核 + 四自然意图导览([ADR-0035](harness/adr/0035-four-epistemic-guardrails-and-intent-routing.md))**:在 `design-questionnaire`、`grill-with-docs` 与 `action-questionnaire` 零额外轮次内嵌 `D0 问题重定义检视`(拦截 XY Problem 与症状误认);`long-running-agent` 与 `methodology_v5` 补齐第一性原理排障;`grill-questionnaire` 增设首波全案反方证伪与 `D9 二阶及长期演化影响`,并向 `design-questionnaire`/`philosophy_v7` 引入复杂度对冲原则;影子子代理转向有据反方红队;`README.md` 与 `practical_v1.md` 上线「想清楚 / 挑毛病 / 动手干 / 看全局」四意图导览。
- **统一门禁、路径收拢与公共引擎围栏([ADR-0036](harness/adr/0036-governance-slimming-gate-and-engine-fences.md))**:新增统一协调器 `scripts/gate.py`(`check` 8 项总检 / `sync-engine` / `sync-skills --from-repo`);将 `feature_list.json` 与 `progress.txt` 迁出 `.claude/` 收拢至 `harness/`;英文强阻断聚焦对外文档(`OPEN-DECISIONS` 与底层引擎译本按硬遗忘规程迁 `waste/en/` 并记录 `waste.log`);四家问卷引擎公共段接入 `<!-- engine-common:* -->` 单向围栏同步。

## 跨宿主元方法改造 P0–P5(批次 1–2 毕):抽象意图解耦、脚本自包含、预算门禁与影子增量交互(2026-12-08,cross-host-meta-methodology)

- **11 个 Skill 原语解耦、预算瘦身与三档裁剪([ADR-0033](harness/adr/0033-cross-host-meta-methodology-architecture.md))**:全部 11 个分发版 `SKILL.md` 剔除单一宿主工具硬编码与历史叙事(`description` 合计由 5,575 字压至 1,961 字,单条 ≤213 字;超 10 KiB 的 5 份 `SKILL.md` 拆出同目录按需参考文件,全员正文 ≤8.16 KiB),统一嵌入 4 组宿主抽象能力短句并接入「轻量 / 标准 / 严格」三档治理裁剪;`long-running-agent` 默认进度文件改为 `harness/progress.txt`(以 `<!-- compat: ... -->` 单行兼容旧 `.claude/` 路径),`delegate` 顶部增 5 行文卷速查索引;历史出处先迁仅项目侧 `skills/<name>/CHANGELOG.md`。
- **宿主矩阵实测与薄适配门户**:升级 `skills/host-bootstrap/HOST-MATRIX.json` 拆分 `entry_doc` 三字段并填实 Claude Code / ZCode / Codex / Antigravity 4 宿主静态 `primitives`;升级 `ENTRY-TEMPLATES.md` 承载 4 组抽象短句单源、脚本双锚调用约定、`realpath` 归组 `hb` 围栏模板与项目级 `- 治理档位:` 声明行。
- **跨仓通用脚本自包含入包**:`state-db.py`(升级 `DB_VERSION=2`、动态 `role-rules.json`、安全 `init --rebuild`)、`state-check.py` 与 `harness-check.py`(支持 `--strict`、放行 `-shadow.md`)迁入 `skills/*/scripts/` 支持 `--repo-root` 跨仓调用与双 `feature_list.json` 冲突阻断(exit 2);仓根旧路径降为 `stderr` 薄转发;仓根 `audit-check.py` 恢复家族计数核验,`skills-sync-check.py` 排除 `__pycache__` 等缓存;新增 `scripts/skill-budget-check.py` 强制守卫预算与纯度。
- **影子双入口增量交互与术语速查**:`design-Q` 与 `retro-Q` 引擎落地尾部「增量采纳区」与「整体遗漏盲点」(不预勾)及 3 级解析优先级(自定义 > 主区+无冲突采影子 > 冲突问人,🔴 单向门必复核),同步 3 家 `FORK-NOTES.md`;[CONTEXT.md](harness/CONTEXT.md) 补「影子增量采纳」词条与独立速查附节,[OD-2/OD-14](harness/OPEN-DECISIONS.md) 记入批次 1–2 实证。

## 跨宿主元方法改造 P2:治理文件迁入 `harness/` 与双入口单源合并(2026-12-08,cross-host-meta-methodology)

- **目录布局标准化(收口 [OD-25](harness/OPEN-DECISIONS.md))**:自 2026-12-08 起,全仓术语表与待决事项由 `docs/CONTEXT.md`、`docs/OPEN-DECISIONS.md` 迁入 [harness/CONTEXT.md](harness/CONTEXT.md)、[harness/OPEN-DECISIONS.md](harness/OPEN-DECISIONS.md)(英文镜像同步自 `en/docs/` 迁至 [en/harness/](en/harness/)),正式对齐 `HARNESS-RULES` 第六节;正典、活文档、全仓 `en/` 头部 Translation Notice 与校验脚本链已原子更新。**边界豁免**:`harness/questionnaires/archive/` 下历史已用归档问卷按只读原则保持原状,不修改历史路径记录。
- **入口文件单源合并**:原 [CLAUDE.md](CLAUDE.md) 全部规范正文、协作图、铁律与 `psm:`/`hb` 围栏合并迁入唯一实体治理主锚 [AGENTS.md](AGENTS.md);[CLAUDE.md](CLAUDE.md) 退化为 ≤5 行跨平台薄指针(`@AGENTS.md` + 非 `@` 语法显式降级读取提示),消除双份实体维护漂移(同步销项 `TODO` 挂账 c)。

## 决策减负机制链:决策分级 + 预勾默认开 + 低风险批量区 + 白名单放权协议 + 影子第二意见(2026-11-05,decision-unburden)

- **skill 行为变化(design-Q 引擎,[ADR-0032](harness/adr/0032-decision-tiering-default-delegation.md))**:①W00 出题**先分级后落格式**——四级文字标签(高风险·单向门 🔴 / 中风险·广影响 🟡 / 低风险·双向门 🟢 / 纯执行 ⚪,文字在前符号为辅;判据锚单向门清单六项完整枚举与跨文件联动 ≥5 处,不锚 AI 主观);②新增 W00「**低风险批量区**」——🟢/⚪ 要点整节一个确认勾 + `挑出:#BN` 逐条挑出通道;③**预勾翻转为默认开**(OD-14 第三轮:opt-in 默认关 → 默认开,说「不预勾」可关;单向门永不预勾 + 三设防全保留,批量区挑出率并入取消率口径);④置信度标注 `〔置信:高/中/低〕`(高影响题必标);⑤**前置放权询问三分支**(启动时检测 delegation.md:无 → 提议起草锚 L0 层闸门 / enabled → 问白名单包确认 / disabled → 静默;防打扰衰减计数器 defer_counters 机器可写豁免);⑥**影子第二意见**(每波双读者:人读主问卷,subagent 读去倾向化 `-shadow.md` 版——去 ★/推荐理由/推荐后置排序,保留利弊注释与出题依据;创造性作答;实质立场 diff 分歧清单人先看后答,铁律 1 不动)。
- **skill 行为变化(delegate)**:建议升级从「即时提议」改为**记账不打断**(delegation.md「待放权清单」);新增**放权面板双轨**(≥4 项批量面板三态 / ≤3 项快问,触发 = retro·任务结束·层闸门);模板补 defer_counters 字段与待放权清单节。
- **仓库治理结构变化**:AGENTS.md 头部声明从「路由文件,零内容」改为「**通用治理主锚 + 路由**」双职能(面向一切类 Claude Code 工具),新增「**决策点协议**」节(遇执行层决策点查 delegation.md → 白名单内自主 + 立即写 log / 白名单外问人 / 缺失或关闭全部问人);按工具选默认文件数据源 = HOST-MATRIX entry_doc 单源;本仓 delegation.md 首实例落位激活(strict 三类:commit 措辞 / 问卷归档 / TODO 条目化,人审四裁决定稿)。
- **术语与决策记录**:CONTEXT 新增「决策减负术语」节五词条(决策分级四级标签 / automation bias·橡皮图章含 Felt 2012 外推边界注记 / LOA L4-L5 分界 / 放权询问 / 单向门清单↔永不下放清单成对消歧);OD-27 收口、OD-14 第三轮修订、OD-23 首实例注记;OD-1 发布 DoD 增补两条(delegation-log 纳入 push 前语义人审 + AI commit 前词表自查)。en 镜像随批回译(design-Q 三件 + delegate + CONTEXT + OPEN-DECISIONS;FORMAT/PROCESSING 首入 TRANSLATABLE 白名单)。

## 破坏式更新 / 可遗忘能力机制链:铁律 3 分层语义 + 退役治理规程(2026-11-02,destructive-update)

- **方法论内容变化(canonical,[ADR-0031](harness/adr/0031-iron3-information-loss-layering.md))**:铁律 3「原始信息不丢失」由绝对表述改为分层表述——**决策与理由永不丢**(每处破坏留可回溯最小记录),**信息载体本体可按分对象矩阵降级 / 折叠 / 退役**;§二信息生命周期图「回溯」后新增「退役 / 衰减」环节(含误判回退虚线,呼应回退演练义务);CONTEXT 新术语三条成对入表(**三档遗忘[处置维度]↔ 判定三级[诊断维度]首句互指** + 不可破坏清单);哲学 §4.4 归档项分层补述。en 镜像五件随批回译。
- **skill 行为变化**:doctor-harness HARNESS-RULES 新增第十节「退役治理」(waste/ 布局 + 台账一致 + 软遗忘折叠规范 + **归档索引同步义务**「新归档子目录必须同步入 README 表」);retro-Q 骨架新增「**harness 体检节**」(规模数字客观统计 + 阈值比对[参考默认 50/30/30,000,宿主自定可零采用]+ 衰减候选清单,宿主未建 harness 区整节跳过)。
- **工具行为变化**:`state-check.py` 新增**断言⑥**(退役实体↔退役台账双向一致,阻断级:已退役实体必匹配台账条目 / hard·purge 条目双锚校验 / purge 回退必为哨值;selftest 19 用例);`state-db.py` 新增排除规则(role-rules.json `exclude` 字段,首条命中语义 + 台账 exact 豁免——batch-scan 跳过 / register 拒绝 waste/ 前缀,防状态机自身只增);`waste/waste.log` 泛化为六字段统一退役台账并首入 git(`*.log` 通配误伤反排除);archive/README 索引修补(表 16→24 行 + 年代分组折叠)。**试点延迟**(用户裁决):硬遗忘全流程挂起待真实 b 级实锤(判定三级三条件全中 + 人显式裁决触发),[OD-29](harness/OPEN-DECISIONS.md) 挂起注记。

## 第 11 个 skill 入库:host-bootstrap 环境落地引导 + sync-check 锚点 N 化(2026-11-02,host-bootstrap)

- **新 skill(家族 11)**:`host-bootstrap`(横切工具型,[ADR-0030](harness/adr/0030-host-bootstrap-skill-family-eleventh.md))——把本方法论 skill 家族落装到目标宿主环境:移植(能力探测经 project-state,不重造)+ 落装(种子矩阵 `HOST-MATRIX.json` 驱动 skills 分发 + 入口文档 hb 围栏注入,绝不复用 psm 前缀)+ 引导(使用指引,双档按受众裁剪)三合一;绿地七步全链 / 棕地体检双模式;未知宿主走「探测 + 问人」协议当场入矩阵。首次双宿主 dogfood:ZCode 棕地体检 + Codex 路径实测修正(`~/.codex/skills/`,原 `~/.agents/skills/` 报道失实)与补齐——OD-2「方法论可迁移」获首个本机实证(绿地全链留待真实新环境)。
- **工具行为变化**:`skills-sync-check.py` 双路径硬编码 → **矩阵驱动 N 锚**(默认读矩阵 verified 宿主,unverified 跳过并注记;`--anchors` 覆盖;容错三档:矩阵缺失回退双路径 / 损坏回退 + stderr 警告 / 合法矩阵驱动——与原双路径版输出字节等价)。
- **家族计数 10→11 全仓联动**:README(卡片/速查/协作图/计数 ×7)/ CLAUDE / CONTEXT(家族节 + 新术语四条:宿主 / 落装 / 种子矩阵 / 绿地模式)/ 方法论 §3.3.1 路由行 / 哲学 §4.6.3 / practical;en 镜像六件随批回译盖章。

## project-state 新增 SQLite 写介质轨:机械断言对抗 AI 幻觉(2026-11-01,state-sqlite)

- **可选双轨(skill 行为变化)**:`project-state` 新增 `state.db`(SQLite 写介质,[ADR-0029](harness/adr/0029-sqlite-write-medium-trust-anchor.md))——CRUD 实体组原语经 `scripts/state-db.py`(八子命令:init/register/update/retire/batch-scan/query/export/re-import)受约束写入口:schema CHECK 枚举/主键唯一/悬空引用校验**在写入口机械拒幻觉值**(非法 lifecycle、重复路径、幻觉文件路径、悬空 links 各有拒绝实证);state.json 由 db 机械导出(覆盖式,唯一主档与三重契约——git diff 可读/手编兜底/无锁合并——全部保持;手编经 `re-import` 回流,db 有未导出事务时拒绝升人)。命令恒在、无显式开关:小项目不用 = 天然不启用,大项目启用(`.gitignore` 承载,恢复源 = git 里 state.json)。
- **查询能力(产物结构变化)**:`query --sql`(query_only 只读连接,仅 SELECT)——SQL 过滤/聚合/大库扫描,与 JSON 直读一致性已验;`state-check.py` 新增断言⑤(db↔state.json 语义比对,阻断):分叉双方向检出(手编未回流/db 未投影/崩溃窗口),db 缺失 = 提醒引导 init(`.gitignore` 声明后升阻断);崩溃注入验收:事务中 kill → WAL 回滚不分叉,COMMIT 后 kill → 断言⑤检出 → export/re-import 恢复。
- **写后必投影三件套**:任一写操作后 state.json 原子替换 + state.md 覆盖式重生成 + TODO/CLAUDE 两处 psm 围栏刷新(时间戳 = generated_at 单源);内容全同 = 真 no-op 零写入。dogfood 有效性观察 = OD-34。en 镜像随批回译。

## design-Q→long-running 衔接改规划段先行(skill 行为变化,2026-10-29)

- **收尾衔接语义变化**:design-questionnaire 收尾面板第 4 问与 long-running-agent §5.4 的衔接,由「压测后直接进入实现期」改为「只进**规划段**」——反推 feature_list.json 落盘、不写任何实现代码;规划完成后**实现停点提问**(四选项:本会话继续 / 压缩上下文后继续 / 新会话实现(推荐)/ 暂不衔接)由人决定是否、在哪个上下文进实现。动机:重型会话至压测收尾上下文已膨胀,而实现期本就从落盘文件重建(long-running §5.3),规划落盘后另起上下文零损失;多线程准备模式语义不变(= 规划段的多线程超集)。en 镜像随批回译。

## project-state 入库:第 10 个 skill + 项目状态机全链落地(2026-10-28,project-state-machine)

- **skill 家族 9→10(skill 行为变化)**:`project-state`(项目状态机,横切基础设施型,[ADR-0028](harness/adr/0028-project-state-skill-family-tenth.md))入库——文件级实体状态(role/lifecycle + git 派生 freshness)+ 演进状态树(主线指针唯一)+ 宿主能力探测;CRUD 两组原语(实体组 + 树组)嵌入 design-Q / long-running / retro-Q / doctor-harness 主流程(P4 集成,引擎零改动)。家族计数表述全仓联动(CLAUDE / philosophy_v7 / practical_v1 / README / 方法论 §3.3.1 / CONTEXT,中英)。
- **主线状态单源化(产物结构变化)**:TODO 头部与 CLAUDE 状态节自本批起为状态机投影区(`psm` 围栏,禁手改,更新走对话发起或手编 `harness/state/state.json`);新增 `scripts/state-check.py` 四断言(投影一致性·阻断 / 计数单源·提醒 / 登记率·提醒 / feature_list↔树·阻断,exit 0/1/2);`audit-check.py` 计数检查迁移删除([ADR-0027](harness/adr/0027-unified-state-model-projection-oneway.md),OD-30/31 收口)。
- **hooks 实测结论**:ZCode 桌面版当前版本 configuration-file hooks runner 未生效(P0 三重证据);hook 轨降级主线承载,实配留位即插复验。en 镜像随批回译。

## README 新增「插曲」节:一个没问出口的问题(2026-10-18)

- **README 收尾新增「插曲」节**(README 文档内容变化):2026-10-18 会话中,作者问 AI「有没有一个更深层次的问题,是我一直围绕打转但始终没问出口的」;AI 依本仓库自身档案(挑战报告 / OD / 归档问卷)作答,经作者指示浓缩落盘——核心问句「我到底能不能信你?」(认识论尺度:验证 AI 的一切装置都是 AI 写的)+ 三条旁证(9 个 skill 几乎全部是信任装置 / 挑战报告挑战二 2026-09-08 至今悬置未答 / OD-13 DOGFOOD 对象层考试仅考过一次)+ 回环注记(该问句本身即挑战五「断层方向逆转」的现场;人判优先)。en 镜像随批回译。
- 顺带存量修复:README 中英目录「你现在拿到了什么 / 更新日志」两行顺序与正文对齐。

## howtospeak 压测修订批:README 承诺式改造 + 方法论阅读路线与介质自觉(2026-10-18,grill-howtospeak)

- **README 承诺式改造**(W01 Q1/Q5/Q10 批准草案):「这是什么」新增 salient 一句话引用块(「AI 返工的根子是信息断层;把信息管起来——对齐、沉淀、绝不丢失——返工消失,纪律变便宜」)与赋能承诺句;「最小采用切片」节首新增跑通后收益句;「备注」前新增「你现在拿到了什么」收尾节 + 目录行——开场承诺与收尾收获首尾呼应。
- **方法论 v5 两项版本内修订**(canonical,人审 + 用户批准通道):顶部新增「阅读路线」(W02 Q7-B);§五 引言后新增「介质自觉」小节(随机介质单点权威 / 线性介质节点重申 / 派生介质以源为准,W01 Q7-B;收拢落盘 / 进度文件 / 派生视图三实践为可教原则)。
- **可读性治理首批落地**(W02,OD-32):CONTEXT 新增「可读性基线」节(三判据 ISO 阐述性借用 + 两档适用面 + 关键处补充重述变通条款)+ 术语治理节扩展(文风三原则 + 术语定义前置硬规则);OD-32 补归属地图与一票落选制。
- **冷读者测试轻量机制化**(OD-33 收口):canonical 升版前跑方法论复述、README 大改后跑入口测试,checklist 提醒级非硬 DoD 门;两份冷 AI 试点(README 入口 + 方法论复述)均通过、零信息丢失。
- 配套(内部治理,摘要一行):新增 OD-32/OD-33、CONTEXT「外源透镜概念分立」节、TODO 维护纪律两条(验证拖欠 / 滚动归档)、W01 归档 howtospeak/;明细见归档问卷处理报告。

## skill 体系审查修复批:四 skill 归档规则统一全文制等(2026-09-27,skill-audit)

- **问卷引擎 D34 收口(采用者可感知的归档产物变化)**:design-Q / grill-Q / retro-Q / action-Q 四 skill 归档规则统一为「尾部追加**处理报告全文**(每题去向 / 异常 / 逃生舱处置 / 下一波候选 / 覆盖度),顶部保留摘要节」——此前 design-Q 单方修订(2026-08-20)未同步三副本,归档文件的可回溯粒度四 skill 从此一致。
- **grill-with-docs 文件结构示例 ADR/OD 落点统一 harness 制**(单/多 context 双示例由 `docs/adr/` 改 `harness/adr/`,与 ADR-FORMAT 规则一致;OPEN-DECISIONS 位置按 HARNESS-RULES 第六节并注本仓 OD-25 例外)。
- **long-running-agent 新增「治理收尾固定项」**(不可裁剪:TODO 勾销 + CHANGELOG/STATUS-LOG 追加)——F052 教训机制化,防主线状态滞后。
- **retro-questionnaire 补下游衔接**(Action Items 中 feature 级新需求 → 提议转 design-Q / grill-Q,落地前可过 action-Q)。
- **问卷引擎新增「修订前置检查」节**(四方 PROCESSING-RULES:改引擎文件前强制比对三副本,同步或声明二选一)——OD-8 协议步骤化。
- **action-questionnaire 清除废弃「preview」称谓**(×3,裁决 Q15 更名 confirm-list 的残留)。
- 配套(内部治理,摘要一行):全仓计数/状态失真 7 处修复(CLAUDE.md 状态节 / README 中英 / philosophy_v7 / practical_v1 / CONTEXT 维度表等)、新门禁 `scripts/audit-check.py`、`skills-sync-check.py` 双向扫描、新 OD-30/31;逐条明细见归档问卷处理报告与 [harness/design/skill-audit/](harness/design/skill-audit/)。

## proj-overview v2:认读第一入口 + 治理文件 summary(2026-09-26,ADR-0026 修订注记)

- **skill 规格升级**(design-Q 两层 + grill-Q 九题压测闭环):受众从「本人失忆恢复」扩展为「任何开发者」;产物定位升级为**认读第一入口**(人重载上下文从此开始;与 CLAUDE.md 偏 AI 会话、README 偏对外采用构成三入口各有侧重);新增**治理文件 summary 职责**(ADR/OD 全量每条一行带源链接——ADR 摘要 = 决策节首句直引/紧缩转述禁跨节综合,OD 状态直读源字段禁 AI 归纳);行数硬上限 ≤250 废除(派生性质即约束:行数随源文件面线性增长 + 分型自检);所有 mermaid 图强制竖向 TD;导读三档读法(3 分钟恢复 / 15 分钟框架 / 检索);DFS 链改动态选取(主线/挂账/收口 3–5 条)。
- **配套治理**:OD 全 29 条补状态字段(open 8 / 观察中 11 / 已收口 10;此后写 OD 状态必填);方法论 §3.3.1 路由表行描述同步 + 修订记录行(canonical 版本内修订);README / CLAUDE.md 既有描述同步 + en 两镜像回译;CONTEXT 新词「认读第一入口」(first-reading entry)。视图重生成:230 行八段式(ADR 26 + OD 29 全量表)。
- **验收**:失忆测试以 v2 为准(窗口自 09-26 重算,三问走三分钟导读档);v2 dogfood 反馈模板三问预置于 DESIGN.md。
- **落点修订(2026-09-26 同日)**:产物由 `harness/PROJECT-OVERVIEW.md` 移至**项目根** `PROJECT-OVERVIEW.md`(与 README/CLAUDE/TODO 同级——认读第一入口可发现性优先,用户裁决);HARNESS-RULES §六类目落点同步 + doctor-harness CHANGELOG 留痕;方法论 §3.3.1 行路径同步(版本内修订);视图内链接全量重算(断链 0)。

## 第 9 个 skill 入库:proj-overview 人读项目掌控视图(2026-09-25,ADR-0026)

- **新增 `skills/proj-overview/`**(横切工具型,纯生成无交互):扫描项目结构 / 治理 / 功能文件面(分级读取三档),生成单份只读派生视图 `harness/PROJECT-OVERVIEW.md`——五段式线性(定位 / 结构全景 / 决策脉络 / 状态快照 / DFS 深链)+ mermaid 关系图(BFS 层次分解一遍 + DFS 功能逻辑链一遍),≤250 行,覆盖式重生成。**采用者可感知的定位**:harness 文件此前同时承担人读与 AI 读双职责——AI 重建上下文需要严谨详细的源文件,人跨时空切入需要认知友好的视图;本 skill 把「人读」职责派生为一页掌控视图(不新增权威源、以源文件为准)。
- **快照契约**:当前状态快照 = 项目状态追踪文件头部(TODO 头部)唯一权威源,AI 不代写;头部与 git 近况不一致时提示人先更新。
- **治理联动**:HARNESS-RULES §六新增「人读派生视图」产物类目(宽松漂移,不进校验);方法论 §3.3.1 路由表加行(版本内修订);en 镜像随批交付;全仓「8 个核心 skill」表述同步为 9。
- **产物首验**:本仓库首份视图已生成(135 行,4 图渲染验证通过);最终验收 = 失忆测试(人判,≥3 天窗口)。

## i18n 首期完成:英文镜像全链交付(2026-08-26,ADR-0025)

- **首期翻译面收官**:顶级 `en/` 镜像树 15 个文件全绿(README + methodology 三件 + CONTEXT + OPEN-DECISIONS + 8 个 SKILL.md + 本 CHANGELOG;docs/LICENSE 为 en 原生声明件不计);`en/skills/` 链接策略 = 引擎/治理历史文件指中文原文(L1 §1.4),grill-with-docs 走特例条款(英文主体原样,仅译残留中文)。
- **采用者可感知的变化**:仓库可整树英文阅读(中文仍为唯一权威源,冲突以中文为准);`scripts/i18n-check.py` 的 TRANSLATABLE 义务清单随阶段扩容收官(README → docs 五件 → skills/*/SKILL.md → CHANGELOG.md);英文侧增量协议 = 新 CHANGELOG 条目发布时同步补 en 对应条目(append-only,本条即首笔双落)。
- **术语对照**:CONTEXT「英文术语对照」节累计 80 条(首批 18 / 第二批 31 / 第三批 28),英文翻译以该节为准,禁各文件自译。

## i18n 立项:英文镜像启动(2026-08-23,ADR-0025)

- **本条 = 重访留痕**:readme-revamp(2026-08-20)曾决「不做英文 README(列为未来可选项,外部反馈出现需求时再议)」——本次用户发起 i18n 立项(feature-i18n-support),触发条件满足,该决正式推翻(见 [readme-revamp 设计文档注记](harness/design/readme-revamp/L0-vision-readme-first-impression.md)与 [ADR-0025](harness/adr/0025-english-mirror-drift-governance-integration.md))。
- **采用者可感知的变化**:仓库新增顶级 `en/` 英文镜像目录(中文为唯一权威源,英文单向派生);根 README 顶部新增语言切换行;新增 `scripts/i18n-check.py`(英文镜像漂移检查:缺镜像 / 孤儿 / 过期 / 缺标记 / 断链五类,提交前手动门第四道)。翻译分阶段推进:首期已覆盖 README,methodology 三件 / CONTEXT / OPEN-DECISIONS / 8 个 SKILL.md / CHANGELOG 随后分批;历史版本(archive/)与内部治理产物不翻译。

## skill 演进(2026-08-20,治理历史分离 + 双侧形态分工,ADR-0024)

- **每个 skill 新增 `CHANGELOG.md`(治理历史,仅本仓库持有)**:SKILL.md 内带日期的裁决出处注记全部迁出,SKILL.md 只留规则现值 + 头部一行索引导向——**SKILL.md 常驻上下文密度提升**(第一支柱落到仓库自身形态);三份问卷 skill 另增 `FORK-NOTES.md`(有意分叉声明,双侧一致)。设计决策仍见各 `DESIGN.md`(收敛为纯决策表)。
- **双侧常态性形态分工(装法变化)**:`~/.claude/skills/`(用户全局)转为**分发洁净形态**——只含 SKILL.md + 引擎/模板文件 + FORK-NOTES,不再含 DESIGN.md / CHANGELOG.md(开箱即用,无演进噪音);本仓库 `skills/` = 车间完整形态。已装用户:全局侧 DESIGN.md/CHANGELOG.md 已随升级移除,历史全部保留在本仓库(信息零丢失,doctor-harness 外部实操明细在全局侧 `DOGFOOD-LOG.md` 私有持有)。
- **配套机制**:`skills-sync-check.py` 升级类规则(历史层文件仅项目侧存在 = 合法;DESIGN/CHANGELOG 属历史层);项目 CLAUDE.md 铁律 8 语义随之更新;`harness/STATUS-LOG.md` 新建承接仓库内部状态史(CLAUDE.md 状态节瘦身为 3 行快照)。

## README 重构 + 发布说明外移(2026-08-20)

- **README 升级为对外第一印象形态**:「8 个核心 skill」由一句话表格升级为卡片式(每 skill:定位 / 触发 / 产物 / 核心维度或机制);新增「各 skill 提问/确认维度速查」表(权威 = CONTEXT「提问维度速查」节,README 为导览副本);最小采用切片升格独立小标题;章节顺序重组 + 轻量 badge。
- **发布说明外移至本文件**:README「发布说明」节全部历史条目迁至仓库根 CHANGELOG.md(GitHub 自动识别);README 原位置只留链接一行。记录规则照旧。
- **伴随漂移修复**:实操 §8.3 三处 grill 退役残留 + CONTEXT 速查表节头同步指针(F035)。

## skill 演进(2026-08-19,grill 家族治理日:退役 + 形态修订 + 边界机制)

- **grill 退役,家族 9 → 8**:`/grill` 移除(归 `waste/skills/grill/`,可回退);其「通用 × 单点深钻」生态位由 grill-with-docs 新增的**通用模式**承接(不绑库 + 零留痕;入口确认 + 中途切回双兜底)。已装 grill 的采用者:卸装,通用问题直接用 grill-with-docs。
- **轻量模式(action-Q / grill-Q / design-Q)**:轻任务时 AI 提议、人拍板走精简管道(调研分级 / 小波直问 / 免归档),「初步结论先行 + 人工轻验证」;不假设 / 先验证铁律不因轻量豁免。
- **grill-Q 防跑偏机制**:入口校准闸门(出题前向人确认「工件理解摘要 + 关键声明清单 + 压测焦点」)+ 每题 ❌ 跑偏标注(同波 ≥2 题被标 → 停波回炉校准框架)+ 阻塞性逃生舱可转 grill-with-docs 单点深钻 + 处理报告质量信号节。
- **SKILL.md 分层原则确立**([ADR-0023](harness/adr/0023-skill-md-layered-slimming.md)):规则留 SKILL、教训移 DESIGN,同一错误重复 ≥2 次才升格常驻;渐进执行。
- **canonical 版本内修订**(不升版):哲学 §3.1 路由表加「认知状态」行(两族分流判据锚);方法论 §4.1/§4.3 接线(认知状态三态 + 判据冲突优先级 + 存疑从重)。经 grill-boundary-canonical-w01 复压(9 题,[归档问卷](harness/questionnaires/archive/_misc/grill-boundary-canonical-w01.md))。

## skill 演进(2026-08-19,双侧同步机制化)

- **skill 双侧同步检查上线**:新增 [scripts/skills-sync-check.py](scripts/skills-sync-check.py)——改 `skills/`(本仓库)或 `~/.claude/skills/`(用户全局)任一侧后,提交前跑检查,**0 违规才提交**;脚本 check-only 不选边,哪侧为准是语义判断、永远由人定(裁决例外白名单内置)。背景:2026-08-18 双向合并(9 skill 核对 + 8/14 修订回灌)暴露「项目内修、全局漏修」空隙,机制化收口。

## skill 演进(2026-08-16/17,design-Q 层级制 LN 改造)

- **design-Q 产物结构升 LN 制**:VISION/HLD/LLD 三件套 → **LN 分层设计**——L0-vision(目标层)恒在,L1+/L2 按需动态增层,旧三件套降为别名兼容;骨架增强(HLD/LLD 判别法则 + 反简化最小必含 + 坍缩分档)保留,见 [ADR-0022](harness/adr/0022-design-questionnaire-digital-levels.md)。
- **doctor-harness 承接层级治理**:HARNESS-RULES 新增第七节(LN 布局/导览/存量豁免)与第八节(存量结构改造流程 + 旧档迁移映射表);本仓库存量设计套(repo/ 三件)git mv 迁 LN 化演练完成。
- **全链闭环**:F027–F034 全绿(端到端测试通过);DOGFOOD 案例 1 用户实测确认;首份 retro 文档产出(retro-questionnaire 首跑)。

## methodology_v5(2026-08-14,方法论章节连续化与契约优先)

- **方法论文件升 v5**:正文连续编号 §零至§九(v4 映射表在文件顶部)+ 全库引用审查;§4.3(旧 §5.3)两族表补 action-Q 入族;§5.3(旧 §7.3)补「时序纪律」——契约层变更必须**先更新 canonical 设计、再继续不可逆动作**(ADR-0021 通用化)。
- **伴随项**:CONTEXT 补规范导航与「暂定」状态词;同轮立项 design-Q 数字层级改造、dogfood 定义消歧、方法论 704 行审计(见 [TODO.md](TODO.md))。
- **版本处置**:v4 保留在 [`docs/methodology/archive/`](docs/methodology/archive/) 作为历史母本。

## v7(2026-08-14,哲学独立文章与双文件治理)

- **哲学文件升 v7**:正文统一为连续章节 §一至§五,增加独立阅读入口,保留 v3 旧章节映射、兼容别名 / 重定向说明与历史问卷/ADR 回溯;补方法论 harness 与运行时 harness 的术语边界。
- **治理边界诚实化**:补 current 已知缺口状态、前三学科最小进入/退出模板,并将返工与去黑盒代理指标明确为反思提示而非效果验证或自动验收门。
- **版本处置**:v6 保留在 [`docs/methodology/archive/`](docs/methodology/archive/) 作为历史母本,v7 成为 current canonical;哲学与 methodology(同日升 v5)按 [ADR-0018](harness/adr/0018-canonical-dual-challenge-governance.md) 作为对等 canonical 双文件交叉治理。

## v6(2026-08-13,哲学治理进化)

- **哲学文件升 v6**:在 v5 的安全科学第四学科视角与「去 AI 黑盒」基础上,补全文阅读路线与章节过渡;§8.6 明确为「方法论自身的治理闭环」,加入统一主张状态模板与学科治理路线图。
- **治理进化路径**:将系统/需求工程、认识论与测量科学、配置管理/QMS、认知科学/HCI、知识管理/组织学习、信息安全/威胁建模、形式化方法、控制论/决策理论映射到治理机制、最小产物与进入条件;不把它们变成个人项目的强制流程。
- **版本处置**:v5 保留在 [`docs/methodology/archive/`](docs/methodology/archive/) 作为历史母本,v6 曾成为 current canonical,现由 v7 接替并一并归档。

## v5(2026-08-11,philosophy 立论重构)

- **哲学文件升 v5**:新增 **§八 安全科学视角:去 AI 黑盒**(第四学科视角;黑盒三层次定义 + 与第一支柱正交 + 三风险 + 统合已有可审计装置对策 + 弹性边界 WAI/WAD);顶部学科挂接扩为四(人因 / 软工 / 运筹 / 安全科学);元原则失败模式表加「黑盒信任劫持」。v4 归 archive。
- **学科挂接分层**([ADR-0014](harness/adr/0014-discipline-mapping-strategy.md)):哲学正文只挂「立论核心学科」,CONTEXT「项目学科地图」承载全景(系统工程 / CM / QMS / PM / KM / 认知科学 + 安全 / 可靠性 / 韧性术语三分)。
- **完整 write→review→implement 闭环**:grill-Q philosophy-v4(W01/W02,18 处修订)→ discipline-mapping → grill-with-docs(去黑盒 6 点结晶)→ design-Q(VISION/HLD/LLD + [ADR-0015](harness/adr/0015-deblackbox-anchor.md))→ 设计套压测(10 项修订)→ long-running 起草(commit 530d0f4)。

## skill 演进(2026-08-08,doctor-harness 第 9 个 skill)

- **harness 演进治理 skill 上线**:组织 harness 区(分层 / 迁移 / 校验 / 留痕),规则权威 [HARNESS-RULES.md](skills/doctor-harness/HARNESS-RULES.md)(ADR-0012/0013);校验脚本 [scripts/harness-check.py](scripts/harness-check.py)(命名正则 / ADR 编号连续 / 归档位置三检查)。
- **归档子目录化**:41 份归档问卷按 feature/主题迁入 `harness/questionnaires/archive/` 下 10 个子目录,附 [README 索引](harness/questionnaires/archive/README.md)。
- **格式反馈落地**:问卷单波次上限 10、小波(直接问答)阈值 3,四副本(design-Q / grill-Q / retro-Q / action-Q)统一;新增 [MIGRATION-FLOW](skills/doctor-harness/MIGRATION-FLOW.md) 迁移流程文档。

## skill 演进(2026-08-07,design-Q 规格整理)

- **落盘路径回归硬编码 `harness/`**(2026-08-07 撤销方案 R,看 [ADR-0011](harness/adr/0011-abandon-plan-r-hardcode-harness.md)):design-Q + grill-Q/retro-Q/action-Q + long-running 的问卷/ADR 落盘路径**一律硬编码 `项目根/harness/`**(design/ + questionnaires/ + adr/);CONTEXT/OPEN-DECISIONS/TODO 为项目固有文件,路径不动。
- **design-Q 骨架增强**:HLD/LLD 判别法则(phase-invariant vs incremental + 两句判别问句)+ 反简化最小必含(H1–H5/L1–L5 共 10 项,约束内容非仅结构)+ 坍缩分档。仅 design-Q 骨架,不扩散到 grill/retro/action。

## v4(2026-08-05)

- **方法论 + 哲学升 v4**:受众收窄为**个人开发者**;第二支柱补机制层立论(「无护栏 → AI 产出悄悄劣化」);哲学文件学科化(人因工程 / 软件工程 / 运筹学三视角)。
- **术语版本注**:8 术语**全保留**(未换词),新增学科参照注记 + 新词引入三条件门槛(见 [CONTEXT 术语治理节](harness/CONTEXT.md));旧版 skill 副本无需术语迁移,但落盘路径(harness/)与规范优先级以本仓库为准。
- **仓库结构**:harness/(设计文档 + 归档问卷)与 docs/(项目文件)物理分离;新增 AGENTS.md(Codex 入口路由)。
- **规范优先级**:方法论主张(canonical)> ADR > CONTEXT 术语 > skill 规格 > 实操(见 [CLAUDE.md](CLAUDE.md));v3 保留作历史母本。

