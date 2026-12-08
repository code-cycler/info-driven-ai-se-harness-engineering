---
mode: feature
wave: 0
stage: L2-build-batch1-2
created: 2026-12-08
status: archived
---

> **归档摘要（2026-12-08）**：本卷为 `L2-build-batch1-2` 不预勾轮，主清单 11/11 + 批量区 6/6 + 尾部改采影子 9/9 + 源码盲点 5/5 全部显式勾选（0 留空、0 异常、0 逃生舱；影子一致率 8/17 ≈ 47%；按 L1 §2.11 线性阅读覆写规则以影子升级版为准）。2026-12-08 L2 层闸门无补充定稿，2 条单向门与核心影子升级方案已复核确认。落盘去向：[L2-build-batch1-2.md](../../../design/cross-host-meta-methodology/L2-build-batch1-2.md) · [TODO.md](../../../../TODO.md)。

# 问卷 L2-build-batch1-2 W00 · Preview（批次 1–2 施工蓝图、接口规格与脚本化 DoD 确认）

> **本波定位**：`cross-host-meta-methodology` 第一份构建层文档 `L2-build-batch1-2.md` 的 **W00 预答卷**（独立 wave 0），锁定批次 1（原语解耦与自包含打包）、批次 2（预算门禁与三档治理）、影子双入口交互、本仓标准化与在途小批收口的施工顺序、详细设计、CLI 规格与脚本化 DoD。`L2-build-batch3-4` 将在本批验收并完成 H1/H2 实测闸门后另行解锁定稿。
>
> **状态提示**：后台影子独立评审已送达，分歧表、增量采纳区与 5 条源码实测盲点已附在本卷最下方，强烈建议作答前先扫一眼。
>
> **作答规则（本波继续关闭预勾 · 全部 `[ ]`）**：
>
> - **本波不预勾**：主清单 11 条与批量区总确认框均留空 `[ ]`，请逐条亲手审阅后勾选 `[x]`。
> - **勾 `[x]`**：同意按该默认施工规格落盘进 `L2-build-batch1-2.md`。
> - **留空 `[ ]`**：不同意或想调整 → 自动转入 L2-W01 出多选项细谈（本波不用 🤔 逃生舱）。
> - **批量区**：整节只勾底部一个总确认框；个别有异议，在「挑出:」下写编号和一句理由即可。

---

## 术语速查（一次只读本文件即可作答）

- **P0–P5**：本份 L2 拆出的 6 个线性可独立验收施工阶段，未来将直接反推为 `long-running-agent` 的 `feature_list.json` 功能项。
- **L1 硬约束 🔒**：已定稿的 [L1-contract](../design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) 中的 12 条不可偏离契约（如正典 48 处纯路径修复、`realpath` 归组围栏、`AGENTS.md` 主锚、10 KB 警/15 KB 阻正文预算等）。
- **H1 / H2 实测闸门**：解锁第二份 L2（`L2-build-batch3-4`）前必须先销项的两项实测前提——H1（选定真实多模块业务代码仓与第 2 异构宿主）、H2（实测本机 Claude Code / Antigravity / Codex 原生 Agent Hooks 真实触发能力）。
- **`--strict` 模式**：`harness-check.py` 与 `skill-budget-check.py` 的门禁参数，命中违规/阻断时返回非零退出码供自动化拦截。
- **双轨回译**：4 宿主 `skills-sync-check.py` 每改必 0 违规；`en/` 英文镜像在独立功能分支的 P4 阶段暂缓，于 P5 集中一次性完整回译并 `--stamp`。

---

## 决策默认值清单（高风险·单向门 🔴 + 中风险·广影响 🟡，本波全部 `[ ]` 不预勾）

- [X] **1 【分支与回滚策略】独立功能分支 `feat/cross-host-batch1-2` 串行推进 P0–P5，P5 全绿后合并 `main`** · **中风险·广影响** 🟡 `〔置信:高〕`

  - **默认设计**：从当前 `main` 拉出独立功能分支 `feat/cross-host-batch1-2` 串行执行 P0–P5（每阶段至少 1 个独立 commit，其中 P2 本仓目录与入口搬迁严格做成 1 个可一键 `git revert` 的原子 commit）；在功能分支内执行 `en/` 双轨——P4 只同步 4 宿主、P5 集中回译 `en/` 并跑全 7 门终验，全绿后经人确认合并 `main`。
  - **推理**：严格兑现 L1 §四「仅独立功能分支允许暂缓回译，主干任意时刻 `i18n-check` 必全绿」契约，且支持整阶段安全回滚。
  - **来源**：L0 Q5-D；L1 §四。
