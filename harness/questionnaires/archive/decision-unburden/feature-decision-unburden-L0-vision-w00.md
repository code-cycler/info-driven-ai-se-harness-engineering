---
mode: feature
wave: 0
stage: L0-vision
created: 2026-11-04
status: processed
---
# 问卷 L0-vision W00 · Preview(决策默认值 yes/no 速答)

> **本波是 preview 预答层**(独立 wave 0):把 AI 有明确默认倾向的决策点逐条列出,人只做 yes/no 速答。
>
> **作答规则**:
>
> - **预勾选 = opt-in 开关**(opt-in 默认关):仅当你启动本 skill 时明确说「预勾选」,要点才预勾 `[x]`(勾 = 采纳默认);未启用时全部 `[ ]`,人逐条作答
> - **取消勾选(留空)= 不采纳** → 该要点转入 W01 单独拷问(出选项深究)
> - **单向门要点(发布 / 删除 / 花钱 / 脱敏等不可逆)永不预勾**,强制人逐条显式勾选确认
> - 本波**不用 🤔**(yes/no 二选一,无中间态);真定不了 → 取消勾选即可,转 W01 深究
> - 若"大体同意但要改一两处" → 取消勾选,转 W01 时在深究题里给自定义值
>
> 默认来源标注于〔〕。本 feature 无单向门要点(纯 Markdown 规格工程,git 可回退);影响面大的要点按规则 13 附一句推理,标「⚠高影响」。
>
> **出题依据汇总**(探索+调研,详见文末「出题依据」节):本仓近三 feature 问卷波全采率 100%(state-sqlite L0-W01 7/7 ★、L1 15/15;host-bootstrap L1 15/15、L2 14/14、grill-Q 10/10 ★)——低风险题逐条问人对人的信息增量趋近于零;外部调研 37 条(Parasuraman 自动化分级 / automation bias / EU AI Act 人工监督 / 五家 AI 编码工具放权模式 / 权限询问时机)支撑「分级 + 默认放权 + 例外上浮」。

## 决策默认值清单

### A · 范围与定位

- [X] **1 愿景定位**:三机制一体(分级出题 / 预勾默认开 / 白名单放权),目标定义为「**决策价值密度提升**」而非「决策数量减少」——人只回答有信息增量的题,低风险批量区让人从 N 次橡皮图章变 1 次整包确认 〔用户动机 + OD-13 用户原话「AI 建议 90% 都对但只有 10% 是重要决策」〕⚠高影响——推理:Felt et al. 2012(CCS,已独立核实)实证安装时权限弹窗仅 17% 用户注意、3% 能答对含义,逐次确认在低风险域必然退化为盖章;若只减数量不提密度,只是把橡皮图章换个位置盖
- [X] **2 层数**:L0+L1 两层多文件,不加 L2(修改对象全为 Markdown 规格与治理文件,无构建层;L2 五信号不命中) 〔SKILL.md 层数判定;先例:destructive-update L0+L1〕
- [X] **3 修改面基线**:design-Q 三件规格(SKILL / QUESTIONNAIRE-FORMAT / PROCESSING-RULES)+ delegate SKILL.md + delegation.md / delegation-log.md 新建 + CLAUDE.md 新增协议节 + AGENTS.md 路由 + OD×3 回写(OD-14/23/27)+ 新 ADR + en 镜像;grill-Q / retro-Q / action-Q 引擎副本是否同步由要点 9 裁决决定 〔探索实测〕

### B · 决策分级体系(方案①)

- [X] **4 四级文字标签定名**:「高风险·单向门」「中风险·广影响」「低风险·双向门」「纯执行」;符号 🔴🟡🟢⚪ 保留为**辅助标记**(视觉扫描),标签必须**文字在前、符号为辅** 〔用户指示「不要只用符号表达,必须要有文字分级」+ 方法论 §4.5 既有四层〕
- [X] **5 分级判据成文 + 误判防线**:出题时 AI 自标层级,判据锚两条——是否触单向门清单(发布/删除/花钱/脱敏/canonical 修订/skill 家族增减)+ 影响面(跨文件联动数,如 ≥5 处双写升中风险);**同类层级误判累计 ≥2 次 → 该决策类强制升「中风险」**(升格后永降不回,防 AI 反复试探) 〔调研:Parasuraman 分级需按任务实证校准;OD-28 两次实锤升格先例〕
- [X] **6 低风险层问卷形态**:W00 内设「**低风险批量区**」独立分节——该区要点不逐条列独立勾选行,而是整节一个确认勾(= 批量采纳全部默认),可逐条挑出转 W01;「低风险·双向门」与「纯执行」层要点入此区 〔Chrome「全局默认 + 按对象例外清单」双层结构 + design-Q 白名单包确认同构先例〕⚠高影响——推理:本仓近三 feature 的 W01/L1/L2 波全采率 100%,证明这些层级的题人端信息增量趋零;批量区把「全采」从 N 次勾选变 1 次,且保留逐条挑出的例外通道,可见性不丢
- [X] **7 纯执行层范围**:分级体系本 feature 只落问卷家族(设计期);long-running(实现期)白名单衔接(治理收尾固定项自动化)挂 TODO 候选,不混批 〔OD-24 实验窗口纪律:一个 feature 不做两件事〕

