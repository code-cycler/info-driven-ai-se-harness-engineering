# L2-build-batch1-2.md · cross-host-meta-methodology（批次 1–2 构建层）

> **导览**：
> ① **本层位置与职责**：构建层（L2，第一份）——定义「分几步建、每步精确改哪些文件、脚本接口与退出码如何定、跑什么命令算完成、失败如何回滚」。
> ② **覆盖范围**：[L1-contract](L1-contract-cross-host-meta-methodology.md) 中的模块 M1（宿主适配与共链拓扑）、M2（11 个 skill 本体瘦身、预算门禁与三档裁剪）、M3（3 个通用脚本自包含入包与计数回迁）、M6（影子双入口增量交互）、M7（本仓标准化与在途小批收口），对应总路线图的**批次 1 + 批次 2**。批次 3（双层钩子）与批次 4（对象层补位与业务仓跨宿主实战）按 L0 Q5-D 留待本批验收并销项 H1/H2 实测闸门后，在第二份构建文档 `L2-build-batch3-4.md` 中定稿。
> ③ **上下游依赖**：上游受 [L0-vision](L0-vision-cross-host-meta-methodology.md)（11 条硬验收）与 [L1-contract](L1-contract-cross-host-meta-methodology.md)（12 条 🔒 硬约束）严格约束；下游直接作为 `long-running-agent` 规划段反推 `feature_list.json`（10 条串行功能项）的唯一构建源。
> ④ **契约项声明**：本层 §四 每阶段脚本化 DoD、P2 单原子提交纪律与仓外改前快照双侧回滚规则为实现期硬约束，不得跳步或降标。
>
> **问卷留痕**：[L2-W00](../../questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L2-build-batch1-2-w00.md)（不预勾轮：主清单 11/11 + 批量区 6/6 + 尾部改采影子 9/9 + 源码盲点 5/5 全部显式勾选，按 L1 §2.11 线性阅读覆写规则以影子升级版为准，无 W01） / [L2-W00-shadow](../../questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L2-build-batch1-2-w00-shadow.md)（2026-12-08 L2 层闸门无补充定稿，2 条单向门与核心影子升级方案已复核确认）；2026-12-08 经 [grill-W01](../../questionnaires/archive/cross-host-meta-methodology/grill-cross-host-meta-methodology-w01.md) 压测回灌 R1、R3–R8。

---

## 一、总分支策略、改造前基线与阶段拆分（10 条串行 Feature）

### 1.1 分支、双轨回译与双侧回滚纪律（承影子 #1 + B5）

- **独立功能分支**：从当前 `main` 干净 HEAD 切出独立功能分支 `feat/cross-host-batch1-2`，串行推进全部 10 条 feature，每条至少 1 个独立 commit 并在过门后记录本地检查点 SHA；**合并 `main` 前严禁 `push` 或中途单批合入主干**。
- **`en/` 双轨边界**：
  - **P2 的 `en/` 路径重迁与断链机械修复必须随 P2 原子提交**（保证 P2 结束时 `i18n-check.py` 0 断链）；
  - 仅 P4b/P4c 改写 11 个中文 `SKILL.md` 及 `design-Q` 引擎两件的**内容译文更新**允许在独立功能分支暂缓至 P5 一次性集中回译并 `--stamp`（登记为对 ADR-0025 逐批提交门的一次性限定偏离）。
- **仓外副作用双侧回滚**：Git 管不到本机全局 `~/.claude/skills`、`~/.codex/skills`、全局入口文件（`~/.claude/CLAUDE.md`、`~/.codex/AGENTS.md`）与 gitignored 的 `harness/state/state.db`。凡涉仓外改动的阶段（`P0-1`、`P0-2`、`P3`、`P4b`）**改前必须落盘快照备份**，回滚时必须同步还原全局备份并复跑 `skills-sync-check.py` 验证零漂移。

### 1.2 改造前回归基线留存（承 B2，施工第 0 步）

动工 `P0` 前先采集并保存 4 类基线快照（存于临时验收目录或会话日志）：
1. 现行 6 脚本原始输出与退出码：`skills-sync-check.py`、`state-check.py --verbose`、`harness-check.py --json`、`audit-check.py --verbose`、`i18n-check.py`、`desensitize.py .`；
2. `harness/state/state.json` SHA-256 哈希与 `harness/state/state.db` 备份副本；
3. 11 个 `SKILL.md` 改造前 `description` 字符数与正文 UTF-8 字节数表（作为瘦身验收对照）；
4. 本机 4 宿主全局入口文档与全局 skills 目录软链拓扑快照 + 物理备份。

### 1.3 十条串行 Feature 拆分与依赖链（承影子 #11）

