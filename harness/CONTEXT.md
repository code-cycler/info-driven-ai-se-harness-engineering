# CONTEXT — 术语表

> 纯术语表:只放概念定义,不放决策(见 [harness/adr/](adr/))与实现细节。
> 首次创建:2026-07-28。
>
> **规范导航(2026-08-14,grill-Q methodology-improvement W01 Q10)**:文档冲突裁决的规范优先级唯一权威处 = [AGENTS.md](../AGENTS.md)(方法论主张 > ADR > CONTEXT 术语 > skill 规格 > 实操文件),此处不复制。本表只补 AGENTS.md 未覆盖的一层:**设计套内层级裁决——HLD 契约(接口契约 / 全局选型 / 模块边界)优先于 LLD 细节;LLD 与之冲突时以 HLD 为准,改契约必须走 [ADR-0021](adr/0021-design-implementation-deviation-governance.md) 治理性偏差路径**(W01 Q1 裁决;规格落地随 design-Q 数字层级改造一并写入,见 TODO 对应立项块)。

## 双支柱

方法论的核心理念,相乘缺一为零(详见 [methodology_v5 §二](../docs/methodology/methodology_v5.md)):

- **第一支柱 · 以信息为核心**:与 AI 协作的本质是信息流转;瓶颈在有效上下文的质与量,以及对抗 AI 在信息真空中的幻觉式自作主张决策。
- **第二支柱 · 驾驭工程 = AI × 软件工程**:AI 是加速器,软件工程纪律(设计先行 / TDD / Code Review / ADR / 复盘)是骨架。

## 第一支柱术语分层(v3)

第一支柱相关术语的层级归属(详见方法论文件 [§2.1 / §5.1](../docs/methodology/methodology_v5.md)、哲学文件 [§1.2](../docs/methodology/philosophy_v7.md)):

- **信息断层** = 返工的根源框架,分两类:人与人断层(由 AI 替代角色解决)、人与 AI 断层(由问答对齐解决);返工是其可见症状。
- **信息流转** = 过程模型:上下文进入模型,模型产出结果,结果沉淀为新的信息。
- **有效上下文** = 质量度量(度量层):不易产生幻觉、精准命中当前任务的信息量;经验值 200k 模型约 120k,1m 模型约 400k。
- **背景缺失** = 幻觉根因(机制层诱因):分 (a)(b) 两类(见下)。
- **信息真空** = 背景缺失的形象别名:AI 在其中自作主张的真空地带。
- **机制层 / 度量层 / 症状层** = 三层立论模型(因果链,非同级分类):机制层(AI 幻觉式自作主张决策,根因)→ 度量层(有效上下文)→ 症状层(返工)。
- **vibe coding** = 不交代背景、不设约束、AI 自由发挥的编程方式;方法论的首要治理场景。
- **(a)(b) 盲区** = 背景缺失两类:(a) 知道但没写 → preview / 问卷捕获;(b) 自己也不知道(隐含假设)→ grill 对抗逼出。

## 推进受挫谱系(2026-09-09,grill-with-docs 深钻结晶)

> 来源:哲学 v7 挑战报告(游离)挑战一「返工无操作化定义 → 核心因果链免疫检验」深钻,用户四问裁决:谱系化+锚定子类 / 三字段事件制 / 补测式死亡快照 / 完整落盘。挑战一据此从「认识论级致命」降为「高——已修复待实测」(残留:无对照/基线的个人开发者结构性限制,只能自身时间序列积累重访信号)。

- **推进受挫** = 症状层顶层概念(作者初始意图补述,落笔为「返工」的差异属 (a) 类盲区活例):机制层导致的推进障碍,三结局谱系——**搁置/放弃**(项目级死亡)/ **返工**(项目继续推进时的可观测症状)。过新词三条件:项目管理 abandonment/stalled 无三结局统一谱系对应,作者特有结构。
- **返工** = 推进受挫的**可测量锚定子类**,继续承担三层模型症状层职能(顶层概念不替换它)。操作化定义(**三字段事件制**):**返工事件** = 曾被认为「完成/可用」的产出,核心假设被推翻,须重新投入才能恢复推进——不问归因,归因靠字段。retro 采集三字段:① **深度**:**重构型**(推翻契约层假设——接口/架构/数据模型/选型,改动半径越过模块边界)/ **缝补型**(契约不动,局部修补实现);② **粗归因**四选一:信息断层/能力边界/需求漂移/集成意外(不求精确,求 MC-01「反例连续出现」可识别);③ 耗时估计(可选,不强制)。状态:规范已定义,未实测(首次 retro 采集后升「本仓库已实测」)。
- **受挫死 / 自然死** = 搁置/放弃结局的死亡状态二分:**受挫死** = 死时有未解决返工积压(卡住的 feature_list 项/修不完的 bug 链/TODO 停滞);**自然死** = 干净收官或干净转移(个人项目正常代谢,与因果链无关)。判定材料全部为仓库客观状态,支持**补测式死亡快照**(死后任意时刻从 feature_list/TODO/git 补判,不依赖临终配合;retro-Q 触发场景含「项目搁置/放弃时(建议非强制)」);不可重建的仅自由文本死因(信号量最低,接受丢失)。

## 两类漂移(2026-09-25,grill-with-docs 深钻结晶)

> 来源:「大项目实践表现」深钻:用户「文件漂移落后」直觉经代码库核对锐化为两类——既有机制(铁律 / 三条同步脚本 / OD-8)全部只覆盖第一类,第二类仅有原则无流程,为方法论真空白(治理走 [OD-29](OPEN-DECISIONS.md))。

- **文件-文件漂移** = file-to-file drift:同一事实多处双写后不同步(单源失守)。v5 §11.17「引擎漂移」/ §11.22「标准句脱节」均为其实例;既有治理 = 核心定义子串多处一致(ADR-0005)+ 特定文件对脚本(skills-sync-check / i18n-check)+ OD-8 保留现状声明。学科参照:违背 single source of truth 的同步债。
- **文件-现实漂移** = file-to-reality drift:沉淀文档落后于代码与项目实际状态(文档腐化,documentation rot)。既有对策仅铁律 6「脱节时先更新文档」(原则级自律)与 proj-overview「视图过期→回源核对」(下游兜底),无检测 / 保鲜流程。与第一类不同物:消除双写(单源化)不能消除它——单源也会落后于现实。
- **纠缠态** = 两类并发时的失效临界:多处副本互不同步、且都落后于现实,读者(人或 AI)无从判断哪个可信——信息资产翻转为信息负债。
- 修复路径分流(2026-10-22,project-state-machine L1-W01 Q3,详见 [L1 契约](design/project-state-machine/L1-contract-project-state.md)「部署运维」节 + [ADR-0027](adr/0027-unified-state-model-projection-oneway.md)):文件-文件漂移 → 状态机权威,自动修载体派生区(留痕);文件-现实漂移 → [ADR-0016](adr/0016-method-claim-assurance-contract.md)「疑似失效 → 暂停采用 → 人裁决」语义,暂停相关断言升人裁决;分流载体 = state-check.py 断言分级。
- 边界:retro 粗归因字段「需求漂移」指外部需求变化,不属本节两类(内部文档漂移)。

## 人机分工术语

- **判断性决策** = 需要选择目标、方案、优先级、风险取舍,或确认需求 / 设计 / 测试是否符合意图的决策;它改变或确认「做什么、为何做、是否接受结果」,不能仅因执行成本低而视为纯执行。
- **纯执行类决策** = 在人已批准的目标与规格内,只选择不改变意图、范围或风险边界的执行细节;它回答「按既定要求怎么做」,而不是重新判断「应该做什么」。
- **两者关系** = 「AI 不能自主做判断性决策」不等于 AI 不能执行带有局部选择的动作;只有被明确约束在纯执行类范围内的选择,才属于决策下放讨论的对象。

**最小判别表(v7,承接 W02)**:

| 判别问题 | 归类 | 默认处理 | 例子 |
|---|---|---|---|
| 是否改变目标、优先级或「为什么做」? | 判断性决策 | 必须由人选择并确认 | 把「做导出」改成「做实时同步」 |
| 是否改变风险边界、验收标准或不可逆状态? | 判断性决策 | 必须由人审查;必要时暂停动作 | 删除数据、发布版本、改变验收门槛 |
| 是否只在已批准目标、规格和边界内选择可逆执行细节? | 纯执行类决策 | 可在白名单、留痕和紧急关闭约束下下放 | 在批准的字段映射内调整函数名或文件顺序 |
| 无法判断是否改变上述任一项? | 存疑 | 按判断性决策处理,先请求人确认 | AI 自称「只是优化」但影响范围不明 |

该表是术语判别契约,不是 delegate 的完整白名单或运行时实现规格。

## 决策减负术语(decision-unburden,2026-11-05)

