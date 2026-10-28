# L1-contract-project-state.md · project-state-machine(项目状态机)

> 导览:① 位置与职责 = 契约层(L1-contract)——跨实现阶段稳定的状态机架构骨架:schema / 投影协议 / 状态树 / CRUD 集成 / 能力探测 / 断言判据 ② 覆盖:八域契约(L1-W00 21/21 + W01 六题:Q1–Q5 采 ★推荐 + Q6 裁决立 ADR-0027/0028);**⏳ 已全部清零** ③ 上下游:继承 L0 验收六条(全链硬约束,见 [L0](L0-vision-project-state-machine.md));约束 L2-build(分阶段落地)④ 契约项声明:三维 schema 取值 / 投影围栏与首期范围 / 树节点 schema / 双轨存储与主档结构 / 原语两组 / 四条断言与分级 / 四邻边界 / 降级矩阵 / 漂移修复两分法 = L2 硬约束
>
> 来源:[L0-vision-project-state-machine.md](L0-vision-project-state-machine.md)(上游)+ [L1 W00](../../questionnaires/feature-project-state-machine-L1-contract-w00.md)(21/21 采纳)+ [L1 W01](../../questionnaires/feature-project-state-machine-L1-contract-w01.md)(Q1–Q5 采 ★ + Q6 立两 ADR,2026-10-22)

## 模块与边界

**project-state(第 10 个 skill,工作名)只做四件事:状态模型 + CRUD + 断言 + 探测**——不做视图渲染(proj-overview 域)、不做布局治理(doctor-harness 域)、不做执行编排(long-running 域)。〔W00#16〕

四邻契约:

| 邻居 | 既有职责(不动) | 与状态机的关系 |
|---|---|---|
| doctor-harness | harness 布局治理 | 治理历史三件写入与归档 / 迁移操作 → 触发状态批量更新 |
| proj-overview | 人读派生视图 | **转只读消费方**:生成 PROJECT-OVERVIEW 时状态快照从状态机取数(现为 TODO 头部直引);SKILL 修订随实现期 |
| long-running | 执行编排 | feature_list.json 原样兼容;阶段收口时同步树节点;claude-progress.txt 不动 |
| design-Q / retro-Q | 生成式设计 / 复盘 | design-Q 第 4 步处理落盘尾加「状态机更新」子步;retro action items 落 TODO 时同步登记 |
| action-Q / grill-Q / grill-with-docs / delegate | 确认 / 压测 / 深钻 / 下放 | **不逐个改 SKILL**——其文件变更由「文件生命周期 + 归档事件」通用覆盖(反形式主义) |

skill 本体落 `skills/project-state/`(双侧同步);状态机主档落 `harness/state/`(ADR-0011 硬编码 harness 区,不污染项目根)。〔W00#17〕

内部四模块(状态模型 / CRUD / 断言 / 探测)= L2 拆阶段的依据。

## 接口契约(本节全部为 L2 硬约束)

### 状态 schema 三维最小集〔W00#1–3〕

