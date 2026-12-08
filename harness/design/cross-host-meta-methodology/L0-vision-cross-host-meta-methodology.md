# L0-vision-cross-host-meta-methodology.md · cross-host-meta-methodology

> **导览**：
> ① **本层位置与职责**：目标层（L0，恒在）——定义「为什么改、改到什么边界、做到什么算完成」。
> ② **覆盖范围**：[ADR-0033](../../adr/0033-cross-host-meta-methodology-architecture.md) 确立的四批次跨工具元方法总改造 + 影子机制交互优化 + 在途小批分流吸收 + 本仓自身目录与入口标准化。
> ③ **上下游依赖**：上位依据为 [ADR-0033](../../adr/0033-cross-host-meta-methodology-architecture.md)；下游 `L1-contract` 契约层、两份 `L2-build` 构建层与 `long-running-agent` 功能清单均受本层范围红线与验收标准硬约束。
> ④ **契约项声明**：本层「明确不做」红线与「11 条可独立验证的验收标准」为全链硬约束，下层设计不得突破或弱化。
>
> **问卷留痕**：[L0-W00](../../questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L0-vision-w00.md)（18/18 全采纳 + 补充声明） / [L0-W00-shadow](../../questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L0-vision-w00-shadow.md) / [L0-W01](../../questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L0-vision-w01.md)（6 题不预勾对照轮：Q1-C、Q1.1-C、Q2-C、Q3-A、Q4-A、Q5-D + 影子盲点 2/3 吸收） / [L0-W01-shadow](../../questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L0-vision-w01-shadow.md)（2026-12-08 L0 层闸门无补充定稿）；2026-12-08 经 [grill-W01](../../questionnaires/archive/cross-host-meta-methodology/grill-cross-host-meta-methodology-w01.md) 压测回灌 R2、R6。

---

## 一、动机（为什么做）

本仓库已经把一套个人 AI 开发方法论与 11 个可运行的 skill 固化下来，但 2026-12-06 的代码级诊断与近期日常使用暴露出五类卡脖子问题：

1. **多工具兼容停留在「装得上」，运行时仍绑死 Claude Code**：分发文件内硬编码大量单一工具专有名词（`AskUserQuestion` 31 处、写死 `CLAUDE.md` 25 处、`claude-progress` 11 处、`/compact` 3 处、`SendMessage` 2 处）。
2. **通用脚本留在仓库根目录，跨项目不可独立运行**：状态机与布局校验脚本写死了仓库目录结构与本仓专属规则，落装到全局目录后无法在其他业务代码仓直接跑通；且本仓自身仍留有历史双入口与 `docs/` 布局豁免，与通用规范不一致。
3. **常驻上下文税回弹且大小项目一刀切**：11 个 `SKILL.md` 的 YAML 描述合计达 5,577 字，历史叙事再次回流正文；轻量小项目也容易被强塞重型治理文件。
4. **缺少跨工具确定性门禁与真实业务代码仓闭环**：各工具原生 Agent Hooks 协议碎片化且实测不可靠，派生视图靠手工刷新已长期滞后，也尚未在真实业务代码仓做多工具端到端验证（[OD-2](../../../docs/OPEN-DECISIONS.md) 仍未关闭）。
5. **影子评审交互闭环缺失**：问卷尾部附出影子分歧后，缺少直接勾选采纳影子和流转遗漏盲点的交互机制，用户只能手动改勾或手写补充声明。

本次总改造的动机就是系统性解开这五个结，把本项目打造成**跨工具可独立运行、按项目体量自动伸缩、带确定性护栏、且本仓自身按同一标准彻底自举**的通用项目元方法。

---

## 二、目标与受众

### 目标

在保持「零构建编译链、纯标准库直跑、多宿主 `SKILL.md` 逐字节一致」核心简洁性的前提下，分四批次完成原语解耦与自包含打包、机械预算门禁与项目三档伸缩、全工具双层确定性门禁、棕地源码反提与真实业务仓跨宿主实战闭环，并同步落地影子机制交互优化、在途小批分流收口与本仓自身布局/入口标准化。