- [X] **2 【P0 · 单向门前奏】全局写作规范落地 + 6 个残留文件 `git mv` 归档与 4 宿主清理执行序** · **高风险·单向门** 🔴 `〔置信:高〕`

  - **默认设计**：P0 按四步严格顺序执行——
    1. 备份 `~/.claude/CLAUDE.md` 与 `~/.codex/AGENTS.md`（加 `.bak-2026-12-08`），diff 预览经人 confirm 后，将 `global-agents-language` L0 定稿草稿写入两份独立实体文件的围栏外顶部（共链的 ZCode / Antigravity 自动生效）。
    2. 逐文件核实 `questionnaire-readability` 实态，确认全部落盘后勾销 `TODO.md` 滞后项（若查出漏项顺手补齐）。
    3. `git mv` 迁移 6 个残留 `docs/` 文件至 `harness/questionnaires/archive/grill-questionnaire/`（1 份）、`archive/retro-questionnaire/`（3 份）与 `harness/design/retro-questionnaire/`（2 份），同步 `archive/README.md` 与 `state.json` 并**先在本仓 commit 保史**。
    4. 逐实体锚点（`~/.claude/skills`、`~/.codex/skills`）diff 核对与迁移源逐字节全等后，按 `realpath` 去重清理全局残留副本；更新 `skills-sync-check.py` 过滤 `__pycache__`/`.pytest_cache`/`*.pyc`/`*.pyo`/`.DS_Store`/`*.swp`，跑通 `skills-sync-check.py` 0 违规。
  - **推理**：动用户全局文件与删无 git 保护的全局副本均触单向门，备份 + 先本仓提交再删全局可彻底杜绝信息丢失。
  - **来源**：L1 §2.6、§四。
- [X] **3 【P1 · 通用脚本接口规格】3 个通用脚本入包、统一 CLI 参数/退出码与仓根薄转发规格** · **中风险·广影响** 🟡 `〔置信:高〕`

  - **默认设计**：
    - `skills/project-state/scripts/state-db.py`：增 `--repo-root`（探测序：显式 > `git rev-parse --show-toplevel` > 向上找 `harness/` > `cwd`）；SQLite DDL 放宽 `role` 为 `TEXT NOT NULL CHECK (length(trim(role)) > 0)`，写入口动态读 `harness/state/role-rules.json` 合法 role 集校验；`psm:` 载体扫描 `TODO.md` + 根部含 `<!-- psm:begin -->` 的入口文件并 `realpath` 去重；`feature_list` 双路径探测，**两处同时存在 `exit 2` 阻断**。
    - `skills/project-state/scripts/state-check.py`：同根探测序与 `--repo-root`（保留旧位置参数兼容）；剥离本仓断言 ② 计数检查，保留 ①③④⑤⑥；扩充 `--selftest` 新增 3 类用例（自定义业务 role、非 `CLAUDE.md` 入口投影、双 `feature_list` 冲突阻断）。
    - `skills/doctor-harness/scripts/harness-check.py`：增 `--repo-root`（兼容旧位置参数）与 `--strict`（违规返回 `exit 1`，默认模式维持 `exit 0` 兼容巡检）；正则放行合法 `-shadow.md`；同步修订 `HARNESS-RULES.md` 第三/六节。
    - 仓根过渡：原 `scripts/{state-db,state-check,harness-check}.py` 改为 ≤15 行薄转发（透传参数/`stdout`/退出码，弃用提示**仅写 `stderr`**）；仓根 `scripts/audit-check.py` 重新激活既有 `check_counts()` 并加双 `feature_list` 冲突检测。
  - **来源**：L1 §2.5、§2.10。
