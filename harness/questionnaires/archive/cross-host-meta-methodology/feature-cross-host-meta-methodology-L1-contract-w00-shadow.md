---
mode: feature
wave: 0
stage: L1-contract
created: 2026-12-08
status: archived
shadow: true
---

# 影子卷 · L1-contract W00（去倾向化独立第二意见版）

> 本卷为去倾向化版本：已移除主问卷的全部默认契约倾向、推理理由与置信度，仅保留 12 条主清单契约问题与 7 条批量区问题、一手实测事实与出处（均为出题方陈述，可质疑）。请逐条给出你的独立立场与一句理由，并在末尾指出任何架构硬伤或遗漏盲点。

---

## 术语速查

- **ADR-0033 / ADR-0030 / ADR-0031**：跨工具元方法九原则决议 / `host-bootstrap` 入库决议 / 不可破坏历史保史决议。
- **OD-25 / OD-30 / OD-36**：本仓 `CONTEXT`/`OD` 留在 `docs/` 历史豁免 / 全仓 skill 计数单源检查 / N=1 实战证据边界。
- **`hb` 围栏 / `psm:` 围栏**：落装路由区 / 状态机投影区。
- **`core.hooksPath`**：Git 配置项，启用后会跳过 `.git/hooks/` 下全部既有钩子。

---

## 主清单契约问题（1–12）

1. **【实测硬冲突】本仓 `docs/CONTEXT.md`（128 引用）与 `docs/OPEN-DECISIONS.md`（245 引用）迁入 `harness/` 时的正典 48 处链接解法**：L0 同时定了「不动两份正典正文」与「把这两份文件迁入 `harness/`」；但实测两份正典内有 23 处中文 + 25 处英文相对链接指向它们（搬走文件不动链接会立刻断链且 `i18n-check` 报错）。在 L1 应定什么契约解法？（出处：H4 实测；L0 W01 Q3-A；L0 W00 `#5`）
2. **【实测硬冲突】三宿主全局入口文档共链的 `hb` 围栏拓扑契约**：实测 `~/.zcode/AGENTS.md` 与 `~/.gemini/GEMINI.md` 均软链指向 `~/.claude/CLAUDE.md`（仅 `~/.codex/AGENTS.md` 独立）。若写单宿主专属原语速查会互相覆盖。L1 应采用什么全局入口与围栏拓扑？（出处：实测结果；ADR-0033 决策 2）
3. **【本仓标准化】本仓 `CLAUDE.md` 与 `AGENTS.md` 双入口合并形态**：Claude Code 默认读 `CLAUDE.md`，ZCode / Codex / Antigravity 默认读 `AGENTS.md`。合并双入口时应以谁为唯一实体主锚，另一份如何兼容四款工具自动发现？（出处：L0 W01 Q3-A；TODO 挂账 c）
4. **【批次 1】`HOST-MATRIX.json` 静态原语 schema 与 11 个 skill 抽象意图措辞**：矩阵中静态原语字段应定义哪些键？11 个 skill 正文的抽象能力意图与纯文本降级句应如何标准化？（出处：ADR-0033 决策 2–3）
5. **【批次 1】3 个通用脚本入包路径、去本仓化与仓根过渡契约**：`state-db.py`、`state-check.py`、`harness-check.py` 入包路径、默认项目根探测、SQLite `role` 校验去写死、`psm:` 入口探测、仓根薄转发（输出流与退役窗）以及本仓计数防线回迁 `audit-check.py` 应如何界定接口契约？（出处：ADR-0033 决策 4；L0 验收 3）
6. **【批次 1】`skills/` 下 6 个残留 `docs/` 文件归档落位与 4 宿主清理契约**：H3 实测 4 份历史问卷原文 + 2 份 `retro-Q` 设计史料与 4 宿主全局侧全等且归档无重复。它们在本仓应迁至何处？全局侧应按何顺序清理？（出处：L0 W01 Q4-A ① + 盲点 3；H3 实测）
7. **【批次 2】机械预算门禁脚本落点与阈值/纯度契约**：机械预算门禁应独立成脚本还是并入 `skills-sync-check.py`？中文源 `description` 上限、正文防膨胀门槛与纯度正则（日期/feature 编号/父路径链接）及豁免边界应如何定义？（出处：ADR-0033 决策 5；L0 验收 5）
8. **【批次 2】项目级 `hb` 围栏三档治理声明与裁剪矩阵契约**：三档声明语法、缺省时的文件存在性推演规则，以及轻量/标准/严格三档下各 skill 的裁剪边界应如何规定？（出处：ADR-0033 决策 6；L0 验收 6）
9. **【批次 3】双层确定性门禁与既有钩子共存契约**：底线层 `git hooks` 的内容与安装共存机制（在严禁覆写既有 `.git/hooks/*` 与严禁无警告设 `core.hooksPath` 前提下），以及可选原生 Agent Hooks 模板的存放与 `unverified` 标注契约应如何设计？（出处：ADR-0033 决策 7；L0 验收 7）
10. **【批次 4】`long-running-agent` 路径迁 `./harness/`、三脚本联动与验证字段契约**：新路径与去工具名文件名、兼容旧 `.claude/` 探测优先级、三脚本联动方式、以及 `feature_list.json` 最小客观验证字段 schema 应如何定义？（出处：ADR-0033 决策 9；L0 验收 9）
11. **【补充需求】影子机制双入口交互与解析优先级契约**：在 `design-Q` 与 `retro-Q` 实现问卷尾部勾选与晚到兜底确认时，如何避免主区勾选与尾部表态形成双真相源冲突？解析优先级与晚到确认交互应如何规定？（出处：L0 W01 Q1-C / Q1.1-C）
12. **【批次 4】棕地源码反提入口与 feature 合并刷新派生视图契约**：在不新增第 12 个 skill 前提下，棕地源码反提应并入哪个既有流程、产出什么最小产物？feature 合并刷新 `PROJECT-OVERVIEW.md` 与 `CONTEXT.md` 应挂在何处触发？（出处：ADR-0033 决策 8；L0 验收 8）

