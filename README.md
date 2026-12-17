# info-driven-ai-se-harness-engineering

**中文** · [English](en/README.md)

> **以信息为核心 × 驾驭工程(AI + 软件工程)** —— 个人 AI native 开发方法论 + 可直接运行的 skill 执行体。

> ⚠️ **experimental · 个人维护 · 不保证响应**。这是一套个人开发经验的整理分享,不是官方框架。方法论与 skill 都在迭代中。欢迎 issue,但响应不保证。

![License](https://img.shields.io/badge/license-CC--BY%204.0%20(docs)%20+%20MIT%20(skills%2Fscripts)-lightgrey) ![Claude Code](https://img.shields.io/badge/runs%20on-Claude%20Code-purple) ![Status](https://img.shields.io/badge/status-experimental-orange)

## 目录

- [这是什么](#这是什么)
- [为什么是这个(差异化)](#为什么是这个差异化)
- [快速上手:skill 使用流程](#快速上手skill-使用流程)
- [11 个核心 skill](#11-个核心-skill)
- [工具边界(请先读)](#工具边界请先读)
- [仓库结构(三区模型)](#仓库结构三区模型)
- [License](#license)
- [更新日志](#更新日志)
- [你现在拿到了什么](#你现在拿到了什么)
- [备注](#备注)
- [插曲:一个没问出口的问题(2026-10-18)](#插曲一个没问出口的问题2026-10-18)

## 这是什么

一套面向 **个人开发者** 的 AI native 开发方法论,以及把它落地为可执行流程的 **Claude Code skill 家族**。

> **一句话**:AI 返工的根子是信息断层;把信息管起来——对齐、沉淀、绝不丢失——返工消失,纪律变便宜。

> **赋能承诺**:读完本页并按「最小采用切片」跑通第一个闭环,你将获得——一套对抗「AI 自作主张返工」的完整工作流,以及驱动它的 11 个可直接运行的 skill。

两大支柱(相乘,缺一为零):

1. **以信息为核心** —— 与 AI 协作的本质是信息流转;瓶颈在有效上下文的质与量,以及对抗 AI 在信息真空中的幻觉式自作主张决策。整个工作流围绕信息管理设计:精准投喂、及时沉淀、绝不丢失。
2. **驾驭工程 = AI × 软件工程** —— AI 是加速器,软件工程纪律(设计先行、TDD、Code Review、ADR、复盘)是骨架。AI 让纪律更便宜,纪律让 AI 更可靠。

## 为什么是这个(差异化)

同类内容多是「只有文章」或「只有框架」:

- **只有文章**:讲得清道理,但没有可直接运行的执行体——知其然,不知怎么跑;
- **只有框架**:跑得起来,但不告诉你为什么这样设计——能跑,但不知边界在哪。
- **外部参照**:Anthropic 最新《[AI-Native SDLC Playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)》与本方法论在「人写意图、AI 跑中间、机器可验证、全程留痕」上同构(行业级双向收敛),但面向团队、串行面试式、默认多放权——本方法论面向个人、批量问卷式、默认少放权且放的可审计。
- **同类比对**(2026-11-01):一轮系统性外部比对(GitHub Spec Kit / BMAD-METHOD / SuperClaude / Anthropic Playbook / AWS Kiro / Memory Bank 家族)确认行业已在「spec 先行 + Markdown 工件 + 人守关卡 + 版本化留痕」上收敛;批量问卷交互、grill 对抗压测环节、放权最小化与审计化为本项目独有物(报告全文见 [harness/design/landscape-audit_v1.md](harness/design/landscape-audit_v1.md))。

本仓库是 **方法论 + 可直接运行的 skill 执行体** 一体化——文章讲为什么,skill 让你能直接跑。(此差异化定位待市场验证,见 [OD-6](harness/OPEN-DECISIONS.md)。)

## 快速上手:skill 使用流程

安装:把 `skills/<skill-name>/` 拷入(或软链)`~/.claude/skills/`(用户级,所有项目可用)或项目内 `.claude/skills/`,即可在 Claude Code 中以 `/skill-name` 或自然语言触发:

```mermaid
flowchart TD
    A["💡 一个想法"] --> B["🏗️ /design-questionnaire<br/>D0 重定义 + 多波次问卷生成设计<br/>→ LN 层级设计(L0-vision 起,按需增层)/ ADR"]
    B --> C["🔍 /grill-questionnaire<br/>首波反方置顶 + 9 维度对抗压测"]
    C --> D["🐶 dogfood 自验<br/>(非 skill·内嵌机制,工具/流程类产物,嵌于各环节收尾)"]
    D --> E["⚡ /long-running-agent<br/>跨会话实现 → feature_list 全绿"]
    E --> F["📊 /retro-questionnaire<br/>复盘沉淀 + Action Items"]
    F -.->|新想法 / 经验| A

    G["🎯 /grill-with-docs<br/>实现期单点深钻(一问一答,含通用模式)"] -.->|任意环节插入| E
    H["⚙️ /delegate<br/>纯执行决策下放(横切)"] -.-> B
    H -.-> C
    H -.-> E
    I["📋 /action-questionnaire<br/>行动前细节确认<br/>(大流程轻量前奏 + 独立小行动入口)"] -.->|进入实现前| E
    J["🩺 /doctor-harness<br/>harness 演进治理(分层/迁移/校验/留痕)"] -.->|设计产物落盘治理| B
    K["🗺️ /proj-overview<br/>人读掌控双视图分家<br/>(.md 快速入门 + .html 全字典)"] -.->|迷失恢复 / 重新定向| A
    L["⚙️ /project-state<br/>项目状态机(实体+树+投影+断言)<br/>(状态基础设施,横切)"] -.->|状态更新 / 漂移修复| E
    M["🚀 /host-bootstrap<br/>环境落地引导(落装/体检/引导)<br/>(横切工具型,向外)"] -.->|新环境采用本家族| N["🌐 目标宿主环境"]
```

**主路径 = 5 环节闭环**:design-Q → grill-Q → dogfood → long-running → retro-Q;grill-with-docs / delegate / action-Q / doctor-harness / proj-overview / project-state / host-bootstrap 为横切,可任意环节插入(host-bootstrap 面向新环境,向外)。

衔接协议:design-Q 收尾主动提议 grill-Q 压测;grill-Q 收尾提议 long-running 进入实现;grill-with-docs(含通用模式)与 delegate 在任意环节可插入;action-Q 为轻量前奏——design-Q 收尾的设计进入实现前、grill-Q / retro-Q 处理的行动项落地前,可先对齐动作细节。各环节产物与触发时机详见方法论文件 [§三](docs/methodology/methodology_v5.md)、实操文件 [§8.3](docs/methodology/practical_v1.md)。

**更新**:软链安装 → `git pull` 即自动跟进;拷贝安装 → 重新拷贝覆盖(本地有定制先 diff 再覆盖)。`skills/` 是否变更、何时需要重拷,看 [CHANGELOG.md](CHANGELOG.md)。

### 最小采用切片

> 跑通第一个闭环后你将得到:从念头到交付的完整路径(设计 → 压测 → 实现 → 复盘)第一次真实走通,且全程决策留痕。

新项目从 0 跑通第一个闭环只需 3 个文件起步——① 本 README(双支柱与主路径)② [practical_v1.md §8.3](docs/methodology/practical_v1.md)(skill 使用时机表)③ `skills/`(拷入 `~/.claude/skills/` 即用;或对 AI 说「host-bootstrap 环境落地」,由它引导落装与体检)。方法论 / 哲学 / 实操三件套按需深读,不是采用前置;本仓库的治理体系(ADR / OD / 归档问卷 / CONTEXT)是方法论的生产车间,采用者无需复制。

### 四大自然意图速览(人用极简入口)

日常只需按意图对号入座,不必背诵 11 个名字:

| 想干嘛 | 优先唤起 | 核心产出 |
|---|---|---|
| **想清楚** | `design-questionnaire` / `action-questionnaire` / `grill-with-docs` | D0 问题重定义确认、LN 层级设计、术语与决策落盘 |
| **挑毛病** | `grill-questionnaire` | 首波最强反方证伪 + D1–D9 漏洞报告(不替改工件) |
| **动手干** | `long-running-agent` / `delegate` | `harness/{feature_list.json,progress.txt}` + `delegation-log.md` |
| **看全局** | `proj-overview` / `project-state` / `doctor-harness` / `host-bootstrap` / `retro-questionnaire` | MD/HTML 双视图、`state.json` 断言、体检与复盘改进 |

## 11 个核心 skill

11 个 skill 构成 5 环节闭环 + 横切(见上方协作图)。每张卡片:定位 / 触发 / 产物 / 核心维度或机制。

### /action-questionnaire —— 非正式行动前的细节确认(确认式问卷,轻量前奏)

- **触发**:「对齐一下」「确认细节」「preflight」;多文件写操作 / 涉外部依赖的行动前
- **产物**:确认结果归档 `harness/questionnaires/archive/`;满足三条件升 ADR;单向门 / 重大风险 → OPEN-DECISIONS;术语冲突 → CONTEXT
- **核心维度**:隐式骨架六要素(目标 / 输入 / 输出 / 约束 / 边界 / 依赖)+ 环境现实核实

### /design-questionnaire —— 一个念头 → 层层设计(生成式设计)

- **触发**:「帮我做设计」「初始化项目设计」「新功能设计」
- **产物**:LN 层级设计文件(L0-vision 目标层恒在,L1+ 按需增层;旧 VISION/HLD/LLD 为别名兼容)+ ADR + OPEN-DECISIONS + CONTEXT
- **核心维度**:分层骨架(L0-vision 恒在 + L1+/L2 按需)+ 环境现实验证 + 未验证假设台账

### /grill-questionnaire —— 压测已有工件,首波反方证伪 + 9 维度对抗找漏洞

- **触发**:「压测」「审一下」「找漏洞」;压测计划 / ADR / 设计草稿
- **产物**:发现 → 处理报告(工件修订须人授权,不替改);可沉淀的决策 / 风险 / 术语 → ADR / OPEN-DECISIONS / CONTEXT
- **核心维度**:首波最强反方证伪置顶 + 固定压测 9 维——D1 未言明假设 / D2 单向门 / D3 替代方案 / D4 失败模式 / D5 盲点 / D6 可验证性 / D7 与现实矛盾 / D8 术语一致性 / D9 二阶与长期演化影响

### /grill-with-docs —— 实现期单点二义性深钻(一问一答)

- **触发**:实现期单点深钻:「这个技术选型合理吗?」、绑代码库的设计评审、计划评审(逐点即时)
- **产物**:绑库模式 → CONTEXT / ADR / OPEN-DECISIONS 更新;通用模式(承载原 grill 场景)→ 零留痕纯对话
- **核心维度**:无固定骨架(纯追问);绑库模式叠加领域词汇表挑战 / 代码交叉核验,通用模式零留痕

### /retro-questionnaire —— 阶段 / 项目复盘沉淀

- **触发**:「复盘这个阶段」「做个 retro」;DoD 核验通过后主动提议
- **产物**:`docs/retro/<主题>_vN.md` 复盘文档 + TODO.md 行动项
- **核心维度**:方法论四节(进展顺利 / 出问题与原因假设 / 架构偏离 / 学到什么)+ Action Items

### /long-running-agent —— 跨会话长项目约束系统

- **触发**:多会话 / 长周期项目、跨上下文窗口的工作;design-Q 收尾衔接实现期
- **产物**:`harness/feature_list.json`(功能跟踪,兼容旧 `.claude/feature_list.json`)+ `harness/progress.txt`(跨会话进度,兼容旧 `.claude/claude-progress.txt`)
- **核心机制**:feature_list 跟踪(端到端测试通过才 `passes:true`)+ 进度文件对抗会话失忆 + git 整洁状态

### /delegate —— 纯执行决策下放治理(试点)

- **触发**:「下放」「委托决策」;纯执行类决策密集时
- **产物**:项目根 `delegation.md`(白名单 / 禁区 / 开关)+ `delegation-log.md`(追加式留痕)
- **核心机制**:白名单 + 禁区清单 + 单条目收回条件 + 逐例留痕;判断性决策永不下放

### /doctor-harness —— harness 演进治理(分层 / 迁移 / 校验 / 留痕)

- **触发**:「这个文件放哪」、harness 布局 / 迁移 / 校验、LN 制旧档迁移
- **产物**:harness/ 区组织 + [HARNESS-RULES.md](skills/doctor-harness/HARNESS-RULES.md)(规则权威)+ [harness-check.py](skills/doctor-harness/scripts/harness-check.py) 校验(仓根 [scripts/harness-check.py](scripts/harness-check.py) 为 `stderr` 兼容薄转发)
- **核心机制**:分层规则权威化 + 迁移工具 / 流程 + 布局合规校验 + 演进留痕

### /proj-overview —— 人读项目掌控双视图(横切工具型,只读派生)

- **触发**:「项目地图」「项目全景」「我迷失了」「重新定向」「重新生成项目视图」
- **产物**:`PROJECT-OVERVIEW.md`(5 分钟极简快速入门,去缩写三层图 + 四意图卡)与 `PROJECT-OVERVIEW.html`(全覆盖离线项目字典,支持跨全页高亮点击徽章搜索),同落项目根;按真实复杂度展开(无节点/链数/行数硬上限),覆盖式重生成
- **核心机制**:人机双上下文分治——`.md` 专司快速重建心智模型,`.html` 承载全量 ADR/OD/模块检索;静态下一步直指 `TODO.md`;五项明文保鲜指纹跟随结构/决策/待决/树状态变更触发非阻断提醒;以源文件为准

### /project-state —— 项目状态机(横切基础设施型,统一状态模型)

- **触发**:「状态机更新」「状态回填」「状态漂移」「登记文件」「状态查询」「批量登记」
- **产物**:`harness/state/`(state.json 机读主档 + state.md 人读派生 + role-rules.json 推断规则);投影单向写入 TODO 头部与 AGENTS 状态节(psm 围栏,禁手改);断言 [skills/project-state/scripts/state-check.py](skills/project-state/scripts/state-check.py)(仓根 `scripts/state-check.py` 为 `stderr` 兼容薄转发)
- **核心机制**:文件级实体状态(role/lifecycle + git 派生 freshness)+ 演进状态树(主线指针唯一)+ 宿主能力探测;CRUD 两组原语嵌入 design-Q / long-running / retro-Q / doctor-harness 主流程;只做状态模型 + CRUD + 断言 + 探测四件事(ADR-0028)

### /host-bootstrap —— 环境落地引导(横切工具型,向外)

- **触发**:「环境落地」「落装」「新环境引导」「宿主适配」「重装体检」「移植方法论」
- **产物**:目标项目根 `harness/bootstrap/`(探测报告 / 落地清单 / 使用指引)+ 入口文档 hb 围栏注入(含跨新老项目四意图自纠偏紧凑提示)
- **核心机制**:种子矩阵驱动(HOST-MATRIX.json;未知宿主探测 + 问人协议)+ 双模式(绿地全链 / 棕地体检)+ 首装 vs 升级两分;对外落地——doctor-harness 对内、project-state 探测权威(ADR-0030)

### 各 skill 提问 / 确认维度速查

维度 = 各 skill 向你提问 / 确认的角度;名称与权威定义见 CONTEXT。

> **权威 = [CONTEXT「提问维度速查」](harness/CONTEXT.md),此处为导览,漂移以 CONTEXT 为准。**

| skill | 核心维度 | 骨架出处 |
|---|---|---|
| design-questionnaire | D0 问题重定义检视 + 分层骨架(L0 含复杂度对冲)+ 现实验证 + 未验证假设台账 + 有据反方红队影子 | [STAGE-SKELETONS.md](skills/design-questionnaire/STAGE-SKELETONS.md) |
| grill-questionnaire | 首波反方证伪置顶 + 固定压测 9 维 D1–D9(含二阶与长期演化影响) | [GRILL-SKELETON.md](skills/grill-questionnaire/GRILL-SKELETON.md) |
| action-questionnaire | 轻量 D0 症状/手段自检 + 隐式骨架六要素(目标/输入/输出/约束/边界/依赖)+ 环境现实核实 | 各 SKILL.md「提取与核实」节 |
| retro-questionnaire | 方法论四节 + harness 体检节 + Action Items + 有据反方红队影子 | [RETRO-SKELETONS.md](skills/retro-questionnaire/RETRO-SKELETONS.md) |
| grill-with-docs | 首问 D0 问题重定义检视 + 无固定骨架(纯追问);绑库模式叠加词汇表挑战 / 代码交叉核验,通用模式零留痕 | [SKILL.md](skills/grill-with-docs/SKILL.md) |
| long-running / delegate / doctor-harness / proj-overview / project-state / host-bootstrap | 非提问类(约束系统 / 下放治理 / harness 治理 / 人读视图生成 / 状态机 / 环境落地引导) | 各 SKILL.md |

## 工具边界(请先读)

- **方法论理念**(双支柱 / 5 环节闭环 / Grill 决策法)工具无关,**可迁移**到任意 AI 编程工作流。
- **skill 跨宿主架构([ADR-0033](harness/adr/0033-cross-host-meta-methodology-architecture.md) 批次 1–2 已解耦)**:全部 11 个分发版 `SKILL.md` 已剥离 `AskUserQuestion` / `SendMessage` / `/compact` / 硬编码 `CLAUDE.md` 等单一宿主专有名词,改为宿主无关的抽象能力意图与纯文本降级路径;各宿主工具映射数据由 `host-bootstrap` 种子矩阵([HOST-MATRIX.json](skills/host-bootstrap/HOST-MATRIX.json))注入对应全局入口 `hb` 围栏,校验与状态脚本已自包含打入 `skills/*/scripts/`。
- **跨宿主实证边界**:已在 Claude Code / ZCode / Codex / Antigravity 四款宿主完成 `realpath` 归组落装、全局/项目 `hb` 围栏注入、`skills-sync-check` 一致性与 5 组 `/tmp` 仓外脚本实测;在真实多模块业务代码仓跑通多宿主完整实现闭环(`OD-2` 收口条件)将在批次 3–4 验证并欢迎外部适配反馈。

## 仓库结构(三区模型)

```
docs/methodology/    方法论文章(CC-BY 4.0)——methodology_v5 + philosophy_v7 为 current
harness/CONTEXT.md   术语表 / harness/adr/ 架构决策记录 / harness/OPEN-DECISIONS.md 活项(+ ARCHIVE 冷归档)
harness/design/      AI 流程产物:设计文档套(按 feature/主题子目录:repo/ doctor-harness/ skill-spec-revamp/ 等)
harness/questionnaires/ 已用问卷归档区(archive/ 按 feature/主题子目录 + README 索引)
skills/              11 个核心方法论 skill(MIT)
scripts/             脱敏检查 / harness 校验等工具
CHANGELOG.md         仓库级对外变更记录(原 README「发布说明」节,2026-08-20 外移)
```

分区规则:**内容 = 项目文件(docs/);决策记录与流程产物(术语表 / ADR / 待决事项 / 设计文档 / 问卷)= harness 文件;执行体与工具(skills/ scripts/)= 根级产物**。入口文件(AGENTS.md 唯一治理主锚 / CLAUDE.md 薄指针 / README)因工具约定留在仓库根,只做路由与入口承载。

> **目录迁移公告(2026-12-08)**:原 `docs/CONTEXT.md`、`docs/OPEN-DECISIONS.md` 自 2026-12-08 起迁入 `harness/`(对应英文镜像自 `en/docs/` 迁入 `en/harness/`),正式对齐 `HARNESS-RULES` 第六节并收口 [OD-25](harness/OPEN-DECISIONS.md);双入口正文单源合并至 [AGENTS.md](AGENTS.md),[CLAUDE.md](CLAUDE.md) 保留为 `@AGENTS.md` 薄指针。`harness/questionnaires/archive/` 历史已用归档问卷按只读原则保持原状豁免。

## License

- `docs/`(方法论文字): **CC-BY 4.0**(署名转载,见 [docs/LICENSE](docs/LICENSE))
- `skills/` `scripts/`(配置 / 代码): **MIT**(见 [LICENSE](LICENSE))

## 更新日志

仓库级对外变更记录见 [CHANGELOG.md](CHANGELOG.md)。

## 你现在拿到了什么

> 一套可迁移的 AI native 开发方法论(双支柱)+ 11 个即装即用的 skill + 从 3 文件起步的最小采用路径。下一步:回到「快速上手」,挑一个真实小需求走一遍闭环。

## 备注

- 本仓库是这套方法论与 skill 的**唯一规范源**。作者另有早期开发副本(未脱敏),以本仓库为准(ADR-0001)。
- 方法论完整阐述拆为三块([ADR-0007](harness/adr/0007-methodology-three-way-split.md)):[methodology_v5.md](docs/methodology/methodology_v5.md)(方法论 · 怎么做,自包含)/ [philosophy_v7.md](docs/methodology/philosophy_v7.md)(哲学 · 为什么,v7 连续章节与双文件治理)/ [practical_v1.md](docs/methodology/practical_v1.md)(实操 · 怎么用,非 canonical 轻量修订);methodology_v5 + philosophy_v7 为 current,[methodology_v4](docs/methodology/archive/methodology_v4.md) / [methodology_v3](docs/methodology/archive/methodology_v3.md) / [v2](docs/methodology/archive/methodology_v2.md) / [philosophy_v4](docs/methodology/archive/philosophy_v4.md) / [philosophy_v5](docs/methodology/archive/philosophy_v5.md) / [philosophy_v6](docs/methodology/archive/philosophy_v6.md) 保留作历史版本。

## 插曲:一个没问出口的问题(2026-10-18)

2026-10-18,作者向协作 AI 提了一个问题:

> 在我们反复讨论过的所有问题中,有没有一个更深层次的问题,是我一直在围绕着它打转,但是始终没有真正问出口的?

AI 通读本仓库自己的档案(哲学挑战报告 / 全部开放决策 / 归档问卷)后,把那个问题翻了出来——

**「我到底能不能信你?」** 不是「这段输出对不对」的日常尺度,而是认识论尺度:验证 AI 的一切装置——问卷、压测、审计脚本、连挑战本哲学的那份报告本身——都是 AI 写的;控制器的过程模型,由被控对象写入([哲学 v7 挑战报告](philosophy-v7-challenge-report_2026-09-08.md)挑战二,2026-09-08 至今悬置未答)。

三条旁证,全部出自本仓库自己的记录:

1. 11 个 skill 几乎全部是信任装置——问卷逼真话、grill 攻计划、delegate 拴自主权、doctor 查 harness、long-running 抗失忆、proj-overview 翻译给人、host-bootstrap 搬新家;数月产出,几乎只有信任基础设施。
2. 挑战报告最致命的三条中,两条(挑战一操作化、挑战三治理膨胀)先后被接住——分别以谱系化定义与 proj-overview 派生视图回应;唯一没有装置解的挑战二(人审回路自指),反馈区空到今天。
3. 这门信任只有一种考法——用这套 harness 真正交付一个对象层的东西。考试考过一次([OD-13](harness/OPEN-DECISIONS.md) DOGFOOD,判词「AI 自评可玩 ≠ 人类实际可玩」),之后再没考过。

它问不出口,因为**没有装置解**:每次逼近,手会伸向熟悉的工具——再压测一轮,再加一个检查脚本——用建造回避一个无法用建造回答的问题。而最后一重回环是:连「该问什么」也是外包给被怀疑的对象完成的,这个问题本身,就是它所描述的断层(挑战五:断层方向逆转)的现场。答案对不对,由作者在通道之外裁决——人判优先。