- [X] **4 【P2 · 单向门原子迁移】本仓 `docs/` → `harness/` + 48 处正典纯路径修复 + `AGENTS.md` 单源合并规格** · **高风险·单向门** 🔴 `〔置信:高〕`

  - **默认设计**：P2 紧跟 P1（确保新脚本已支持 `AGENTS.md` 投影与新路径），在单一原子 commit 内完成 6 步：
    1. `git mv` 迁 `docs/{CONTEXT,OPEN-DECISIONS}.md` → `harness/`、`en/docs/{CONTEXT,OPEN-DECISIONS}.md` → `en/harness/`；
    2. 脚本化替换全仓活文档、`en/` 镜像与两份正典（48 处中英相对链接）路径；**用 `git diff docs/methodology/ en/docs/methodology/` 逐行核验确为 0 语义改动**，同步执行正典英文版 `--stamp`；
    3. 原子更新 `i18n-check.py` `TRANSLATABLE`、`audit-check.py` `COUNT_FILES`、`role-rules.json`、`state.json` 实体键（`re-import` 验证无漂移）；
    4. 将 `CLAUDE.md` 正文全量合并入 `AGENTS.md`（承接所有规则与 `psm:`/`hb` 围栏），`CLAUDE.md` 缩减为 4 行 `@AGENTS.md` 极薄指针文件；
    5. 落盘 `OD-25` 收口段并勾销 `TODO 挂账 c`；在 `ADR-0018` 与 `ADR-0033` 补纯路径特例注记；
    6. 跑全仓活文档断链扫描脚本 + `i18n-check` + `state-check` + `audit-check` + `harness-check --strict` 全绿。
  - **推理**：单原子批既避免半迁移态坏链，又允许一键回滚；逐行核查正典 diff 守住单向门底线。
  - **来源**：L1 §2.1、§2.2。
- [X] **5 【P3 · 宿主矩阵实测值与围栏落地】4 款宿主 `primitives` 实测写入与 `realpath` 归组围栏落地** · **中风险·广影响** 🟡 `〔置信:高〕`

  - **默认设计**：
    - 升级 `skills/host-bootstrap/HOST-MATRIX.json`：`entry_doc` 拆 `global_path` + `project_name`，新增 5 键 `primitives`（`claude-code` / `zcode`：`AskUserQuestion`/`Agent`/`SendMessage`/`/compact` + 各自配置目录；`antigravity`：`ask_question`/`invoke_subagent`/`send_message`/`/compact`/`null`；`codex`：按 P3 现场复核结果填实测值，无则填 `null` 走合法纯文本降级）。
    - 升级 `skills/host-bootstrap/ENTRY-TEMPLATES.md`：写入 4 组抽象能力短句单源、单/多宿主 `realpath` 自适应全局 `hb` 围栏模板，以及项目级 `- 治理档位: 轻量 | 标准 | 严格` 行（升级保留用户既有档位值）。
    - 在 `harness/adr/0030-*.md` 与 `harness/design/host-bootstrap/L1-contract-host-bootstrap.md` 头部加局部演进指针（不篡改正文）。
    - 经人 confirm + diff 预览后，按 `realpath` 归组更新共享全局入口 `~/.claude/CLAUDE.md`（多宿主紧凑原语对照表，自声明列 `claude-code / zcode / antigravity`）与独立入口 `~/.codex/AGENTS.md`（单宿主速查），并在本仓 `AGENTS.md` 项目 `hb` 围栏声明 `- 治理档位: 严格`。
  - **来源**：L1 §2.3、§2.4、§2.8。
- [X] **6 【P4a · 预算门禁脚本规格】`scripts/skill-budget-check.py` CLI 规格与 `--selftest` 覆盖** · **中风险·广影响** 🟡 `〔置信:高〕`

  - **默认设计**：新建纯标准库静态校验脚本 `scripts/skill-budget-check.py`（支持 `--repo-root`、`--json`、`--strict`、`--selftest`），退出码 `0` 全过 / `1` 仅警戒 / `2` 有阻断（`--strict` 下警戒亦返 `1`，供终验卡门）。校验 4 项：① 中文源 `description` 单条 ≤250 字且 11 条合计 ≤2,500 字（禁 `ADR-` 与相对链接）；② 去 frontmatter 后正文字节 `>10 KB` 警、`>15 KB` 阻；③ **先剥围栏代码块**再跑纯度正则（禁 `202\d-\d{2}-\d{2}`、`F\d{3,4}`、`\.\./\.\./`、硬编码工具名）；④ 显式白名单仅豁免 `HISTORY_LAYER`、`HOST-MATRIX.json` 及带 `# compat:` / 兼容注记行。内置 `--selftest` 覆盖 8 组正反用例（含 21 KB 短行拦截与代码块 JSON 日期豁免）。
  - **来源**：L1 §2.7。