### 受众

1. **多工具重度个人开发者（含作者本人）**：同时在 Claude Code、ZCode、Codex、Antigravity 等工具间切换，且同一套全局 skill 下既维护几百行小脚本仓、又维护多模块复杂工程仓。
2. **单工具新采纳者**：只使用其中 1 款工具，希望低门槛装上即可用、不背负多余概念与重型治理文件。

### 首批兼容宿主目标

- **首批一等兼容目标**：本机已验证的 4 款宿主——Claude Code、ZCode、Codex、Antigravity。
- **业务仓实战异构口径**：批次 4 真实业务代码仓实战验证的「≥2 个不同工具」必须包含至少 1 个非 Claude-Code 协议/独立入口的异构宿主（如 Codex 或 Antigravity），防止仅在同生态工具上做伪异构验证。
- **长尾未知宿主底线**：未列入矩阵的新工具，必须能够通过 `host-bootstrap` 未知宿主探测问人协议、运行时纯文本编号降级路径与跨工具 `git hooks` 底线层跑通核心闭环。

---

## 三、范围（做什么；明确不做什么）

### 做什么（四批次主线 + 三项联动吸收）

1. **批次 1 · 跨工具原语解耦与自包含打包（底座）**：
   - `HOST-MATRIX.json` 按「静态原语进矩阵、动态实测留状态机」扩展静态工具原语映射，`host-bootstrap` 全局 `hb` 围栏增加 3–5 行原语速查。
   - 全部 11 个 skill 的分发文件去除工具专有名词，改写为抽象能力意图与无该能力时的降级路径。
   - `state-db.py`、`state-check.py` 通用版、`harness-check.py` 迁入对应 skill 的 `scripts/` 子目录并剥离本仓私货；`harness-check.py` 顺手放行 `-shadow.md` 后缀。
   - 清理分发包内 24 处仓外相对断链与 `skills/grill-questionnaire/docs/`（1 份）、`skills/retro-questionnaire/docs/`（5 份）残留文件——**按 ADR-0031 不可破坏清单与历史留痕原则，其中 4 份归档问卷原文与 2 份设计史料（`VISION.md`、`hld_v1.md`）一律迁入本仓归档/历史留痕，绝不粗暴删除或进 `waste/`；只清理 4 个全局宿主目录的副本**；并让 `skills-sync-check.py` 忽略 `__pycache__`。
2. **批次 2 · `SKILL.md` 机械预算门禁与项目三档治理声明（瘦身与伸缩）**：
   - 把 ADR-0023 / ADR-0024 的精简纪律写入校验脚本，对 `description` 字符数（按中文源字符 `len()` 计量，免卡 `en/` 译文上限）与正文纯度/防膨胀警戒门槛做机械门禁防回弹，历史叙事全迁仅项目侧 `CHANGELOG.md` / `DESIGN.md`；为满足验收 1 零工具名要求，`long-running-agent` 的 `claude-progress.txt` 文本提前在本批去前缀为 `progress.txt`（附兼容注记，目录结构迁 `./harness/` 与 `verification` 字段仍归批次 4，grill-W01 R2）。
   - 在项目级 `hb` 围栏模板加入一行「治理档位：轻量 / 标准 / 严格」（缺省按文件存在性兜底），全家族 skill 据此自动伸缩。
3. **批次 3 · 双层确定性门禁落地**：
   - 底线层采用全工具共享的 `git hooks`（`pre-commit` / `pre-push`）+ 独立 CLI 校验器，并提供不破坏既有钩子的安装指引并入 `host-bootstrap`。
   - 可选增强层为实测支持原生 Agent Hooks 的宿主提供模板，专注会话中途实时拦截与收口提醒，绝不作为闭环必要前提。
