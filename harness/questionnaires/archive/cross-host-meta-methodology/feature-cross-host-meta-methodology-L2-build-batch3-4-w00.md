---
mode: feature
wave: 0
stage: L2-build-batch3-4
created: 2026-12-18
status: archived
---

> **归档摘要（2026-12-18）**：本卷试行「主清单分段卡片 + 预勾 + D1–D3 整包白名单」，两项单向门 `1/2` 经人亲手勾选，`#3` 与 `B1–B3` 维持默认；尾部改采独立反方红队修正 `7/7` 并全纳源码盲点 `3/3`（补充声明留空，零异常，零逃生舱）。已于 `落盘前显式确认点` 获用户确认（选 `A1`），同步对 `L1-contract §2.10 / §2.12` 补记 `ADR-0021` 对准注记并定稿落盘。落盘去向：[L2-build-batch3-4.md](../../../design/cross-host-meta-methodology/L2-build-batch3-4.md) · [L1-contract](../../../design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) · [delegation-log.md](../../../../delegation-log.md)。

# 问卷 L2-build-batch3-4 W00 · Preview（批次 4 ①+② 施工蓝图确认）

> **本波定位**：锁定跨宿主架构第二份构建文档 `L2-build-batch3-4.md` 的施工切片、文件落点与脚本化验收。
>
> **状态提示**：后台独立反方评审（有据红队）已送达，分歧表、增量采纳区与 6 条源码实测盲点已附在文末，作答前可先扫一眼。
>
> **作答规则（主清单试行分段卡片排版 · 预勾默认开 · 单向门不预勾）**：
>
> - **预勾项（`[x]`）**：保留即采纳默认；取消勾选（留空 `[ ]`）转 W01 深究。
> - **高风险·单向门 🔴（`[ ]`）**：永不预勾，必须亲手勾 `[x]` 或留空转 W01。
> - **低风险批量区**：整节只勾底部总确认框；有异议在 `挑出:` 写编号与理由。
> - **分段排版试行反馈**：顺手在文末「补充声明」留一句，告知分段卡片阅读体验如何。

---

## 术语速查（一次只读本卷即可作答）

- **批 4 ① / ② / ③**：批 4 三项目标。① 为棕地源码反提与合并刷新派生视图；② 为 `long-running-agent` 的客观校验字段与 `./harness/` 对齐；③ 为去真实业务仓跑跨宿主实战（本次留空待外仓）。
- **棕地源码反提**：接手无设计文档的老代码仓时，先扫描源码、配置与测试抽出构架、可跑命令与最小术语，经人确认再开始设计。
- **派生视图双格式**：`PROJECT-OVERVIEW.md`（快速入门）与 `PROJECT-OVERVIEW.html`（离线全量字典），只读覆盖，不作新权威源。
- **OD-2**：`OPEN-DECISIONS.md` 中「方法论能否稳定迁到通用工具」的未决假设，需真实业务仓实战方能收口。
- **ADR-0037**：确立总览双视图分家与五项结构指纹保鲜的架构决策。
- **薄转发脚本**：仓根 `scripts/` 下转调 `skills/*/scripts/` 的 15 行过渡脚本。
- **L1 硬约束 🔒**：`L1-contract` 锁定的契约条款，其中 `§2.10` 管验证字段，`§2.12` 管棕地反提与合并刷新。

---

## 白名单包确认（`delegation.md` · D1–D3 整包启用）

以下三类属本仓已授权白名单范围。勾 `[x]` 表示本轮直接执行并逐例记入 `delegation-log.md`；不想自动执行某类，请在下方 `挑出:` 指明。

- **D1 常规本地 commit**：单步功能完成后若 8 道门禁全绿，由 AI 暂存本步改动并提交本地仓库（永不自动 `git push`）。
- **D2 问卷归档**：本卷经人确认无异议后，移入 `harness/questionnaires/archive/cross-host-meta-methodology/` 并同步索引。
- **D3 TODO 条目化**：已拍板的核验事项与待办按「问题 → 行动 → 核验时机」格式写入 `TODO.md`。

