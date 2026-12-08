---
mode: feature
wave: 0
stage: L2-build-batch1-2
created: 2026-12-08
status: archived
shadow: true
---

# 影子卷 · L2-build-batch1-2 W00（去倾向化独立第二意见版）

> 本卷为去倾向化版本：已移除主问卷的全部默认施工设计、推理理由与置信度，仅保留 11 条主清单施工问题与 6 条批量区问题、事实背景与出处（出题方陈述，可质疑）。请对照已定稿 L0 与 L1 硬约束，逐条给出你的独立立场与一句理由，并在末尾指出阶段依赖缺陷、隐藏回滚风险或 DoD 漏口。

---

## 主清单施工问题（1–11）

1. **【分支与回滚策略】**：按 L1 §四，仅独立功能分支且不单独并 `main`/push 允许 `en/` 暂缓至批次 2 定型一次性回译。批次 1–2（P0–P5）应采用什么 Git 分支策略、提交粒度与回滚设计？（出处：L0 Q5-D；L1 §四）
2. **【P0 前奏与历史清理】**：`global-agents-language`（需覆盖共享文件 `~/.claude/CLAUDE.md` 与独立文件 `~/.codex/AGENTS.md`）、`questionnaire-readability` TODO 核销、6 个残留 `skills/*/docs/` 文件保史迁移与 4 宿主全局清理、`skills-sync-check.py` 缓存过滤——在 P0 应按什么精确先后顺序执行以防数据丢失？（出处：L1 §2.6、§四）
3. **【P1 通用脚本接口规格】**：`state-db.py`、`state-check.py`、`harness-check.py` 入包后的 CLI 入参/探测序/退出码/`--selftest` 扩充、仓根薄转发（`stderr` 约束）、`audit-check.py` 计数回迁及 `HARNESS-RULES.md` 同步——有哪些接口细节或边界异常必须在 P1 规格写死？（出处：L1 §2.5、§2.10）
4. **【P2 本仓原子标准化】**：本仓 `docs/{CONTEXT,OPEN-DECISIONS}.md` → `harness/`、`en/docs/` → `en/harness/`、48 处正典纯路径机械替换、`AGENTS.md` 主锚 + `CLAUDE.md` 极薄指针、`i18n-check`/`state.json`/`role-rules.json`/`audit-check` 联动——P2 应按什么步骤顺序与防呆核查落地？（出处：L1 §2.1、§2.2）
5. **【P3 宿主矩阵实测值与围栏落地】**：4 款已验证宿主（`claude-code`、`zcode`、`codex`、`antigravity`）在 `HOST-MATRIX.json` 中的 `entry_doc` 拆分与 `primitives` 5 键如何确定实测值？`ENTRY-TEMPLATES.md` 升级、历史文档演进指针与本机全局/项目 `hb` 围栏写入应如何排步？（出处：L1 §2.3、§2.4、§2.8）
6. **【P4a 预算门禁脚本规格】**：独立脚本 `scripts/skill-budget-check.py` 的参数、退出码语义（全过/警戒/阻断）、代码块剥离策略、纯度正则、白名单豁免及 `--selftest` 应如何定规格？（出处：L1 §2.7）
7. **【P4b 11 个 Skill 翻修与瘦身拆解】**：实测正文基线为 `design-Q` 20.5 KB（阻断）、`long-running` 14.4 KB / `grill-Q` 14.3 KB / `grill-with-docs` 13.1 KB / `action-Q` 11.4 KB（均超 10 KB 警戒）。这 5 个文件应如何拆参考文件与瘦身，才能既不丢硬规则又一次压进预算且不与批次 4 混批？（出处：L1 §2.4、§2.7、§2.8；实测基线）
8. **【P4c 影子双入口增量交互落盘】**：`design-Q` 与 `retro-Q` 落地尾部「增量采纳区」「盲点勾选区」、3 级解析优先级与晚到抽象确认，以及四家 `FORK-NOTES.md` 更新，在 P4 应如何与 P4b 协同避免引擎副本冲突？（出处：L1 §2.11）
9. **【P5 集中回译与终验门清单】**：P5 集中回译涉及哪些 `en/` 文件？批次 1–2 收口应跑哪几道脚本门禁与仓外隔离实测用例才算过关？（出处：L0 验收 1–6；L1 §四）
10. **【L2-build-batch3-4 解锁闸门】**：批次 1–2 收口后，进入第二份 L2（`L2-build-batch3-4`）前应设置什么硬实测前置条件以销项 H1 / H2？（出处：L0 Q5-D；L1 §2.9、§2.12）
11. **【feature 反推映射】**：P0–P5 应拆分为多少条、按何粒度反推至 `feature_list.json`，才能避免单条过重又保持每条独立可测？（出处：STAGE-SKELETONS L2；`long-running-agent` §5.3）