```mermaid
flowchart TD
    P01["P0-1: sync过滤 + 6文件保史迁移与全局清理 + TODO核销"] --> P02["P0-2: global-agents-language 独立落地(含Codex)"]
    P02 --> P11["P1-1: 3通用脚本入包去私货 + DB_VERSION=2 + 薄转发"]
    P11 --> P12["P1-2: audit-check计数回迁 + HARNESS-RULES同步"]
    P12 --> P2["P2: 本仓docs迁harness + 双入口合并(单原子块)"]
    P2 --> P3["P3: 4宿主原语实测 + 矩阵/模板升级 + 全局/项目hb围栏"]
    P3 --> P4A["P4a: skill-budget-check.py + selftest"]
    P4A --> P4C["P4c: 影子双入口交互(design-Q先改再diff同步retro-Q + 3家FORK)"]
    P4C --> P4B["P4b: 11 Skill原语解耦/瘦身拆参考件/三档/非SKILL纯度/delegate索引"]
    P4B --> P5["P5: 集中回译en + 7门终验 + 5组仓外实测 + 治理收尾"]
```

| 序号 | 阶段代号 | 核心交付物（独立可测） | 预计会话 |
|---|---|---|---|
| 1 | **P0-1** | `skills-sync-check.py` 6 类缓存过滤 + 核销 `questionnaire-readability` TODO + 6 个残留 `docs/` `git mv` 归档提交 + 逐锚 diff 后清 4 宿主副本 | 会话 1 |
| 2 | **P0-2** | 备份 + confirm 后把 `global-agents-language` 写入 `~/.claude/CLAUDE.md` 与独立 `~/.codex/AGENTS.md` 围栏外 | 会话 1 |
| 3 | **P1-1** | `state-db.py`/`state-check.py`/`harness-check.py` 入 `skills/*/scripts/`、统一 `--repo-root`、`DB_VERSION=2`、`cmd_update` 动态 role 校验、`psm:` 防漏检、双路径 `feature_list` 阻断、`--strict`、`-shadow.md`、`--selftest`、仓根 `stderr` 薄转发 | 会话 1 |
| 4 | **P1-2** | 仓根 `audit-check.py` 重新激活 `check_counts()`（暂读旧路径，P2 再切新路径）+ 双 `feature_list` 冲突检测；同步 `HARNESS-RULES.md` §3/§6 | 会话 1 |
| 5 | **P2** | **单原子 commit**：`docs/{CONTEXT,OPEN-DECISIONS}.md` 与 `en/docs/` 迁 `harness/`/`en/harness/` + 正典 48 处纯路径修复 + 全仓约 19 份 `en/` 头部声明修链 + `AGENTS.md` 主锚/`CLAUDE.md` 极薄指针 + `i18n-check`/`audit-check`/`role-rules`/`state.json` 同步 + OD-25 收口 | 会话 2 |
| 6 | **P3** | 逐宿主实测 4 款 `primitives` 填 `HOST-MATRIX.json`（`entry_doc` 拆两键）+ 升级 `ENTRY-TEMPLATES.md` + ADR-0030/旧 L1 演进指针 + 备份 confirm 后按 `realpath` 归组写全局与本仓项目 `hb` 围栏（严格档） | 会话 2 |
| 7 | **P4a** | 新建 `scripts/skill-budget-check.py`（KiB 字节主控、仅剥围栏代码块禁剥行内反引号、排除 `scripts/*.py`、`<!-- compat: -->` 豁免、`--selftest`） | 会话 3 |
| 8 | **P4c** | 先改 canonical `design-Q` 引擎（增量采纳区/盲点勾选区/3 级优先级/晚到抽象确认），再 diff 同步 `retro-Q`，更新现有 **3 家** `FORK-NOTES.md`（不硬建 `design-Q/FORK-NOTES.md`） | 会话 3 |
| 9 | **P4b** | 11 个 `SKILL.md` 压 `description ≤220` 字（总 ≤2,400）、5 份超 10 KiB 拆参考文件压至 ≤9.5 KiB、全员套 4 组抽象短句与三档裁剪、`long-running` `claude-progress.txt` 去前缀为 `progress.txt` + `<!-- compat: -->`、`delegate` 顶部 5 行索引、清理非 `SKILL.md` 分发文档纯度、先迁历史出处进 `skills/*/CHANGELOG.md`、同步 4 宿主全绿 | 会话 3 |
| 10 | **P5** | 集中回译并 `--stamp` 全部变动 `TRANSLATABLE` 英文镜像（先 zh 后 en 守 `mtime`）+ 7 门终验 + 全仓断链扫 + 5 组 `/tmp` 仓外隔离实测 + 治理收尾（树节点保持「活跃」） | 会话 4 |

---

## 二、逐阶段详细设计（承 L1 硬约束 + 影子升级）

### P0-1 · 同步过滤、TODO 核销与 6 历史文件保史清理（🔴 含单向门）