- [X] **7 【P4b · 11 个 Skill 翻修与瘦身拆解蓝图】超 10 KB 文件拆分方案与一次性翻修清单** · **中风险·广影响** 🟡 `〔置信:中〕`

  - **默认设计**：在 P4a 预算脚本护航下，一次性完成全部 11 个 skill 的原语解耦、`description ≤250` 压缩、去断链与历史叙事、三档裁剪接入，并把 5 个超 10 KB 的 `SKILL.md` 全部瘦身压进 **≤10 KB（0 阻断且 0 警戒）**：
    - `design-questionnaire`（20.5 KB → ≤9.5 KB）：把「未验证假设台账 / 前置放权三分支 / 影子 spawn 细则 / 收尾面板细则」拆入同目录 `WORKFLOW-DETAILS.md`，历史叙事迁 `CHANGELOG.md`。
    - `long-running-agent`（14.4 KB → ≤9.5 KB）：把「多 worktree 准备与执行模式 / 失败恢复剧本」拆入同目录 `MULTI-WORKTREE.md`；去 `/compact`、`SendMessage`、`AskUserQuestion`、写死 `CLAUDE.md` 并接入三档裁剪（`.claude/` 迁 `./harness/` 与 `verification` 字段留批次 4 不抢跑）。
    - `grill-questionnaire`（14.3 KB → ≤9.5 KB）与 `action-questionnaire`（11.4 KB → ≤9.0 KB）：历史叙事迁 `CHANGELOG.md`，长格式细则归各自引擎参考件，保留精炼主流程与三档裁剪。
    - `grill-with-docs`（13.1 KB → ≤9.5 KB）：长对话示例拆入同目录 `EXAMPLES.md`。
    - 其余 6 个（4.3–7.5 KB）：原地去硬编码、压 `description`、清断链与日期、接入三档裁剪；`delegate/SKILL.md` 顶部增 5 行文卷速查索引节。
    - 同步全部实体锚点（`~/.claude/skills`、`~/.codex/skills`），确保 `skills-sync-check.py` 与 `skill-budget-check.py --strict` 双 0 违规。
  - **来源**：L1 §2.4、§2.7、§2.8；本次 11 个 `SKILL.md` 字节基线实测。
- [X] **8 【P4c · 影子双入口增量交互落盘规格】`design-Q` + `retro-Q` 引擎修订与四方 `FORK-NOTES.md`** · **中风险·广影响** 🟡 `〔置信:高〕`

  - **默认设计**：与 P4b 同批修改 `design-questionnaire` 与 `retro-questionnaire` 的 `QUESTIONNAIRE-FORMAT.md`、`PROCESSING-RULES.md` 与 `SKILL.md`：
    - 尾部「影子分歧」表下方新增「增量采纳区」（`[ ] 改采影子 #N` / `[ ] 转下波 #N`，全部默认 `[ ]` 不预勾）与「整体遗漏盲点」独立勾选区（`[ ] 盲点 N 纳入处理`）。
    - `PROCESSING-RULES.md` 写入 3 级解析优先级（① 补充声明/`✍️` 最高 ② 主区原默认 + 尾部勾采影子判无冲突直接覆写 ③ 主区显式反选与尾部矛盾报冲突问人；单向门项仍必复核）与晚到抽象一次确认协议。
    - 四家问卷 skill（含 `grill-Q`、`action-Q`，并补建 `design-Q/FORK-NOTES.md`）同步更新 `FORK-NOTES.md` 声明影子交互边界。
  - **来源**：L1 §2.11；L1-W00 dogfood 实证。
