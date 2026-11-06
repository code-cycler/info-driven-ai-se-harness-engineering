# 外部基准调研笔记(external-benchmark)

> 来源:design-questionnaire 轻量管道(feature-external-benchmark),2026-11-05。三线并行 subagent 广扫(工具生态/规则治理/方法论观点,共 47 条)+ 主 agent 6 源精选核实(铁律 5)。
> 用途:W00(`harness/questionnaires/feature-external-benchmark-L0-vision-w00.md`)出题依据;后续「同构互证」「反方边界」两节编排待 W00 批量区确认后补(#B8/#B9)。
> 时效基准:2026-11-05;AI 编码领域变化快,引用时注意各条日期。

## 一、A 线:开源 spec-driven / harness 工具生态(15 条)

1. **github/spec-kit** | https://github.com/github/spec-kit | GitHub 官方 SDD 工具包(MIT,~147k stars) | 流程 `/speckit-constitution`(一次性项目宪法,人写)→ specify → plan → tasks → implement → converge,每阶段人工审查;产物落 `.specify/`(含 memory 子目录);assess 扩展:intake→research→define→shape→decide 产 `.specify/assessments/<slug>/decision.md`,结局三值 **go/needs-clarification/kill**(kill 亦有效结果,"Stopping with a documented reason is also a useful outcome");bug 扩展 verdict 三值 verified/partial/failed | 〔已核实 README〕对照:本项目层闸门同构但无显式 kill 出口
2. **Fission-AI/OpenSpec** | https://github.com/Fission-AI/OpenSpec (~74k stars) | 轻量 SDD:双层目录 `openspec/specs/`(当前事实源,SHALL/WHEN/THEN)vs `openspec/changes/`(变更一夹:proposal+delta+design+tasks);四阶段 explore→propose→apply→archive,**archive 时 delta 机械合并回主 spec + 日期前缀留痕**;Stores(beta)规划仓与代码仓分离 | 对照:归档即合并 vs 本项目问卷归档靠纪律+三条件升格人搬运
3. **bmad-code-org/BMAD-METHOD** | https://github.com/bmad-code-org/BMAD-METHOD | 角色化 agent 流水线(Analyst/PM/Architect persona);两阶段 Agentic Planning(质量门)→ Context-Engineered Development;**按 work 规模分轨**(Quick Flow→Enterprise 多档) | 对照:规模分轨成档 vs 本项目路由分级无量化判据
4. **obra/superpowers** | https://github.com/obra/superpowers (~40k stars) | skill 形态方法论:强制顺序 brainstorm→git worktree→写计划→TDD→subagent code review;技能按情境自动激活;v4.3 skill graph「拦截冲动」(agent 想跳进 plan mode 时重定向结构化流程) | 对照:实现期硬闸门(TDD+worktree)本项目未覆盖
5. **gsd-build/get-shit-done**(→open-gsd/gsd-core) | https://github.com/open-gsd/gsd-core | 元提示/上下文工程系统,主打 context rot 对抗:工作拆进隔离 subagent 新鲜上下文;13+ runtime 无关;`/gsd:quick` 小任务旁路;原仓 2026-06-26 归档(生命周期风险信号)
6. **buildermethods/agent-os** | https://github.com/buildermethods/agent-os | 四阶段:**Discover Standards(从既有代码库反提惯例成文)**→Deploy(智能注入)→Shape Spec→Index(可检索);栈中立 | 对照:从代码向上收 vs 本项目治理文档向下推
7. **Amazon Kiro** | https://kiro.dev/docs/specs (商业 IDE) | 每 feature 三件套 requirements.md(**EARS 结构化验收句式**)+design+tasks;steering 文件承载项目标准;agent hooks 事件驱动自动化;三阶段强制 HITL 确认
8. **eyaltoledano/claude-task-master** | https://github.com/eyaltoledano/claude-task-master | PRD→依赖 DAG 任务链,依赖未完成不能开工;任务状态机;MCP server 形态 | 对照:依赖强制执行 vs 本项目 project-state 文档层约定
9. **MrLesk/Backlog.md** | https://github.com/MrLesk/Backlog.md | 零配置 CLI,状态=可寻址 md 实体+CLI/MCP 原语,人机共读写,随 git 留痕
10. **Aider conventions** | https://aider.chat/docs/usage/conventions.html | `/read` 显式按会话挂载惯例文件(与自动发现相反的粒度控制)
11. **BloopAI/vibe-kanban** | https://github.com/BloopAI/vibe-kanban | 并行编排多 agent 于隔离 worktree,人审 diff(注意:有来源称 bloop 2026 关闭,采用需核实)
12. **hesreallyhim/awesome-claude-code** | https://github.com/hesreallyhim/awesome-claude-code (~57k) | 生态最大策展清单,分发渠道参照
13. **engineering4ai/awesome-spec-driven-development** | https://github.com/engineering4ai/awesome-spec-driven-development | SDD 专列,方法论开源可获分发位
14. **flatlogic/awesome-ai-software-development-agents** | https://github.com/flatlogic/awesome-ai-software-development-agents | 按「替代人类职责」组织(与 SDD 清单互补视角)
15. **Blink.new**(商业,附列) | https://blink.new/blog/spec-driven-development-ai | 闭源商业体,仅生态参照

## 二、B 线:agent 规则/治理生态(16 条)

1. **AGENTS.md 开放标准** | https://agents.md/ | Linux 基金会 AAIF 治理;纯 Markdown,根目录+子目录嵌套(最近优先);聊天指令>文件;20+ 工具采纳,6 万+ 项目 | 对照:本项目主锚承载 delegation 协议=超集但不可移植(挂账 c 相关)
2. **OpenAI「Harness engineering」(同名方法论)** | https://openai.com/index/harness-engineering/ | 5 个月零手写代码/百万行实证:① AGENTS.md ~100 行当**目录**("we treat it as the table of contents"),结构化 docs/ 为 system of record;② **custom linters+结构测试机械强制**架构分层,错误消息注入修复指引;③ 「文档园艺」agent 定期保鲜开修复 PR,后台 Codex 任务扫 AI slop 开重构 PR;④ 上下文纪律:不在 repo 的信息对 agent 不存在。边界:作者明言全流程自治 "should not be assumed to generalize" | 〔已核实全文〕
3. **Claude Code 官方记忆/规则体系** | https://code.claude.com/docs/en/memory | 四层层级;AGENTS.md 兼容双读(默认无 CLAUDE.md 才读,`/config` 可改);auto memory 前 200 行;**`.claude/rules/` YAML paths 路径作用域按需加载;`/doctor prompt-audit` 自动审计多文件矛盾指令**;官方明言「CLAUDE.md 是上下文非强制,强制要靠 hooks」
4. **Agent Skills 开放标准** | https://agentskills.io/ + https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation | SKILL.md 开放格式(Anthropic 发起→AAIF 中立治理);**三阶段渐进披露**(name+description→全文→按需脚本);跨产品复用
5. **Anthropic《Effective context engineering》** | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents | context rot:「最小高信号 token 集」;长任务三技术 compaction/结构化笔记/子代理;just-in-time 检索+渐进披露
6. **Claude Code 权限模式治理** | https://code.claude.com/docs/en/permissions | 六模式(manual→bypassPermissions)+allow/deny 白名单+hooks 审批(与 delegation.md 同构);已知缺口:plan 模式 allowlist 仍可执行危险命令(GitHub issue #2058)
7. **obra/superpowers**(见 A4,双线收录) | skill 生命周期化+skill graph 拦截冲动
8. **HumanLayer ACE-FCA** | https://github.com/humanlayer/advanced-context-engineering-for-coding-agents | research→plan→implement 每阶段 fresh context;30 万行棕地 7 周实证;重投资前期 spec 而非长会话 vibe coding
9. **Cursor rules 生态** | https://cursor.com/docs/context/rules | frontmatter 四类型(alwaysApply/globs/description/manual);规则 ≤500 行;Team→Project→User 优先级;原生支持嵌套 AGENTS.md
10. **ADR 复兴+工具链** | https://rickpollick.com/blog/adr-comeback-anchoring-agentic-engineering-teams ; https://www.andrewconnell.com/articles/architecture-decision-records-ai-agents ; adr-tools: https://github.com/npryce/adr-tools ; MADR: https://github.com/adr/madr | ADR=AI 可继承决策记忆,过期 ADR 反成风险源;**agent 干完活自动补写 ADR 草稿→人批准**;ADR 过期检测缺位
11. **verifier 强制独立性** | https://www.mindstudio.ai/blog/ai-agent-evaluators-verifiers-separate-grading ; https://medium.com/workday-engineering/two-ais-agreeing-doesnt-make-them-right-1d585f3f8223 | generator/grader 架构分离;多模型一致≠正确;独立须「**异模型、异 brief、确定性检查**」至少其一;Anthropic evaluator-optimizer 模式
12. **Anthropic 多 agent 研究系统** | https://www.anthropic.com/engineering/multi-agent-research-system | orchestrator-worker fan-out 3–5 subagent;**token 经济 ~4×,需按任务价值选择**(何时值得 fan-out 无本项目决策规则)
13. **memory tool + context editing** | https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool | 文件式记忆目录跨会话;context editing 自动清陈旧工具结果;先存档再清理
14. **Gemini CLI GEMINI.md 分层** | https://geminicli.com/docs/cli/gemini-md | 全局→项目→子目录拼接;`/memory show` 检视实际载入(本项目缺「检视实际载入规则集」等价物)
15. **CLAUDE.md 社区最佳实践+团队 memory 案例** | https://www.buildcamp.io/guides/the-ultimate-guide-to-claudemd ; https://www.teamretro.com/blog/claude-md-for-teams | 根文件 <200–300 行每行挣得其位置;强制靠 hooks 不靠 prose;TeamRetro:5 人 444 条 memory 投票收敛 32 条共享规则(**收割→投票→升格**流水线)
16. **生态索引+solo 治理讨论** | awesome-claude-skills: https://github.com/ComposioHQ/awesome-claude-skills ;SIG solo HITL: https://www.softwareimprovementgroup.com/blog/agentic-ai-works-best-with-human-in-the-loop ;Dataiku HITL: https://www.dataiku.com/blog/human-in-the-loop-ai-agents ;反方「HITL 不是治理策略」: https://arxiv.org/html/2608.23642v1 | 社区对事后人审充分性有争论

## 三、C 线:方法论观点/讨论(16 条,含反方)

1. **Böckeler《Understanding SDD: Kiro, Spec-Kit, Tessl》** | https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html | 2025-10-15 | spec 三档:**spec-first / spec-anchored / spec-as-source**;Kiro 修小 bug→4 story+16 验收="sledgehammer to crack a nut";主张 "An effective SDD tool would at the very least have to provide flexibility for a few different core workflows, for different sizes and types of changes.";Verschlimmbesserung 之问 | 〔已核实全文〕
2. **ETH Zurich《Evaluating AGENTS.md》** | https://arxiv.org/html/2602.11988v1 | 2026-02 | **AGENTbench 138 真实 issue**:LLM 生成上下文文件使成功率降 0.5–3%、推理成本 +20–23%;**手写文件平均 +4% 正面**;根因=不必要额外要求+冗余(非不服从:"the absence of improvements is not due to a lack of instruction-following");移除既有文档后 LLM 生成文件反 +2.7%;建议手写只含最小必要要求 | 〔已核实,根因表述修正〕
3. **HumanLayer《Advanced Context Engineering》** | https://www.humanlayer.dev/blog/advanced-context-engineering | 2025-08-29 | 频繁有意压缩至 40–60%;每相新 agent 上下文;**审查点放研究/计划文档(最高杠杆)**:"A bad line of a plan could lead to hundreds of bad lines of code" | 强印证问卷驱动
4. **GitHub Blog《How to write a great agents.md》(2500+ 仓)** | https://github.blog/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories | 2025-11-19 | 有效文件是**专家非通才**("Most agent files fail because they're too vague");**✅always do/⚠️ask first/🚫never do 三层边界**;迭代成长:"Start simple. Test it. Add detail when your agent makes mistakes." | 〔已核实全文〕
5. **METR RCT** | https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ (arXiv:2507.09089) | 2025-07-10 | 16 名资深开源维护者 RCT:**用 AI 慢 19%**;事前预期 +24%,事后自估 +20%——感知与实测反向 | 〔已核实;**2026-02 官方更新提示结果过时**(early-2025 模型),引用须带时效边界〕
6. **Anthropic《Effective harnesses for long-running agents》** | https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents | 2025-11-26 | 长程一致性不靠上下文压缩,靠 harness 双件套:初始化 agent 建脚手架+每 session 一个 feature 收尾干净;进度工件 **JSON 优于 markdown**(模型更少篡改);init 脚本反馈回路 | 本项目 feature_list.json+progress.txt 双轨同构印证
7. **Addy Osmani《My LLM coding workflow going into 2026》** | https://addyosmani.com/blog/ai-coding-workflow/ | 2026-01-04 | spec-first;waterfall in 15 minutes;**"never to blindly trust an LLM's output"**;AI-augmented 而非 AI-automated;人是 director
8. **Simon Willison《Writing about Agentic Engineering Patterns》** | https://simonwillison.net/2026/Feb/23/agentic-engineering-patterns/ | 2026-02-23 | 345+ 篇收拢成结构化指南;agentic engineering=人读并把关代码;坚持人写不发布 AI 代笔(与本项目「AI 落盘人签收」镜像)
9. **Armin Ronacher《Agent Design Is Still Hard》** | https://lucumr.pocoo.org/2025/11/21/agents-are-hard/ | 2025-11-21 | SDK 高层抽象崩塌;**失败任务隔离进 subagent,成功与经验回流主上下文**;evals 无现成解;"build an agent that doesn't have dead ends"
10. **Steve Yegge《Revenge of the Junior Developer》+Latent Space 访谈** | https://sourcegraph.com/blog/revenge-of-the-junior-developer ; https://latent.space/p/steve-yegge-vibe-coding-manifesto | 2025-03/12 | "agent babysitting";主张弱化 spec/流程快迭代——本项目立场最直接的对立框架(反极)
11. **Karpathy(Dwarkesh 访谈)** | https://news.ycombinator.com/item?id=45619329 | 2025-10 | agent 自主还差十年量级;**验证是瓶颈,人留在回路限制自主性上限是理性设计** | 印证决策分级时间尺度
12. **Thorsten Ball《How to Build an Agent》** | https://ampcode.com/notes/how-to-build-an-agent | 2025-04-15 | 400 行 Go+三工具;"It's an LLM, a loop, and enough tokens" | 复杂度基线:harness 价值在治理层非机制复杂度
13. **HN:Understanding SDD 讨论** | https://news.ycombinator.com/item?id=45610996 | 2025-10 | "current implementations are trash because they hand off markdown files to an agent"——spec 当一次性投喂 vs 持续治理对象 | 本项目 ADR/OD 链恰是社区指出的缺口解法
14. **MIT Sloan《Avoid Rubber-Stamping Recommendations》** | https://sloanreview.mit.edu/article/ai-explainability-how-to-avoid-rubber-stamping-recommendations | 2025-06 | 不理解局限→默认走批准路径;**「必须能复述理由才可批准」的可解释性门槛** | 直接支撑防橡皮图章设防设计
15. **HN:AGENTS.md 开放格式讨论** | https://news.ycombinator.com/item?id=44957443 | 2025-08 | 规则文件须高度策展;膨胀烧 token;漂移/过时/维护开销、谁 lint 规则文件无定论 | 「谁来 lint 方法论」之问
16. **Ronacher《Agentic Coding Things That Didn't Work》** | https://lucumr.pocoo.org/2025/7/30/things-that-didnt-work/ | 2025-07-30 | 过度规划文件/塞过多上下文失效;**重流程不如实时对话纠偏** | 反方:直接质疑重工件路线

## 四、6 源核实记录(2026-11-05,主 agent WebFetch)

| 源 | 结果 | 关键修正/边界 |
|---|---|---|
| OpenAI harness engineering | ✅ 三机制全核实(100 行地图/linter 机械强制/文档园艺) | 作者明言全流程自治 "should not be assumed to generalize" |
| ETH arXiv 2602.11988 | ✅ 数字全核实(-0.5–3%/+20–23%) | **根因修正**:非「过度服从」而是「额外要求+冗余」;手写 +4% 正面;移除文档后 LLM 生成反 +2.7% |
| Böckeler SDD 三工具 | ✅ 三档/大锤实测/灵活工作流主张全核实 | — |
| GitHub Blog 2500 仓 | ✅ 专家论/三层边界/迭代成长全核实 | — |
| spec-kit README | ✅ 宪法/四阶段/assess 三值化全核实 | kill 亦有效结果:原文 "Stopping with a documented reason is also a useful outcome" |
| METR RCT | ✅ 三数字全核实(-19%/+24% 预期/+20% 自估) | **2026-02 官方更新提示结果过时**,引用带时效边界;作者限定不推广到其他场景 |

## 五、同构互证(2026-11-07 W00 #B8 整包采纳编排;标注:阐述性借用、非因果证明——五组外部做法与本项目既有机制方向相同,互为设计依据参照,不构成有效性验证)

| 外部做法 | 本项目对应物 | 同构点 |
|---|---|---|
| HumanLayer「审查点放研究/计划文档(最高杠杆):A bad line of a plan could lead to hundreds of bad lines of code」 | 问卷驱动设计(决策前置到 L0/L1,人审计划不逐行审代码) | 人的注意力投在最高杠杆层 |
| GitHub 2500 仓「✅always do / ⚠️ask first / 🚫never do 三层边界」 | 决策分级四级标签 + delegation.md 白名单/禁区 | 边界成层,自主与问人显式分档 |
| Anthropic 长程 harness「进度工件 JSON 优于 markdown(模型更少篡改)+ init 脚本反馈回路」 | feature_list.json + claude-progress.txt 双轨(long-running-agent) | 跨会话状态以机器可读工件承载 |
| verifier 独立性「generator/grader 架构分离」(Anthropic evaluator-optimizer) | 影子第二意见机制(F078,去倾向化+零主会话上下文) | 第二意见与出题方结构性隔离 |
| Karpathy「验证是十年级瓶颈,人留在回路限制自主性上限是理性设计」 | 「AI 不替人决策」铁律 + 判断权永不下放 | 验证成熟前人的决策点是理性设计非保守惯性 |

## 六、反方边界(2026-11-07 W00 #B9 整包采纳编排;方法论适用边界注记——反方素材缺席的方法论档案在证据纪律上不及格)

- **Ronacher「重流程不如实时对话纠偏」**(Things That Didn't Work,2025-07-30):过度规划文件、塞过多上下文失效——直接质疑重工件路线。边界:适用「高频对话可纠偏」的场景;本项目 (a)(b) 盲区分工是部分回应(问卷捕获 (a) 类知道没写,grill 对话捕获 (b) 类隐含假设),批量决策与单点深钻分轨即为此设计。
- **ETH RCT 冗余负收益**(2026-02,已核实):LLM 生成上下文文件 -0.5–3%/+20–23%,根因=额外要求+冗余。边界:负收益结论限于 LLM 生成文件(手写最小必要 +4% 正面);对号入座的风险=治理文件若 AI 起草后人未实质审,或体量只增不减(OD-29/ADR-0031 退役机制即对策)。
- **Yegge 反极**(agent babysitting/弱化 spec 快迭代):本项目「AI 不替人决策」立场的对立框架;价值=提醒存在另一端设计点,本项目差异化主张(OD-6)应能回答「为什么不走到那一端」。
- **Böckeler Verschlimmbesserung 之问**(2025-10-15):流程严密化是否反而把事情变糟——体量分轨(#A2)与轻量管道提议机制即对策。