1. **先改 `scripts/skills-sync-check.py`**：在 `collect_files()` 与双向扫描路径遍历中统一过滤 `__pycache__`、`.pytest_cache`、`*.pyc`、`*.pyo`、`.DS_Store`、`*.swp`（必须在 P1 把 `.py` 放入 `skills/` 之前完成，防首次执行生成 `__pycache__` 即触发误报）。
2. **只读核查 `questionnaire-readability` TODO**：逐项对照其 L0 验收 9 条与 4 宿主实态；确认全部已落地即勾销 `TODO.md` 实施项，若有个别漏项记入 `P4b` 顺修，不在 P0 混改 skill 正文。
3. **6 个残留 `docs/` 保史迁移（先本仓 commit，再删全局）**：
   - `git mv skills/grill-questionnaire/docs/questionnaires/archive/grill-own-design-w01.md harness/questionnaires/archive/grill-questionnaire/`
   - `git mv skills/retro-questionnaire/docs/questionnaires/archive/{vision-w01,vision-w02,hld-w01}.md harness/questionnaires/archive/retro-questionnaire/`
   - `git mv skills/retro-questionnaire/docs/{VISION.md,design/hld_v1.md} harness/design/retro-questionnaire/`
   - 同步更新 `skills/retro-questionnaire/SKILL.md` L59 指向旧 `docs/` 的指针（如有）、更新 `harness/questionnaires/archive/README.md` 与 `state.json` 实体（`state-db.py register/update`），**先在本仓 commit 保史**。
   - 逐实体锚点（`~/.claude/skills`、`~/.codex/skills`）执行 `diff -r` 确认与本仓迁移源逐字节全等（若有差异先抢救），按 `realpath` 去重删除全局残留 `docs/` 目录（软链宿主 `~/.zcode/skills`、`~/.agents/skills` 自动同步）。

### P0-2 · `global-agents-language` 独立落地（🔴 单向门，grill-W01 R5 条件顺改）

- 改前备份 `~/.claude/CLAUDE.md` 与 `~/.codex/AGENTS.md`（后缀 `.bak-2026-12-08`）。
- 生成两份独立 diff 预览并经人 confirm 后，按 `harness/design/global-agents-language/L0-vision-global-agents-language.md` 全文草稿在两份文件的**围栏外顶部**（紧跟首行「使用中文回答用户」）插入 `AI 写作语言规范` 新节；**按文件实态条件顺改**：2 处旧路径/LN 制滞后表述仅在实际存在对应节的文件（`~/.claude/CLAUDE.md`）上执行顺改，**绝不越权将 `# skill 触发边界` 等其他节搬运到 `~/.codex/AGENTS.md`**；共链的 `~/.zcode/AGENTS.md` 与 `~/.gemini/GEMINI.md` 自动生效。

### P1-1 · 三个通用脚本入包与源码级去私货（承影子 #3 + 盲点 2/5）

1. **落位与公共根探测**：
   - `skills/project-state/scripts/state-db.py`、`skills/project-state/scripts/state-check.py`、`skills/doctor-harness/scripts/harness-check.py`（全纯 Python 标准库）。
   - 三脚本统一实现 `resolve_repo_root(explicit_flag, pos_arg)`：显式 `--repo-root` 与旧位置参数互斥（同传 `exit 2`）；省略时按「`git rev-parse --show-toplevel` > 从 `cwd` 向上找 `harness/` > `cwd`」探测，严禁锚定 `__file__`。
   - `harness-check.py` 特别消歧：传 `--repo-root <repo>` 时拼 `<repo>/harness`；传旧位置参数 `<dir>` 时直接视作 `harness/` 目录。
2. **`state-db.py` 源码级防回归修补**：
   - DDL 将 `entities.role` 放宽为 `TEXT NOT NULL CHECK (length(trim(role)) > 0)`（保留 `lifecycle`/`type`/`status` 三通用枚举 CHECK），同时将 **`DB_VERSION` 由 `1` 升为 `2` 并新增安全 `init --rebuild` 参数**（先校验旧库与 `state.json` 语义一致、无未导出事务才备份旧 `.db` 并按 `DB_VERSION=2` 重建；若分叉则 exit 1 拒开升人），**并在 P1-1 当场运行 `state-db.py init --rebuild` 完成本仓 `state.db` v1→v2 迁移**，确保 P1-1 收口瞬间断言⑤即全绿（grill-W01 R1）。
   - 写入口 **`cmd_register`、`cmd_update`、`cmd_batch_scan` 全部补齐 Python 层动态校验**：读取目标项目 `harness/state/role-rules.json` 中所有规则声明的 `role` 集合强校验（文件缺失时 `exit 2` 并给出初始化提示），彻底堵住 `cmd_update` 原无校验漏洞。
   - 清理本仓死链：修正 `build_state_md()` L319 硬编码的 `../design/project-state-machine/L1-contract-project-state.md`（改为通用的 `project-state 规格` 描述），修正 `state-check.py` L277 硬编码的 `scripts/state-db.py` 提示。
   - 动态 `psm:` 载体与 `realpath` 去重：扫描项目根 `TODO.md` 及现存非指针入口文档（`AGENTS.md` / `CLAUDE.md` / `GEMINI.md`，跳过内容首行为 `@...` 的极薄指针文件）中含 `<!-- psm:begin -->` 的文件并按 `realpath` 去重。
   - 双路径 `feature_list.json` 探测：优先 `harness/feature_list.json`，回退 `.claude/feature_list.json`；**两处同时存在直接报阻断冲突（`exit 2`）**；`batch-scan` 与核心状态文件白名单同步兼容 `harness/feature_list.json` 与 `harness/progress.txt`。