- [X] **9 【P5 · 集中回译与七门终验 + 仓外回归】批次 1–2 终验脚本清单** · **中风险·广影响** 🟡 `〔置信:高〕`

  - **默认设计**：P5 集中回译本批全部变动白名单文件（11 个 `en/skills/*/SKILL.md`、`en/skills/design-questionnaire/{QUESTIONNAIRE-FORMAT,PROCESSING-RULES}.md`、`en/harness/{CONTEXT,OPEN-DECISIONS}.md`、`en/README.md`、`en/CHANGELOG.md`）并逐个 `--stamp`，随后必须连过 **7 道校验门 + 1 项仓外实测** 全部退出码 0 才算收口：
    1. `python3 scripts/desensitize.py .`（0 命中）
    2. `python3 scripts/skills-sync-check.py`（4 宿主 0 违规）
    3. `python3 scripts/skill-budget-check.py --strict`（0 阻断、0 警戒）
    4. `python3 scripts/i18n-check.py`（0 违规、0 断链）
    5. `python3 skills/doctor-harness/scripts/harness-check.py --strict ./harness`（0 违规）
    6. `python3 skills/project-state/scripts/state-check.py`（0 阻断）+ `--selftest` 全绿
    7. `python3 scripts/audit-check.py`（计数与 TODO 全绿）
    8. **仓外隔离演示**：在 `/tmp` 新建干净 git 项目（含自定义业务 `role-rules.json` 与 `AGENTS.md`），直接调用全局 `~/.claude/skills/` 下的 3 个脚本跑通 `init → register → state-check → harness-check --strict` 全程 0 报错且不读写本仓。
  - **来源**：L0 验收 1–6；L1 §四。
- [X] **10 【批次 3–4 解锁闸门】解锁 `L2-build-batch3-4` 的两项硬实测前提（H1 / H2）** · **中风险·广影响** 🟡 `〔置信:高〕`

  - **默认设计**：P5 收口并合入 `main` 后，动笔写 `L2-build-batch3-4.md` 前必须先销项两项实测：① **H2 原生 Hooks 实测**——在本机实测 Claude Code、Antigravity、Codex 原生 Agent Hooks 的配置存在性与真实触发结果，产出实测记录以标定哪些宿主模板为 `verified`/`unverified`；② **H1 业务仓选靶**——由人选定 1 个含真实构建/测试命令的多模块业务代码仓，并敲定第 2 异构宿主（Codex 或 Antigravity）。两项销项后再开 `L2-build-batch3-4` 问卷。
  - **来源**：L0 Q5-D + 台账 H1/H2；L1 §2.9、§2.12。
- [X] **11 【feature 反推映射】P0–P5 拆为 7 条串行 `feature_list.json` 功能项** · **中风险·广影响** 🟡 `〔置信:高〕`

  - **默认设计**：后续衔接 `long-running-agent` 规划段时，本份 L2 直接按严格串行依赖链反推为 7 条高内聚功能项（避免 P4 单条过重）：`P0 前奏清理` → `P1 通用脚本入包` → `P2 本仓原子标准化` → `P3 矩阵与围栏` → `P4a 预算门禁脚本` → `P4b 11 Skill 翻修与影子交互` → `P5 集中回译与七门终验`；每条绑定对应的可执行脚本 DoD，单线程顺序交付。
  - **来源**：STAGE-SKELETONS L2 反简化锚点；`long-running-agent` §5.3。

---

## 低风险批量区（低风险·双向门 🟢 + 纯执行 ⚪，本波同样不预勾 `[ ]`）

> 批量要点无逐条勾选框；同意整包请在底部勾 `[x]`，个别想改动在「挑出:」下写编号和一句理由即可。

