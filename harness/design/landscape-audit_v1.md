# 外部同类项目比对报告 v1

> **性质**:一次性全局对标调研报告(AI 产出,2026-11-01 会话完成;外部信息为当日检索快照,star 数等会漂移)。
> **落盘依据**:[HARNESS-RULES.md 第一节](../../skills/doctor-harness/HARNESS-RULES.md)判定句——全局性、非 feature 级设计,裸放 `design/` 根(先例 `methodology-audit_v1.md`)。
> **用途**:支撑 README「为什么是这个(差异化)」节与 [OD-6](../../docs/OPEN-DECISIONS.md)(差异化定位待市场验证);非 canonical,方法论冲突时以方法论三件套为准。
> **方法**:web 检索定位同类项目 → 抓取各项目 README / 官方文档核对 → 按维度比较;外部事实均核对原文,未核对处已标注。

---

## 一、比较基准:本仓库画像

**info-driven-ai-se-harness-engineering** = 面向个人开发者的 AI native 开发**方法论文章**(双支柱:以信息为核心 × AI × 软件工程纪律)+ **10 个可直接运行的 Claude Code skill**(design-Q → grill-Q → dogfood → long-running → retro-Q 五环节闭环 + 6 个横切)。核心机制:批量问卷式人机对齐、8 维对抗压测、ADR / OPEN-DECISIONS / CONTEXT 决策留痕、默认少放权且放权可审计。

## 二、相似项目地图