3. **`state-check.py` 去私货与防静默漏检（盲点 5）**：
   - 剥离原断言 ②（本仓 7 文件计数），保留 ①③④⑤⑥。
   - 断言 ① 防静默漏检：当 `harness/state/state.json` 存在时，项目根**至少须有 1 份非指针入口文档（`AGENTS.md`/`CLAUDE.md`/`GEMINI.md`）含 `<!-- psm:begin/end -->` 围栏**，全无必须报 `[①]` 提醒，杜绝入口围栏被误删后静默返回 0。
   - 扩充 `--selftest`（并为 `state-db.py`、`harness-check.py` 补齐 `--selftest`），全部基于 `/tmp` 隔离目录测试：有/无 git 探测、自定义业务 `role` 与 `cmd_update` 拒绝幻觉 role、非 `CLAUDE.md` 入口投影、入口围栏缺失防漏检、双 `feature_list.json` 冲突 `exit 2`、`-shadow.md` 放行与 `--strict`。
4. **`harness-check.py` 门禁化**：新增 `--strict`（有违规 `exit 1`，用法错 `exit 2`，无 `--strict` 保持 `exit 0` 兼容巡检）；命名正则精确放行可选 `-shadow` 后缀（如 `feature-xxx-L0-vision-w00-shadow.md`）。
5. **仓根薄转发**：原 `scripts/{state-db,state-check,harness-check}.py` 替换为 ≤15 行薄转发，原样透传 `argv`/`stdout`/退出码，弃用提示**仅输出至 `stderr`**。

### P1-2 · 本仓计数回迁与规则权威同步

- 重新激活仓根 `scripts/audit-check.py` 既有的 `check_counts()`（P1 阶段 `COUNT_FILES` 暂保持现有 `CLAUDE.md`、`docs/CONTEXT.md` 路径，待 P2 原子切换），数据源优先读本仓 `state.json` 统计、缺省回退 `skills/` 实数；同步接入双路径 `feature_list.json` 冲突检测（两处共存 `exit 2`）。
- 同步修订唯一布局权威 `skills/doctor-harness/HARNESS-RULES.md` 第三节（放行可选 `-shadow` 后缀）与第六节（补录 `harness/feature_list.json`、`harness/progress.txt`），同步 4 宿主并记入 `skills/doctor-harness/CHANGELOG.md`。

### P2 · 本仓目录标准化与双入口单源合并（🔴 单原子 Commit，严禁拆分）

1. **预检清点**：脚本扫描全仓 `docs/CONTEXT.md`、`docs/OPEN-DECISIONS.md`、`CLAUDE.md` 引用，划分正典 48 处 / 全仓约 19 份 `en/**/*.md` 头部 Translation Notice 与内部链 / 活文档与脚本 / 归档问卷只读豁免。
2. **单原子提交内按序执行（严守先 zh 后 en 过 `--stamp` `mtime` 防线）**：
   - `git mv docs/{CONTEXT,OPEN-DECISIONS}.md harness/` 与 `git mv en/docs/{CONTEXT,OPEN-DECISIONS}.md en/harness/`；
   - 将 `CLAUDE.md` 全部规范正文、协作图、铁律与 `psm:`/`hb` 围栏合并入唯一实体主锚 `AGENTS.md`；将 `CLAUDE.md` 缩为 4 行跨平台极薄指针文件（首行 `@AGENTS.md` + **显式降级指令「若当前工具未自动展开 `@` 引用，请立即读取同目录 `AGENTS.md`」** + 人类可读指引链接，不含任何正文或围栏，grill-W01 R7）；
   - **重写被搬文件自身内部相对链接 + 本设计套旧链（grill-W01 R4）**：用一次性脚本重写 `harness/CONTEXT.md`、`harness/OPEN-DECISIONS.md` 与 `en/harness/{CONTEXT,OPEN-DECISIONS}.md` 自身内部全部相对链接层级（如 `../harness/adr/` → `adr/`、`methodology/` → `../docs/methodology/`），并同步修正 `harness/design/cross-host-meta-methodology/` 内 7 处旧链；
   - 机械替换中文正典 23 处相对链接（`../CONTEXT.md` → `../../harness/CONTEXT.md` 等）与活文档链接；在 `OD-25` 收口段、根 `CHANGELOG.md` 迁移说明与 `README.md` 显式公告「2026-12 起由 `docs/` 迁至 `harness/`」（明示历史归档问卷只读豁免，grill-W01 R6），勾销 `TODO 挂账 c`，在 `ADR-0018` 与 `ADR-0033` 补纯路径机械替换特例注记；
   - 同步替换英文正典 25 处相对链接、**全仓约 19 份 `en/**/*.md` 头部 Translation Notice 中的 `docs/CONTEXT.md` 链接**，以及 `en/harness/{CONTEXT,OPEN-DECISIONS}.md` 的 `en-source` 字段；
   - 原子更新 `scripts/i18n-check.py` `TRANSLATABLE`、`scripts/audit-check.py` `COUNT_FILES`、`harness/state/role-rules.json`、`harness/state/state.json` 实体键；执行 `state-db.py re-import` 同步 `state.db` 并重投影 `AGENTS.md` 与 `TODO.md` 的 `psm:` 围栏；
   - 对改动的英文镜像（确保 `mtime >= zh`）逐一执行 `python3 scripts/i18n-check.py --stamp <en_file>`。
