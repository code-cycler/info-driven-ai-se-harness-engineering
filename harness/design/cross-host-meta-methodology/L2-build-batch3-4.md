# L2-build-batch3-4.md · cross-host-meta-methodology（批次 4 ①+② 构建层）

> **导览**：
> ① **本层位置与职责**：构建层（`L2`，第二份）——定义 `cross-host-meta-methodology` 批次 4 前半段（① 棕地源码反提与派生视图刷新联动、② `long-running-agent` 路径核对与 `verification` 客观验证）及本仓 Antigravity（`Google Gemini Hydrogen` + `extra high`）主循环实测闭环的精确拆分、改点、接口规格、脚本化验收与回滚预案。
> ② **覆盖范围**：承接已落地的批次 3（`f93ed55` 双层门禁模板 + `H2` 四宿主探测）现状，按 2026-12-18 入口校准 **A1** 范围聚焦本仓内能完成实证的批 4 ①+② 与 Antigravity 主循环实测；**批次 4 ③（真实多模块业务仓跨宿主闭环）、`Antigravity` 原生 `.agents/hooks.json` 新会话复测、勾销 `TODO.md` 批 3/4 总项、关闭 `OD-2` 及退役仓根 3 份薄转发（[L1 §2.5](L1-contract-cross-host-meta-methodology.md)）明确留待外仓实战阶段执行**。
> ③ **上下游依赖**：上游受 [L0-vision](L0-vision-cross-host-meta-methodology.md)（验收 7–10）、[L1-contract](L1-contract-cross-host-meta-methodology.md)（`§2.5`/`§2.10`/`§2.12` 及其 `ADR-0021` 对准注记）与 [ADR-0037](../../adr/0037-human-context-ergonomics-and-overview-split.md) 约束；下游直接作为 `long-running-agent` 规划段反推 `feature_list.json`（`F097–F099`，3 条串行功能项）的唯一构建源。
> ④ **契约项声明**：每步修改分发文件后当场同步 4 宿主（`gate.py sync-skills --from-repo` + `skills-sync-check.py`）、当场严卡 `skill-budget-check.py --strict`（含 `PURITY_PATTERNS`）、同批补译变动 `en/` 文件 `--stamp`，以及「不把本仓自举伪充作外仓 `OD-2` 实证」为本阶段实现期硬约束。
>
> **问卷留痕**：[L2-batch3-4 W00](../../questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L2-build-batch3-4-w00.md)（分段卡片 + 预勾 + `D1–D3` 整包启权，主清单两项单向门 `1/2` 亲手勾选，`#3` 与 `B1–B3` 维持默认，尾部改采红队 `7/7` + 纳入源码盲点 `3/3`）/ [L2-batch3-4 W00-shadow](../../questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L2-build-batch3-4-w00-shadow.md)；[grill-W01](../../questionnaires/archive/cross-host-meta-methodology/grill-cross-host-meta-methodology-batch3-4-w01.md)（2026-12-18 `D1–D9` 8 题全选 ★推荐，0 跑偏 0 逃生舱，经人授权回灌修订 `R1–R8`）。

---

## 一、分支策略、基线事实与阶段拆分（3 条串行 Feature）

### 1.1 分支、英文同步与既有现状边界