- [X] 整包确认上述 D1–D3 白名单自主执行项

挑出（可选，一行一条；挑出项转 W01 逐题确认）：
挑出:

---

## 决策默认值清单（高风险·单向门 🔴 + 中风险·广影响 🟡 · 分段卡片试行）

### 1. 【范围与退场边界 · 单向门】保留 `OD-2` 为未决、暂留薄转发，且不勾销批 3/4 总待办 🔴

**分级**：高风险·单向门 🔴 `〔置信:高〕` | **来源**：`L0` 验收 10；`L1` `§2.5`、`§2.12`；入口校准 A1

- [X] **采纳默认**：本构建只交付批 4 ①+② 与本仓 Antigravity 主循环实测；`OD-2` 保持 `open`；`TODO.md` 批 3 与批 4 总项保持 `[ ]`；仓根 3 份薄转发本轮不移入 `waste/`。

- **推理**：本仓无应用层构建测试链，自举只能核验工具适配与规则闭环，若提前关 `OD-2` 或删转发会误把自举当成外部业务仓实证。

---

### 2. 【分支与英文同步 · 单向门】直落 `main` 串行提交，改动中文 `SKILL.md` 当场补译 `en/` 与同步 4 宿主 🔴

**分级**：高风险·单向门 🔴 `〔置信:高〕` | **来源**：`L1` `§四`；`ADR-0025`（英文镜像）；铁律 8

- [X] **采纳默认**：在当前 `main` 按每个功能项完成即本地提交；每改一份中文分发文件立即同步 4 宿主，并在同批补译对应 `en/` 文件与打 `--stamp`，守住主干任意时刻全门禁全绿。

- **推理**：本仓 `pre-push` 勾子与 `i18n-check` 不允许主干留滞后译文，同批译毕可避免积累翻译漂移债。

---

### 3. 【棕地反提入口分层与防超预算】`design-Q/SKILL.md` 只留 3 行入口，细则外拆 `WORKFLOW-DETAILS.md` 🟡

**分级**：中风险·广影响 🟡 `〔置信:高〕` | **来源**：`L1` `§2.12`；`skill-budget-check.py` 基线；`HARNESS-RULES §8`

- [X] **采纳默认**：在 `skills/design-questionnaire/SKILL.md` 第 1 步仅增 3 行入口（无设计文档的老代码仓先走源码反提）；反提扫描步骤、产出模板与三档降级细则全部写入 `WORKFLOW-DETAILS.md` 新节；已有构想或旧设计文档则明文转引 `HARNESS-RULES.md` 第八节，绝不重造或建 `current/` 目录。

- **推理**：`design-questionnaire/SKILL.md` 现已达 `8.62 KiB`（距 `10 KiB` 警戒线仅余 `1.38 KiB`），细则外拆能兼顾规则完整与预算余量。

---

### 4. 【棕地反提最小产出形态】标准/严格复用 `PROJECT-OVERVIEW.md` + `CONTEXT.md`，轻量写入入口或 `L0` 🟡

**分级**：中风险·广影响 🟡 `〔置信:高〕` | **来源**：`L1` `§2.12`；`ADR-0037` 总览分家决议

- [X] **采纳默认**：在「标准 / 严格」档下，棕地源码反提生成或刷新 `PROJECT-OVERVIEW.md`（沿用快速入门形态：目录架构、已验证构建测试命令、提交惯例）与 `harness/CONTEXT.md` 最小领域词表草稿；「轻量」档跳过这两件，仅在项目入口文档或 `L0-vision` 补一节「现状基线」；两档均须经人确认后才出首波设计题。

- **推理**：复用新确立的总览格式与既有术语表，不新增第三种现状档案，避免日后多源漂移。

---

### 5. 【合并收口派生刷新联动】主钩放 `long-running-agent` 收尾清单，辅以 `project-state` 与 `retro-Q` 🟡

**分级**：中风险·广影响 🟡 `〔置信:高〕` | **来源**：`L1` `§2.12`；`skills/proj-overview/SKILL.md`