- **B1 治理收尾同步**：P5 收口同步更新根 `CHANGELOG.md`、`harness/STATUS-LOG.md`、`TODO.md`（勾销批次 1–2 与在途小批）与 `state.json` 节点 note（保持「活跃」直至批次 3–4 完成再 `merge`）。〔`long-running-agent` 收尾固定项〕
- **B2 改造前回归基线留存**：P1 改脚本前先跑并记录当前 `state-check --selftest`、`skills-sync-check`、`harness-check` 输出基线，改完确保既有功能 100% 无回归。〔STAGE-SKELETONS feature 模式 L2 必含〕
- **B3 仅项目侧 `skills/*/CHANGELOG.md` 留痕**：P4 翻修的每个 skill 均在各自仅项目侧 `CHANGELOG.md` 追加一条修订记录，承接迁出的历史出处（严守 ADR-0024）。〔ADR-0024〕
- **B4 新拆参考文件的同步与 `i18n` 边界**：P4 为 `design-Q`、`long-running-agent`、`grill-with-docs` 新拆的参考件（`WORKFLOW-DETAILS.md` / `MULTI-WORKTREE.md` / `EXAMPLES.md`）属规则本体同步 4 宿主，本批暂不强扩入 `i18n` `TRANSLATABLE` 白名单，防止翻译面失控。〔ADR-0025 随交付扩容先例〕
- **B5 失败回滚纪律**：任一阶段 DoD 未全绿不标 `passes: true`、不进下一阶段；P2 原子搬迁若遇断链或门禁失败，直接回滚该 commit 修复后重跑，不影响 P0/P1 成果。〔`long-running-agent` §9〕
- **B6 多会话切分预估**：P0–P5 建议分 4 个独立会话执行（会话 1：P0+P1；会话 2：P2+P3；会话 3：P4a+P4b；会话 4：P5 回译终验），跨会话严格从落盘文件重建上下文。〔`long-running-agent` §5.3〕

- [X] 整包采纳上述全部默认

挑出（可选，一行一条；挑出项转 L2-W01 深究，其余随整包落盘）：
挑出:

---

## 补充声明 

我大概跳过了一些决策没看，如果主区和影子方案有冲突，且均勾选，当前处理方案是什么？我预想的是按照线性阅读惯例，影子决策会覆盖主区勾选

<!-- 任何想补充的话、阶段拆分或 DoD 调整意见……没有就留空，agent 处理时必读 -->

---

## 影子分歧（第二意见 diff，人先看后答）

> 独立影子评审（零主会话上下文，仅读去倾向化影子卷 + `CONTEXT.md` + `L0/L1 定稿` + `ADR-0033` + 源码实查）已返回。17 条中大方向一致 8 条（#1 主体、#9 主体、B1–B6），提出重要实操纠偏或细化 9 条，另经源码核实抓出 **5 个致命施工暗坑**（主 agent 已逐一读源码确认属实）。
>
> **快捷表态规则**：主区勾选仍为基准；想直接**改采影子方案**，勾下方对应「增量采纳」框即可（留空 = 以主区为准）；下方 5 条实测盲点同理，勾 `[x]` 即直接并入 `L2-build-batch1-2.md`。