### C · 预勾翻转(方案②)

- [X] **8 翻转语义**:design-Q 预勾开关从「opt-in 默认关」翻转为「**默认开 + 人可说『不预勾』关闭**」(opt-in → opt-out);**单向门题永不预勾 + 三设防全保留**(取消率指标 / 落盘前显式确认点 / 连续 3 波零取消警告) 〔用户方案② + OD-14 两轮裁决史〕⚠高影响——推理:OD-14 首轮试点因「想当然」信号(预勾全采 + 后续返工)于 2026-08-03 收紧为 opt-in,但设防三件套(取消率/确认点/3 波警告)本来就是为「想当然」设计的监测器——上次的教训应是「启用监测」而非「锁死开关」;狗粮数据「减少判断负担 ✓」已拿到,锁死开关等于把已证有效的收益一并锁死
- [X] **9 翻转适用范围**:design-Q 先行(canonical 试点);**grill-Q 维持 opt-in 默认关**(对抗性压测场景,预勾默认开削弱对抗——OD-14 首轮裁决理由仍成立);retro-Q / action-Q 待 design-Q 试点数据(取消率/返工率)后走 OD-8 重访同步;引擎四方副本在各自 DESIGN.md 声明有意分叉 〔OD-8 同步义务 + OD-14 边界④先例〕
- [X] **10 置信度标注增补**:W00 默认倾向与 W01+ ★推荐可附**置信度标注**(高/中/低);高影响题必标、低风险区可省(对齐哲学「度」弹性分级留痕) 〔Goddard et al. 2011 系统综述:动态展示自动化置信度是有证据支持的 automation bias 缓解措施〕

### D · delegation.md 破冰(方案③)

- [X] **11 初始白名单 3 类起步**:①commit message 措辞 ②问卷归档操作(移动文件) ③TODO 条目化——三类共同点:纯机械、可逆、可计数;每类带独立收回条件(如「commit 措辞:人改写 1 次即 suspended」);§4.5 其余三类(文件命名/版本号、格式排版、CHANGELOG·STATUS-LOG 追加)列为「建议升级」候选留 retro 扩权 〔OD-23「先 1–2 类低风险、可逆、可计数」保守锚,3 类为该锚与减负实效的折中〕
- [X] **12 模式与底线**:strict 白名单语义起步;mode: full 不启用(那是 OD-13 双轨对照专用形态);禁区优先 / 判断权永不下放 / 逐例留痕 / 收回优先全按 delegate 规格原样执行 〔delegate SKILL.md 铁律 1–6〕
- [X] **13 启用时点**:本 feature 问卷流程自身仍走「全部问人」(delegation.md 定稿前不生效、不追溯);delegation.md 定稿随 L1 契约层一并人审,实现批落位激活 〔design-Q「激活统一定在层闸门」衔接精神 + delegate init 流程〕

### E · delegate 深化(方案④,外部调研支撑)

- [X] **14 主循环插入形态**:CLAUDE.md 新增「决策点协议」节(**非新铁律**,是 §4.5 决策下放的执行锚):会话遇决策点 → 查 delegation.md(存在且 enabled: true)→ 白名单内自主执行 + 逐例 log,白名单外照常问人;AGENTS.md 路由同步 + en 镜像 i18n 〔用户指定「插入到主要循环」+ Chrome 全局默认层;VS Code Workspace Trust 先例:风险在会话开始一次性结算〕
- [ ] **15 问卷家族前置放权询问**:design-Q / action-Q / retro-Q 启动时,若项目有 delegation.md 且 enabled → **skill 主动 AskUserQuestion「本次是否启用白名单包确认?」**(整包启用 / 逐类挑出 / 本次不用)——替换现有「人当次会话明示」被动三条件;**grill-Q 例外**(对抗性场景不问 = 永不启用) 〔用户指定「问卷家族循环开始前加入放权询问」+ design-Q 现有 delegate 白名单接口三条件雏形〕⚠高影响——推理:每次启动 +1 次元询问,换取当波 N 题降为 1 题包确认,净减;且「是否放权」本身正是 OD-13 说的「重要的 10%」类决策,主动询问让元决策显式化而非靠人记得说暗号
- [X] **16 放权询问形态**:整包启用 + 可逐类挑出(挑出类转正式题),与既有「白名单包确认」题完全同构,不另造第三种交互形态 〔design-Q 白名单包确认先例;防形态膨胀〕
- [X] **17 long-running 衔接挂账**:治理收尾固定项(TODO 勾销 / CHANGELOG·STATUS-LOG 追加)进白名单候选——挂 TODO 留 retro 评估,本 feature 不改 long-running 规格 〔防混批〕