- [X] **采纳默认**：三处联动提醒刷新派生视图与词表：① `long-running-agent` 治理收尾表「严格」档加必核项、「标准」档加提示项（合并前检查刷新 `PROJECT-OVERVIEW.md` / `.html` 与 `CONTEXT.md`）；② `project-state` 的 `merge` 动作补注「同步核对派生视图与五项指纹」；③ `retro-questionnaire` 的 `RETRO-SKELETONS.md`「harness 体检」节补一条「检查总览指纹与词表滞后」。

- **推理**：把刷新钩子挂在功能合并与状态收口末端，不新增后台守护或强制阻塞，日常小改零摩擦。

---

### 6. 【`long-running-agent` 客观验证字段 `verification` 与反凑绿规则】🟡

**分级**：中风险·广影响 🟡 `〔置信:高〕` | **来源**：`L1` `§2.10`；`OD-19` 分层验证边界

- [X] **采纳默认**：在 `skills/long-running-agent/SKILL.md` 第 3/6 节及 `MULTI-WORKTREE.md` 新增可选对象字段 `verification`（含 `command`、`exit_code`、`verified_at`、`evidence`）；规定对「有构建或测试命令的代码项目」中新设或新置 `passes: true` 的特性，`command` 必须非空且 `exit_code == 0` 实测留底；严禁通过删改或放宽断言来凑通过；无构建链的文档项及存量历史特性免强补。

- **推理**：守住测试客观真值底线，同时不把无编译链的文档任务与历史旧账卡死。

---

### 7. 【`long-running-agent` `./harness/` 路径对齐核对与示例同步】🟡

**分级**：中风险·广影响 🟡 `〔置信:高〕` | **来源**：`L1` `§2.10`；`skills/long-running-agent/` 源码核查

- [X] **采纳默认**：复核 `skills/long-running-agent/` 中英文全部文件与示例，确认新项目默认落点均指向 `harness/feature_list.json` 与 `harness/progress.txt`，仅保留 `<!-- compat: ... -->` 兼容读取旧路径注释；同步升级 `MULTI-WORKTREE.md` 第二节 JSON 示例以纳入 `verification` 字段并保持纯度合规。

- **推理**：批 2 虽已迁移 `SKILL.md` 路径，但需逐件核对中英文与扩展手册一致，防止示例继续停在旧字段。

---

### 8. 【Antigravity 主循环实测验证范围与证据落盘】🟡

**分级**：中风险·广影响 🟡 `〔置信:高〕` | **来源**：用户实测目标；`OD-36` 证据边界

- [X] **采纳默认**：在本仓用 Antigravity（当前 `Google Gemini Hydrogen` 模型与 `extra high` 思考强度）走通 `design-questionnaire → grill-questionnaire → long-running-agent` 完整主循环，实测新增特性条目的 `feature_list.json`、`state-db.py` 登记、`state-check.py` 与 `skills-sync-check.py` 4 宿主同步，收口后写出实测报告至 `harness/design/cross-host-meta-methodology/antigravity-loop-evidence.md`（写明未测 hooks 与未跨出外部仓边界）。

- **推理**：为 Antigravity 宿主适配留下可核查的一手工具原语与预算实录，同时严守不夸大证据等级的边界。

---

### 9. 【阶段拆分（反推 `feature_list` 来源）】拆为 4 条串行独立可测功能项 🟡

**分级**：中风险·广影响 🟡 `〔置信:高〕` | **来源**：`STAGE-SKELETONS` L2 必含；`feature_list.json` 当前末号 `F096`

- [X] **采纳默认**：后续规划段拆为严格串行的 4 步：① 棕地源码反提入 `design-Q` 与 `host-bootstrap` 并同步 4 宿主；② 合并收口派生刷新联动入 `long-running` / `project-state` / `retro-Q` 并同步 4 宿主；③ `long-running` `verification` 与 `./harness/` 对齐升级并同步 4 宿主；④ 补译变动 `en/` 文件、跑通 8 道总门禁与状态登记并落盘 Antigravity 实测报告（树节点维持「活跃」）。

