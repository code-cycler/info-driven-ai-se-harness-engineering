# OPEN-DECISIONS — 待决与观察中事项(热入口)

> 人读与 AI 热加载入口([ADR-0034](adr/0034-dual-modality-info-architecture-and-overview-v3.md)):仅保留 **open** 与 **观察中** 活项。
> 已收口历史条目(共 16 条)已完整归档至冷台账 [OPEN-DECISIONS-ARCHIVE.md](OPEN-DECISIONS-ARCHIVE.md)。
> 每条必填:**状态**(open / 观察中 / 已收口→迁入冷归档) / 问题 / 推迟原因 / 当前占位方案 / 可逆性 / **重访触发条件**。

## 活项速览(共 20 条)

| 编号 | 主题 | 状态 |
|---|---|---|
| OD-1 | 脱敏发布门槛(单向门 · 需人逐行审查) | open |
| OD-2 | 「方法论可迁移到通用工具」是未验证假设 | open |
| OD-3 | 维护承诺对冲(单向门) | open |
| OD-4 | 方法论文章的母本同步 | open |
| OD-6 | 差异化主张待市场验证 | open |
| OD-7 | 早期未脱敏副本的暴露面(已发生) | open |
| OD-10 | skill 家族「分发洁净」vs dogfood 期保留 | 观察中 |
| OD-16 | harness 分层可选档(questionnaires/adr)重访触发 | 观察中 |
| OD-17 | doctor-harness「演进是常态」假设的使用率验证 | 观察中 |
| OD-18 | 学科挂接完整性回顾触发(双向门) | 观察中 |
| OD-19 | 形式化 V&V 缺口——黑盒「结果可独立验证」对策缺失(双向门) | open |
| OD-20 | 核心文档分层深度——完整 Level 1/2/3 还是最小治理切片(双向门) | 观察中 |
| OD-22 | skill 生态位与命名路由表(双向门) | 观察中 |
| OD-23 | delegate pilot 与可控性验证(双向门) | 观察中 |
| OD-26 | grill-Q 问卷质量数据管道形态——处理报告内嵌 vs 独立台账(双向门 · provisional) | 观察中 |
| OD-28 | design-Q 规格修订自检清单——待第二次规格矛盾实锤再升格(双向门 · 观察项) | 观察中 |
| OD-29 | 信息生命周期单向只增——保鲜/压缩/退役机制缺口(双向门) | open |
| OD-34 | state-sqlite db 轨 dogfood 有效性——写介质信任锚实战验证待实证(双向门 · 2026-11-01 state-sqlite) | 观察中 |
| OD-35 | design-Q 缺显式「终止本方向(kill)」出口(观察项 · 双向门 · 2026-11-07 external-benchmark) | open |
| OD-36 | 方法论效果叙事的证据等级边界(双向门 · 2026-11-07 external-benchmark) | open |

---

## OD-1 脱敏发布门槛(单向门 · 需人逐行审查)

- **状态**:open
- **问题**:开源 push 后内容被 fork / 缓存不可真正撤回,脱敏不彻底 = 永久泄露。如何保证「脱敏干净」?
- **推迟原因**:脚本可写,但「语义泄露」(无项目名却仍可识别)只能人审,无法完全前置自动化。
- **当前占位方案**:发布前 DoD 三条全绿才 push——
  1. 脱敏检查脚本([scripts/desensitize.py](../scripts/desensitize.py))对全仓库 **0 命中**;
  2. **人逐行复审**脚本扫不到的语义信息(**含 git 提交信息**——脚本只扫 .md,commit message 是扫描盲区;2026-08-01 实例:OD-4 副本标注提交的提交信息复述真实项目名,push 前拦截修复);
  3. **脱敏报告**(改了什么)。
  4. **delegation-log.md 全文纳入 push 前语义人审范围**(decision-unburden R8①,2026-11-05)——log 与 commit message 同为 .md 扫描之外/边缘的盲区面,且白名单自主路径人默认不看,发布前必须人审其语义;
  5. **AI 写 commit 前自查脱敏映射词表**(`scripts/desensitize_map.local.json`,本地 gitignored)——命中即不上白名单路径、转人审(R8②;delegation.md D1 类范围约束联动)。
- **当前状态**:机械脱敏已完成(skills 39 处 + methodology 3 处,脚本 0 命中);**语义人审待做**——见建仓脱敏报告。(2026-08-13:增量推送 2 commits(4cc7c4b / f93cc8b)三道过——脚本 0 命中 + 语义人审材料经用户过目后指示推送 + 脱敏报告:本批 0 处需机械脱敏)
- **可逆性**:push 前完全可逆;push 后单向门。
- **重访触发条件**:每次发布 / 大更新前重跑脚本 + 重做人审;敏感词清单随发现新增。

---

## OD-2 「方法论可迁移到通用工具」是未验证假设