- **决策分级四级标签** = design-Q 出题侧的决策分层体系,**文字在前、符号为辅**:高风险·单向门(🔴)/ 中风险·广影响(🟡)/ 低风险·双向门(🟢)/ 纯执行(⚪);判据锚客观信号(单向门清单 / 跨文件联动 ≥5 处),不锚 AI 主观;误判累计 ≥2 次强制升中风险不回降。判据与防线规格单源 = design-Q QUESTIONNAIRE-FORMAT「决策分级与置信度标注」节。
- **automation bias(自动化偏差)·橡皮图章** = 人对自动化输出过度顺从的实证现象;本项目锚 Felt et al. 2012(ACM CCS,安装时权限弹窗仅 17% 用户注意、3% 答对含义)——**外推边界注记**:Felt 实证的是「高频低风险确认的注意力衰减」机制(机制层适用),其场景(被动弹窗/一次性/零投入)与本项目主动问卷不同向,本域证据 = 全采率 100% + 护栏观测;防其复发的机制 = 三设防(取消率/落盘确认点/3 波警告)+ 批量区挑出率 + 影子第二意见。
- **LOA·L4-L5 分界** = Parasuraman / Sheridan / Wickens (2000) 自动化等级模型中「决策建议生成可放权(L4),决策执行需人批(L5)」的理论分界——本 delegate 白名单语义(建议升级 AI 提、清单变更人批)与 ★推荐机制的理论出处。
- **放权询问** = 问卷家族(design-Q / action-Q / retro-Q)启动时的前置三问分支:无 delegation.md → 提议起草(锚 L0 层闸门);有且 enabled → 问「本次是否启用白名单包确认」;有但 disabled → 静默全问人;配套防打扰衰减计数器(defer_counters,机器可写豁免)防元决策退化为新弹窗(Felt 教训)。grill-Q 永不启用(对抗性场景)。规格单源 = design-Q SKILL「前置放权询问」节。
- **单向门清单 ↔ 永不下放清单(成对消歧)** = 同源枚举、两层用途,勿混:**单向门清单**(发布 / 删除 / 花钱 / 脱敏 / canonical 修订 / skill 家族增减)用于**出题侧分级判据**(design-Q 决策分级:触清单 = 高风险·单向门,永不预勾不入批量区);**永不下放清单**(delegation.md 禁区)用于**下放侧禁区判定**(判断权/安全/合并发布/产品意图/删除/自分类,永不下放 AI)。两清单在「删除/发布/脱敏」等项上重叠但语义层不同——前者管「这道题怎么出」,后者管「这类决策谁来做」;delegation.md 禁区以单向门全枚举 + 判断权条款与分级判据保持一致(防 §4.5 与 FORMAT 枚举打架,grill decision-unburden R3)。

## 术语治理(2026-08-05 审计)

repo 级设计 P2 术语折中审计(2026-08-05):按判定方向(替换有学科标准对应且语义重叠者、保留无学科对应或学科词语义偏移者)逐词判定,**8 术语全部保留**——核心术语均有作者特有语义结构,学科标准词无法无损替换;学科参照注记如下。长期全面审计(B 方案)在 TODO。

| 术语 | 学科参照 | 判定 | 理由 |
|---|---|---|---|
| 信息断层 | 人因工程:信息加工缺陷 / 信息缺口 | 保留 | 两类区分(人与人 / 人与 AI)是作者特有结构,学科词无对应区分 |
| 信息流转 | 通用:信息流 | 保留 | 过程模型,通用概念 |
| 有效上下文 | 人因工程:认知负荷 / 工作记忆(语义相关) | 保留 | 无单一标准词;**两套尺度不可换算(2026-08-10 grill-Q W01 Q5):120k/400k token = 模型注意力稀释 ≠ 人认知负荷(人脑决策疲劳),仅类比相关** |
| 背景缺失 | 人因工程:情境意识(situation awareness)丧失 | 保留 | (a)(b) 区分核心概念,作者特有;**学科精确化(2026-08-10 grill-Q W01 Q4):背景缺失 = 情境意识感知层(Endsley);AI 猜测补全 = 心智模型/schema 驱动(Norman),非情境意识本身** |
| 信息真空 | 无直接对应 | 保留 | 形象别名,机制层核心句用词;从属背景缺失已定义;暂不合并(合并将改写 ADR-0005 核心子串) |
| 机制层 / 度量层 / 症状层 | 模型结构名 | 保留 | 因果链模型,非自造概念类 |
| vibe coding | 行业术语 | 保留 | 非自造 |
| (a)(b) 盲区 | 无 | 保留 | 作者特有区分核心概念 |

**新词引入三条件门槛**(后续新增术语必过):① 学科标准词无对应;② 方法论必需(无法用现有词表达);③ 定义清晰(落本表或正文首次定义处)。

**文风三原则**(2026-10-18,howtospeak W02 Q6-B;两档适用边界与变通条款见「可读性基线」节):① **未登记术语化的新隐喻不落盘**——与三条件门槛互补:门槛管「进词表」,禁令管「不进词表就别用」;② **一句一义**(与全局「AI 写作语言规范 · 一句只说一个论断」对齐)——一个句子只承载一个论断,关键处的补充重述属合法变通(见可读性基线·变通条款);③ **分层表述优先**——数据 / 主张 / 操作分层列出,优先于嵌套长句。

**术语定义前置**(2026-10-18,Q3-B 硬规则):对外件中每个受控术语**首次出现处**必须内联括注一句或紧邻链接(存量分批补齐,见 TODO);此后新增文件随写随守。

## 外源透镜概念分立(howtospeak,2026-10-18 grill-Q W01)

> 来源:[grill-howtospeak-w01](questionnaires/archive/howtospeak/grill-howtospeak-w01.md)(透镜 = MIT OCW《How to Speak》,Patrick Winston)。外源概念按新词三条件门槛分流:下表三词过门槛(① 学科标准词无对应 ② 方法论落地必需 ③ 定义清晰);纯装饰性外源概念(empowerment promise / fence / cycling / hapax legomenon 等)不登记,随用注明出处即可。

- **salient idea(凸出想法)** = 项目/文档的主命题——「关于什么」的一句话凸出表达;区别于 slogan(怎么被记住)与 symbol(视觉锚)。W01 Q5 裁决:本项目 salient idea = 「信息断层 → 返工,问答对齐是对抗手段」链;**落地句(2026-10-18 批准)= README「这是什么」引用块:「AI 返工的根子是信息断层;把信息管起来——对齐、沉淀、绝不丢失——返工消失,纪律变便宜。」**
- **冷读者测试** = 不知情验证:零项目上下文的读者(AI 试点版 = 新会话冷 AI;原版 = 不了解项目的人)限时读完目标文档后复述关键主张,与作者意图对比。课程依据:「知道你在做什么的人会幻觉出内容里不存在的东西」——知情审阅者(含建造 AI)不可自测可读性/说服力。两变体:入口说服力层(README 5 分钟)/ 主张保真度层(方法论复述)。**归宿(2026-10-18 OD-33 裁决)= 轻量机制化**:canonical 升版前跑方法论复述、README 大改后跑入口测试,修订 checklist 提醒级,不设硬 DoD 门。
- **介质自觉** = 按介质类型选择信息重复策略:随机访问介质(文档)→ 单点权威 + 派生视图;线性介质(对话/会话)→ 关键约束按节点重申(cycling 的工程化);派生介质(视图)→ 以源文件为准。方法论小节候选(Q7-B,⚠ canonical 审查中)。
- **slogan / symbol(传播把手)** = 一句话记忆把手 / 视觉记忆锚;与 salient idea 分立(W01 Q6 裁决概念分立防混用)。现在不立,推迟到 OD-6 重访(市场验证信号)一并做。

## 可读性基线(2026-10-18 grill-Q howtospeak W02)

> 来源:[grill-howtospeak-w02](questionnaires/archive/howtospeak/grill-howtospeak-w02.md)(Q1-C / Q2-B / Q4-D+自定义 / Q6-B + 补充声明)。三判据为 ISO 24495-1:2023(Plain Language)的**阐述性借用,非认证、非经验证方法**(与学科挂接诚实标注先例一致)。

- **三判据**:读者能**找到**(导航 / 锚点 / 导读分层)、**理解**(术语定义前置 / 句式约束)、**使用**(最小采用切片 / 操作规范)所需信息。
- **两档适用面**(Q1-C 定豁免边界;2026-11-20 questionnaire-readability 批改分档制;2026-12-11 W01 压测与冲突裁决补正):推行**读者与用途制**(按交付那一刻「读者是谁、用来做什么」分档,区别于旧「按文件类型」)——**强制档** = 人要据此做决策、或必须读懂的产出(含**交互工件**,即用户在场要读懂并据此决策/勾选的 AI 产出,如问卷、确认清单、层文件、设计文档、汇报、待确认处理报告、OD 决策条目及 `TODO.md` 勾选行/核验行),交付给人阅读/作答的那一刻起适用全部可读性规则;**不强制档** = 纯记录、给机器读的产出(状态文件、日志、台账、引擎两件 `QUESTIONNAIRE-FORMAT.md`/`PROCESSING-RULES.md` 操作规范、已归档问卷,以及 `STATUS-LOG.md` 等纯回溯记录;同文件内按行用途切分)。档位按「交付那一刻」判定,归档后转记录档。原对外件清单(README / methodology_v5 / philosophy_v7 / practical_v1 / skill SKILL.md / CHANGELOG / en 镜像)天然属强制档,清单保留作速查;其中 `en/` 镜像豁免中文「单句软上限 60 字」条款(英文可读性另议,engine Q2-A)。分档口径对齐全局入口「AI 写作语言规范」节(措辞权威 = global-agents-language 批 L0 文件);skill 规格与文风要求冲突时,以读者用途制为准。
- **变通条款**(补充声明 + Q4 自定义):「一句一义 / 短句优先」在**关键、晦涩、易误解处**允许并鼓励**补充确认式短句重述**(「也就是说……」「换句话说……」式,对应英语口语 just to confirm / does that mean);**根本目的 = 准确传达,防误解优先于防冗余**——书面介质在关键处的局部 cycling,与「介质自觉」词条互补。
- **超长句信号**(Q4-D;2026-12-11 engine Q9-A 扩充):`audit-check` 对对外件集报告 >120 字连续句、对活跃问卷(`harness/questionnaires/*.md`)报告 >60 字中文段落句(按句号/分号切分,表格与列表项豁免),均为提示非门禁。
- 文风三原则与定义前置硬规则见「术语治理」节;skill 输出文风锚见 proj-overview(试点中)。

