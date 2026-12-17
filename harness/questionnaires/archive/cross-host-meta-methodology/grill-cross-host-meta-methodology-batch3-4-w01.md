---
mode: feature
wave: 1
stage: grill
created: 2026-12-18
status: archived
---

> **归档摘要（2026-12-18）**：单波代码库绑定压测（`D1–D9` 全开、全 `[ ]` 不预勾），`Q1–Q8` 全选 `C ★推荐`（`0` 跑偏、`0` 逃生舱、`0` 自定义、补充声明留空）。已获人选 `A1` 授权将 `R1–R8` 修订全量回灌 [L2-build-batch3-4.md](../../../design/cross-host-meta-methodology/L2-build-batch3-4.md)，将 `verification` 升格与 `HB_SKIP_TESTS=1` 触发条件记入 [OPEN-DECISIONS.md](../../../OPEN-DECISIONS.md) (`OD-19`)，归档本卷并衔接 `long-running-agent` 规划段。

# 压测问卷 grill · L2-build-batch3-4 W01

> **压测对象**：[L2-build-batch3-4.md](../design/cross-host-meta-methodology/L2-build-batch3-4.md) · **当前模式**：代码库绑定（`D1–D9` 全开） · **预勾选**：关闭（对抗压测默认全部 `[ ]`）
>
> **填写规则**：每题选一个最认同的项打 `[x]`；`🤔` 为逃生舱；`❌` 表示题干理解跑偏；都不满意请在 `✍️ 自定义` 自由书写。

## 术语速查（一次只读本卷即可作答）

- **F097–F099**：`L2` 文档规划的三步串行工作包。`F097` 改棕地反提与刷新规则；`F098` 升级 `long-running-agent`；`F099` 做归档、状态库收口、实测留痕与全门终验。
- **D1–D9**：压测固定的九个审视维度（未言明假设、单向门、替代方案、失败模式、盲点、可验证性、与代码现实矛盾、术语一致性、二阶长期影响）。
- **assert4**：状态检查脚本 `state-check.py` 第 4 条断言，若新建特征未覆盖进树节点的 `feature_list` 字段就返回提醒码 `1`，而 `gate.py` 会把 `1` 视为整体未全绿。
- **HB_SKIP_TESTS=1**：仓库 `.git/hooks/pre-push` 模板留有的临时环境变量开关，设成 `1` 会跳过测试自动探测。
- **D1 白名单**：本项目 `delegation.md` 授权的常规本地提交权限，要求前置门禁全绿才能使用。
- **ADR-0021 / ADR-0037**：前者管实现期发现上游偏差时补写局部演进对准注记；后者管总览分成 `.md` 快速入门与 `.html` 全量字典两件套。

---

## Q1. 【首波置顶最强反方证伪 · D3/D9】5 个 skill 联动改法是否属于过度设计？   [落盘: 处理报告 / ADR-0021 注记]

> **依据**：`L2` 为「合并收口别忘刷新总览」同时修改 `long-running-agent`、`project-state`、`retro-questionnaire` 三处；但源码核查显示本仓 `audit-check.py` 已有五项指纹保鲜提醒，且 `project-state` 靠手编回流，多处叠提醒可能纯增日常提示词税。

- [ ] A. **极简减法**：只改 `design-Q`/`host-bootstrap` 棕地反提与 `long-running` 收尾主钩，删掉 `project-state` 与 `retro-Q` 附挂提醒（并补注 `L1 §2.12`）。
- [ ] B. **维持 L2 原案**：完整保留 `L1 §2.12` 锁定的三处联动，各自按原设计展开说明。
- [ ] 🤔 我定不了 → 推迟/降风险
- [ ] ❌ 这题跑偏(对象/框架理解错误)
- [X] C. ★推荐：**保留三处但严格收紧为单句微钩** —— 既不违背已定稿 `L1` 三点契约，每处仅占 1 句，把维护与阅读负担压到最低。

- ✍️ 自定义: __________

---