4. **批次 4 · 对象层补位与真实业务仓跨宿主实战**：
   - 将「棕地源码反提」作为老代码仓接入前置步骤并入既有流程；在 feature 合并收口加入刷新 `PROJECT-OVERVIEW.md` 与 `CONTEXT.md` 的触发/提醒（同步刷新本仓滞后视图）。
   - 将 `long-running-agent` 默认落盘目录从 `.claude/` 迁至 `./harness/`（兼容读旧路径；其中进度文件去 `claude-` 前缀文本已于批次 2 提前完成，本批聚焦目录迁移与客观验证落地），并补齐真实构建/测试命令与退出码记录、禁改断言凑通过等最小客观验证条款。
   - 选定满足门槛的真实业务代码仓，用至少 2 个不同工具（含 ≥1 个异构宿主）走通完整闭环并落盘实战报告，推进 OD-2 评估收口。
5. **影子机制交互优化（W00 补充声明 + W01 Q1-C / Q1.1-C）**：
   - 建立「双入口闭环」：影子分歧附进主问卷时，每条分歧自带简明勾选表态框（采影子 / 留默认 / 转下波），影子揪出的整体遗漏盲点单列「纳入下波 / 忽略」勾选；若影子晚于用户作答到达，则在落盘前合并提示一次确认。
   - 同步落到已接入影子的两家（`design-questionnaire` + `retro-questionnaire`），并写入 `FORK-NOTES.md`；未接入影子的 `grill-questionnaire` 与 `action-questionnaire` 维持既有观察边界。
6. **在途小批分流吸收（W01 Q2-C）**：
   - `delegate` 文卷索引并入本改造批次 1–2 顺手完成（避免 `delegate/SKILL.md` 与英文镜像翻修两遍）。
   - `global-agents-language` 写的是全局入口围栏外区域，保持独立落地（与 `hb` 围栏互不干扰，可在批次 1 写围栏前或同期一次性写入）。
   - 顺手核实勾销已实际落盘但漏勾的 `questionnaire-readability` TODO 实施项。
7. **本仓自身目录与入口彻底标准化（W01 Q3-A）**：
   - 顺手将本仓 `docs/CONTEXT.md` 与 `docs/OPEN-DECISIONS.md` 迁入 `harness/` 根目录（联动收口 `OD-25` 历史布局豁免），并合并本仓 `CLAUDE.md` 与 `AGENTS.md` 双入口（联动收口 TODO 挂账 c），全仓及英文镜像相对链接同步修复，确保本仓以统一标准 0 违规自举运行。

### 明确不做什么（全链硬红线）

1. **不引入构建或编译链**生成各工具专版 skill——坚持无编译、软链直连、多宿主 `SKILL.md` 逐字节一致。
2. **不新增第 12 个 skill**——守住家族规模上限与生态位清晰度（[OD-22](../../../docs/OPEN-DECISIONS.md)）。
3. **不另建 `current/` 活规范文档层**——坚持代码即真相，避免新增一层文档漂移债。
4. **不自建合成玩具评测集**——以真实业务代码仓的多宿主实战替代玩具评测。
5. **不强行合并 4 份问卷引擎副本**——维持 [OD-8](../../../docs/OPEN-DECISIONS.md) 已决的独立持有与自包含分发价值。
6. **本次改造不直接修改两份方法论正典正文**（`methodology_v5.md` 与 `philosophy_v7.md`）——待批次 4 真实业务仓实战收口拿到一手证据后，再决定是否另起独立正典修订批走 [ADR-0018](../../adr/0018-canonical-dual-challenge-governance.md) 交叉审查。
7. **不将影子机制扩大接入 `grill-questionnaire` 与 `action-questionnaire`**——维持 2026-11-20 观察裁决。

---

## 四、核心场景