- **推理**：按四块职责拆分可确保每步都能单独跑通预算与同步检查，减小单步失手回滚面。

---

## 低风险批量区（低风险·双向门 🟢 + 纯执行 ⚪）

> 本节无逐条复选框，确认整包后仅在底部勾选一处即可；个别异议填进「挑出:」。

- **B1 `host-bootstrap` 棕地桥接**：在 `skills/host-bootstrap/SKILL.md` 棕地介入步补一句「若目标仓无设计文档且将进入迭代，先触发 `design-questionnaire` 第 1 步棕地源码反提」。〔`L1` `§2.12`〕
- **B2 四宿主同步与预算零漂移**：每步修改中文分发文件后立即跑通 `skills-sync-check.py`（0 违规）与 `skill-budget-check.py --strict`（`SKILL.md` 均 `≤10 KiB`、`description` 合计 `≤2,500` 字、零单宿主硬编码）。〔`L1` `§2.7`；铁律 8〕
- **B3 仅项目侧技能流水留痕**：凡改动正文或参考件的 5 个 skill（`design-Q`、`host-bootstrap`、`long-running`、`project-state`、`retro-Q`），各自在仅项目侧 `CHANGELOG.md` 补记一条。〔`ADR-0024`〕
- **B4 状态机登记与归档收口**：新增的 `L2-build-batch3-4.md` 与 `antigravity-loop-evidence.md` 经 `state-db.py` 登记并更新 `archive/README.md`，保持 `cross-host-meta-methodology` 树节点「活跃」。〔`gate.py` 断言 ③〕
- **B5 失败回退纪律**：任一步若触发预算警阻或同步/门禁失败，即刻在当步内修通或回滚重做，绝不带着告警进下一步。〔`STAGE-SKELETONS` L2 必含〕
- **B6 同步刷新 `TODO.md` 观察注记**：本轮收口后仅在 `TODO.md` 批 4 说明补充「①②已在 Antigravity 自举实测，③待外部业务仓实跑」，保留未勾选态。〔`L0` 验收 10〕

- [X] 整包采纳上述全部默认

挑出（可选，一行一条；挑出项转 W01 深究，其余随整包落盘）：
挑出:

---

## 补充声明

<任何想补充的话，例如分段卡片阅读感受、增删范围等……没有请留空，处理时必读>

---

## 影子分歧（独立反方红队 diff · 全部默认 `[ ]` 不预勾）

> **阅读与操作说明**：独立子代理已逐行核查 `gate.py`、`state-db.py`、`state-check.py`、`audit-check.py` 与 `skill-budget-check.py` 源码。`#1`、`#2`、`#3`、`B1`、`B3` 大方向一致，红队在 **6 处方案细节** 上提出极简纠偏，并额外抓出 **6 条源码实测盲点**（主代理已复核原文属实）。勾选下方复选框即改采红队建议，留空则维持主区原倾向。

