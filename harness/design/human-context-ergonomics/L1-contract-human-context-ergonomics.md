# L1-contract-human-context-ergonomics.md · 人机双上下文分治与工作流人因减负（接口契约定稿）

> 导览：① 位置与职责（`L1-contract` 契约层：锁定第一批轻量热修涉及的视图分工、指纹协议、状态投影去黑话、全局入口维护与验收门禁，作为唯一轻量实现下游接口骨架；按人于 `L0` 闸门裁决，本 feature 不另设 `L2-build`） ② 覆盖范围（`PROJECT-OVERVIEW.{md,html}`、`scripts/audit-check.py`、`harness/state/state.json`、`TODO.md`、`skills/host-bootstrap/ENTRY-TEMPLATES.md`、`skills/{proj-overview,host-bootstrap}/SKILL.md`、`README.md`、宿主全局入口及 `ADR-0037`；正典与 `skill` 减员留第二批） ③ 上下游依赖（继承 [L0-vision](L0-vision-human-context-ergonomics.md) 的「`.md` 快速入门 / `.html` 全覆盖字典」、两步走节奏与「净行数不增」硬约束；直接约束第一批实现与紧随的 `Antigravity` + `ZCode` 真实靶仓批次 4 实战） ④ 契约项声明（下文第 `1–7` 模块契约、`5` 项明文指纹语法、`hb` 围栏严守边界及「不改 `state-db.py` / `state-check.py`」为第一批实现硬约束）

## 1. 模块边界与职责矩阵

| 模块 | 本批职责 | 绝对边界（严禁越界） |
|---|---|---|
| [PROJECT-OVERVIEW.md](../../../PROJECT-OVERVIEW.md) | 专任**精简快速入门**：让隔期失忆的人 `≤3` 分钟恢复核心心智（**不设固定行数数字上限**） | **禁放** `36` ADR/`20` OD 全量长表、冗长 `DFS` 四大图与静态「此刻下一步」双写段；禁用未展开工程缩写 |
| [PROJECT-OVERVIEW.html](../../../PROJECT-OVERVIEW.html) | 专任**离线全覆盖项目字典**：承载全部 ADR、活体 OD、完整机制链与全量检索 | 删除 `372–379` 静态下一步（改直链 `TODO.md`）；禁止 `input` 输入途中自动跳页抢焦点；保持零外部构建 |
| [audit-check.py](../../../scripts/audit-check.py) | 用 `5` 项明文轻量指纹取代 `st_mtime` 检测总览滞后，并补 `--selftest` | 不改 `COUNT_FILES` 对 `11` skill 一致性校验逻辑（留第二批实证裁并后联动）；日常小提交 `0` 误报 |
| [state.json](../../state/state.json) + [TODO.md](../../../TODO.md) | 将 `meta.status_line` / `meta.next` 改为大白话、刷新 `generated_at` 并清理 `TODO` 非围栏黑话 | **第一批零改动 `state-db.py` 与 `state-check.py`**；**保留 `psm` 围栏**（防 `gate.py:230` 将提醒码 `1` 误判总失败）；不擅自勾销 `批次 3` 待真仓闭环项 |
| [ENTRY-TEMPLATES.md](../../../skills/host-bootstrap/ENTRY-TEMPLATES.md) + 本机全局入口 | 模板 `1A/1B` 原地改写既有 `面向与体检` 单行（`1–2` 行紧凑跨项目四意图纠偏提示） | **不限死含 `harness/` 才激活**（纯新项目起手同样提示）；围栏外绝不写预算纯度禁用词；清理 `~/.claude/CLAUDE.md:34–47` 拆作独立人审步骤 |
| [proj-overview/SKILL.md](../../../skills/proj-overview/SKILL.md) / [host-bootstrap/SKILL.md](../../../skills/host-bootstrap/SKILL.md) / [README.md](../../../README.md) | 对齐「入门/字典分家」「全局规则维护」「唯一 `4` 意图分类」并同步 `en/` 与四宿主 | `proj-overview/SKILL.md` **禁止耦合仓内私有 `scripts/audit-check.py`**；`en/` 只跟变动对外白名单 |
| [ADR-0037](../../adr/) + 规范过渡声明 | 立 `ADR-0037` 记录职责分家、全局规则自纠偏与指纹保鲜权衡，关联注明 `ADR-0034` 局部修订 | 不修改 `ADR-0034` 历史正文；显式声明 `methodology_v5.md:324` 与 `HARNESS-RULES.md:66` 第一批暂留旧口径 |

---

## 2. 核心接口契约（硬约束）

### 2.1 `PROJECT-OVERVIEW.md`（快速入门）结构契约