## Q2. 【D7 与代码现实矛盾 · D1/D6】`assert4` 与 `F097–F099` 串行提交时序打架   [落盘: 处理报告]

> **依据**：核查 `skills/project-state/scripts/state-check.py:252` 与 `scripts/gate.py:230` 发现，只要规划阶段向 `feature_list.json` 写入 `F097–F099`（带当天 `created_at`），而 `L2` 把扩写 `state.json` `links.feature_list` 放到最后 `F099`，则 `F097` 与 `F098` 期间跑 `gate.py check` 会因 `assert4` 必返 `exit 1`，令 `D1`「前置全绿才能提交」悬空。

- [ ] A. **维持 L2 原序**：允许 `F097`/`F098` 期间 `gate.py` 报 `exit 1`，提交前只手动跑分项检查，留到 `F099` 归零。
- [ ] B. **合并为单次大提交**：等 `F097–F099` 全改完再一起建条目并一次性提交，放弃分步检查点。
- [ ] 🤔 我定不了 → 推迟/降风险
- [ ] ❌ 这题跑偏(对象/框架理解错误)
- [X] C. ★推荐：**规划落盘 `F097–F099` 时即先扩写 `links.feature_list` 并 `re-import`，且每步提交前跑全量检查** —— 彻底扫除中途假报错，让分步提交都真正全绿。

- ✍️ 自定义: __________

---

## Q3. 【D7/D5 职责越界 · D3】`design-Q` 棕地反提直接生成或刷新 `.html` 总览字典   [落盘: 处理报告]

> **依据**：`L2 §2 F097` 要求 `design-questionnaire/WORKFLOW-DETAILS.md` 写出「若启用总览须成对产出或刷新 `.md` 与 `.html`」。但自包含 `.html` 看板生成是 `skills/proj-overview/SKILL.md` 的专属职责，且外部老代码仓未必安装或启用该技能。

- [ ] A. **维持 L2 原案**：直接在 `design-Q` 细则要求手写维护成对 `.md` 与 `.html`。
- [ ] B. **彻底切断**：棕地反提完全不涉及总览文件，只写 `CONTEXT.md` 与入口文档。
- [ ] 🤔 我定不了 → 推迟/降风险
- [ ] ❌ 这题跑偏(对象/框架理解错误)
- [X] C. ★推荐：**明确委托分工** —— `design-Q` 只负责直出 `CONTEXT` 最小词表与入口运行命令；若目标仓需启用或刷新双视图，仅写明「调用 `proj-overview` 技能成对生成/刷新」，不跨边界手写 HTML。

- ✍️ 自定义: __________

---

## Q4. 【D9 二阶人因疲劳 · D3】棕地确认停点与 `design-Q` 入口校准双停   [落盘: 处理报告]

> **依据**：`L2 F097` 写完棕地反提第 4 步「弹窗请人确认后才启动设计」，而 `skills/design-questionnaire/SKILL.md:39` 本身已有「入口校准闸门」硬停点；叠在一起等于进设计问卷前连停两次，放大单轮确认疲劳。

- [ ] A. **保留两道独立停点**：先单独确认反提摘要，再紧接着弹一次入口校准闸门。
- [ ] B. **跳过反提确认**：棕地扫描写完直接出 `W00`，不展示反提摘要给用户看。
- [ ] 🤔 我定不了 → 推迟/降风险
- [ ] ❌ 这题跑偏(对象/框架理解错误)
- [X] C. ★推荐：**合二为一进「入口校准闸门」** —— 把棕地扫描抽出的模块与实测命令摘要直接并入 `design-Q` 第 2 步同屏呈示，人一次拍板后即出 `W00`，兼保人审与零冗余停顿。

- ✍️ 自定义: __________

---

## Q5. 【D4/D6 钩子漏洞 · D7】`pre-commit` 不查同步/英文镜像，且模板藏 `HB_SKIP_TESTS=1` 旁路   [落盘: 处理报告 / OPEN-DECISIONS]