3. **人工逐行防呆核验**：执行 `git diff docs/methodology/ en/docs/methodology/` 逐行确认两份正典**零语义文字改动**（仅有路径字符变化）。

### P3 · 4 宿主原语实测、矩阵/模板升级与 `hb` 围栏落地（🔴 含仓外 confirm）

1. **先实测、后填矩阵（严禁照抄 L1 示例）**：逐宿主核实 `claude-code`、`zcode`、`codex`、`antigravity` 在本机的真实工具名与 hooks 目录，未实证的键一律诚实填 `null`；升级 `skills/host-bootstrap/HOST-MATRIX.json`（`entry_doc` 拆 `global_path` + `project_name` + `level`，新增 5 键 `primitives`），立即跑 `skills-sync-check.py` 验锚点解析不破。
2. **升级 `skills/host-bootstrap/ENTRY-TEMPLATES.md`**：写入 4 组抽象能力短句单源、按 `realpath` 归组的单/多宿主全局 `hb` 围栏模板（自声明行标明共链宿主列表）、项目级 `hb` 围栏 `- 治理档位: 轻量 | 标准 | 严格` 行（明确升级保留用户既有值）。
3. **历史文档演进指针**：仅在 `harness/adr/0030-*.md` 与 `harness/design/host-bootstrap/L1-contract-host-bootstrap.md` 头部/关联节加局部演进指针，不动历史正文。
4. **改前备份 + diff 预览 + confirm 写围栏**：按 `realpath` 归组更新 `~/.claude/CLAUDE.md`（共链 `claude-code / zcode / antigravity` 4–6 行多宿主紧凑原语对照表）、`~/.codex/AGENTS.md`（单宿主 3–5 行原语速查）以及本仓 `AGENTS.md` 项目级 `hb` 围栏（声明 `- 治理档位: 严格`）。

### P4a · `scripts/skill-budget-check.py` 预算与纯度门禁脚本（承影子 #6）

- 纯标准库 CLI：`python3 scripts/skill-budget-check.py [--repo-root PATH] [--json] [--strict] [--verbose] [--selftest]`。
- 退出码：`0` = 全过；`1` = 仅警戒（无阻断）；`2` = 有阻断（`--strict` 模式下警戒亦视为不通过返回 `1`，供终验卡门）。
- 扫描范围：仅中文源 `skills/<name>/**/*.md`（**排除 `CHANGELOG.md`、`DESIGN.md`、`scripts/*.py` 及非 `.md` 数据文件**；免卡 `en/` 译文上限）。
- 四条规则：
  1. `description`（仅 `SKILL.md`，支持单行与多行 YAML）：中文源 `len()` 单条 ≤250 字（阻断）、11 条合计 ≤2,500 字（阻断），禁含 `ADR-\d+` 或相对链接；
  2. 正文字节（仅 `SKILL.md` 去 frontmatter 后 UTF-8 字节，二进制 `KiB`）：`>10240 B`（10 KiB）警戒、`>15360 B`（15 KiB）阻断；
  3. 纯度正则（全部分发 `.md`；**扫描前只剥离围栏代码块 ```` ```...``` ```` / `~~~...~~~`，严禁剥离行内反引号 `` `...` ``**）：拦截历史日期（`202\d-\d{2}-\d{2}`）、feature 编号（`\bF\d{3,4}\b`）、仓外父路径链接（`\.\./\.\./`）与单宿主硬编码（`AskUserQuestion`、`SendMessage`、`/compact`、`CLAUDE\.md`、`claude-progress`）；
  4. 显式白名单：顶部集中声明豁免——Markdown 安全兼容注记行（含 `<!-- compat: ... -->`），脚本内置 `--selftest` 覆盖全部正反用例（含 21 KiB 短行阻断、行内反引号命中、围栏代码块豁免、`scripts/*.py` 排除）。

### P4c · 影子双入口增量交互引擎（先于 P4b 改引擎，防覆写；承影子 #8）

1. **先改 canonical `design-questionnaire`**：修订 `QUESTIONNAIRE-FORMAT.md`（尾部「影子分歧」表下方增「增量采纳区」`[ ] 改采影子 #N` / `[ ] 转下波 #N` 与「整体遗漏盲点」`[ ] 盲点 N 纳入处理`，全部默认 `[ ]` 不预勾）与 `PROCESSING-RULES.md`（写入 L1 §2.11 3 级解析优先级——主区原默认 + 尾部勾采影子判无冲突直接覆写、单向门项必复核、晚到用抽象能力合并确认一次）。
2. **逐节 `diff` 同步 `retro-questionnaire`**：同步上述新格式与解析规则至 `skills/retro-questionnaire/{QUESTIONNAIRE-FORMAT,PROCESSING-RULES}.md`，同步其 `SKILL.md` 入口引用。
3. **更新实际存在的 3 家 `FORK-NOTES.md`**：更新 `retro-questionnaire/FORK-NOTES.md`（记影子交互已同步）、`grill-questionnaire/FORK-NOTES.md` 与 `action-questionnaire/FORK-NOTES.md`（重申维持观察边界、不接入影子）；**按既有规则不给 canonical `design-questionnaire` 硬建 `FORK-NOTES.md`**（留痕写进其 `CHANGELOG.md`）。