- **状态**:open
- **问题**:主张「在 Claude Code 上实践了 skill,但方法论可迁移」。然而 skill 强依赖 Claude Code 机制(AskUserQuestion / subagent / SKILL.md 加载),实际未在其他工具验证。
- **推迟原因**:经验缺口——没有在 Cursor / Cline / 其他 LLM CLI 上试跑过。
- **当前占位方案**:README 表述为「方法论理念工具无关、可迁移;skill 直接运行依赖 Claude Code 的三项机制——AskUserQuestion、subagent、SKILL.md;迁移到其他工具需适配」。
- **依赖边界已盘**:8 个核心 skill 的 SKILL.md 中,AskUserQuestion 出现 18 处、subagent 4 处(2026-08-03 重测,含 action-questionnaire)——这两项 + SKILL.md frontmatter 触发是主要依赖。(2026-08-08 补注:doctor-harness 第 9 个 skill 的 SKILL.md 无 AskUserQuestion / subagent 依赖,纯脚本 + 文档校验,不影响上述计数结论)
- **2026-09-27 补注(skill-audit 实测)**:proj-overview 无 subagent、无 AskUserQuestion。
- **可逆性**:双向门(README 措辞)。
- **重访触发条件**:① 有用户在其他工具适配成功 / 失败反馈;② 有人尝试移植;③ 出现「装不上」issue。
- **2026-11-02 补注(host-bootstrap F068 双宿主 dogfood,触发②「有人尝试移植」首次命中)**:迁移假设获首个本机实证——双宿主棕地落装成功(ZCode 全量 11 同步 + 全局/项目入口 hb 围栏注入;Codex 真实路径实测修正 `~/.codex/skills/` + 补齐 8→11 + 入口注入)。**边界如实记**:绿地从零全链未发生(两宿主均非零起点)、外部宿主(Cursor / Cline 等)零反馈——状态保持 open,关闭条件 = 真实绿地落地或外部适配反馈。证据:[harness/bootstrap/ 探测报告](bootstrap/探测报告.md)。
- **2026-12-06 补注(Antigravity 入矩阵 + 全仓硬耦合重测 + ADR-0033 路线裁决)**:`antigravity` 已实测补入 [HOST-MATRIX.json](../skills/host-bootstrap/HOST-MATRIX.json)(`~/.agents/skills/` + `GEMINI.md / AGENTS.md`),但代码级重测显示此前验证仅覆盖「静态分发装得上」,运行时仍深度绑定 Claude Code——分发文件含 `AskUserQuestion` 31 处(9 个 skill,含 proj-overview 1 处)、`CLAUDE.md` 24 处、`claude-progress` 11 处、`scripts/*.py` 跨仓调用 10 处(脚本未随 skill 自包含)、状态投影载体写死 `CLAUDE.md`、11 skill 描述合计 5,577 字符。经 2026-12-06 `/grill-with-docs` 九题深钻已定架构路线([ADR-0033](adr/0033-cross-host-meta-methodology-architecture.md)):抽象意图 + 全局 `hb` 围栏薄适配 + 自包含打包 + 双层确定性门禁(git hooks 底线)+ 分四批改造(见 [TODO.md](../TODO.md))。状态保持 open,**新关闭条件**:完成核心解耦后,在一个真实业务代码仓里用 ≥2 个不同宿主(如 Claude Code + Antigravity / Codex)跑通完整闭环。
- **2026-12-08 补注(cross-host-meta-methodology 批次 1–2 收口)**:底座解耦与预算门禁(`F081–F090`)已落地——11 个分发包清零单一工具硬编码并接入 4 组抽象短句与三档裁剪,`description` 合计 5,575→1,961 字、正文全 ≤8.16 KiB(`skill-budget-check.py --strict` 0 阻断);三通用脚本自包含入 `skills/*/scripts/` 且 5 组 `/tmp` 仓外实测通过;4 宿主(`zcode` / `claude-code` / `codex` / `antigravity`)真实原语已入矩阵并完成 `realpath` 归组全局 `hb` 围栏与全量同步。状态保持 open,待批次 3–4 真实多模块业务仓多宿主闭环实战后推动收口。
- **2026-12-18 补注(Antigravity 单宿主本仓闭环实测 · cross-host 批次 4 ①+②)**:按四要素诚实留痕——① **宿主**:`Antigravity`(经 `HOST-MATRIX.json` `verified` 锚点 `~/.agents/skills/` 运行);② **模型与思考强度**:`Google Gemini Hydrogen`(`thinking_effort = extra high`);③ **实测原语与全闭环**:实证原生 `ask_question` 结构化提问与只读 `research` 子代理并行红队影子评审(`c62776b1` 检出 6 项真代码陷阱),并完整跑通 `design-questionnaire` → `grill-questionnaire`(`W01` 单波 8 题全选 `C`、`R1–R8` 回灌)→ `/compact` 上下文重置 → `long-running-agent` 规划与串行交付(`F097–F099` 落盘棕地源码反提、合并/复盘刷新微钩与 `verification` 客观验证门控,`gate.py check --verbose` 8/8 PASS 与 4 宿主同步全绿);④ **未测边界**:本仓无外部应用级构建/测试套件、Antigravity 原生 `.agents/hooks.json` 仍处于 `unverified` 未实际触发、尚未在外部真实多模块业务代码仓跨 ≥2 宿主跑通——故 **状态保持 open**,待批次 4 ③ 外部真仓多宿主实战后重审收口。

---

## OD-3 维护承诺对冲(单向门)

- **状态**:open
- **问题**:开源 = 公开维护承诺。skill 仍在迭代(delegate 试点、刚升 v2);issue / PR 不回 → 仓库变墓地。
- **推迟原因**:无法预判维护精力。
- **当前占位方案**:README 标 `experimental / 个人维护 / 不保证响应` + CONTRIBUTING + issue 模板;精力不足则退回「只发文章」。
- **可逆性**:发布单向门;承诺措辞双向门。
- **重访触发条件**:issue 积压超能力;方法论脱离试点稳定时上调承诺;连续无更新 > 3 个月考虑归档标注。

---

## OD-4 方法论文章的母本同步

