# ADR-0034: 双模信息架构(冷热与模态三分野)与项目掌控双格式无上限视图(proj-overview v3)

- 状态:accepted(2026-12-11,grill-with-docs 路线 A 绑库深钻 Q1–Q5 人显式裁决)
- 决策日期:2026-12-11

## 背景

随仓库演进至 11 个 skill、33 份 ADR、36 条待决事项与近 400 个实体,既有治理与掌控体系暴露三类根源性矛盾:

1. **人读态与 AI 审计台账混装**:[TODO.md](../../TODO.md)(634 行 / 117 KB)与 [OPEN-DECISIONS.md](../OPEN-DECISIONS.md)(468 行 / 69 KB)将当前待办、未决风险与海量历史验收流水、已收口旧账混排;正典文档页眉堆满计数修订记录;[state.md](../state/state.md) 名为「人读派生视图」,实为近 400 行裸路径字母表。混装既淹没人脑工作记忆,又让 AI 每次设计/压测热加载白吞数万 token 历史死数据。
2. **掌控视图压缩过度且 BFS/DFS 语义跑偏**:[ADR-0026](0026-proj-overview-derived-view-route.md) 及 `proj-overview` v2 为防幻觉规定「只准直引首句、禁跨节综合」并设死节点数/链条数上限,导致 [PROJECT-OVERVIEW.md](../../PROJECT-OVERVIEW.md) 退化为无权衡血肉的目录索引;其 BFS 被误画成物理文件夹树,DFS 被误画成单次历史开发流水账。
3. **纯手动宽松漂移致入口失信**:旧掌控视图因无里程碑刷新约束与滞后提醒,静默过期 44 天,「认读第一入口」反而沦为过期误导源;且若引入 HTML 视图,[desensitize.py](../../scripts/desensitize.py) 原仅扫 `.md` 存在脱敏漏扫风险。

## 决策

1. **确立「冷热与模态三分野」信息架构(零新双写)**:
   - **人读热入口**:`PROJECT-OVERVIEW.md` / `PROJECT-OVERVIEW.html`、`TODO.md`、`OPEN-DECISIONS.md` 只承载当前全局架构、未完待办 `- [ ]` 与未收口活项(`open` / `观察中`)。
   - **AI/审计冷台账**:`TODO.md` 已完成批次详细流水归并入 [STATUS-LOG.md](../STATUS-LOG.md);`OPEN-DECISIONS.md` 已收口条目原文迁入独立冷归档 `harness/OPEN-DECISIONS-ARCHIVE.md`(只增不改、免英文镜像同步);`state.md` 移除全量正常路径裸表,仅保留概览统计、演进状态树、宿主档案与非标准/需关注实体。
   - **人机共读契约面**:`AGENTS.md`、`SKILL.md`、层契约、`ADR`、`CONTEXT.md` 与正典正文顶部给结论速览,正典页眉历史修订流水下沉至文末记录节。
2. **升级 `proj-overview` 至 v3(真分层 BFS + 端到端机制 DFS + 有源提炼)**:
   - **废除一切人为数量硬上限**(不限层数、链条数、每图节点数与总行数),完全按项目真实架构复杂度自然展开,靠折叠层级与交互缩放控制认知负荷。
   - **纠偏 BFS / DFS**:BFS 改画系统抽象层级与同层子系统横向交互拓扑(从系统目标逐层展开至子系统耦合与模块能力分组);DFS 改画端到端运行机制穿透链(沿核心业务流、权限控制流、状态防漂移流与当前活跃阻塞链一路穿透至底层落盘工件与校验门)。
   - **破除过度压缩**:废除「只抄首句、禁跨节综合」,改为**有源结构化提炼**(每条必锚源文件、禁无源脑补),完整呈现关键决策的冲突背景、权衡取舍与现行约束。
3. **Markdown 渐进折叠 + 交互式单页 HTML 双格式同根入库(局部修订 ADR-0026)**:
   - 每次生成同步产出项目根 `PROJECT-OVERVIEW.md`(用原生 `<details>` 承载二层深度摘要,保 Git diff 可读)与自包含离线单页 `PROJECT-OVERVIEW.html`(支持多级缩放、搜索过滤与节点详情展开),双件均纳入 Git。
   - **安全联动**:[desensitize.py](../../scripts/desensitize.py) 同步扩展扫描 `.html`,确保 HTML 视图受同等脱敏门保护([OD-1](../OPEN-DECISIONS.md))。
4. **里程碑保鲜 + 滞后非阻断提醒**:阶段/feature 收口、ADR 或 Skill 增减时必刷双视图;校验脚本对「新增 ADR 或状态树变更后视图未刷新」输出非阻断提醒,不绑架日常小提交。

## 替代方案(被否决)

- **全量 `-human.md` / `-ai` 双文件镜像制(Q1 否决)**:为每份核心文档维护双份平行正文会立刻制造新的双写同步债。
- **原位 `<details>` 折叠不剥离历史台账(Q1 否决)**:无法阻止 `TODO.md` 与 `OPEN-DECISIONS.md` 物理体积无限只增,AI 热加载仍浪费海量上下文窗口。
- **人为设定 BFS 层数 / DFS 链数 / 30 节点硬上限(Q3 否决)**:固定数字上限正是迫使 AI 截断真实子系统与因果深链、造成信息过度压缩的直接根因。
- **HTML 仅本地 `.gitignore` 伴生或源变更强阻断提交(Q4 否决)**:不入库牺牲开箱即用体验;每次小改强阻断重刷双视图则显著推高日常提交摩擦。

## 后果

- (+) 人读热入口体量大幅瘦身(`TODO.md` 与 `OPEN-DECISIONS.md` 直击未完待办与真悬置问题),同时将 AI 每次设计/压测热加载历史噪音砍掉约 70%。
- (+) 人既能在 Git/编辑器内用折叠 Markdown 快览全局,又能双击 HTML 看板交互式穿透任意层级与机制深链,彻底解决掌控感不足。
- (−) `PROJECT-OVERVIEW.html` 入库会增加里程碑提交时的 diff 体积——通过「仅里程碑刷新、日常小提交不强刷」与 `.html` 脱敏门扩扫控制成本与风险。

## 关联

- 来源:2026-12-11 `grill-with-docs` 路线 A 绑库深钻(Q1–Q5 人裁决)。
- 局部修订:[ADR-0026](0026-proj-overview-derived-view-route.md)(启用 HTML 双格式并废除固定节点/链数上限)、[ADR-0027](0027-unified-state-model-projection-oneway.md)(精简 `state.md` 派生内容)。
- 相关:[ADR-0031](0031-iron3-information-loss-layering.md)(铁律 3 分层:冷台账迁出不丢原始信息)、[OD-1](../OPEN-DECISIONS.md)(脱敏门扩扫 `.html`)、[CONTEXT.md](../CONTEXT.md)(「双模信息架构·冷热与模态三分野」词条)。
- 后续修订:[ADR-0037](0037-human-context-ergonomics-and-overview-split.md)(2026-12-17 人机双上下文分治:确立 `.md` 快速入门与 `.html` 全覆盖项目字典分家、5 项明文保鲜指纹与两步走节奏)。