| 项目 | 规模(2026-11-01 快照) | 形态 | 受众 | 核心交互形态 |
|---|---|---|---|---|
| [GitHub Spec Kit](https://github.com/github/spec-kit) | ~144.5k★ | CLI + 模板 + 斜杠命令 | 个人 + 团队 | 串行命令,逐步人审 |
| [BMAD-METHOD](https://github.com/bmad-code-org/bmad-method) | ~54.8k★ | 多 agent 编排框架 | solo / 小团队 | 多角色 agent 模拟敏捷团队 |
| [SuperClaude Framework](https://github.com/SuperClaude-Org/SuperClaude_Framework) | ~23.9k★ | Claude Code 配置框架 | Claude Code 重度用户 | 30 命令 + 20 agents + 7 modes |
| [Anthropic AI-Native SDLC Playbook](https://claude.com/blog/the-ai-native-sdlc-playbook) | 官方博客 | 纯方法论(无执行体) | 企业工程团队 | 版本化产物链 + 关卡评审 |
| AWS Kiro([kiro.dev](https://kiro.dev/docs/specs)) | 商业 IDE | spec-driven IDE | 个人 + 团队 | requirements(EARS)→ design → tasks + hooks |
| Memory Bank 家族(Cline 系 / [SuperBrain](https://www.reddit.com/r/ClaudeCode/comments/1rq7z3u/i_built_persistent_memory_for_claude_code_almost) 等) | 社区模式 | 文件记忆库 | 个人 | 文件读写 + 会话恢复 |

## 三、逐项比较

### 3.1 与 spec-driven 家族(Spec Kit / Kiro / OpenSpec)——最直接的同类

**相同**:

- 都信奉「spec 先行、代码是输出的下游」:Spec Kit 的 specify → plan → tasks → implement 对应本仓库 design-Q(L0-vision 起按需增层);
- 都把产物落盘为 Markdown 工件(`.specify/` ↔ `harness/design/`),且人以编辑工件的方式介入;
- 都针对同一痛点——「AI 过度编辑 / 信息真空自作主张」:Spec Kit 用 constitution 约束,本仓库用问卷对齐 + grill 压测;
- 都有收敛 / 校验环节(Spec Kit 的 `converge` 直到 "Converged" ↔ 本仓库 dogfood 自验 + 断言脚本)。

**不同**:

- **交互形态**:Spec Kit / Kiro 是串行面试式(one command at a time,逐条人审);本仓库是批量多波次问卷(一次多题、勾选式确认),并有认知状态三态分流判据(① 知道·可离线 → 批量;② 未成形 → 单点 grill-with-docs;③ 不知道自己不知道 → 对抗逼出)——同类项目中未见对应物;
- **对抗环节缺失于对方**:spec-driven 家族是纯生成式流水线(spec 越写越细),没有独立的「红队压测」环节;本仓库 grill-Q 的 8 维(未言明假设 / 单向门 / 替代方案 / 失败模式 / 盲点 / 可验证性 / 与现实矛盾 / 术语一致性)是闭环中的固定一环;
- **工具绑定**:Spec Kit 走多工具集成路线(Copilot / Claude / Codex 可切换,CLI 安装);本仓库深度绑定 Claude Code 三项机制(AskUserQuestion / subagent / SKILL.md 加载),README 自认这是迁移成本(OD-2);
- **规模与成熟度**:Spec Kit 有 bug 修复流 / 想法评估流等扩展与大型社区;本仓库个人维护、experimental。

### 3.2 与 BMAD-METHOD——同为「方法论 + 执行体」,路线相反

**相同**:

- 都是「文章讲为什么 + 可安装执行体」一体化形态(BMAD 的 briefs / specifications / architecture ↔ design-Q 产物);README 差异化主张(「只有文章」vs「只有框架」)中,BMAD 是少数两边都占的同类;
- 都强调决策显式化、上下文前向携带、不让 AI 把未言明假设直接变代码;
- 都有 right-sized 思想:BMAD「小变更直接实现、大变更深度规划」↔ 本仓库任务类型裁剪表(Bug 修复跳过 design-Q、小改动走 action-Q)。

**不同**:

- **组织模拟方向相反**:BMAD 用多角色 agent 模拟一个团队(PM agent 写 PRD、QA agent 测试、架构师 agent 出设计——「以一当五」的团队化);本仓库是单 agent + 问卷增强一个人,铁律 1 明确「AI 出题 / 验证 / 落盘,选择永远是人做的」——角色分工发生在流程环节上,而非拟人角色上;
- **放权默认值**:BMAD 生态有 BMad Loop(无人值守交付 epic);本仓库默认少放权,唯一下放通道 delegate 是白名单 + 禁区 + 逐条审计日志 + 可随时收回;
- **复盘与术语治理**:BMAD 无对应物;本仓库 retro-Q(四节复盘 + Action Items)与 CONTEXT 术语治理(新词三条件门槛)在同类项目中几乎未见。

### 3.3 与 SuperClaude Framework——同平台(Claude Code),不同物种

**相同**:都以 skill / command 形态运行在 Claude Code 上、MIT 开源、覆盖规划 → 实现 → 测试的生命周期。

**不同**:SuperClaude 是能力聚合器(30 命令 + 20 领域 agent + 8 MCP 集成,追求 token 效率与速度,方法论主张较薄);本仓库是一条闭环 + 治理体系(10 个 skill 之间有显式衔接协议——design-Q 收尾提议 grill-Q 等),且治理自身也是被治理对象(doctor-harness 管布局、STATUS-LOG / CHANGELOG 留痕)。一句话:SuperClaude 卖「更多能力」,本仓库卖「更少返工」。

### 3.4 与 Anthropic AI-Native SDLC Playbook——README 已自我对标,判断成立

README「外部参照」的自比(「行业级双向收敛,但面向团队、串行面试式、默认多放权」)与原文核对基本准确。

**相同**:人写意图、AI 跑中间、机器可验证、全程留痕——四点确实同构;「每阶段以版本化产物结束、下阶段从读取产物开始」与本仓库的问卷产物 + 落盘路径速查表同构。

**对方有、本仓库弱**:

- **确定性控制分层**:Playbook 明确「skills 是建议性控制,hooks 是确定性控制,关键策略必须有 hook 兜底」;本仓库的断言脚本(state-check.py / skills-sync-check.py / desensitize.py)精神相同,但依赖提交前人跑,没有 hook 强制兜底(TODO 中「hook 轨立项」尚在待办,恰是同一缺口);
- **代理配置本身的回归测试**(evals 测 CLAUDE.md / skills / hooks)——本仓库用 dogfood + 断言脚本近似,但无系统化 eval。

**本仓库有、对方无**:个人尺度的轻量闭环(Playbook 大量内容在托管 / 沙箱 / 合规,个人开发者用不上);对抗压测环节;以及方法论认识论自省(「验证 AI 的装置都是 AI 写的」挑战,见[哲学 v7 挑战报告](../../philosophy-v7-challenge-report_2026-09-08.md))——Playbook 无对应层。

### 3.5 与 Memory Bank 家族——long-running 的同类

**相同**:long-running 的 `feature_list.json` + `claude-progress.txt` 与 memory bank 模式(progress.md / activeContext.md、会话开始重读记忆)解决同一问题——跨会话失忆;SuperBrain 的结论「storage is solved, injection isn't」正是本仓库投影机制(状态单向写入 TODO 头部 + CLAUDE 状态节)要处理的问题。

**不同**:本仓库多两道纪律——`passes:true` 必须端到端测试通过(不是 AI 自称完成);project-state 把记忆升级为状态机(state.json 主档 + 派生投影单向流 + 四断言 exit 0/1/2 + 漂移检测),比社区「记了就行」的模式多机读校验闭环。

## 四、汇总

### 4.1 行业收敛点(本仓库的选择与主流一致)

spec 先行、Markdown 工件落盘、人守关卡、版本化留痕即审计轨迹、按变更规模裁剪流程。

### 4.2 本仓库独有或罕见的设计

1. 批量问卷作为人机对齐主交互形态(主流是串行对话或多 agent);
2. 对抗压测(grill 家族)作为一等公民环节 + 认知状态三态分流判据;
3. 放权最小化 + 审计化(delegate 白名单 / 禁区 / 日志)——与行业「渐进放权到自治」的大方向相反;
4. 方法论认识论自省(挑战报告、「控制器由被控对象写入」问题)——同类项目无一有此层;
5. 仓库自身即 dogfood 样本:治理体系(ADR / OD / 归档问卷)与被推广的方法论同构。

### 4.3 相对弱势(诚实记录)

无 hooks 强制兜底(对标 Playbook)、工具绑定 Claude Code(对标 Spec Kit 多集成)、个人维护 experimental(对标 BMAD / Spec Kit 的社区规模)、「方法论 + 执行体一体化」的市场定位 README 自标为待验证(OD-6)。

## 五、来源

- [GitHub Spec Kit](https://github.com/github/spec-kit) · [Spec Kit vs Kiro vs Claude Code 对比](https://www.glukhov.org/ai-devtools/ai-coding-assistants/spec-kit-vs-kiro-vs-claude-code)
- [BMAD-METHOD](https://github.com/bmad-code-org/bmad-method) · [BMAD 解读(Reenbit)](https://reenbit.com/the-bmad-method-how-structured-ai-agents-turn-vibe-coding-into-production-ready-software)
- [SuperClaude Framework](https://github.com/SuperClaude-Org/SuperClaude_Framework) · [awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)
- [Anthropic AI-Native SDLC Playbook](https://claude.com/blog/the-ai-native-sdlc-playbook) · [Kiro specs 文档](https://kiro.dev/docs/specs)
- [r/ClaudeCode 持久记忆讨论](https://www.reddit.com/r/ClaudeCode/comments/1rq7z3u/i_built_persistent_memory_for_claude_code_almost) · [Claude Code 跨会话上下文教程](https://aiprimetech.io/blog/claude-code-persistent-memory-across-sessions)