- **工作分支**：直接在当前 `main` 分支按每个功能项串行完成即本地提交（`D1` 白名单授权，永不自动 `git push`，`push` 仍走 `OD-1` 三道人工审查门）。
- **当场同批补译 `en/`**：本批仅改动白名单 `TRANSLATABLE` 中少数几个 `SKILL.md`（不涉及全家族 11 份大改），每次中文 `SKILL.md` 定稿即遵循「先改 zh、后改 en、再跑 `python3 scripts/i18n-check.py --stamp`」完成当步译文闭合，确保任意提交后 `pre-push` `gate.py check` 均绿。
- **规划先扩状态映射（grill R2）**：在 `long-running-agent` 规划段向 `harness/feature_list.json` 写入 `F097–F099` 时，当场将 `state.json` `links.feature_list` 扩为 `F081–F099` 并 `re-import`，消除 `assert4` 在 `F097`/`F098` 期间误报 `exit 1`；且 `F097`、`F098` 提交前均先跑通 `gate.py check` 补足 `pre-commit` 未查同步与英文镜像的空窗（grill R5）。
- **继承批次 3 与 `ADR-0037` 既有基线**：
  - `.git/hooks/{pre-commit,pre-push}` 已装入本仓（保留原 `commit-msg`）；`hook-templates/agents/` 已在位（`Antigravity` `.agents/hooks.json` 未装本仓、维持 `unverified`）。
  - `skills/design-questionnaire/SKILL.md` 当前 `8.62 KiB`（距 `10 KiB` 警戒线仅余 `1409 B`）；`WORKFLOW-DETAILS.md`、`MULTI-WORKTREE.md`、`RETRO-SKELETONS.md` 免 `10 KiB` 体积阈值但全量受 `scripts/skill-budget-check.py` 的 `PURITY_PATTERNS` 检查。
  - `harness/feature_list.json` 后 `45` 条（`F052–F096`）现行 schema 为 `id` / `name` / `steps` / `passes` / `last_tested` / `notes` / `created_at`（`state-check.py:252` 依赖 `created_at`）。

### 1.2 三条串行 Feature 拆分与依赖链

```mermaid
flowchart LR
    F097["F097 · 棕地源码反提 + 派生刷新跨工具规则<br/>(design-Q / host-bootstrap / project-state / retro-Q + 对应 en/)"] --> F098["F098 · long-running-agent 合并一次改毕<br/>(verification + ./harness/ + 现实字段 + 合并刷新 + en/)"]
    F098 --> F099["F099 · 归档 / 双侧 CHANGELOG / state 扩写 / 8 门终验<br/>(含本仓 F097-F099 首次自填 verification 与 Antigravity 实测证据)"]
```

| 序号 | Feature ID | 阶段核心交付物（独立可测） | 对应 L1/L0 锚点 |
|---|---|---|---|
| 1 | **F097** | 跨工具「棕地源码反提」与「合并刷新协同挂钩」入 `design-Q`、`host-bootstrap`、`project-state`、`retro-Q`，补译变动 `en/SKILL.md` 并 4 宿主同步过门 | `L1 §2.12`（含 `ADR-0037` 对准）；批 4 ① |
| 2 | **F098** | `long-running-agent` 一次完整升级（`verification` 规则 + 防作弊 + 现行 `name`/`created_at` 字段表 + `./harness/` 核对 + 收尾表派生刷新挂钩 + `MULTI-WORKTREE.md` JSON 示例），补译 `en/SKILL.md` 并 4 宿主同步过门 | `L1 §2.10` & `§2.12`；`OD-19`；批 4 ② |
| 3 | **F099** | 5 家改动 skill 仅项目侧 `CHANGELOG.md` 留痕、问卷归档并登记入库、手编扩写 `state.json` `links.feature_list`（保持「活跃」不 `merge`）+ `re-import`、`OD-2`/`TODO`/`STATUS-LOG`/`CHANGELOG`（`en/` `--stamp`）诚实记录 Antigravity 主循环实测证据、全量 `gate.py check` 8/8 `PASS` + `F097–F099` 自证 `verification` | `L0` 验收 8–10；`OD-2`；`OD-36` |

---

## 二、逐阶段详细设计

### 阶段 1 · `F097`：棕地源码反提 + 派生刷新跨工具规则与 `en/` 同步

