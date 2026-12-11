# doctor-harness · harness 演进 CHANGELOG

> harness 组织变更(迁移/规则修订)记录于此,可回溯「harness 为什么长这样」。追加式,只增不改。

## 2026-12-11 · §六冷热分离归档位与人读掌控双视图规格同步(ADR-0034)

- **变更(裁决/修订)**:更新 [HARNESS-RULES.md](HARNESS-RULES.md#六治理文件归属open-decisions--todo--context--adr) 第六节:① 明确热入口 `OPEN-DECISIONS.md` / `TODO.md` 与冷台账 `OPEN-DECISIONS-ARCHIVE.md` / `STATUS-LOG.md` 的冷热职责分野;② 将「人读派生视图」升级为项目根 `PROJECT-OVERVIEW.md` + `PROJECT-OVERVIEW.html` 双格式无上限派生双视图及里程碑保鲜规则。
- **影响**:[HARNESS-RULES.md](HARNESS-RULES.md#六治理文件归属open-decisions--todo--context--adr)。
- **出处**:[ADR-0034](../../harness/adr/0034-dual-modality-info-architecture-and-overview-v3.md)。

## 2026-12-08 · 跨宿主纯度迁移与脚本双锚适配(cross-host P4b / F089)

- **变更(先迁后删 · ADR-0024)**:① 将 [HARNESS-RULES.md](HARNESS-RULES.md) 与 [MIGRATION-FLOW.md](MIGRATION-FLOW.md) 中的历史裁决日期(2026-08-05/08-08/08-14/08-16/08-17/08-20/09-25/10-28/11-02)、`F066` 编号、仓外 `../../harness/` 相对路径及硬编码 `CLAUDE.md` 词条迁入本治理史并自文档本体剥离(§6 保留 `<!-- compat: 兼容读既有 .claude/feature_list.json 与 .claude/claude-progress.txt -->` 白名单注记;§2 归属判据改写为「子模块有独立项目入口文档 / 独立 git / 独立发布边界」);② 同步更新 [SKILL.md](SKILL.md) 精简 `description`、抽象入口文档措辞与 `python3 <当前 skill 所在目录>/scripts/harness-check.py` 双锚调用契约。
- **原因**:`cross-host-meta-methodology` L2 P4b(盲点 4 非 `SKILL.md` 分发纯度清理 + grill R3 双锚脚本调用)。
- **影响**:[HARNESS-RULES.md](HARNESS-RULES.md) / [MIGRATION-FLOW.md](MIGRATION-FLOW.md) / [SKILL.md](SKILL.md)。
- **出处**:[L1 §2.5/§2.7](../../harness/design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) + [L2 P4b](../../harness/design/cross-host-meta-methodology/L2-build-batch1-2.md) + F089。

## 2026-12-08 · §三放行 -shadow 后缀与 §六补录实现期追踪文件(cross-host P1-2 / F084)

- **变更**:① `HARNESS-RULES.md` 第三节问卷命名模式明确放行可选 `-shadow` 后缀(同步 [harness-check.py](scripts/harness-check.py) `NAME_PATTERNS` 改动);② 第六节治理文件归属补录 `harness/feature_list.json` 与 `harness/progress.txt`(附 `<!-- compat: -->` 兼容注记与双路径共存冲突规则)。
- **原因**:`cross-host-meta-methodology` L1 §2.10 与 L2 P1-2 同步规则权威与校验脚本,消除 `-shadow.md` 7 处误报并固化实现期去工具化路径。
- **影响**:[HARNESS-RULES.md](HARNESS-RULES.md#三命名规范questionnaires)(及第六节),已同步 4 宿主。
- **出处**:[L1 §2.10](../../harness/design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) + [L2 P1-2](../../harness/design/cross-host-meta-methodology/L2-build-batch1-2.md) + F084。

## 2026-11-02 · 增第十节「退役治理」(destructive-update F069/P0)

- **变更**:HARNESS-RULES 增第十节(①waste/ 布局与台账 ②断言⑥台账一致 ③状态机排除双防线 ④软遗忘折叠规范 ⑤归档索引同步义务「新归档子目录必须同步入 README 表」);语义引 [ADR-0031](../../harness/adr/0031-iron3-information-loss-layering.md)(铁律 3 分层),格值细节引 [destructive-update L1 契约](../../harness/design/destructive-update/L1-contract-destructive-update.md)——本节只做布局侧摘要,不重复格值(单点事实)。同步:role-rules.json waste/ 规则改 exclude 形态 + state-db.py is_excluded 双防线(batch-scan 跳过/register 拒绝)。
- **原因**:破坏式更新/可遗忘能力 feature 落地——OD-29 实证「单向只增」缺口;grill 压测 W01-Q3 索引漂移教训规则化。
- **影响**: skills/doctor-harness/HARNESS-RULES.md#十、退役治理(waste/ 与退役台账,2026-11-02 增补,ADR-0031) + harness/state/role-rules.json + scripts/state-db.py
- **出处**: destructive-update L0/L1 + grill-destructive-update-w01(R1/R2)

## 2026-11-02 · 铁律 8 表述 N 锚化:双侧 → N 侧(host-bootstrap F066/P1)

- **变更**:HARNESS-RULES 第九节载体表 FORK-NOTES 行「双侧逐字节一致」→「N 侧逐字节一致(锚点集 = CLAUDE 铁律 8)」;同批 CLAUDE.md 铁律 8 主体(标题/规则本体一致措辞/触发路径)与工具命令②「skill N 侧同步检查」N 化。**刻意保持不改**:第九节②「双侧常态性形态分工」(全局侧/项目侧形态二元,语义本就二)与④触发类名「双侧同步动作」(锚定 [gov-history-split L1](../../harness/design/governance-history-split/L1-contract-gov-history-split.md) 词汇)。
- **理由**:scripts/skills-sync-check.py 矩阵驱动 N 锚改造(F066;[ADR-0030](../../harness/adr/0030-host-bootstrap-skill-family-eleventh.md) 决策 4;[L1 §2.3](../../harness/design/host-bootstrap/L1-contract-host-bootstrap.md))——锚点集 = HOST-MATRIX.json verified 宿主或 `--anchors` 覆盖,铁律表述随实现 N 化。
- **影响**:HARNESS-RULES.md 1 处(已双侧同步);容错三档与回归等价(默认输出与双路径版字节一致)实测见 F066 DoD。
- **出处**:[ADR-0030](../../harness/adr/0030-host-bootstrap-skill-family-eleventh.md) + host-bootstrap [L2 P1](../../harness/design/host-bootstrap/L2-build-host-bootstrap.md)。

## 2026-11-01 · §六「项目状态机主档」类目改述:state.db 双轨(state-sqlite F063)

- **变更**:第六节「项目状态机主档」类目内容清单补第四件 `state.db`(SQLite 写介质,ADR-0029)——**db 是写介质非派生物**(CRUD 唯一写入口;state.json 由其机械导出,主档地位不变);gitignore 理由 = 二进制不进 git + 可从 git 里 state.json `init` 重建(恢复源恒在)。
- **理由**:state-sqlite feature 实现期 P3(规格 [L1 契约「部署运维」](../../harness/design/state-sqlite/L1-contract-state-sqlite.md));断言⑤的「采用后缺失升阻断」判据 = `.gitignore` 的 state.db 行,规则与判据同批落位。
- **影响**:HARNESS-RULES.md 第六节 1 处改述(已双侧同步);harness-check.py 零改(不锚 state/ 内部)。
- **出处**:[ADR-0029](../../harness/adr/0029-sqlite-write-medium-trust-anchor.md) + state-sqlite [L1](../../harness/design/state-sqlite/L1-contract-state-sqlite.md)。

## 2026-10-28 · §六新增「项目状态机主档」类目(harness/state/)

- **变更**:第六节新增 `harness/state/` 归属类目——`state.json`(机读主档)+ `state.md`(人读派生)+ `role-rules.json`(role 推断规则,人可改);特性:覆盖式 + git 即版本(同 `feature_list.json` 先例)/ 不进 TRANSLATABLE / harness-check 不校验其内部结构(状态断言归 `scripts/state-check.py`,P2 起)。
- **理由**:project-state-machine feature 实现期 P1 建目录前置(L2-P4 第 5 项明文「不补则 P1 建目录属越规开工」);布局权威在本文件,先补规则后开工。
- **影响**:[HARNESS-RULES.md](HARNESS-RULES.md) 第六节 1 条新增(已双侧同步);harness-check.py 无需改(四检查不锚 state/,新目录天然合法)。
- **出处**:[L1 契约「模块与边界」](../../harness/design/project-state-machine/L1-contract-project-state.md)+ [L2 P4 第 5 项](../../harness/design/project-state-machine/L2-build-project-state-machine.md)。

## 2026-09-27 · skill-audit 修复批(confirm-skill-audit-fix 裁决)

- **变更**:① 本 CHANGELOG 相对链接断链修复 8 处(7 处 `../../../harness/` + 1 处 `../../../docs/`,均应为 `../../`);② HARNESS-RULES 第五节「三检查/0 违规无输出/只报告不强校验」表述更新为实测行为(四检查 + 分层报告无条件打印);③ 第一节裸放判例清单 4 件补全为 7 件(+hld_v1/lld_v1/methodology-audit_v1);④ SKILL §3 与 §2 表述同步(含「如本次分层落地」现场措辞泛化);⑤ scripts/harness-check.py 模块 docstring 同步(仅注释)。历史条目存在内容日期与记录日期混排(如 08-16/08-17 条),自本条起统一按记录日期新在上,存量不重排。
- **原因**:2026-09-27 skill 体系全量审查([报告 02](../../harness/design/skill-audit/02-report-impl-governance-skills.md) 中-2/中-4/低-3/低-4/低-6);治理者自身文档与脚本行为脱节。
- **影响**:HARNESS-RULES/SKILL(已双侧同步)、DESIGN V7、本文件;明细 = [归档问卷处理报告](../../harness/questionnaires/archive/)。
- **出处**:问卷 confirm-skill-audit-fix-w00/w01 + [修复计划 05](../../harness/design/skill-audit/05-fix-plan.md) 批次 C。

## 2026-09-26 · §六「人读派生视图」类目落点修订(移出 harness/)

- **变更**:该类目落点由「归 `harness/` 根」改为「**归项目根**(与 README/CLAUDE/TODO 同级)」;特性四条不变。
- **理由**:产物定位 v2 升级为「认读第一入口」——入口文件可发现性优先,置于根目录;用户裁决(2026-09-26,proj-overview-v2 收尾时)。
- **影响**:[HARNESS-RULES.md](HARNESS-RULES.md) 第六节(1 条修订)/ [方法论 §3.3.1 路由行路径](../../docs/methodology/methodology_v5.md) / README·CLAUDE·en 镜像描述 / 产物本体 git mv + 链接重算。
- **边界**:仅此一类目例外——其余 harness 类目(design/questionnaires/adr/STATUS-LOG)落点不变;AI 流程产物仍归 harness/。

## 2026-09-25 · §六新增「人读派生视图」类目(PROJECT-OVERVIEW.md)

- **变更**:第六节治理文件归属新增一类——`PROJECT-OVERVIEW.md`(人读派生视图)归 `harness/` 根,特性四条(只读派生 / 手动重生成 / 宽松漂移不进校验 / 新鲜度三件套自声明)。
- **意义**:proj-overview skill(F051/P2 联动,第 9 个 skill)的产物在布局规则中获得类目地位;与 STATUS-LOG 同级归 harness/ 根。
- **影响**: [HARNESS-RULES.md](HARNESS-RULES.md) 第六节(+1 条)
- **出处**: [ADR-0026](../../harness/adr/0026-proj-overview-derived-view-route.md) + human-project-view 设计套(L1 联动清单第 5 处)

## 2026-08-11 至 2026-08-19 · 外部项目实操史(脱敏汇总;明细见全局侧 DOGFOOD-LOG)

- **变更**:本 skill 在多个外部项目的实操记录(真实项目名禁入公开仓库,明细存全局侧 `~/.claude/skills/doctor-harness/DOGFOOD-LOG.md`):① 某上游 SDK 封装项目(×5 批:首次 harness/ 落地 / 游离件归位 / 错位区归位 / 治理校验 + 规则三增补 + 孤儿问卷 superseded / 版本历史子目录整理与归档合并)——第八节规则的主要实战来源;② 某实验项目(首次存量改造全流程:自包含文档拆层 L0/L1/L2 + 治理文件迁移,验证第八节五步);③ 某 Unity 2D RTS 游戏项目(2326 行自包含设计文档细拆 24 个 LN 文件 + 脚本化切分零改写范式);④ 某独立工具项目(docs/ + 根治理文件 → harness/,存量治理文件迁移条款目标形态)。
- **意义**:doctor-harness「演进是常态」假设(OD-17)的实证基础;外部实操条目曾按 2026-08-18 裁决留全局侧,ADR-0024 P4 分流为「公开脱敏时间线 + 全局侧私密明细」双载体。
- **影响**: (外部项目,非本仓库文件)
- **出处**: 全局侧 DOGFOOD-LOG(真实名明细)+ 2026-08-18 裁决(confirm-action-q-sync-w00)

## 2026-08-20 · P4 全局侧重整(F043)

- **变更**:① 外部实操史分流——全局侧 CHANGELOG 8 条外部条目迁全局侧 DOGFOOD-LOG(真实名保真)+ 项目侧补脱敏汇总条目 + 「repo/ 套 LN 迁移演练」条目回填项目侧(前置检查抓到的分流遗漏);② 全局侧删除(前置检查全过):6× DESIGN.md(diff 双侧一致)+ 全局侧 CHANGELOG.md(14 条全分流)——全局侧自此 = 分发洁净形态(无 DESIGN/无 CHANGELOG);③ sync-check 执行期修正:HISTORY_LAYER 增补 DESIGN.md(删后「仅项目侧」需类规则合法化);④ EXCEPTIONS 清空(doctor-harness/CHANGELOG 临时例外移除,该文件走类规则)。
- **原因**:ADR-0024 P4;⚠ 全局侧无版本控制,删除经逐文件 diff 前置检查。
- **影响**: 全局侧文件集、scripts/skills-sync-check.py、HARNESS-RULES.md#九②
- **出处**: [L1 契约](../../harness/design/governance-history-split/L1-contract-gov-history-split.md) + 压测 Q1/Q2(F043/P4)

## 2026-08-20 · P1 治理历史迁移(自身收尾;F040)

- **变更**:① SKILL.md 加头部索引行;② MIGRATION-FLOW 依据行日期注记压缩(先例细节留正文表);③ DESIGN.md 收敛为三节(定位/设计决策 V1–V12/已知限制)——起源节、演进记录表、家族身份状态迁本 CHANGELOG(见上条回填);④ 无 FORK-NOTES(无规则本体级分叉)。
- **原因**:governance-history-split P1(ADR-0024)——本 skill 作为零注记先例反向收尾:历史从 DESIGN 迁 CHANGELOG,DESIGN 收敛为纯设计决策。
- **影响**: SKILL.md#头部、DESIGN.md#全部、MIGRATION-FLOW.md#头部
- **出处**: [L1 契约](../../harness/design/governance-history-split/L1-contract-gov-history-split.md) + ADR-0024(F040/P1)

## 2026-08-20 · 第九节「治理历史布局」(ADR-0024 P0)

- **变更**:新增第九节——① 载体命名与粒度(skill CHANGELOG 仅项目侧/FORK-NOTES 双侧一致/DOGFOOD-LOG 仅全局侧/design 域 CHANGELOG/STATUS-LOG);② 历史层单侧存在规则 + sync-check 类规则引用(HISTORY_LAYER/GLOBAL_ONLY,与 EXCEPTIONS 白名单正交);③ 索引指针要求(SKILL.md 头部统一一行);④ 增量记录规则(五类触发 + 节标题改名时的锚点更新义务);⑤ CHANGELOG/FORK-NOTES 等非 LN 文件不受第七节命名正则约束;另「规则本体」判定词定义。doctor-harness SKILL.md 补治理历史职责条;项目 CLAUDE.md 铁律 8 语义改写。
- **原因**:治理历史分离 feature(design-Q governance-history-split,L0+L1 设计套 + grill-Q 压测 10 项修订)——三域治理历史「移层不删除」,双侧常态性形态分工(全局 = 分发洁净开箱,项目 = 车间完整)。
- **依据**:[ADR-0024](../../harness/adr/0024-governance-history-split-dual-form.md) + [L1 契约](../../harness/design/governance-history-split/L1-contract-gov-history-split.md) + [grill-gov-history-split-w01](../../harness/questionnaires/archive/governance-history-split/grill-gov-history-split-w01.md)(F039/P0)。
- **影响**: HARNESS-RULES.md#九、治理历史布局、SKILL.md#主流程、CLAUDE.md#铁律
- **出处**: ADR-0024 + 归档问卷(同上)

## 2026-08-16 · 第八节补「存量治理文件迁移」+「自包含大文档映射策略」

- **变更**:第八节新增两条:① 存量治理文件迁移(CONTEXT → harness 根;docs/adr/ 整体迁 harness/adr/ 保留原编号、新建续号;断链走 MIGRATION-FLOW);② 自包含大文档(构想+架构+实现合一)映射二选一(单文件多节保整体 / 拆层多文件利演进,判据 = 是否仍频繁整体修订,原文件均保留不删)。
- **原因**:外部项目独立会话测试前的能力补强——测试对象为存量结构改造场景(已有自包含设计文档 + CONTEXT + ADR 目录,无 harness 区),第八节原流程未覆盖这两类形态。

## 2026-08-16 · 第八节增补「构想直生模式」(grill-with-docs 深钻)

- **变更**:第八节新增「构想直生模式」四步(提取归位零改写 / 骨架补全标待补 / 层范围内容驱动·纯空层不预建 / 人确认成档后可转 design-Q 续深化)。
- **原因**:用户深钻指出缺口——「全局没有支持从基础构想文件直接到 LN 的能力」:五步主流程只映射不生成(缺项标待补),design-Q 只认「一句话念头」走问卷,手持构想文件的用户无直达路径。裁决链:载体 = doctor 八节扩展;边界 = 提取+骨架(AI 不新增设计内容,不代写铁律不破);层范围 = 内容驱动(与最小 1 层 + 反形式主义设计原则自洽)。
- **依据**:grill-with-docs 单点深钻 Q1/Q2/Q3 全选推荐。

## 2026-08-16 · P2 拓展先行(feature-designq-digital-levels)

- **变更**:HARNESS-RULES 增补第七节(层级设计文档规则:LN 命名/布局/导览块/存量豁免)与第八节(存量结构改造流程五步 + 旧档迁移映射表);SKILL.md 触发词补「层级改造/迁移/存量规范化」+ 判定场景⑤⑥ + 规则清单扩两行。
- **原因**:design-Q 数字层级改造 P2 doctor 先行(用户优先测试裁决);design-Q 产物结构 VISION/HLD/LLD → LN 制后,doctor 承载层级布局规则 + 旧档迁移 + 无 harness 项目的存量规范化(补充声明「拓展 doctor 任务范围」)。
- **依据**:[HLD §2](../../harness/design/designq-digital-levels/HLD.md)+ [LLD P2](同 L2);F029。

## 2026-08-17 · 首次存量套 LN 迁移演练(方法论仓库 repo/ 套)

- **变更**:repo/ 套三件 git mv 为 LN 制——VISION.md → L0-vision-repo-design.md、HLD.md → L1-contract-repo-architecture.md、LLD.md → L2-build-repo-phases-dod.md(尾缀覆盖主要功能);各件头部插导览块(四行);内部互引 + 外部 7 文件引用(TODO + 6 归档问卷/跨套相对路径)同步;断链 248 → 248(0 新增,跨套 ../repo/ 字面量漏网 1 处当场修复);harness-check 0 违规(LN 命名 + L0 在位)。
- **依据**:第八节迁移映射表(旧完整档 → 三层一一对应)+ MIGRATION-FLOW 7 步;导览块与契约项声明按第七节。
- **验收意义**:层级改造⑤能力在真实存量套上完整走通(用户定模选择演练对象);同时是 LN 制首批正式产物。

## 2026-08-14 · 规则三增补 + 引擎副本同步(superseded 流转移植)

- **变更**:① HARNESS-RULES 三增补(用户裁决三项全做):第三节补「活跃区子目录合法化」;第四节补「superseded 问卷处置」;新增第六节「治理文件归属」——OPEN-DECISIONS/TODO/CONTEXT 归 harness/ 根,ADR 归 harness/adr/(无 harness/ 的项目沿用 skill 原约定);顺手修复第五节「见第六节」悬空引用。② 引擎副本同步:QUESTIONNAIRE-FORMAT.md ×4(design-Q canonical + grill-Q + retro-Q + action-Q)status 流转补 superseded 作废分支;7 个 skill 文件的 `docs/OPEN-DECISIONS.md` 硬编码改引用 HARNESS-RULES.md 第六节(action-Q SKILL/PROCESSING-RULES、retro-Q PROCESSING-RULES、grill-Q DESIGN、grill-with-docs SKILL/FORMAT);delegate ×2、doctor-harness DESIGN 中真实项目名历史出处置留不改(2026-08-18 双侧同步已统一为脱敏措辞)。
- **原因**:外部项目治理校验发现 4 个语义层问题(脚本查不出):孤儿未答问卷无处置条款、活跃区子目录无规则背书、OD/TODO 归属规则缺口(本地适配「OD 落 harness/ 根」本次升格为权威规则)、无 adr/ 目录(非违规,记录备查)。
- **依据**:HARNESS-RULES.md 三/四/六节(本次修订)+ 第四节归档规则;harness-check.py 复跑 0 违规。

## 2026-08-08 · 分层落地(首次)

- **变更**:harness/design/ 按 ADR-0012 判定句确认分层(methodology 裸放 + feature 子目录),修复归档问卷 9 处层级链接(../→../../)。
- **原因**:压测发现 harness 管理无层次化规则;用户裁决严格归 harness/ 父级 + 子文件夹分层,不污染项目根。
- **依据**:ADR-0012 / ADR-0013。

## 2026-08-08 · 归档子目录化(整批迁移)

- **变更**:harness/questionnaires/archive/ 41 份归档按 feature/主题整批迁移至 10 子目录(methodology/ repo-design/ skill-spec-revamp/ doctor-harness/ skills-harness-consistency/ ai-autonomy/ preaction-confirm/ merge-grill-family/ harness-file-mgmt/ _misc/);建 archive/README.md 索引;归档问卷相对链接层级重算(移入子目录加深);修复 doctor-harness 压测问卷 1 处仓库根链接。
- **原因**:用户「整理当前项目的 harness 文件」裁决——归档平铺膨胀检索困难(HARNESS-RULES 第四节由「存量不挪」修订为「允许整批迁移」)。
- **依据**:HARNESS-RULES 第四节(2026-08-08 修订)+ MIGRATION-FLOW 7 步;断链回归 0 新增。
## 2026-08-08 · skill 创建(起源 + 设计实现 + 入家族;历史回填自 DESIGN.md)

- **变更**:① 设计套完成(VISION/HLD/LLD + ADR-0012/0013)——起源:压测 [grill-harness-file-mgmt-w01](../../harness/questionnaires/archive/harness-file-mgmt/grill-harness-file-mgmt-w01.md) 发现 harness 文件管理规格「简单未考虑实际情况」(无层次化设计、feature/子项目无单独文件夹、边缘与实际工程场景未覆盖),用户裁决 harness 文件**严格**归 `harness/` 父级 + 子文件夹分层、不污染项目根,设计 skill 处理演进,立项 [OD-15](../../harness/OPEN-DECISIONS.md);② P1 规则权威:HARNESS-RULES.md 起草 + 6 skill 引用句;③ P2 校验脚本:harness-check.py 实现 + 现状跑通/违规样本验证;④ P3 分层迁移:design/ 天然分层确认 + 归档 9 处层级链接修复(LLD P3 dogfood);⑤ P4 双副本 + 家族表述;⑥ **家族身份 done**:先 dogfood 后入家族(OD-15 重访触发②),F020 已同步「第 9 个」(CLAUDE.md 家族图 / CONTEXT skill 家族节 / 落盘速查表)——F019 分层迁移符合「dogfood 通过」定义(规则核对 + 脚本 0 违规 + 断链回归)。
- **原因**:压测产出 direction,用户裁决先设计后实现。
- **影响**: DESIGN.md#设计决策(V1–V12 决策表留在 DESIGN,本条为其时间线背景)
- **出处**: VISION/HLD/LLD 设计套 + grill-harness-file-mgmt-w01
