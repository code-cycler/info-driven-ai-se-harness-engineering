---
mode: feature
wave: 0
stage: L0-vision
created: 2026-11-01
status: archived
---
# 问卷 feature-host-bootstrap L0-vision W00 · Preview(决策默认值 yes/no 速答)

> **本波是 preview 预答层**(独立 wave 0):把 AI 有明确默认倾向的决策点逐条列出,人只做 yes/no 速答。
>
> **作答规则**:
>
> - **预勾选 = opt-in 开关**(opt-in 默认关):仅当你启动本 skill 时明确说「预勾选」,要点才预勾 `[x]`(勾 = 采纳默认);未启用时全部 `[ ]`,人逐条作答
> - **取消勾选(留空)= 不采纳** → 该要点转入 W01 单独拷问(出选项深究)
> - **单向门要点(发布 / 删除 / 花钱 / 脱敏等不可逆)永不预勾**,强制人逐条显式勾选确认
> - 本波**不用 🤔**(yes/no 二选一,无中间态);真定不了 → 取消勾选即可,转 W01 深究
> - 若「大体同意但要改一两处」 → 取消勾选,转 W01 时在深究题里给自定义值
>
> 默认来源标注于〔〕。

## 出题依据 · 已核实事实与外部调研快照(2026-11-01)

**仓内已核实**:

- [TODO.md:42](../../../TODO.md) = 本 feature 立项位(用户裁决「下个 feature」),三条适配实据(入口文档差异 / sync-check 锚点漂移 / hooks 事件集差异);
- [OD-2](../../../docs/OPEN-DECISIONS.md):「方法论可迁移」= 未验证假设;依赖边界已盘(AskUserQuestion 18 处 / subagent 4 处仅 design-Q、grill-Q / SKILL.md 加载);doctor-harness、proj-overview 无依赖;
- [project-state SKILL.md](../../../skills/project-state/SKILL.md)「初始化三模式与能力探测」= 预留接口:三能力位(hooks·事件集+runner 实效 / subagent·可派 / skill·机制)+ 降级矩阵(无 hooks → DoD 三问;无 subagent → 主 agent 自扫;全无 → 纯 DoD)+「事件存在 ≠ runner 生效」教训;
- [p0-hooks-evidence.md](../design/project-state-machine/p0-hooks-evidence.md) 第 2 节 = hooks 事件集差异表(ZCode 七事件无 SessionEnd;Claude Code 严格超集)。

