---
mode: feature
wave: 0
stage: L2-build-batch3-4
created: 2026-12-18
status: archived
role: shadow-review
---

# 影子评审卷 · L2-build-batch3-4 W00（去倾向化独立第二意见）

> **致独立反方红队评审**：
> 本卷已移除主问卷的所有预勾、`★推荐`、默认倾向与推理句。请先结合 `harness/CONTEXT.md`、`L0-vision`、`L1-contract` 与相关源码核实，先假设隐含主流设计存在过度工程、暗坑或与现有规则冲突，凭**实据**给出独立立场与一句理由，并补抓主卷遗漏盲点。

## 术语速查

- **批 4 ① / ② / ③**：① 棕地源码反提与合并刷新派生视图；② `long-running-agent` 的 `verification` 字段与 `./harness/` 对齐；③ 外部真实业务仓多宿主闭环。
- **OD-2**：跨工具可迁移性未决假设。
- **ADR-0037**：总览双视图分家（`.md` 快速入门 + `.html` 全量字典）与五项指纹保鲜决策。
- **薄转发脚本**：仓根 `scripts/` 下指向 `skills/*/scripts/` 的 15 行过渡脚本。

---

## 待评估决策点清单（主清单 1–9 + 批量项 B1–B6，均隐去倾向）

1. **范围与退场边界**：本轮于本仓用 Antigravity 执行批 4 ①+②，是否继续保持 `OD-2` 为 `open`、不勾销 `TODO.md` 批 3/4 总项、且暂不退役仓根 3 份薄转发？〔出处：`L0` 验收 10；`L1` `§2.5`/`§2.12`；用户 A1〕
2. **分支与英文镜像同步节奏**：在本仓执行时，是在当前 `main` 逐项本地提交并当场补译 `en/` 与打 `--stamp`，还是另切功能分支延后统一补译？〔出处：`L1` `§四`；`ADR-0025`〕
3. **棕地反提在 `design-Q` 中的落位与防重复**：`HARNESS-RULES.md` 第八节已有「无 `harness/` 旧档改造五步」且 `design-Q/SKILL.md` 正文现为 `8.62 KiB`，源码反提应放在哪里、如何防超预算及与第八节划界？〔出处：`L1` `§2.12`；`skill-budget-check.py`；`HARNESS-RULES §8`〕
4. **棕地反提最小产物形态与三档裁剪**：在「标准/严格」与「轻量」档下，无设计文档的老代码仓首次反提应产出到什么程度、写入哪些既有载体、如何确认？〔出处：`L1` `§2.12`；`ADR-0037`〕
5. **功能合并时的派生视图刷新机制**：如何在不引入定时守护或无端阻塞日常小提交的前提下，保证合并收口时刷新 `PROJECT-OVERVIEW.md`/`.html` 与 `CONTEXT.md`？应挂在哪些 skill 的哪个具体环节？〔出处：`L1` `§2.12`；`skills/proj-overview/SKILL.md`〕
6. **`long-running-agent` 客观验证 `verification` 规则设计**：`verification` 对象应放在什么 schema 位置、何时必填、何时可免、如何防止 AI 修改/跳过测试断言凑通过且不误伤本仓既有 96 条旧条目或文档任务？〔出处：`L1` `§2.10`；`OD-19`〕
7. **`long-running-agent` `./harness/` 路径全面核对**：除了 `SKILL.md`，`MULTI-WORKTREE.md` 与 `en/skills/long-running-agent/` 是否还需哪些具体修订与兼容保留？〔出处：`L1` `§2.10`；现有源码〕
8. **Antigravity 主循环实测验证边界与证据形式**：在本仓 `Antigravity`（`Hydrogen` + `extra high`）跑完 `design-Q → grill-Q → long-running` 时，能实证什么、不能宣称什么、应留什么文件证据？〔出处：实测目标；`OD-36`〕
9. **批 4 ①+② 的 `feature_list` 阶段拆分粒度**：应拆成几条独立可测的功能项，依赖顺序、每步 DoD 与回归边界如何划定？〔出处：`STAGE-SKELETONS`；`harness/feature_list.json`〕
10. **B1–B6 辅助收尾项逐条复核**：
    - B1 `host-bootstrap/SKILL.md` 棕地桥接写法；
    - B2 四宿主实时同步与 `skill-budget-check.py --strict` 检查时机；
    - B3 各 skill 仅项目侧 `CHANGELOG.md` 留痕列表；
    - B4 `state-db.py` 登记与 `cross-host-meta-methodology` 状态树不 `merge` 纪律；
    - B5 失败回退预案；
    - B6 `TODO.md` 批 4 进度注记更新粒度（不提前勾 `[x]`）。

