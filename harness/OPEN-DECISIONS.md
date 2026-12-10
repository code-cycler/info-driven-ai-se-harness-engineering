# OPEN-DECISIONS — 待决事项

> 推迟的决策 + 重访触发条件。每条必填:**状态**(open / 观察中 / 已收口)/ 问题 / 推迟原因 / 当前占位方案 / 可逆性 / **重访触发条件**(具体信号,禁止「以后再说」)。
> 状态字段补齐:2026-09-26(grill-proj-overview-v2 W01 Q4 修复——29 条存量补齐;此后各 skill 写/改 OD 时状态必填并随裁决同步)。
> 首次创建:2026-07-28,建仓前 grill-questionnaire 压测产出。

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

## OD-5(已完成)ADR / OD 落地

- **状态**:已收口
- 本批 ADR-0001 / 0002 / 0003 + 本 OD 已随建仓落地到本仓库(2026-07-28)。原「迁移」待决项关闭。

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

## OD-8 skill 引擎副本的开源呈现(已决)

- **状态**:已收口
- **问题**:QUESTIONNAIRE-FORMAT / PROCESSING-RULES 在三问卷 skill(design-Q / grill-Q / retro-Q)各持一份,均自标「design-Q 引擎复用件」;diff 证实 design-Q 与 grill-Q 的引擎文件**已漂移**——方法论 §11 第 17 条「引擎漂移」的活体证据。
- **决策**:保留三份现状 + DESIGN.md 声明漂移关系。不统一、不抽共享文件。
- **理由**:忠实呈现现状;统一 / 抽取需改 skill 内部组织,成本不在价值主线。版权作者原创,MIT 化无障碍。
- **可逆性**:双向门——不立 ADR(难逆转性不足)。
- **重访触发条件**:漂移引发困惑 / issue;或 design-Q 引擎升级后评估同步另两份。
- **2026-08-03 重访触发①命中**:design-Q 引擎升级(预勾开关化 + 选项排序统一,OD-14 修订),已按重访条件评估并**同步四份副本**(design-Q / grill-Q / retro-Q / action-Q 的 QUESTIONNAIRE-FORMAT / PROCESSING-RULES 统一;SKILL.md 仅 design-Q 需同步);漂移记录已更新至各 DESIGN.md「引擎同步记录(2026-08-03)」节。
- **2026-08-19 范围扩展(grill-Q skill-family W01 Q2-C)**:grill 与 grill-with-docs 的「提问方法论」(How to ask questions / 逃生舱 / de-risk 协议,约 60 行)为四份问卷引擎之外的**第 5 份隐性副本**(两 skill 各持一份,近乎逐字同构)——纳入本条漂移治理:修订任一 skill 的提问方法论时同步核对另一方,漂移声明写各自 DESIGN.md。同轮压测否决「grill 被 grill-with-docs 模式开关吸收」合并提案,[OD-12](#od-12已决grill通用零留痕的处置) 维持。
- **2026-08-20 载体迁移注记([ADR-0024](adr/0024-governance-history-split-dual-form.md),执行待 P1)**:各 skill 漂移/分叉声明的载体从 DESIGN.md 抽出为独立 **FORK-NOTES.md(双侧逐字节一致)**,全局侧可见性由「不可见(DESIGN.md 不进全局)」改善为「可见」;漂移记录历史部分迁各 skill CHANGELOG.md(仅项目侧)。

---

## OD-9(已决)仓库名

- **状态**:已收口
- **决策**:仓库名 = `info-driven-ai-se-harness-engineering`,体现双支柱(信息驱动 × AI + 软件工程 = 驾驭工程)。
- **可逆性**:双向门(GitHub rename 重定向)。
- **重访触发条件**:若品牌调整。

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

## OD-11(已决)第 4 份问卷引擎副本的分叉治理

- **状态**:已收口
- **问题**:新「行动前细节确认」skill(命名待定,倾向 `action-questionnaire`)复用 design-Q 引擎 = 第 4 份副本;自带两个**有意**分叉(小波阈值 ≤2→4;preview 更名/改义为「细节确认清单 confirm-list」)。是否触发 OD-8 重议?
- **决策**(2026-07-30,grill-Q W01 Q6=A):**不触发重议**。第 4 份从 design-Q **canonical** 引擎复制(含 W00 preview 节——grill-Q / retro-Q 副本无此节,diff 实证),副本头部自标「design-Q 引擎复用件」,新 skill 的 DESIGN.md 声明有意分叉清单。
- **理由**:符合 OD-8 治理框架(保留现状 + 声明漂移);有意分叉写明出处,比既有三份的意外漂移更可控。
- **可逆性**:双向门(副本未分发前可改;分叉参数本身是数字/措辞)。
- **重访触发条件**:① design-Q 引擎升级时**四份**(非三份)一并评估;② 分叉引发使用者困惑 / issue。

---

## OD-12(已决)grill(通用零留痕)的处置

- **状态**:已收口
- **问题**:「合并单点深钻族」框架作废后(grill-merge-grill-family-w01,2026-07-31 用户裁决),grill 的保留 / 废弃 / 归档悬置。
- **决策**(2026-08-19,grill-with-docs grill-skills 深钻 E,重访触发①命中后借本次压测执行重估):**保留**。理由:① 2×2 生态位矩阵(通用/绑库 × 单点/批量)中 grill 唯一占据「通用×单点」格子(不绑代码库、依赖链深、需即时反馈的深钻,如非项目计划 / 纯逻辑推演)——其余三角分别由 grill-Q 纯逻辑模式 / grill-Q 默认模式 / grill-with-docs 覆盖,废弃 = 格子空置;② 维护成本近零(与 grill-with-docs 共享提问方法论);③ 零留痕是 2026-07-24 用户裁决的设计特性,非缺陷。
- **结构注记**:原触发②「连续 3 个月零使用」在体系层**不可验证**——grill 零留痕 = 无使用记录,该触发永无法从体系内证伪;使用监督降为**作者自省**,体系不设不可验证的假触发器(形式主义装置)。
- **可逆性**:双向门(文件可恢复;触发词习惯影响面 = 作者本人)。
- **重访触发条件**(收窄):① 再次出现 grill / grill-Q 触发词混淆实例;② 作者主动重估(自省使用率后)。
- **2026-08-19 重访触发②命中 → 翻转为「退役准备 / 观察期」**:作者当日主动重估「看不到 grill 存在的意义」(retro skill-family W01 Q6 勾「grill 触发词易混淆」可退役 + 后续明示),推翻上面「保留」裁决的生态位理由①——「通用×单点」格子改由 **grill-with-docs 新增的「通用模式」**承载(不绑库 + 零留痕,行为等价;2026-08-19 落地)。**处置 = 观察期,非立即删除**:grill 标「观察期/待退役」横幅引导触发转向,with-docs 通用模式经真实使用验证能承载后,grill 退役(移 `waste/`,遵原始信息不丢失)。与同日 W01 Q2-C(否「with-docs 加通用模式」)的关系:那次为简化家族而加模式被否(当时 grill 生态位仍认有价值),这次为退役 grill 而加模式是承载前提——目的不同,不矛盾;本质是把「格子价值」从「独立 skill」降级为「with-docs 的一个模式」。
- **观察期重访触发**(2026-08-19):① with-docs 通用模式经 ≥1 次真实通用问题使用验证能承载(人确认体验等价)→ grill 退役;② 通用模式实证不足(漏通用场景 / 体验劣于独立 grill)→ 回退,grill 恢复正式地位;③ 观察期超 60 天无通用问题使用实例 → 按「低频但有价值 vs 机制无效」裁决(grill 零留痕 = 无使用记录,沿用作者自省,不设不可验证假触发器)。
- **可逆性**:双向门(观察期 grill 未删,通用模式为新增开关;回退 = 摘横幅 + 删模式节)。
- **观察期首次真实使用(2026-08-19,通用模式规格深钻)**:用户以 grill-with-docs 通用模式深钻「通用模式适用情景 + 信息缺失兜底」——本身即通用模式承载的元问题(不绑代码库、单点、需即时反馈)。产出三条规格精确化并回灌:① 可操作判别(适用三情景 + 反边界);② 误判兜底两道都设(入口确认 + 中途切回);③ 零留痕边界(AI 提议 + 人拍板,替代原 grill「仅用户明确要求才写」的被动式)。本次使用证明通用模式可承载「方法论元问题」类通用场景;但样本 = 1 且为元问题,**是否覆盖 grill 原全部通用场景(如跨项目决策 / 纯逻辑推演)仍待更多实例**——观察期重访触发①的「≥1 次真实验证」部分命中,暂不据此单独判 grill 可退役。
- **✅ 观察期终止 → 正式退役(2026-08-19 同日,用户显式裁决)**:用户裁决「移除 grill——本 skill 本来就派生自 mattpocock 的 grill-with-docs(https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs),适用场景少」。**执行**:grill 归 `waste/skills/grill/`(双侧,原始信息不丢失,可回退)+ waste.log 记录;生态位(通用×单点)由 grill-with-docs 通用模式正式承接;全仓活文档同步(CLAUDE.md / README / CONTEXT / 方法论 §3.3.1·§4.3 / 哲学 §3.1·§五 版本内修订),历史叙述与 archive 原貌不改;家族由 9 收为 8。**同源的实证佐证**:diff 证实 grill 与 grill-with-docs 提问方法论高度同构(措辞级差异、结构一致),派生关系成立。注:退役未走「观察期 ≥1 次跨项目/纯逻辑实证」完整触发——用户以「派生同源 + 适用场景少」直接裁决提前终止观察期,属作者主动重估权(触发②的延伸),记录备查;若后续发现通用模式承载不足,从 `waste/skills/grill/` 恢复即可。

---

## OD-13(已决)AI 双轨对照 pilot 立项(影子 + 冠军挑战者)

- **状态**:已收口
- **问题**:「AI 建议 90% 都对,但只有 10% 是重要决策,人生产力未完全解放;给 AI 全部决策权又怕解空间不含正确解法」——是否新增「AI 全权自治」skill,在合适决策节点双分支(AI 全权 vs 人主导)比对复盘?对应系统工程/运筹学现成模型:shadow mode + champion-challenger。
- **决策**(2026-08-01,grill-Q ai-autonomy W01 压测;**W02 补正**):**立项,但暂不入 skill 家族**(家族仍 7 个,CLAUDE.md「7 个核心 skill」表述不动;2026-08-03 修订:家族已随 action-Q 入库更新为 8 个,canonical 同步完成——「表述不动」指不因 shadow 而改,本裁决「shadow 不入家族」不变),dogfood 先行。要点:
  - 执行形态:**先影子后真实**(W02 Q1);**影子 = 自动 dogfood,常态化运行,不设 N 限制**(W02 Q1 自定义——影子每次任务都跑,持续积累比对数据);真实执行按需升级,升级判据 = 影子数据支持时;subagent 判断仅用于影子 / 冠军挑战者双轨模式,常规模式保留人的决策权
  - 权限底线:保留 delegate 禁区 + **发布 / 付费 / 对外传播 / 删除数据四类永不自动执行**;**delegate 多模式已定**(W02 Q3):delegation.md 新增 `mode: full` 开关,开启时白名单语义反转为「未列禁区即默认可执行」,底线与留痕(delegation-log)不变
  - **delegate 新纪律条款候选**(W02 Q4 采纳):「AI 先实测(只读)可自主;实测后的决策归类仍交人,或归入全权模式排除集」——解决「AI 先实测再判定」与「AI 无自分类权」的张力,条款落地待修订授权
  - 验收:事前定 DoD / 端到端测试(复用 long-running passes 机制)+ **N≥3 次试跑(真实执行阶段)** + 差异项人仲裁;「错了」不由 AI 自评
  - 过程信息:降级为「决策点级留痕」(参照 delegation-log 只增不改);日志落宿主项目 `.claude/` 或 `~/scratch/`,**不进公开仓库**;脱敏做隐藏绝对路径
  - pilot 落点:`~/code/DOGFOOD/`
- **首轮 dogfood 数据(2026-08-03 用户反馈,载体 = DOGFOOD 沙盒 shapez-game-test)**:
  - 跑通:delegation.md `mode: full` + 23 条自主决策留痕 + 影子审计区 + dogfood 报告 v1 + 差异报告 v1;
  - 关键实证:**「AI 自评可玩(27 测试全绿 + Playwright 通关)≠ 人类实际可玩」**——差异报告 #7「关卡可解性测试由关卡作者自己构造(自证清白)」风险被实证,用户体验 =「不如人意、没法玩」;
  - 原因判断(能力差异项):AI 分支缺失信息与视觉能力、无法实时监测;
  - **价值定位调整**:「快速设计模板与 demo 生成」为主要产出价值(预期从「产出可玩游戏」调整为「模板 / demo 级产物 + 快速试错」);
  - **升级仲裁(2026-08-03 用户裁决):升级真实执行条件化**——人类实际试玩通过才升级,不无条件下发;
  - 脱敏:本仓库记录中绝对路径隐藏为 `~`,允许相对路径引用(DOGFOOD 沙盒子项目名可写)。
- **可逆性**:双向门(不入家族、试点可撤、命名未定(Q14 选 C))
- **重访触发条件**:① 影子自动 dogfood 数据持续积累——首轮已出(2026-08-03),价值定位已调;下一节点 = 人类试玩验收通过后的真实执行决策,或 30 天无新价值产出;② 决定是否家族化(新增为家族成员,现家族 8 个)或废弃;③ delegate `mode: full` 首次真实执行后,按 delegation-log 汇总回顾。

---

## OD-14(已决)design-Q 问卷默认勾选试点(预授权机制)

- **状态**:已收口
- **问题**:问卷默认勾选推荐选项,是否违背铁律「AI 不替人决策」?「决策效率低」的解决方向。
- **决策**(2026-08-01,grill-Q ai-autonomy W01 压测):定性为**预授权机制**(pre-authorization,等同 delegate 白名单语义——推荐仍是推荐,人保留否决权),配套四条边界:
  1. **单向门题(发布 / 删除 / 花钱 / 脱敏)永不默认勾选,强制必答**;
  2. **选项排序对抗默认效应**:非推荐选项在前 → 逃生舱倒数第二 → 推荐放最后(利用线性阅读,用户自定义方案);
  3. **设防指标**:处理报告必带「用户取消默认率」+ 落盘前显式确认点 + 连续 N 波零取消则警告并回退默认(N=3 暂定,双向门参数);
  4. **只改 design-Q canonical 试点**;grill-Q / retro-Q / action-Q 四份副本同步评估留 OD-8 重访时一并做(压测类问卷默认勾选削弱对抗性,不同改);
  5. **问题级排序**(W02 Q2,用户裁决,否决「放最后」):「缺少信息 / 无法实测」的题放整份问卷**最前**——最早暴露信息缺口、用户精力最好时处理。「无法实测」判据(用户定义):① agent 能力(工具 / 脚本 / bash 命令)实测无结果;② 实测后无有效结论。
- **2026-08-03 修订(预勾开关化,用户裁决,action-Q 确认清单 confirm-pregou-switch-w00 全确认)**:
  1. **预勾选 = opt-in 开关,默认关**——仅当用户启动 skill 时明确说「预勾选」才预勾推荐选项;未启用时全部 `[ ]`;边界①保留(开关开启时单向门题仍不预勾);
  2. **选项排序(边界②)= 默认行为,不依赖开关**;
  3. **设防(边界③)= 开关开启时适用**(「预勾设防」节:取消率 / 落盘前确认点 / 3 波零取消警告);
  4. **边界④修订:四份副本同步**——design-Q / grill-Q / retro-Q / action-Q 的 QUESTIONNAIRE-FORMAT / PROCESSING-RULES 已统一(OD-8 重访触发①命中,各 DESIGN.md 已声明;SKILL.md 仅 design-Q 含预勾描述,已同步);
  5. 问题级排序(边界⑤)仅 design-Q 保留,四份不同步(用户确认);
  6. 首轮「想当然」风险(2026-08-03 记录)的收紧落地 = 本次开关化(比预案「高风险题不预勾」更彻底)。
- **首轮 dogfood 数据(2026-08-03 用户反馈,载体 = DOGFOOD 沙盒 shapez-game-human-decision 的 hld / lld W00)**:
  - **减少判断负担 ✓**(用户确认);
  - **「想当然」风险信号出现**:后续问题与修复疑似与预勾选全采纳、未细看推荐理由相关——典型设防场景 =「取消默认率 = 0 + 后续返工」,与设防机制(取消率指标 / 3 波零取消警告)直接对接;
  - 用户未提供具体事例(确认清单第 8 条勾选 = 不再深究细节),风险以信号形式记录;
  - vision W00 在预勾改动(2026-08-01)之前,不属试点数据。
- **可逆性**:双向门(试点可回退,选项排序/参数均为可改数字与措辞)。
- **重访触发条件**:① 试点对比数据出炉(处理时长 / 取消默认率 / 落盘返工率 / 主观疲劳)——首轮已出(2026-08-03),决定保留或回退;若「想当然」信号再现(取消率 = 0 且返工)→ 收紧(在单向门豁免之外增「高风险题不预勾」);② OD-8 重访触发时评估四份副本同步。
- **第三轮修订(2026-11-05,decision-unburden,ADR-0032 承载摇摆史)**:预勾**翻转**——opt-in 默认关 → **默认开**(用户启动 skill 说「不预勾」可关);动机 = 全采率 100% 三 feature 实证低信息增量 + Felt 2012 逐次确认盖章机制;边界①(单向门永不预勾)与三设防全保留。**新设防指标**:批量区挑出率并入取消率统计口径(橡皮图章防线从逐题级扩展整包级)+ 影子一致率(第二意见 diff,F078)。**重访触发增补**:design-Q 试点两 feature 后回评——取消率/挑出率/影子一致率/疲劳对比四指标 + 影子 token 成本收益(一致率持续 ≈100% 且零新论点时评估降频);retro-Q/action-Q 副本同步随本回评一并裁决(F075 已挂待同步注记)。
- **试点一数据(2026-11-07,external-benchmark W00,翻转后首个真实运转)**:① 影子一致率 8/13 ≈ 62%(分歧 5 = 1 例抓出出题默认与 OD-29 既有裁决冲突 + 2 例判据完备性补强 + 1 例前提披露 + 1 例价值分歧)——**影子有效性首证**(独立评审发现主会话盲点,影子卷 W00 形态运转正常);② **橡皮图章活实例**:主清单 #A1–#A3 预勾保留但补充声明「A1 到 A4 我不知道在讲什么,描述太模糊」——勾选状态与人明示冲突,按声明优先处置为「未实质决策」转大白话重呈现(预勾默认开 + 出题可读性不足 = 风险兑现路径实锤);③ 批量区(紧凑表格形态)整包勾有效且未被质疑——**同文件内表格优于长段落**的可读性归因线索(注记 OD-32);④ 主清单实质采纳率暂 0/4(待人重呈现),挑出率 0/9。**B5 维度增补(#B5 整包采纳)**:异模型影子 = 条件触发项(影子与主卷一致率异常高时才试,平时仅记录一致率);前提披露——影子 brief 与主卷同源(同一调研档案+同一出题 AI),独立性弱于 verifier 标准(异模型/异 brief/确定性检查)设想的独立第二意见,回评纳入此因素。**A4 终裁(2026-11-07 重呈现面板)**:案一(回评观察,不立即加门槛)——抽样式认知门槛留待回评数据显示橡皮图章信号再议;主清单重呈现后 A1/A2/A3 采纳、A4 案一,主清单实质采纳 4/4。
- **试点二数据(2026-11-07,global-agents-language W00,翻转后第二个真实运转)**:影子一致率 8/13 ≈ 62%(3 条框架新论点采纳并入),18/18 全采零取消(主清单 11 + 批量区 7)。
- **正式回评结论(2026-11-20,questionnaire-readability W00 A5 + 小波直问)**:① **retro-Q 同步**预勾默认开 + 预勾设防三条随动 + **接入影子机制**(按新时序版,见下);② action-Q 只同步共享修订(出题文风三规则/自包含原则/解析两条),confirm-list 维持不预勾(OD-11 边界,确认式语义预勾 = AI 自我盖章);grill-Q 只同步共享修订,预勾维持不勾(有意分叉,压测场景防默认值殖民);③ 决策分级四级标签不强推进 retro/action(两家无 W00、形态不同,随批适配评估);④ **影子推广面 = 只推广 retro-Q**(形态最接近/复盘常涉范式裁决/频率低成本可控);grill/action 挂本 OD 观察项,等 design-Q 影子数据(含并行时序实效)再积累几波后一并裁(用户 2026-11-20 裁决「4 + grill action 留观察项」);⑤ **影子时序修订**:F078 串行时序(影子答完、分歧表附卷后才交付人)废止 → **并行 + 硬时限**(问卷生成立即交付并标「影子进行中」,分身后台跑;分歧表硬时限 = 落盘前确认点必达,人已作答而未到则落盘前等人先看;仍后到列复核项不强制重答)——用户 retro 提议 + 影子第三方案,retro-Q 接入即按新版。
- **预勾设防第 3 条警告触发(2026-11-20)**:连续三波全采纳零取消(external-benchmark 重呈现后 4/4 + 批量区 9/9;global-agents-language 18/18;questionnaire-readability 5/5 + 批量区 7/7)。第三波有实质阅读证据(补充声明格式反馈「问答区表格观感不佳,不如分段」在案),疲劳顺勾证据不足,暂不回退;下波起再零取消 → 建议关闭预勾一轮对照。
- **2026-12-08 补注(cross-host-meta-methodology P4c/L0-L2 实证)**:`design-Q` 与 `retro-Q` 引擎落地尾部「增量采纳区」+「整体遗漏盲点」(全部默认 `[ ]` 不预勾)及 3 级解析优先级(自定义 > 主区默认+无冲突采影子 > 显式冲突问人,🔴 单向门必高亮复核),并在 `retro-Q`/`grill-Q`/`action-Q` 三家 `FORK-NOTES.md` 对齐差异边界;cross-host-meta-methodology `L0-W01`(不预勾对照轮 4/6 采纳★,推荐率 67% 打破连续零取消惯性)、`L1-W00` 与 `L2-W00` 三轮完成影子新机制首检与一致率实采(L0-W00 影子一致率 5/18 ≈ 28%,L1/L2 增量改采影子各 9/9)。
- **2026-12-11 压测沉淀与授权裁决(readability-engine W01 Q5-D/Q7-D)**:① **观察项触发条件补齐(Q7-D)**:修正「action-Q 无载体」论据(`W01+` 正式题波存在),明确转入条件 = `action-Q` 首次正式产出 `W01+` 问卷即重议接入影子评审,`grill-Q` 下次真实压测带跑一次影子试跑采样实证;② **防自指日落落地(Q5-D)**:人批授权将 `retro-Q` 预勾默认开「运行 3 次复盘后强制再评」日落条款与「下波零取消强制关预勾一轮对照」由建议升格为必做条款写入引擎。

---

## OD-15(已完成)doctor-for-harness skill——harness 演进治理

- **状态**:已收口
- **问题**:harness 文件管理规格(ADR-0011 硬编码 + 各 SKILL.md 落盘路径)是**静态平铺**设计(design/ + questionnaires/ + adr/ 三件,文件前缀区分),未覆盖:
  - **层次化**:design/ 无 feature 聚合目录(现状 repo/、skill-spec-revamp/ 子目录 vs VISION.md/hld_v2.md 裸放混用,规格未定义何时建目录);
  - **子项目边界**:多子项目仓库的 harness 归属判据缺失;
  - **演进治理**:目录结构 / 命名规范 / 归档组织随项目生命周期进化,现无专门机制处理「迁移 + 规范 + 校验」。
  - 压测来源:[grill-harness-file-mgmt-w01](questionnaires/archive/harness-file-mgmt/grill-harness-file-mgmt-w01.md)(2026-08-08,14 题全认/委托)。
- **落地(2026-08-08)**:doctor-for-harness 设计(design-Q 套件 + ADR-0012/0013)+ 实现(F017–F020,commit c6293fc/5a0221a/7fe5bc0)+ 入库家族第 9 个;HARNESS-RULES 权威化 + 校验脚本 harness-check.py + 归档子目录化(41 份)。原「推迟原因」与「预期职责」均已兑现。
- **可逆性**:双向门(skill 未分发前可改)。
- **重访触发条件**:① harness 再发生迁移时,校验规则先行;② 与 OD-10(skill 分发洁净)一并评估;③ 见 OD-17(使用率验证)。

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
- **重访触发条件**:① AI 生码占项目代码比例显著上升(如 > 50%);② 出现「人审通过但生产事故」实例(手工 V&V 失效信号);③ 形式化工具链对个人开发者变友好(低成本可用)。满足任一 → 评估补形式化 V&V(覆盖矩阵 / 质保度量 / model checking)。

## OD-20 核心文档分层深度——完整 Level 1/2/3 还是最小治理切片(双向门)

- **状态**:观察中
- **问题**:grill-Q philosophy-v5 W04 中,Q1 选择「完整照搬 Level 1/2/3」;Q10 又选择「A+B+D 的最小切片,不复制完整 Level 1/2/3」。两题分别代表结构性重构与成本受控的最小治理,不能静默合并为一个结论。
- **来源**:[grill-philosophy-v5-w04](questionnaires/archive/philosophy-v5/grill-philosophy-v5-w04.md) Q1/Q10(2026-08-13)。
- **当前占位方案**:不移动或重命名现有三块文件;先按 [ADR-0016](adr/0016-method-claim-assurance-contract.md) 建立核心主张的最小验证/变更合同,完整 Level 1/2/3 是否成立待单独裁决。
- **审计证据(2026-08-14,grill-Q methodology-improvement W01 Q4-B)**:三文件内容审计完成([methodology-audit_v1](design/methodology-audit_v1.md))——语义冲突极少(1 处已修),主体是「重复但措辞一致」;但**同步漂移已实证**(v5/v7 重编号后 15+ 处链接文字未同步),痛点定性 = 「单点事实多处双写导致同步漂移」。重访触发①(「living 文档冲突」)按字面未命中;双写同步成本证据是否足以升级为分层重组,留 design-Q 裁决(与 feature-designq-digital-levels 层间裁决同源)。若维持最小切片:B3(§六 与全局 CLAUDE.md 逐字双写)/ C5(偏差治理五处)/ C7(证据前置四处)优先收敛。**审计方法增量(2026-08-18,grill-Q first-principles W01 Q7 裁决)**:下次审计 DoD 增加**反向引用扫描**——反查 CONTEXT / CLAUDE.md / README 对 canonical 的章节编号引用(audit_v1 与升版脚本均为正向审计,不反查「谁引用了 canonical」,实测漏网:CONTEXT「§四」旧编号残留、CLAUDE.md 协作图缺 dogfood 节点等三处)。
- **可逆性**:双向门。先做最小治理切片不会阻止后续增加规范层/证据层;全面重构则会带来较高迁移与同步成本。
- **重访触发条件**:① 三文件内容审计完成后仍有同一核心规则在两个以上 living 文档冲突;② 首批 6–10 条方法不变量和验证卡试运行后,读者仍无法判断唯一权威;③ 新增核心主张变更需要同步的文件数量持续超过当前可维护范围。满足任一 → 重新比较完整分层与最小切片。

## OD-21(已决·双向门) 哲学 / 方法论双文件治理焦点——实操文件是否退出结构性演进

- **状态**:已收口
- **问题**:W01 补充声明指出当前哲学、方法论、实操三文件结构过于冗杂,提出「收窄到哲学与方法论,让两者各自演进又相互挑战」。该表述可能指 canonical 治理焦点收窄,也可能指物理合并或移除实操文件;两者迁移成本与边界完全不同,不能静默合并。
- **来源**:[grill-philosophy-v6-w01](questionnaires/archive/philosophy-v6/grill-philosophy-v6-w01.md) 补充声明(2026-08-14)。
- **推迟原因**:尚未明确「收窄」是治理范围变化还是文件结构变化,也未定义两份 canonical 文件如何相互挑战、实操内容由谁承载、版本与发布门如何变化。
- **用户裁决(2026-08-14,W02 Q10)**:采用「哲学 + 方法论」作为 canonical 对等双文件;两者各自独立版本演进,每次一方 canonical 修订都要求另一方做交叉审查或 grill-Q 一致性检查。`practical_v1.md` 保留为非 canonical 操作指南,不因本裁决删除或物理合并。
- **当前占位方案**:按 [ADR-0018](adr/0018-canonical-dual-challenge-governance.md) 执行双文件治理焦点;最小交叉审查字段已落在 ADR-0018 与 [治理最小切片](design/methodology-governance/LLD.md),首轮真实案例证据与触发门校准仍待 dogfood / retro。
- **可逆性**:双向门。只收窄 canonical 审查范围可回退;物理合并 / 移除实操文件会改变引用、维护边界与历史解释,迁移成本更高。
- **重访触发条件**:① W02 明确双文件治理契约后;② 三文件内容审计发现实操与方法论职责重复;③ 实操非 canonical 的轻量修订仍持续反向污染两个 canonical 文件;④ 用户明确要求物理合并、移除或重新分层。

## OD-22 skill 生态位与命名路由表(双向门)

- **状态**:观察中
- **问题**:九个 skill 的职责已有局部分工,但 `grill`、`grill-with-docs`、`grill-questionnaire` 以及两类问卷入口仍可能仅凭名称误触发;当前没有唯一权威的输入、输出、决策权、禁止越界和交接条件路由表。
- **来源**:[grill-philosophy-v7-w02](questionnaires/archive/philosophy-v7/grill-philosophy-v7-w02.md) Q1/Q3。Q3 选择逃生舱,按降风险协议暂采推荐方案。
- **推迟原因**:尚无重复误触发或真实交接失败样本;立即重命名会破坏历史触发词、引用与使用习惯,迁移成本高于当前证据支持的收益。
- **当前占位方案**:保留现有名称;唯一权威路由表和九个 skill 的最小生态位卡已落在 [methodology_v5 §3.3.1](../docs/methodology/methodology_v5.md#331-skill-生态位路由与跨-skill-最小契约v7-w02),覆盖输入、输出、决策权、禁止越界和交接条件。真实案例验证与重复误触发证据仍待积累,在此之前不重命名。
- **可逆性**:双向门。路由表是可逆的补偿层;重命名仍保留为后手。
- **重访触发条件**:三个月内出现两个独立误触发;一次误触发导致错误产物或不可逆动作;路由表显示同一职责仍有未解决的双重权威;或真实 dogfood 证明生态位卡不能产生可追溯交接。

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

## OD-24 skill 双副本实验策略——全局实验 / 项目 backup / DOGFOOD 实测(双向门)

- **状态**:已收口
- **问题**:design-Q 数字层级改造(grill-Q methodology-improvement W01 Q3-A)等结构性 skill 改造不宜直接改本项目稳定版;用户裁决实验场策略为「本项目 skills/ 作 backup、全局 `~/.claude/skills/` 作实验、同级 DOGFOOD 项目下作 dogfood 实测」(W01 补充声明,2026-08-14)。该策略使双副本从「重建一致(2026-08-07,仅脱敏差)」转为**有意分叉**,漂移风险需显式治理。
- **推迟原因**:分叉期间两副本职责与回灌时机随实验演进,无法一次定死;回灌合并条件依赖 DOGFOOD 实测证据。
- **当前占位方案**:全局 = 实验版(结构性改造优先落此);本项目 skills/ = backup 稳定基线(分发面);DOGFOOD 项目 = 实测场(与 OD-13 pilot 落点同域)。实验验证通过 → 回灌项目版并恢复一致;实验失败 → 全局回滚到项目版。
- **压测修订(2026-08-14,grill-designq-digital-levels-design W01 Q2-C/Q6-A)**:① 实测**双向漂移**(long-running 项目版领先;doctor HARNESS-RULES 全局版领先 3 处 2026-08-14 增补;design-Q FORMAT 全局版领先 1 处)——「全局=实验/项目=稳定 backup」单向假设修正为「**双向漂移,任一侧领先时先同步再实验**」:改造前先全局⇄项目双向同步达成一致起点;② **实验期约束三条**:实验窗口内避免在其他项目发起三 skill 的正式流程(非正式使用自担);实验期发现 bug 优先修复而非回滚(除非破坏性);DOGFOOD 完成即回灌收口,窗口目标 ≤ 2 周。
- **可逆性**:双向门(实验分支可回滚合并)。
- **重访触发条件**:① DOGFOOD 实测通过,触发回灌合并;② 实验期双副本漂移引发实际困惑/误用(用户反馈);③ 改造放弃,全局恢复与项目一致;④ 分叉持续超过 60 天未回灌(长期分叉 = 无主版本信号);⑤ 实验窗口超 2 周未收口。满足任一 → 重估实验策略或执行合并。
- **✅ 本轮已收口(2026-08-17,commit a9086be)**:层级制改造完成回灌(F027–F034 全绿;DOGFOOD 案例 1 + 存量套迁移演练验收,案例 2 用户裁决跳过留痕);窗口耗时 3 天(≤ 2 周目标内);双向漂移实证已并入经验(先同步再实验)。**策略保留供后续结构性 skill 改造复用**,触发条件对下轮实验继续有效。
- **2026-08-20 语义扩展([ADR-0024](adr/0024-governance-history-split-dual-form.md),2026-08-20 设计裁决,执行待 P0–P4)**:「有意分叉」从**实验期临时态**升为**常态性形态分工**——全局侧 = 分发洁净形态(开箱即用,无演进历史),项目侧 = 车间完整形态;同步语义由「双侧逐字节一致」改为「规则本体(SKILL.md/引擎/FORK-NOTES)一致 + 历史层(CHANGELOG)仅项目侧」(sync-check 类规则,EXCEPTIONS 清空)。本条「先同步再实验」原则在常态分工下仍适用(实验仍从一致起点出发)。
- **关联**:[OD-8](#od-8-skill-引擎副本的开源呈现已决)(引擎副本漂移先例)、[OD-13](#od-13已决ai-双轨对照-pilot-立项影子--冠军挑战者)(DOGFOOD 落点)、TODO「design-Q 数字层级改造」块、[HLD §6](design/designq-digital-levels/HLD.md)。

## OD-25 本仓库治理文件布局 vs HARNESS-RULES 第六节(双向门)

- **状态**:已收口(2026-12-08,cross-host-meta-methodology P2)
- **问题**:HARNESS-RULES 第六节(2026-08-14 裁决)规定「项目已建 `harness/` 的:OPEN-DECISIONS.md / TODO.md / CONTEXT.md 归 `harness/` 根」;而本仓库自身为 OPEN-DECISIONS / CONTEXT 在 `docs/`、TODO 在仓库根——方法论生产车间自身布局与自家权威规则冲突。根源是时间序:ADR-0011(2026-08-07)「CONTEXT/OPEN-DECISIONS/TODO 为项目固有文件,路径不动」早于 §6 裁决(2026-08-14),后者未对本仓库存量布局作处置。
- **推迟原因**:迁移涉及全库引用断链修复(README/CLAUDE.md/ADR/归档问卷 living 引用),是 doctor-harness MIGRATION-FLOW 的完整一轮,不宜在 README 压测轮顺手做;且本仓库作为规则制定者,「自迁示范」还是「生产车间豁免」是定位判断,需单独裁决。
- **当前占位方案**:维持现状布局(README「仓库结构」段如实描述);规则 §6 对新建宿主项目照常生效。
- **可逆性**:双向门(纯文件移动 + 引用修复,可回迁)。
- **重访触发条件**:① 下次大规模 harness 治理/迁移轮次时一并执行 MIGRATION-FLOW;② 外部采用者对本仓库布局与 §6 不一致提出困惑;③ doctor-harness 校验脚本将 §6 纳入检查导致本仓库报违规。满足任一 → 裁决「自迁示范 vs 豁免注记」并执行。
- **关联**:[HARNESS-RULES 第六节](../skills/doctor-harness/HARNESS-RULES.md)、[ADR-0011](adr/0011-abandon-plan-r-hardcode-harness.md)(「路径不动」原裁决)、[MIGRATION-FLOW](../skills/doctor-harness/MIGRATION-FLOW.md)。
- **✅ 收口(2026-12-08,cross-host-meta-methodology P2)**:触发 ①③ 命中([L1-contract-cross-host-meta-methodology](design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) / [ADR-0033](adr/0033-cross-host-meta-methodology-architecture.md))——裁决「自迁示范」,单原子迁移已执行:`docs/{CONTEXT,OPEN-DECISIONS}.md` → `harness/` 与 `en/docs/{CONTEXT,OPEN-DECISIONS}.md` → `en/harness/`,同步合并 `CLAUDE.md` 正文至唯一实体治理主锚 `AGENTS.md`(前者保留 ≤5 行 `@AGENTS.md` + 显式降级读取指引薄指针),并完成正典、活文档、全仓 `en/` 头部 Translation Notice 与状态机/校验脚本相对链接机械修复(并在根 [CHANGELOG](../CHANGELOG.md) 与 [README](../README.md) 显式公告迁移)。**边界豁免**:[harness/questionnaires/archive/](questionnaires/archive/) 下历史已用归档问卷保持只读历史事实、不改历史路径(见 [HARNESS-RULES](../skills/doctor-harness/HARNESS-RULES.md) 第十节)。

## OD-26 grill-Q 问卷质量数据管道形态——处理报告内嵌 vs 独立台账(双向门 · provisional)

- **状态**:观察中
- **问题**:grill-Q 题级质量信号(❌ 跑偏率 / 🤔 逃生舱率 / ✍️ 自定义率 + 跑偏题归因)的汇聚形态:内嵌处理报告「质量信号节」,还是 harness/ 下立独立质量台账?
- **来源**:2026-08-19 grill-with-docs「grill 家族边界与跑偏治理」深钻 Branch D(用户触发逃生舱 → 降风险协议 step 1 判双向门 → 采用推荐项最小切片 + provisional 留痕)。
- **推迟原因**:两种形态的收益差取决于真实跨波聚合频率,本仓库无实例数据;独立台账与「不立事前门槛」(grill-skill-family W01 Q6-B)、「不设全局判据」(W01 Q9-C)两裁决有张力,需实例证成。
- **当前占位方案(provisional)**:处理报告内嵌「质量信号节」+ 归档问卷尾部留痕 + retro 跨波聚合 + 同类归因 ≥2 次走 [ADR-0023](adr/0023-skill-md-layered-slimming.md) 升格;**不立独立台账**。
- **可逆性**:双向门(均为文档/格式层变更,git 可回退;台账是纯加法,随时可补)。
- **重访触发条件**:① retro 聚合归因时出现「归因散落难聚合」实例 ≥1;② 同类跑偏 ≥2 次但 retro 未发现(回路失效信号);③ grill-Q 波次频率上升使人工聚合不可行。满足任一 → 重估独立台账形态。

## OD-27 design-Q 问卷粒度 vs 方法论 §4.5 决策分层——init/无白名单场景的残余张力(双向门)

- **状态**:已收口(2026-11-05,decision-unburden)
- **问题**:方法论 v5 §4.5(canonical)明文「🟢 低 stakes 双向门 → 直接选推荐,不消耗精力;⚪ 纯执行 → 可下放 AI」;design-Q 的 W00 把「AI 有明确倾向」的决策点(多数属 🟢/⚪ 层)在 opt-in 关闭(默认)时全部逐条问人,与 canonical 张力立在纸面上。2026-08-20 grill-design-q-w01 Q5 裁决 C(接 delegate 白名单)后,张力收敛为:**init 模式与无 delegation.md 的项目仍全量问人**——该边界 canonical 未写明,B 选项主张的「§4.5 表本意是实现期分层,不覆盖设计期」是辩护而非定论。
- **来源**:[grill-design-q-w01](questionnaires/archive/_misc/grill-design-q-w01.md) Q5(用户选 C,未采纳分节方案 A,亦未选「维持+CONTEXT 消歧」B)。
- **推迟原因**:是否为设计期决策单立分层语义(设计期决策再小也过目 vs 对齐 §4.5 省精力)取决于用户对自身设计期判断精力的价值权衡,属经验缺口;且 delegate 接口(Q5-C)落地后的实际白名单覆盖率未知——先看接口实效再裁决残余面。
- **当前占位方案**:维持 W00 全量逐条 + Q5-C 裁决的 delegate 白名单接口(feature 模式有 delegation.md 时白名单内决策自动采纳留痕,不进 W00;接口细则属 design-Q 规格修订,待授权执行)。
- **可逆性**:双向门(问卷结构层变更,git 可回退)。
- **重访触发条件**:① delegate 接口落地并经 1 个真实 feature 项目实跑后,重新评估 init/无白名单场景是否仍需全量问人;② 用户在实际项目中出现「W00 疲劳顺勾」实感(与 Q4-A 质量信号联动);③ 方法论下次修订触及 §4.5 时顺带写明「设计期 vs 实现期」分层边界。满足任一 → 裁决 A(分节)/B(CONTEXT 消歧)/维持。
- **关联**:[methodology_v5 §4.5](../docs/methodology/methodology_v5.md)、[OD-23](#od-23-delegate-pilot-与可控性验证双向门)(delegate pilot)、design-Q DESIGN.md(接口修订落地时记决策行)。
- **✅ 收口(2026-11-05,decision-unburden 全链)**:收口载体 = [ADR-0032](adr/0032-decision-tiering-default-delegation.md) + F075/F076 实现批——残余张力(init/无白名单场景全量问人)由**分级机制消解**:①决策分级四级标签 + W00「低风险批量区」使 🟢/⚪ 层要点从「逐条问」收敛为「整包一勾 + 挑出通道」,init 模式同样适用(W00 模板无模式区分);②预勾翻转为默认开(OD-14 第三轮);③前置放权询问三分支覆盖无 delegation.md 场景(启动时提议起草,锚 L0 层闸门)。原三条重访触发的实质关切(疲劳顺勾/接口实效/§4.5 边界)分别由挑出率设防、OD-23 pilot 数据、CONTEXT 成对消歧词条承接。

## OD-28 design-Q 规格修订自检清单——待第二次规格矛盾实锤再升格(双向门 · 观察项)

- **状态**:观察中
- **问题**:design-Q 引擎规格(QUESTIONNAIRE-FORMAT / PROCESSING-RULES / STAGE-SKELETONS / SKILL.md)修订后无规格级自洽回归:现有 grep 自检锚「出题时」(防问卷残缺),不锚「修订时」(防规格规则交叉矛盾)。实锤先例:FORMAT 规则 4(✍️ 位置)与规则 13/14(选项排序)的顺序矛盾自引入即存在,2026-08-18 才被 first-principles W01 实跑抓出。
- **来源**:[grill-design-q-w01](questionnaires/archive/_misc/grill-design-q-w01.md) Q10(用户选 A 补「形态 × 协议」交叉表;B「修订自检清单」按 ★推荐理由进 OD 观察,未采纳立即建立)。
- **推迟原因**:对齐 [ADR-0023](adr/0023-skill-md-layered-slimming.md) 升格机制「教训重复 ≥2 次才常驻」——规则交叉矛盾目前实锤 1 次;自检清单每次修订多一道手续,在矛盾频率证实前建立即形式主义风险。
- **当前占位方案**:不建清单;每次修订 skill 规格时人工留意规则交叉引用;「形态 × 协议」交叉表(Q10-A)落地后本身消除一批组合类矛盾源。
- **可逆性**:双向门(清单是纯加法,随时可补)。
- **重访触发条件**:第二次规格级交叉矛盾被实跑抓出(任何 skill 的 FORMAT/PROCESSING/SKILL 规则互相冲突)。触发 → 建「修订自检清单」入对应 DESIGN.md 维护节。
- **关联**:[ADR-0023](adr/0023-skill-md-layered-slimming.md)(升格机制)、[OD-8](#od-8-引擎副本漂移)(引擎四方同步,修订时既有约束)。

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

## OD-30 家族计数/主线状态多写收敛——单源化方向(双向门 · 2026-09-27 skill-audit)

- **状态**:已收口(2026-10-28 project-state-machine 吸收:重访触发②命中——计数单源 = state-check 断言②接管并以状态机统计为源(audit 计数段已删)/ 主线状态 = 投影单向化(TODO 头部与 CLAUDE 状态节 psm 围栏);[ADR-0027](adr/0027-unified-state-model-projection-oneway.md))
- **问题**:「skill 家族规模 + 项目主线状态」类事实在五处双写:CLAUDE.md 状态节(L90 区)与 skill 家族节(L41 区)、TODO.md 头部、philosophy_v7(canonical 计数句)、practical_v1(执行体计数 + §8.3 表)、README.md 结构树——任何联动清单(如 F051 十处)漏项即漂移。2026-09-27 skill-audit 审查出 41 条发现中至少 7 条直接由此产生(CLAUDE.md「8 skill + P4 待执行」过期、README 中英残留「8 个」、philosophy 止步「八个」、practical 未收录第 9 skill 等),与 [CONTEXT](CONTEXT.md)「两类漂移」节自述的文件-文件漂移病理同构。
- **来源**:[harness/design/skill-audit/03-report-global-docs.md](design/skill-audit/03-report-global-docs.md) 共性根因 1;问卷 [confirm-skill-audit-fix-w01](questionnaires/archive/) Q4=C 裁决(单源化不混批、落本 OD)。
- **推迟原因**:收敛单源 = 动 canonical 哲学文件表述结构 + README 目录树结构,单向门级;与 41 条修复混批风险高。Q4 裁决:结构性变更留给专门 feature。
- **当前占位方案**:①机器断言已先行——`scripts/audit-check.py`(2026-09-27 新增)宽松模式扫七文件计数表述 vs skills/ 实数 + TODO 头部 vs feature_list passes,提交前例行跑;②五处双写暂维持,联动清单已知悉本 OD。
- **可逆性**:双向门(收敛/回退均 git 可回退;不动 skill 规则本体)。
- **重访触发条件**:①audit-check 再次报计数漂移(机器防线也拦不住 = 双写成本已超收益);②下次家族规模变化(第 10 个 skill 入库/退役);③下次大规模联动修订(自然窗口顺势收敛)。满足任一 → 评估 design-Q 立项「计数单源化」。
- **关联**:[harness/design/skill-audit/04-root-cause-and-governance.md](design/skill-audit/04-root-cause-and-governance.md) §二漏洞 5、`scripts/audit-check.py`、OD-8。

## OD-31 跨会话强制 handoff——「不留尾巴」会话边界关卡(双向门 · 2026-09-27 skill-audit)

- **状态**:已收口(2026-10-28 project-state-machine 吸收:机器闸 = state-check.py 断言(exit 0/1/2)+ 终验六门,承载候选 A 语义;hook 轨 P0 实测 ZCode 桌面版 runner 未生效 → 降级主线承载,B 的 DoD 清单已内建 long-running 治理收尾固定项;Stop 实配留位,宿主支持后可恢复评估;[ADR-0027](adr/0027-unified-state-model-projection-oneway.md))
- **问题**:仓库已有四个跨会话载体(long-running 的 `feature_list.json` + `claude-progress.txt`、TODO.md、STATUS-LOG、PROJECT-OVERVIEW 认读第一入口),但**全部依赖「记得写」,没有会话边界的强制关卡**——skill-audit 41 条中至少 5 条是「会话尾巴」直接产物(TODO F052 滞后、两笔 CHANGELOG 绕过、PROJECT-OVERVIEW 当日过期、STATUS-LOG 漏记 P4 收口)。
- **来源**:问卷 confirm-skill-audit-fix-w01 补充声明(用户提出:「是否有机制或流程可以强制跨会话信息传递或 Handoff,使每次会话不留尾巴」)。
- **候选方向**(未决,不混批实施):
  - A. **Claude Code Stop/SessionEnd 钩子**(注记 2026-10-22,grill-project-state-machine W01 Q7:ZCode 仅七事件、**无 SessionEnd**,`Stop` 可用——事件集实证见 [project-state-machine L1](design/project-state-machine/L1-contract-project-state.md)「hook 环境约束」;Claude Code 事件集差异 L2-P0 实测):会话结束触发脚本,断言「feature_list 有 passes=false 则 TODO 必有未勾项;本会话改动文件对应 CHANGELOG 是否已追加」——把收尾变成 exit code 拦截(机器闸,最强)。
  - B. **会话收尾 DoD 清单化**:任何会话结束前固定三问(TODO 勾了吗/CHANGELOG 记了吗/派生视图该刷新吗)——流程闸,弱于 A。
  - C. **pre-commit hook**:「改 SKILL.md 必同时改 CHANGELOG」git 层拦截——只覆盖提交面,覆盖不了「改了没提交」的尾巴。
  - 倾向 A+C 组合(会话边界 + 提交边界双闸,B 作无钩子环境兜底);实施涉 hooks 配置与脚本,属新 feature。
- **当前占位方案**:①Q5② 已落 long-running SKILL「治理收尾固定项」(TODO 勾销 + CHANGELOG/STATUS-LOG 追加,不可裁剪)——long-running 模式内的流程闸先行;②`scripts/audit-check.py` 的 TODO-vs-feature_list 断言覆盖其可机器化子集。
- **可逆性**:双向门(hook 纯增量配置,可移除)。
- **重访触发条件**:①再次观察到会话尾巴漂移(TODO/CHANGELOG/派生视图任一滞后实锤);②用户决定给本仓库配 Claude Code hooks(自然实施窗口);③ long-running「治理收尾固定项」被证明不够(跳过 long-running 模式的会话仍留尾巴)。满足任一 → design-Q 立项「会话边界关卡」。
- **关联**:[harness/design/skill-audit/04-root-cause-and-governance.md](design/skill-audit/04-root-cause-and-governance.md) §五、OD-30(同源根因:断言化 vs 自觉)。

## OD-32 AI 生成文件文字可读性治理——「人能否看懂」缺统一规范(双向门 · 2026-10-18 howtospeak)

- **状态**:已收口(2026-11-20 仓内侧落地;失效信号观察保留)
- **问题**:本项目治理/harness 文件几乎全部由 AI 生成,不同模型输出风格漂移大——极简化、文学风过强、过度专业化并滥用隐喻(「定海神针」「北极星」类),人读可懂性无规范约束。现有防线全部是局部的(proj-overview 文风术语表、三档读法、PROJECT-OVERVIEW 派生视图),无通用的文字可读性标准;「人能否看懂」本身也没有验证源(知情 AI 与作者都过不了 Winston 知情人测试,见 CONTEXT「冷读者测试」词条)。
- **来源**:[grill-howtospeak-w01](questionnaires/archive/howtospeak/grill-howtospeak-w01.md) 补充声明(用户:「我本来的打算是强化所有 AI 生成文件的文字能力,主要是人能否看懂……有的喜欢极简化,有的文学风强,有的过度专业化喜欢加『定海神针』『北极星』等隐喻……如果有学科或专业、权威的知识能支持以上内容的拷问再好不过」)。
- **候选学科透镜**(W02 压测候选,均未挂接、未验证):① **Plain Language**:ISO 24495-1:2023 国际标准,读者能「找到/理解/使用」三判据,另有美国 Plain Writing Act 2010 与 plainlanguage.gov 指南;② **语用学 Grice 方式准则**(Maxim of Manner):避免晦涩、避免歧义、简练、有序——直接命中隐喻滥用;③ **认知负荷理论**(Sweller):隐喻堆砌增加外在负荷,与项目已挂的人因工程视角天然契合;④ **受控自然语言 ASD-STE100**(简化技术英语,航空标准):受限词汇/句式消除风格漂移——对不同模型输出风格差异的工程界成熟解法;⑤ **可读性公式**(Flesch-Kincaid / Gunning Fog;中文有对应可读性研究):把「人能否看懂」量化;⑥ **行业风格指南**(Microsoft / Google developer documentation style guide):反隐喻、直白规范先例。
- **当前占位方案**:①本 OD 登记候选透镜清单;②proj-overview 文风术语表为既有局部先例;③冷读者/冷 AI 试点(OD-33)兼任可读性的不知情验证源;④若发起 W02,按 W01 同管道(grill-Q 透镜压测)。
- **可逆性**:双向门(可读性规范是文档层约束,可改可撤)。
- **重访触发条件**:①用户发起 W02 可读性压测;②任一 AI 生成文件被读者(含作者本人隔期重读)反馈「难懂」实锤;③ i18n en 镜像回译检查发现中文可读性问题外溢到翻译层。满足任一 → grill-Q / design-Q 立项。
- **关联**:grill-howtospeak-w01 Q8 + 补充声明、OD-33、CONTEXT「外源透镜概念分立」节。
- **2026-10-18 W02 裁决落地**:① **归属地图**(Q9-D):隐喻禁令 / 定义前置 / 文风三原则 / 两档适用面 → [CONTEXT](CONTEXT.md)(术语治理节 + 可读性基线节);句式约束 → skill 输出文风锚(proj-overview 试点,Q5-E);句长信号 → audit-check(Q4-D);「难懂」采集 → issue 模板 + retro 骨架 + 冷读者通道(Q8-B);触发与总权威 = 本 OD。② **一票落选制**(Q10-D):新可读性规则须过「与既有规则功能不重叠」检,重叠自动落选(防自指膨胀)。③ **用户附加诉求**(Q9 自定义,超出本 OD 范围):各 skill 在各司其职外应有「主动发现问题上报 + 突发情况兜底」的主观能动性条款 → 记 TODO 候选(design-Q 立项评估)。
- **触发②命中注记(2026-11-07,external-benchmark W00)**:主清单 #A1–#A4(长段落决策卡形态)被作者本人反馈「不知道在讲什么,描述太模糊了」;**同卷批量区(紧凑表格形态)整包勾有效且未被质疑——同文件内形态差 = 可读性归因线索(表格优于长段落)**,兼为 OD-14 橡皮图章路径证据(预勾默认开 + 可读性不足 = 勾选与明示冲突,处置先例 = 补充声明优先于勾选状态)。本次为难懂反馈发生在**问卷出题侧**(AI 生成的交互工件),非治理文件本体,属触发条件字面命中、场景外延——是否立项 grill-Q / design-Q 可读性专项待人裁决(候选方向:决策卡形态规范入 QUESTIONNAIRE-FORMAT)。
- **触发②正式立项·全局侧(2026-11-07,global-agents-language design-Q L0 定稿)**:用户发起全局 `~/.zcode/AGENTS.md` 写作语言规范设计(闸门裁定「全局为主 + 本 OD 联动注记」);W00 18/18 全采(主清单 11 + 批量区 7,零取消零挑出),单层交付([L0 层文件](design/global-agents-language/L0-vision-global-agents-language.md) 含新节全文草稿)。与本 OD 的关系:①Plain Language 三判据(找到/理解/使用)已部分吸收进全局规则集(短句/术语首现括注/表格优先);②本仓两档适用面的制度性修正方向已入全局底线(交互工件不可被项目豁免穿透)——**CONTEXT 侧两档适用面与 skill 规格(决策卡形态)修订仍留本 OD 轨道待人发起**;③全局规范的失效信号(用户再看不懂即复审)回流本 OD 注记。
- **仓内侧落地·收口(2026-11-20,questionnaire-readability 批)**:上条留下的「CONTEXT 两档适用面 + skill 规格修订」轨道本批闭合——①CONTEXT 可读性基线分档制改「按读者与用途」(问卷/层文件/汇报/对话报告与「人要据此裁决」的 TODO·OD 条目进强制档,按交付那一刻判档,归档转记录档;对齐全局底线,条文 = [L0 层文件](design/questionnaire-readability/L0-vision-questionnaire-readability.md) 草稿 1);②问卷引擎落出题文风三规则 + 自包含问卷原则(头部术语速查,一次交互只读一个文件)+ 出题后自检(草稿 2/3);③本批 W00 自身 = 表格形态 dogfood 首测,补充声明格式反馈(长文本塞表格观感不佳 → 主清单宜分段)入 #B7 采集记录,「表格 vs 长段落」归因细化为「短条目并列宜表格、长论述宜分段」。三层治理框架闭合:全局底线(global-agents-language 批)+ 仓内分档(本批)+ 引擎文风(本批);失效信号 = 用户再看不懂反馈 → 复审(全局节内建机制回流本 OD)。W02 候选学科透镜维持登记不迫。
- **2026-12-11 两份 W01 压测沉淀与 Step 5 授权落地(global-agents-language W01 + readability-engine W01)**:① **词汇与边界已落 CONTEXT**:新增 `交互工件`/`读者与用途制`/`强制档·不强制档` 词条,明定引擎两件(`QUESTIONNAIRE-FORMAT.md`/`PROCESSING-RULES.md`)属不强制档(AI 操作规范),并明确 `en/` 镜像豁免中文 60 字软上限(`engine Q2-A`);② **跨卷冲突已由人裁决**:采 `global Q5-C` 按用途切分(`TODO.md` 勾选/核验行强制,`STATUS-LOG.md` 等纯回溯记录不强制);「被否决替代方案」小节按设计层级区分(仅 L0 小任务免加,进 L1/L2 分层设计必加,`Q10`+A3);③ **全量修订与归档**:人批全量落实 L0/引擎四份/`audit-check.py` 60 字提示扫描(全局入口修订先展 diff 后写入),两份压测问卷结算后归档 `archive/`。

## OD-33 冷读者/冷 AI 验证试点——常态机制化待两份试点证据(双向门 · provisional · 2026-10-18 howtospeak)

- **状态**:已收口(2026-10-18 用户裁决:轻量机制化)
- **问题**:项目验证体系全部由知情者(作者 + 建造 AI)执行,「知情人幻觉」无第二验证源。冷 AI(新会话零项目上下文)是介于知情 AI 与独立人之间的廉价第二源,但其幻觉模式与知情 AI 不同源、与冷人不等价(A 选项风险成立)——是否常态机制化(README 入口 5 分钟测试 / canonical 升版复述门)目前无证据。
- **来源**:[grill-howtospeak-w01](questionnaires/archive/howtospeak/grill-howtospeak-w01.md) Q2-E / Q4-E(双题同裁:先试点,机制化等两份试点证据)。
- **当前占位方案**:两份一次性试点(howtospeak 压测收尾后跑,复述对比由人裁决 = 人判优先):① **README 入口试点**——新会话冷 AI 读 README + practical_v1 §8.3(与「3 文件起步」同构)限时 5 分钟,复述三问(双支柱各一句 / 与同类内容差异 / 已做到什么),与作者意图对比;② **方法论复述试点**——新会话冷 AI 只读 methodology_v5,复述双支柱 / 核心论断 / 适用边界,逐条对比。试点结果作为 OD-6(差异化)与 OD-32(可读性)的共同证据源。
- **2026-10-18 试点执行结果(两份当日完成,general-purpose subagent 零项目上下文)**:① README 入口——复述与作者意图高度一致:双支柱两问准确;差异化三维度全中(「只有文章/只有框架」+ Anthropic Playbook 的团队 vs 个人 / 串行面试式 vs 批量问卷式 / 多放权 vs 少放权可审计);第三问正确识别「在 Claude Code 上实践验证」「行业级双向收敛」并读出「待市场验证」诚实标注。**通过**。② 方法论复述——自由复述即准确转译核心论断(「不是模型不行,而是背景信息缺失时 AI 在信息真空中自作主张编造决策」);三问全中:双支柱含「缺一归零」、因果双链完整(信息断层链 + 无护栏对称链)、适用边界五条无遗漏。**通过**。**局限(诚实标注)**:subagent 与主会话同模型家族(非跨模型验证);三问措辞自带引导性(设计固有);「5 分钟」时限对 subagent 无时间压力语义;试点①自由复述部分措辞接近原文(记住程度强于转译)。**三选一裁决待人**(人判优先);零信息丢失的事实同时是 OD-32 可读性的正向基线证据。
- **可逆性**:双向门(试点零结构改动;机制化才涉 canonical 升版 DoD 修订)。
- **重访触发条件**:两份试点完成 → 三选一裁决「常态机制化(升版 DoD 加门)/ 保留为按需一次性工具 / 弃(记录冷 AI 与冷人差异的证据)」;若弃,发现仍归档问卷尾部。**(2026-10-18:两份试点已完成均通过,结果见上;三选一裁决待用户)**
- **2026-10-18 裁决(收口)**:用户裁定**轻量机制化**——canonical 升版前跑方法论复述、README 大改后跑入口测试,落修订 checklist 提醒级,不设硬 DoD 门(与 W02 Q8-B「常态化」一致,并顾及试点「同模型家族 / 提问引导性」局限);词条更新见 CONTEXT「冷读者测试」。重访触发(升格或降级):①冷 AI 复述连续两轮与作者意图偏差为零(提示测试失效,评估引入更冷变体或降级);②真人冷读者反馈与冷 AI 结果出现实质分歧。
- **关联**:OD-6(重访触发②)、OD-32(验证源)、CONTEXT「冷读者测试」词条、proj-overview 失忆测试(人判版不知情验证先例)、哲学 §8.1 L3(冷 AI 属 AI oracle 人审的自审补充,不替代独立人审)。

## OD-34 state-sqlite db 轨 dogfood 有效性——写介质信任锚实战验证待实证(双向门 · 2026-11-01 state-sqlite)

- **状态**:观察中
- **问题**:state-sqlite feature 把 SQLite 定位为写介质信任锚(CRUD 写路径经 db 受约束接口,state.json 由 db 机械导出;ADR-0029 裁决),其两个核心价值主张均无实战证据:①「机械断言对抗 AI 幻觉」——schema 约束(CHECK 枚举 / 主键唯一 / 外键)在真实会话中是否真拦下幻觉值,还是约束误拒制造摩擦;②「查询采用率」——当前 314 实体规模 JSON 直读无压力,SQL 查询能力是否会被真实使用(「大型项目启用」的用户预期待验证)。
- **来源**:[feature-state-sqlite L0-W00](questionnaires/archive/state-sqlite/feature-state-sqlite-L0-vision-w00.md) #15(采纳)+ 补充声明;[L0-W01](questionnaires/archive/state-sqlite/feature-state-sqlite-L0-vision-w01.md) 全 C 裁决(Q1 写介质信任锚 / Q6 回退预案)。
- **当前占位方案**:L0 验收标准内建幻觉注入演示(三条拒绝实证)+ db ↔ state.json 往返幂等(字节级),作为 dogfood 前置证据;ADR-0029 回退预案节在位(db 轨失效 → 写路径一次性切回 JSON 直编,db 降级只读投影,断言⑤保留)。
- **可逆性**:双向门(回退预案在位,写路径一次性切回)。
- **重访触发条件**:①实现落地后连续 2 次真实会话出现约束误拒(合法写入被挡);②导出器缺陷导致 state.json 损坏实锤;③落地后 ≥30 天查询能力零使用;④维护成本感知超预期(人反馈)。满足任一 → 触发 ADR-0029 回退预案评估。
- **关联**:ADR-0029(裁决载体,L1 收口)、OD-17(doctor-harness 使用率验证,同构先例)、OD-31(已收口;会话尾巴防线联动 hook 轨立项)。

## OD-35 design-Q 缺显式「终止本方向(kill)」出口(观察项 · 双向门 · 2026-11-07 external-benchmark)

- **状态**:open(观察,OD-28 模式——待第二次实锤再升格规格修订)
- **问题**:design-Q 层闸门为二态(有补充/无),逃生舱/挂账/暂不衔接等终止语义分散在多处;问卷流程中途人若发现整个 feature 不值得做,无显式「kill(终止本方向并留痕)」出口——沉没成本会推方向走到底。
- **来源**:external-benchmark W00 #B1 整包采纳;外部先例 = GitHub Spec Kit assess 扩展决策三值化(go/needs-clarification/kill),kill 亦为有效结果("Stopping with a documented reason is also a useful outcome",README 已核实)。
- **当前占位方案**:仅观察,不改 skill 规格;kill 语义与本仓「受挫死/自然死」死亡状态二分(CONTEXT 推进受挫谱系)同构,若升格应与谱系术语对齐而非引入新词。
- **可逆性**:双向门(纯记录,零结构改动)。
- **重访触发条件**:第二次实锤(问卷中途人想终止整个方向却无标准路径可走的具体事件)→ 升格 design-Q 规格修订批(层闸门/处理报告增 kill 路径)。
- **关联**:CONTEXT「推进受挫谱系」、OD-28(观察项模式先例)、[research-notes](design/external-benchmark/research-notes.md) A1 条。

## OD-36 方法论效果叙事的证据等级边界(双向门 · 2026-11-07 external-benchmark)

- **状态**:open
- **问题**:方法论收益主张目前以行为指标(取消率/全采率/影子一致率)+ 自评问卷支撑,无生产率级客观测量。外部硬数据:METR RCT(16 名资深开源维护者,2025-07,246 真实 issue)实测用 AI 的任务慢 19%,而开发者事前预期提速 24%、事后仍自估提速 20%——**人对 AI 工作流收益的主观评估与客观测量系统性反向**;自评+确认式问卷不能作为效果证明。
- **来源**:external-benchmark W00 #B4 整包采纳 + 影子双重边界注;METR(已核实;引用须带双重边界:①2026-02 官方更新提示结果过时(early-2025 模型)②场景为资深维护者×自己维护的成熟大库,与本仓绿地方法论工程不同向)。
- **当前占位方案**:复用本仓既有证据状态词制度(零新造机制),方法论效果叙事处注明证据等级——「行为指标 ≠ 生产率证明」;方法论文章(OD-4 母本)效果段落过本边界后再发。
- **可逆性**:双向门(文档层注记)。
- **重访触发条件**:①方法论文章写作时(OD-4)效果段落成稿;②出现客观测量机会(外部计时/对照任务);③效果主张被外部质疑。
- **关联**:OD-6(差异化待市场验证)、OD-4(文章母本)、OD-14(行为指标体系)、[research-notes](design/external-benchmark/research-notes.md) C5 条。
