# PROJECT-OVERVIEW · 项目掌控全景视图（人读版）

> **生成时间**：`2026-12-11T15:10:00+08:00`（`proj-overview v3`）
> **信息源覆盖清单**：[AGENTS.md](AGENTS.md)、[README.md](README.md)、[TODO.md](TODO.md)、[docs/methodology/](docs/methodology/)（3 篇）、[harness/CONTEXT.md](harness/CONTEXT.md)、[harness/OPEN-DECISIONS.md](harness/OPEN-DECISIONS.md)（20 活项）、[harness/OPEN-DECISIONS-ARCHIVE.md](harness/OPEN-DECISIONS-ARCHIVE.md)（16 归档）、[harness/adr/](harness/adr/)（`0001–0036` 共 36 份）、[harness/state/](harness/state/)（`state.json`/`state.md`）、[harness/feature_list.json](harness/feature_list.json)（85/90 passes）、[harness/STATUS-LOG.md](harness/STATUS-LOG.md)、[CHANGELOG.md](CHANGELOG.md)、[delegation.md](delegation.md)、[skills/](skills/)（11 个 skill 全目录）、[scripts/](scripts/)（9 个治理与校验脚本）。
> **权威声明**：**一切以对应源文件为准**。本文件为只读派生双视图之一（人读掌控第一入口），不新增权威源、不参与规范优先级裁决；交互式缩放与全文检索看板见 [`PROJECT-OVERVIEW.html`](PROJECT-OVERVIEW.html)。

---

## 一、项目定位与核心灵魂

### 一句话主命题

本项目是一套写给**个人开发者**的 **AI 原生软件工程元方法**，并随仓分发 11 个可跨工具直接运行的 **skill**（AI 编码助手的模块化工作流扩展包）。

### 核心不变假设（双支柱 × 四底线）

两大支柱呈乘法关系，缺一为零（完整论证见 [methodology_v5.md](docs/methodology/methodology_v5.md) 与 [philosophy_v7.md](docs/methodology/philosophy_v7.md)）：

1. **以信息为核心（第一支柱）**：开发效率取决于有效上下文（当前任务真正需要的背景与边界约束）的质与量；核心机制是对抗 AI 在信息真空中的幻觉式自作主张决策。
2. **驾驭工程 = AI × 软件工程（第二支柱）**：AI 负责高速生成，软件工程护栏（架构分层、契约、门禁与状态校验）守住质量骨架；没有护栏时，AI 产出会悄然劣化。
3. **四项不可裁剪底线（[ADR-0019](harness/adr/0019-methodology-nonnegotiable-guardrails.md)）**：① 判断权归人（目标/取舍/验收不代庖）；② 关键决策与风险留痕可追溯；③ 结果须独立验证（不轻信 AI 自评）；④ 遇到文档矛盾或不可逆单向门时先停。
4. **规范裁决优先级（[AGENTS.md](AGENTS.md)）**：`方法论正典（methodology_v5 + philosophy_v7） > ADR > CONTEXT 术语 > skill 规格 > 实操文件`。

### 冷热与双模三入口分工（[ADR-0034](harness/adr/0034-dual-modality-info-architecture-and-overview-v3.md)）

| 入口职责 | 载体 | 读者与内容边界 |
|---|---|---|
| **人读全局掌控双视图** | `PROJECT-OVERVIEW.md` + `PROJECT-OVERVIEW.html` | 人脑重建全局心智模型；按架构真实复杂度展开，用折叠与缩放消化细节 |
| **AI 会话治理主锚** | [AGENTS.md](AGENTS.md)（[CLAUDE.md](CLAUDE.md) 退化为薄指针） | AI 启动必读规则、铁律、规范优先级、决策点协议与状态机围栏 |
| **人读高频热清单** | [TODO.md](TODO.md) + [OPEN-DECISIONS.md](harness/OPEN-DECISIONS.md) | 只留未完 `- [ ]` 待办与 20 条未收口活项；已完成史与已收口决策沉冷台账 |
| **对外采用门面** | [README.md](README.md) + [en/README.md](en/README.md) | 面向外部采用者的理念综述、License 分区说明与四大自然意图入口 |
| **AI 精确检索冷库** | `state.json` / `STATUS-LOG.md` / `OPEN-DECISIONS-ARCHIVE.md` | 全量实体索引、逐批验收流水、16 条已收口决策史，不污染日常热加载 |

---

## 二、导读：三档恢复路径

| 你的时间预算 | 推荐读法 | 读完后你掌控什么 |
|---|---|---|
| **3 分钟快览** | 只读第三节「驾驶舱快照」+ [TODO.md](TODO.md) | 立刻恢复「当前处于哪个节点、刚完成什么、此刻下一步第一动作是什么」 |
| **15 分钟贯通** | 按序读第一节 → 第四节（BFS 架构分层）→ 第五节（DFS 机制链） | 看懂思想层、认知防呆流、工程治理层与跨宿主门禁之间如何咬合运转 |
| **深度核查/改动** | 展开第六节折叠表查全部 36 份 ADR 与 20 条活体 OD；或打开 `PROJECT-OVERVIEW.html` 按词瞬搜 | 不靠记忆猜原因，直接定位每条约束背后的冲突权衡与触发条件，再按第八节直达源文件 |

---

## 三、当前驾驶舱快照

- **主线演进节点**：`cross-host-meta-methodology`（状态：**活跃**；演进树共 6 节点，前 5 节点已合并，见 [harness/state/state.md](harness/state/state.md)）。
- **已收口成果**：
  - 跨工具架构改造**批次 1–2**（`F081–F090`，共 10 条）全部通过，合入 `main`；[feature_list.json](harness/feature_list.json) 累计 **85/90 passes**（余 5 项：`F008–F010` 为已放弃方案 R 遗留，`F006` 为公开发布前审查门，`F073` 为 `destructive-update` 延期试点）。
  - 今日完成**三条结构升级（[ADR-0034](harness/adr/0034-dual-modality-info-architecture-and-overview-v3.md)、[ADR-0035](harness/adr/0035-four-epistemic-guardrails-and-intent-routing.md)、[ADR-0036](harness/adr/0036-governance-slimming-gate-and-engine-fences.md)）**：冷热三分野拆分、双格式掌控视图、认知与压测四护栏（`D0` 问题重定义 / 第一性原理 / `D9` 二阶影响与复杂度对冲 / 有据红队影子）、四大自然意图导览、`gate.py` 统一门禁总管与四套问卷引擎公共围栏同步。