---

## 独立反方红队评审全文（`c62776b1`，2026-12-18）

### 1–10 题立场与出处理由

1. **范围与退场边界** — **立场**：保持待决项 `OD-2` 为 `open`，不勾销 `TODO.md` 批 3 与批 4 总项，且暂不退役仓根 3 份薄转发脚本。
   - **理由**：本仓无应用层编译测试链，单宿主在本仓跑通 ①+② 不满足真实多模块代码仓 ≥ 2 宿主硬验收（`L0` 验收 10、`AGENTS.md` 仓库定位），批 3 中 Antigravity 原生钩子也仍为 `unverified`（`harness/state/state.json:1890`），且 `README.md:145,157` 与 `en/README.md:153,165` 仍有活链接指向仓根薄转发（`scripts/i18n-check.py:126` 强制校验链接存在，退役即断链）。
2. **分支与英文镜像同步节奏** — **立场**：在当前 `main` 分支逐项本地提交，并当场回译变动中文源、先写中文再写英文并打 `--stamp`，不另切功能分支延后补译。
   - **理由**：`L1 §四` 仅对批 1–2 集中翻修全部 11 个 `SKILL.md` 特批过分支延后，本轮仅改 `TRANSLATABLE`（`scripts/i18n-check.py:46-57`）中 2–4 个 `SKILL.md` 而不改参考文件；且本仓已装入 `.git/hooks/pre-push:58` 强跑 `scripts/gate.py check`（`i18n-check` 不通过直接阻断推送），延后只会无故触发阻塞或违背「按批同步」。
3. **棕地反提在 `design-Q` 中的落位与防重复** — **立场**：`skills/design-questionnaire/SKILL.md` 仅在「探索与验证」节追加 ≤ 2 行路由指针，反提详规全进 `WORKFLOW-DETAILS.md` 新节，**不写进** `HARNESS-RULES.md §8`。
   - **理由**：实测 `design-questionnaire/SKILL.md` 正文已达 `8831 B`（`8.62 KiB`），距 `10 KiB` 警戒线仅剩 `1409 B` 余量（`scripts/skill-budget-check.py:50,210`），而 `WORKFLOW-DETAILS.md` 不计入正文体积阈值；`HARNESS-RULES.md §8` 专管「已有构想或设计文档向分层架构映射（AI 零代写）」，与源码反提职责正交。
4. **棕地反提最小产物形态与三档裁剪** — **立场**：否定 `L1 §2.12`「标准/严格档向 `PROJECT-OVERVIEW.md` 塞构建命令与提交惯例」的旧口径，改以校准确认摘要 + 已有载体轻量落盘按三档裁剪。
   - **理由**：`L1 §2.12` 写于 `ADR-0037` 之前，现行 `skills/proj-overview/SKILL.md:23-27` 已锁定 `.md` 只作 5 分钟快速入门，且 `scripts/audit-check.py:282-290` 检测到缺 `.html` 或缺五项指纹会持续提醒；故轻量档零新建文件（只进对话校准与 `L0-vision` 现状节），标准/严格档按需写 `CONTEXT.md` 与 `AGENTS.md`（若启双视图须 `.md/.html` 同步生成）。
5. **功能合并时的派生视图刷新机制** — **立场**：主挂 `skills/long-running-agent/SKILL.md` §7「治理收尾固定项」表，辅挂 `project-state/SKILL.md` 树合并说明与 `RETRO-SKELETONS.md` §5；不新增 `state-db merge` 子命令，也不挂提交钩子硬拦截。
   - **理由**：`skills/project-state/scripts/state-db.py:986-1004` 无 `merge` 子命令（树状态合并靠手编 `state.json` + `re-import`）；`scripts/audit-check.py:280-303` 已靠五项指纹做非阻断保鲜提醒。