- **状态**:open
- **问题**:方法论文章建仓前在作者多处有副本,本仓库引入主本,不定 source 会漂移。
- **推迟原因**:历史副本散落。
- **当前占位方案**:**本仓库 methodology_v5 + philosophy_v7 为 canonical**(2026-08-14,方法论 v4→v5 升版完成——章节连续化 + 契约优先裁决 + action-Q 入族(grill-Q methodology-improvement W01);哲学 v7 为当版 canonical,连续章节、历史编号兼容与双文件交叉治理——作者其他位置副本按对应 canonical 版本标注)。**实操文件非 canonical**,修订走轻量流程(小步 commit、免母本同步)。
- **历史裁决(2026-08-03,ADR-0007)**:methodology_v3 三块拆分——canonical 成员扩展为**方法论文件 + 哲学文件**(docs/methodology/ 下,方法论主张所在),实操文件非 canonical;拆分前历史母本叙述保留,不作为当前版本指引。
- **可逆性**:主本约定双向门;已发布单向门。
- **重访触发条件**:任一 canonical 成员升版 / 母本内容发生变化 / canonical 成员或同步策略再次调整,或明确「只维护本仓库版」。

---

## OD-6 差异化主张待市场验证

- **状态**:open
- **问题**:差异化 = 「方法论 + 可直接运行 skill 执行体」一体化,是主张未验证。
- **推迟原因**:需发布后看反馈。
- **当前占位方案**:README 开篇点明。
- **可逆性**:双向门。
- **重访触发条件**:发布后看 star / issue / cloned 反馈;冷淡则重审定位;②冷读者 5 分钟试点结果(howtospeak W01 Q2,OD-33——README 入口说服力的不知情验证);③slogan / symbol 传播把手与差异化定位一并重估(W01 Q6 裁决推迟至此,概念分立见 CONTEXT「外源透镜概念分立」节)。

---

## OD-7 早期未脱敏副本的暴露面(已发生)

- **状态**:open
- **问题**:作者另一个公开项目里曾出现的 skill / 归档问卷含项目名,公开不可逆。
- **推迟原因**:另一项目独立 review 流程。
- **当前占位方案**:那份保留不动,本仓库 README 注明「作者另有早期未脱敏副本」。
- **可逆性**:已公开单向门;是否回头清洗双向门。
- **重访触发条件**:若决定同步清洗另一项目;或引发隐私顾虑。

---

## OD-10 skill 家族「分发洁净」vs dogfood 期保留