1. **多工具接力开发同一项目**：个人开发者在 Claude Code、Antigravity、Codex、ZCode 之间切换推进同一项目，借助各自全局 `hb` 围栏速查与抽象语义规则，流程体验一致且不因工具名写死而出错。
2. **仓外任意项目独立调用校验与状态脚本**：新采纳者把 skill 落装到全局目录后，在任意外部业务代码仓直接调用 skill 包内 `state-db.py`、`state-check.py` 或 `harness-check.py`，脚本自动识别当前项目目录与入口文档，完全不依赖本仓源码；本仓自身也以标准布局零特判通过全部校验。
3. **一套全局 skill 兼管大小项目**：同一台机器全局装全量 11 个 skill，在 200 行小脚本仓声明「轻量」档即零重治理负担，在大型多模块工程仓声明「严格」档则完整启用状态机与多门禁。
4. **存量老代码仓棕地接入与视图保鲜**：接手没有设计文档的老业务仓时，先跑棕地源码反提抽取现状架构、构建测试命令与最小术语表再进入设计；每次 feature 合并收口时自动触发/提醒刷新派生视图，杜绝视图滞后数十天。
5. **代码实现期的确定性护栏与客观验证**：写完业务代码准备提交或标记功能完成时，`git hooks` 在跨工具底线层拦住脱敏遗漏与失败断言，同时必须留下真实构建/测试命令与退出码证据，打破 AI 自评自指。
6. **问卷影子评审交互闭环**：在 `design-questionnaire` 或 `retro-questionnaire` 问卷中，影子分歧与盲点到达后，用户可直接在问卷尾部勾选采纳影子、维持默认、转下波或纳入盲点，无需再手工跨区改勾；若影子晚于作答到达，则在落盘前合并一次确认，不打断并行体验。

---

## 五、验收标准（11 条可独立验证 · EARS 句式）

1. **原语解耦**：当扫描全部 11 个 skill 的分发文件时，单一工具专有名词（`AskUserQuestion`、`SendMessage`、`/compact`、写死的 `CLAUDE.md`、`claude-progress`）应为 0 命中（`HOST-MATRIX.json` 宿主数据项除外）。
2. **原语速查与一致分发**：当 `host-bootstrap` 为任一已验证宿主生成全局 `hb` 围栏时，围栏内应包含 3–5 行原语映射速查，且全部已验证宿主的 `SKILL.md` 保持逐字节一致。
3. **跨仓自包含与本仓自举**：当在仓库外任意临时目录调用 skill 包内 `state-db.py`、`state-check.py` 或 `harness-check.py` 时，脚本应仅作用于目标项目且返回预期退出码；且本仓完成 `CONTEXT.md`/`OPEN-DECISIONS.md` 迁入 `harness/` 与双入口合并后，本仓全部校验门应 0 违规通过且无断链。
4. **分发包洁净与同步**：当扫描 `skills/` 分发文件时，仓外相对断链（`../../`）与残留 `docs/` 应为 0（原 4 份历史问卷原文与 2 份设计史料均已在本仓归档保史）；`skills-sync-check.py` 应自动忽略 `__pycache__` 并返回 0 违规。
5. **机械预算门禁**：当运行新增的 skill 预算门禁检查时，每条中文源 `SKILL.md` 的 `description` 应 ≤250 字（按中文字符 `len()` 计量，免卡 `en/` 译文上限）且 11 条合计 ≤2,500 字，正文不含历史日期、feature 编号与事故叙事，且符合正文防膨胀警戒/拆分门槛，脚本返回 0。
6. **项目三档伸缩**：当下游项目在入口 `hb` 围栏声明「轻量」档或未建状态机时，各 skill 应自动裁剪重型治理项，不强塞 `STATUS-LOG`、`skill CHANGELOG` 与 `state.json`。
7. **双层确定性门禁**：当项目开启 `git hooks` 底线层后尝试提交命中脱敏词或失败断言的改动时，提交应在工具无关层被拦下；且安装过程严禁覆写既有钩子或无警告设置 `core.hooksPath`，既有 `.git/hooks/commit-msg` 仍须正常生效。
8. **棕地接入与派生视图保鲜**：当存量老代码仓接入时，流程应先执行「棕地源码反提」产出最小现状摘要；当 feature 合并收口时，流程应触发或提醒刷新 `PROJECT-OVERVIEW.md` 与 `CONTEXT.md`，并同步刷新本仓滞后的 `PROJECT-OVERVIEW.md`。
9. **实现期路径与客观验证锚**：当新建 `long-running-agent` 任务时，默认落盘路径应为 `./harness/`（兼容读取既有 `.claude/`），标记 `passes: true` 前必须记录真实构建/测试命令与退出码，且禁止修改断言凑通过。
10. **真实业务仓跨宿主实战**：当以上改造完成后，应在一个含真实构建与测试命令的业务代码仓中，用至少 2 个不同 AI 工具（**且至少含 1 个非 Claude-Code 协议/独立入口异构宿主，如 Codex 或 Antigravity**）走通完整闭环并落盘实战报告，为 [OD-2](../../../docs/OPEN-DECISIONS.md) 评估收口提供一手证据。
11. **影子交互闭环**：当 `design-questionnaire` 或 `retro-questionnaire` 的影子评审返回分歧与遗漏盲点时，主问卷尾部应提供直接勾选表态与盲点勾选入口并被解析规则正确识别；当影子晚于用户作答到达时，应在落盘前合并确认一次；且相关 `FORK-NOTES.md` 已同步声明边界。