### P4b · 11 个 Skill 一次性翻修、瘦身拆参考文件与非 `SKILL.md` 纯度清理（承影子 #7 + 盲点 1/4）

- **先迁后删（守 ADR-0024）**：把从 11 个 skill 与分发文件剥离的历史日期、feature 编号与事故教训，先按五类枚举 + 反向锚点格式迁入对应仅项目侧 `skills/<name>/CHANGELOG.md`，再清理分发正文。
- **全员 `description` 压缩**：11 条全部压至单条 ≤220 字、合计 ≤2,400 字（留余量防轻改超标），只写职责 + 触发词 + 英文触发句。
- **跨 4 宿主脚本调用双保险约定（grill-W01 R3）**：`project-state`、`doctor-harness` 等调用内置脚本的 `SKILL.md` 正文统一写 `python3 <当前 skill 所在目录>/scripts/<脚本>.py`（不写死任何一家路径），并以全局 `hb` 围栏中既有的 `本机已落装 skills → <user-skills-dir>` 作第二锚点。
- **主文件必留红线（grill-W01 R7，防外拆漏读）**：5 份超 10 KiB `SKILL.md` 拆参考文件时，主 `SKILL.md` 必须完整保留铁律节、主流程骨架、全部硬停点/单向门条款与明确的二级参考件加载条件，仅示例、长附表、罕见异常与多 worktree 剧本允许外拆。
- **5 份超 10 KiB `SKILL.md` 拆解瘦身（目标全部 ≤9.5 KiB，零阻断零警戒）**：
  - `design-questionnaire`（20.5 → ≤9.5 KiB）：放权三分支、实测前置/未验证台账、影子 spawn 与收尾面板详规拆入 `WORKFLOW-DETAILS.md` 并与引擎去重；
  - `long-running-agent`（14.4 → ≤9.5 KiB）：§5.5 多 worktree 协议与模板/恢复剧本拆入 `MULTI-WORKTREE.md`；接入三档裁剪；**将 `claude-progress.txt` 文本去前缀为 `progress.txt` 并加 `<!-- compat: 兼容读旧 .claude/claude-progress.txt -->` 注记**（一次性解决与 P5 验收 1 及预算门禁的撞车，只把 `verification` 字段和业务仓实战留 Batch 4）；
  - `grill-questionnaire`（14.3 → ≤9.5 KiB）：实测前置、分块校准、阻塞分流与分层授权拆入 `GRILL-DETAILS.md`；
  - `grill-with-docs`（13.1 → ≤9.5 KiB）：长提问细节、de-risk 四步与示例对话拆入 `EXAMPLES.md`；
  - `action-questionnaire`（11.4 → ≤9.0 KiB）：实测前置与轻量重验详规拆入 `ACTION-DETAILS.md`。
- **其余 6 个 `SKILL.md`**：原地套用 4 组抽象短句、清断链与历史日期、接入三档裁剪，其中 `skills/delegate/SKILL.md` 顶部增 5 行文卷速查索引节。
- **非 `SKILL.md` 分发文档纯度清理（盲点 4）**：同步清理 `HARNESS-RULES.md`、`MIGRATION-FLOW.md`、4 家引擎文件与 3 家 `FORK-NOTES.md` 中的历史日期、`F\d{3}`、`../../` 断链与硬编码工具名（必要兼容行标 `<!-- compat: ... -->`）。
- **同步 4 宿主**：新拆参考件属分发本体，同步至 `~/.claude/skills` 与 `~/.codex/skills`（软链锚点自动跟随），跑 `skills-sync-check.py` 与 `skill-budget-check.py --strict` 双 0 违规。

### P5 · 集中回译 `en/`、七门终验、五组仓外隔离实测与治理收尾（承影子 #9 + B1/B4）

1. **`CONTEXT.md` 术语与速查附节同步（grill-W01 R8 · 按 Q8-B 人审裁决）**：在集中回译前，于 `harness/CONTEXT.md` 增补「影子增量采纳（3 级解析优先级）」词条、微调 `host-bootstrap`/`种子矩阵` 表项指向 ADR-0033 动静二分口径，并增设一节独立的「跨工具改造代号与脚本参数速查」附节（涵盖 M1–M7、P0–P5 与 5 类核心脚本参数，与主术语表分区放置以便查阅及后续回收）。
2. **集中回译（严守先 zh 后 en 再 `--stamp`）**：回译 `TRANSLATABLE` 中全部变动项——11 份 `en/skills/*/SKILL.md`、`en/skills/design-questionnaire/{QUESTIONNAIRE-FORMAT,PROCESSING-RULES}.md`、以及本批有改动的 `en/{README,CHANGELOG}.md` / `en/docs/methodology/practical_v1.md` / `en/harness/{CONTEXT,OPEN-DECISIONS}.md`。新拆参考件不入 `TRANSLATABLE`，在英文 `SKILL.md` 中沿既定先例链回 `../../../skills/<name>/<REF>.md` 保 0 断链。
3. **治理收尾**：更新根 `CHANGELOG.md`、`harness/STATUS-LOG.md`、`TODO.md`（仅勾销批次 1–2 与在途小批）、`harness/OPEN-DECISIONS.md`（OD-2/OD-14 注记）及 `state.json`/`state.db`/`state.md`/围栏投影；**状态树节点 `cross-host-meta-methodology` 此时保持「活跃」不得 `merge`**（仅更新 `links` 与 `note`，待 Batch 3–4 收口后合并）。