> **依据**：核查 `.git/hooks/pre-commit:57-96` 可知本地提交只查脱敏、预算、布局与状态机，**不查 `skills-sync-check` 与 `i18n-check`**；同时 `hook-templates/git/pre-push:82` 留有 `HB_SKIP_TESTS=1` 跳过开关而 `guard_common.py` 未将其拦截。

- [ ] A. **本轮顺手扩改批次 3 工件**：修改 `pre-commit` 与 `pre-push` 模板并重装本仓钩子，删除 `HB_SKIP_TESTS=1` 开关（超出批 4 ①+② 范围）。
- [ ] B. **不做特殊处理**：默认全靠开发者自己记住跑命令且不用跳过开关。
- [ ] 🤔 我定不了 → 推迟/降风险
- [ ] ❌ 这题跑偏(对象/框架理解错误)
- [X] C. ★推荐：**守住范围，在 `L2 DoD` 与 `long-running §6` 堵口** —— 不动批 3 钩子，但在 `F097/F098` 提交前强跑 `gate.py check`，在规则正文明禁靠 `HB_SKIP_TESTS=1` 宣称通过，并将钩子模板缺口记入待决观察项。

- ✍️ 自定义: __________

---

## Q6. 【D1/D6 可验证性 · D2】`verification` 字段仅写文本规则、不加脚本校验的可信边界   [落盘: 处理报告 / OPEN-DECISIONS]

> **依据**：`L2` 新增 `verification` 字段时未改 `state-check.py` 做强制校验。全靠 AI 自律写记录时，若未来漏填或应付，目前没有脚本能自动报出。

- [ ] A. **本轮顺带修改 `state-check.py`**：对近期新增且 `passes: true` 的条目强制机械检查 `verification`（增加跨仓脚本耦合风险）。
- [ ] B. **永久纯规则提示**：默认绝不用脚本检查 `verification`，也不设升级重访信号。
- [ ] 🤔 我定不了 → 推迟/降风险
- [ ] ❌ 这题跑偏(对象/框架理解错误)
- [X] C. ★推荐：**先保持可逆纯规则，设明文升格条件** —— 本轮不改通用脚本避免误伤外部仓，但在设计文档与待决台账明记「若后续复盘或外仓实测再现未验证即标完成，即在 `state-check` 补机械校验」。

- ✍️ 自定义: __________

---

## Q7. 【D8 术语一致性 · D7】`feature_list` 字段表对齐现实与新词入表边界   [落盘: 处理报告 / CONTEXT]

> **依据**：本仓 `feature_list.json` 后 `45` 条使用 `name` 与 `created_at`（`state-check.py:252` 强依赖 `created_at`），而 `long-running-agent/SKILL.md:36-45` 仍写 `description`/`category`/`priority`；同时新词「`verification`（客观验证字段）」尚未确定是否进 `CONTEXT.md`。

- [ ] A. **只留 `name`，彻底删掉 `description` 等旧字段说明**（可能让已有旧格式的老项目困惑）。
- [ ] B. **同时把「客观验证字段」正式写入 `CONTEXT.md` 并同步回译英文版**（增高核心术语表体积）。
- [ ] 🤔 我定不了 → 推迟/降风险
- [ ] ❌ 这题跑偏(对象/框架理解错误)
- [X] C. ★推荐：**双向兼容不胀词表** —— 在 `SKILL.md` 第 3 节表以 `name`（兼容 `description`）+ `created_at`（必留供状态机溯源）对齐现实，而 `verification` 仅在技能内就地白话解释，不进 `CONTEXT.md`。

- ✍️ 自定义: __________

---

## Q8. 【D2/D4/D5 预算与实测载体】`long-running` 正文预算防线与 `OD-2` 实测要素清单   [落盘: 处理报告]

> **依据**：`long-running-agent/SKILL.md` 现 `7.40 KiB`，`F098` 一次纳入验证规则、反作弊、新字段表、路径核对与三档收尾表，若写法啰唆极易接近 `10 KiB` 警戒线；此外 `L2 F099` 未给出本仓 Antigravity 实测补注须固定包含哪些字段。