1. **`skills/design-questionnaire/`（防超 10 KiB 警戒与边界正交）**：
   - `SKILL.md` 第 1 步「探索与验证」仅增 ≤ 2 行路由指针：若项目无设计文档且为既有代码仓，`feature` 模式须先按 `WORKFLOW-DETAILS.md` 对应章节执行「棕地源码反提」（若已有旧构想或设计文档，改按 `doctor-harness` 的 `HARNESS-RULES.md` 第八节映射）。
   - `WORKFLOW-DETAILS.md` 新增独立节「棕地源码反提（无设计老代码仓接入前置）」，严格遵守 `PURITY_PATTERNS`（禁日期、`F0xx`、仓外 `../../` 链与单宿主工具名）：
     - **反提 4 步动作（与入口校准合停 · grill R4）**：① 扫描代码目录与配置文件识别模块边界及入口；② 查找并**实测可运行**的构建、测试或门禁命令；③ 提取提交约定与核心领域词（≤ 15 条）；④ 将反提摘要与实测命令直接并入 `design-Q` 第 2 步「入口校准闸门」同屏呈示，人一次拍板后即出 `W00`（消除双停确认疲劳）。
     - **三档裁剪产出（职责边界明确 · grill R3）**：
       - **轻量档**：零新建治理文件，仅在当前对话校准，并写入项目入口文档或 `L0-vision` 的「现状基线」小节；
       - **标准 / 严格档**：`design-Q` 仅负责直出 `CONTEXT.md` 最小领域词表草稿与入口文档（`AGENTS.md` / 宿主约定的项目入口）运行命令说明；若目标仓已启用或要初始化总览双视图，只写明「**委托调用 `proj-overview` 技能成对生成/刷新 `PROJECT-OVERVIEW.md`（快速入门）与 `.html`（含五项指纹）**」，绝不让 `design-Q` 跨边界手写 HTML 且绝不建 `current/` 中间目录。
2. **`skills/host-bootstrap/SKILL.md`（纯路由桥接）**：
   - 在棕地模式进入步骤（第 4–5 步）加 1 句提示：遇到尚无设计文档的老代码仓且准备进入新功能设计时，先引导执行 `design-questionnaire` 第 1 步「棕地源码反提」，越界细则留归原属 skill。
3. **`skills/project-state/SKILL.md`（超薄 1 句微钩 · grill R1）**：
   - 在「树组」`merge` 语义说明末尾仅补 1 句微钩：通过手编 `state.json` 将树节点置为 `合并` 并 `re-import` 后，标准/严格档同步复核总览五项指纹与 `CONTEXT.md`（不虚构不存在的 `state-db.py merge` 子命令）。
4. **`skills/retro-questionnaire/RETRO-SKELETONS.md`（超薄 1 句微钩 · grill R1）**：
   - 在「5. harness 体检」节仅补 1 条微钩：顺检总览双视图（五项指纹）与 `CONTEXT.md` 是否因近期合并而滞后（遵守 `PURITY_PATTERNS`）。
5. **同批英文回译与同步**：
   - 仅回译实际变动的 `en/skills/{design-questionnaire,host-bootstrap,project-state}/SKILL.md`（各自先改 zh 后改 en）并执行 `i18n-check.py --stamp`（`WORKFLOW-DETAILS.md` 与 `RETRO-SKELETONS.md` 不在 `TRANSLATABLE`）。
   - 执行 `python3 scripts/gate.py sync-skills --from-repo --dry-run` 核对无误后实跑同步，并验证 `skills-sync-check.py` 与 `skill-budget-check.py --strict`（含 `design-questionnaire/SKILL.md` 仍 ≤ 10 KiB）。

### 阶段 2 · `F098`：`long-running-agent` 合并一次升级与 `en/` 同步