| 条目                  | 影子立场                                                                                                                                                                                                                                  | 主 agent 默认                                                          | 一句差异说明                                                                                           |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| **#1** 分支与回滚     | 增「仓外改前快照备份 + 双侧回滚」纪律，并明写 **P2 的 `en/` 路径/断链修复随 P2 原子提交**（只把内容译文暂缓至 P5）                                                                                                                        | 只写了 Git 功能分支与 P4 暂缓 `en/`                                    | Git 管不到本机全局目录与 `state.db`，影子补全了仓外回滚防线                                            |
| **#2** P0 顺序        | **先改 `skills-sync-check.py` 缓存过滤**，再核销 TODO，再 `git mv` 迁移并**更新 `retro-Q/SKILL.md` L59 旧指针**后提交清全局，最后落 `global-agents-language`                                                                              | 把 `skills-sync-check` 放第 4 步、未提 `retro-Q` L59 指针              | 过滤前置防 P1 放 `.py` 即炸同步门，且避免遗漏 `retro-Q` 内链                                           |
| **#3** P1 脚本规格    | 补 4 条源码级硬细节：① 升 `DB_VERSION = 2` 强建旧库 ② `cmd_update()` 补 Python 侧 `role-rules.json` 动态校验 ③ 清 `build_state_md` L319 死链与 `state-check` L277 旧提示 ④ `harness-check.py` 消歧旧位置参数(`./harness`)与 `--repo-root` | 未提 `DB_VERSION`、`cmd_update`、`build_state_md` 死链与参数消歧       | **源码实测纠偏**：已亲测源码确认 `cmd_update` 缺 role 校验且 L319 含本仓死链                           |
| **#4** P2 原子迁移    | 必须同步修**全仓约 19 份 `en/**/*.md` 头部 Translation Notice 里的 `docs/CONTEXT.md` 链接**，且严守「先改 zh 后改 en 再 `--stamp`」（过 `mtime` 检查）；`audit-check` 路径到 P2 再切                                                      | 只写了正典 48 处与 `en/harness/`，未提全部 `en/` 头部声明与 `mtime`    | **源码实测纠偏**：已亲测 `en/skills/design-Q/SKILL.md` L11 含 `docs/CONTEXT.md`，漏改必炸 `i18n-check` |
| **#5** P3 矩阵实测    | `primitives` 5 键**严禁照抄 L1 示例**，须 P3 逐宿主实测填值、未实证键一律填 `null`；先升矩阵验 `skills-sync-check` 再写模板与围栏                                                                                                         | 直接把 L1 示例里的 4 宿主原语名列作默认值                              | 守住「先实测再落矩阵」铁律，不把示例当实测                                                             |
| **#6** P4a 预算脚本   | 明确限定范围 = 中文分发 `.md`（**排除 `scripts/*.py`** 防误杀自测），**只剥围栏代码块、严禁剥行内反引号**，字节明确按二进制 `KiB`（10240 / 15360 B），行级豁免用 Markdown 安全注释 `<!-- compat: ... -->`                                 | 未明写排除 `scripts/*.py` 与禁剥行内反引号                             | 行内反引号里正是 `` `AskUserQuestion` `` 高发区，误剥会漏检                                            |
| **#7** P4b 瘦身与边界 | P4b 直接将 `long-running-agent` 的 `claude-progress.txt` 去前缀为 `progress.txt` + `<!-- compat: -->` 兼容注记（解决与 P5 验收 1 撞车），并显式纳入非 `SKILL.md` 分发文档纯度清理                                                         | 把 `claude-progress` 留 Batch 4，未把引擎/`HARNESS-RULES` 纯度清理单列 | **消解自相矛盾**：不先去 `claude-progress`，P5 预算/验收 1 门禁会直接报错                              |
| **#8** P4c 影子交互   | **纠正事实**：仅 3 家（`retro-Q`/`grill-Q`/`action-Q`）有 `FORK-NOTES.md`，canonical `design-Q` 按规则不建此文件；且应**先改 canonical `design-Q` 引擎再 diff 同步 `retro-Q`**                                                            | 写了补建 `design-Q/FORK-NOTES.md`                                      | 核实源码确实仅 3 家有 `FORK-NOTES.md`，按规则无分叉不硬造文件                                          |
| **#11** feature 拆分  | 反推为 **10 条独立可测 feature**（拆开 `global-agents-language` 仓外 confirm、P1 脚本 vs `audit-check`、P4a/P4c/P4b，锁死 P2 单条原子块）                                                                                                 | 反推为 7 条 feature                                                    | 10 条粒度更匀、仓外单向门隔离更干净，且防单会话爆上下文                                                |