## 双模信息架构(2026-12-11,grill-with-docs 路线 A 深钻结晶)

- **冷热与模态三分野** = 按消费端硬约束(人脑工作记忆 vs 模型有效上下文窗口)划分文件形态与冷热边界,根治人读与 AI 审计台账混装:**① 人读热入口**(只留全局架构与未完活项:`PROJECT-OVERVIEW.md` 掌控全景、`TODO.md` 未完待办、`OPEN-DECISIONS.md` 未收口活项);**② AI/审计冷台账**(按需冷查、移出热加载面:`state.json`/`state.db`、`STATUS-LOG.md` 承接已完成批次流水、`OPEN-DECISIONS-ARCHIVE.md` 承接已收口旧账、`delegation-log.md`、`waste.log`、归档问卷;`state.md` 砍掉全量路径裸表,仅保留状态树与异常摘要);**③ 人机共读契约面**(`AGENTS.md`、`SKILL.md`、层契约、`ADR`、`CONTEXT.md`、正典正文——顶部给结论速览,历史修订流水下沉文末或独立 `CHANGELOG`)。与可读性基线互补:可读性管句级表达,本架构管文件级负载与冷热物理分离。

## 认知与压测四护栏(2026-12-11,grill-with-docs 路线 B 深钻结晶,ADR-0035)

- **D0 问题重定义检视(质疑问题本身)** = 设计与深钻入口校准时的前置穿透动作:先拆解用户表述中的「预设手段 / 表象症状」与「底层真实需求」,排查 `XY Problem`(把手段误当目标);若存在更本质的问题或减法解法,在同一校准交互中并列呈现供人拍板(挑战问题框架属 AI 受托义务,不违背决策权在人)。
- **第一性原理根因穿透** = 修复治理痛点或排障实现时的底层约束:剥离历史补丁与表象,回到物理/认知硬约束或代码因果链最底层定位机制断层;治理改进优先删合旧规则而非叠新补丁,代码排障严禁掩盖症状或篡改断言凑绿。
- **D9 二阶与长期演化影响 + 复杂度对冲原则** = `grill-questionnaire` 第 9 个通用压测维度(与 `D4` 一阶技术故障互补),专门推演改动成功落地后的跨模块耦合涟漪、用户/维护者行为异化、系统复杂度净增与长期维护成本;配套 `L0` 与哲学层的**复杂度对冲原则**——凡新增常态文件、规则或校验门,必交代日常摩擦增量及拟删合对冲的旧机制。
- **有据反方红队(事前验尸)** = 对抗同源模型顺从回音室的压测与影子姿态:`grill-Q` 首波先假设方案整体错误,站最强反对者/极简派角度寻找致命反例与少做解法并置顶;`design-Q`/`retro-Q` 影子子代理升级为「先找反例、边界失效与更简解,再重新评估给出立场」(须凭实据提分歧,禁无据为反而反)。
- **四大自然意图导览** = 面向人类使用者的 11 个 skill 顶层认知收纳视图(底层 11 个独立自包含包不变):**想清楚**(design-Q / action-Q / grill-with-docs)、**挑毛病**(grill-Q)、**动手干**(long-running / delegate)、**看全局**(proj-overview / project-state / doctor-harness / host-bootstrap / retro-Q)。

## 项目学科地图(2026-08-10 grill-Q discipline-mapping W01 产出)


> 哲学正文只挂「立论核心学科」(其机制直接支撑方法论立论);本节承载**完整学科全景**——实践对应但无立论贡献的学科。挂接判据与分层策略见 [ADR-0014](adr/0014-discipline-mapping-strategy.md)。
>
> **性质标注(2026-08-18,grill-Q first-principles W01 Q4)**:本地图为**阐述性装饰 / 灵感来源记录**——立论逻辑不依赖本表(承重测试:删除全部学科注脚,四条立论无一逻辑塌落);表的价值 = 检索入口与启发溯源,不是论证依据,不产生验证义务。

### 立论核心学科(进哲学正文)

| 学科 | 支撑的立论机制 | 哲学挂接处 |
|---|---|---|
| 人因工程 | 背景缺失 → 情境意识丧失 / 猜测补全(心智模型) | §一 |
| 软件工程 | 无护栏 → AI 产出悄悄劣化 | §二 |
| 运筹学 | 判断成本有限资源(80/20) | §三 |
| 安全科学 / 可靠性工程 / 韧性工程 | 系统级安全 + 失败预念 + WAI/WAD | v5 **第四学科视角**挂接(2026-08-10 澄清非支柱;原称「第五学科视角」,2026-08-13 更名) |

> **安全 / 可靠性 / 韧性术语边界**(消除建桥研究的混用):**安全科学**(Leveson STAMP,安全 = 系统级控制)**≠ 可靠性工程**(Reason / HRO,潜伏条件 + 失败预念)**≠ 韧性工程**(Hollnagel Safety-II,**WAI = Work-As-Imagined 设想中的工作 / WAD = Work-As-Done 实际执行的工作**,两者缝隙即适应空间)。哲学用「安全科学」统领,细节落本地图。

### 实践对应学科(本地图层,不进哲学)

| 学科 | 项目实践映射 | 路线图层 |
|---|---|---|
| 系统工程 | 5 环节闭环 / 系统级约束 / 三区模型(docs·harness·skills)/ harness 工程化 | L0 元层 |
| 认知科学 | 人因工程的基础学科(**人因 = 应用认知科学**);AI 幻觉 / 认知失效的底层 | L0 元层 |
| 配置管理 CM | `_vN` 版本规范 / `waste/` 归废 / harness-check / SemVer + 基线 + 变更控制 | L2 |
| 质量管理 QMS | 脱敏门三道 / DoD / 受控文件 / CAPA | L3 |
| 项目管理 PM | VISION / HLD / LLD / retro / TODO / PMBOK 启动-规划-收尾 | L4 |
| 知识管理 KM | ADR / CONTEXT / OPEN-DECISIONS / 归档只移不删 / SECI 显性化 / Lessons Learned | L5 |

### v7 治理进化映射

学科进入本项目治理时,必须从知识名称转译为可执行边界。下表是完整字段的当前映射;哲学正文只保留阅读摘要。**最小证据**是本项目能够承担的最低可核验记录,不是学科实证或下游效果证明。

| 学科知识 | 治理机制 | 最小产物 | 最小证据 | 触发条件 |
|---|---|---|---|---|
| **系统工程 / 需求工程** | 需求追踪、不变量、验证与确认、变更影响分析 | 方法不变量、验证卡、受影响引用清单 | 每条不变量能指向唯一权威与一条最小验证记录 | 核心主张跨文件或跨 skill 传播时 |
| **认识论 / 测量科学** | 区分主张、代理指标、独立证据与因果结论;保留可证伪边界 | 主张状态、指标定义、证据范围 | 指标实际测量对象与主张边界一致 | 出现「有效」「快速」「质量提升」等效果性表述时 |
| **配置管理 / 质量管理** | 基线、唯一权威、不符合项、纠正与预防措施(CAPA)、受控变更 | 版本记录、冲突记录、恢复动作、复盘项 | 变更前后引用、状态与恢复路径可重建 | canonical 文件或不可逆治理边界变化时 |
| **认知科学 / HCI** | 对抗自动化偏差、默认效应与决策疲劳,校准人对 AI 的信任 | 人审分层、默认取消率、疲劳或返工信号 | 人的确认记录与后续返工/误判信号可对照 | 预勾选、delegate、AI 自评等人机界面机制变化时 |
| **知识管理 / 组织学习** | 把隐性判断显性化,让复盘进入下一轮规范,区分单环与双环学习 | ADR、CONTEXT、Lessons Learned、重访条件 | 同类问题能从复盘记录追踪到规范修订或明确不修 | 复盘发现规则失效或同类问题重复出现时 |
| **信息安全 / 威胁建模** | 信任边界、最小权限、滥用场景、数据外泄与提示注入防线 | 威胁模型、禁区清单、脱敏与权限检查 | 每个高风险能力有禁区、确认点和可审计记录 | AI 接触外部系统、秘密、付费、发布或删除能力时 |
| **形式化方法 / Assurance Case** | 用不变量、反例、属性测试或证据论证图提高独立验证强度 | 反例集、覆盖矩阵、论证图 | 反例覆盖或论证链能独立于 AI 自评复核 | AI 生码比例、风险等级或事故信号超过 OD-19 触发条件时 |
| **控制论 / 决策理论** | 可观测性、反馈回路、可逆性、信息价值与升级阈值 | 监测指标、升级门、影子对照记录 | 多轮记录能显示指标变化与升级决定的依据 | 多次 dogfood 已产生可比较数据,且升级成本可接受时 |