1. **`skills/long-running-agent/SKILL.md`（严格硬控正文 `≤ 9.2 KiB` · grill R7/R8）**：
   - **第 2 节 / 第 4 节路径复核**：确认新项目默认全部写 `harness/feature_list.json` 与 `harness/progress.txt`，仅保留合法 `<!-- compat: ... -->` 旧路径兼容注记；移除任何残余旧字段或路径歧义。
   - **第 3 节字段表对齐现实与就地括注（grill R7）**：以现行 `feature_list.json` 后 45 条实际字段重构字段表——`id`、`name`（兼容 `description`）、`steps`、`passes`、`last_tested`、`notes`、`created_at`（状态机时间线覆盖校验依赖）及新增可选对象 `verification`（客观验证字段，就地用白话解释四键：`command`、`exit_code`、`verified_at`、`evidence`；不增 `CONTEXT.md` 词条）。
   - **第 6 节端到端门控与反作弊强化（grill R5/R6）**：
     - 明定 **`verification` 必填触发点**：对存在可执行检验命令（构建、测试或统一门禁脚本）的项目，**在将条目 `passes` 置为 `true` 时**必须填写 `verification`（`command` 非空且真实运行后 `exit_code == 0`、`verified_at` 为 ISO 时间、`evidence` 摘录关键统计）；规划段新建 `passes: false` 条目时允许不填或置 `null`；无可执行校验命令的任务与存量历史条目豁免强补。
     - 明定 **反凑绿与防旁路铁律**：禁止通过删减、注释、`skip` 或放宽测试断言来换取 `exit_code == 0`；禁止使用如 `HB_SKIP_TESTS=1` 类临时跳过环境变量后的运行结果来填报 `passes: true`（同步在 `skills/host-bootstrap/HOOKS-GUIDE.md` 对应行补记 1 句禁例）；改前先审 `git diff` 中的测试文件变化作为人工复核线索（并留存 `OD-19` 升格重访触发条件：若复现未实测标完成或跳过旁路凑绿，即升格 `state-check.py` 机械校验）。
   - **第 7 节「治理收尾固定项」表**：在「严格档」必行清单增补「合并收口时确认刷新派生双视图（`PROJECT-OVERVIEW.md`/`.html` 五项指纹）与 `CONTEXT.md`」；「标准档」增补「提醒核对总览与术语表是否需刷新」；「轻量档」保持跳过。
2. **`skills/long-running-agent/MULTI-WORKTREE.md`**：
   - 将第 2 节 `harness/feature_list.json` JSON 示例更新为现行推荐字段（含 `name`、`created_at` 与完整的 `verification` 示例对象，严守 `PURITY_PATTERNS` 不用实日期如 `2026-...`——占位用 `<ISO-8601>`）。
   - 在端到端测试标记示例块补 `verification` 通过与未测禁忌对比示例（含不依赖跳过开关实跑原则）。
3. **同批英文回译与同步**：
   - 先改 zh 后改 `en/skills/long-running-agent/SKILL.md` 并执行 `i18n-check.py --stamp`（不新增 `en/.../MULTI-WORKTREE.md`），运行 `gate.py sync-skills --from-repo --dry-run` → 正式同步，并跑通 `skill-budget-check.py --strict`、`skills-sync-check.py`、`i18n-check.py`。

### 阶段 3 · `F099`：归档、治理留痕、状态库收口与 Antigravity 全门终验

1. **仅项目侧 `CHANGELOG.md` 留痕（守 ADR-0024）**：仅向实际改动的 5 个 skill（`design-questionnaire`、`host-bootstrap`、`project-state`、`retro-questionnaire`、`long-running-agent`）的 `CHANGELOG.md` 追加一条结构化修订流水。
2. **问卷归档与后置入库（避开 `assert6` 阻断）**：
   - 活跃问卷在归档前**严禁提前运行 `state-db.py register`**；待设计/压测问卷全部处理完毕后统一置 `status: archived`、附加处理报告全文并移入 `harness/questionnaires/archive/cross-host-meta-methodology/`（`D2` 白名单）；更新 `archive/README.md` 份数（随实际文件数核对 `ls ... | wc -l`）。
3. **状态机补刷与白话投影（承 R2 前置扩写）**：
   - 因 `F081–F099` 已于规划段提前写入 `state.json` `links.feature_list`，`F099` 重点将 `meta.status_line` 与 `meta.next` 保持白话更新并维持树节点 `status: "活跃"`（绝不 `merge`），运行 `state-db.py batch-scan`（登记实测更新与归档件）与 `state-db.py re-import` 回流刷新 `state.md` 与 `TODO.md` / `AGENTS.md` `psm` 围栏。