- **状态**:观察中
- **问题**:skills/ 下各 skill 的 SKILL.md / DESIGN.md 含 dogfood 记录、历史过程声明等非必要信息;理想分发版应洁净(去除历史噪音便于分发),但现在处于 dogfood 阶段需保留。
- **推迟原因**:dogfood 未结束,清洗时机未到;且 v3 立论重构明确不动 skill(W00 #6 采纳)。
- **当前占位方案**:dogfood 阶段保留所有历史/dogfood 声明(skill 仍是活体在迭代)。
- **目标状态**:skill 准备正式分发时,清洗非必要声明(历史信息、dogfood 过程记录),只留分发必需规格。
- **可逆性**:双向门(清洗可回退,有 Git 历史)。
- **重访触发条件**:① 某 skill dogfood 收尾;② skill 准备正式分发/打包;③ 与分发前脱敏检查(OD-1)一并做。
- **2026-08-20 设计裁决([ADR-0024](adr/0024-governance-history-split-dual-form.md),执行待 P0–P4 迁移)**:双侧常态性形态分工——全局侧(`~/.claude/skills/`)转为**分发洁净形态**(开箱即用:SKILL.md + 引擎/模板 + FORK-NOTES,无 DESIGN.md/无 CHANGELOG),分发洁净目标态在全局侧**提前达成**;项目侧保留完整演进历史。重访触发①「dogfood 收尾」语义更新为「迁移执行 P4(全局侧重整)完成后」一并评估。

---

## OD-16 harness 分层可选档(questionnaires/adr)重访触发

- **状态**:观察中
- **问题**:ADR-0013 可选档(questionnaires/ 新归档入子目录 + adr/ 分层)标 TBD,无重访触发条件——归档平铺膨胀(questionnaires/archive 已 30+ 文件)到什么程度才做?无量化信号,等于永久悬置或随机决策。
- **来源**:[grill-doctor-harness-w01](questionnaires/archive/doctor-harness/grill-doctor-harness-w01.md) Q5(2026-08-08,全认定)。
- **当前占位方案**(2026-08-08 更新):**questionnaires 可选档已执行**——归档子目录化落地:41 份存量按 feature/主题迁入 10 子目录 + [archive/README.md](questionnaires/archive/README.md) 索引(commit c825e75;HARNESS-RULES 第四节「存量不挪」→「允许整批迁移」)。**adr/ 分层仍 TBD**(现 13 份,暂不需分层)。
- **可逆性**:双向门(归档组织可演进)。
- **重访触发条件**:① `harness/questionnaires/archive/` 文件数 > 50;② 某 feature 归档问卷 > 10 份;③ 归档检索实际困难(用户反馈);④ adr/ 文件数 > 15。满足任一 → 重估更深层分层(如 adr/ 分层)。

---

## OD-17 doctor-harness「演进是常态」假设的使用率验证

- **状态**:观察中
- **问题**:VISION Q1 动机「演进是常态 → 立治理 skill」。但本仓库(方法论仓库)harness 演进低频(repo/v4/skill-spec-revamp/doctor-harness 共 4 次 feature 级设计,跨数周)。若跨项目也无持续使用,doctor-harness 可能沦为「一次性迁移工具 + 静态文档」,与「治理 skill 常态职责」定位张力。
- **来源**:[grill-doctor-harness-w01](questionnaires/archive/doctor-harness/grill-doctor-harness-w01.md) Q9(2026-08-08,认定存疑假设)。
- **当前占位方案**:doctor-harness 已入库家族(第 9 个,F020),按治理 skill 定位;约束最小可用(只做规则/迁移/校验/留痕四件)。
- **可逆性**:双向门(可退回「迁移工具 + 静态文档」定位)。
- **重访触发条件**:① doctor-harness 连续 3 个月零使用(类 OD-12 grill「使用率边缘化」先例);② 仅本仓库使用,无跨项目使用反馈;③ harness 组织长期稳定无演进。满足任一 → 重估定位(降级为工具或归档)。

---

## OD-18 学科挂接完整性回顾触发(双向门)

- **状态**:观察中
- **问题**:哲学 canonical 学科挂接是立论性声明,但「挂全了吗」无主动复核机制——本次([grill-discipline-mapping-w01](questionnaires/archive/methodology/grill-discipline-mapping-w01.md),2026-08-10)靠用户提问才发现漏了安全科学 + CM/QMS/PM/KM/系统工程/认知科学一大片。挂接缺完整性回顾 = 漏项长期匿名。
- **推迟原因**:挂接完整性需对照实践演进(如建桥研究类新发现的学科映射),无法一次定全。
- **当前占位方案**:分层策略 + 机制判据已定([ADR-0014](adr/0014-discipline-mapping-strategy.md))——哲学挂立论核心学科,CONTEXT「项目学科地图」节承载全景;安全科学已在 v5 进入哲学,v7 继承 v6 的治理进化路线图并补前三学科最小进入/退出模板。
- **可逆性**:双向门(增删学科走 canonical 审查 + [OD-4](#od-4-方法论文章的母本同步) 母本同步)。
- **重访触发条件**:① ~~每次方法论升版(v5+)时复核学科挂接完整性~~ **已降频(2026-08-18,grill-Q first-principles W01 Q4 裁决:学科挂接是阐述性装饰、立论逻辑不承重,升版复核仪式不再强制)** → 改为「用户主动发起时复核」;② 新引入实践(如建桥研究类 deep-research)发现强学科映射时复核;③ 哲学正文学科数 > 6 时复核是否形式主义(ADR-0014 软边界);④ 哲学学科数变动时。满足任一 → 复核挂接完整性。

---

## OD-19 形式化 V&V 缺口——黑盒「结果可独立验证」对策缺失(双向门)

- **状态**:open
- **问题**:去黑盒三层次([CONTEXT AI 黑盒](CONTEXT.md))中,"结果可独立验证"(脱离 AI 自评确认产出对)缺系统化对策——项目靠人审 + dogfood(手工 V&V),缺形式化方法(覆盖矩阵 / 可度量质保 / model checking)。[OD-13](#od-13已决ai-双轨对照-pilot-立项影子--冠军挑战者) 已实证「AI 自评可玩 ≠ 人类可用」。
- **推迟原因**:形式化 V&V 对个人开发者方法论可能过载(建桥研究 #3 也指出形式化方法对个人过重);补的时机取决于 AI 生码比例与风险画像。
- **当前占位方案**:统合已有可审计装置(delegation-log / ADR / Code Review 人审 / dogfood)为去黑盒立论;"结果可独立验证"靠人审 + dogfood 兜底,缺口显式承认(非形式化,非系统化覆盖)。
- **W02 临时方向(2026-08-14)**:采用风险分层的最低 assurance——普通可逆代码用客观测试并标明范围;AI 自写 oracle 必须人审 oracle;用户可玩产物与单向门操作必须人试玩 / 确认;高风险或出现反例信号时再升级覆盖矩阵、形式化方法或更强独立验证。该方向先作为验证卡与 dogfood 的输入,不将 OD-19 视为已解决。
- **可逆性**:双向门(补形式化 V&V 是加法,可逐步引入)。
- **重访触发条件**:① AI 生码占项目代码比例显著上升(如 > 50%);② 出现「人审通过但生产事故」实例(手工 V&V 失效信号);③ 形式化工具链对个人开发者变友好(低成本可用);④(2026-12-18 `grill-cross-host-meta-methodology-batch3-4` W01 Q5/Q6 压测追加)`long-running-agent` 客观验证 `verification` 字段暂以纯规则落地,且批次 3 `pre-push` 模板保留 `HB_SKIP_TESTS=1` 旁路——**若后续复盘或外部业务仓实测再现「未实测标 `passes: true`」或误用跳过开关凑绿,立即升格入 `state-check.py` 机械校验并重审钩子旁路**。满足任一 → 评估升级校验与形式化 V&V。

---

## OD-20 核心文档分层深度——完整 Level 1/2/3 还是最小治理切片(双向门)

- **状态**:观察中
- **问题**:grill-Q philosophy-v5 W04 中,Q1 选择「完整照搬 Level 1/2/3」;Q10 又选择「A+B+D 的最小切片,不复制完整 Level 1/2/3」。两题分别代表结构性重构与成本受控的最小治理,不能静默合并为一个结论。
- **来源**:[grill-philosophy-v5-w04](questionnaires/archive/philosophy-v5/grill-philosophy-v5-w04.md) Q1/Q10(2026-08-13)。
- **当前占位方案**:不移动或重命名现有三块文件;先按 [ADR-0016](adr/0016-method-claim-assurance-contract.md) 建立核心主张的最小验证/变更合同,完整 Level 1/2/3 是否成立待单独裁决。
- **审计证据(2026-08-14,grill-Q methodology-improvement W01 Q4-B)**:三文件内容审计完成([methodology-audit_v1](design/methodology-audit_v1.md))——语义冲突极少(1 处已修),主体是「重复但措辞一致」;但**同步漂移已实证**(v5/v7 重编号后 15+ 处链接文字未同步),痛点定性 = 「单点事实多处双写导致同步漂移」。重访触发①(「living 文档冲突」)按字面未命中;双写同步成本证据是否足以升级为分层重组,留 design-Q 裁决(与 feature-designq-digital-levels 层间裁决同源)。若维持最小切片:B3(§六 与全局 CLAUDE.md 逐字双写)/ C5(偏差治理五处)/ C7(证据前置四处)优先收敛。**审计方法增量(2026-08-18,grill-Q first-principles W01 Q7 裁决)**:下次审计 DoD 增加**反向引用扫描**——反查 CONTEXT / CLAUDE.md / README 对 canonical 的章节编号引用(audit_v1 与升版脚本均为正向审计,不反查「谁引用了 canonical」,实测漏网:CONTEXT「§四」旧编号残留、CLAUDE.md 协作图缺 dogfood 节点等三处)。
- **可逆性**:双向门。先做最小治理切片不会阻止后续增加规范层/证据层;全面重构则会带来较高迁移与同步成本。
- **重访触发条件**:① 三文件内容审计完成后仍有同一核心规则在两个以上 living 文档冲突;② 首批 6–10 条方法不变量和验证卡试运行后,读者仍无法判断唯一权威;③ 新增核心主张变更需要同步的文件数量持续超过当前可维护范围。满足任一 → 重新比较完整分层与最小切片。

---

## OD-22 skill 生态位与命名路由表(双向门)

- **状态**:观察中
- **问题**:九个 skill 的职责已有局部分工,但 `grill`、`grill-with-docs`、`grill-questionnaire` 以及两类问卷入口仍可能仅凭名称误触发;当前没有唯一权威的输入、输出、决策权、禁止越界和交接条件路由表。
- **来源**:[grill-philosophy-v7-w02](questionnaires/archive/philosophy-v7/grill-philosophy-v7-w02.md) Q1/Q3。Q3 选择逃生舱,按降风险协议暂采推荐方案。
- **推迟原因**:尚无重复误触发或真实交接失败样本;立即重命名会破坏历史触发词、引用与使用习惯,迁移成本高于当前证据支持的收益。
- **当前占位方案**:保留现有名称;唯一权威路由表和九个 skill 的最小生态位卡已落在 [methodology_v5 §3.3.1](../docs/methodology/methodology_v5.md#331-skill-生态位路由与跨-skill-最小契约v7-w02),覆盖输入、输出、决策权、禁止越界和交接条件。真实案例验证与重复误触发证据仍待积累,在此之前不重命名。
- **可逆性**:双向门。路由表是可逆的补偿层;重命名仍保留为后手。
- **重访触发条件**:三个月内出现两个独立误触发;一次误触发导致错误产物或不可逆动作;路由表显示同一职责仍有未解决的双重权威;或真实 dogfood 证明生态位卡不能产生可追溯交接。

---

## OD-23 delegate pilot 与可控性验证(双向门)

- **状态**:观察中
- **问题**:本仓库尚无项目级 `delegation.md` / `delegation-log.md` 实例,低使用率不能区分“低频但有价值”与“机制无效”;启用后的收回与日志闭环也尚未实测。
- **来源**:[grill-philosophy-v7-w02](questionnaires/archive/philosophy-v7/grill-philosophy-v7-w02.md) Q5/Q6。(2026-09-27 补注:delegate skill 本体另有一条更早来源——宿主项目 grill-questionnaire 压测(2026-07-25,见 delegate CHANGELOG);两者不矛盾,属不同时期两条来源:skill 本体承宿主项目压测产出,本条目(pilot 与可控性验证机制)承 W02 Q5/Q6)
- **推迟原因**:缺少真实使用、人工纠正、收回和日志完整度证据;强制启用会制造形式主义使用并扩大权限面。
- **当前占位方案**:delegate 默认关闭、显式启用,先选择 1–2 类低风险、可逆、可计数的执行决策 pilot。逐类记录使用率、收回次数、人工纠正和日志完整度;保留每类收回条件、全局关闭开关和只增不改的逐例日志,并完成一次故障注入 / 撤销演练。未完成 pilot 与 retro 前不扩展权限或默认路径。
- **可逆性**:双向门。关闭 pilot 或收回单类权限可立即执行,扩展权限需重新评估。
- **重访触发条件**:首批三次运行或三十天窗口到期;出现缺日志、撤销不生效、错误归类或人工纠正集中;连续三十天无使用;或需要扩展到低风险类别之外。满足任一即由 retro 判断保留、调整或收回。
- **首实例注记(2026-11-05,decision-unburden F076)**:本仓 delegation.md 落位并**定稿激活**——项目根,strict 三类白名单(D1 commit 措辞/D2 问卷归档/D3 TODO 条目化,人审四裁决逐类确认),delegation-log.md 同步创建;**首条留痕 = F076 提交(commit cff6a9a,D1 类)**。「首批三次运行」计时起点 = 2026-11-05;pilot 数据回写路径 = retro 汇总(升级问人率 / 事后否决率 / 误判收回 / 疲劳对比),回收本条目。§4.5 其余三类(命名/排版/CHANGELOG 追加)为建议升级候选(待放权清单记账,放权面板处理)。
- **运行二注记(2026-11-07,external-benchmark dogfood)**:白名单包确认**整包启用**(启动面板分支②首跑)→ D3 首例自主条目化留痕(delegation-log 第三条)。**可用性负向数据点(疲劳/疲劳对比维度首个输入)**:用户补充声明反馈「delegate 的文卷现在太杂乱了我也不知道干啥,没有引索」——delegation.md + delegation-log.md + delegate SKILL 三件缺速览/索引;改进候选记 [TODO](../TODO.md) external-benchmark 块(delegate 文卷索引行,方案待人)。
- **关联**:[ADR-0019](adr/0019-methodology-nonnegotiable-guardrails.md)(不可裁剪核心)、[OD-13](OPEN-DECISIONS.md#od-13已决ai-双轨对照-pilot-立项影子--冠军挑战者)、[ADR-0032](adr/0032-decision-tiering-default-delegation.md)、[delegation.md](../delegation.md)。

---

## OD-26 grill-Q 问卷质量数据管道形态——处理报告内嵌 vs 独立台账(双向门 · provisional)

- **状态**:观察中
- **问题**:grill-Q 题级质量信号(❌ 跑偏率 / 🤔 逃生舱率 / ✍️ 自定义率 + 跑偏题归因)的汇聚形态:内嵌处理报告「质量信号节」,还是 harness/ 下立独立质量台账?
- **来源**:2026-08-19 grill-with-docs「grill 家族边界与跑偏治理」深钻 Branch D(用户触发逃生舱 → 降风险协议 step 1 判双向门 → 采用推荐项最小切片 + provisional 留痕)。
- **推迟原因**:两种形态的收益差取决于真实跨波聚合频率,本仓库无实例数据;独立台账与「不立事前门槛」(grill-skill-family W01 Q6-B)、「不设全局判据」(W01 Q9-C)两裁决有张力,需实例证成。
- **当前占位方案(provisional)**:处理报告内嵌「质量信号节」+ 归档问卷尾部留痕 + retro 跨波聚合 + 同类归因 ≥2 次走 [ADR-0023](adr/0023-skill-md-layered-slimming.md) 升格;**不立独立台账**。
- **可逆性**:双向门(均为文档/格式层变更,git 可回退;台账是纯加法,随时可补)。
- **重访触发条件**:① retro 聚合归因时出现「归因散落难聚合」实例 ≥1;② 同类跑偏 ≥2 次但 retro 未发现(回路失效信号);③ grill-Q 波次频率上升使人工聚合不可行。满足任一 → 重估独立台账形态。

---

## OD-28 design-Q 规格修订自检清单——待第二次规格矛盾实锤再升格(双向门 · 观察项)

- **状态**:观察中
- **问题**:design-Q 引擎规格(QUESTIONNAIRE-FORMAT / PROCESSING-RULES / STAGE-SKELETONS / SKILL.md)修订后无规格级自洽回归:现有 grep 自检锚「出题时」(防问卷残缺),不锚「修订时」(防规格规则交叉矛盾)。实锤先例:FORMAT 规则 4(✍️ 位置)与规则 13/14(选项排序)的顺序矛盾自引入即存在,2026-08-18 才被 first-principles W01 实跑抓出。
- **来源**:[grill-design-q-w01](questionnaires/archive/_misc/grill-design-q-w01.md) Q10(用户选 A 补「形态 × 协议」交叉表;B「修订自检清单」按 ★推荐理由进 OD 观察,未采纳立即建立)。
- **推迟原因**:对齐 [ADR-0023](adr/0023-skill-md-layered-slimming.md) 升格机制「教训重复 ≥2 次才常驻」——规则交叉矛盾目前实锤 1 次;自检清单每次修订多一道手续,在矛盾频率证实前建立即形式主义风险。
- **当前占位方案**:不建清单;每次修订 skill 规格时人工留意规则交叉引用;「形态 × 协议」交叉表(Q10-A)落地后本身消除一批组合类矛盾源。
- **可逆性**:双向门(清单是纯加法,随时可补)。
- **重访触发条件**:第二次规格级交叉矛盾被实跑抓出(任何 skill 的 FORMAT/PROCESSING/SKILL 规则互相冲突)。触发 → 建「修订自检清单」入对应 DESIGN.md 维护节。
- **关联**:[ADR-0023](adr/0023-skill-md-layered-slimming.md)(升格机制)、[OD-8](#od-8-引擎副本漂移)(引擎四方同步,修订时既有约束)。

---

## OD-29 信息生命周期单向只增——保鲜/压缩/退役机制缺口(双向门)

- **状态**:open(试点延迟挂起——收口条件改挂试点,见下)
- **2026-11-02 触发⑤命中 → 承接注记**:用户发起 destructive-update feature(design-Q,[L0](design/destructive-update/L0-vision-destructive-update.md) 定稿,W00 21/21 全采)——本条预设的「可遗忘 / 破坏式更新」语义已裁:**三档遗忘**(软=标记过期/降权/折叠;硬=移出活文档区+git 与退役台账留底;彻底=仅限脱敏/安全)+ **不可破坏清单**(canonical 正文/ADR 决策与理由/问卷作答原文/脱敏映射表永不硬遗忘)+ **AI 权限边界**(硬遗忘及以上 AI 永不自主执行)。project-state-machine「不设计遗忘」占位由该 feature 承接修订(状态机 `retire` 原语规格已在,数据层启用随试点)。候选轻量切片②(OD·ADR 清账触发器)③(retro 体检节)随其 L1 落地。
- **2026-11-02 机制链实现收口 + 试点延迟裁决**:机制四件全落地——F069 机制文档批(HARNESS-RULES 第十节退役治理 + waste.log 六字段头注释 + retro-Q harness 体检节 + waste/ 登记排除)/ F070 断言⑥(退役实体↔台账双向阻断,grill 存量实体迁「已退役」首锚)/ F071 canonical 修订批(§二图补「退役/衰减」环节 + 铁律 3 分层重述 + CONTEXT 三词条成对 + 哲学 §4.4 联动句,用户批准)/ F072 索引修补(表 16→24 + 年代折叠)。**原过渡语义句(grill W01-Q6 裁决)已执行完毕:修订批落地(2026-11-02 F071),铁律 3 / §二已分层表述,过渡期结束,冲突不复存在。**阈值实测:问卷 112(>50 命中)/ ADR 31(>30 命中)/ md 20,879(<30,000)——两项命中,软遗忘衰减已由 F072 年代折叠部分承接。**试点延迟(用户裁决 2026-11-02)**:三候选判据预核对均非 b 级实锤(OD-20 B3/C5/C7 = a 级双写 / 问卷压缩 = 软遗忘 / canonical 历史 = 软遗忘低优先且版本谱系不硬遗忘)——硬遗忘全流程(retire 命令首用 + waste.log 六字段首条 + 验证性找回演练 + 体检节首验)延迟至**真实 b 级实锤**(判定三级 b 条件三全中 + 人显式裁决触发,不受阈值限),届时作为独立小批走全流程。本条收口条件相应改挂:试点 1–2 例走通含回退演练毕 + 阈值校准回评。
- **外部证据备料注记(2026-11-07,external-benchmark #A1 采纳,备料不触发)**:① 外部证据三源——ETH RCT(2026-02,138 issue 实测:LLM 生成上下文文件成功率 -0.5–3%/推理成本 +20–23%,根因=额外要求+冗余;**手写最小必要 +4% 正面**;外推边界=研究对象为 LLM 生成文件,本仓人审定稿性质不直接适用,信号价值在「冗余与体量只增」结构性风险)/ HN AGENTS.md 膨胀讨论(规则文件须高度策展)/ GitHub 2500 仓「专家论+迭代成长」——均不构成本条五条重访触发条件中任何一条,不提前试点。② **候选识别信号层**记入占位方案②「候选轻量切片」同格式:体检/retro 节输出「治理文件体量趋势 + 低引用候选清单」;引用计数仅作候选信号不作裁决依据(入口文件与 ADR 天然低被引);等 b 级实锤试点一并启用。备料档案见 [research-notes](design/external-benchmark/research-notes.md)。
- **问题**:方法论 §二信息生命周期环节止于「沉淀→回溯」,回溯 = Git 历史 / 归档(解决「可找回」),无保鲜 / 压缩 / 退役环节(不承诺「不过时」「不膨胀」)。单人·大项目实践中三症状同根放大:①文件-现实漂移无流程治理(铁律 6 仅原则);②harness 只增不减(本仓库实证:15,863 行治理 md / 26 ADR / 19 feature 问卷归档);③两类漂移纠缠至「无从判断哪个可信」。第一支柱有「量的生产」与「质的初始把关」(先验证再写),缺「质的持续治理」与「量的容量治理」。
- **来源**:2026-09-25 grill-with-docs 深钻「大项目实践表现」(会话裁决:证据 = 渐进体感经验条 + 本仓库小规模实证,无案例锚点)。
- **推迟原因**:证据不足以支撑方法论级重构;且「AI 能按需检索、人不能」为未验证假设(AI 侧检索质量零观察)——若 AI 侧也劣化,解法层从人读层升为信息架构层,方向未定前大动 = 盲动。
- **当前占位方案**:①两类漂移术语区分已进 [CONTEXT](CONTEXT.md)「两类漂移」节(2026-09-25);②候选轻量切片记录在案、不在深钻会话实施:retro 问卷加 harness 体检节(改 skill 规格,需正式流程 + 双侧同步)/ OD·ADR 清账触发器(可先以约定形式生效:每次 retro 过一遍已决未清项,本条即首个适用对象)/ doctor-harness 体检职能扩展;③多人(大团队)场景「预期糟糕」为纯理论判断(零实践),挂起关联本条——单人线出结论后再评估是否升级多人扩展议题(v4 受众收窄不因此自动翻案)。
- **可逆性**:双向门(机制纯加法,git 可回退;不动方法论主文件 v5 / philosophy)。
- **重访触发条件**:①下次大项目实践观察到 AI 侧检索劣化实锤(错误决策溯源至过时文档命中);②出现「无从判断哪个可信」的具体事件或 harness 规模再翻倍;③ proj-overview v2 落地后人失控感未缓解;④积累 ≥2 个具体翻车事件(经验条→实证条);⑤(2026-10-22,project-state-machine L0-W01 Q3 用户裁决)用户发起哲学级信息生命周期 / 记忆机制 feature——「可遗忘 / 破坏式更新」语义(软遗忘 / 硬遗忘 / 分对象)随该 feature 一并裁决;此前 project-state-machine 状态机不设计遗忘机制,膨胀风险登记为其已知缺口(人脑记忆类比:可记住 / 可检索已有,缺可遗忘)。满足任一 → 评估升格 design-Q 立项(信息衰减治理 / 容量治理)或直接落轻量切片。
- **关联**:[methodology_v5 §二 信息生命周期](../docs/methodology/methodology_v5.md)、[CONTEXT](CONTEXT.md)「两类漂移」节、proj-overview v2 feature(进行中)、OD-8 / OD-23(文件-文件漂移既有治理)、[project-state-machine L0](design/project-state-machine/L0-vision-project-state-machine.md)「记忆机制缺口」风险条(遗忘机制推迟注记,2026-10-22)。
- **2026-12-11 双模冷热剥离与硬遗忘首检([ADR-0034](adr/0034-dual-modality-info-architecture-and-overview-v3.md) / [ADR-0036](adr/0036-governance-slimming-gate-and-engine-fences.md))**:① `TODO.md` 与 `OPEN-DECISIONS.md` 完成冷热物理剥离(已完成流水归 `STATUS-LOG.md`,已收口 OD 归 `OPEN-DECISIONS-ARCHIVE.md`);② 3 份移出提交级强阻断的内部旧 `en/` 译本按硬遗忘规程迁 `waste/en/`、写入 `waste.log` 六字段首批记录并完成状态机 `retire` 原语与断言⑥双向校验首次实战。

---

## OD-34 state-sqlite db 轨 dogfood 有效性——写介质信任锚实战验证待实证(双向门 · 2026-11-01 state-sqlite)

- **状态**:观察中
- **问题**:state-sqlite feature 把 SQLite 定位为写介质信任锚(CRUD 写路径经 db 受约束接口,state.json 由 db 机械导出;ADR-0029 裁决),其两个核心价值主张均无实战证据:①「机械断言对抗 AI 幻觉」——schema 约束(CHECK 枚举 / 主键唯一 / 外键)在真实会话中是否真拦下幻觉值,还是约束误拒制造摩擦;②「查询采用率」——当前 314 实体规模 JSON 直读无压力,SQL 查询能力是否会被真实使用(「大型项目启用」的用户预期待验证)。
- **来源**:[feature-state-sqlite L0-W00](questionnaires/archive/state-sqlite/feature-state-sqlite-L0-vision-w00.md) #15(采纳)+ 补充声明;[L0-W01](questionnaires/archive/state-sqlite/feature-state-sqlite-L0-vision-w01.md) 全 C 裁决(Q1 写介质信任锚 / Q6 回退预案)。
- **当前占位方案**:L0 验收标准内建幻觉注入演示(三条拒绝实证)+ db ↔ state.json 往返幂等(字节级),作为 dogfood 前置证据;ADR-0029 回退预案节在位(db 轨失效 → 写路径一次性切回 JSON 直编,db 降级只读投影,断言⑤保留)。
- **可逆性**:双向门(回退预案在位,写路径一次性切回)。
- **重访触发条件**:①实现落地后连续 2 次真实会话出现约束误拒(合法写入被挡);②导出器缺陷导致 state.json 损坏实锤;③落地后 ≥30 天查询能力零使用;④维护成本感知超预期(人反馈)。满足任一 → 触发 ADR-0029 回退预案评估。
- **关联**:ADR-0029(裁决载体,L1 收口)、OD-17(doctor-harness 使用率验证,同构先例)、OD-31(已收口;会话尾巴防线联动 hook 轨立项)。

---

## OD-35 design-Q 缺显式「终止本方向(kill)」出口(观察项 · 双向门 · 2026-11-07 external-benchmark)

- **状态**:open(观察,OD-28 模式——待第二次实锤再升格规格修订)
- **问题**:design-Q 层闸门为二态(有补充/无),逃生舱/挂账/暂不衔接等终止语义分散在多处;问卷流程中途人若发现整个 feature 不值得做,无显式「kill(终止本方向并留痕)」出口——沉没成本会推方向走到底。
- **来源**:external-benchmark W00 #B1 整包采纳;外部先例 = GitHub Spec Kit assess 扩展决策三值化(go/needs-clarification/kill),kill 亦为有效结果("Stopping with a documented reason is also a useful outcome",README 已核实)。
- **当前占位方案**:仅观察,不改 skill 规格;kill 语义与本仓「受挫死/自然死」死亡状态二分(CONTEXT 推进受挫谱系)同构,若升格应与谱系术语对齐而非引入新词。
- **可逆性**:双向门(纯记录,零结构改动)。
- **重访触发条件**:第二次实锤(问卷中途人想终止整个方向却无标准路径可走的具体事件)→ 升格 design-Q 规格修订批(层闸门/处理报告增 kill 路径)。
- **关联**:CONTEXT「推进受挫谱系」、OD-28(观察项模式先例)、[research-notes](design/external-benchmark/research-notes.md) A1 条。

---

## OD-36 方法论效果叙事的证据等级边界(双向门 · 2026-11-07 external-benchmark)

- **状态**:open
- **问题**:方法论收益主张目前以行为指标(取消率/全采率/影子一致率)+ 自评问卷支撑,无生产率级客观测量。外部硬数据:METR RCT(16 名资深开源维护者,2025-07,246 真实 issue)实测用 AI 的任务慢 19%,而开发者事前预期提速 24%、事后仍自估提速 20%——**人对 AI 工作流收益的主观评估与客观测量系统性反向**;自评+确认式问卷不能作为效果证明。
- **来源**:external-benchmark W00 #B4 整包采纳 + 影子双重边界注;METR(已核实;引用须带双重边界:①2026-02 官方更新提示结果过时(early-2025 模型)②场景为资深维护者×自己维护的成熟大库,与本仓绿地方法论工程不同向)。
- **当前占位方案**:复用本仓既有证据状态词制度(零新造机制),方法论效果叙事处注明证据等级——「行为指标 ≠ 生产率证明」;方法论文章(OD-4 母本)效果段落过本边界后再发。
- **可逆性**:双向门(文档层注记)。
- **重访触发条件**:①方法论文章写作时(OD-4)效果段落成稿;②出现客观测量机会(外部计时/对照任务);③效果主张被外部质疑。
- **关联**:OD-6(差异化待市场验证)、OD-4(文章母本)、OD-14(行为指标体系)、[research-notes](design/external-benchmark/research-notes.md) C5 条。
