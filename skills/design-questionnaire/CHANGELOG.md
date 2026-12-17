# design-questionnaire · CHANGELOG

> 本 skill 治理历史(创建起源/裁决时间线/引擎同步/压测修订)。追加式,只增不改;规则现值见 SKILL.md 与各引擎文件,设计决策见 [DESIGN.md](./DESIGN.md)。

## 2026-12-18 · 跨工具棕地源码反提接入(cross-host 批次 4 ① / ADR-0033)

- **变更**:① [SKILL.md](SKILL.md#1-探索与验证) 第 1 步新增 1 行棕地源码反提入口,第 2 步入口校准闸门并入反提摘要合停确认(零额外停顿);② [WORKFLOW-DETAILS.md](WORKFLOW-DETAILS.md#7-棕地源码反提三档裁剪) 新增 §7 棕地源码反提三档规则(已有源码但缺 `harness/design/` 与 `CONTEXT.md` 时只读提取最小词汇表与入口运行命令;标准/严格直出 `CONTEXT.md` 并委托 `proj-overview` 刷新 `PROJECT-OVERVIEW.md`/`.html`,轻量仅留对话与 `L0-vision`;严禁新建 `current/` 且不替代 `doctor-harness` `HARNESS-RULES.md` §8);③ 同步回译 `en/skills/design-questionnaire/SKILL.md` 并分发至 4 宿主。
- **出处**:[L2-build-batch3-4](../../harness/design/cross-host-meta-methodology/L2-build-batch3-4.md) + [grill W01](../../harness/questionnaires/archive/cross-host-meta-methodology/grill-cross-host-meta-methodology-batch3-4-w01.md)(R3/R4)。

## 2026-12-11 · 认知四护栏入核:D0 问题重定义、L0 复杂度对冲与有据反方红队影子(ADR-0035)

- **变更(裁决/修订)**:① [SKILL.md](SKILL.md#2-生成问卷) 入口校准闸门内嵌「D0 问题重定义检视」(先拆解预设手段/症状 vs 底层真实需求,排查 XY Problem,若有更本质问题或减法解法同屏并列请人拍板,零额外轮次);② [STAGE-SKELETONS.md](STAGE-SKELETONS.md#第二部分--最小必含总览置顶核对表) L0-vision 风险与约束补入二阶影响与「复杂度对冲」(新增常态文件/规则/门禁必答日常摩擦增量及拟删合对冲的旧机制);③ [WORKFLOW-DETAILS.md](WORKFLOW-DETAILS.md#5-影子卷并行生成与独立子代理评审详规) 独立评审子代理指令升级为「有据反方红队评审」(先站最强反对者/极简派找推翻反例、边界失效与二阶代价,再重评更简解,须凭实据提分歧)。
- **出处**:`grill-with-docs` 路线 B Q1–Q4 用户裁决 + [ADR-0035](../../harness/adr/0035-four-epistemic-guardrails-and-intent-routing.md)。

## 2026-12-11 · 双压测裁决同步(文风粒度/en 豁免/影子超时兜底/同主题 OD 检索/预勾对照必做)

- **变更**:① `SKILL.md` §2 出题默认自核补第二步「按本波主题关键词检索 `OPEN-DECISIONS.md` 纳入命中条」,§4 处理报告前固定自查并记质量信号计数;② `WORKFLOW-DETAILS.md` / `QUESTIONNAIRE-FORMAT.md` / `PROCESSING-RULES.md` 影子时序补齐「10 分钟超时先同步补跑一次,再失败记『影子缺席』继续落盘」兜底;③ `QUESTIONNAIRE-FORMAT.md` 规则 17 明确 60 字软上限仅限中文正文段落(表格/列表/代码注释/`en/` 镜像豁免)、表格仅「来源」列豁免 ≤2 代号制限、拆解不损逻辑连贯,并挂 `audit-check` 活跃问卷 60 字提示扫描(提示非门禁);④ `PROCESSING-RULES.md` 预勾设防第 3 条将「下波零取消关预勾一轮对照」由建议升格必做,处理报告模板新增 `质量信号` 行;⑤ `STAGE-SKELETONS.md` L1/L2 与自声明层明确进入 L1/L2 分层设计必含「被否决替代方案」,仅 L0 愿景小任务免加。同步更新 `en/` 三件(`SKILL.md`/`QUESTIONNAIRE-FORMAT.md`/`PROCESSING-RULES.md` 移除旧 `≤60-char` 误约束)与其余三副本(`OD-8` 四方同步)。
- **原因**:`grill-global-agents-language-w01` 与 `grill-questionnaire-readability-engine-w01` 双压测裁决及人批 Step 5 冲突/授权裁决落地。
- **出处**:`harness/questionnaires/archive/global-agents-language/grill-global-agents-language-w01.md` / `harness/questionnaires/archive/questionnaire-readability/grill-questionnaire-readability-engine-w01.md` / `OD-14` / `OD-32` / `OD-8`。

## 2026-12-08 · P4b 正文瘦身拆 WORKFLOW-DETAILS.md 与引擎纯度清理(cross-host P4b / F089)

- **变更(先迁后删 · ADR-0024)**:① 剥离 `SKILL.md`、`QUESTIONNAIRE-FORMAT.md`、`PROCESSING-RULES.md` 中的历史日期(`2026-10-28`/`2026-11-20`)、`F078` 编号、`../../` 仓外链接与硬编码工具词(`AskUserQuestion`/`CLAUDE.md`)，既往裁决时间线均留存于本 CHANGELOG 既有条目与 [DESIGN.md](./DESIGN.md)；② `SKILL.md` 压缩 `description` 并外拆 [WORKFLOW-DETAILS.md](./WORKFLOW-DETAILS.md)(前置放权详规/实测前置与未验证假设台账细则/影子生成详规/收尾面板详解)，主文件完整保留铁律节、主流程骨架、全部硬停点/单向门条款与按需加载条件，接入三档治理裁剪(轻量档影子默认关)与 4 组抽象能力短句。
- **原因**:`cross-host-meta-methodology` L2 P4b 预算与纯度门禁(主文件 ≤9.5 KiB、0 阻断 0 警戒)。
- **出处**:[L1 §2.7–§2.8](../../harness/design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) + [L2 P4b](../../harness/design/cross-host-meta-methodology/L2-build-batch1-2.md) + F089。

## 2026-12-08 · 影子双入口增量交互与 3 级解析优先级(cross-host P4c / F088)

- **变更**:① [QUESTIONNAIRE-FORMAT.md](./QUESTIONNAIRE-FORMAT.md) 尾部「影子分歧」表下方新增「增量采纳区」(`- [ ] 改采影子 #<N>` / `- [ ] 转下波 #<N>`)与「整体遗漏盲点」(`- [ ] 盲点 <N> 纳入处理`),全部默认 `[ ]` 不预勾(留空 = 维持主区答案);② [PROCESSING-RULES.md](./PROCESSING-RULES.md) 写入 3 级解析优先级(自定义文字 > 主区默认+尾部采影子无冲突直接覆写 > 显式冲突问人,且单向门 🔴 必高亮复核一次)与晚到兜底抽象提问一次确认协议;③ 逐节 diff 同步至 `retro-questionnaire` 并仅更新实际存在的 3 家 `FORK-NOTES.md`(不给 canonical `design-questionnaire` 建 `FORK-NOTES.md`)。
- **原因**:消除影子分歧/盲点须手抄进补充声明的高操作摩擦,并按 L1 §2.11 / grill-W01 R2 提前于 P4b 瘦身落盘防相互覆写。
- **出处**: [L1-contract](../../harness/design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) §2.11 / feature F088。

## 2026-11-20 · 可读性批(文风三规则+自包含原则+解析两条+出题自核+影子时序并行版,questionnaire-readability)

- **变更**:①FORMAT 新增规则 17「出题文风三规则」(单句软上限 60 字/术语首现白话括注/内部代号每句 ≤2,校准起点值+出题后自检执行条款)+「文件结构」节新增**自包含问卷原则**(头部术语速查,一次交互只读一个文件);②PROCESSING 异常表新增两行(✍️ 有文字 = 按文字为准 / 勾选与声明冲突以声明为准,「看不懂」类转大白话重呈现);③SKILL §2 新增**出题默认自核**(默认倾向对照本波引用 OD/ADR 查冲突,范围限本波引用编号);④影子时序三处(SKILL/FORMAT/PROCESSING)由 F078 串行(答完才交付)改为**并行 + 硬时限**(问卷即时交付标「影子进行中」,分歧表落盘前确认点必达,逾期等人先看,仍后到列复核项)。
- **原因**:external-benchmark retro 范式级裁决(大白话/短句/完整表述;过度凝练 = 信息丢失违项目初衷;「一次交互只读一个文件」)+ 影子第三方案;影子抓出出题默认撞 OD-29 教训。
- **出处**: [L0-vision](../../harness/design/questionnaire-readability/L0-vision-questionnaire-readability.md)(条文草稿 = 唯一措辞权威)/ OD-32 收口 / OD-14 回评;OD-8 四方同步(retro 翻转+影子接入 / action·grill 共享修订+分叉维持)。

## 2026-11-05 · 影子卷机制(双版问卷+spawn 指令+diff 判定,decision-unburden F078)

- **变更**:①FORMAT 新增「影子卷」节——`-shadow.md` 命名同波编号/去倾向化双层定义(R6:结构性倾向必去=★·推荐理由·推荐后置排序,信息性材料保留=利弊注释·出题依据;绝对中立不可实现 → 去结构锚定+影子被告知材料性质)/两波形态(W01+ 去逃生舱留自由书;W00 隐去默认倾向列)/随主问卷归档;命名行与归档行同步;②PROCESSING 新增影子 diff 判定节——实质立场比对(立场不同或新论点=分歧,表述差异不算)+「影子分歧」节四列格式+一致率回 OD-14/OD-13;③SKILL 新增「影子卷生成与 spawn」节——时序(主问卷→影子卷→spawn→diff 附录→才交付人,人先看后答)+ R6 指令句锚文(独立评审/零主会话上下文/中立背景包/不强制单选/材料可质疑可不理会)+全波次+token 成本回评注记。en 三件同批回译(hash e204e59d2d35/cd258cf80e15/906bc3a8c7de)+三宿主分发。
- **原因**:decision-unburden L0 验收 9 + L1 §M4-1/§M4-2(铁律 1 不动,影子 = 独立第二意见人裁分歧;全代答形态被否 W01 Q2-A)。
- **出处**: [L1-contract](../../harness/design/decision-unburden/L1-contract-decision-unburden.md) §M4 / feature F078;试点实证 = 后续两 feature 自然使用(非本批 DoD)

## 2026-11-05 · 决策分级 + 预勾默认开 + 低风险批量区 + 置信度 + 前置放权询问(decision-unburden F075)

- **变更**:① FORMAT 新增「决策分级与置信度标注」节(四级文字标签 🔴🟡🟢⚪ 文字在前 + 判据两条:单向门清单完整枚举六项/跨文件联动 ≥5 处 + 误判 ≥2 次强制升中风险不回降,误判判据锚人显式行为)+ W00 模板新增「低风险批量区」节(无勾选框 + 整包确认勾 + `挑出:#BN` 挑出语法);② 预勾翻转:opt-in 默认关 → **默认开**(用户说「不预勾」可关;OD-14 第三轮,ADR-0032),FORMAT 规则 2/13/16 + W00/W01 模板 + PROCESSING 设防节 + SKILL preview 节全线同批;③ 置信度标注 `〔置信:高/中/低〕`(高影响题必标);④ PROCESSING 新增批量区解析节 + 批量区挑出率并入取消率统计口径(设防 1/3 扩展);⑤ SKILL「delegate 白名单接口」节重写为「前置放权询问」三分支(无文件→提议起草锚 L0 层闸门/有且 enabled→问白名单包/有但 disabled→静默)+ 防打扰衰减(defer_counters.proposal/.enable 各 3 次静默,机器可写豁免)+ grill-Q 例外注记,替换「人当次会话明示」被动条件。OD-8 四方:grill-Q 有意分叉(预勾维持 opt-in 关)、retro-Q/action-Q 待同步注记(挂 OD-14 试点回评),各 FORK-NOTES + CHANGELOG 留痕。en 镜像三件同批回译(SKILL 更新 + FORMAT/PROCESSING 新建入 TRANSLATABLE)。
- **原因**:decision-unburden 全链(L0 验收 1/2/3/4/7 + L1 §M1-1–§M1-4/§M3-2 + grill 压测修订 R5/R6 语义);人决策负担诊断 = 全采率 100% 低信息增量 + Felt 2012 逐次确认盖章实证。
- **出处**: [L0-vision](../../harness/design/decision-unburden/L0-vision-decision-unburden.md) / [L1-contract](../../harness/design/decision-unburden/L1-contract-decision-unburden.md) / [ADR-0032](../../harness/adr/0032-decision-tiering-default-delegation.md) / feature F075

## 2026-10-29 · 收尾第 4 问改规划段先行(action-Q 轻量确认)

- **变更**:收尾面板第 4 问重写——design-Q→long-running 衔接从「进入长期实现」改为「只衔**规划段**」(反推 feature_list 落盘,不动代码);规划完成后由 long-running **实现停点提问**(四选项:本会话继续 / 压缩后继续 / 新会话实现★ / 暂不衔接)决定是否与在哪个上下文进实现;提议时机语义(压测拒→紧接 / 接受→压测后再提议)不变。对侧 long-running SKILL.md(description/§5.4/§5.5/§7)同批修订,见其 CHANGELOG;en 镜像随批回译(stamp e292f0876bad)。
- **原因**:重型任务会话持续到压测收尾时上下文已膨胀,直接进实现违背 long-running「从落盘文件重建、不依赖会话上下文」(其 §5.3)的自身理念;规划产物落盘后实现期另起上下文零损失。用户经 action-Q 轻量模式确认(confirm-list 七条全确认 + 实现停点提问选「四选项显式建议」)。
- **影响**:SKILL.md#收尾面板第 4 问(已双侧同步);DESIGN.md D39
- **出处**:本会话 action-Q 轻量确认(对话内确认摘要,免归档)

## 2026-09-27 · skill-audit 修复批(canonical 侧,confirm-skill-audit-fix 裁决 Q1/Q2/Q5③)

- **变更**:① D34 归档规则「处理报告全文制」四方同步收口(本 skill 为 canonical,grill/retro/action 三副本跟进);② PROCESSING-RULES 新增「修订前置检查(OD-8 执行步骤)」节(改引擎前强制 grep 三副本,同步或声明二选一);③ 落盘映射表结构修复(LN 表后悬空五行并回单表);④ 落盘路径四处补 `<feature>/` 段(SKILL + PR,对齐 STAGE-SKELETONS/HARNESS-RULES 第七节);⑤ FORMAT 规则编号引用修正 ×2(「见规则 15」→13、「按规则 13」→14);⑥ 分工表旧三件命名 LN 化;⑦ 「dogfood 修订」节名引用按 DESIGN 实际节名修正;⑧ 「阶段」残留改「层」(SKILL ×3 + PR ×1);⑨ SKILL 日期注记剥离(见 09-25 条)。
- **原因**:2026-09-27 skill 体系全量审查([报告 01](../../harness/design/skill-audit/01-report-questionnaire-skills.md) 高-1/高-2/中-1/中-2/中-3/中-5/低-1/低-4/低-5);08-20 两笔 canonical 修订(D34/D38)未走 OD-8 四方考量。
- **影响**:PROCESSING-RULES/SKILL/FORMAT 规则本体(已双侧同步);逐条明细 = [归档问卷处理报告](../../harness/questionnaires/archive/)。
- **出处**:问卷 confirm-skill-audit-fix-w00/w01 + [修复计划 05](../../harness/design/skill-audit/05-fix-plan.md) 批次 B。

## 2026-09-25 · 入口校准闸门补内容语料画像(MDreader 教训补丁)

- **变更**:入口校准闸门必出示项扩为三项——项目理解摘要 + **内容语料画像**(用户核心内容形态及占比,如「数学笔记:公式约 20% + 表格 + 流程图」「技术文档:代码块为主」;直接决定渲染域范围与选型粒度)+ 本层设计焦点。教训:MDreader 项目入口校准漏问语料画像,数学场景迟至验收期才补范围,拖出 F009 全链返工(教训日期 2026-08-26)。原挂 SKILL.md 规则本体的「MDreader 教训 2026-08-26:……拖出 F009 全链返工」日期注记,2026-09-27 skill-audit 修复批剥离迁入本条,规则本体只留语义。
- **原因**:MDreader 教训——入口校准漏问语料画像,渲染域错配迟至验收期才暴露,返工成本前轻后重。
- **影响**: SKILL.md#生成问卷(入口校准闸门)
- **出处**: commit d024d3c

## 2026-08-20 · P1 治理历史迁移(governance-history-split F040)

- **变更**:① SKILL.md 17 处带日期治理注记剥离(规则现值保留;无日期判例论证保留);头部加索引行;② DESIGN.md 收敛为「定位/设计决策 D1–D38/已知限制」三节——引擎同步记录 ×3、SKILL.md 分层迁移评估、引擎复制声明内同步事件、格式反馈事件叙述迁本 CHANGELOG;③ 无 FORK-NOTES(本 skill 为引擎 canonical,自身无规则本体级分叉)。
- **原因**:ADR-0024 治理历史分离 P1。
- **影响**: SKILL.md#全部、DESIGN.md#全部
- **出处**: [L1 契约](../../harness/design/governance-history-split/L1-contract-gov-history-split.md) + ADR-0024

## 2026-08-20 · grill-design-q 三透镜压测修订(D31–D38)

- **变更**:W00 价值定位(防漏优先)/ 入口校准闸门(D32)/ 收尾面板化(D33)/ 处理报告全文归档(D34)/ 推理句分级(D35)/ delegate 白名单接口(D36)/ 形态×协议交叉表(D37)/ 规格同步修复(D38)——9 项修订全执行(⚠ 两项草案另行确认后落地);残余张力落 OD-27 / OD-28。决策表留 DESIGN.md。
- **原因**:grill-Q 三透镜(软件工程/第一性原理/项目哲学)压测 design-Q 规格。
- **影响**: SKILL.md(入口闸门/时序/delegate 接口/收尾面板)、STAGE-SKELETONS(交叉表)、FORMAT/PROCESSING
- **出处**: [grill-design-q-w01](../../harness/questionnaires/archive/_misc/grill-design-q-w01.md)

## 2026-08-19 · SKILL.md 分层迁移评估:全量缓行(**后被推翻**)

- **变更**:样板迁移(design-Q 第 92 行 dogfood 过程叙述收拢)+ 评估结论「全量分层迁移低收益缓行」——扫描实测 9 skill 日期注记多为规则出处与原值(纯过程叙述 <5%);ADR-0023 主要价值 = 升格机制 + 教训归位纪律,而非存量一次性大迁移。
- **原因**:grill-Q skill-family W01 Q8-A(ADR-0023)。
- **⚠ 后续(2026-08-20)**:本评估的「缓行」结论被 [ADR-0024](../../harness/adr/0024-governance-history-split-dual-form.md) 推翻(用户立项治理历史分离,Q1-C 裁决注记全迁)——评估的事实判断(注记多为出处型)仍成立,执行判断被新裁决取代。ADR-0023 已补「后续演进」注记。
- **影响**: (评估结论,无文件变更;推翻后由本 CHANGELOG 首条执行)
- **出处**: ADR-0023 + [grill-skill-family-w01](../../harness/questionnaires/archive/_misc/grill-skill-family-w01.md)

## 2026-08-18 · 引擎规则 4 修正(✍️ 自定义位置)

- **变更**:QUESTIONNAIRE-FORMAT 规则 4——「✍️ 自定义」由「紧跟 🤔 之后」改为「紧跟所有选项(含 ★推荐)之后、固定为题目最后一位」,消除与规则 13(推荐居末)的顺序矛盾(该矛盾是「✍️ 行结构性遗漏」的根源,grill-Q first-principles W01 曾 10 题全漏);grill-Q / retro-Q 模板示例同步;四副本 × 双侧同批同步,无新有意分叉。
- **影响**: 四份 QUESTIONNAIRE-FORMAT
- **出处**: grill-Q first-principles W01 补充声明

## 2026-08-08 · 格式参数统一(题量 10 / 小波 ≤3)

- **变更**:题量上限 10–15 → 10;小波阈值四份统一 ≤3(action-Q ≤4 → ≤3 为有意分叉修订,不撤销 confirm-list 语义分叉)。
- **原因**:grill-harness-file-mgmt-w01 压测补充声明用户裁决 + 后续确认「四份统一 ≤3」。
- **影响**: 四份 FORMAT 规则 8 + 四份 SKILL.md 第 2 步
- **出处**: [grill-harness-file-mgmt-w01](../../harness/questionnaires/archive/harness-file-mgmt/grill-harness-file-mgmt-w01.md)

## 2026-08-07 · 未验证假设生命周期管理(D27–D30)

- **变更**:SKILL.md §1 补台账维护 + 复用前重验;§5 闸门汇报;扩散 action-Q(复用前重验)。决策表留 DESIGN.md。
- **原因**:action-Q 确认清单(confirm-design-q-unverified-assumptions-w00,15 条确认 + 小波裁决)发现验证纪律锚定「出题时」的缺口。
- **影响**: SKILL.md#探索与验证、#循环与终止
- **出处**: confirm-design-q-unverified-assumptions-w00(archive/_misc/)

## 2026-08-06/07 · skill-spec-revamp(D23–D26 + 四副本落盘映射同步 + Q7 深钻)

- **变更**:① 骨架增强(HLD/LLD 判别法则 + 最小必含 H1–H5/L1–L5 + 坍缩分档,仅 design-Q 不扩散);② 方案 R(落盘路径配置化)设计后**放弃**,回归硬编码 `harness/`(ADR-0011,D23 superseded);③ 引擎同步:canonical 落盘映射改后四副本落盘映射节同步(仅该节 diff 0,不含各副本有意分叉区),long-running §5.3 读归档路径同步;④ Q7 深钻结论:retro 文档落点 = 项目固有 `docs/retro/`;四副本同步只改「描述宿主项目落盘路径」的字符串,不改 skill 自身目录内部相对引用(判据:`./docs/...` 指 skill 内部 vs `docs/...` 描述宿主)。设计套 harness/design/skill-spec-revamp/。
- **影响**: STAGE-SKELETONS/PROCESSING-RULES/QUESTIONNAIRE-FORMAT + 四副本 + long-running §5.3
- **出处**: [grill-skill-spec-revamp-w01](../../harness/questionnaires/archive/skill-spec-revamp/grill-skill-spec-revamp-w01.md) + ADR-0011

## 2026-08-03 · 预勾开关化 + 实测前置(OD-14 修订 + 标准流程)

- **变更**:① 预勾选 = opt-in 开关默认关;选项排序(非推荐在前 → 逃生舱倒数第二 → 推荐最后)= 默认行为;单向门永不预勾;预勾设防开关开启时适用;四份副本同步(OD-8 重访触发①命中),问题级排序仅 design-Q 保留;② SKILL.md「生成问卷」前新增「实测与调研前置」标准流程(调研现状/不假设/多实测/多获取信息/及时保存)。
- **原因**:OD-14 默认勾选试点修订(confirm-pregou-switch-w00 全确认)+ action-Q 确认(confirm-testing-preflight-w00 全确认)。
- **影响**: 四份 FORMAT/PROCESSING + SKILL.md
- **出处**: OD-14 + 归档确认清单(archive/_misc/)

## 2026-07-24 · 引擎修改三方同步(D22)+ grill-Q 复制引擎(D21)

- **变更**:① PROCESSING-RULES 降风险协议 step 1 + 落盘映射——双向门逃生舱由「采用推荐项,不进 OD」改为「采用推荐项 + 进 OD 标注」,三份同步无漂移;② grill-questionnaire 建立并复制引擎(D18 机制扩为三方)。
- **影响**: 三份 PROCESSING-RULES + 三份 DESIGN
- **出处**: grill-Q dogfood W01 补充声明

## 2026-07-23/24 · dogfood 修订(D13–D22)+ 创建起源

- **变更**:① 创建:grill-with-docs 11 轮串行问答设计定稿(D1–D12,2026-07-23)——动机 = 一问一答交互延迟拖垮启动前完整设计,解法 = 多波次 Markdown 问卷;② dogfood 修订(D13–D22,retro-questionnaire vision W1/W2 + hld W1 实跑产出):补充声明区/小波阈值/TODO 四时机/dogfood 可选步骤/坍缩选项/引擎复用改复制/坍缩细化/降噪撤回(D20)/引擎三方(D21)/逃生舱进 OD(D22)。
- **影响**: (创建期全文件;修订落 FORMAT/PROCESSING/SKILL/STAGE-SKELETONS)
- **出处**: retro vision/hld 归档问卷(skills/retro-questionnaire/docs/questionnaires/archive/)+ grill-with-docs 会话
