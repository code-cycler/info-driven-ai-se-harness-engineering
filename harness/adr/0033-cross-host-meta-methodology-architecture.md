# ADR-0033: 跨工具元方法架构——抽象意图、自包含打包、预算门禁与双层护栏

- 状态:accepted(2026-12-06,grill-with-docs 跨工具元方法九题深钻 Q1–Q9 人显式裁决)
- 决策日期:2026-12-06

## 背景

本项目目标已明确扩展为**兼容多款 AI 编码工具（Claude Code / ZCode / Codex / Antigravity 等）的通用项目元方法**。2026-12-06 对全仓 11 个 skill、校验脚本与治理档案做了一次代码级实测诊断，发现当前存在四类结构性缺口：

1. **多工具兼容停留在「装得上」，尚未做到「跑得通」**：分发文件内仍硬编码大量单一宿主机制（`AskUserQuestion` 31 处横跨 9 个 skill、`CLAUDE.md` 24 处、`claude-progress` 11 处、`/compact` 3 处、`SendMessage` 2 处）；[state-db.py](../../scripts/state-db.py) 与 [state-check.py](../../scripts/state-check.py) 把状态投影载体写死为 `CLAUDE.md`；通用脚本留在仓库根 `scripts/` 而非随 skill 打包，落装到 `~/.agents/skills/`、`~/.claude/skills/` 等全局目录后跨项目不可独立运行；且 `skills/` 内存在 `../../../harness/` 断链与开发期残留 `docs/`。
2. **常驻上下文税偏重且 ADR-0023 精简纪律回弹**：11 个 skill 仅 YAML `description` 合计达 5,577 字符，单个 `design-questionnaire/SKILL.md` 涨至 21.9 KB，正文再次混入日期、feature 代号与事故叙事；本仓专属逻辑（家族计数检查、固定 `role` 枚举、`STATUS-LOG` 强塞项）渗漏进通用 skill 与脚本，导致小型下游项目负担过重。
3. **确定性门禁缺跨工具底座**：各宿主原生 Agent Hooks 协议与可用性碎片化（ZCode 曾实测 runner 未生效），单靠某家工具的 hooks 无法跨工具复用。
4. **对象层（真实业务代码仓）与多宿主实战薄弱**：缺少存量老项目的源码反提入口；派生视图 [PROJECT-OVERVIEW.md](../../PROJECT-OVERVIEW.md) 靠手工刷新已滞后 40 天；实现期缺少面向代码项目的客观验证证据条款，且尚未在真实业务代码仓做 ≥2 宿主的端到端实战闭环（[OD-2](../OPEN-DECISIONS.md) 仍停留在安装验证阶段）。

## 决策

围绕四条主线（Q1–Q9），确立跨工具元方法的九项架构锚点：