- **角色 role** = 枚举:核心状态 / 治理 / 方法论 canonical / 设计套 / 问卷 / 代码 / 脚本 / 镜像 / 归档 / **其他**(「其他」兜底任意类型文件;新文件默认值)。
- **生命周期 lifecycle** = 枚举:草稿 / **生效**(新文件默认)/ 已收口 / 已退役。
- **新鲜度 freshness** = git 派生优先(最后提交距今);语义覆盖声明(「以 X 为准」)仅用于 git 派生不足的场景(如 PROJECT-OVERVIEW 以源文件为准)。
- 实体 = 文件相对路径(项目根起);增 / 删 / 改名事件从 git 派生(rename 自动追踪);维度组件可扩展(维度注册机制),首期只实装三维;**粒度 = 文件级**(节级锚点「文件#节」仅作引用定位,不进状态维度)。

### 演进状态树〔W00#7–9〕

- 树载体 = 状态机主档内 section(不另立文件);人读视图渲染为 mermaid 树。
- 节点字段:`id` / `类型`(feature / 阶段 / 探索分支)/ `标题` / `状态`(活跃 / 合并 / 挂起 / 废弃)/ `起止时间` / `链接`(设计套 · 问卷 · TODO 块);**主线指针唯一**;分支记录合并点;废弃分支记**死亡快照**(补测式,从 git / TODO 事后可判,复用 CONTEXT 既有语义)。
- worktree 多线程并行开工 = 登记分支节点;逻辑分支与物理分支解耦(git 仅 main 也能有逻辑分支)。

### 状态存储双轨〔W00#18–19〕

- `harness/state/state.json` = 机读主档(**AI 读事实源**:实体状态 + 状态树 + 宿主档案;断言脚本消费)。
- `harness/state/state.md` = 人读派生(覆盖式生成,按需人读)。
- git 机械状态不入档(查询时实时派生);覆盖式更新,**git 即版本**(同 feature_list.json 先例,不适用 `_vN` 文件版本规则)。
- **主档顶层结构(W01-Q2)**:四顶层——`meta`(schema_version + 生成时间)/ `entities`(实体状态表,键 = 文件路径)/ `tree`(状态树节点 + 主线指针)/ `host`(宿主档案);**键序稳定硬约束**:entities 按路径排序、tree 按 id 排序(降低 git 合并冲突面,为并发打底);**不加 events 事件日志**——git 提交即状态变更史,主档内再记 = 双写事件史,违背单源化初衷。

### CRUD 操作接口〔W00#10–13〕

| skill | 集成点(调用方向:skill → 状态机) |
|---|---|
| design-Q | 第 4 步「处理与落盘」尾部「状态机更新」子步(本波产物全部登记:问卷 / 层文件 / ADR / OD / CONTEXT / TODO);层闸门通过 = 树节点状态更新 |
| long-running | feature_list.json 原样保留;阶段收口同步树节点(节点 ↔ feature 映射);claude-progress.txt 不动 |
| retro-Q | action items 落 TODO 时同步登记;retro 文档生命周期登记 |
| doctor-harness | 治理历史三件写入 + 归档 / 迁移操作 → 批量状态更新 |
| proj-overview | 只读消费(状态快照取数) |
| 其余四 skill | 无专门步骤(文件生命周期 + 归档事件通用覆盖) |

**操作原语两组(W01-Q1,操作即状态迁移)**:

- **实体组**(对象 = 文件实体):`register`(新文件登记)/ `query`(单实体 · 按维度过滤 · 树查询)/ `update`(状态字段更新)/ `retire`(退役标记,非物理删——呼应「不设计遗忘」占位)/ `batch-scan`(子代理批量回填入口,每会话末高频路径)。
- **树组**(对象 = 工作流单元,与节点状态四值一一对应):`fork`(开分支,worktree 开工 = fork)/ `merge`(合并入主线,记合并点;层闸门通过 = merge)/ `suspend`(挂起)/ `kill`(废弃 + 死亡快照)。

**多会话并发(W01-Q4)**:无锁;各 worktree 各自更新本地主档,merge 时 git 合并;json 冲突(键序稳定大幅降低概率)本身 = 升人裁决信号(对齐漂移修复的文件-现实路径);tree 分支节点按 id 隔离,冲突概率天然低——与「逻辑 / 物理分支解耦 + git 即版本」同构,零新增概念。

### 投影写入协议〔W00#4–6〕

- **单向**:状态机 → 载体;载体中派生区以 HTML 注释对显式围栏(`<!-- psm:begin -->` / `<!-- psm:end -->`);**围栏内手改 = 断言失败**(判漂移);围栏外人写区不碰。
- **首期写入两处**:TODO 头部(当前状态一行 + 下一步主线)+ CLAUDE.md 仓库状态节;README 计数 / philosophy·practical 计数句 / PROJECT-OVERVIEW 三处首期**只读侧断言**(不自动写入),写入面随 dogfood 分批扩容(高 stakes 已人确认:canonical 写入风险压后,读侧断言已解 OD-30 痛点)。
- **写时机 = 状态机更新同事件触发**(对齐铁律「即时沉淀不批处理」),无定期重生成概念。
- **指针行 + 自声明行(围栏内固定,grill W01 Q1/Q5)**:围栏内容固定含 ① 指针行「全量机器状态见 `harness/state/state.json`(人读见 `state.md`)」② 自声明行「生成时间戳 + 以 state.json 为准」——消费方(AI / 人)自校验新鲜度,零成本覆盖全环境(含无 hook 宿主);**入口文档适配注**:指针与投影落点随宿主 AI 默认入口文档走(ZCode = AGENTS.md,其已路由至 CLAUDE.md / Claude Code = CLAUDE.md;各工具默认读文档不同,跨工具差异属适配 feature,grill W01 Q1 ✍️)。
- **人的写通道(双通道,grill W01 Q2)**:对话发起为正道(人裁决内容、project-state 执行 update 并留痕);手编 state.json 为透明兜底(工具脚本容忍并重排键序)——与「人决策 AI 执行」分工一致,不把人锁死在 AI 可用性上。

## 能力探测与降级〔W00#14–15〕

- 三能力位:**hooks**(事件集)/ **subagent**(可派)/ **skill**(机制);宿主档案 = 能力组合。
- 降级矩阵:无 hooks → DoD 三问;无 subagent → 主 agent 自扫;全无 → 纯 DoD。
- 首批宿主档案:ZCode(七事件,实证)/ Claude Code(**未验证假设**:SessionEnd 等事件集差异,L2 实测)/ 未知宿主(全降级)。
- 探测 = project-state 初始化时一次探测;宿主档案缓存 `harness/state/`(人可见可改);环境变更手动重探。

## 断言判据〔W00#20–21〕

| # | 断言 | 级别 |
|---|---|---|
| ① | 派生区一致性(投影围栏区 vs 主档) | **阻断**(commit 门禁) |
| ② | 家族计数单源(读侧断言;接管 audit-check 对应检查) | 提醒 |
| ③ | 会话改动登记率(Stop / DoD 收口时核) | 提醒 |
| ④ | feature_list ↔ 状态树映射 | **阻断**(commit 门禁) |

- commit 门禁路径:pre-commit hook(有 hook 环境)/ 提交前手动跑(兜底)。
- **脚本载体(W01-Q5)= 新建 `scripts/state-check.py`**:四条断言全新逻辑族(围栏一致性 / 登记率 / 映射 / 计数单源);断言②落地时从 audit-check.py 删除对应计数检查段,并在两脚本头部注记职责迁移(显式留痕);门禁跑两脚本(audit + state),提交成本可忽略。
- **断言②接管语义(grill W01 Q6)**:接管后以**状态机树 / 实体统计为源** vs 全仓计数表述;skills/ 实数仍由 audit-check 存量段兜底至 P6 删除——接管 ≠ 换数据源为 skills/ 实数。
- i18n:state.json / state.md 均不进 TRANSLATABLE(内部工作文件,同 STATUS-LOG 定位);对外可感知变更仍走根 CHANGELOG 中英双落。

## 部署运维

- **初始化三模式**(承 L0):绿地 = design-Q init 时随 L0 落盘建立;已治理棕地 = doctor-harness 第八节存量改造 + 状态回填(缺项 `<!-- 待补 -->` 不代写);未治理棕地 = 状态机独立先行(最小 = 一份状态清单)。
- **漂移修复协议(W01-Q3,两类漂移两分法)**:**文件-文件漂移**(载体 vs 状态机不一致)→ 状态机权威,自动修载体围栏区(或子代理修),修复记录留痕;**文件-现实漂移**(状态机 vs 项目实际不符)→ ADR-0016 最小状态协议「疑似失效 → 暂停采用 → 人裁决」,暂停相关断言并升人裁决。断言脚本可机械区分两分(围栏区不一致可自动修 / 主档与 git 事实矛盾升人)。分流注记已进 CONTEXT「两类漂移」节。

## 全局选型与被否决项

| 决策点 | 选用 | 被否决 | 否决理由 / 出处 |
|---|---|---|---|
| 记录义务 | 全文件强制 + 分级拦截 | 三层义务分层 | 用户推翻(L0-W00#7 留空 + 补充声明①) |
| 机械状态 | git 派生 | 状态机自记机械状态 | 重造零价值(入口闸门 Q3) |
| 状态树 | 逻辑树 | git branch 镜像 | 本仓库实测仅 main(L0-W00#8) |
| 存储 | json + md 双轨 | md 单轨 / json 单轨 | AI 读强制 + 人读不确定(L1-W00#18) |
| 投影范围 | 首期两处写入 + 三处读侧断言 | 全五处首期写入 | canonical 单向门风险压后(L1-W00#5 高 stakes 人确认) |
| skill 落点 | 第 10 个独立 skill | 并入 doctor-harness / 纯规范不成 skill | 职责混淆 / 无执行体(L0-W00#15) |
| 环境适配 | 能力探测抽象(三位) | 双产品名单 / 逐工具攒名单 | 适配 feature 需重构(L0-W01-Q6) |
| hook 事件 | ZCode `Stop`(实证) | 依赖 SessionEnd | ZCode 无此事件(实测修正,OD-31 措辞随之修正) |
| 版本策略 | 覆盖式 + git 即版本 | `_vN` 文件版本 | 同 feature_list.json 先例(L1-W00#19) |
| 状态粒度 | 文件级 | 节级状态 | 成本 >> 收益,无实锤痛点(L1-W00#3) |
| 治理路径 | 统一状态模型 + 投影 | 轻量治理(hooks + 断言增强,无统一模型) | 断言无单源可断(仍对五处双写源,只检不治);Stop hook 无权威数据源只能泛化提醒;OD-30 根因(双写)不除(grill-project-state-machine W01 Q4,2026-10-22) |

## ADR 识别(三条件核对:难逆转 + 缺上下文困惑 + 真实权衡;W01-Q6 人裁决)

**立档两条**:① [ADR-0027 统一状态模型与投影单向化](../../adr/0027-unified-state-model-projection-oneway.md)(ADR-0016 边界的 skill / 实操层延伸,载体权威关系重构);② [ADR-0028 第 10 个 skill(project-state)入库与四邻边界](../../adr/0028-project-state-skill-family-tenth.md)(OD-30 重访触发②命中,家族 9→10 联动锚定)。
**不立两条(已留痕)**:全文件强制记录 + 分级拦截 → 随 ADR-0027 后果节承载;双轨存储 + git 即版本 → 本层选型表留痕(双向门、无困惑风险)。