4. **Antigravity 主循环实测四要素固定清单（grill R8 · 不新建冗余文件）**：
   - 在 `harness/OPEN-DECISIONS.md` `OD-2` 下与 `harness/STATUS-LOG.md` 按固定四要素写入实测记录：**① 宿主（`Antigravity`）② 模型与思考档（`Google Gemini Hydrogen` / `extra high`）③ 实测原语与通过闭环（`ask_question`、`invoke_subagent`、`design-Q → grill-Q → long-running` 与 `F097–F099`）④ 诚实未测边界（本仓无业务测试链、`.agents/hooks.json` 未挂载仍 `unverified`、未跨出外部仓，保持 `OD-2` 为 `open`）**。
   - 同步更新 `TODO.md`（保持批 3、批 4 均为 `- [ ]`；**批 4 注记仅写白话 progress，严禁在括号外写出 `F097–F099` 编号**防 `audit-check.py:240` 报错）、`harness/STATUS-LOG.md`、`harness/progress.txt`、`CHANGELOG.md` / `en/CHANGELOG.md`（`--stamp`）与 `delegation-log.md`。
5. **本仓首批 `verification` 自证 + 8 门终验**：
   - 在 `harness/feature_list.json` 把 `F097–F099` 设为 `passes: true` 时，**自身率先按新规格填写真实 `verification` 对象**（实跑命令、真实 `exit_code: 0`、时间戳与摘要输出，并保留历史 `F001–F096` 不改）。
   - 最终跑通 `python3 scripts/gate.py check --verbose` 返回 `exit 0`（8 项全 `PASS`，无任何未覆盖 `assert3/4` 提醒），并跑通三通用脚本与 `desensitize`/`audit-check` `--selftest`。

---

## 三、接口与文件契约规格

### 3.1 `verification` JSON 字段契约（向后兼容 `F001–F096`）

```json
"verification": {
  "command": "python3 scripts/gate.py check --verbose",
  "exit_code": 0,
  "verified_at": "<YYYY-MM-DDTHH:MM:SS+08:00>",
  "evidence": "gate 8/8 PASS, audit selftest 7/7 pass"
}
```

- **触发时机**：仅当将某 feature 的 `passes` 置为 `true` 时校验；存在可执行校验命令时 `command` 非空且 `exit_code == 0`；无可执行校验命令的任务与既往已标记条目免追补；`HB_SKIP_TESTS=1` 绕过后的退出码禁止用于填写 `verification`。本轮暂保持纯规则不改 `state-check.py`（可逆边界与升格信号已记 `OD-19` 重访触发条件 ④，grill R6）。

### 3.2 `skill-budget-check.py` 与引擎围栏静态规则

- `design-questionnaire/SKILL.md` 改动后正文严格控制 `< 10240 B`（当前 `8831 B`，≤ 2 行约增加 `150–250 B`，仍有 `> 1100 B` 安全余量）。
- `WORKFLOW-DETAILS.md`、`RETRO-SKELETONS.md`、`MULTI-WORKTREE.md` 不受 `10 KiB` 限，但禁止含 `202\d-\d{2}-\d{2}`、`F\d{3,4}`、`../../` 与单宿主名称（JSON 示例占位用 `<YYYY-MM-DDTHH:MM:SS+08:00>` 或 `<ISO-8601>`）。
- 本轮不修改 4 家问卷引擎 `<!-- engine-common:* -->` 公共围栏。

### 3.3 状态机与门禁防阻断交互契约

- `gate.py:230` 会将 `state-check.py` `exit 1` 并入总退出码而在未收口时令 `pre-push` 拦截；收口时通过「全部问卷先归档再 `batch-scan` + 扩展 `state.json` `links.feature_list` + `re-import`」保证 `state-check` 返回 `0`。
- 若施工中触发回滚，往全局侧恢复同步必须执行 `python3 scripts/gate.py sync-skills --from-repo --force`，防止 `gate.py:181` 因全局侧较新 `mtime` 报错 `1` 拒绝覆盖。

---

## 四、每阶段脚本化 DoD 与回归验证表