**外部调研快照**(web 检索,2026-11-01;**未装实测**,装后以能力探测为准——故 #11/#12 按「不硬编码产品名」设计):

| 工具                  | 入口文档                                                | skills 机制                                                   | subagent                          | hooks                                                        | 备注                                               |
| --------------------- | ------------------------------------------------------- | ------------------------------------------------------------- | --------------------------------- | ------------------------------------------------------------ | -------------------------------------------------- |
| ZCode                 | AGENTS.md                                               | `~/.zcode/skills/` SKILL.md                                 | 有                                | 七事件(runner 实效存疑,P0 实测)                              | 本会话现场;本仓库当前实证宿主                      |
| Claude Code           | CLAUDE.md                                               | `~/.claude/skills/`                                         | 有                                | 事件集 = ZCode 严格超集                                      | 方法论原生验证环境                                 |
| Codex CLI(OpenAI)     | AGENTS.md(分层发现+全局,`codex debug agents-md` 可查) | 官方采纳 SKILL.md 标准(项目级 + 用户级 `~/.agents/skills/`) | 一等(`/agent`)                  | SessionStart/SessionEnd/Stop/PreToolUse/PostToolUse + notify | `~/.codex/config.toml`                           |
| dsh(DeepSeek Harness) | **未确认**                                        | **未确认**(一切皆插件,Cordis 框架)                      | 多 agent 编排                     | **未确认**                                             | npm `@deepseek-ai/dsh`                           |
| pi(pi.dev)            | **未确认**(有 project context files)              | skills + extensions + prompt templates                        | 经 extension(类 Claude Code 编排) | **未确认**                                             | minimal harness,15+ provider                       |
| hermes(Nous Research) | **未确认**                                        | 自创建 skills(经验学习型)                                     | 委托 Claude Code/Codex 做编码     | **未确认**                                             | 消息网关入口(Telegram/Discord 等);orchestration 型 |

来源:[openai/codex](https://github.com/openai/codex)(含 [issue #6149](https://github.com/openai/codex/issues/6149)、[discussion #3898](https://github.com/openai/codex/discussions/3898))· [pi.dev](https://pi.dev) / [earendil-works/pi](https://github.com/earendil-works/pi) · [nousresearch/hermes-agent](https://github.com/nousresearch/hermes-agent) · dsh = DeepSeek Harness(web 检索快照)

## 决策默认值清单

### A · 定位与触发

- [X] **1 定位 = 环境落地引导器(三合一)**:把本项目(10 skill + 方法论约定)应用到新工作环境——移植(宿主能力适配)+ 落装(skills 分发 + 入口文档)+ 引导(按宿主适配的使用指引)三段一个 skill 全链覆盖;家族第 11 成员,横切工具型(proj-overview / project-state 同款定位,不进五环节闭环)〔面板裁决三合一 + TODO #42「设计一个适配 skill」〕
- [X] **2 「新工作环境」操作定义 = 三轴任意变更**:宿主工具轴(新工具如 codex)/ 机器轴(换机重装)/ 项目轴(同环境新项目首次采用)——三轴可组合,任一轴变更即为本 skill 场景〔面板裁决自然延伸;TODO 三条实据均为工具轴〕
- [ ] **3 触发词**:「新环境落地」「装到 XX 工具上」「初始化工作环境」「适配 XX」「换机器了怎么装」「体检一下环境」〔家族触发词风格先例〕
- [X] **4 与既有 skill 边界三分**:doctor-harness = 仓内 harness 治理(对内)↔ 本 skill = 本项目向外落地(对外);能力探测的权威在 project-state(host 档案 + 三能力位),本 skill **调用不重造**;落装后各 skill 产物(delegation.md / feature_list 等)由各 skill 自行产生,本 skill 不代产〔ADR-0028 边界先例 + TODO #42 预留接口〕

### B · 落装内容与操作语义

- [X] **5 落装四件套**:① skills 分发(宿主 skills 路径探测 + 拷贝/软链)② 全局入口文档生成/编辑(路由指针 + 使用时机,给 AI 读)③ 项目级入口文档生成/编辑(AGENTS.md/CLAUDE.md 按宿主入口机制)④ skills-sync-check 宿主路径适配(现锚 `~/.claude/skills/` 与多宿主现实漂移,TODO 实据②)——每件的内部结构进 L1 契约〔README 安装节 + TODO 实据〕
- [X] **6 (单向门气质)入口文档操作语义 = 只追加/合并不覆盖**:已有内容一律保留,本项目内容以标记区(如注释围栏)注入;检测到语义冲突 → 提议 + 人裁决,绝不静默改写他人内容〔铁律 8「删除前 diff 抢救」精神外推 + 铁律 1 AI 不替人决策〕
- [X] **7 skills 安装软链优先**:软链 → git pull 即自动跟进(README 先例);宿主不支持软链(或 Windows 类环境)→ 降级拷贝 + 升级提醒义务(CHANGELOG 变更 → 重拷提示)〔README「更新」节先例〕
- [X] **8 能力探测 = 全复用 project-state 抽象**:三能力位 + host 档案(`harness/state/`)+ 降级矩阵,本 skill 不建第二套探测;探测实测优先于文档宣称(「事件存在 ≠ runner 生效」教训内化为本 skill 的探测纪律)〔ADR-0028 + p0-hooks-evidence〕

### C · 核心场景

- [X] **9 场景四条**:① 新宿主从零落地(如 codex:探测 → 装 skills → 写入口 → 出使用指引)② 同工具新机器重装 ③ 部分落装环境体检(探测现状 → 差距清单 → 补齐)④ 多宿主并存(一机多工具:skills 单源多投 + 入口文档各宿主各维护 + sync-check 多锚)〔三轴定义展开〕
- [X] **10 每次落地产出三件可验证产物**:落地清单(做了什么/没做什么)+ 能力探测报告(三能力位结论 + 降级决定)+ 宿主适配使用指引(skill 触发词 × 宿主差异注记)〔验收可独立验证要求〕

### D · 边缘场景(本 feature 点名重点)

- [X] **11 能力降级矩阵增第四级「无 skill 机制」**:project-state 三级之外(无 hooks / 无 subagent / 全无),宿主无 SKILL.md 加载机制时(dsh/hermes 未确认)→ 默认态度 = **明示告知不可完整落地 + 给出降级路径建议**(如方法论约定内联进入口文档、skill 转 prompt 模板),不静默装一套跑不起来的东西;探测失败即报告,不猜〔「事件存在≠runner 生效」教训 + 铁律:不把计划建在未验证假设上〕
- [X] **12 入口文档名未知宿主 → 探测失败问人不猜**:已知矩阵(ZCode=AGENTS.md / Claude Code=CLAUDE.md / Codex=AGENTS.md 分层)进 L1 作初始种子;矩阵外宿主(dsh/pi/hermes)→ 探测 + 问人,确认后才写;种子矩阵是数据不是代码逻辑〔TODO #42「不硬编码产品名」裁决〕
- [X] **13 版本/冲突边缘两分**:目标环境已有旧版本本项目 skills → 覆盖前 diff 前置(一致才覆盖,不一致先抢救——铁律 8 全局侧语义外推到任意宿主);全局入口文档已有本项目旧标记区 → 版本对齐更新,仍走 #6 不覆盖语义〔铁律 8 + #6〕

### E · 验收标准

- [X] **14 验收 = 双宿主端到端 + 零硬编码**:≥2 真实宿主各走一次全链落地 dogfood(ZCode 重装体检算一个 + codex 从零落地算一个)+ 能力探测报告产出 + 六门全绿 + 探测/路径逻辑 grep 零产品名硬编码(种子矩阵以数据文件形态豁免)〔验收可独立验证 + TODO #12 精神〕
- [X] **15 验收含 OD-2 回写义务**:本 feature 落地 = OD-2 重访触发②「有人尝试移植」首次命中 → 验收清单含「OD-2 状态更新为:迁移假设获得首个实证(成功与失败都算证据)」〔OD-2 重访触发条件〕

### F · 风险与约束

- [X] **16 (单向门气质)写全局层前强制确认**:全局入口文档 / 全局 skills 目录 / 宿主配置文件 = 影响面超出单项目 → 每次写前 confirm(展示 diff 预览)+ 落地清单留痕;项目级写入走常规确认〔action-Q 语义 + #6〕
- [X] **17 规格膨胀克制**:SKILL.md 只装主流程与决策规则;宿主种子矩阵 / 入口文档模板 / 探测细节 / 降级矩阵全下沉 L1 与附属文件(模板/矩阵数据文件)〔ADR-0023 精简分层 + state-sqlite #12 先例〕

### G · 动机(feature 必答)

- [X] **18 动机锚定**:用户发起(要点 = 基于 landscape-audit 调研 + TODO 多工具适配,设计一个 skill 用于在新的工作环境中应用本项目,含全局/项目级 AGENTS.md 的编辑、各 skill 如何使用、充分考虑各维度的边缘场景)+ TODO #42 立项位(用户裁决「下个 feature」)+ OD-2 长期悬置待实证——L0 直引既有表述,不代写构想〔TODO #42 + 用户原话〕

## 补充声明

<任何想补充的话……没有就留空。agent 处理时必读> 3 要考虑绿地模式和棕地模式，本skill主要面向新采纳本方法论的用户

---

## 处理报告(2026-11-01,agent 生成)

**preview 统计**:勾选采纳 17 / 取消(留空) 1 / 转 W01 正式题 1;opt-in 开关 = 关(无预勾);单向门气质要点 2(#6 入口文档不覆盖 / #16 写全局前确认,均显式勾选采纳)。

**逐题去向**:

| # | 作答 | 去向 |
|---|---|---|
| 1 | ✅ | 采纳 → L0 目标与受众(三合一定位 + 家族第 11 成员横切工具型;受众表述待 W01-Q3 按补充声明修正) |
| 2 | ✅ | 采纳 → L0 目标与受众(三轴操作定义:工具/机器/项目) |
| 3 | ⬜ | 转 W01-Q1(触发词被否——补充声明揭示:须按绿地/棕地双模式重构,且主受众为新采纳者) |
| 4 | ✅ | 采纳 → L0 范围(边界三分:doctor-harness 对内 / project-state 探测权威 / 各 skill 自产) |
| 5 | ✅ | 采纳 → L0 范围(落装四件套;内部结构下沉 L1) |
| 6 | ✅ | 采纳 → L0 风险与约束(单向门语义:入口文档只追加/合并不覆盖,标记区注入) |
| 7 | ✅ | 采纳 → L0 核心场景配套(软链优先 + 拷贝降级 + 升级提醒义务) |
| 8 | ✅ | 采纳 → L0 范围(能力探测全复用 project-state,实测优先于文档宣称) |
| 9 | ✅ | 采纳 → L0 核心场景(四场景;③体检场景的「应有状态」基准转 W01-Q4 细化) |
| 10 | ✅ | 采纳 → L0 验收素材(三件可验证产物:落地清单/探测报告/使用指引) |
| 11 | ✅ | 采纳 → L0 范围与风险(降级矩阵增第四级「无 skill 机制」:明示不可完整落地,不静默装) |
| 12 | ✅ | 采纳 → L0 风险与约束(未知宿主探测失败问人不猜;种子矩阵 = 数据非逻辑) |
| 13 | ✅ | 采纳 → L0 风险与约束(旧版本覆盖前 diff 抢救;旧标记区版本对齐) |
| 14 | ✅ | 采纳 → L0 验收标准(双宿主 dogfood + 六门 + 零产品名硬编码 grep) |
| 15 | ✅ | 采纳 → L0 验收标准(OD-2 回写义务:重访触发②首次命中) |
| 16 | ✅ | 采纳 → L0 风险与约束(写全局层前强制 confirm + diff 预览 + 留痕) |
| 17 | ✅ | 采纳 → L0 风险与约束(规格膨胀克制:矩阵/模板/探测细节下沉 L1 与附属文件) |
| 18 | ✅ | 采纳 → L0 动机(直引用户发起原话 + TODO#42 立项位 + OD-2 悬置) |

**补充声明处置**:「要考虑绿地模式和棕地模式,本 skill 主要面向新采纳本方法论的用户」→ 两层含义分别承接:① 绿地/棕地双模式 → #3 触发词与主流程按模式分流的重构依据 → W01-Q1;② 主受众 = **新采纳本方法论的用户**(非作者自用)→ #1 定位的受众表述修正 + #10 使用指引产物的形态与深度 → W01-Q3。

**未验证假设台账**(跨波追踪):

| 假设 | 出处 | 涉及阶段 | 状态 |
|---|---|---|---|
| dsh / pi / hermes 的入口文档名、skills 机制、hooks 事件集 | W00 出题依据·调研快照 | L1 种子矩阵 | pending(装实测或用户补充) |
| codex 用户级 skills 路径 `~/.agents/skills/`(检索含 2026-04 发现回归的报道) | 同上 | L1 / dogfood | pending(落地 dogfood 实测) |
| ZCode hooks runner 实效(桌面版未生效) | 本仓 p0-hooks-evidence | host 档案 | verified(既有实测锚) |

**下一波候选**:W01 四题——Q1 触发词 × 绿地/棕地模式分流(#3 转来)/ Q2 落装粒度默认(最小切片 vs 全量)/ Q3 受众层次 × 使用指引产物形态(补充声明)/ Q4 体检场景差距基准(#9-③ 细化)。

**本层覆盖度**:L0 最小必含七项——目标受众(1/2 + W01-Q3 修正)/ 范围(4/5/8/11)/ 核心场景(7/9 + W01-Q1/Q4)/ 验收(10/14/15)/ 风险约束(6/12/13/16/17)/ 动机(18)/ L0 自检节(层文件定稿时落)。缺口集中四题,W01 毕即可定稿 L0。

**状态机更新**(P4 集成义务):本波产物 register(host-bootstrap W00 归档件 + W01 活跃件,实体 +2)+ 演进树 fork 节点 host-bootstrap(2026-11-01,自 state-sqlite 分出,双活;主线指针切换至 host-bootstrap——语义判断依据 = 用户本会话发起为当前工作焦点,state-sqlite 会话恢复时可切回,记入树节点 note 待人裁决)。