**前三行最小进入/退出模板(v7)**:进入=触发条件真实命中,并确定唯一权威、最小产物与最小证据;退出=最小证据已记录、失效信号与回退/重访条件已写明,首轮复盘未发现未承认的边界冲突。任一条件不满足,保持「路线图 / 未验证」状态或暂停不可逆动作,不升级为强制流程。该模板是当前治理目标,尚未被 dogfood 充分验证。

> **引入顺序**:个人项目先执行系统/需求工程、认识论/测量科学、配置管理/质量管理三行的最小切片;信息安全、认知科学/HCI、知识管理/组织学习按实践场景进入;形式化方法与控制论/决策理论保留为风险或数据触发的增强层。该顺序是默认路线,不是强制全量采用。

## AI 黑盒(v7 第四学科视角立论锚点 · grill-with-docs 深钻结晶,2026-08-10)

> 安全科学作第四学科视角的立论锚点;v7 继承并扩展了该挂接([philosophy_v7 §四](../docs/methodology/philosophy_v7.md#四安全科学视角去-ai-黑盒))。深钻来源:grill-with-docs「去 AI 黑盒」单点深钻(2026-08-10,6 点结晶)。

- **AI 黑盒** = AI 不透明的三个相互独立、可叠加的维度(①②③ = 哲学 §4.1 的 L1/L2/L3,2026-08-14 grill-Q philosophy-v7 W01 Q5):① **决策过程不透明**(推理链不可见);② **决策依据不可追溯**(为什么选 X 不选 Y 无留痕);③ **产出正确性不可独立验证**(功能正确性有客观裁决源但常由 AI 自写——嵌套黑盒;判断类产出只能人审,详见 [philosophy_v7 §4.1](../docs/methodology/philosophy_v7.md#41-什么是-ai-黑盒))。任一维度的留痕或验证都不能替代另外两个维度的证据。
- **与第一支柱正交**:第一支柱治「AI 决策**错**」(信息维度,对策=给信息);去黑盒治「AI 决策**过程不可见**」(审计维度,对策=留痕/可追溯)。两者独立——信息给够仍可能黑盒,过程留痕仍可能决策错。够格作第四学科视角独立锚点。
- **黑盒风险(三坏后果)**:潜伏沉积(可靠性,Reason 潜伏条件)+ 失控放大(安全,STAMP 系统层失控)+ 信任劫持(人因,黑盒→放弃审查→盲信)。
- **对策方向**:统合项目审计装置为「对抗黑盒」立论——黑盒被制衡而非完全打开(L1 推理链无对策,留痕 = AI 自陈理由);装置状态按「规范已定义 / 执行体可调用 / 本仓库已实测 / 下游项目需接入」四类核实,不再用无状态的「已定义/可用」概括;形式化 V&V 缺口(结果可独立验证)留 [OD-19](OPEN-DECISIONS.md)。
- **度(弹性边界)**:WAI 定底线(关键 / 单向门 / 安全类强制留痕),WAD 只在执行细节上留空间;已发生的自主决策仍须即时留痕,批量或事后记录仅限非自主决策或预先声明的抽样——避免去黑盒退化为文档形式主义(元原则失败模式)。

> **「过程模型」术语冲突**:本表「信息流转 = 过程模型」(上下文→模型→结果→新信息)保留;STAMP 的 process model 用全称「**安全控制过程模型**」(Leveson 三构造之一:控制器对被控系统的内部表征,模型不准→控制失效)区分,两者不同义。

## 5 环节闭环

开发工作流主路径(详见 [methodology_v5 §三](../docs/methodology/methodology_v5.md)):design-Q → grill-Q → dogfood → long-running → retro;delegate 横切。grill-Q / dogfood / retro / delegate 是正交方法论,可任意环节插入,不锁死在线性阶段。

## Grill 家族

决策引擎,分两族(详见 [methodology_v5 §4.3](../docs/methodology/methodology_v5.md)):

- **批量问卷族**:design-Q / grill-Q / retro-Q / action-Q(多波次问卷,离线作答;action-Q = confirm-list 确认式分叉,复用引擎族属不变——2026-08-13 grill-Q philosophy-v5 W02 Q3 补录,对齐哲学 §7.1 成员集;v7 起该节为 §3.1)。
- **单点深钻族**:grill-with-docs(一问一答,逐轮等待;绑库模式默认 + 通用模式承载通用场景——原 grill 已于 2026-08-19 退役,生态位由通用模式承接,见 [OD-12](OPEN-DECISIONS.md))。
- **80/20 判断成本原则**(两族分层判据;grill-Q 原初设计原则,2026-07-31 作者补述):批量问卷族处理可预知、可离线的基础问题;单点深钻族处理依赖链深、决策未成形、需即时反馈或必须绑定现实证据的关键问题。80/20 是路由启发式,不是时间配额或统计结论;四项分流判据与交接见 [methodology_v5 §3.3.1](../docs/methodology/methodology_v5.md#331-skill-生态位路由与跨-skill-最小契约v7-w02) / [§5.2](../docs/methodology/methodology_v5.md#42-演进说明从一问一答到批量问卷)。
- **认知状态三态**(2026-08-19,grill-with-docs「grill 家族边界与跑偏治理」深钻结晶)= 两族路由的**认知层判据**,按「答案材料此刻在哪里」分流,与方法论 §4.1 (a)(b) 盲区分类接线:① **知道·可离线答**(答案材料在人脑,只是没写——(a) 类)→ 批量问卷族;② **知道方向·决策未成形**(答案需依赖链逐轮推演生成、需即时反馈)→ 单点深钻族;③ **不知道自己不知道**(隐含假设——(b) 类)→ 对抗维度逼出(grill-Q D1/D5/D7,或深钻的具体场景测边界)。**跑偏的判据层定义** = AI 误判认知状态出题(把②③当①批量问,或对工件框架理解错致整卷问错对象);体系内闸门 = grill-Q 入口校准闸门 + 题级 ❌ 跑偏标注(见 grill-Q SKILL/FORMAT 规则 15)。**三条边界**(复压 grill-boundary-canonical-w01):本判据是**路由判据非真值判据**——错误认知(材料在但错误,「以为知道其实知道错」)归验证层(D7 与现实矛盾 / 先验证再出题)兜底,不进本判据(Q2);认知状态由 **AI 提议、人确认**,AI 不独立判定(Q3);人本身不具备任务知识的学习/探索场景不适用——答案材料两边都没有,走方法论 §零 任务级流程(Q3 自定义)。**接线状态**:✅ 已接线(2026-08-19,复压全采纳执行)——哲学 §3.1 已加「认知状态」行,方法论 §4.1 接线句 / §4.3 优先级句 / §3.3.1 指针注 / §八 第 25 条已落。

## skill 家族

方法论的可执行载体,11 个核心 skill:design-questionnaire / grill-questionnaire / grill-with-docs / retro-questionnaire / long-running-agent / delegate + **action-questionnaire**(确认式问卷:非正式行动写操作前的细节确认清单,轻量前奏,2026-08-01 入库)+ **doctor-harness**(harness 演进治理:分层/迁移/校验/留痕,横切如 delegate,2026-08-08 入库)+ **proj-overview**(人读项目掌控视图生成器:只读派生,回应元系统膨胀的视图派生路线,[ADR-0026](adr/0026-proj-overview-derived-view-route.md),2026-09-25 入库)+ **project-state**(项目状态机:实体状态 + 演进树 + 单向投影 + 四断言,统一状态模型路线,[ADR-0028](adr/0028-project-state-skill-family-tenth.md),2026-10-28 入库)+ **host-bootstrap**(环境落地引导:种子矩阵驱动的落装/体检/使用引导三合一,横切工具型向外——本家族向新宿主环境的分发通道,[ADR-0030](adr/0030-host-bootstrap-skill-family-eleventh.md),2026-11-02 入库)。**grill 已于 2026-08-19 退役**(归 `waste/skills/grill/`;其通用×单点生态位由 grill-with-docs 通用模式承载,见 [OD-12](OPEN-DECISIONS.md))。本仓库为其唯一 source of truth([ADR-0001](adr/0001-source-of-truth.md));唯一入口路由、输入 / 输出 / 决策权 / 禁止越界 / 交接条件见 [methodology_v5 §3.3.1](../docs/methodology/methodology_v5.md#331-skill-生态位路由与跨-skill-最小契约v7-w02)。

### 提问维度速查(2026-08-19,retro skill-family W01 补充声明)

> 各 skill 的提问/确认维度原本散落在各 SKILL.md,需逐个反看才能发现;此处聚合到入口,提升家族可发现性。维度细节以各 skill 骨架文件为权威,本表只作导览。
> **同步指针(2026-08-20,readme-revamp W01 Q2)**:修订本表维度列时,README「各 skill 提问/确认维度速查」表必同步(README 为导览副本,权威 = 本表)。

| skill | 提问 / 确认维度 | 骨架出处 |
|---|---|---|
| design-questionnaire | D0 问题重定义检视 + 分层骨架(L0-vision 恒在含二阶复杂度对冲 + L1+/L2 按需)+ 环境现实验证 + 未验证假设台账 + 有据反方红队影子 | [STAGE-SKELETONS.md](../skills/design-questionnaire/STAGE-SKELETONS.md) |
| grill-questionnaire | 首波最强反方证伪置顶 + 固定压测 9 维 D1–D9(未言明假设/单向门/替代方案/失败模式/盲点/可验证性/与现实矛盾/术语一致性/二阶与长期演化影响) | [GRILL-SKELETON.md](../skills/grill-questionnaire/GRILL-SKELETON.md) |
| action-questionnaire | 轻量 D0 症状/手段自检 + 隐式骨架六要素(目标/输入/输出/约束/边界/依赖)+ 环境现实核实 | 各 SKILL.md「提取与核实」节 |
| retro-questionnaire | 方法论四节(进展顺利/出问题与原因假设/架构偏离/学到什么)+ harness 体检节 + Action Items + 有据反方红队影子 | [RETRO-SKELETONS.md](../skills/retro-questionnaire/RETRO-SKELETONS.md) |
| grill-with-docs | 首问 D0 问题重定义与第一性原理检视 + 无固定骨架追问(绑库模式叠加词汇表挑战 / 代码交叉核验,通用模式零留痕) | [SKILL.md](../skills/grill-with-docs/SKILL.md) |
| long-running / delegate / doctor-harness | 非提问类(约束系统 / 下放治理 / harness 治理) | 各 SKILL.md |
| proj-overview | 非提问类(只读派生人读视图生成;无问卷无对抗维度) | [SKILL.md](../skills/proj-overview/SKILL.md) |
| project-state | 非提问类(状态机:CRUD + 投影 + 断言;无问卷无对抗维度) | [SKILL.md](../skills/project-state/SKILL.md) |
| host-bootstrap | 非提问类(环境落地引导;模式判别三源 + 粒度三档问人 + 未知宿主问人;无问卷无对抗维度;[ADR-0033](adr/0033-cross-host-meta-methodology-architecture.md) 动静二分下管静态原语映射 + `realpath` 归组 `hb` 围栏) | [SKILL.md](../skills/host-bootstrap/SKILL.md) |

## 方法论文档三块(ADR-0007)

methodology_v3 单文件拆分为三块独立文件,各块可独立修订(拆分设计定稿 2026-08-03/04,详见 [ADR-0007](adr/0007-methodology-three-way-split.md) 与 [HLD](design/hld-methodology-separation.md)):

- **方法论文件** = 「怎么做」的完整阐述(流程 / 方法 / 规范;§零/§二/§三/§四/§五/§七主体/§九/§十/§十一/§十二等);**canonical 成员**,保留「独立成文/自包含」主张。
- **哲学文件** = 「为什么」的阐述(失败模式与信息断层 / 人机分工 / 元原则;v7 §一至§五);**canonical 成员**(属「方法论主张」)。
- **实操文件** = 「怎么用」的操作指南(skill 使用时机 / 工具规范 / 上下文管理操作链;快速上手/§八/附录 A·B/§7.4-7.6);**非 canonical**,修订走轻量流程(小步 commit,免 OD-4 母本同步、免四处锁定检查)。

「方法论」一词拆分后双重含义:总称(方法论体系)vs 三块之一(方法论文件)——文档表述用「方法论文件」指具体文件,「方法论」默认指总称。

- **canonical 审查**(2026-08-13 grill-Q philosophy-v5 W02 Q8 补定义——此前该词仅见于哲学顶部与 OD-18,无定义)= canonical 成员(方法论文件 + 哲学文件)修订前的必经动作:grill-Q 压测(或人逐行审)+ 用户批准;母本同步见 [OD-4](OPEN-DECISIONS.md)。当前 canonical 哲学文件为 v7;双文件交叉治理见 [ADR-0018](adr/0018-canonical-dual-challenge-governance.md)。
- **canonical 升版判据**(2026-08-18,grill-Q first-principles W02 T5):**结构性变化才升版**——编号重组 / 章节增删 / 立论变更 / 规范优先级变化;内容同步、注记补充、措辞修正一律走**版本内修订**(文件头修订记录行留痕,不升版)。追溯标注:v5 / v7 之后的内容修订(含 2026-08-18 first-principles W01 十项、W02 五项)均为版本内修订,不追溯改号;下次升版时按 ADR-0017 做兼容映射与全库引用审查。

## Harness 术语边界

> 首次定义:2026-08-13,来源为 grill-Q philosophy-v5 W04。

- **方法论 harness** = 由方法论文档、skill 执行体和决策/过程留痕组成的流程执行体;本项目的 `harness/` 目录承载其设计、ADR 和问卷产物。
- **运行时 harness** = 协调 Agent、Context、Model、Capability、Result、持久化和恢复的可运行系统。
- **本项目范围** = 本项目提供方法论 harness,不提供运行时 harness;同名不代表两者是同一实现或同一证据。

## 证据状态与范围(2026-08-13 grill-Q philosophy-v5 W04)

> **N=1 单主体限定(2026-08-18,grill-Q first-principles W01 Q9)**:本仓库全部证据产自**单一作者 + AI**;哲学「独立人审」条款当前不可满足(体系内无第二人,双文件交叉挑战防漂移、不防共同盲区),以外部 issue / PR / 采用反馈为代理证据源。下列状态词标记的证据均自动继承此限定。

> **AI 同源出题限定(2026-08-19,grill-with-docs grill-skills 深钻 A)**:Grill 家族的出题者(AI)与被压测工件(常为 AI 起草)同源——**人的裁决独立性只在题内、不在题外**:出题覆盖面由 AI 决定,共同盲区若不成为题目,人的裁决权碰不到它(哲学 §4.1 L3 嵌套黑盒在压测层的同构复刻)。对策同 N=1 先例:外部 issue / PR / 采用反馈为代理证据源。重访触发 = 外部反馈出现「grill 未覆盖盲区导致的事后返工」实例。

> **已知缺口注(2026-08-18,grill-Q first-principles W02 T4)**:验收侧(人审 AI 产出)的**负荷管理无专项机制**——现有对策 = 80/20 分层 + L3 风险分层(均未量化验证);审查疲劳 → 签字走形式 = 信任劫持已知入口。重访触发 = 出现「人审通过但生产事故」实例(与 [OD-19](OPEN-DECISIONS.md) 触发②共用)。

> **生存者偏差限定(2026-09-09,grill-with-docs 挑战一深钻)**:搁置/放弃型推进受挫是已知测量盲区——渐进失血式搁置的观测窗口常在数据应被采集前关闭。对策 = 补测式死亡快照(受挫死/自然死从仓库客观状态事后可判,见「推进受挫谱系」节),但快照 compliance 预期低(人因:项目死亡时无人想做 retro),预期归宿 = 盲区永久存在,只标注不假装可测。重访触发 = 首次死亡快照补测真实发生,或 ≥2 个项目死亡仍零补测时正式降格为「承认盲区零装置」。

- **规范要求** = 方法论规定应当遵守的边界,不等于已经执行或验证。
- **启发式** = 用于指导判断的经验规则或类比,不等于统计结论或学科实证。
- **试点** = 已开始有限范围探索,结果仍需按预设条件复核,不等于稳定机制。
- **暂定** = 设计或接口已写出但显式标注待定,下游不得依赖其长期兼容;与「试点」的区别:试点是流程机制在跑,暂定是产物内容本身未定(2026-08-14 grill-Q methodology-improvement W01 Q10 引入,参照 同级对标仓库 暂定设计标记)。
- **已验证** = 有明确的脚本、实测、dogfood 或人审证据支持的具体断言;必须能指向证据入口。
- **未验证** = 已提出但当前没有足够证据支持的断言或装置能力。
- **已知缺口** = 已明确承认尚无系统化对策或独立证据的部分。
- **审计装置状态四分法(v7 W01)** = 「规范已定义 / 执行体可调用 / 本仓库已实测 / 下游项目需接入」;四类分别回答应不应该有、能不能调用、当前仓库是否跑通过、采用项目还需补什么,不能互相冒充。

这些状态词只用于核心主张和审计装置清单。**本仓库的证据范围**是文档/skill 的执行一致性与过程治理,不是下游项目开发效率或质量因果关系的证明;下游效果须由采用项目自行进行 dogfood / retro 验证。状态治理与验证卡见 [ADR-0016](adr/0016-method-claim-assurance-contract.md)。

**统一主张状态模板(v7)**:核心主张和审计装置按「**主张 → 适用范围 → 当前状态 → 最小证据 → 失效信号 → 重访条件**」组织。该顺序是审计路径,不是要求每条正文都增加表格;哲学保留原则,验证卡、实测记录和具体状态落在实操或 `harness/` 区。

**风险触发证据前置(v7 W02)**:涉及工具行为、代码行为、外部依赖或不可逆动作的主张,必须附原始来源或可复现命令与输出;无法核实时标为“未验证”。低风险可逆动作可带状态继续,高风险或单向门动作暂停并请求人确认。测试通过、skill 已运行或文档已存在,均不能单独推出下游效果或整体正确性。

## Claude Code(在本仓库的定位)

定语,指方法论的首个实践载体;非仓库品牌、非「专属」。方法论理念(双支柱 / 5 环节 / Grill)工具无关、可迁移;执行体演进路线已确立为**跨宿主抽象意图 + 薄适配层**([ADR-0033](adr/0033-cross-host-meta-methodology-architecture.md)),存量 skill 逐步剥离对单一宿主工具名的硬编码依赖([OD-2](OPEN-DECISIONS.md))。

## 跨工具元方法术语(2026-12-06,grill-with-docs 深钻结晶,ADR-0033)

- **抽象意图与宿主薄适配层**:skill 规则正文只表达宿主无关的能力意图与无该能力时的降级路径,不硬写具体工具名;各宿主的工具原语映射以数据承载于种子矩阵,落装时注入对应宿主的全局入口 `hb` 围栏,保持所有宿主侧 `SKILL.md` 逐字节一致与零编译。
- **静态原语映射 ↔ 动态实效探测(成对消歧)**:宿主信息的动静二分(局部修订 [ADR-0030](adr/0030-host-bootstrap-skill-family-eleventh.md))——工具固有的**静态原语映射**(交互提问工具 / 子代理与并行原语 / 入口文档名 / skills 路径)归 `host-bootstrap` 的种子矩阵;依赖本机当前版本实测的**动态实效探测**(如本机 hooks runner 是否真生效)仍归 `project-state` 的宿主档案。
- **项目治理档位**:下游项目在入口文档(如 `AGENTS.md` 的项目级 `hb` 围栏)用一行声明的治理轻重级别——**轻量 / 标准 / 严格**三档(未声明时按文件存在性兜底),供全家族 skill 自动伸缩裁剪,避免全局安装全量 skill 时对小项目强塞重治理。
- **双层确定性门禁**:面向多工具的确定性护栏分工——**底线层**依托全工具共享的 `git hooks` + 独立 CLI(提交/推送前强跑脱敏、断言与测试);**可选增强层**由各宿主原生 Agent Hooks 承担(会话中途拦截违规写入或收口提醒)。
- **棕地源码反提**:面向存量老项目的接入前置动作——先扫描源码抽取现状架构、构建/测试命令、已有惯例与最小术语表,经人确认后再进入正常迭代。
- **影子增量采纳(3 级解析优先级)**:影子评审按「主问卷立即交付 + 后台并发生成/代答 → 落盘前必达分歧表」运行;其中操作参数定义如下——**硬时限** = 分歧表在落盘前确认点前必须到达的截止线;**落盘前确认点** = 处理报告输出后、正式落盘前由人确认采纳清单的节点;**落盘前复核项** = 若分歧晚到,于确认点补列仅供人复核而不强制重答的条目(注:「影子进行中」属交付状态标注语,不单列术语)。问卷尾部附「增量采纳区」(`- [ ] 改采影子 #<N>` / `- [ ] 转下波 #<N>`,默认 `[ ]` 不预勾)与「整体遗漏盲点」。解析严格遵循 3 级优先级:**自定义文字 > 主区勾选默认 + 尾部无冲突采影子覆写 > 显式冲突问人**(单向门 🔴 必高亮复核一次;晚到分歧用宿主结构化提问或编号纯文本一次确认)。

## 脱敏

本仓库内容已去除作者项目名 / 路径 / 个人标识(发布门槛见 [OD-1](OPEN-DECISIONS.md),检查脚本 [scripts/desensitize.py](../scripts/desensitize.py))。归档问卷中的「项目A / 项目B …」为脱敏占位。

## 英文术语对照(English Glossary)(2026-08-23,i18n-support L1 契约)

> 英文镜像(`en/`)翻译的唯一术语事实源([ADR-0025](adr/0025-english-mirror-drift-governance-integration.md));新译名 = agent 起草 + 人确认后入本表,翻译以本表为准,**禁各文件自译**。首批高频术语随首期翻译逐文件提取补齐;中文定义以「定义锚点」指向的既有中文定义为权威,本表只加译名列,不改中文定义。与哲学文档「关键术语中英并置」(WAI/WAD)裁决先例一致。

| 术语 | EN | 定义锚点 |
|---|---|---|
| 镜像(发布镜像) | release mirror | [OD-10](OPEN-DECISIONS.md)——skill 发布分发副本语义;与下行「英文镜像」不同义,**禁混用**(2026-08-23 消歧裁决) |
| 英文镜像 | translation mirror | [ADR-0025](adr/0025-english-mirror-drift-governance-integration.md)——本仓库 `en/` 翻译镜像树(i18n-support feature);中文源为唯一 canonical,英文单向派生 |
| 翻译义务清单 | TRANSLATABLE | [i18n-check.py](../scripts/i18n-check.py)——en 镜像漂移检查的承诺集(「进清单即负翻译义务」,随阶段扩容);旧称「翻译白名单」。与 delegate「下放白名单」、sync-check「EXCEPTIONS 例外白名单」**不同义**,文档表述弃用裸「白名单」(2026-08-23 grill-Q Q8 消歧) |
| 双支柱 | two pillars | 本文件「双支柱」节 |
| 以信息为核心 | Information as the Core | 本文件「双支柱」节(第一支柱) |
| 驾驭工程 = AI × 软件工程 | Engineering Mastery = AI × Software Engineering | 本文件「双支柱」节(第二支柱) |
| 信息流转 | information flow | 本文件「第一支柱术语分层」节 |
| 有效上下文 | effective context | 本文件「第一支柱术语分层」节 |
| 信息真空 | information vacuum | 本文件「第一支柱术语分层」节 |
| 幻觉式自作主张决策 | hallucinated self-directed decisions | 本文件「第一支柱术语分层」节(背景缺失条目) |
| 5 环节闭环 | five-stage loop | 本文件「5 环节闭环」节 |
| skill 家族 | skill family | 本文件「skill 家族」节 |
| 横切 | cross-cutting | 本文件「5 环节闭环」节 |
| 对抗压测 | adversarial stress test | 本文件「Grill 家族」节(grill-Q D1–D9) |
| 逃生舱 | escape hatch | 各 SKILL.md 作答规则(🤔 降风险协议) |
| 单点深钻 | single-point deep dive | 本文件「Grill 家族」节(单点深钻族) |
| 单向门 | one-way door | 各问卷「单向门要点永不预勾」规则 |
| 三区模型 | three-zone model | README「仓库结构(三区模型)」节 |
| 最小采用切片 | minimal adoption slice | README「最小采用切片」节 |
| 生产车间 | production workshop | README「最小采用切片」节 / CLAUDE.md「仓库定位」 |
| 复盘 | retrospective | 本文件「5 环节闭环」节(retro-Q) |
| 凸出想法 | salient idea | 本文件「外源透镜概念分立」节(待人确认译名) |
| 冷读者测试 | cold-reader test | 本文件「外源透镜概念分立」节(待人确认译名) |
| 介质自觉 | media awareness | 本文件「外源透镜概念分立」节(待人确认译名) |
| 传播把手 | slogan / symbol | 本文件「外源透镜概念分立」节(待人确认译名) |
| 脱敏 | desensitization | 本文件「脱敏」节 |
| 信息断层 | information gap | 本文件「第一支柱术语分层」节 |
| 机制层 / 度量层 / 症状层 | mechanism layer / metric layer / symptom layer | 本文件「第一支柱术语分层」节 |
| 判断性决策 | judgment-type decision | 本文件「人机分工术语」节 |
| 纯执行类决策 | pure-execution decision | 本文件「人机分工术语」节 |
| 决策分层 | decision tiering | 方法论 §4.5 |
| 认知状态三态 | three cognitive states | 本文件「Grill 家族」节 |
| 批量问卷族 | batch questionnaire family | 本文件「Grill 家族」节 |
| 单点深钻族 | single-point deep-dive family | 本文件「Grill 家族」节 |
| 层闸门 | layer gate | design-Q 层闸门协议 |
| 环节 | stage(主路径) | 方法论 §三 |
| 正交(可插入) | orthogonal (insertable) | 方法论 §3.3 |
| 降风险协议 | de-risking protocol | 方法论 §4.4 |
| 双向门 | two-way door | 方法论 §4.4 门型表 |
| 爆炸半径 | blast radius | grill-Q D4 |
| 失败模式 | failure mode | 方法论 §八 / 哲学 §五 |
| 治理性偏差 | governance-level deviation | [ADR-0021](adr/0021-design-implementation-deviation-governance.md) |
| 契约优先 | contract-first | 方法论 §5.3 时序纪律 |
| 时序纪律 | sequencing discipline | 方法论 §5.3 |
| 证据前置 | evidence-first | 方法论 §3.3.2 |
| 未验证假设台账 | unverified-assumption ledger | design-Q STAGE-SKELETONS §1 |
| 验证卡 | verification card | [ADR-0016](adr/0016-method-claim-assurance-contract.md) |
| 不可裁剪治理核心 | non-negotiable governance core | [ADR-0019](adr/0019-methodology-nonnegotiable-guardrails.md) |
| 元原则 | meta-principles | 哲学 §五 |
| 嵌套黑盒 | nested black box | 本文件「AI 黑盒」节(L3) |
| 信任劫持 | trust hijacking | 本文件「AI 黑盒」节 |
| 潜伏沉积 | latent accumulation | 哲学 §4.3 |
| 失控放大 | loss-of-control amplification | 哲学 §4.3 |
| 潜伏条件 | latent conditions | 哲学 §4.3(Reason) |
| 影子模式 | shadow mode | 哲学 §3.2([OD-13](OPEN-DECISIONS.md)) |
| 情境意识 | situation awareness | 哲学 §一(Endsley) |
| 认知负荷 | cognitive load | 哲学 §一(与有效上下文不可换算) |
| 铁律(不可违反) | iron rules (inviolable) | 各 SKILL.md「铁律」节 |
| 工件 | artifact | grill-Q SKILL「术语」节 |
| 主流程 | main flow | 各 SKILL.md「主流程」节 |
| 处理报告 | processing report | 各 SKILL.md 第 4 步 |
| 小波阈值 | small-wave threshold | design-Q / grill-Q / action-Q / retro-Q SKILL.md |
| 落盘 | land (write to disk) | 全 SKILL.md 高频(与「即时沉淀」配套) |
| 压测 | stress test | grill-Q SKILL.md(D1–D9) |
| 关键声明清单 | key-claim list | grill-Q SKILL.md 第 1 步 |
| 绿地子模式 | greenfield submode | grill-Q SKILL.md 第 0 步 |
| 代码库绑定模式 | codebase-bound mode | grill-Q / grill-with-docs SKILL.md |
| 纯逻辑模式 | pure-logic mode | grill-Q SKILL.md 第 0 步 |
| 判断权 | judgment rights | delegate SKILL.md 铁律 1 |
| 全权模式 | full-authority mode (`mode: full`) | delegate SKILL.md「全权模式」节 / OD-13 |
| 排除集 | exclusion set | delegate SKILL.md「全权模式」节 |
| 建议升级(权) | escalation-proposal right | delegate SKILL.md 铁律 2 |
| 只增不改 | append-only, never edited | delegate SKILL.md 铁律 4 |
| 治理历史 | governance history | 各 SKILL.md 头部索引行 / ADR-0024 |
| 有意分叉 | intentional fork | 各 SKILL.md 头部索引行 / FORK-NOTES.md |
| 引擎副本 | engine copy | 各 SKILL.md supporting-info(OD-8) |
| 旧三件 | legacy trio (VISION/HLD/LLD) | design-Q / long-running SKILL.md |
| 层文件(LN 制) | layer files (LN naming) | design-Q / long-running SKILL.md |
| 五源读取 | five-source reading | retro-Q SKILL.md 第 1 步 |
| 架构偏离 | architectural deviation | retro-Q SKILL.md(四节之一) |
| 一次一个功能 | one feature at a time | long-running SKILL.md §6 |
| 单次收尾面板 | single closing panel | design-Q SKILL.md 第 5 步 |
| 收尾停点 | closing stop point | design-Q / long-running SKILL.md |
| 入口校准闸门 | entry-calibration gate | design-Q / grill-Q SKILL.md |
| 环境现实验证 | environment reality verification | design-Q / action-Q SKILL.md |
| 推进受挫 | progression stall | 本文件「推进受挫谱系」节(2026-09-09 起草,译名待人确认) |
| 返工事件 | rework event | 本文件「推进受挫谱系」节(三字段事件制) |
| 三字段事件制 | three-field event scheme | 本文件「推进受挫谱系」节 |
| 重构型 / 缝补型 | structural rework / patch rework | 本文件「推进受挫谱系」节 |
| 受挫死 / 自然死 | frustrated death / natural death | 本文件「推进受挫谱系」节 |
| 补测式死亡快照 | post-hoc death snapshot | 本文件「推进受挫谱系」节 |
| 人读派生视图 | human-readable derived view | [ADR-0026](adr/0026-proj-overview-derived-view-route.md)——proj-overview 产物语义(只读派生、以源文件为准);2026-09-25 人确认 |
| 认读第一入口 | first-reading entry(译名待人确认) | [ADR-0026](adr/0026-proj-overview-derived-view-route.md)——PROJECT-OVERVIEW.md 定位语义:人重载上下文的第一入口;与 CLAUDE.md(偏 AI 会话)、README(偏对外采用)三入口各有侧重、允许重叠(2026-09-26 grill-proj-overview-v2 W01 Q7-B 入表) |
| 两类漂移 | two types of drift | 本文件「两类漂移」节(2026-09-25 grill-with-docs 深钻结晶) |
| 文件-文件漂移 | file-to-file drift | 本文件「两类漂移」节——同一事实多处双写不同步 |
| 文件-现实漂移 | file-to-reality drift | 本文件「两类漂移」节——文档落后于代码/项目实际状态,单源化不消除 |
| 纠缠态 | entangled drift | 本文件「两类漂移」节——两类并发,无从判断哪个可信;译名 2026-09-25 用户裁决 |
| 项目状态机 | project state machine(译名待人确认) | [project-state-machine L0](design/project-state-machine/L0-vision-project-state-machine.md)——统一状态模型层:文件级实体状态 + 演进状态树 + CRUD 集成;现有状态文件(TODO / CHANGELOG / STATUS-LOG / PROJECT-OVERVIEW / feature_list)为其载体 / 投影,不新增记录文件;机械状态从 git 派生,状态机只记语义状态(2026-10-22 design-Q L0 立项,W00#1;schema 细节 L1 落定后回填)。**消歧(2026-10-22 grill-project-state-machine W01 Q10)**:与 [ADR-0016](adr/0016-method-claim-assurance-contract.md)「方法级最小状态协议」(方法**主张**的状态:疑似失效 → 暂停采用 → …)不同词族——本词指文件 / 演进状态;漂移修复路径借用其状态语义 |
| 棕地 | brownfield(SE 标准词) | [project-state-machine L0](design/project-state-machine/L0-vision-project-state-machine.md)「项目形态兜底」条——与绿地(greenfield)对举:一切存量项目,下分「已治理 / 未治理」两个采用度子级(2026-10-22 W01-Q4 裁决「两态 + 采用度子级」,不发明第三态词)。2026-11-02 host-bootstrap 复用为体检模式入口(判据三源任一命中即棕地:宿主 skills 目录命中 / 入口文档 hb 围栏 / host 档案),译名销「待人确认」(经 en 首译实际使用,grill W01-Q5) |
| 绿地模式 | greenfield mode | [host-bootstrap L0](design/host-bootstrap/L0-vision-host-bootstrap.md)——目标环境无本家族任何痕迹(判据三源皆无)时的全链落装模式(七步);与棕地对举(2026-11-02 F067 入表) |
| 宿主 | host | [host-bootstrap L0](design/host-bootstrap/L0-vision-host-bootstrap.md) / [ADR-0030](adr/0030-host-bootstrap-skill-family-eleventh.md) / [ADR-0033](adr/0033-cross-host-meta-methodology-architecture.md)——运行本方法论 skill 家族的 AI 编码工具环境(入口文档 / skills 路径 / 工具原语因宿主而异);2026-12-06 ADR-0033 动静二分:静态工具原语映射归种子矩阵,本机动态实效探测仍归状态机 host 档案(2026-11-02 F067 入表,2026-12-06 修订) |
| 落装 | host bootstrap | [host-bootstrap L0](design/host-bootstrap/L0-vision-host-bootstrap.md)——把 skill 家族装入目标宿主环境的动作总称(skills 分发 + 入口文档 hb 围栏注入 + 使用引导,三合一);与裸「拷贝安装」的区别:含入口文档注入与体检语义(ADR-0030)(2026-11-02 F067 入表) |
| 种子矩阵 | seed matrix(HOST-MATRIX.json) | [host-bootstrap L1 §2.1](design/host-bootstrap/L1-contract-host-bootstrap.md) / [ADR-0033](adr/0033-cross-host-meta-methodology-architecture.md)——HOST-MATRIX.json:宿主静态差异的数据载体(入口文档 / skills 路径 / 静态工具原语映射 / 验证状态),数据非逻辑;未知宿主经探测 + 问人当场入矩阵(unverified 起步)(ADR-0030 决策 3;2026-12-06 ADR-0033 扩展纳入静态原语映射) |
| 采用度 | adoption level(借 SE adoption 语义,译名待人确认) | [project-state-machine L0](design/project-state-machine/L0-vision-project-state-machine.md)「项目形态兜底」条——项目对本方法论的接入深浅(已治理 / 未治理),与绿地 / 棕地形态维度正交;同一项目从未治理变已治理 = 采用度跃迁,不换形态词(2026-10-22 W01-Q4) |
| 三档遗忘 | three-tier forgetting(处置维度) | [ADR-0031](adr/0031-iron3-information-loss-layering.md)——信息载体的**处置**分级:软遗忘(标记过期 / 降权 / 折叠,可逆)/ 硬遗忘(移出活文档区,waste/ + 台账留痕,人显式裁决)/ 彻底遗忘(连 git 历史也清,仅脱敏 / 安全场景)。与「判定三级」(诊断维度)首句互指:先判定是什么问题,再选处置档(2026-11-02 destructive-update 入表) |
| 判定三级 | three-level triage(诊断维度) | destructive-update [L1 契约五](design/destructive-update/L1-contract-destructive-update.md)——重复功能的**诊断**分级:a 双写单源化(措辞一致非功能重叠)/ b 功能重叠(同类对象 + 修改须同步 + 可独立承担全部场景,三条件全中方判破坏式)/ c 生态位路由消歧。与「三档遗忘」(处置维度)首句互指:判定给结论,三档给手段(2026-11-02 入表;grill W01-Q9 裁决成对消歧) |
| 不可破坏清单 | non-destructible list | [ADR-0031](adr/0031-iron3-information-loss-layering.md) 决策 3——永不硬遗忘的负空间边界:当前 canonical 正文 / ADR 决策与理由 / 用户作答原文(问卷)/ 脱敏映射表(2026-11-02 destructive-update 入表) |
| 影子增量采纳(3 级解析优先级) | shadow incremental adoption (three-level resolution priority) | 本文件「跨工具元方法术语」节 + design-Q/retro-Q `PROCESSING-RULES.md`——主问卷交付后并行跑影子(含操作参数「硬时限 / 落盘前确认点 / 落盘前复核项」;「影子进行中」仅交付标注语不单列),尾部增量采纳与盲点默认不预勾,按「自定义 > 主区+无冲突采影子 > 显式冲突问人」解析(2026-12-08 F090 入表;2026-12-11 engine Q10-D 扩注) |
| 交互工件 | interactive artifact | 本文件「可读性基线·两档适用面」节 + `global-agents-language` L0——用户在场要读懂并据此决策/勾选的 AI 产出(如问卷、确认清单、层文件、待确认处理报告),不受项目记录档豁免穿透(2026-12-11 global W01 Q9-B 入表) |
| 读者与用途制 | audience-and-purpose tiering | 本文件「可读性基线·两档适用面」节——按交付那一刻「读者是谁、用来做什么」划分可读性强制边界的分档原则,取代旧「按文件类型分档」(2026-12-11 global W01 Q9-B 入表) |
| 强制档 / 不强制档 | mandatory tier / non-mandatory tier | 本文件「可读性基线·两档适用面」节——人要读懂并据此决策或行动的产出属强制档;纯记录、给机器读或操作规范类(如状态文件、日志、台账、引擎两件、已归档问卷)属不强制档(2026-12-11 global W01 Q9-B + engine Q1-D 入表) |
| 双模信息架构(冷热与模态三分野) | dual-modality information architecture (hot/cold and three-modality split) | 本文件「双模信息架构」节 + [ADR-0034](adr/0034-dual-modality-info-architecture-and-overview-v3.md)——按人脑工作记忆与模型有效上下文分离人读热入口、AI/审计冷台账与人机共读契约面(2026-12-11 入表) |
| D0 问题重定义检视 | D0 problem-reframing check | 本文件「认知与压测四护栏」节 + [ADR-0035](adr/0035-four-epistemic-guardrails-and-intent-routing.md)——入口校准先拆解预设手段/症状与底层需求,排查 XY Problem(2026-12-11 入表) |
| D9 二阶与长期演化影响 | D9 second-order and long-term evolution effects | 本文件「认知与压测四护栏」节 + [ADR-0035](adr/0035-four-epistemic-guardrails-and-intent-routing.md)——推演改动落地后的跨模块耦合、行为异化、复杂度净增与长期维护成本(2026-12-11 入表) |
| 复杂度对冲原则 | complexity-offset principle | 本文件「认知与压测四护栏」节 + [ADR-0035](adr/0035-four-epistemic-guardrails-and-intent-routing.md)——新增常态文件/规则/门禁必交代日常摩擦增量与删合对冲的旧机制(2026-12-11 入表) |
| 有据反方红队(事前验尸) | evidence-backed adversarial red team (pre-mortem) | 本文件「认知与压测四护栏」节 + [ADR-0035](adr/0035-four-epistemic-guardrails-and-intent-routing.md)——先假设主流方案错误找反例与更简解,再有据重评(2026-12-11 入表) |
| 四大自然意图导览 | four-intent human navigation | 本文件「认知与压测四护栏」节 + [ADR-0035](adr/0035-four-epistemic-guardrails-and-intent-routing.md)——想清楚 / 挑毛病 / 动手干 / 看全局(2026-12-11 入表) |

> 首批 18 条(上表第 3–20 行)随 P2 README 翻译提取,人审通过(2026-08-23);第二批 31 条随 P3 四件翻译批量提名,人审通过(2026-08-25);第三批 28 条随 P4 八件 SKILL.md 翻译批量提名,人审通过(2026-08-26,免抽查直收),累计 80 条;第四批 4 条随 host-bootstrap 入库(en SKILL.md 首译)批量提名、棕地 1 条销注,待人审(2026-11-02 F067);第五批 3 条随 destructive-update canonical 修订批入表(三档遗忘 / 判定级 / 不可破坏清单,成对消歧),人审通过(2026-11-02 F071);后续文件翻译时随翻随补(七步流程第②步,按文件批量)。

## 附:跨工具改造代号与脚本参数速查

> 本附节与主术语表分区放置(2026-12-08 cross-host-meta-methodology grill-W01 Q8-B 裁决),专供跨工具改造期间快速检索并便于后续整节回收,不替代主术语表。

### 模块代号(M1–M7)

| 代号 | 模块名 | 核心职责 | 归属批次 |
|---|---|---|---|
| **M1** | 宿主适配与入口拓扑 | 扩展 `HOST-MATRIX.json` 静态原语、`ENTRY-TEMPLATES.md` 4 组抽象短句单源、`realpath` 归组全局/项目 `hb` 围栏 | 批次 1 |
| **M2** | Skill 本体与预算纯度 | 11 分发 skill 去工具硬编码与断链、归档 6 历史件、`scripts/skill-budget-check.py` 预算与纯度门禁、5 大 skill 拆参考件、三档裁剪 | 批次 1–2 |
| **M3** | 跨仓通用脚本与计数回迁 | `state-db`/`state-check`/`harness-check` 入 `skills/*/scripts/` 去私货(`DB_VERSION=2`)、仓根留 `stderr` 薄转发、`audit-check` 计数恢复 | 批次 1 |
| **M4** | 双层确定性门禁 | 跨工具 `git hooks` 底线调度与 `.local` 链式共存 + 可选原生 Agent Hooks 模板 | 批次 3 |
| **M5** | 对象层与实现期客观锚 | 棕地源码反提并入既有入口、`long-running-agent` 迁 `./harness/` 加 `verification`、派生视图刷新、多宿主实战闭环 | 批次 4 |
| **M6** | 影子双入口增量交互 | `design-Q`/`retro-Q` 尾部增量采纳区与盲点勾选、3 级优先级解析与 3 家 `FORK-NOTES.md` 边界对齐 | 批次 1–2 |
| **M7** | 本仓自举与在途收口 | `CONTEXT`/`OPEN-DECISIONS` 原子迁 `harness/`、`AGENTS.md`/`CLAUDE.md` 单源合并、在途三小批分流收口 | 批次 1–2 |

### 批次 1–2 阶段代号(P0–P5 ↔ Feature)

| 阶段 | Feature | 核心交付物 |
|---|---|---|
| **P0-1** | `F081` | `skills-sync-check.py` 缓存排除 + 6 历史 `docs/` 归档与 4 宿主清理 + 核销 `questionnaire-readability` TODO |
| **P0-2** | `F082` | `global-agents-language` 写作规范写入共链 `~/.claude/CLAUDE.md` 与独立 `~/.codex/AGENTS.md` |
| **P1-1** | `F083` | 3 通用脚本入 `skills/*/scripts/` + `DB_VERSION=2` 安全重建 + `--repo-root` + 仓根 `stderr` 薄转发 |
| **P1-2** | `F084` | `scripts/audit-check.py` 计数回迁 + 双 `feature_list` 冲突检查 + `HARNESS-RULES` §3/§6 同步 |
| **P2** | `F085` | 单原子迁 `docs/{CONTEXT,OPEN-DECISIONS}.md` 入 `harness/` + `AGENTS.md`/`CLAUDE.md` 单源合并 + `OD-25` 收口 |
| **P3** | `F086` | 4 宿主 `primitives` 实测填表 + 模板升级 + `realpath` 归组全局 `hb` 围栏与 `- 治理档位: 严格` |
| **P4a** | `F087` | `scripts/skill-budget-check.py` 预算纯度门禁 + 8 组 `--selftest` |
| **P4c** | `F088` | `design-Q` 先改影子双入口 3 级优先级 + `diff` 同步 `retro-Q` + 更新 3 家 `FORK-NOTES.md` |
| **P4b** | `F089` | 11 CHANGELOG 先迁后删 + 5 超 10 KiB `SKILL.md` 拆参考件压 ≤9.5 KiB + 4 抽象短句/三档/纯度/4 宿主同步 |
| **P5** | `F090` | `CONTEXT` 附节 + 集中回译 `en/` 与 `--stamp` + 7 门终验 + 5 组 `/tmp` 仓外实测 + 治理收尾 |

### 5 类核心脚本参数与退出码速查

| 脚本路径 | 根探测参数 | 关键子命令 / 选项 | 退出码语义 |
|---|---|---|---|
| `skills/project-state/scripts/state-db.py` | `--repo-root`(显式 > git > 向上 `harness/` > `cwd`) | `init [--rebuild]` / `register` / `update` / `retire` / `batch-scan` / `query --sql` / `export` / `re-import` / `--selftest` | `0` 成功 / `1` init 拒 / `2` 约束或双 `feature_list` 冲突 / `3` 未找到 / `4` 查询拒 / `5` 导出失败 / `6` re-import 拒 |
| `skills/project-state/scripts/state-check.py` | `--repo-root` 或旧位置参数(互斥) | `--verbose` / `--changes` / `--selftest` | `0` 全过 / `1` 仅提醒 / `2` 有阻断(含双 `feature_list` 冲突) |
| `skills/doctor-harness/scripts/harness-check.py` | `--repo-root` 或 `./harness`(互斥) | `--json` / `--strict` / `--selftest` | 无 `--strict`: `0`(缺目录 `1`);有 `--strict`: `0` 0 违规 / `1` 有违规 / `2` 参数错 |
| `scripts/skill-budget-check.py` | `--repo-root` 或位置参数 | `--json` / `--strict` / `--verbose` / `--selftest` | `0` 全过 / `1` 仅警戒(`--strict` 升阻断) / `2` 有阻断 |
| 仓根 `scripts/{state-db,state-check,harness-check}.py` | 原样透传 | 原样透传目标脚本参数 | 原样透传目标退出码;弃用提示仅写 `stderr` |