6. **`long-running-agent` 客观验证 `verification` 规则设计** — **立场**：`verification` 作为 feature 顶层可选对象，**仅在将 `passes` 置为 `true` 时必填**；免填判据改按「是否存在可执行校验命令」而非「代码仓 vs 文档仓」，历史 96 条旧条目不溯及。
   - **理由**：`L1 §2.10:177` 要求「新创建」条目即填 `exit_code == 0` 在规划段尚未写码时逻辑矛盾；同时必须正视 `pre-push:82` 的 `HB_SKIP_TESTS=1` 跳过后门。
7. **`long-running-agent` `./harness/` 路径全面核对** — **立场**：除 `SKILL.md` 外，在 `MULTI-WORKTREE.md` 补全带 `verification` 与 `name`/`created_at` 的示例 JSON，英文仅回译 `--stamp` `en/skills/long-running-agent/SKILL.md`，三个通用脚本与 `HARNESS-RULES §6` 无需再改。
   - **理由**：`harness/feature_list.json` 后 `45` 条（`F052–F096`）已改用 `name` + `created_at`（`state-check.py:252` 依赖），需同步修正 `SKILL.md:36-45` 字段表。
8. **Antigravity 主循环实测验证边界与证据形式** — **立场**：仅宣称验证了「单宿主在本仓非代码任务上的主循环可执行性与抽象短句调度」，严禁关闭 `OD-2` 或宣称原生钩子生效；不另建独立实战报告文件，直接用归档问卷、`feature_list.json`、`progress.txt` 与 `STATUS-LOG` / `OD-2` 留痕。
   - **理由**：工作区无 `.agents/hooks.json`，且按 `OD-36` 证据边界，单仓单模型只算流程冒烟，避免冗余文件。
9. **批 4 ①+② 的 `feature_list` 阶段拆分粒度** — **立场**：极简拆分为 3 条串行功能项（`F097` 批 4 ①＋`en/` → `F098` 批 4 ②合并修订＋`en/` → `F099` 归档/留痕/状态机/8 门终验），免同文件两度修订与两度回译。
10. **B1–B6 辅助收尾项**：B1 只在 `host-bootstrap/SKILL.md` 加 1 句路由提示；B2 每次改后立即跑 `gate.py sync-skills --from-repo` 与 `skill-budget-check --strict`；B3 仅项目侧 `CHANGELOG.md` 记实际改动 skill；B4 扩写 `links.feature_list` 防 `assert4` 提醒、活跃问卷不提前 `register`；B5 回滚重推加 `--force` 破除 `gate.py:181` `mtime` 拒绝；B6 `TODO.md:18` 不勾且不写括号外裸 `F` 编号防 `audit-check.py:240` 阻断 `exit 1`。

### 源码实测盲点清单（6 条）

1. `scripts/gate.py:230,239` 把 `state-check.py` `exit 1` 计入总返回码并在 `.git/hooks/pre-push:58` 阻断推送，未归档问卷会导致 `assert3` 返回 `1`。
2. `state-db.py:986-1004` 无 `merge`/`mv` 子命令；`state-check.py:252`（`assert4`）要求新增 feature 覆盖 `links.feature_list`；`state-check.py:369`（`assert6`）禁止无 `waste.log` 实体 `retire`。
3. `L1 §2.12:195` 单写 `.md` 放构建命令与 `ADR-0037` / `audit-check.py:282-290` 冲突，须按 `ADR-0021` 对准。
4. `L1 §2.10:177` 新创建即必填 `exit_code == 0` 的时序矛盾 + `feature_list.json` `name`/`created_at` 与 `SKILL.md:36-45` 字段脱节。
5. `WORKFLOW-DETAILS.md`/`RETRO-SKELETONS.md`/`MULTI-WORKTREE.md` 豁免 `10 KiB` 上限但受 `PURITY_PATTERNS` 检查；`hook-templates/git/pre-push:82` 含 `HB_SKIP_TESTS=1` 旁路。
6. `scripts/gate.py:181` 全局侧 `mtime` 较新时拒绝静默覆盖（回滚须 `--force`）；`scripts/audit-check.py:240-244` 禁止未勾 `- [ ]` 待办行括号外只列已 `passes` 的 `F` 编号。