| 阶段 | 脚本化 DoD 命令与通过条件 | 回归防破坏核验 |
|---|---|---|
| **F097** | `python3 scripts/gate.py check --verbose`（含 `skill-budget-check --strict`、`skills-sync-check`、`i18n-check`、`desensitize`、`state-check` 全 `PASS` 0 违规） | `SKILL.md` 与 `WORKFLOW-DETAILS.md`/`RETRO-SKELETONS.md` 零触发 `PURITY_PATTERNS`；`design-Q` 委托 `proj-overview` 不手写 HTML；`state-db.py` 无虚构 `merge`；`F001–F096` 与 3 份薄转发零改动 |
| **F098** | `python3 scripts/gate.py check --verbose`（`long-running-agent/SKILL.md ≤ 9.2 KiB`，8 项全 `PASS` 0 违规） | 全局仅留 `<!-- compat: -->` 兼容注记；`SKILL.md §3` 对齐 `name`/`created_at`；`MULTI-WORKTREE.md` 含示例且纯度通过；`HOOKS-GUIDE.md` 补防跳过禁例；旧 `F001–F096` 无破坏 |
| **F099** | `python3 scripts/gate.py check --verbose`（8 项全 `PASS`，总退出码 `0`）；`python3 scripts/audit-check.py --selftest`（全绿）；`python3 scripts/desensitize.py --selftest`（全绿）；`python3 skills/project-state/scripts/state-check.py --selftest` 与 `harness-check.py --selftest`（全绿） | `harness/questionnaires/` 活跃区空（0 未归档触发 `exit 1`）；`TODO.md` 批 3/4 保持 `[ ]` 且括号外无裸 `F` 编号；`OD-2` 保持 `open`；`cross-host-meta-methodology` 树保持 `活跃`；`F097–F099` 均具真实非空 `verification` |

---

## 五、被否决替代方案（≥1）

| 否决方案 | 否决理由 |
|---|---|
| ① 在本轮一并关闭 `OD-2` 并退役仓根 3 份薄转发到 `waste/` | 本仓缺应用层编译/测试链，且 `README.md` 与 `en/README.md` 仍直链薄转发（`i18n-check.py` 会即刻报断链），违背 `L0` 验收 10 与 `L1 §2.5` 退场前置条件 |
| ② 新建 `state-db.py merge` 子命令 + 新建 `current/` 目录与独立 `antigravity-loop-evidence.md` 文件 | 人造额外命令与并行状态档案，增加维护与漂移税；复用现有 `re-import`、`CONTEXT.md`/双视图与归档/`STATUS-LOG`/`OD-2` 即满足全部诉求 |
| ③ 把棕地源码反提塞入 `HARNESS-RULES.md §8` 或全量写进 `design-questionnaire/SKILL.md` | `HARNESS-RULES §8` 专管「已有构想/设计文档映射」，与无文档源码反提正交；`design-Q/SKILL.md` 距 `10 KiB` 仅余 `1409 B`，硬塞必超预算警戒 |
| ④ 保持批 4 ① 与 ② 拆成 4–6 条碎片功能，分两次改写并翻译 `long-running-agent/SKILL.md` | 同文件既要挂合并派生刷新又要加 `verification`，合并在 `F098` 一次改毕与回译 `--stamp` 可砍半重复劳动且降低漂移面 |

---

## 六、依赖、失败回滚预案与 L2 自检

- **前置依赖与工具可用性**：`python3`、仓内 8 门统一脚本、`.git/hooks/{pre-commit,pre-push}`、全局 4 宿主安装目录与 `Antigravity` 当前运行态原生工具（`ask_question`、`invoke_subagent`）均已在本机实测就位。
- **失败回滚预案**：
  - 仓内提交出错：按独立 feature 提交粒度执行 `git revert <sha>`；
  - 全局 4 宿主回退：必用 `python3 scripts/gate.py sync-skills --from-repo --force`（绕过 `gate.py:181` 全局侧较新 `mtime` 拒绝保护）并复跑 `skills-sync-check.py` 归零；
  - 状态机异常：执行 `python3 skills/project-state/scripts/state-db.py init --rebuild` 从干净 `state.json` 重建 `state.db`。
- **L2 五必含自检**：① 阶段拆分与依赖链 ✅（§1.2 Mermaid + 3 条串行表） / ② 详细设计 ✅（§2 `F097–F099`） / ③ 接口规格 ✅（§3 `verification` schema + 纯度与状态防阻断契约） / ④ 每阶段脚本化 DoD + 回归核验 ✅（§4 全覆盖） / ⑤ 被否决替代方案 + 依赖与回滚 ✅（§5–§6）。