---

## 三、核心脚本 CLI 与接口规格速查

| 脚本路径 | 根参数 | 关键参数 | 退出码约定 |
|---|---|---|---|
| `skills/project-state/scripts/state-db.py` | `--repo-root`（显式 > git > `harness/` > `cwd`） | `init [--rebuild]/register/update/retire/batch-scan/query/export/re-import/--selftest` | `0` 成功 / `1` init 拒（含分叉拒重建） / `2` 约束或双 `feature_list` 冲突 / `3` 未找到 / `4` query 拒 / `5` 导出失败 / `6` re-import 拒 |
| `skills/project-state/scripts/state-check.py` | `--repo-root` 或旧位置参数（互斥） | `--verbose` / `--changes` / `--selftest` | `0` 全过 / `1` 仅提醒 / `2` 有阻断（含双 `feature_list` 冲突） |
| `skills/doctor-harness/scripts/harness-check.py` | `--repo-root` 或旧位置参数 `./harness`（互斥） | `--json` / `--strict` / `--selftest` | 无 `--strict`：`0`（目录缺 `1`）；有 `--strict`：`0` 无违规 / `1` 有违规 / `2` 参数错 |
| `scripts/skill-budget-check.py` | `--repo-root` 或位置参数 | `--json` / `--strict` / `--verbose` / `--selftest` | `0` 全过 / `1` 仅警戒（`--strict` 阻断） / `2` 有阻断 |
| 仓根 `scripts/{state-db,state-check,harness-check}.py` | 原样透传 | 原样透传 | 原样透传目标脚本退出码；弃用提示**仅写 `stderr`** |

---

## 四、每阶段脚本化 DoD 与回归验证总表（硬约束）

| 阶段 | 脚本化 DoD 命令与硬验收标准 | 回归防破坏核验 |
|---|---|---|
| **P0-1** | `python3 scripts/skills-sync-check.py` 返 `0`；`ls skills/*/docs` 无结果；`archive/README.md` 与 `harness-check.py` 无漏登 | `__pycache__` 放进测试目录不报同步违规；迁移后 6 文件 SHA-256 与迁移前全等 |
| **P0-2** | `grep -q "AI 写作语言规范" ~/.claude/CLAUDE.md ~/.codex/AGENTS.md` 全中；两份 `.bak-2026-12-08` 备份在位；`~/.codex/AGENTS.md` 未越权搬入 `# skill 触发边界` 节 | 两份入口文件的 `<!-- hb:begin/end -->` 围栏区字节 0 改动 |
| **P1-1** | 三脚本 `--selftest` 全部 exit `0`；**当场跑通 `state-db.py init --rebuild` 将本仓 `state.db` 升至 `user_version=2` 且 `state-check.py` 断言⑤ 0 阻断**；仓根薄转发 `--json` 跑通且 `stdout` 可被 `json.loads` 解析（提示仅在 `stderr`） | `state-db` 往返幂等；`state-check` 既有 19 用例 + 新增用例（含 `--rebuild` 分叉拒绝）全绿 |
| **P1-2** | `python3 scripts/audit-check.py` 返 `0`（计数段已激活）；`grep -q "shadow" skills/doctor-harness/HARNESS-RULES.md` 命中 | 4 宿主 `skills-sync-check.py` 返 `0` |
| **P2** | `python3 scripts/i18n-check.py` 返 `0`；`python3 skills/project-state/scripts/state-check.py` 0 阻断；`python3 scripts/audit-check.py` 返 `0`；**全仓活 Markdown（含 `harness/CONTEXT.md`/`OPEN-DECISIONS.md` 自身内链与本设计套，豁免 `archive/`）断链扫描 0 命中**；`git diff docs/methodology/ en/docs/methodology/` 人审确认 0 语义改动 | 仅 1 个原子 commit；`CLAUDE.md` 行数 ≤5、首行 `@AGENTS.md` 且含非 `@` 语法降级阅读指引句；`OD-25`/`CHANGELOG`/`README` 迁移公告在位 |
| **P3** | `python3 scripts/skills-sync-check.py` 返 `0`；`HOST-MATRIX.json` JSON 校验通过且无拼接串 `entry_doc`；本仓 `AGENTS.md` 含 `- 治理档位: 严格` | 共链文件 `~/.claude/CLAUDE.md` 软链未断开，围栏外 0 改动 |
| **P4a** | `python3 scripts/skill-budget-check.py --selftest` 返 `0`；在当前基线运行可准确拦截 `design-Q` 20.5 KiB 与工具硬编码 | 不误报 `long-running` 代码块内示例 JSON 与 `scripts/*.py` |
| **P4c** | `design-Q` 与 `retro-Q` 引擎含增量采纳区、盲点勾选区与 3 级优先级；3 家 `FORK-NOTES.md` 更新；`skills/design-questionnaire/FORK-NOTES.md` 不存在 | `skills-sync-check.py` 返 `0` |
| **P4b** | `python3 scripts/skill-budget-check.py --strict` 返 `0`（11 条 `description ≤250` 合计 ≤2,500、11 份正文均 ≤10 KiB、0 硬编码、0 断链、0 历史日期/`F0xx`）；`python3 scripts/skills-sync-check.py` 返 `0`；`project-state`/`doctor-harness` 含 `<当前 skill 所在目录>/scripts/` 双锚调用指引 | **逐份核对 5 份大 skill 拆解前后：全部铁律节、主流程骨架、硬停点/单向门条款 0 丢失** |
| **P5** | `harness/CONTEXT.md` 含新术语与独立速查附节且 `en/harness/CONTEXT.md` 同步 `--stamp`；**7 门全绿**：① `desensitize.py .`（0） ② `skills-sync-check.py`（0） ③ `skill-budget-check.py --strict`（0） ④ `i18n-check.py`（0） ⑤ `harness-check.py --strict ./harness`（0） ⑥ `state-check.py`（0 阻断）+ 三脚本 `--selftest` ⑦ `audit-check.py`（0）+ 全仓断链扫 0 命中；**加下方 5 组仓外实测全绿** | 对比 B2 改造前基线：旧功能零退化，11 条 `description` 从 5,577 字降至 ≤2,500 字，正文字节全 ≤10 KiB |