| 条目                  | 影子红队立场（含源码实据）                                                                                                                                                                 | 主区当前倾向                              | 一句核心差异                                     |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------- | ------------------------------------------------ |
| **#4** 棕地载体       | `ADR-0037` 已锁 `.md` 不放长列表且 `audit-check.py:282` 缺 `.html` 会报警；应三档裁剪为「入口/术语按需落盘」，启双视图须 `.md+.html` 成对出，并按 `ADR-0021` 对准 `L1 §2.12`               | 复用 `PROJECT-OVERVIEW.md` + `CONTEXT.md` | 避免单写 `.md` 与总览双格式决议打架              |
| **#5** 合并联动       | 核实 `state-db.py:986` **并无 `merge` 子命令**（靠手编 `state.json` + `re-import`），只写树合并说明与 `long-running` / `retro` 提醒                                                        | 写 `project-state` `merge` 原语加注       | 纠正不存在的子命令假设，零新命令                 |
| **#6** 验证触发时机   | `L1 §2.10` 要「新创建」即填 `exit_code==0` 在规划期逻辑矛盾；应改**「置 `passes: true` 时必填」**、按「有可执行检验命令」界定，并正视 `pre-push:82` 的 `HB_SKIP_TESTS=1`                   | 新设或新置 `passes: true` 时且区分代码仓  | 消解先验无码逻辑悖论，覆盖本仓门禁               |
| **#7** 特性表现实字段 | 实测 `feature_list.json` 后 `45` 条已丢弃 `description`/`category`/`priority` 而用 `name` + `created_at`（`state-check.py:252` 依赖），需同步修正文档表格与 `MULTI-WORKTREE` 示例          | 只提核对 `./harness/` 与 `verification`   | 顺手修掉长期存在的文档与文件字段脱节             |
| **#8** 实测证据载体   | 不另建独立 `antigravity-loop-evidence.md`，直接用归档问卷 + `feature_list.json` + `progress.txt` + `STATUS-LOG` / `OD-2` 留痕即足                                                          | 新建 `antigravity-loop-evidence.md`       | 极简零加新文件，免多份文档双写                   |
| **#9** 阶段拆分粒度   | 极简拆 **3 步**：跨工具棕地规则＋`en/` → `long-running` 合并改造＋`en/` → 归档＋状态库＋终验报告，避免同改两次 `long-running` 与两次回译                                                   | 拆为 4 步（`long-running` 横跨第 2/3 步） | 消除同文件改两遍与重复回译 `--stamp` 浪费        |
| **B4/B5** 状态与回滚  | 活跃问卷**不可**提前 `register`（缺 `mv` 且 `retire` 无 `waste.log` 会阻断 `exit 2`）；`state.json` 需扩 `links.feature_list` 防 `assert4` 提醒；回滚推全局需加 `--force`（`gate.py:181`） | 只写统一登记与局部回退                    | 补齐实操必踩的 `assert4`/`assert6` 与 `mtime` 坑 |
| **B6** 待办防报错     | 维持 `TODO.md:18` 未勾时，进展注记**严禁在括号外写 `F097–F099` 等裸编号**（`audit-check.py:240` 会因全 `passes: true` 报阻断 `exit 1`）                                                    | 注记说明①②已过③待外仓                     | 防 `audit-check` 把未勾大任务上的子编号误报违规  |

### 增量采纳区（全部默认 `[ ]`；留空 = 维持主区，勾选 = 改采红队更简/修补方案）

- [X] **改采影子 #4**（按 `ADR-0037` 与 `audit-check.py:282` 校准棕地载体：轻量只进对话与 `L0`，标准/严格按需写 `CONTEXT` 与双视图成对刷新，并记录 `L1 §2.12` 对准注记）
- [X] **改采影子 #5**（确认 `state-db.py` 无 `merge` 子命令，只在 `project-state/SKILL.md` 树合并说明补提醒，不虚构命令行）
- [X] **改采影子 #6**（把 `verification` 必填锚定为「`passes` 置 `true` 时」且按「有可执行校验命令」界定，同时记录 `HB_SKIP_TESTS=1` 旁路边界）
- [X] **改采影子 #7**（同步修正 `long-running-agent/SKILL.md` 字段表与 `MULTI-WORKTREE.md` 示例为现行 `name` + `created_at` + `verification`）
- [X] **改采影子 #8**（不新建 `antigravity-loop-evidence.md`，改由归档问卷、`progress.txt`、`STATUS-LOG.md` 与 `OD-2` 补注承载 Antigravity 实测证据）
- [X] **改采影子 #9**（合并为 3 条串行 feature：跨工具规则 → `long-running` 一次改完与回译 → 归档/状态库/8 门终验，免两次改同一文件）
- [X] **改采影子 #B4/B5/B6**（采用实操防坑规约：活跃问卷不提前 `register`、扩写 `links.feature_list`、`sync-skills --force` 回滚、且 `TODO` 不写裸 `F` 编号）

### 整体遗漏盲点（全部默认 `[ ]`；勾选 = 直接纳入 `L2-build-batch3-4.md` 施工规格）