---

## 批量区施工问题（B1–B6）

- **B1 治理收尾同步**：P5 收口须同步哪些治理追踪文件？树节点此时应保持活跃还是合并？
- **B2 改造前回归基线留存**：P1 动脚本前应先留存哪些回归基线？
- **B3 仅项目侧 `skills/*/CHANGELOG.md` 留痕**：P4 翻修各 skill 的历史叙事迁出与修订留痕如何落？
- **B4 新拆参考文件的同步与 `i18n` 边界**：P4 若拆分新参考文件进 `skills/<name>/`，其 4 宿主同步与 `en/` 翻译白名单边界如何定？
- **B5 失败回滚纪律**：阶段 DoD 失败（尤其 P2 原子迁移失败）应如何回滚？
- **B6 多会话切分预估**：P0–P5 建议分几个独立实现会话推进以防上下文膨胀？


---

## 影子独立评审答卷原文（2026-12-08，零主会话上下文）

### 一、主清单施工问题（1–11）

1. **分支与回滚策略**：独立功能分支 `feat/cross-host-batch1-2`，小步提交 + 阶段检查点锚；严禁合主干或 push 前留坏门；`en/` 仅内容译文暂缓至 P5，P2 的 `en/` 路径/断链随 P2 原子提交；为仓外副作用（`~/.claude/skills`、`~/.codex/skills`、全局入口、`state.db`）建改前快照备份 + 双侧回滚纪律。
2. **P0 顺序**：① 先改 `skills-sync-check.py` 缓存过滤 → ② 核查勾销 `questionnaire-readability` TODO → ③ `git mv` 迁 6 残留文件（同步更新 `retro-Q/SKILL.md` L59 旧指针、`archive/README.md`、`state.json`）先提交保史 → 逐实体锚点 diff 全等后按 `realpath` 去重删全局副本 → 验 0 违规 → ④ 独立备份 confirm 后写 `global-agents-language` 到共享与 Codex 独立入口围栏外。
3. **P1 脚本规格**：① 统一 `--repo-root` 与旧位置参数互斥，`harness-check.py` 消歧旧 `./harness` vs `--repo-root`；② 冻结三脚本退出码；③ `state-db.py` 升 `DB_VERSION=2` 强建旧库、`cmd_update()` 补 Python 侧 `role-rules.json` 动态校验、清 `build_state_md` L319 死链与 `state-check` L277 旧提示；④ 动态 `psm:` 载体若入口全无围栏必报 `[①]` 提醒防静默漏检；⑤ 双路径 `feature_list.json` 共存一律阻断 exit 2；⑥ 仓根薄转发弃用提示仅走 `stderr`，`audit-check.py` 激活 `check_counts()`（P1 读旧路径，P2 原子切新路径）；⑦ 三脚本补齐 `/tmp` `--selftest` + 同步 `HARNESS-RULES.md` §3/§6。
4. **P2 原子标准化**：单原子 commit 内同步迁 `docs/`/`en/docs/` → `harness/`/`en/harness/`、合并 `AGENTS.md` 主锚 + `CLAUDE.md` 极薄指针、正典 48 处纯路径机械替换、修全仓约 19 份 `en/**/*.md` 头部 Translation Notice 中 `docs/CONTEXT.md` 链接、严守先 zh 后 en 再 `--stamp` 过 `mtime` 检查、联动更新 `i18n-check`/`audit-check`/`role-rules`/`state.json` + 重建 `state.db`、逐行审正典 `git diff` 验零语义改动。
5. **P3 矩阵实测与围栏**：4 宿主 `primitives` 5 键必须逐宿主实测填值、未实证键填 `null`，严禁照抄 L1 示例；`entry_doc` 拆 `global_path`/`project_name`；先升矩阵验 `skills-sync-check` → 升级 `ENTRY-TEMPLATES.md` → 补 ADR-0030 与旧 L1 演进指针 → 备份 + diff + confirm 后按 `realpath` 归组写全局/项目 `hb` 围栏。
6. **P4a 预算脚本**：支持 `--repo-root`/`--json`/`--verbose`/`--selftest`；退出码 0/1/2；按二进制 `KiB`（10240 / 15360 B）检中文 `SKILL.md` 去 frontmatter 正文；范围限定中文分发 `.md`（排除 `scripts/*.py` 与 `HISTORY_LAYER`）；纯度扫描**只剥围栏代码块、禁剥行内反引号**；Markdown 安全豁免注记 `<!-- compat: ... -->`。
7. **P4b 11 Skill 翻修瘦身**：全员 `description` 压 ≤220 字（总 ≤2,400），5 份超 10 KiB 文件按参考件拆解全压进 ~8.5–9.5 KiB；`long-running-agent` 先将 `claude-progress.txt` 去前缀为 `progress.txt` + `<!-- compat: -->` 解决与 P5 验收 1 撞车；显式纳入非 `SKILL.md` 分发文档（`HARNESS-RULES`/`PROCESSING-RULES`/`FORK-NOTES`）纯度清理。
8. **P4c 影子双入口交互**：先改 canonical `design-Q` 引擎再 diff 同步 `retro-Q`；仅更新实际存在的 3 家 `FORK-NOTES.md`（`retro-Q`/`grill-Q`/`action-Q`），不给 `design-Q` 硬造 `FORK-NOTES.md`。
9. **P5 集中回译与终验**：回译 `TRANSLATABLE` 变动项并 `--stamp`（新拆参考件回链 `../../../skills/<name>/<REF>.md`）；7 道校验门 + 全仓断链扫描 + `/tmp` 5 组仓外隔离实测。
10. **Batch 3–4 解锁闸门**：4 项硬实测前置（H1 选靶与基线实测 + H2 ≥2 宿主原生 Hooks 实测入 `state.json` + 跨宿主连通冒烟 + P5 终验基线冻结）。
11. **feature 反推映射**：拆为 10 条独立可测 feature（P0-1 / P0-2 / P1-1 / P1-2 / P2 / P3 / P4a / P4c / P4b / P5）。