---

## 批量区契约问题（B1–B7）

- **B1 模块边界与职责总表**：L1 应如何划分本次改造的模块边界表？
- **B2 全局选型与被否决清单**：L1 应固化哪几组关键架构选型及被否决替代方案？
- **B3 `skills-sync-check.py` 过滤规则与历史档指针规范**：同步脚本应忽略哪些临时产物？历史 ADR-0030 与旧 `host-bootstrap` L1 应如何同步修订？
- **B4 `harness-check.py` 放行 `-shadow.md` 同步规则权威**：改脚本放行 `-shadow.md` 时需联动哪份权威文档？
- **B5 弱模型降级红线与实战选靶防伪细则**：如何界定弱模型「合法降级」与「流程违规」，以及实战选靶的防伪细则？
- **B6 ADR 识别结论**：本层（含本仓标准化收口 OD-25 与双入口合并）是否需要新立 ADR？
- **B7 在途小批具体落位契约**：`delegate` 文卷索引、`global-agents-language` 与 `questionnaire-readability` TODO 勾销的落位契约应如何定？


---

## 影子独立评审答卷原文（2026-12-08，零主会话上下文）

### 一、主清单契约问题（1–12）

1. **正典 48 处链接解法**：主推经人单向门批准的「纯路径机械替换特例（仅改链接目标路径、0 语义改动 + 同步 `en/` 镜像路径与 `zh-hash` stamp）」；否决留存根或软链；若人坚持正典一字节不动，则应回调推迟物理迁移。
2. **三宿主全局入口共链拓扑**：按全局入口 `realpath` 归组自适应渲染——独立物理文件（如 `` `~/.codex/AGENTS.md` ``）写 3–5 行单宿主原语速查；被多宿主软链共用物理文件（`` `~/.claude/CLAUDE.md` ``）不拆软链，围栏改写 4–6 行多宿主紧凑对照表并在自声明行标明共链宿主列表。
3. **本仓双入口合并形态**：`AGENTS.md` 为唯一实体主锚，`CLAUDE.md` 保留 3–5 行跨平台极薄指针文件（`@AGENTS.md` + 显式阅读链接，不含正文与围栏）；否决 git 软链。
4. **`HOST-MATRIX.json` 静态原语 schema**：新增扁平 `primitives` 5 键（`ask_user`、`subagent`、`agent_messaging`、`context_compact`、`hooks_config_dir`，`string | null`）；同步将 `entry_doc` 拆清 `global_path` 与 `project_name`；11 个 skill 统一引用 4 组标准化抽象意图短句模板（单源落 `ENTRY-TEMPLATES.md`）。
5. **3 个通用脚本入包与去本仓化**：`state-db.py`/`state-check.py` 入 `skills/project-state/scripts/`，`harness-check.py` 入 `skills/doctor-harness/scripts/`；根探测序为显式参数 > `git rev-parse --show-toplevel` > 向上找 `harness/` > `cwd`；`state-db.py` 放开 `role CHECK` 为非空 + 写入口按项目 `role-rules.json` 动态强校验；`psm:` 按 `TODO.md` + 现存入口动态发现并 `realpath` 去重；仓根薄转发提示仅走 `stderr` 并定退役窗；计数回迁激活 `scripts/audit-check.py` 既有 `check_counts()`。
6. **6 个残留 `docs/` 归档与清理**：4 份历史问卷迁 `harness/questionnaires/archive/grill-questionnaire/`（1 份）与 `archive/retro-questionnaire/`（3 份）并登 `archive/README.md`，2 份设计史料迁 `harness/design/retro-questionnaire/`，全部 `git mv` 留史绝不进 `waste/`；先本仓提交 → 逐宿主 diff 核对全等 → 按 `realpath` 去重删 4 宿主副本 → 复跑校验 0 违规。
7. **机械预算门禁**：独立新建 `scripts/skills-budget-check.py`；硬卡中文源 `description` 单条 ≤250 字且合计 ≤2,500 字（不卡 `en/`）；正文以字节/字符数为主控（10 KB 警、15 KB 阻）；纯度正则前必须剥离围栏代码块，豁免 `HISTORY_LAYER` 与 `HOST-MATRIX.json`/兼容注记行。
8. **项目级三档治理声明**：项目级 `hb` 围栏固定一行 `- 治理档位: 轻量 | 标准 | 严格`（升级保留用户既有值不覆写），缺省按存在性确定性推演且禁静默升档；轻量档零状态机/`STATUS-LOG`/`PROJECT-OVERVIEW`/`skill CHANGELOG` 且默认关影子，标准档启用 `harness/` 与 `git hooks`，严格档全量启用。
9. **双层确定性门禁与共存**：底线层由独立 CLI 承载，`git hooks` 薄调度（明示不替代 OD-1 人审）；已设 `core.hooksPath` 绝不篡改；目标钩子已存在时经人确认重命名为 `<hook>.local` + 包装器先执行 `.local` 透传退出码再跑 `hb` 段，绝不触碰未涉钩子（如 `commit-msg`）；原生 Agent Hooks 模板单文件存放于 `host-bootstrap` 下默认标 `unverified`。
10. **`long-running-agent` 路径迁 `./harness/`**：默认 `harness/feature_list.json` 与 `harness/progress.txt`（补登 `HARNESS-RULES.md` 第六节）；三脚本统一探测 `harness/` 优先 > `.claude/` 回退，两处同时存在直接报阻断冲突；新标 `passes: true` 须带向后兼容 `verification` 对象（`command`、`exit_code: 0`、`evidence`、`verified_at`），禁改断言凑通过。
11. **影子双入口交互与解析优先级**：尾部表态项与盲点项全部默认 `[ ]` 不预勾；3 级解析优先级：① `补充声明`/`✍️` 最高 ② 主区保持原默认 + 尾部勾采影子/转下波 = 无冲突生效 ③ 主区有显式反选且与尾部矛盾 = 报冲突并在落盘前问人（单向门仍必复核）；晚到兜底只对比用户实际答案后合并一次紧凑确认。
12. **棕地反提与合并刷新视图**：并入 `design-Q` 存量仓前置步（`host-bootstrap` 棕地联动），复用既有载体（标准/严格档产初版 `PROJECT-OVERVIEW.md` + `CONTEXT.md` 草稿，轻量档落入口或 L0 现状节）；刷新主挂 `long-running-agent` 合并收口固定项 + `project-state merge` 提醒 + `retro-Q` 体检巡检。