1. **抽象意图 + 宿主薄适配层（Q1）**：将本仓库执行体从「依赖 Claude Code 专有机制」升级为「宿主无关的核心规则 + 薄适配层」。
2. **运行时抽象语义 + 入口围栏微提示，零编译保软链（Q2）**：分发版 `SKILL.md` 在所有宿主侧保持逐字节一致（守护铁律 8 与软链直连，不引入构建编译链）。正文去掉工具专有名词，改写为能力意图与缺该能力时的降级路径（如「调用宿主结构化提问工具；无则用编号纯文本列出选项并附逃生舱」）；各宿主工具名映射在落装时以 3–5 行原语速查注入该宿主全局 `hb` 围栏；校验与状态脚本改为自动探测或按配置读取项目入口文档，不再写死 `CLAUDE.md`。
3. **宿主信息「动静二分」（Q3，局部修订 ADR-0030）**：修正 [ADR-0030](0030-host-bootstrap-skill-family-eleventh.md)「种子矩阵完全不存能力信息」的切分——工具固有的**静态原语映射**（交互提问工具、子代理/并行原语、入口文档名、skills 路径）归 `host-bootstrap` 的 [HOST-MATRIX.json](../../skills/host-bootstrap/HOST-MATRIX.json)，由其在落装/体检时写入对应宿主全局 `hb` 围栏；依赖本机版本实测的**动态实效探测**（如本机当前版本 hooks runner 是否真生效）仍归 `project-state` 的 `state.json`；`design-questionnaire` 专注项目业务设计，不承担宿主适配职责。
4. **对齐 `agentskills.io` 自包含包模型（Q4）**：跨项目可复用的通用脚本（`state-db.py`、`state-check.py` 通用版、`harness-check.py`）内聚进对应 skill 的 `scripts/` 子目录，并彻底剥离本仓专属逻辑（本仓家族计数检查、固定 `role` 枚举、写死 `CLAUDE.md`）；本仓专有脚本（`desensitize.py`、`skills-sync-check.py`、`i18n-check.py`、`audit-check.py` 等）留在仓根 `scripts/`。同步清理 `skills/` 下的 `../../../` 相对断链与开发期残留 `docs/`，`skills-sync-check.py` 排除 `__pycache__`。此决定同时印证 [OD-8](../OPEN-DECISIONS.md) 4 份问卷引擎独立持有的分发价值。
5. **机械预算门禁 + 三层渐进披露（Q5，强化落地 ADR-0023 / ADR-0024）**：把精简纪律从「文字约定」升级为「校验脚本硬检查」——`frontmatter description` 设字数上限（目标单条 ≤250 字，只写用途与触发词，禁塞 ADR 编号与链接）；分发版 `SKILL.md` 正文禁写日期、feature 编号、历史事故叙事与仓库父路径链接，出处与教训一律归仅项目侧的 `CHANGELOG.md` / `DESIGN.md`，细节按需拆入参考文件。
6. **项目级三档治理声明 + 存在性兜底（Q6）**：在下游项目入口文档（如 `AGENTS.md` 的项目级 `hb` 围栏）用一行声明治理档位：**轻量 / 标准 / 严格**（未声明时按文件存在性推演兜底）。全家族 skill 据此自动伸缩（例如轻量/标准项目不强塞 `STATUS-LOG`、`skill CHANGELOG` 与状态机），解决「全局装全量 skill，同时维护小脚本仓与大工程仓」的冲突。
7. **双层确定性门禁（Q7）**：面向多工具的「hook 轨」采用分层承载——**底线层**下沉到全工具共享的 `git hooks`（`pre-commit` / `pre-push`）+ 独立 CLI 校验器，强跑脱敏、断言与测试；**可选增强层**由宿主原生 Agent Hooks 承担，负责会话中途实时拦截（如拦 `--no-verify`、禁区写入、Stop 收口提醒）。
8. **不增新 skill、不造活文档层；补棕地源码反提 + 合并刷新派生视图（Q8）**：守住家族规模（不新增第 12 个 skill），不另建 `current/` 活规范目录以免新增一层漂移债；把「棕地源码反提（扫描源码抽取现状架构、构建/测试命令、已有惯例与最小术语表）」作为老项目接入前置步骤并入现有流程；坚持代码即真相，在 feature 合并时自动提醒/触发刷新 `PROJECT-OVERVIEW.md` 与 `CONTEXT.md`。
9. **实现期最小客观锚 + 真实业务仓跨宿主实战（Q9）**：将 `long-running-agent` 默认落盘路径从 `.claude/` 迁至 `harness/` 时，同步补齐最小客观证据条款（真实构建/测试命令与退出码记录、禁止篡改断言凑通过）；随后选一个真实业务代码仓，在至少 2 个不同宿主（如 Claude Code + Antigravity / Codex）跑通完整闭环以验证多工具与跨模型可用性，暂不单独建设合成样本评测集。

## 替代方案(被否决)