### 二、批量区施工问题（B1–B6）

- **B1**：同步全部治理追踪文件，树节点保持「活跃」不得提前 `merge`。
- **B2**：P1 前落盘留存 4 类基线（6 脚本输出与退出码、`state.json` SHA-256 与 `state.db` 备份、11 个 `SKILL.md` 字数与字节表、4 宿主全局拓扑快照与备份）。
- **B3**：先按 ADR-0024 迁历史出处进仅项目侧 `skills/*/CHANGELOG.md`，再清分发正文。
- **B4**：新拆参考件同步 4 宿主并跑纯度扫，不入 `TRANSLATABLE`，`en/` 镜像链回中文参考件。
- **B5**：P2 失败整批回退至 P1 检查点并从 `state.json` 重建 `state.db`；涉仓外阶段同步还原全局备份。
- **B6**：建议分 4 个独立实现会话（① B2+P0+P1；② P2+P3；③ P4a+P4c+P4b；④ P5 回译终验）。

### 三、整体框架质疑 / 遗漏盲点

1. `long-running-agent` 的 `claude-progress.txt` 留在 Batch 4 会直接撞红 Batch 2 验收 1 与预算门禁。
2. `state-db.py` 放宽 `role` DDL 后有 3 处源码级漏洞：`cmd_update()` 缺 Python 校验、需升 `DB_VERSION = 2`、`build_state_md` L319 硬编码本仓死链（+ `state-check` L277 旧路径提示）。
3. 全仓约 19 份 `en/**/*.md` 头部 Translation Notice 含 `docs/CONTEXT.md`、`--stamp` 校验 `mtime`、`audit-check` 计数路径须待 P2 再切。
4. 仅 3 家问卷 skill 有 `FORK-NOTES.md`（`design-Q` 无），且非 `SKILL.md` 分发文档纯度清理量不可低估，预算脚本须排除 `scripts/*.py`。
5. 动态 `psm:` 扫描若只扫「现含围栏的文件」，围栏被误删后断言 ① 会静默漏检。