- [ ] A. **只靠事后跑脚本碰运气**：直接全量写入 `SKILL.md`，不提前规划示例外拆，且 `OD-2` 只留一句话总结。
- [ ] B. **把 `verification` 全套规则都拆进 `MULTI-WORKTREE.md`**，`SKILL.md` 只写一句「详见手册」（违反主文件留核心铁律红线）。
- [ ] 🤔 我定不了 → 推迟/降风险
- [ ] ❌ 这题跑偏(对象/框架理解错误)
- [X] C. ★推荐：**主文件留精炼铁律（硬控 `≤ 9.2 KiB`）+ 长 JSON 与禁忌例迁 `MULTI-WORKTREE.md`，并固定实测四要素** —— 在 `OD-2`/`STATUS-LOG` 固定写出「宿主、模型与思考档、实测原语与通过闭环、未测 hooks 与外仓边界」四段。

- ✍️ 自定义: __________

---

## 补充声明

<任何想补充的话：新需求、格式反馈、范围调整、想让代理替你修哪些条款……没有请留空，处理时必读>

---

## 处理报告 · grill-cross-host-meta-methodology-batch3-4 W01（2026-12-18 · 授权修订并归档）

- **工件修订建议（全 8 项 `R1–R8`，经人选 `A1` 授权后已落地 [L2-build-batch3-4.md](../../../design/cross-host-meta-methodology/L2-build-batch3-4.md)）**：
  - `R1`（`Q1-C`）：`project-state` 与 `retro-Q` 收紧为超薄 1 句微钩，防止规则提示词税叠加。
  - `R2`（`Q2-C`）：规划阶段落盘 `F097–F099` 时立即把 `state.json` `links.feature_list` 扩至 `F081–F099` 并 `re-import`，消除 `F097`/`F098` 期间 `assert4` 假报错。
  - `R3`（`Q3-C`）：`design-Q` 只负责直出 `CONTEXT` 最小词表与入口运行命令；若启用或刷新总览双视图，明确委托调用 `proj-overview` 技能，不手写 HTML（同步对准 `L1 §2.12`）。
  - `R4`（`Q4-C`）：将棕地反提摘要确认合并进 `design-Q` 第 2 步「入口校准闸门」，消除进设计问卷前的双停疲劳。
  - `R5`（`Q5-C`）：不改批 3 模板，在 `F097`/`F098` DoD 强卡 `gate.py check`，在 `long-running §6` 与 `HOOKS-GUIDE.md` 明禁 `HB_SKIP_TESTS=1` 宣称通过。
  - `R6`（`Q6-C`）：保持 `verification` 纯规则试行（不改 `state-check.py`），在 `L2 §3.1` 与 `OD-19` 明确再现未实测凑绿即升级机械校验之重访条件。
  - `R7`（`Q7-C`）：`long-running §3` 字段表改以 `name`（兼容 `description`）+ `created_at` 对齐后 45 条实际结构，`verification` 就地白话解释不新增 `CONTEXT` 词条。
  - `R8`（`Q8-C`）：硬控 `long-running/SKILL.md ≤ 9.2 KiB`（长示例迁 `MULTI-WORKTREE.md`），并在 `L2 F099` 固定 `OD-2`/`STATUS-LOG` 实测四要素模板。
- **沉淀落盘**：更新 [OPEN-DECISIONS.md](../../../OPEN-DECISIONS.md) `OD-19` 重访触发条件 ④（记录 `verification` 纯规则升格门槛与 `HB_SKIP_TESTS=1` 旁路审视条件）。
- **异常与逃生舱**：`0` 异常、`0` 逃生舱、`0` 跑偏。
- **本阶段覆盖度**：代码库绑定 `D1–D9` 全部 `9/9` 维度覆盖、关键声明全数审视、动态盲点清零，单波收敛通过。
- **质量信号（`grill-Q` 专属）**：`❌ 跑偏 0/8`；`🤔 逃生舱 0/8`；`✍️ 自定义 0/8`；超 `60` 字中文段落句 `0` 条 / 超 `2` 代号句 `0` 条。