### 二、批量区契约问题（B1–B7）

- **B1**：七模块（M1–M7）对齐既有 `host-bootstrap`/`doctor-harness`/`project-state` 三邻边界。
- **B2**：L1 固化 7 组契约级选型与被否决项并回锚 ADR-0033。
- **B3**：`skills-sync-check.py` 双侧过滤 `__pycache__`/`.pytest_cache`/`*.pyc`/`*.pyo`/`.DS_Store`/`*.swp`；ADR-0030 与旧 L1 仅加演进指针不篡改正文。
- **B4**：同步修订 `HARNESS-RULES.md` 第三节与第六节及 `doctor-harness/CHANGELOG.md`。
- **B5**：切分载体降格合法降级 vs 违纪红线；实战选靶硬门槛含故意注入违规拦测，结论锚 OD-36。
- **B6**：不新立重复 ADR，OD-25 收口 + ADR-0011 指针，正典纯路径特例补极简豁免注记即可。
- **B7**：`delegate` 索引并入批次 1–2；`global-agents-language` 先落围栏外并明确覆盖 `` `~/.codex/AGENTS.md` ``；`questionnaire-readability` 逐条核实再勾销。

### 三、整体框架质疑 / 遗漏盲点

1. `harness-check.py` 第 191 行违规恒返回 `exit 0` 且三脚本根路径参数风格不统一，直接接 `git hooks` 会静默放行。
2. `HOST-MATRIX.json` 第 49 行 `"GEMINI.md / AGENTS.md"` 拼接串程序不可解析，须拆 `global_path` 与 `project_name`。
3. 本仓 `CONTEXT`/`OD` 迁入 `harness/` 须原子联动 `i18n-check.py` 白名单、`en/docs/` → `en/harness/` 相对路径深度变化、`state.json` 实体键与 `role-rules.json`。
4. `global-agents-language` 易漏独立文件 `` `~/.codex/AGENTS.md` ``；影子尾部采纳须明确与预勾默认 `[x]` 无冲突的解析规则。
5. `design-Q/SKILL.md` 仅 135 行却达 21.4 KB，正文防膨胀须用字节/字符主控，且纯度正则扫描前须剥离围栏代码块防误杀 `long-running` 合法 JSON 示例。