- [X] **盲点 1 纳入处理**：正视 `gate.py:230` 把 `state-check` `exit 1` 视为整体非零而在未归档时卡死 `pre-push`（收口前必须归档问卷并清零 `assert3/4`）
- [X] **盲点 2 纳入处理**：在 `#3`/`#B1` 补充 `WORKFLOW-DETAILS.md` 与 `RETRO-SKELETONS.md` 不计 `10 KiB` 上限但全受 `PURITY_PATTERNS` 纯度正则检查（禁日期/旧工具名/`F0xx`）
- [X] **盲点 3 纳入处理**：若选 `8` 原案或保留 `B2` 提示，同步核实 `pre-commit`（`SKILL.md` 已在列）与 `pre-push` 对 `skills-sync-check` 的分工，修改分发件后立刻手动跑 `gate.py sync-skills --from-repo`

---

## 处理报告 · L2-build-batch3-4 W00（2026-12-18 · 已确认落盘归档）

- **落盘去向**：全部条款一次性落盘至 [L2-build-batch3-4.md](../../../design/cross-host-meta-methodology/L2-build-batch3-4.md)（五必含与 `3` 条串行 feature `F097–F099` 就绪），并按 `ADR-0021` 在 [L1-contract](../../../design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) `§2.10` / `§2.12` 补记局部对准注记（无需升 `W01`）。
- **白名单自动决策清单（`D1–D3` 整包确认）**：`D2` 本波归档本卷与影子卷并更新 `archive/README.md`（9→11）已执行并写入 `delegation-log.md`；`D1` 与 `D3` 待实现与收口节点触发时逐例执行记账。
- **默认采纳清单（主区维持默认，经确认点 `A1` 放行）**：`#3`（`design-Q` 轻入口 + `WORKFLOW-DETAILS.md` 外拆防 `10 KiB` 超限 + 不进 `HARNESS-RULES §8`）、`B1`（`host-bootstrap` 一句桥接）、`B2`（当步 4 宿主同步 + `--strict`）、`B3`（仅项目侧 `5` 个 skill `CHANGELOG` 留痕）。
- **单向门人工显式确认**：`#1`（只跑批 4 ①+② 与 Antigravity 主循环实测，保持 `OD-2` `open`、薄转发暂不退役、批 3/4 不提前勾销）与 `#2`（直落 `main` 串行提交、中文改完当场补译 `en/` 与 `--stamp`）均经人亲手勾选 `[X]` 复核确认。
- **影子覆写与盲点吸收（覆写 `7/7`、盲点 `3/3`）**：采纳红队 `#4`（`ADR-0037` + `audit-check` 双视图成对刷新规则）、`#5`（纠正 `state-db` 无 `merge` 子命令）、`#6`（`verification` 锚定 `passes: true` + `HB_SKIP_TESTS=1` 禁区）、`#7`（`feature_list` 对齐 `name`/`created_at`）、`#8`（不另立 `antigravity-loop-evidence.md`，归口归档/日志/`OD-2`）、`#9`（合并为 `3` 步 `F097–F099`）、`#B4/B5/B6`（活跃问卷禁提前 `register`、扩 `links.feature_list`、`--force` 回滚、`TODO` 禁括号外裸 `F` 编号）及盲点 `1–3`。
- **统计与预勾设防核对**：主区预勾取消默认率 `0%`（`0/7`），批量区挑出率 `0%`（`0/6`）；因尾部改采红队 `7/7` 且吸收盲点 `3/3`、单向门 `2/2` 亲手勾选，本轮并非无脑盖章，但按 `TODO.md`「预勾设防观察」纪律**如实提示**：连续波次出现主区零取消，后续可按需开启一轮无预勾对照。
- **未验证假设台账**：① `Antigravity` `.agents/hooks.json` 新会话实测仍 `pending`（本轮明确不纳入）；② 外部业务仓多宿主实测与 `pre-push` `HB_SKIP_TESTS=1` 旁路影响留待 `OD-2` 外仓实战观察。
- **质量信号**：超 `60` 字中文段落句 `0` 条 / 超 `2` 代号句 `0` 条；影子与主推荐实质一致率 `53%`（`8/15`，含 `B1–B3`）。
