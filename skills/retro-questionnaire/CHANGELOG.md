# retro-questionnaire · CHANGELOG

> 本 skill 治理历史(创建起源/引擎同步与漂移时间线)。追加式,只增不改;设计决策见 [DESIGN.md](./DESIGN.md),有意分叉见 [FORK-NOTES.md](./FORK-NOTES.md)。

## 2026-12-18 · 第 5 节 harness 体检增总览与词表新鲜度核查微钩(cross-host 批次 4 ①)

- **变更**:[RETRO-SKELETONS.md](RETRO-SKELETONS.md#5-harness-体检规模与衰减宿主未建-harness-区时整节跳过不伪造) §5 新增 1 行新鲜度核查——复盘时对照 `PROJECT-OVERVIEW.md`/`.html` 与 `harness/CONTEXT.md` 是否落后于近期架构或术语变更,落后则列入 Action Items(不替改源码);分发同步至 4 宿主(`SKILL.md` 未改,无须回译)。
- **出处**:[L2-build-batch3-4](../../harness/design/cross-host-meta-methodology/L2-build-batch3-4.md) + [grill W01](../../harness/questionnaires/archive/cross-host-meta-methodology/grill-cross-host-meta-methodology-batch3-4-w01.md)(R1)。

## 2026-12-11 · 影子子代理指令升级为有据反方红队评审(ADR-0035)

- **变更(裁决/修订)**:[SKILL.md](SKILL.md#主流程) 第 2 步影子子代理指令同步升级为「有据反方红队评审」(先假设主流归因或行动方案治标不治本,站最强反对者与极简派寻找反例、二阶维护代价与减法替代方案,再重评给出立场;禁无据为反而反)。
- **出处**:`grill-with-docs` 路线 B Q3 用户裁决 + [ADR-0035](../../harness/adr/0035-four-epistemic-guardrails-and-intent-routing.md)。

## 2026-12-11 · 影子超时兜底 + 预勾 3 次复盘日落 + 规则 15 文风粒度同步(OD-8)

- **变更**:① `SKILL.md` / `QUESTIONNAIRE-FORMAT.md` / `PROCESSING-RULES.md` 影子时序补齐「超时 10 分钟先同步补跑一次,再失败记『影子缺席』继续落盘」兜底;② `PROCESSING-RULES.md`「预勾设防」增第 5 条「运行 3 次复盘后强制再评日落条款」,第 3 条下波再零取消强制关预勾一轮对照由建议升格必做,处理报告新增 `质量信号` 行;③ 规则 15「出题文风三规则」同步 canonical 粒度(60 字仅限中文正文段落、`en/` 豁免、表格仅「来源」列豁免 ≤2 代号、防过度拆碎与 `audit-check` 60 字提示扫描);`FORK-NOTES.md` 与 `en/skills/retro-questionnaire/SKILL.md` 同步。
- **原因**:`readability-engine W01` Q3-D / Q5-D / Q2-A / Q8-D / Q9-A 与 `global-agents-language W01` Q2-C / Q4-D / Q6-C / Q7-C 经 `OD-8` 四方同步落地。
- **出处**:`OD-14` / `OD-32` / `OD-8` / 双压测归档问卷(2026-12-11)。

## 2026-12-08 · 跨宿主纯度迁移与抽象短句适配(cross-host P4b / F089)

- **变更(先迁后删 · ADR-0024)**:自 [SKILL.md](SKILL.md)、[QUESTIONNAIRE-FORMAT.md](QUESTIONNAIRE-FORMAT.md)、[PROCESSING-RULES.md](PROCESSING-RULES.md)、[RETRO-SKELETONS.md](RETRO-SKELETONS.md) 与 [FORK-NOTES.md](FORK-NOTES.md) 剥离历史日期(`2026-09-27`/`10-28`/`11-02`/`11-05`/`11-20`)与 `F075` 编号(历史证据均保留在本 CHANGELOG 既往条目与 DESIGN.md);同步压缩 `SKILL.md` `description` 至 ≤220 字并将 `AskUserQuestion` 改写为跨宿主抽象提问能力短句,接入三档治理提示。
- **出处**:[L1 §2.7–§2.8](../../harness/design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) + [L2 P4b](../../harness/design/cross-host-meta-methodology/L2-build-batch1-2.md) + F089。

## 2026-12-08 · 影子双入口增量交互同步(cross-host P4c / F088)

- **变更**:逐节 diff 同步 design-Q canonical 影子双入口增量交互——[QUESTIONNAIRE-FORMAT.md](./QUESTIONNAIRE-FORMAT.md) 增尾部 `增量采纳区` + `整体遗漏盲点`(全部默认 `[ ]` 不预勾);[PROCESSING-RULES.md](./PROCESSING-RULES.md) 同步 3 级解析优先级(不可逆/单向门必复核)+ 晚到抽象结构化提问合并确认一次;[SKILL.md](./SKILL.md) 同步入口引用,[FORK-NOTES.md](./FORK-NOTES.md) 记录已同步边界(仍无 W00)。
- **原因**:按 OD-8 与 cross-host L1 §2.11 同步双入口影子交互改进,保持两家已接入影子 skill 口径一致。
- **出处**: [L1-contract](../../harness/design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) §2.11 / feature F088。

## 2026-11-20 · 预勾翻转同步 + 影子机制接入 + 共享修订(questionnaire-readability,OD-14 回评)

- **变更**:①规则 14 预勾 opt-in 默认关 → **默认开**(「不预勾」可关;单向门永不预勾不变),PROCESSING「预勾设防」节随动改默认开版(关闭时保留全采纳率观测);②**影子卷机制接入**(FORMAT 新增「影子卷」节/PROCESSING 新增 diff 判定节/SKILL 主流程 2 增 spawn 条)——按 design-Q 新时序版「并行 + 硬时限」,retro 无 W00,影子卷形态 = 题干+选项自然序+出题依据+✍️ 自由书行;③共享修订:规则 15 出题文风三规则 +「文件结构」自包含问卷原则 + 解析异常表两行;FORK-NOTES 待同步行转正,决策分级标签经回评不强推本副本。
- **原因**:OD-14 正式回评(试点二数据齐:两批影子一致率均 62% 且抓到真问题)——retro 与 design-Q 形态最接近、复盘常涉范式裁决,用户裁决「4 + grill action 留观察项」。
- **出处**: [L0-vision](../../harness/design/questionnaire-readability/L0-vision-questionnaire-readability.md) / OD-14 回评结论段(2026-11-20)。

## 2026-11-05 · design-Q 预勾翻转暂不随动(待同步注记,decision-unburden F075)

- **变更**:FORK-NOTES 登记【待同步·暂态差异】——design-Q 预勾翻转为默认开 + 新增决策分级/置信度标注,本副本预勾规则 14 暂维持 opt-in 默认关。
- **原因**:OD-8 修订前置检查命中;差异属「应同步但延迟」(非有意分叉)——decision-unburden L0 裁决:retro-Q/action-Q 待 design-Q 试点两 feature 数据后走 OD-8 重访同步,挂 OD-14。
- **出处**: decision-unburden L0 范围「明确不做」/ feature F075 step 7

## 2026-11-02 · RETRO-SKELETONS 增「harness 体检节」(destructive-update F069/P0)

- **变更**:① 骨架结构四节 + Action Items → 四节 + **harness 体检节**(新第 5 节,原 Action Items 顺延第 6):规模数字三件客观统计 + 阈值比对(参考默认 50/30/30,000,宿主自定可零采用)+ 衰减候选清单输出(对象类通称 + 软遗忘优先建议);② SKILL 联动四处:description 加体检节、主流程 2 补「数据 = 出题时客观统计,未建 harness 区整节跳过不伪造」、主流程 4 落盘结构行、supporting-info 行。体检节铁律 = 只记录列候选不决策(衰减处置走 action-Q/破坏式更新流程,硬遗忘人裁决)。
- **原因**:OD-29 候选切片③落地——retro 作为衰减触发信号的固定载体(L1 矩阵「触发阈值」条款:任一命中 → 体检节触发分对象衰减评估);宿主通用性:参数自定 + 零采用合法。
- **影响**: skills/retro-questionnaire/RETRO-SKELETONS.md#5. harness 体检(规模与衰减;宿主未建 harness 区时整节跳过,不伪造) + SKILL.md(主流程 2/4)
- **出处**: destructive-update L1 契约(矩阵触发行 + 部署节奏②「试点 retro 即体检节首检载体」)

## 2026-09-27 · skill-audit 修复批(副本侧,confirm-skill-audit-fix 裁决 Q1/Q2/Q5③ + 中-8)

- **变更**:① 归档规则同步为 D34「处理报告全文制」;② PROCESSING-RULES 新增「修订前置检查(OD-8 执行步骤)」节;③ FORMAT 命名行 LN 旧词清除(改 `retro-<主题>-w<NN>`);④ PR 落盘映射表 pre-LN 旧词三行(vision/hld/lld → VISION.md 等)按 RETRO-SKELETONS 契约替换为 retro 实际落盘(docs/retro/ + TODO.md);⑤ SKILL 归档表述「摘要→全文」;⑥ 主流程末尾补下游衔接(Action Items feature 级新需求 → design-Q/grill-Q,落地前可过 action-Q——补协作图 RETRO→DQ 边的协议缺位);⑦ SKILL 日期注记剥离(见 09-11 条);⑧ FORK-NOTES 登记 ×2。
- **原因**:2026-09-27 skill 体系全量审查([报告 01](../../harness/design/skill-audit/01-report-questionnaire-skills.md) 高-1/高-2/中-6/中-7/中-8/低-2);D34/D38 未同步本副本且零声明。
- **影响**:PROCESSING-RULES/SKILL/FORMAT/FORK-NOTES(已双侧同步);明细 = [归档问卷处理报告](../../harness/questionnaires/archive/)。
- **出处**:问卷 confirm-skill-audit-fix-w00/w01 + [修复计划 05](../../harness/design/skill-audit/05-fix-plan.md) 批次 B。

## 2026-09-11 · 项目搁置/放弃触发(补测式死亡快照)

- **变更**:触发节新增「项目搁置/放弃」——补测式死亡快照:受挫死/自然死从仓库客观状态(feature_list/TODO/git)补判,两行记录(死时状态 + 一句话死因),死后任意时刻可补测(术语见本仓库 CONTEXT「推进受挫谱系」节)。原挂 SKILL.md 规则本体的「(建议非强制,2026-09-09 挑战一深钻)」日期注记,2026-09-27 skill-audit 修复批剥离迁入本条,规则本体只留语义。
- **原因**:2026-09-09 挑战一深钻裁决——项目死亡也需 retro 入口,以补测式死亡快照承载(建议非强制,不阻断正常流程)。
- **影响**: SKILL.md#触发
- **出处**: commit 08580eb

## 2026-08-20 · P1 治理历史迁移(governance-history-split F040)

- **变更**:① SKILL.md 2 处日期剥离 + 头部索引行;② 引擎 FORMAT 6 处 + PROCESSING 5 处日期剥离,头部标记剥日期;③ DESIGN.md 收敛为决策索引 + 现行副本声明——三个历史事件条目、引擎同步记录 ×2、skill-spec-revamp superseded 节迁本 CHANGELOG;④ 新建 FORK-NOTES.md(双侧一致,5 条分叉)。
- **原因**:ADR-0024 治理历史分离 P1。
- **影响**: SKILL.md、DESIGN.md、QUESTIONNAIRE-FORMAT.md、PROCESSING-RULES.md、FORK-NOTES.md(新)
- **出处**: [L1 契约](../../harness/design/governance-history-split/L1-contract-gov-history-split.md) + ADR-0024

## 2026-08-18 · 引擎规则 4 修正(✍️ 位置)

- **变更**:FORMAT 规则 4——「✍️ 自定义」改为「紧跟所有选项之后、固定为题目最后一位」,消除与规则 13 排序矛盾;本副本模板示例同步更新;四副本 × 双侧同批,无新有意分叉。
- **出处**: grill-Q first-principles W01 补充声明

## 2026-08-06/07 · skill-spec-revamp 同步与撤销(superseded)

- **变更**:落盘路径配置化(方案 R)同步到本 skill(仅运行版曾落地;仓库版从未同步)——**2026-08-07 撤销**(ADR-0011),路径回归硬编码 `harness/`。Q7 裁决:retro 文档落点 `docs/retro/` 为项目固有,不纳入落盘根;skill 内部 `./docs/...` 引用不动。Q5:有意分叉区(RETRO-SKELETONS 四节骨架 / 不使用 preview / 调研与核实前置五源)保留;HLD/LLD 判别法则不扩散。
- **出处**: ADR-0011 + grill-skill-spec-revamp-w01

## 2026-08-03 · 预勾开关化 + 调研与核实前置同步

- **变更**:预勾选 opt-in 开关默认关 + 选项排序统一 + 单向门永不预勾(OD-14 修订);「实测与调研前置」同步为本 skill 变体「调研与核实前置」(五源读取的补齐,弱化实测强调核实)。四副本同步(OD-8 重访触发①命中)。
- **出处**: OD-14 + confirm-pregou-switch-w00 / confirm-testing-preflight-w00(archive/_misc/)

## 2026-07-23/24 · 创建 + 引擎复制与同步

- **变更**:① 创建:design-Q 设计(vision W1/W2 + hld W1 三波问卷,两道闸门,坍缩 LLD 直接实现)——本 skill 是 design-Q 的首个 dogfood 载体;② 引擎复制自 design-Q(07-24);③ 引擎同步(07-24,无漂移):双向门逃生舱改「采用推荐项 + 进 OD 标注」(design-Q D22 发起)。
- **出处**: docs/questionnaires/archive/ + design-Q CHANGELOG

## 2026-07-25/27 · preview 漂移两次(声明为设计)

- **变更**:design-Q canonical 演进 preview 预答层(07-25)与 preview 拆独立 W00 波(07-27),本 skill 均不同步——**复盘问卷题量小、通常一波,题型是反思原因假设清单,不适合 yes/no 默认值预答**(项目B dogfood Q5-A 判定:复盘场景 preview 价值不抵复杂度);三方协议下声明为设计(非遗漏)。
- **出处**: design-Q 演进 + 项目B dogfood(现值 = FORK-NOTES 分叉 1)