---

## 六、风险与约束

### 关键约束（已确认）

1. **旧脚本路径平滑过渡**：`state-db.py`、`state-check.py`、`harness-check.py` 本体迁入对应 skill 的 `scripts/` 后，仓根 `scripts/` 暂留极薄兼容转发脚本，不立即物理删除旧入口。
2. **本仓计数防线不断档**：`state-check.py` 剥离本仓 7 文件家族计数检查后，须迁回仓根脚本（如重新激活 `scripts/audit-check.py` 中既有 `check_counts()`），守住 [OD-30](../../../docs/OPEN-DECISIONS.md) 单源防线。
3. **脱敏门禁与既有钩子红线（单向门）**：`git hooks` 仅承担提交/推送前的机械拦截，绝不替代 [OD-1](../../../docs/OPEN-DECISIONS.md) 的人工语义复审与脱敏报告；安装底线钩子严禁裸覆写 `.git/hooks/*` 或无警告设置 `core.hooksPath`（防静默跳过既有 `.git/hooks/commit-msg`）。
4. **不可破坏历史保史红线（单向门）**：清理 `skills/` 下 6 个残留 `docs/` 文件时，4 份历史归档问卷原文（守 ADR-0031）与 2 份设计史料（`VISION.md`、`hld_v1.md`）必须在本仓迁入归档/历史留痕，绝不销毁或进 `waste/`；只清除 4 个全局宿主目录的副本。
5. **存量 `.claude/` 兼容**：新项目默认落 `./harness/`，对已有 `.claude/feature_list.json` 的老项目（含本仓）保持向后兼容读。
6. **四宿主实时同步 + 英文镜像双轨节奏（W01 Q5-D）**：`skills-sync-check.py`（4 宿主同步）每次改 `skills/` 必硬卡 0 违规；`en/` 英文镜像允许在批次 1–2 连续翻修全部 11 个 `SKILL.md` 的功能分支期间暂缓，至批次 2 定型、合并主干或对外 push 前一次性完整回译并跑绿 `i18n-check.py`（免除双倍翻译返工）。
7. **既有契约同步注记**：实施批次 1 时同步做好 `host-bootstrap` L1 契约与 ADR-0030 的修订衔接。
8. **下放至 L1/L2 细化的候选技术细节（承 W01 Q4-A 裁决）**：薄转发迁移提示走 `stderr` 与退役时间窗、`long-running-agent` 迁 `./harness/` 联动三脚本 `.claude/feature_list.json` 硬编码、放行 `-shadow.md` 同步改 `HARNESS-RULES.md`、历史 ADR-0030/旧 L1 仅加指针不篡改正文、选靶多模块与 OD-36 N=1 边界、验收防伪可测细则——将在 L1/L2 逐项确认落地，不在 L0 写肿。