**P5 五组 `/tmp` 仓外隔离实测（脱离本仓，调用 `~/.claude/skills/` 打包脚本）**：
1. 在 `/tmp` 有 git 与无 git 目录分别跑 `state-db.py init/register/update/export` + `state-check.py`：验证自定义业务 `role-rules.json` 成功、`cmd_update` 拒绝幻觉 role（exit 2）、不读写本仓文件；
2. 在 `/tmp` 同时放 `harness/feature_list.json` 与 `.claude/feature_list.json`：验证三脚本统一报阻断冲突 exit 2；
3. 在 `/tmp` 跑 `harness-check.py --strict`：验证合法 `-shadow.md` 放行、非法命名返回 exit 1；
4. 空项目（无 `harness/`、无声明）存在性推演为「轻量」档核验；
5. 核验 4 宿主 `SKILL.md` 逐字节一致 + 共链/独立全局 `hb` 围栏渲染正确。

---

## 五、依赖、失败回滚与 `L2-build-batch3-4` 解锁实测闸门

- **前置依赖**：L0 与 L1 已定稿生效；本机 Python 3.12+ / SQLite3 / Git 可用（已实测）。
- **多会话切分预估（承 B6）**：4 个独立实现会话——会话 1（B2 基线 + P0-1 + P0-2 + P1-1 + P1-2）、会话 2（P2 + P3）、会话 3（P4a + P4c + P4b）、会话 4（P5 回译 + 7 门 + 5 组仓外实测 + 治理收尾）。每个会话起手严格从落盘文件重建上下文。
- **失败回滚预案（承 B5）**：P2 原子迁移失败严禁半途打补丁，整批回退至 P1 检查点并从 `state.json` 重建 `state.db`；涉仓外改动阶段（P0/P3/P4）回滚须同步恢复改前全局备份并复跑 `skills-sync-check.py`。
- **解锁 `L2-build-batch3-4` 的 4 项硬实测闸门（承影子 #10）**（全部以命令 + 原始输出落盘为证）：
  1. **销项 H1**：锁定 1 个含真实 build/test 命令的多模块存量业务仓，实测记录其测试基线（exit 0）、现有 `.git/hooks/*` 与 `core.hooksPath` 状态，及选定 ≥2 款宿主（含 ≥1 个异构宿主如 Codex/Antigravity）；
  2. **销项 H2**：对 ≥2 款宿主（含目标异构宿主）实测原生 Agent Hooks 触发与 runner 实效，结果回写 `state.json` `host` 档案；
  3. **跨宿主连通冒烟**：验证目标宿主在靶仓均能读全局 `hb` 围栏速查并调通全局包脚本；
  4. **批次 1–2 终验基线冻结**：P5 7 道门 + 5 组仓外实测全绿并经人决定合入 `main`。

---

## 六、L2 自检（五必含与上层追溯核对）

- **五必含核对**：① 阶段拆分与依赖链 ✅（§一 10 条独立可测 feature + mermaid 图） / ② 每阶段详细设计 ✅（§二 P0-1 至 P5） / ③ 接口规格 ✅（§三 CLI 与退出码汇总） / ④ 每阶段脚本化 DoD + 回归验证 ✅（§四 10 阶段表 + 5 组仓外隔离实测） / ⑤ 依赖、回滚与预估 ✅（§五 + 4 项 Batch 3–4 解锁闸门）。
- **上层验收覆盖**：完整承接 L0 验收 1–6、验收 11 及验收 3 的本仓自举部分（剩余验收 7–10 由解锁后的 `L2-build-batch3-4.md` 承接）。