### F · 治理回写

- [X] **18 OD-27 随①收口**:状态 → 已收口,收口载体 = 本 feature ADR;「init / 无白名单场景全量问人」的残余张力由分级机制直接消解(低风险批量区对 init 模式同样生效) 〔OD-27 重访触发③「方法论修订触及 §4.5 时顺带写明设计期边界」——本 feature 正面命中〕
- [X] **19 OD-14 追加修订轮**:翻转裁决注记 + 新设防指标(批量区挑出率并入取消率统计)+ 重访触发(design-Q 试点两 feature 后回评) 〔OD-14 处理惯例〕
- [X] **20 OD-23 破冰首实例**:记录本仓 delegation.md 首实例;pilot 数据回写路径 = retro 汇总(升级问人率 / 事后否决率 / 误判收回事件 / 主观疲劳对比)→ OD-23 〔delegate SKILL.md §4 回顾流程〕
- [X] **21 立新 ADR(预估 0032)**:承载核心决策「分级出题 + 预勾默认开 + 白名单放权」与 OD-14 两轮摇摆史(默认关 → 试点 → opt-in → 默认开,每次的证据) 〔ADR 三条件全中:难逆转(默认行为翻转影响全部后续问卷)/ 缺上下文会困惑(为何摇摆两次)/ 真实权衡(opt-in vs 默认开各有实证)〕
- [X] **22 理论挂接落点**:CONTEXT.md 新词条(决策分级四标签 / automation bias·橡皮图章 / LOA·L4-L5 分界〔建议生成可自动、执行需人批的理论出处〕/ 放权询问);**不进哲学 canonical**(学科挂接按 OD-18 纪律:用户主动发起时复核,不借 feature 顺手扩) 〔OD-18 + CONTEXT 术语表职责边界〕
- [X] **23 调研留档**:37 条外部调研清单全文落 `harness/design/decision-unburden/research-notes.md`,逐条标核实状态——Felt 数据已独立核实(注:发表会议为 ACM CCS 2012,调研报告误标 SOUPS,已修正);Parasuraman 四阶段模型为教科书级共识转述;Codex 现行文档 URL 与 Cursor 官方文档缺失两处标注「来源弱,引用降级」 〔铁律 5 留痕 + 调研报告自报缺口〕

## 补充声明

<任何想补充的话:新需求、格式反馈、范围调整、临时想到的风险……没有就留空。agent 处理时必读>对于15，项目初始化依赖于agent软件自身的init skill，应该在未探测到delegate.md时先新建delegate，然后根据情况编辑；我还有一个构想，利用subagent代替人来做questionnaire，同时避免上下文bias，如或许可行这种没有根据的判断；delegate放权时也做成批量问卷，问题少时也快速一问一答

---

## 出题依据(探索与调研事实,处理时保留)

**本地现状(已核实原文)**:

- design-Q SKILL.md 已有「delegate 白名单接口」:触发三条件与(feature 模式 + delegation.md 存在且开关开 + **人当次会话明示「启用白名单」**)——要点 15 的深化 = 把第三条被动条件改为 skill 主动询问
- design-Q SKILL.md「delegate 衔接」:激活统一定在 L0 层闸门,人审 delegation.md 定稿——要点 13 沿此精神
- QUESTIONNAIRE-FORMAT.md 规则 13/16:预勾 opt-in 默认关、单向门永不预勾;规则 14/15:选项排序、问题级排序——要点 8/9/10 的修改对象
- PROCESSING-RULES.md「预勾设防」节:三设防已在档;开关关闭时的「全采纳率」观测已存在
- delegate SKILL.md:strict/full 双模式、禁区、逐例留痕、收回机制、OD-23 来源——要点 11/12 的框架
- 方法论 §4.5:四层分级表 + 可下放白名单(文件命名、commit 措辞、格式排版、TODO 条目化、问卷归档)+ 永不下放清单
- OD-13/14/23/27 全文(见 OPEN-DECISIONS.md)

**外部调研关键事实(37 条全文将按要点 23 留档,此处列直接支撑出题者)**:

- Parasuraman, Sheridan & Wickens (2000, IEEE SMC-A):四阶段(信息获取/分析/决策选择/行动执行)× 自动化级别;10 级刻度专用于决策选择阶段,**L4(建议单一方案)→ L5(执行建议但需人批准)是建议权与执行权的分界**——支撑要点 6/10 的「建议生成放权、执行按分级」
- Parasuraman & Manzey (2010, Human Factors 综述):automation bias 两型(omission/commission),问卷「全采★」属 commission 型顺从;成因 = 监督是低唤醒被动任务——支撑要点 1 定位
- Goddard et al. (2011, JAMIA 系统综述):有证据的界面级缓解含**动态置信度标注**、降低信息密度——支撑要点 10
- EU AI Act Art.14(已核实条文存在,artificialintelligenceact.eu):有效监督能力清单含 override、中断/停机——本项目对应物 = 收回机制 + 整体开关(delegate 已有,佐证要点 12 不需新增)
- Claude Code permission modes(default/acceptEdits/plan/bypassPermissions)+ settings.json allow/ask/deny 规则表;Codex CLI 现行两维(--sandbox × --ask-for-approval);Gemini CLI auto_edit 按工具类别放权;Cursor auto-run 白名单+黑名单(安全研究实证 denylist 可绕过——反面教训:**黑名单式放权脆弱,白名单式更稳**);Aider 默认全自动 commit——五家共同梯度「逐次问→按类放权→全自动」与本项目 delegate 语义同构,佐证要点 11 白名单式起步
- VS Code Workspace Trust / Chrome 三态权限 + 站点例外 / GitHub Actions environment protection rules(流程定义时预配,运行期自动等待)——「**开始时一次性配置放权范围**」三先例,支撑要点 14/15
- Felt et al. 2012(ACM CCS,**已独立核实**:17% 注意权限弹窗 / 3% 答对含义)——低风险逐次确认必然盖章的最硬实证,支撑要点 1/6/8

**未验证假设台账(本波)**:

- 「低风险批量区可防橡皮图章」:理论依据充分(Felt/Chrome 先例)但本仓无实测——试点数据(批量区挑出率)回评,挂要点 19 的重访触发
- 「grill-Q 不适用预勾/放权」:沿 OD-14 首轮裁决推理,无新实证

---

## 处理报告 · L0-vision W00(2026-11-04)

- **preview 统计**:勾选采纳 22 / 留空不采纳 1(#15) / 转正式题 3 主题(W01:放权询问形态 / subagent 代答 / 放权面板)——无 🤔 项
- **预勾统计**:opt-in 开关关(用户未启用),无取消率概念;开关关质量信号:全采纳率 = 22/23 ≈ 95.7%,单波不触发「连续 ≥3 波全采纳」疲劳警告
- **落盘**:要点 1–14、16–23(22 条)→ [L0-vision-decision-unburden.md](../design/decision-unburden/L0-vision-decision-unburden.md)(七节草稿,⏳ 项标 W01 待决);要点 23 → [research-notes.md](../design/decision-unburden/research-notes.md)(37 条含核实状态分级,Felt 会议标注修正落档);要点 7/17 → TODO 挂账(long-running 衔接候选)
- **新增/更新文件**:harness/design/decision-unburden/{L0-vision-decision-unburden.md, research-notes.md} 新建;harness/questionnaires/feature-decision-unburden-L0-vision-w01.md 新建;本问卷 status → processed → archived;state.json 登记 4 实体(register ×4 + export 幂等)
- **异常**:无(单选无多勾、必答无漏答、无条件题误答)
- **逃生舱**:无
- **补充声明处理**:三件全部转 W01 正式题——①「未探测到 delegate.md 先新建」→ W01 Q1 选项并入(检测三分支)+ Q1.1 起草时点;②subagent 代答构想 → W01 Q2(含铁律 1 冲突面出题)+ Q2.1 防 bias 输入 + Q2.2 diff 覆盖;③「delegate 放权批量问卷 + 少量快问」→ W01 Q3 双轨形态
- **下一波候选**:W01 六题(Q1/Q1.1/Q2/Q2.1/Q2.2/Q3)作答后:若 Q2 选 B,影子 diff 的 subagent 规格细化(输入包清单/隔离纪律/diff 呈现格式)进 L1;层闸门时过 L0 自检拍板(L0 草稿已标注信号①③命中,建议加 L1 与要点 2 一致)
- **本阶段覆盖度**:骨架 L0 七节全覆盖(目标/范围/场景/验收/风险/动机/自检);⏳ 未决 3 项(S4/S5/S6 场景形态)待 W01;治理回写八件(验收 8)登记为实现批义务

