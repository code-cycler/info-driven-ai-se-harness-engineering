---
mode: feature
wave: 0
stage: L1-contract
created: 2026-10-22
status: archived
---
# 问卷 feature-project-state-machine L1-contract W00 · Preview(决策默认值 yes/no 速答)

> **归档摘要(2026-10-22 处理,同日归档)**:21/21 全采纳(0 留空,补充声明空);落盘 → [L1-contract-project-state.md](../../../design/project-state-machine/L1-contract-project-state.md)(新建:模块与边界 / 接口契约五子节 / 能力探测 / 断言判据 / 部署运维 / 选型与被否决项十行 / ADR 识别);六个开放点转 W01(操作原语 / 主档结构 / 漂移修复 / 并发 / 脚本载体 / ADR 识别);处理报告全文见文件尾部。

> **本波是 preview 预答层**(独立 wave 0):把 AI 有明确默认倾向的决策点逐条列出,人只做 yes/no 速答。
>
> **作答规则**:
>
> - **预勾选 = opt-in 开关**(opt-in 默认关):本波未启用预勾,全部 `[ ]`,人逐条作答;勾 `[x]` = 采纳默认按默认落盘
> - **取消勾选(留空)= 不采纳** → 该要点转入 W01 单独拷问(出选项深究)
> - **单向门要点(发布 / 删除 / 花钱 / 脱敏等不可逆)永不预勾**;本波一条高 stakes 双向门要点(#5 首期投影范围)已附推理
> - 本波**不用 🤔**(yes/no 二选一,无中间态);真定不了 → 取消勾选即可,转 W01 深究
> - 若"大体同意但要改一两处" → 取消勾选,转 W01 时在深究题里给自定义值
>
> 默认来源标注于〔〕;高 stakes 要点附一句推理。
>
> **L1 入口闸门已确认(2026-10-22)**:契约层八域全进(schema / 投影协议 / 状态树结构 / 9 skill 集成点 / 能力探测 / skill 边界 / 存储格式 / 断言判据)。上游 L0 已收口归档;台账 pending 项「ZCode Stop hook 实配」按闸门裁决在 #14 标注未验证假设、L2 P0 实测。

## 决策默认值清单

### 域① schema 三维最小集(L0 契约:角色 / 生命周期 / 新鲜度)

- [X] **1 三维定名与取值**:角色 role = 枚举(核心状态 / 治理 / 方法论 canonical / 设计套 / 问卷 / 代码 / 脚本 / 镜像 / 归档 / **其他**——「其他」兜底任意文件,新文件默认值);生命周期 lifecycle = 枚举(草稿 / 生效 / 已收口 / 已退役,新文件默认「生效」);新鲜度 freshness = **git 派生优先**(最后提交距今),语义覆盖声明(「以 X 为准」)仅用于 git 派生不足的场景(如 PROJECT-OVERVIEW 以源文件为准)〔L0 三维最小集 + W00#5/6〕
- [X] **2 实体标识与维度扩展**:实体 = 文件相对路径(项目根起);增删改名事件从 git 派生(rename 自动追踪);维度组件可扩展(维度注册机制),首期只实装三维〔W00#5 + 反形式主义条款〕
- [X] **3 状态粒度 = 文件级**:节级锚点(「文件#节」)只作引用定位,不进状态维度——防粒度爆炸(节级状态记录成本 >> 文件级,无实锤痛点)〔W00#5 实体 = 文件〕

### 域② 载体投影写入协议

- [X] **4 投影单向 + 派生区围栏**:状态机 → 载体单向写入;载体中派生区以 HTML 注释对显式围栏(`<!-- psm:begin -->` / `<!-- psm:end -->`),围栏内手改 = 断言失败(判漂移),围栏外人写区不碰——保「载体保留 + 写入单向化」同时不锁死人写区〔W00#12 + CONTEXT「两类漂移」〕
- [X] **5 首期投影范围:实装两处写入 + 三处只读断言**——高 stakes:写入投影首期只做 TODO 头部(当前状态一行 + 下一步主线)与 CLAUDE.md 仓库状态节;README 计数 / philosophy·practical 计数句 / PROJECT-OVERVIEW 三处首期只做**读侧断言**(断言其与状态机一致,不自动写入),写入面随 dogfood 分批扩容——推理:philosophy 计数句自动写入 = 动 canonical 文件(需 canonical 审查通道,单向门级),首期写入面最小化把该风险压后,而读侧断言已足以解 OD-30 痛点(漂移被机器抓出)〔W00#12/#16① + OD-30 + CONTEXT「canonical 审查」条〕
- [X] **6 写时机 = 同事件触发**:投影写入随状态机更新同事件执行(对齐铁律「即时沉淀不批处理」),无定期重生成概念〔铁律 2〕

### 域③ 演进状态树数据结构

- [X] **7 树载体 = 状态机主档内 section**:节点结构化数据存主档,人读视图渲染为 mermaid 树;不另立文件〔W00#8 + 域⑦〕
- [X] **8 节点 schema**:字段 = id / 类型(feature / 阶段 / 探索分支)/ 标题 / 状态(活跃 / 合并 / 挂起 / 废弃)/ 起止时间 / 链接(设计套·问卷·TODO 块);主线指针唯一;分支记录合并点;废弃分支记**死亡快照**(补测式,从 git / TODO 事后可判,复用 CONTEXT 既有语义)〔W00#8/9 + CONTEXT「补测式死亡快照」〕
- [X] **9 worktree 多线程落点**:实际 worktree 并行开工 = 登记分支节点;逻辑分支与物理分支解耦(git 仅 main 也能有逻辑分支)〔W00#9 + 实测仅 main〕

### 域④ 9 skill 集成点契约(首期改四个 SKILL + 一个转只读消费)

- [X] **10 design-Q**:第 4 步「处理与落盘」尾部加「状态机更新」子步(本波产物全部登记:问卷 / 层文件 / ADR / OD / CONTEXT / TODO);层闸门通过 = 状态树节点状态更新〔L0「CRUD 双轨①」〕
- [X] **11 long-running**:feature_list.json 原样保留(向后兼容,W00#13);阶段收口时同步状态机(树节点 ↔ feature 映射);claude-progress.txt 不动〔W00#13 + CLAUDE.md 落盘速查〕
- [X] **12 retro-Q 与 doctor-harness**:retro action items 落 TODO 时同步登记;doctor-harness 治理历史三件(CHANGELOG / FORK-NOTES / STATUS-LOG)写入与归档 / 迁移操作触发批量状态更新〔L0「CRUD 双轨①」+ HARNESS-RULES 第九节〕
- [X] **13 proj-overview 转只读消费 + 其余四 skill 不逐改**:生成 PROJECT-OVERVIEW 时状态快照从状态机取数(现为 TODO 头部直引),SKILL 修订随实现期;action-Q / grill-Q / grill-with-docs / delegate 不逐个加步骤——其文件变更由「文件生命周期 + 归档事件」通用覆盖(反形式主义)〔proj-overview SKILL 现规格 + W00#19〕

### 域⑤ 能力探测三位

- [X] **14 三能力位与降级矩阵**:hooks(事件集)/ subagent(可派)/ skill(机制)三位;降级 = 无 hooks → DoD 三问、无 subagent → 主 agent 自扫、全无 → 纯 DoD;首批宿主档案:ZCode(七事件,实证)/ Claude Code(**未验证假设**:SessionEnd 等事件集差异,L2 实测)/ 未知宿主(全降级)〔W01-Q6 + L0 闸门裁决 + diagnosing-hooks 实测〕
- [X] **15 探测时机与缓存**:project-state 初始化时一次性探测,宿主档案缓存进 harness/state/(人可见可改);环境变更手动重探〔W01-Q6〕

### 域⑥ 第 10 个 skill 边界

- [X] **16 四邻边界**:doctor-harness = 布局治理(职责不动)/ proj-overview = 人读视图(转状态机消费方)/ long-running = 执行编排(兼容);**project-state 只做四件事:状态模型 + CRUD + 断言 + 探测**——不做视图渲染、不做布局治理、不做执行编排〔W00#15〕
- [X] **17 本体与产物落点**:skill 本体 skills/project-state/(双侧同步);状态机主档落 harness/state/(ADR-0011 硬编码 harness 区,不污染项目根)〔W00#15 + ADR-0011 + harness-file-mgmt 裁决①〕

### 域⑦ 状态存储格式

- [X] **18 双轨制**:机读主档 json(实体状态 + 状态树 + 宿主档案;断言脚本消费;**AI 读事实源**)+ 人读派生 md(覆盖式生成,按需人读)——对齐「AI 读属性强制 / 人读属性不确定」用户洞察;git 机械状态不入档(查询时实时派生)〔W00#7 补充声明① + 域① freshness〕
- [X] **19 命名与版本策略**:harness/state/state.json(主档)+ state.md(人读派生);覆盖式更新,**git 即版本**(同 feature_list.json 先例,不适用 `_vN` 文件版本规则)〔文件版本命名规范例外 + feature_list 先例〕

### 域⑧ 一致性断言判据

- [X] **20 首期断言四条 + 分级**:① 派生区一致性(投影围栏区 vs 主档)② 家族计数单源(读侧断言,接管 audit-check 对应检查)③ 会话改动登记率(Stop / DoD 收口时核)④ feature_list ↔ 状态树映射;**阻断(commit 门禁)= ①④,提醒 = ②③**(对齐 L0 分级拦截);载体 = 新脚本 state-check.py 或并入 audit-check.py(二选一,W01 定);commit 门禁经 pre-commit hook(有 hook 环境)/ 提交前手动跑(兜底)〔W00#16① + W01-Q2 + OD-31 候选 C〕
- [X] **21 i18n 边界**:state 主档与派生 md 均**不进** TRANSLATABLE 翻译义务清单(内部工作文件,同 STATUS-LOG 定位;对外可感知变更仍走根 CHANGELOG 中英双落)〔ADR-0025 + ADR-0024 STATUS-LOG 定位〕

## 补充声明

<任何想补充的话:对默认值的修正、字段增删、格式偏好……没有就留空。agent 处理时必读>

---

## 处理报告 · L1-contract W00(2026-10-22,归档前追加全文)

- **落盘**:21 条采纳项 → 新建 `harness/design/project-state-machine/L1-contract-project-state.md`(模块与边界四邻表 / 接口契约五子节:三维 schema · 状态树 · 双轨存储 · CRUD 集成点表 · 投影协议 / 能力探测与降级 / 断言判据表 / 部署运维 / **选型与被否决项十行** / ADR 识别候选);六个 ⏳ 开放点指向 W01。
- **新增 / 更新文件**:L1 文档(新建)/ W01 问卷(新建,6 题)/ TODO.md(L1 条目进度)。
- **异常**:无。**逃生舱**:无。
- **preview 统计**:勾选采纳 21 / 留空不采纳 0 / 转正式题 6(全部为开放型骨架必答项——接口契约数据格式与操作定义、部署运维修复协议、ADR 识别,非留空深究)。全采纳率 100%(护栏观测:上一波 L0-W01 含自定义裁决,连续全采纳计数自本波 = 1)。
- **L1 入口闸门记录(AskUserQuestion,2026-10-22)**:契约层八域全进确认(schema / 投影 / 状态树 / 集成点 / 能力探测 / skill 边界 / 存储格式 / 断言判据)。
- **未验证假设台账**:pending 新增 1——「Claude Code hooks 事件集差异」(#14 显式标注,L2 实测);连同既有「ZCode Stop hook 实配」共 pending 2,均 L2 实测任务。
- **本阶段覆盖度**:骨架六必含中 ①③⑥ 已覆盖;② 接口契约、④ 部署运维、⑤ ADR 识别各留一开放点待 W01。