固定四段（自然篇幅、无硬行数上限），由上至下：
1. **页眉声明与指纹注释**：时间戳 + 源文件指针 + 「只读快速入门（全量明细与搜索见 `PROJECT-OVERVIEW.html`）」声明 + `<!-- overview-fingerprint: ... -->`（格式见 `2.3`）。
2. **定位与底座**：`1` 句主命题 + `3` 条人话核心底线（双支柱逻辑 + 人拍板/留痕/独立验/单向门先停 + 规范优先级）。
3. **三层全貌与核心脉络**：
   - `1` 张去缩写三层拓扑图（`L0 核心规则 → L1 两大运作域：认知把关 vs 工程护栏 → L2 模块能力`，禁止 `SUB1–4` 循环箭头引发「`4` 层」误读）；
   - **`4` 行核心运行链白话摘要**（认知防呆链 / 权限脱敏链 / 状态防漂移链 / 跨宿主门禁链，每链 `1` 句话穿透入口与出口，防止沦为第二份 `README`）；
   - **`5` 行物理目录定位简表** + **唯一口径四大自然意图动作卡**（`想清楚 / 挑毛病 / 动手干 / 看全局`）。
4. **检索直达区**：直链 [TODO.md](../../../TODO.md)（此刻待办与下一步）、[PROJECT-OVERVIEW.html](../../../PROJECT-OVERVIEW.html)（全量 ADR/OD 字典）、[CONTEXT.md](../../CONTEXT.md)（术语表）与冷台账指针。

### 2.2 `PROJECT-OVERVIEW.html`（项目字典）极简改造契约

1. **去双写与更新快照**：彻底移除第 `372–379` 行静态「此刻下一步」清单，替换为直链 [TODO.md](../../../TODO.md) 的极简跳转卡片；同步刷新第 `351–352` 与 `516` 行的过期批次里程碑；清理内嵌 `SKILLS` 数据中残存的非规范 `闭环收尾`/`横切基建` 分类与第 `544` 行「`≤2` 文件」旧表述。
2. **全标签零破坏检索（~`25` 行 JS + `3` 行 CSS）**：
   - 保持静态 HTML 结构不重写、禁止向文本节点插入 `<mark>`；
   - `#globalSearch` 扫描全 `6` 个 `.panel`（含 `BFS`、`DFS`、`Tab 6` 索引及 `ADR`/`OD`/`Skill`）下卡片、表格行与 `<details>` 项的 `textContent`，命中切 `.search-hit` 高亮边框类（`ADR`/`OD` 保留自动展开）；
   - `#searchBanner` 输出各页命中数可点击徽章（如 `驾驶舱(1) · BFS(2) · ADR(3)`），**仅当人点击徽章时切页并平滑滚动到首个命中卡**，不在打字中途自动抢焦点跳页。

### 2.3 `overview-fingerprint` 与 `scripts/audit-check.py` 校验契约

- **明文轻量 `5` 项指纹格式（`.md` 与 `.html` 页眉完全同串）**：
  ```html
  <!-- overview-fingerprint: mainline=<id>;tree=<id:status,...>;adr=<数量>:<最大编号>;od=<活项数>;skills=<目录数>:<非历史分发文件数> -->
  ```
  - `mainline` 与 `tree` 取 `harness/state/state.json` 的 `tree.mainline` 及按 `id` 排序的 `id:status`（忽略 `note` 与 `generated_at`）；
  - `adr` 取 `harness/adr/*.md` 文件数量与四位最大编号；
  - `od` 取 `harness/OPEN-DECISIONS.md` 二级标题 `## OD-` 活项总数；
  - `skills` 取 `skills/` 子目录数及其中排除 `DESIGN.md`、`CHANGELOG.md`、`__pycache__` 后的分发文件数（改既有 `SKILL.md` 正文零误报，增删类似批次 `3` 的新工具模板或指引文件立刻检出）。
- **校验逻辑与 `--selftest`**：`check_overview_freshness()` 优先解析双视图页眉 `overview-fingerprint` 与当前仓库实算值逐项比对（缺失指纹则退回提醒），不再使用 `st_mtime`；新增 `--selftest` 验证「假改动树/ADR/OD/skills 非历史文件数 → 必出 `[overview]` 提醒；仅改 `TODO.md` 勾选项或文件 `mtime` → 0 误报」。

### 2.4 全局入口 `hb` 围栏模板与围栏外人审清理契约