- **源模板 + 构建脚本编译多宿主专版（Q2 否决）**：虽可为每个宿主生成精确工具名，但破坏本仓「无构建链 / 软链直连 / N 侧逐字节一致」的核心简洁性，增加长期同步维护面。
- **纯最大公约数文件交互（Q1 否决）**：放弃调用 Claude Code / Antigravity 等原生结构化提问与子代理能力，换取移植性但显著牺牲高频交互体验。
- **全收归 `host-bootstrap` 或全留给 `project-state`（Q3 否决）**：全收归会拆掉 `state.json` 既有架构；全留给 `project-state` 会破坏「最小 5 件套起步无需装状态机」的轻量承诺。
- **脚本留仓根跨仓调用 / 独立安装 CLI 工具包（Q4 否决）**：跨仓路径强依赖本机保留本仓 clone、无法独立分发；独立 CLI 引入包安装与版本管理门槛。
- **仅靠人工清理不设机械预算（Q5 否决）**：ADR-0023 落地三个月后的实测回弹已证明纯散文纪律无法对抗迭代期自然膨胀。
- **纯隐式探测或按项目局部安装（Q6 否决）**：纯隐式探测在绿地小项目里无法区分「刻意轻量」与「尚未建齐」；局部安装显著抬高多项目升级成本。
- **单靠宿主原生 Agent Hooks 或彻底放弃原生 Hooks（Q7 否决）**：前者受制于各家宿主协议碎片化，后者管不到会话中途的违规写入与 `--no-verify`。
- **新增第 12 个 skill 或引入 `current/` 活文档层（Q8 否决）**：会扩大常驻上下文税、触发职责重叠风险（OD-22）并制造新的文档漂移面。
- **自建多宿主玩具评测集或彻底退出实现期验证（Q9 否决）**：玩具评测集在个人维护尺度下易成新维护债；完全放弃实现期客观证据则失去在代码项目打破「AI 自评自指」的最强锚点。

## 后果

- (+) 本方法论从「Claude Code 绑定的文档治理仓」真正转向「可独立分发、跨宿主运行的通用项目元方法」，并与 `agentskills.io` 包形态兼容。
- (+) [ADR-0023](0023-skill-md-layered-slimming.md) 的上下文瘦身获得机械门禁保障，降低多模型环境下的注意力漂移与常驻 token 税。
- (+) 确定性门禁依托 `git hooks` + 独立 CLI，实现一次编写、Claude Code / ZCode / Codex / Antigravity 全工具生效。
- (−) 存量 11 个 skill 正文、通用脚本路径与同步校验规则需要分批迁移改造（按四批次排入 [TODO.md](../../TODO.md)，不一次性硬改）。
- (−) 依赖运行时抽象语义 + `hb` 围栏速查时，弱模型仍可能偶发未调用结构化弹窗工具而退回纯文本——须在批次 4 的跨宿主真实项目实战中观察校准。
- (−) 本 ADR 局部修订 [ADR-0030](0030-host-bootstrap-skill-family-eleventh.md) 决策 2–3（矩阵不再禁止静态原语映射），后续改造 `host-bootstrap` 时需同步更新其 L1 契约与 `HOST-MATRIX.json` schema。

## 关联

- 来源:2026-12-06 `/grill-with-docs` 绑库深钻（九题 Q1–Q9 决策树 + Q10 落盘裁决）。
- 修订/延续:[ADR-0030](0030-host-bootstrap-skill-family-eleventh.md)（局部修订「静态原语 vs 动态探测」边界）、[ADR-0023](0023-skill-md-layered-slimming.md) / [ADR-0024](0024-governance-history-split-dual-form.md)（补机械预算门禁防回弹）。
- 相关:[OD-2](../OPEN-DECISIONS.md)（多工具迁移实证路线与关闭路径）、[OD-8](../OPEN-DECISIONS.md)（独立包印证副本价值）、[OD-19](../OPEN-DECISIONS.md)（实现期外部客观真值源）、[OD-22](../OPEN-DECISIONS.md)（守住家族规模不扩第 12 个 skill）、[CONTEXT.md](../CONTEXT.md)（定位修订与新增术语）、[TODO.md](../../TODO.md)（四批次改造路线图）。
- **P2 迁移执行注记(2026-12-08)**:随 `docs/{CONTEXT,OPEN-DECISIONS}.md` 迁入 `harness/` 与入口单源合并至 `AGENTS.md`,对中英正典内受影响相对路径完成纯路径字符机械替换(零语义变更),并明示 `harness/questionnaires/archive/` 历史归档问卷保持只读豁免。