### 主要风险与降级对策

1. **本仓 `CONTEXT`/`OD` 迁移与双入口合并的大范围断链风险（承 W01 Q3-A；grill-W01 R6 单向门边界显式声明）**：本仓大量文档、`en/` 英文镜像、`i18n-check.py` 白名单、`state.json` 实体与工具入口均引用 `docs/CONTEXT.md`、`docs/OPEN-DECISIONS.md` 与 `CLAUDE.md`/`AGENTS.md`。对策：在 L1/L2 实施「五面原子迁移 + 全仓活文档 0 断链门禁」；**单向门接受边界**：`harness/questionnaires/archive/` 下历史归档问卷保持只读不改（断链检查明确豁免），对已公开外部 URL 变更则在 `OD-25` 收口段、根 `CHANGELOG.md` 迁移说明与 `README.md` 显式公告「2026-12 起由 `docs/` 迁至 `harness/`」。
2. **三宿主全局入口文档共链同一物理文件冲突（W01 影子盲点 1，留待 L1 拍板）**：本机实测 `~/.zcode/AGENTS.md` 与 `~/.gemini/GEMINI.md` 均软链指向 `~/.claude/CLAUDE.md`（仅 `~/.codex/AGENTS.md` 独立）。若写单宿主专属 `hb` 围栏会互相覆盖，L1 必须拍板「保留软链改多宿主精简映射表」或「拆软链并抽离共享规则」。
3. **弱模型工具调用退化风险**：采用运行时抽象语义 + 全局 `hb` 围栏速查后，弱模型可能偶发未调用结构化弹窗工具而退回编号纯文本列表。对策：明定编号纯文本列表为合法降级，在批次 4 实战中观察记录。
4. **原生 Agent Hooks 实效不确定风险（未验证假设 H2）**：本机仅实测过 ZCode hooks 且 runner 未生效，其他工具尚未实测。对策：所有硬底线全部下沉到全工具通用的 `git hooks` + 独立 CLI，原生 Agent Hooks 绝不作为闭环前提。
5. **业务仓靶标未定与前置实测依赖风险（未验证假设 H1）**：批次 3–4 高度依赖前置实测结果。对策：按 W01 Q5-D 将 L2 拆为两份，批次 3–4 设前置实测闸门，避免纸面返工。

---

## 七、L0 自检节（五信号核对）

- [x] ① **多模块 / 多子系统**：命中——横跨 11 个 skill、3 个通用 Python 脚本、宿主矩阵模板、git hooks、本仓目录/入口迁移与问卷影子交互。
- [x] ② **外部依赖 ≥ 2 类**：命中——涉及 4 款异构 AI 宿主环境、Git 钩子机制、SQLite 状态存储与真实业务仓构建测试工具链。
- [x] ③ **跨会话实现（需 `feature_list`）**：命中——四批次改造跨多个会话周期，需可追踪的增量交付。
- [x] ④ **验收含性能 / 安全门槛**：命中——含脱敏防泄露（OD-1）、四宿主同步零违规（铁律 8）、不可破坏保史（ADR-0031）与上下文字符预算硬上限。
- [ ] ⑤ AI 判定构造细节不足以直接实现：（前四项均已强命中，增层理由已充分）。

→ **L0 自检结论**：命中 4 项硬信号，确认增层；采用 **L0 + L1 + 两份 L2（`L2-build-batch1-2` 先定稿执行，`L2-build-batch3-4` 设批次间实测闸门后定稿）** 多文件形态（W01 Q5-D 裁定）。