1. **`ENTRY-TEMPLATES.md` 模板 `1A / 1B`（原地精写、跨项目激活）**：
   - 将第 `45` 与 `63` 行原「`面向与体检:...`」单行原地改写为 `1–2` 行紧凑路由：含「**四意图选路（想清楚=确认/设计 · 挑毛病=压测 · 动手干=长期/下放 · 看全局=总览/体检）+ 细节对齐用确认/边界不清用设计 + 发现入口或规则偏离请主动提醒纠偏**」及升级体检口令。
   - **纯度合规**：围栏代码块外正文严禁裸现单工具文件名、历史日期或工单编号，确保 `skill-budget-check.py --strict` 零阻断。
2. **本机全局入口写入双步走单向门**：
   - 先备份再逐份展示完整 diff 经人显式确认后执行：
     - **动作 A（围栏内）**：按 `realpath` 归组更新共链物理文件（`` `~/.claude/CLAUDE.md` `` ← `` `~/.zcode/AGENTS.md` `` / `` `~/.gemini/GEMINI.md` ``）及 `` `~/.codex/AGENTS.md` `` 的 `hb` 围栏（并校验两条 symlink 未被拆断）；
     - **动作 B（围栏外独立人审清理）**：单独呈示并由人批准删除 `` `~/.claude/CLAUDE.md` `` 第 `34–47` 行旧触发边界表与「体量判据（按文件数分流）」段落。

---

## 3. 全局选型与被否决替代方案

| 议题 | 本批选型 | 被否决替代方案 | 否决理由 |
|---|---|---|---|
| **总览防滞后检测** | `5` 项明文轻量结构指纹 | ① `st_mtime` 跨多文件扩扫；② 不透明 SHA 摘要；③ 仅 `tree + adr + skills 目录数` | ① 切分支与日更 `TODO` 制造误报；② AI 无脚本辅助算不出 SHA；③ 实测无法捕获 `f93ed55` 类增文件跃迁 |
| **状态投影去黑话** | 改 `state.json` `meta` 白话 + `re-import` | ① 改 `state-db.py` / `state-check.py` 拆模板；② 直接删 `TODO.md` `psm` 围栏 | ① 触发四宿主脚本同步税；② `gate.py:230` 将提醒码 `1` 误判总失败 |
| **HTML 全标签搜索** | `~25` 行 `textContent` 外框高亮 + 点击徽章切页 | ① `input` 自动切页 + `<mark>` DOM 改写；② 彻底删除 `.html` | ① 抢焦点且增加百行前端维护债；② 违反 `.html` 专任全覆盖字典裁决 |
| **全局 `hb` 意图路由** | 原地替换 `1–2` 行（跨新老项目生效） | ① 仅在已建 `harness/` 项目才激活；② 原封保留外围 14 行旧表再叠加 | ① 从零启动新想法时缺模型纠偏；② 留双份路由违背净行数不增 |
| **`.md` 快速入门内容** | 自然结构含 `4` 行核心链摘要与目录表 | ① 强制 `60–80` 行数字上限；② 极简去掉一切运行链描述 | ① 补充声明明确禁止再设硬数字；② 失去运行链将沦为第二份 `README` |

---

## 4. 部署运维、规范优先级声明与验收门禁

1. **上位规范过渡声明**：因第二批才统一评估正典与 `skill` 家族减员，实施 `ADR-0037` 时须在其文内及关联位置显式标注「[methodology_v5.md](../../../docs/methodology/methodology_v5.md#L324) 与 [HARNESS-RULES.md](../../../skills/doctor-harness/HARNESS-RULES.md#L66) 第一批暂留旧『同构双格式无上限』措辞，第二批实战收口后统一对齐」。
2. **文件登记与门禁防阻断（盲点 `2` 对策）**：第一批每新增或改名受管文档（含 `L0-vision`、`L1-contract`、`ADR-0037` 与归档问卷）后，必跑 `python3 skills/project-state/scripts/state-db.py batch-scan --repo-root .` 并确认无未登记警告，防止 `state-check.py` 断言 ③ 返回 `1` 触发 `gate.py:230` 退出码阻断。
3. **第一批总验收清单**：
   - `python3 scripts/audit-check.py --selftest` 全绿，且真实仓库校验输出 `0` 违规（无假绿、无日更误报）；
   - `python3 scripts/skill-budget-check.py --strict`、`python3 scripts/i18n-check.py .`、`python3 scripts/skills-sync-check.py .` 与 `python3 scripts/desensitize.py .` 全 `0` 违规；
   - `python3 scripts/gate.py check` 全 `8` 项 `[PASS]` 且总体净行数下降；
   - 本机全局入口 `realpath` 备份就位、软链不断、diff 经人逐份批准落盘；
   - 随后携 `Antigravity` 与 `ZCode` 立即开启真实业务仓 `批次 4` 实战，待隔期 `≥3` 天在净新状态下重测失忆验收（`≤15` 分钟过关）。