*(注：#9 影子补细了 5 组 `/tmp` 仓外隔离实测用例；#10 影子补齐了解锁 Batch 3–4 的 4 项硬实测证据清单。)*

### 增量采纳区（可选：仅勾你想**改采影子方案**的条目；留空 = 以主区为准）

- [X] **改采影子 #1**（加仓外改前快照双侧回滚 + 明定 P2 `en/` 路径随 P2 原子修）
- [X] **改采影子 #2**（P0 顺序改先修 `skills-sync-check` 过滤 + 顺修 `retro-Q` L59 旧指针）
- [X] **改采影子 #3**（P1 补 `DB_VERSION=2`、`cmd_update` 动态 role 校验、清 `build_state_md` 死链、`harness-check` 参数消歧）
- [X] **改采影子 #4**（P2 同步修全仓约 19 份 `en/**/*.md` 头部声明 + 先 zh 后 en 守 `--stamp` `mtime` + P2 再切 `audit-check` 路径）
- [X] **改采影子 #5**（P3 逐宿主实测后再填 `primitives`，未实证键填 `null`，不照抄 L1 示例）
- [X] **改采影子 #6**（`skill-budget-check.py` 排除 `scripts/*.py`、禁剥行内反引号、按 `KiB` 计量、用 `<!-- compat: -->` 豁免）
- [X] **改采影子 #7**（P4b 顺手把 `claude-progress.txt` 去前缀加 `<!-- compat: -->` 避 P5 门禁撞车 + 显式纳入非 `SKILL.md` 纯度清理）
- [X] **改采影子 #8**（不硬建 `design-Q/FORK-NOTES.md`，只更新现有 3 家 `FORK-NOTES.md` + 先改 `design-Q` 再 diff 同步 `retro-Q`）
- [X] **改采影子 #11**（反推为 10 条独立 feature 粒度 + 吸收 #9 五组仓外实测与 #10 四项解锁证据）

### 影子额外揪出的 5 条源码实测盲点（勾 `[x]` 即直接并入 `L2-build-batch1-2.md`）

- [X] **盲点 1【跨批门禁自相矛盾】`claude-progress.txt` 留在 Batch 4 会直接炸穿 P5 验收 1 与预算门禁**（与改采影子 #7 联动：勾此项即在 P4b 先完成文本去前缀 + `<!-- compat: -->` 注记，只把 `verification` 与业务仓实战留 Batch 4）。
- [X] **盲点 2【`state-db.py` 源码级安全漏洞】`cmd_update()` 缺 Python 层 role 校验 + 须升 `DB_VERSION = 2` + 清 `build_state_md` L319 死链**（主 agent 已读源码证实；勾此项即锁死进 P1 DoD）。
- [X] **盲点 3【P2 断链与 `mtime` 暗坑】全仓 19 份 `en/**/*.md` 头部 Translation Notice 均含 `docs/CONTEXT.md` 链接 + `--stamp` 校验 `mtime`**（主 agent 已读源码证实；勾此项即锁死进 P2 原子清单）。
- [X] **盲点 4【非 `SKILL.md` 分发文档纯度清理与 3 家 `FORK-NOTES` 实态】**`HARNESS-RULES.md`、`PROCESSING-RULES.md` 与 3 份 `FORK-NOTES.md` 含大量历史日期/`F0xx`/`../../`，且 `design-Q` 无 `FORK-NOTES.md`（勾此项即显式纳入 P4b 清理清单与正确 3 家更新）。
- [X] **盲点 5【动态 `psm:` 扫描的静默漏检漏洞】**：若 `state-check.py` 断言 ① 只扫「当前含 `<!-- psm:begin -->` 的文件」，围栏被误删后断言 ① 会静默返回 0 违规。→ 勾此项即在 P1 锁死「存在 `state.json` 时，至少 1 份非指针项目根入口文档须含 `psm:` 围栏，全无必报提醒」。

---

## 处理报告 · L2-build-batch1-2 W00（2026-12-08 落盘与过闸留痕）

- **落盘**：主清单 11/11 + 批量区 6/6 + 尾部改采影子 9/9（#1/#2/#3/#4/#5/#6/#7/#8/#11，顺吸收 #9 五组仓外实测与 #10 四项解锁证据）+ 源码实测盲点 5/5 全部按 L1 §2.11 线性阅读覆写规则（尾部影子覆盖主区默认）即时落盘至 [L2-build-batch1-2.md](../../../design/cross-host-meta-methodology/L2-build-batch1-2.md)（五必含全覆盖，10 条串行独立可测 feature 项，无需 W01）。
- **补充声明处置**：正面确认「线性阅读惯例下尾部影子覆盖主区勾选」与 L1 §2.11 3 级解析优先级第 ② 条完全一致；因用户注明跳过了部分细节，报告附 30 秒核心变更速览高亮 2 条单向门（P0 仓外保史与 P2 原子迁移）及关键源码级避坑项。
- **新增/更新文件**：新增 `L2-build-batch1-2.md`（升「生效」）；更新 `TODO.md`、`harness/questionnaires/archive/README.md`、`delegation-log.md`（D2/D3 各追加 1 条）、`harness/state/state.json`。
- **质量信号**：不预勾轮全显式勾选，影子一致率 8/17（约 47%），9 条源码级施工纠偏 + 5 条实测盲点均经尾部增量区一键吸收。
- **L2 层闸门裁决（2026-12-08）**：无补充，2 条单向门与核心影子升级方案复核确认，`L2-build-batch1-2` 定稿过闸，进入 design-Q 单次收尾面板（四问）。