- **当前授权边界（[delegation.md](delegation.md)）**：`enabled: true`（strict 模式），仅放行 `D1` 单批收口本地提交与措辞、`D2` 问卷移入归档、`D3` 已决项写入 TODO；`push`/删除/改正典/脱敏映射永不下放。
- **此刻下一步第一动作**：
  1. 启动 `cross-host-meta-methodology` **批次 3**（见 [TODO.md](TODO.md)）：落地跨宿主通用 `git hooks`（调用 `gate.py check`）并在至少两个宿主实测原生 Agent Hooks 增强模板；
  2. 推进**批次 4**：在真实业务代码仓跨 ≥2 个宿主跑通完整闭环，为关闭 [OD-2](harness/OPEN-DECISIONS.md#od-2-方法论可迁移到通用工具是未验证假设) 提供实证；
  3. 在日常实战窗口顺手收集 `proj-overview v3` 隔期失忆测试、`global-agents-language` 写作自检、`OD-14` / `OD-23` / `OD-34` 观察反馈。

---

## 四、BFS 分层架构全景（抽象分层与横向耦合）

> **BFS 纠偏说明**：本节展示**系统抽象层级由顶向下的空间拓扑**（`L0 核心不变量 → L1 子系统功能域与横向耦合 → L2 具体模块能力与边界`），而非物理文件夹树（物理目录对照列在文末简表）。

### L0 → L1 系统功能域与横向耦合拓扑

```mermaid
flowchart TD
    L0["L0 核心不变层<br/>双支柱乘法原理 + 四项不可裁剪底线 + 规范裁决优先级"]

    subgraph L1["L1 四大子系统功能域（横向协同与制约）"]
        SUB1["SUB1 思想与语义正典域<br/>哲学 v7 + 方法论 v5 + 实操 v1<br/>CONTEXT 纯术语表 + 学科地图"]
        SUB2["SUB2 认知防呆与决策工作流域<br/>D0/第一性原理 + 四大意图导览<br/>5环节闭环 + 红队影子压测"]
        SUB3["SUB3 工程护栏与状态治理域<br/>三区物理隔离 + 权责下放控制<br/>SQLite 写锚 + state.json 单向投影"]
        SUB4["SUB4 跨宿主分发与门禁验证域<br/>4 宿主原语矩阵 + 公共引擎围栏<br/>对外英文镜像 + gate.py 统一总管"]
    end

    L0 -->|"立论约束规则形成"| SUB1
    L0 -->|"底线制约决策方式"| SUB2
    SUB1 -->|"提供方法契约与术语规范"| SUB2
    SUB2 -->|"产出 L0-L2 设计、ADR 与 OD 沉淀"| SUB3
    SUB3 -->|"用 delegation 与布局规则反制流程越界"| SUB2
    SUB3 -->|"状态实体与同步规则输入门禁"| SUB4
    SUB4 -->|"门禁告警与跨宿主预算反推文档/skill 精简"| SUB1
```

### L1 → L2 模块能力分组与生态位拓扑

```mermaid
flowchart TD
    subgraph D1["思想与语义域（只读正典与词典）"]
        PH["philosophy_v7.md<br/>四学科立论与去黑盒"]
        MT["methodology_v5.md<br/>操作架构、信息生命周期与生态位路由"]
        PR["practical_v1.md<br/>四大自然意图与跨宿主上手指南"]
        CTX["harness/CONTEXT.md<br/>纯术语表与外源透镜词典"]
    end

    subgraph D2["决策与认知防呆域（问答闭环与压测）"]
        AQ["action-questionnaire<br/>行动前轻量 confirm-list 与 D0 快检"]
        DQ["design-questionnaire<br/>L0-L2 分层批量问卷 + 红队影子 + 复杂度对冲"]
        GQ["grill-questionnaire<br/>首波反方证伪 + D1-D9 批量压测（只批不改）"]
        GWD["grill-with-docs<br/>实现期单点深钻（D0 前置 + 绑库即时写/通用零痕）"]
        RQ["retro-questionnaire<br/>阶段复盘 + harness 体检 + 改进项入 TODO"]
    end

    subgraph D3["工程执行与状态治理域（落地、权限与防漂移）"]
        LRA["long-running-agent<br/>跨会话增量推进 + 第一性原理排障 + passes 门控"]
        DEL["delegate<br/>delegation.md 白名单放权 + 只增不改 log"]
        DH["doctor-harness<br/>三区边界/LN 布局/退役台账 + harness-check.py"]
        PS["project-state<br/>SQLite 写信任锚 + state.json 投影 + 6 断言"]
        PO["proj-overview<br/>人读双视图生成器（MD 折叠 + HTML 交互）"]
    end

    subgraph D4["跨宿主分发与全仓验证域（脚本与对外镜像）"]
        HB["host-bootstrap<br/>HOST-MATRIX.json 原语映射 + 全局 hb 围栏"]
        ENG["公共引擎围栏<br/>sync-engine: design-Q 同步其余 3 引擎"]
        I18N["对外英文镜像 en/<br/>README / CHANGELOG / docs / SKILL.md + stamp"]
        GATE["gate.py check（8 项总门禁）<br/>desensitize / budget / sync / i18n / harness / audit / state / engine"]
    end

    PR -->|"按意图导向选用"| D2
    CTX -->|"统一词表约束出题"| D2
    DQ -->|"L0-L2 收尾自愿转压测"| GQ
    GQ -->|"只出报告，单点深水交"| GWD
    GWD -->|"形成设计决策落盘"| DH
    DQ -->|"定稿后交跨会话执行"| LRA
    LRA -->|"阶段完成触发"| RQ
    RQ -.->|"新需求与经验反馈"| DQ
    DEL -.->|"任意执行决策点查白名单"| LRA
    PS -.->|"变更注册与状态投影"| GATE
    HB -->|"提供四宿主锚点清单"| GATE
    ENG -->|"受统一校验检查漂移"| GATE
    I18N -->|"只卡对外发布面"| GATE
    PO -->|"派生生成只读人读总览"| GATE
```

### 11 个 Skill 模块完整生态位与意图矩阵（[ADR-0020](harness/adr/0020-cross-skill-minimum-governance-contract.md) / [ADR-0035](harness/adr/0035-four-epistemic-guardrails-and-intent-routing.md)）

| 自然意图分类 | Skill 名称 | 核心职责 | 唯一权威/落盘产物 | 绝对边界（禁止越界） |
|---|---|---|---|---|
| **想清楚** | [design-questionnaire](skills/design-questionnaire/SKILL.md) | 入口 `D0` 校准 + `L0–L2` 批量设计问卷 + 红队影子 | `harness/design/<slug>/LN-*.md`、`harness/questionnaires/`、`ADR`/`OD` | 不在未确认前写实现代码；不跳过 `L0` 自检 |
| **想清楚** | [action-questionnaire](skills/action-questionnaire/SKILL.md) | 多文件动手前轻量 `confirm-list` 与 1 句 `D0` 反偏检视 | 确认清单归档至 `harness/questionnaires/archive/` | 涉契约/架构立即升级至 `design-Q`，不越权承担长程设计 |
| **挑毛病** | [grill-questionnaire](skills/grill-questionnaire/SKILL.md) | 首波反方证伪置顶 + `D1–D9` 批量对抗压测 | 归档压测卷（含尾部处理报告）；不直接修改被测设计文档 | **绝不替改被测工件**，修订仅以报告建议交付 |
| **挑毛病** | [grill-with-docs](skills/grill-with-docs/SKILL.md) | `Q1` 前先检 `D0` 问题定义；实现期单点一问一答深钻 | 绑库模式更新 `CONTEXT`/`ADR`/`OD`；通用模式零留痕 | 不替代可离线处理的批量决策，只钻单点因果依赖链 |
| **动手干** | [long-running-agent](skills/long-running-agent/SKILL.md) | 跨会话接力、`feature_list` 端到端门控与第一性原理排障 | `harness/feature_list.json`、`harness/progress.txt` | 仅端到端实测通过方可标 `passes: true`；禁靠删改断言凑绿 |
| **动手干** | [delegate](skills/delegate/SKILL.md) | 按 `delegation.md` 白名单自主执行常规操作并记账 | 项目根 `delegation.md` + `delegation-log.md` | 不得自行扩展白名单；判断权与单向门永不下放 |
| **看全局** | [proj-overview](skills/proj-overview/SKILL.md) | 扫描全仓生成零硬上限的只读人读掌控双视图 | `PROJECT-OVERVIEW.md` + `PROJECT-OVERVIEW.html` | 只读派生，不参与权威裁决，不编造无源文件依据的结论 |
| **看全局** | [project-state](skills/project-state/SKILL.md) | 实体角色/生命周期/树节点注册与单向状态投影 | `harness/state/{state.json,state.md,state.db}` + `psm` 围栏 | 状态机不记 git 可派生字段；AI 不手动编辑受围栏保护的投影 |
| **闭环收尾** | [retro-questionnaire](skills/retro-questionnaire/SKILL.md) | 阶段复盘、harness 体检与红队质询行动项提取 | `docs/retro/<主题>_vN.md` + `TODO.md` | 只提炼复盘结论与待办，不直接改写正典或历史 ADR |
| **横切基建** | [doctor-harness](skills/doctor-harness/SKILL.md) | `harness/` 内部结构、文件迁移、退役台账与校验 | `harness/STATUS-LOG.md`、`HARNESS-RULES.md` 检查报告 | 只治仓库内部组织布局，不负责外部宿主环境安装 |
| **横切基建** | [host-bootstrap](skills/host-bootstrap/SKILL.md) | 探测跨工具环境、分发 11 个 skill 与注入 `hb` 入口围栏 | `harness/bootstrap/` 三件 + 各宿主 `hb` 围栏 | 仅更新围栏内配置；发现未验证新宿主时走探测确认协议 |

### 物理目录对照简表（三区隔离模型，[ADR-0009](harness/adr/0009-repo-entry-and-spec-priority.md)）

| 物理目录 | 所属逻辑区 | 核心文件与用途 | License（[ADR-0002](harness/adr/0002-license-choice.md)） |
|---|---|---|---|
| `docs/methodology/` | 项目产品文件区 | `philosophy_v7.md` / `methodology_v5.md` / `practical_v1.md`（及历史 `archive/`） | CC-BY 4.0 |
| `harness/` | AI 治理与过程区 | `CONTEXT.md`、`OPEN-DECISIONS.md` / `ARCHIVE`、`STATUS-LOG.md`、`adr/`（36 份）、`design/`、`questionnaires/archive/`、`state/`、`feature_list.json`、`progress.txt` | 混合（随治理/配置约定） |
| `skills/` | 可执行技能分发源 | 11 个自包含 skill 目录（含 `SKILL.md`、引擎副本、内置 `scripts/` 与 `DESIGN/CHANGELOG`） | MIT |
| `scripts/` | 全仓治理自动化 | `gate.py` 总管及脱敏/预算/同步/英文镜像/真实性断言脚本 | MIT |
| `en/` | 对外英文单向镜像 | `README.md`、`CHANGELOG.md`、`docs/`、`CONTEXT.md`、`skills/*/SKILL.md` | 同源文件 |
| `waste/` | 退役实体冷存区 | 硬遗忘迁出文件 + 6 字段只增不改 `waste.log` | — |

---

## 五、DFS 端到端机制深链（纵向运行穿透）

### 链 1 · 认知防呆与决策形成链路（从模糊想法到落盘工件）

```mermaid
flowchart TD
    IN["用户触发「想清楚 / 挑毛病」意图"] --> D0["D0 问题重定义检视（零额外轮次）<br/>校验是否把症状当原因 / 手段当目标（XY Problem）"]
    D0 --> SPLIT{"任务复杂度分流"}
    SPLIT -->|"≤2 文件且无契约/单向门"| AQ["action-questionnaire<br/>1 页 confirm-list 细节确认"]
    SPLIT -->|"单点未成形/强因果链"| GWD["grill-with-docs<br/>Q1 前先定问题框架 → 一问一答深钻"]
    SPLIT -->|"≥5 处联动或涉契约/单向门"| DQ["design-questionnaire<br/>L0 恒在定目标/验收/kill 出口 + L1+ 浮动按需设层"]
    DQ --> RED["红队影子子代理挑战（有据反证）+ 复杂度对冲检查<br/>写入 W00-shadow 供人裁决"]
    RED --> ARCH["已批复问卷移入 harness/questionnaires/archive/（只移不删）"]
    ARCH --> WRITE["即时落盘：LN 设计件 + ADR（三条件）+ OD 活项 + CONTEXT 词条"]
    WRITE --> GQ["grill-questionnaire<br/>首波置顶全案最强反方证伪 + D1–D9 压测（含二阶长期演化）"]
    GQ --> REP["只输出尾部处理报告（质量信号 + 漏洞清单），绝不直接篡改原件"]
    AQ --> ARCH
    GWD --> WRITE
```

### 链 2 · 运行期权限控制、白名单下放与脱敏安全链路

```mermaid
flowchart TD
    EVT["会话执行期遇到决策点（提交/归档/记 TODO/删改）"] --> CHK{"检查项目根 delegation.md"}
    CHK -->|"文件缺失或 enabled=false"| ASK["停手问人，不做假设"]
    CHK -->|"在 active 白名单内（D1/D2/D3）且不触禁区"| RUN["AI 自主执行（如 D1 仅暂存本批改动本地 commit）"]
    RUN --> LOG["立即追加写入 delegation-log.md（只增不改）"]
    CHK -->|"白名单外或触及单向门/判断权禁区"| REC["记入待放权清单或立即停止，交人裁决"]
    LOG --> PRE{"涉公开提交或外部输出前三道防线"}
    ASK --> PRE
    REC --> PRE
    PRE --> DES["第 1 道门：python3 scripts/desensitize.py .<br/>扫描全仓 *.md 与 *.html，要求 0 命中"]
    DES --> HUM["第 2 道门：人逐行复审语义敏感信息<br/>含 commit message 与 delegation-log.md"]
    HUM --> RPT["第 3 道门：核验映射表外无泄露后放行 push"]
```

### 链 3 · 状态机写保护、单向投影与六断言校验链路

```mermaid
flowchart TD
    ACT["工作流变更文件或新增 ADR / 退役实体"] --> PRM["调用 skills/project-state/scripts/state-db.py<br/>register / update / retire / batch-scan"]
    PRM --> DB["SQLite 写介质信任锚（state.db）<br/>CHECK 枚举与外键约束在写入当下拦截 AI 幻觉值"]
    DB --> EXP["确定性导出 harness/state/state.json<br/>按路径字典序稳定落盘，作为 AI 机读唯一状态源"]
    EXP --> PRJ1["单向投影 1：harness/state/state.md<br/>只印分布统计 + 树 + 需关注实体（剔除千行冗余表）"]
    EXP --> PRJ2["单向投影 2：覆盖 TODO.md 与 AGENTS.md 的 psm 围栏<br/>（禁止在围栏内手改）"]
    EXP --> SCHK["python3 skills/project-state/scripts/state-check.py"]
    SCHK --> A1["断言 1–3：json/db/投影一致性 + git 未登记变更检查"]
    SCHK --> A6["断言 4–6：演进树节点单活跃约束 + db 校验 + 退役实体与 waste.log 双向核对"]
```

### 链 4 · 跨宿主分发、公共引擎同步与统一门禁发布链路

```mermaid
flowchart TD
    MOD["修改治理文档 / 问卷引擎母本 / 11 个 skill"] --> TYPE{"改动落点分类"}
    TYPE -->|"改动 design-questionnaire 共享引擎段"| FENCE["运行 python3 scripts/gate.py sync-engine<br/>以 <!-- engine-common:* --> 围栏同步其余 3 家引擎，保自包含"]
    TYPE -->|"改动任意 skills/*/ 发布文件"| SYNC["运行 python3 scripts/gate.py sync-skills --from-repo<br/>按 HOST-MATRIX.json 4 宿主 realpath 去重分发，防覆盖新改"]
    TYPE -->|"改动对外 README / CHANGELOG / docs / SKILL.md"| TRN["同步更新 en/ 镜像并跑 i18n-check.py --stamp"]
    FENCE --> GATE["统一收口：python3 scripts/gate.py check"]
    SYNC --> GATE
    TRN --> GATE
    GATE --> G1["1. desensitize（*.md + *.html）<br/>2. skill-budget-check --strict（字数与跨宿主纯度）"]
    GATE --> G2["3. skills-sync-check（4 宿主逐字节一致）<br/>4. i18n-check（对外英文镜像哈希防漂）"]
    GATE --> G3["5. harness-check --strict（三区与规则合法）<br/>6. audit-check（计数/TODO 同步/双视图保鲜提醒）"]
    GATE --> G4["7. state-check（状态机六断言）<br/>8. gate.py 公共引擎围栏一致性校验"]
```

---

## 六、治理与架构决策全景（有源提炼）

本仓库累计 **36 份 ADR** 与 **20 条活体 OD**（另有 16 条已收口 OD 迁入冷归档）。脉络按七个演化板块收敛：
1. **立论与正典定型（ADR-0001/0004–0008/0017–0018）**：确立单仓库权威、幻觉对抗机制层、哲学/方法论/实操三块独立与双正典交叉审查。
2. **授权分区与三区隔离（ADR-0002–0003/0009/0011–0013）**：混合 CC-BY 4.0 与 MIT 协议，物理拆分项目正典与 `harness/` 过程区，放弃落盘根配置化回归硬编码。
3. **术语、学科与治理底线（ADR-0010/0014–0016/0019–0021）**：四学科核心挂接、去黑盒独立锚点、四项不可裁剪底线与设计/实现偏差分类处置。
4. **Skill 家族与分层设计（ADR-0020/0022–0025/0030）**：`L0` 固定+`L1+` 浮动数字层级制、`SKILL.md` 分层瘦身、双侧形态分工、英文镜像轴与第 11 个宿主引导 skill。
5. **状态机与生命周期闭环（ADR-0026–0029/0031）**：衍生人读总览、状态机单向投影、SQLite 写信任锚、铁律 3 分层实现「决策永存、载体可退役」。
6. **决策减负与跨工具架构（ADR-0032–0033）**：决策分级预勾与白名单放权破冰；去单宿主硬绑定，抽象四原语并立预算严格门禁。
7. **双模信息架构与认知瘦身（ADR-0034–0036）**：确立冷热模态三分野与无上限双格式总览、`D0`/第一性原理/`D9`/红队影子四护栏、`gate.py` 总管与引擎共享围栏。

<details>
<summary><strong>点击展开：全部 36 份架构决策记录（ADR-0001 至 ADR-0036）三要素精炼表</strong>（冲突决策 / 被否决方案 / 现行硬约束）</summary>

| 编号与源文件 | 核心冲突与裁决结论 | 被否决替代方案 | 对当前构建的硬约束 |
|---|---|---|---|
| [ADR-0001](harness/adr/0001-source-of-truth.md) | 多地副本易漂移；裁定本仓库为唯一事实源，他处只作历史或私有副本 | 并行多官方、塞入旧项目或仅标注衍生 | 公开变更与正典口径只能在本仓库产生 |
| [ADR-0002](harness/adr/0002-license-choice.md) | 文章与脚本属性不同；采用 `docs/` CC-BY 4.0 + `skills/`/`scripts/` MIT 混合协议 | 全仓 MIT、全仓 CC-BY 4.0 或全 Apache | 改文章按署名授权语义，改 skill/脚本走 MIT，分区禁混 |
| [ADR-0003](harness/adr/0003-release-form.md) | 仅发文章缺执行力；定为独立完整仓库（文章 + 脱敏归档 + 可运行 skill 家族） | 只发文章、文章/skill 分仓或先探路后放 skill | 对外展示必须兼顾理念可读性与 skill 开箱可用 |
| [ADR-0004](harness/adr/0004-methodology-v3-hallucination-thesis.md) | v2 把「对抗幻觉决策」藏进末句；升 v3 将其拔高为第一支柱显性机制层 | 原地修补 v2 或单独外挂「vibe coding」补丁章 | 问答式交互的存在根因即逼出盲区、防 AI 擅自决策 |
| [ADR-0005](harness/adr/0005-pillar-standard-wording.md) | 四处文案引用易走样；拆「定义版/完整版」并锁定核心定义子串 | 四处逐字粘贴同一长句或全用简短定义版 | `CONTEXT` 保持纯词典定义，方法论正文承接完整推导 |
| [ADR-0006](harness/adr/0006-v3-chapter-restructure.md) | 旧章序阻碍新主线阅读；推翻原方案直接按因果重排 v3 章节并重写锚点 | 保留 v2 编号强塞小节或仅局部重排 | 所有外部引用须跟随新章节锚点，不背历史编号包袱 |
| [ADR-0007](harness/adr/0007-methodology-three-way-split.md) | 改操作细节常误伤正典；拆为方法论、哲学（canonical）与实操（非 canonical） | 单文件分栏标注、二文件或把支柱二切入哲学 | 改实操流程免母本同步；改方法论与哲学才守正典重审 |
| [ADR-0008](harness/adr/0008-methodology-v4-thesis-revision.md) | 受众过宽与双支柱失衡；v4 收窄为个人开发者并补齐第二支柱机制层 | v3 小修不升版或强行对称出不成立的度量层 | 方法论不背团队/大厂流程负担，严格服务个人高杠杆 |
| [ADR-0009](harness/adr/0009-repo-entry-and-spec-priority.md) | 入口混放与多文件冲突；建立三区物理分离模型并固定五级规范优先级链 | 仅口头职责分工不移文件、或由单入口全文抄录 | 禁止把方法论正文抄入 `AGENTS.md`；规则冲突必显式裁决 |
| [ADR-0010](harness/adr/0010-term-governance-strategy.md) | 术语自造引发理解成本；保留 8 个核心术语并附学科参照，新词设三条件门槛 | 原状放任新词扩张或一次推倒重写全仓旧术语 | 引入新术语必须满足「老词无损失败 + 跨文档复用」等门槛 |
| [ADR-0011](harness/adr/0011-abandon-plan-r-hardcode-harness.md) | 落盘根配置化增加运行时摩擦且诱发双套漂移；放弃方案 R 硬编码 `harness/` | 继续补齐并同步方案 R 配置解析逻辑 | 所有问卷、设计与状态机产物直接写 `项目根/harness/` |
| [ADR-0012](harness/adr/0012-harness-layering-rule.md) | 平铺导致多 feature 碎片化；确立「全局单文件裸放、feature 级聚合子目录」 | 维持全平铺或禁止裸放全塞子目录 | 新建 feature 设计必须进 `harness/design/<slug>/` |
| [ADR-0013](harness/adr/0013-harness-layering-migration.md) | 历史结构与新规混杂；按「设计聚合必做 + 归档/ADR 可选」分批迁移并修断链 | 全盘重排含 ADR 编号或冻结不改 | 归档已按子目录分组，`adr/` 分层按阈值延后重评 |
| [ADR-0014](harness/adr/0014-discipline-mapping-strategy.md) | 哲学少挂了安全科学；定为哲学只挂直接撑起立论的核心学科，其余入 `CONTEXT` | 哲学正文只守旧三学科或全盘罗列泛学科名单 | 哲学正文学科数保持克制，全景映射汇总在词典地图 |
| [ADR-0015](harness/adr/0015-deblackbox-anchor.md) | 安全科学去黑盒无立足点；列为第四学科正交视角（非支柱一子集，非第三支柱） | 降为信息缺失子集或强行改架构为三支柱 | 审计留痕、人工复核与独立验证统归去黑盒机制视角 |
| [ADR-0016](harness/adr/0016-method-claim-assurance-contract.md) | 原则缺可证伪抓手；建立核心方法不变量与最小验证卡机制 | 为每句规则机械编号或硬性引入学术统计门槛 | 核心主张须标明违反症状、最小独立证据与例外边界 |
| [ADR-0017](harness/adr/0017-philosophy-section-compatibility.md) | 拆分后哲学编号断档；从 `v7` 起用连续章节号并对历史锚点建立映射表 | 永久留着缺号或篡改历史归档与旧 ADR 引用 | 历史产物保持原貌，`living` 文档升级锚点并做断链扫描 |
| [ADR-0018](harness/adr/0018-canonical-dual-challenge-governance.md) | 哲学与方法论各走各的易脱节；立对等双文件不锁步版本号但强制交叉审查 | 强行合并实操文件或锁死双正典同步升版 | 任一正典大改前必对另一份执行影响面与一致性质询 |
| [ADR-0019](harness/adr/0019-methodology-nonnegotiable-guardrails.md) | 「可按项目裁剪」可能被滥用成跳过安全门；锁定四项不可裁剪底线 | 允许全自由裁剪或强行把全部流程写成必选 | 裁剪到最轻量级也不可绕过人拍板、留痕、独立验证与单向门止步 |
| [ADR-0020](harness/adr/0020-cross-skill-minimum-governance-contract.md) | skill 职责交叉边界散落；暂不设总控 skill，而是在方法论 §3.3.1 立最小生态位表 | 新造总控调度 skill 或维持零文档自由协作 | 每个 skill 必明示输入、输出、边界禁区与相邻交接条件 |
| [ADR-0021](harness/adr/0021-design-implementation-deviation-governance.md) | 代码常早于设计发现优解；区分「局部优化」与「改接口/目标的治理偏差」 | 代码绝对服从旧设计或写完代码直接覆写权威 | 涉及目标、约束或接口的偏差必暂停，先行修订设计文档 |
| [ADR-0022](harness/adr/0022-design-questionnaire-digital-levels.md) | 固定 `VISION/HLD/LLD` 三阶段迫使小任务套模板；改为 `L0` 恒在 + `L1+` 浮动层级 | 强制保底两层、全浮动无锚或再加第四种固定文档 | 一项决策落一个家，`L0` 目标与验收不许被省略坍缩 |
| [ADR-0023](harness/adr/0023-skill-md-layered-slimming.md) | `SKILL.md` 塞满历史叙事浪费每轮上下文；只留规则本体，出处经验下沉 `DESIGN.md` | 全文保历史出处或仅仅压缩修饰语 | 同错重复出现 `≥2` 次才升格进 `SKILL.md` 常驻红线 |
| [ADR-0024](harness/adr/0024-governance-history-split-dual-form.md) | 全局技能侧长期和项目仓历史文档混在一起；分「规则本体 N 侧同构 + 历史只留项目仓」 | 建立复杂构建管道或继续扩大同步例外白名单 | 发布给各宿主的全局目录保持零历史噪点的洁净分布 |
| [ADR-0025](harness/adr/0025-english-mirror-drift-governance-integration.md) | 需支持英文但不愿污染同构同步脚本；开辟顶级 `en/` 单向镜像轴配哈希检查 | 把 `en/` 混入 `skills/` 或修改双侧同步脚本语义 | 中文始终为唯一母本；更新中文须同步翻译并运行 `--stamp` |
| [ADR-0026](harness/adr/0026-proj-overview-derived-view-route.md) | 治理文档增多让人失控；确立只读派生掌控视图 `proj-overview`（2026-12 升 v3 双格式） | 强删已有治理文件或把逻辑硬塞入 `doctor-harness` | 视图永远从属于源文件，不能拿总览当修改依据 |
| [ADR-0027](harness/adr/0027-unified-state-model-projection-oneway.md) | 多处手写计数与进度必定漂移；建单一状态模型单向投影各入口围栏 | 把所有现有状态文档粗暴合并成单一文件 | AI 只以 `state.json` 为准，禁止直接手改 `psm` 围栏 |
| [ADR-0028](harness/adr/0028-project-state-skill-family-tenth.md) | 状态机缺专门执行载体；独立入库第 10 个基础设施型 skill `project-state` | 混入 `doctor-harness` 或只留纸面规范不建脚本 | 实体登记、树节点推进与状态断言全由该包内置脚本承接 |
| [ADR-0029](harness/adr/0029-sqlite-write-medium-trust-anchor.md) | 纯手改 JSON 无法在写入时拦截幻觉值；用 SQLite 作写介质信任锚再导出 JSON | 全权手改 JSON 或将 SQLite 降格为只读旁路 | 所有实体状态修改须走 `state-db.py`，非法枚举当场报错拒绝 |
| [ADR-0030](harness/adr/0030-host-bootstrap-skill-family-eleventh.md) | 跨多工具配置缺少引导入口；增第 11 个工具型 skill `host-bootstrap` 管矩阵与落装 | 拆分安装/引导两 skill 或硬塞进对内治理工具 `doctor` | 宿主工具原语映射唯一以 `HOST-MATRIX.json` 为准 |
| [ADR-0031](harness/adr/0031-iron3-information-loss-layering.md) | 「绝对不删」造成体系无限膨胀；将铁律 3 分层为「决策理由永存、载体本体可退役」 | 保持载体永不清理或全交 git 历史不建索引台账 | 硬遗忘必进 `waste/` + 六字段台账 + 人工批准，AI 禁擅自删 |
| [ADR-0032](harness/adr/0032-decision-tiering-default-delegation.md) | 全量确认诱发人工麻木；上线四级风险标 + 预勾默认开 + `delegation.md` 破冰 | 继续默许全关选项且靠主观自由裁量风险等级 | 单向门与广影响改动强制显式高亮，预勾不取代高风险裁决 |
| [ADR-0033](harness/adr/0033-cross-host-meta-methodology-architecture.md) | 分发包重度耦合单一工具名与长描述；转抽象意图 + 自包含脚本 + 预算/同步严格门禁 | 编写编译生成脚本为各宿主产不同版本 `SKILL.md` | 所有分发文件禁现单宿主硬编码、过时日期或超大单篇膨胀 |
| [ADR-0034](harness/adr/0034-dual-modality-info-architecture-and-overview-v3.md) | 热入口混装审计长表且总览被上限截成目录树；确立冷热三分野 + 无上限 MD/HTML 双视图 | 全仓铺设 `-human`/`-ai` 双写文件或靠粗暴折叠硬撑 | 热入口只留未完/活项；总览恢复分层架构 BFS 与穿透式 DFS |
| [ADR-0035](harness/adr/0035-four-epistemic-guardrails-and-intent-routing.md) | AI 默认顺从有偏差的问题前提且少二阶推演；四认知护栏入核 + 四自然意图导览 | 为问题定性额外增加一轮交互弹窗，或并入旧维度冲淡二阶推演 | 每次重要设计、单点钻研与排障皆内建问题重审与复杂度对冲 |
| [ADR-0036](harness/adr/0036-governance-slimming-gate-and-engine-fences.md) | 多脚本碎片、正则反噬、内部翻译税与引擎手动对行负担重；立 `gate.py` + 收口 i18n + 引擎围栏 | 合并各 skill 私有脚本进单文件，或保留全仓强阻断翻译 | 日常交付经 `gate.py check` 单表验收，公共引擎段由围栏单向同步 |

</details>

<details>
<summary><strong>点击展开：全部 20 条活体待决与观察项（OPEN-DECISIONS.md）完整清单</strong>（卡点 / 占位方案 / 触发信号 · 另 16 条已收口归档）</summary>

> 说明：以下为当前仍处于 `open` 或 `观察中` 状态的 20 个事项；16 个已收口结论已归入 [`harness/OPEN-DECISIONS-ARCHIVE.md`](harness/OPEN-DECISIONS-ARCHIVE.md)。

| 编号与锚点 | 状态 | 核心卡点 | 当前可逆占位方案 | 具体重访触发条件 |
|---|---|---|---|---|
| [OD-1](harness/OPEN-DECISIONS.md#od-1-脱敏发布门槛单向门--需人逐行审查) | `open` | 脚本扫不出上下文里的语义隐私泄露，开源推送不可逆 | `desensitize.py` 0 命中 + 人工逐行复审 + 提交前AI自查映射表 | 每次公开推送或大版本更新发布前 |
| [OD-2](harness/OPEN-DECISIONS.md#od-2-方法论可迁移到通用工具是未验证假设) | `open` | 批次 1–2 已脱单一宿主绑定，但尚未在外部真实代码仓跨工具完整跑通 | 四宿主本机已落装并完成仓外脚本自测，文档明确边界声明 | 在真实业务代码仓跨 ≥2 个宿主跑通完整闭环时收口 |
| [OD-3](harness/OPEN-DECISIONS.md#od-3-维护承诺对冲单向门) | `open` | 个人精力有限，开源后难承受高响应 SLA 预期 | `README` 明确标示实验性个人维护；精力不足可退回纯文章 | Issue 超出处理能力或连续 >3 个月停更 |
| [OD-4](harness/OPEN-DECISIONS.md#od-4-方法论文章的母本同步) | `open` | 作者散落的历史文章外部副本可能随时间与本仓脱节 | 本仓 `methodology_v5` + `philosophy_v7` 定为唯一正典 | 正典版本再度迭代或外部副本显式宣告退场 |
| [OD-6](harness/OPEN-DECISIONS.md#od-6-差异化主张待市场验证) | `open` | 「文章 + 可运行 skill 一体化」差异化尚未经真实外部采用者检验 | 首页开篇显式声明定位与四大自然意图 | 发布后看用户反馈、冷读者 5 分钟试用表现 |
| [OD-7](harness/OPEN-DECISIONS.md#od-7-早期未脱敏副本的暴露面已发生) | `open` | 作者更早期的另一公开项目中曾存在未脱敏副本且历史难撤 | 另一项目副本暂不动，本仓 README 坦诚说明历史边界 | 若决定清洗历史项目或引发实际隐私反馈 |
| [OD-10](harness/OPEN-DECISIONS.md#od-10-skill-家族分发洁净vs-dogfood-期保留) | `观察中` | 分发包希望零历史噪音，自举期仍需留痕溯源 | 全局侧分发洁净，项目仓通过 `DESIGN`/`CHANGELOG` 留历史 | 全系列正式打包独立发布并联合脱敏门审查 |
| [OD-16](harness/OPEN-DECISIONS.md#od-16-harness-分层可选档questionnairesadr重访触发) | `观察中` | 当前 `adr/` 平铺 36 份未按主题建子目录，未来可能检索困难 | `questionnaires/archive` 已按主题聚合；`adr/` 暂平铺 | 归档检索实际受阻或决策数继续膨胀触发重构评估 |
| [OD-17](harness/OPEN-DECISIONS.md#od-17-doctor-harness演进是常态假设的使用率验证) | `观察中` | 怀疑低频演进项目中该 skill 会沦为一次性脚本而非日常工具 | 仅收口规则、迁移、校验与治理记录四项轻量职责 | 连续 3 个月零调用或收到外部跨项目反馈 |
| [OD-18](harness/OPEN-DECISIONS.md#od-18-学科挂接完整性回顾触发双向门) | `观察中` | 引入新实践时可能发现哲学正文漏挂强支撑学科 | 核心四学科留哲学，全景映射图沉淀在 `CONTEXT.md` | 用户主动发起或新增核心方法支撑学科超过 6 个 |
| [OD-19](harness/OPEN-DECISIONS.md#od-19-形式化-vv-缺口黑盒结果可独立验证对策缺失双向门) | `open` | 缺系统性形式化覆盖率与机器验证矩阵，靠手工测试和自验兜底 | 风险分级最低保障：可逆改动跑客观测试，单向门必人审 | AI 生码比例显著提升或出现人工漏审引发的生产事故 |
| [OD-20](harness/OPEN-DECISIONS.md#od-20-核心文档分层深度完整-level-123-还是最小治理切片双向门) | `观察中` | 核心规则仍有少量跨文件分散，多文件同步耗费人力 | 先用验证卡与反向引用扫描守底线，不盲目大重构 | 多份正典互引继续出错或维护成本持续失控 |
| [OD-22](harness/OPEN-DECISIONS.md#od-22-skill-生态位与命名路由表双向门) | `观察中` | 三个 grill 相关 skill 名字相近，纯靠名称仍有误触发可能 | 保持现有命名避免破坏引用，靠四大意图与生态位表导流 | 出现重复误触发事件或错误产物实锤 |
| [OD-23](harness/OPEN-DECISIONS.md#od-23-delegate-pilot-与可控性验证双向门) | `观察中` | 白名单放权刚破冰运行，尚缺长周期收回与疲劳度定量对比 | 启用 strict 三类基础授权，日志全文纳发布人工审计 | 满 3 次典型运行或 30 天窗口到期交 `retro` 总结 |
| [OD-26](harness/OPEN-DECISIONS.md#od-26-grill-q-问卷质量数据管道形态处理报告内嵌-vs-独立台账双向门--provisional) | `观察中` | 压测题跑偏率与逃生舱率是嵌在报告里还是单建台账待定 | 暂内嵌报告尾部质量节，同类问题出现 ≥2 次再升格 | 跨波人工汇聚困难或反复跑偏漏检 |
| [OD-28](harness/OPEN-DECISIONS.md#od-28-design-q-规格修订自检清单待第二次规格矛盾实锤再升格双向门--观察项) | `观察中` | 修订多份引擎文档规则时人工防矛盾，缺独立回归清单 | 先靠公共围栏 sync 消减重复，人工复核交叉条款 | 再抓出第 2 次规格条款互打的实证事件 |
| [OD-29](harness/OPEN-DECISIONS.md#od-29-信息生命周期单向只增保鲜压缩退役机制缺口双向门) | `open` | 体系虽立硬遗忘规程且今日首次退役 3 份镜像，缺真业务大清理演练 | 热入口剥离与硬遗忘规则已上线，`F073` 真实试点待条件成熟 | `b` 级实锤试点连带回退演练完整走通并校准阈值 |
| [OD-34](harness/OPEN-DECISIONS.md#od-34-state-sqlite-db-轨-dogfood-有效性写介质信任锚实战验证待实证双向门--2026-11-01-state-sqlite) | `观察中` | SQLite 约束写入在真实高频长程中究竟是拦截幻觉还是制造误拒 | `state.json` 恒为底线恢复源，保留随时切回 JSON 通道 | 出现连续 2 次误拒或 30 天查询功能零使用 |
| [OD-35](harness/OPEN-DECISIONS.md#od-35-design-q-缺显式终止本方向kill出口观察项--双向门--2026-11-07-external-benchmark) | `open` | 问卷中途人发现方向错误时，缺少正式宣告终止并留痕的出口 | 在 `L0` 自检补充可行性质疑提示，暂不改多层格式 | 出现第 2 次实际中途想 kill 却被迫兜圈的事件 |
| [OD-36](harness/OPEN-DECISIONS.md#od-36-方法论效果叙事的证据等级边界双向门--2026-11-07-external-benchmark) | `open` | 行为指标只能证明顺畅度，无法直接证明生产力真实提速 | 在文档明确标出「行为指标不等于生产力测量」边界 | 启动外部对照计时或成文发布核心效果段落 |

</details>

---

## 七、关键演进里程碑脉络

1. **2026-07 · 建仓与第一支柱补核**：建立唯一事实源与混合授权（[ADR-0001](harness/adr/0001-source-of-truth.md)–[0003](harness/adr/0003-release-form.md)）；`methodology` 升 `v3` 将「对抗 AI 幻觉式决策」树立为第一支柱机制层。
2. **2026-08 上旬 · 结构拆分与四视角成型**：`docs/methodology` 拆出哲学/方法论/实操三块，确立个人受众与三区目录分离（[ADR-0007](harness/adr/0007-methodology-three-way-split.md)–[0009](harness/adr/0009-repo-entry-and-spec-priority.md)）；补入安全科学去黑盒第四视角与四项不可裁剪底线。
3. **2026-08 中下旬 · 分层与双侧洁净制**：`design-Q` 废除僵化三段论转向 `LN` 数字层级（[ADR-0022](harness/adr/0022-design-questionnaire-digital-levels.md)）；`SKILL.md` 剥离历史与叙事保持轻量，建立 `en/` 镜像漂移检查线。
4. **2026-09 至 11 上旬 · 基础设施与减负破冰**：增设人读掌控视图（[ADR-0026](harness/adr/0026-proj-overview-derived-view-route.md)）、`project-state` 状态机 + SQLite 写锚（[ADR-0027](harness/adr/0027-unified-state-model-projection-oneway.md)–[0029](harness/adr/0029-sqlite-write-medium-trust-anchor.md)）、`host-bootstrap` 跨工具落装、`铁律 3` 分层退役与分级预勾放权破冰（[ADR-0031](harness/adr/0031-iron3-information-loss-layering.md)–[0032](harness/adr/0032-decision-tiering-default-delegation.md)）。
5. **2026-12 上旬 · 跨工具解耦与双模重构（今天）**：先通过批次 1–2 完成 11 个 skill 抽象意图解耦与预算门禁（[ADR-0033](harness/adr/0033-cross-host-meta-methodology-architecture.md)）；今日进一步落地冷热信息拆分与双格式总览（`ADR-0034`）、四认知护栏与四意图导览（`ADR-0035`）、以及 `gate.py` 统一门禁与引擎公共围栏（`ADR-0036`）。详情可查 [CHANGELOG.md](CHANGELOG.md) 与 [STATUS-LOG.md](harness/STATUS-LOG.md)。

---

## 八、问题导向检索索引（「我想找 / 改 / 验 X → 去 Y」）

| 我想做什么 | 直接打开的目标与动作 |
|---|---|
| **快速上手选用 11 个 skill 之一** | 看 [practical_v1.md](docs/methodology/practical_v1.md) 或 [README.md](README.md)「四大自然意图速查表」 |
| **理解某术语或哲学立论来源** | 查 [harness/CONTEXT.md](harness/CONTEXT.md)（词典与外源概念对照）与 [philosophy_v7.md](docs/methodology/philosophy_v7.md) |
| **搞清当前还没干完什么、卡在哪里** | 看 [TODO.md](TODO.md)（未完待办）与 [OPEN-DECISIONS.md](harness/OPEN-DECISIONS.md)（20 活项） |
| **改完某个 skill 后同步给 4 个本机工具** | 先跑 `python3 scripts/gate.py sync-skills --from-repo`，再跑 `python3 scripts/gate.py check` |
| **改完公共问卷引擎（format/processing）** | 只改 [design-questionnaire](skills/design-questionnaire/) 围栏内正文，然后跑 `python3 scripts/gate.py sync-engine` |
| **登记新文件 / 查某文件的语义状态** | 调用 `python3 skills/project-state/scripts/state-db.py`（禁手改 `state.md` 与 `psm` 围栏） |
| **把已废弃文件移出活区留痕** | 移入 `waste/` 并写 [waste.log](waste/waste.log) 六字段，再调 `state-db.py retire <path>` |
| **检查全仓库是否达到可发布/可提交状态** | 一键运行 `python3 scripts/gate.py check` 并执行发布前人工语义脱敏复核 |
| **溯源某条已完成批处理流水或已收口 OD** | 翻冷库 [STATUS-LOG.md](harness/STATUS-LOG.md) 与 [OPEN-DECISIONS-ARCHIVE.md](harness/OPEN-DECISIONS-ARCHIVE.md) |
