# L1-contract-cross-host-meta-methodology.md · cross-host-meta-methodology

> **导览**：
> ① **本层位置与职责**：契约层（L1）——定义跨四批次实现保持稳定的模块边界、接口与数据格式契约、全局选型（含被否决项）、部署迁移运维与 ADR 识别。
> ② **覆盖范围**：承接 [L0-vision-cross-host-meta-methodology.md](L0-vision-cross-host-meta-methodology.md) 全部 11 条硬验收与 7 条不做红线，覆盖 7 大模块（M1–M7）与 12 项契约细节。
> ③ **上下游依赖**：上游受 [L0-vision-cross-host-meta-methodology.md](L0-vision-cross-host-meta-methodology.md) 与 [ADR-0033](../../adr/0033-cross-host-meta-methodology-architecture.md) 约束；下游约束两份构建层文档（`L2-build-batch1-2` 与待实测解锁的 `L2-build-batch3-4`）。
> ④ **契约项声明**：本层 §二 全部 12 项标 🔒 的接口契约、§三 7 组全局选型与 §四 部署迁移红线为下层硬约束，L2 与实现期不得偏离；确需修改上层契约须按 ADR-0021 治理性偏差先改本层再动工。
>
> **问卷留痕**：[L1-W00](../../questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L1-contract-w00.md)（不预勾对照轮：主清单 12/12 + 批量区 7/7 + 尾部增量改采影子 9/9 + 源码盲点 5/5 全部显式勾选，无留空无 W01） / [L1-W00-shadow](../../questionnaires/archive/cross-host-meta-methodology/feature-cross-host-meta-methodology-L1-contract-w00-shadow.md)（2026-12-08 L1 层闸门无补充定稿，3 条单向门最终措辞已复核确认）；2026-12-08 经 [grill-W01](../../questionnaires/archive/cross-host-meta-methodology/grill-cross-host-meta-methodology-w01.md) 压测回灌 R1–R4、R6–R7。

---

## 一、模块与边界（M1–M7）

严格守住本仓既有三邻职责边界——`host-bootstrap`（对外环境落地与静态宿主适配）、`doctor-harness`（对内布局规则与校验）、`project-state`（统一状态模型与动态实效探测）——并按以下 7 个模块切分本次总改造：

| 模块 | 职责（一句） | 输入 → 输出 | 对应批次 |
|---|---|---|---|
| **M1 宿主适配与入口拓扑** | 扩展静态原语矩阵，按 `realpath` 归组渲染全局 `hb` 围栏，提供 4 组抽象能力短句单源模板 | `HOST-MATRIX.json` + 宿主入口路径 → 升级版矩阵 + `ENTRY-TEMPLATES.md` + 4 宿主全局 `hb` 围栏 | 批次 1 |
| **M2 Skill 本体与预算纯度** | 11 个分发包去单一工具硬编码（含 `long-running` `claude-progress.txt` 提前去前缀并附兼容注记，grill-W01 R2）与断链，按原 skill 名归档 6 个历史文件，建独立预算与纯度脚本，落三档伸缩规则 | 11 个 `SKILL.md`/引擎/模板 → 洁净抽象版 skill + `scripts/skill-budget-check.py` + 三档裁剪表 | 批次 1–2 |
| **M3 跨仓通用脚本与计数回迁** | 3 个通用脚本入 skill 包并彻底去本仓私货，仓根留 `stderr` 薄转发，本仓计数防线回迁 `audit-check.py` | 仓根 `state-db/state-check/harness-check.py` → `skills/*/scripts/` 通用版 + 仓根薄转发 + 激活 `audit-check` 计数 | 批次 1 |
| **M4 双层确定性门禁** | 建跨工具 `git hooks` 底线调度模板与 `.local` 链式共存安装法，补可选原生 Agent Hooks `unverified` 模板 | 脱敏/状态/预算/测试 CLI → `skills/host-bootstrap/hook-templates/` + 无损共存安装指引 | 批次 3 |
| **M5 对象层与实现期客观锚** | 棕地反提并入既有入口并复用既有载体，`long-running-agent` 迁 `./harness/` 联动三脚本并加 `verification` 证据字段，收口触发刷派生视图，完成真实业务仓跨宿主实战 | 老代码仓 / `long-running-agent` / 三脚本 → 棕地现状产物 + `harness/feature_list.json` 契约 + 刷新机制 + OD-2 实战报告 | 批次 4 |
| **M6 影子双入口增量交互** | 在 `design-Q` 与 `retro-Q` 落地尾部增量覆写与盲点勾选格式、3 级解析优先级与晚到抽象确认，同步四方 `FORK-NOTES.md` | 问卷引擎 `FORMAT`/`PROCESSING`/`SKILL` → 零双真相源冲突的影子交互闭环 | 批次 1–2 |
| **M7 本仓自举与在途收口** | 本仓 `docs/CONTEXT.md` 与 `docs/OPEN-DECISIONS.md` 原子迁入 `harness/`、`AGENTS.md`/`CLAUDE.md` 单源合并，并分流收口三个在途小批 | 本仓双入口 + `docs/` 治理件 + `en/` + `state.json` + 在途小批 → 严格档零特判自举本仓 | 批次 1–2 |

---

## 二、接口契约（12 项硬约束 🔒）

### 2.1 本仓 `CONTEXT`/`OD` 迁入 `harness/` 的原子迁移契约 🔒（承 #1 + 盲点 3）

- **正典 48 处链接纯路径机械修复特例（单向门批准）**：将 `docs/CONTEXT.md` 与 `docs/OPEN-DECISIONS.md` 迁至 `harness/CONTEXT.md` 与 `harness/OPEN-DECISIONS.md` 时，对 `docs/methodology/methodology_v5.md`（10 处）、`docs/methodology/philosophy_v7.md`（13 处）及对应 `en/` 镜像（11 + 14 处）**仅执行纯相对路径替换**（如 `../CONTEXT.md` → `../../harness/CONTEXT.md`），**零文字与主张改动、免升版正典**，同步执行 `i18n-check.py --stamp`，并在 `OD-25` 收口段留痕。
- **五面原子联动（不可拆分提交，grill-W01 R4/R6 补全）**：
  1. `scripts/i18n-check.py` 的 `TRANSLATABLE` 白名单由 `docs/CONTEXT.md` / `docs/OPEN-DECISIONS.md` 更新为 `harness/CONTEXT.md` / `harness/OPEN-DECISIONS.md`；
  2. 英文镜像从 `en/docs/{CONTEXT,OPEN-DECISIONS}.md` 迁至 `en/harness/{CONTEXT,OPEN-DECISIONS}.md`，同步更新其 frontmatter `en-source` 字段、重写其自身内部相对路径层级，并同步修正全仓约 19 份 `en/**/*.md` 头部 Translation Notice 中的 `docs/CONTEXT.md` 链接；
  3. **重写被搬文件自身内部相对链接**：用一次性脚本重写 `harness/CONTEXT.md` 与 `harness/OPEN-DECISIONS.md` 自身内部全部相对链接（如 `../harness/adr/` → `adr/`、`methodology/` → `../docs/methodology/`），同步修正 `harness/design/cross-host-meta-methodology/` 内 7 处旧链；
  4. `harness/state/state.json`（及 `state.db`）的实体键同步迁移为新路径，`harness/state/role-rules.json` 的精确匹配规则同步更新；
  5. 全部活文档（`README`、`AGENTS.md`、`TODO.md`、`ADR`、`skills/`、脚本）相对链接同步更新，P2 DoD 跑全仓活 Markdown 相对断链检查 0 命中。
- **单向门断链接受边界（grill-W01 R6）**：`harness/questionnaires/archive/` 历史归档问卷保持只读不改（断链检查显式豁免）；对已公开外部 URL 变更，在 `OD-25` 收口段、根 `CHANGELOG.md` 迁移说明与 `README.md` 显式公告「2026-12 起路径由 `docs/` 迁至 `harness/`」。

### 2.2 本仓 `CLAUDE.md` 与 `AGENTS.md` 双入口单源合并契约 🔒（承 #3）

- 项目根 **`AGENTS.md`** 升格为唯一实体单源主锚，完整承载仓库定位、规范优先级、关键文档导航、双 License、skill 家族协作图、落盘速查、决策点协议、编辑铁律、仓库状态 `<!-- psm:begin/end -->` 围栏与 `<!-- hb:begin/end -->` 围栏。
- 项目根 **`CLAUDE.md`** 保留为 **3–5 行跨平台极薄指针文件**（首行 `@AGENTS.md` 供 Claude Code 自动导入 + **一句显式降级指令「若当前工具未自动展开 `@` 引用，请立即读取同目录 `AGENTS.md`」** + 人类可读链接，grill-W01 R7），不含任何规则正文、不含 `psm:` 或 `hb` 围栏，彻底消除双写漂移（否决 git symlink，确保 Windows clone 无损）。

### 2.3 三宿主全局入口 `realpath` 归组自适应 `hb` 围栏契约 🔒（承影子 #2）

- `host-bootstrap` 写全局入口文档前，必先对目标宿主的 `entry_doc.global_path` 解析 `realpath`，按真实物理文件归组：
  - **单宿主独立物理文件**（例如 `~/.codex/AGENTS.md`）：`<!-- hb:begin/end -->` 内写入 **3–5 行该宿主专属原语速查**。
  - **多宿主软链共用的物理文件**（例如 `~/.zcode/AGENTS.md`、`~/.gemini/GEMINI.md` 均软链指向 `~/.claude/CLAUDE.md`）：**绝不拆软链**，围栏自声明行显式列出共链宿主列表（如 `共链宿主: claude-code / zcode / antigravity`），正文改写为 **4–6 行「多宿主紧凑原语对照表」**，各 AI 工具会话按自身运行宿主名对号入座。
- 写围栏前继续严守 `host-bootstrap` 铁律：confirm 确认 + diff 预览 + 围栏外一字不碰。

### 2.4 `HOST-MATRIX.json` 静态原语 schema 与抽象意图单源契约 🔒（承影子 #4 + 盲点 2）

- **动静二分边界（局部修订 ADR-0030）**：`HOST-MATRIX.json` 仅存工具固有的**静态路径与原语名称**；依赖本机版本实测的动态实效（如 `hooks runner` 是否真生效）仍归 `project-state` 的 `state.json` `host` 档案。
- **新 schema 结构**（每条宿主对象）：
  ```json
  {
    "host": "antigravity",
    "entry_doc": {
      "global_path": "~/.gemini/GEMINI.md",
      "project_name": "AGENTS.md",
      "level": "layered"
    },
    "skills_paths": {
      "user": "~/.agents/skills/",
      "project": ".agents/skills/"
    },
    "primitives": {
      "ask_user": "ask_question",
      "subagent": "invoke_subagent",
      "agent_messaging": "send_message",
      "context_compact": "/compact",
      "hooks_config_dir": null
    },
    "status": "verified",
    "evidence": "实测或官方文档出处",
    "last_probed": "YYYY-MM-DD"
  }
  ```
  - `entry_doc` 拆分为 `global_path`（全局入口文件路径）与 `project_name`（项目根默认入口文件名），彻底消灭 `"GEMINI.md / AGENTS.md"` 不可解析拼接串。
  - `primitives` 固定 5 键，均取 `string | null`（`null` = 该宿主无此原生能力，自动走降级路径）。
- **抽象能力意图 4 组标准短句**（单源落 `skills/host-bootstrap/ENTRY-TEMPLATES.md`，11 个分发版 `SKILL.md` 及引擎/模板引用同口径，零单一工具专有名词）：
  1. 结构化提问 →「调用宿主结构化提问能力；无则用编号纯文本列出选项并附逃生舱，停顿等待用户回复」；
  2. 子代理并行 →「派发独立只读子代理执行；无原生子代理则由主会话隔离上下文串行完成」；
  3. 多线程通信 →「使用宿主代理间通信原语协调多 worktree；无则由人开独立会话通过落盘文件接力」；
  4. 上下文压缩 →「执行宿主上下文压缩机制，或新开会话直接从落盘文件重建上下文」。

### 2.5 三个通用脚本自包含入包、统一 CLI 与计数回迁契约 🔒（承 #5 + 盲点 1）

- **自包含入包落位**：
  - `skills/project-state/scripts/state-db.py`
  - `skills/project-state/scripts/state-check.py`
  - `skills/doctor-harness/scripts/harness-check.py`
- **统一项目根参数与探测序（三脚本一致）**：
  - 三脚本统一支持显式 `--repo-root <path>` 参数（同时保留原有位置参数向后兼容）。
  - 省略时默认项目根探测序：**显式参数 > `git rev-parse --show-toplevel` > 从 `cwd` 向上查找 `harness/` > `cwd`**，**严禁再按脚本自身 `__file__` 推导仓库根**。
- **跨 4 宿主脚本调用双保险约定（grill-W01 R3）**：因 4 宿主 `SKILL.md` 须逐字节一致且各自全局 skills 目录不同，`project-state` / `doctor-harness` 等含脚本的 `SKILL.md` 正文统一写 `python3 <当前 skill 所在目录>/scripts/<脚本>.py`（AI 加载 `SKILL.md` 时天然知晓该文件所在绝对路径），并以各宿主全局 `hb` 围栏已写明的 `本机已落装 skills → <user-skills-dir>` 作第二锚点，零硬编码适配全宿主。
- **彻底剥离本仓私货**：
  - `state-db.py`：SQLite DDL 放宽 `role` 列为 `TEXT NOT NULL CHECK (length(trim(role)) > 0)`（保留 `lifecycle` / `type` / `status` 三通用枚举 CHECK 不动），**同步升 `DB_VERSION = 2` 并新增安全 `init --rebuild` 子选项**（先校验旧库与 `state.json` 语义一致、无未导出事务才备份并重建，分叉则拒绝升人，P1-1 当场完成本仓 v1→v2 迁移，grill-W01 R1）；写入口（`register` / `update` / `batch-scan`）动态读取目标项目 `harness/state/role-rules.json` 中定义的全部合法 role 集合强校验，兼顾抗幻觉与下游项目自定义角色。
  - `state-db.py` & `state-check.py`：`psm:` 投影载体不再写死 `CLAUDE.md`，改为动态扫描项目根 `TODO.md` 及现存入口文档（`AGENTS.md` / `CLAUDE.md` / `GEMINI.md`）中含 `<!-- psm:begin -->` 围栏的文件并按 `realpath` 去重（若无现存入口围栏且新初始化，优先落项目根 `AGENTS.md` 或既有入口文档）。
  - `state-check.py`：剥离本仓 7 文件家族计数检查（原断言 ②），保留通用断言（① 派生区一致、③ 改动登记率、④ `feature_list` ↔ 树映射、⑤ `db` ↔ `state.json` 一致、⑥ 退役实体 ↔ `waste.log` 一致）。
- **`harness-check.py` 门禁退出码契约（承盲点 1）**：
  - 新增 `--strict` 参数：存在任何布局违规时返回 `exit 1`（供 `git hooks` 与门禁调用）；无 `--strict` 时保持原行为（打印报告并返回 `exit 0`，仅目录缺失返回 `exit 1`）兼容人工巡检。
- **仓根过渡薄转发与计数防线回迁**：
  - 本仓 `scripts/{state-db,state-check,harness-check}.py` 保留极薄转发层：直接调用对应 `skills/*/scripts/*.py` 并原样透传参数、`stdout` 与退出码；弃用迁移提示**一律仅输出到 `stderr`**（绝不污染 `--json` 等 `stdout` 管道）；退役窗 = 批次 4 验收通过且全仓活引用清零后，经人确认按 `waste/` 流程退役。
  - 本仓 7 文件家族计数检查回迁并重新激活于仓根专有脚本 `scripts/audit-check.py` 既有的 `check_counts()`（同步更新 `COUNT_FILES` 中的 `AGENTS.md` 与 `harness/CONTEXT.md` 路径），数据源优先读本仓 `state.json` 统计、缺省回退 `skills/` 实数，保证 OD-30 防线不断档。

### 2.6 六个历史文件归档与四宿主洁净清理契约 🔒（承影子 #6 + B3）

- **项目侧保史迁移（`git mv`，严守 ADR-0031 绝不进 `waste/`）**：
  - `skills/grill-questionnaire/docs/questionnaires/archive/grill-own-design-w01.md` → `harness/questionnaires/archive/grill-questionnaire/grill-own-design-w01.md`
  - `skills/retro-questionnaire/docs/questionnaires/archive/{vision-w01,vision-w02,hld-w01}.md` → `harness/questionnaires/archive/retro-questionnaire/`
  - `skills/retro-questionnaire/docs/{VISION.md,design/hld_v1.md}` → `harness/design/retro-questionnaire/`（标历史只读）
  - 同步登记 `harness/questionnaires/archive/README.md` 并更新 `state.json` 实体。
- **全局四宿主清理安全序**：① 先在本仓完成 `git mv` 并提交保史 → ② 逐实体锚点（`~/.claude/skills`、`~/.codex/skills`）做 `diff` 确认与迁移源逐字节全等（有异先抢救）→ ③ 按 `realpath` 去重删除 4 宿主全局副本（软链宿主自动跟随）→ ④ 复跑 `skills-sync-check.py` 与 `harness-check.py --strict` 验 0 违规。
- **`skills-sync-check.py` 缓存过滤（承 B3）**：双侧（含双向扫描）的 `collect_files()` 统一过滤 `__pycache__`、`.pytest_cache`、`*.pyc`、`*.pyo`、`.DS_Store`、`*.swp`。

### 2.7 机械预算与纯度门禁契约 🔒（承影子 #7 + 盲点 5；grill-W01 R2/R7 对齐）

- **独立静态脚本**：新建 `scripts/skill-budget-check.py`（不并入强依赖本机全局目录的 `skills-sync-check.py`，可在纯仓与 `git hooks` 无依赖单跑），仅校验中文源 `skills/<name>/**/*.md` 分发文件（**排除 `CHANGELOG.md`、`DESIGN.md`、`scripts/*.py` 及非 `.md` 数据文件**；**免卡 `en/` 英文译文字符上限**）。
- **四项硬规则（exit 0 全过 / exit 1 仅警戒 / exit 2 有阻断）**：
  1. `description` 字数预算：按中文源字符数 `len()` 计量，**单条 ≤250 字（阻断）**、**11 条合计 ≤2,500 字（阻断）**，且 `description` 禁含 `ADR-\d+` 编号或 markdown 相对链接。
  2. 正文防膨胀主控（按二进制 `KiB` 计，去 frontmatter 后 UTF-8 字节）：单份 `SKILL.md` 正文 **>10 KiB（10,240 B）警戒提醒（拆入同目录参考文件）**、**>15 KiB（15,360 B）阻断**（根治 `design-Q/SKILL.md` 135 行却 20.5 KiB 的行数漏检盲区）。**主文件必留红线（grill-W01 R7）**：外拆参考文件时，主 `SKILL.md` 必须完整保留铁律节、主流程骨架、全部硬停点/单向门条款与明确的参考件加载条件，仅示例、长附表、罕见异常与多 worktree 剧本允许外拆。
  3. 正文纯度扫描（**扫描前只剥离围栏代码块 ```` ```...``` ```` / `~~~...~~~`，严禁剥离行内反引号 `` `...` ``**）：分发 `.md` 文件禁止出现历史日期（`202\d-\d{2}-\d{2}`）、feature 编号（`\bF\d{3,4}\b`）、仓外父路径链接（`\.\./\.\./`）与单一工具硬编码（`AskUserQuestion`、`SendMessage`、`/compact`、非兼容语境的 `CLAUDE.md`/`claude-progress`）。
  4. 显式豁免白名单：顶部集中声明豁免——Markdown 安全兼容注记行（`<!-- compat: ... -->`），豁免项必须在脚本顶部显式声明出处。

### 2.8 项目级三档治理声明与裁剪矩阵契约 🔒（承影子 #8）

- **声明语法**：项目级 `hb` 围栏（`ENTRY-TEMPLATES.md` 模板二）新增固定一行：`- 治理档位: 轻量 | 标准 | 严格`。`host-bootstrap` 升级更新围栏时**必须保留用户既有档位值，绝不覆盖重置**。
- **未声明时的存在性确定性推演（只降不升，AI 严禁静默升档）**：
  - 存在 `harness/state/state.json` 或项目根 `delegation.md` → 推演为 **严格**；
  - 否则，若存在 `harness/design/` 或 `harness/feature_list.json`（或 `.claude/feature_list.json`）→ 推演为 **标准**；
  - 两者皆无 → 推演为 **轻量**。
- **三档自动裁剪矩阵**：

| 治理构件 / 机制 | 轻量档 | 标准档 | 严格档（本仓默认） |
|---|---|---|---|
| 设计层数 | 按需单层 L0 或 `action-Q` | LN 按需分层（L0/L1/L2） | LN 完整分层 + 压测闭环 |
| `long-running-agent` | 可选；若用则**跳过** `STATUS-LOG`、`skill CHANGELOG` 与状态机同步 | 启用 `feature_list`/`progress`；**跳过** `STATUS-LOG` 与强制状态机 | 全量启用收口固定项 |
| `project-state` 状态机 | 跳过 | 可选 | 强制启用 + 断言检查 |
| 问卷影子评审 | **默认关闭**（用户显式要求才开，降小仓 token 税） | 默认开启 | 默认开启 |
| `PROJECT-OVERVIEW.md` | 跳过 | 按需手动生成 | 合并收口强制提醒刷新 |
| `git hooks` 底线门禁 | 可选（仅脱敏/基础测试） | 推荐开启 | 强制开启全量门禁 |

### 2.9 双层确定性门禁与 `.local` 链式钩子共存契约 🔒（承影子 #9）

- **底线层（全工具必选，核心逻辑全归独立 CLI、`git hooks` 只做薄调度）**：
  - 模板落位：`skills/host-bootstrap/hook-templates/git/{pre-commit,pre-push}` 与配套安装说明。
  - `pre-commit`：跑秒级快检——脱敏脚本（若项目存在）、预算/布局 `--strict` 快检（按项目档位裁剪）；明文注释声明「仅机械底线，**绝不替代 OD-1 人工语义复审与脱敏报告**」。
  - `pre-push`：跑全量校验门（含项目既有测试命令，如 `pytest` / `npm test` / 本仓同步与 `i18n-check`）并打印人工语义复审提醒。
- **既有钩子无损共存硬契约（单向门防线）**：
  1. 安装前先检查 `git config core.hooksPath`：**若已配置，严禁修改或覆写**，改为经人确认后在用户指定目录按 `# >>> hb-hook:begin/end` 片段接入或仅输出接入命令。
  2. 未配置 `core.hooksPath` 时，**绝不触碰未涉及的钩子**（如本仓现有的 `.git/hooks/commit-msg` 保持原样零改动）。
  3. 若目标钩子（如 `.git/hooks/pre-commit`）已存在且非本模板生成，经人 confirm 后将其重命名为 `<hook>.local`，新包装器**先执行 `<hook>.local` 并透传其退出码（非零即阻断），通过后再执行 `hb` 校验段**——彻底规避原钩子提前 `exit 0` 导致尾部追加永不执行的陷阱，且支持一键恢复卸载。
- **可选增强层（原生 Agent Hooks）**：
  - 模板落位：`skills/host-bootstrap/hook-templates/agents/<host>/`（覆盖拦 `--no-verify`、禁区写入与 Stop 收口提醒）。
  - 每份模板头部强制标注 `status: verified | unverified`（未在本机实测的宿主一律标 `unverified`），核心闭环对其零依赖。

### 2.10 `long-running-agent` 迁 `./harness/`、三脚本联动与 `verification` 契约 🔒（承影子 #10 + B4）

- **新路径与规则权威同步**：新项目默认落盘 `harness/feature_list.json` 与 `harness/progress.txt`（去 `claude-` 前缀），同步补登 `skills/doctor-harness/HARNESS-RULES.md` 第六节（并同期修订第三节放行可选 `-shadow` 后缀）。
- **三脚本双路径探测与冲突阻断**：`state-db.py`、`state-check.py`、`audit-check.py` 统一采用同一辅助探测逻辑：
  - 仅存在 `harness/feature_list.json` → 读新路径；
  - 仅存在 `.claude/feature_list.json` → 兼容回退读旧路径；
  - **两处同时存在 → 直接报阻断级冲突（exit 2 / 非零）**，拒绝静默选边，提示人合并后清理旧路径。
- **最小客观验证字段 schema（向后兼容旧条目）**：`feature_list.json` 每条 feature 新增可选 `verification` 对象：
  ```json
  "verification": {
    "command": "pytest -q",
    "exit_code": 0,
    "verified_at": "2026-12-08T14:00:00+08:00",
    "evidence": "42 passed in 1.8s"
  }
  ```
  - 规则约束：对新创建或新标 `passes: true` 的功能项，在具备构建/测试命令的代码项目中必须填写非空真实 `command` 且 `exit_code == 0`；**严禁删除、跳过或弱化既有测试断言来凑通过**。
  > **ADR-0021 局部演进对准（2026-12-18 · L2-build-batch3-4 W00 人审确认）**：① 将必填触发点严谨锚定为**「把 `passes` 置为 `true` 时」**（规划段刚创建 `passes: false` 时允许不填或 `null`，消除无码先验矛盾）；② 免填界定改为**「不存在可执行验证命令（构建/测试/门禁）」**而非笼统按「代码仓 vs 文档仓」豁免；③ 并显式防堵模板钩子 `HB_SKIP_TESTS=1` 旁路。

### 2.11 影子机制双入口增量交互与 3 级解析优先级契约 🔒（承影子 #11）

- **适用范围**：同步落地于已接入影子的 `design-questionnaire` 与 `retro-questionnaire`；仅更新实际存在的 **3 家**问卷 skill 的 `FORK-NOTES.md`（`retro-Q`、`grill-Q`、`action-Q`）声明适用边界，**不给 canonical `design-questionnaire` 硬建 `FORK-NOTES.md`**（按规则「无此文件 = 无规则本体级分叉」，grill-W01 R2）。
- **问卷内交互结构（全部默认 `[ ]` 不预勾）**：
  - 尾部「影子分歧」表下方附「增量采纳区」：每条分歧仅列 `[ ] 改采影子 #<N>`（或 `[ ] 转下波 #<N>`），留空 = 维持主区答案，零重复操作。
  - 「整体遗漏盲点」每条带独立 `[ ] 盲点 <N> 纳入处理` 勾选框，勾即吸收进本层或下波，不勾留待下层。
- **3 级解析优先级（消除主区与尾部冲突）**：
  1. `补充声明` / `✍️ 自定义` 文字优先级最高；
  2. **主区保持原默认（含预勾 `[x]` 未动或不预勾轮同勾主区与尾部增量）+ 尾部勾 `改采影子`/`转下波` → 判定为无冲突，直接按尾部表态覆写生效**；
  3. 主区有用户显式反选或自定义、且与尾部勾选实质矛盾 → 记入冲突项，在落盘前确认点问人拍板；**凡涉及单向门 🔴 条目，即便勾了 `改采影子`，落盘前仍必高亮复核一次**。
- **晚到兜底协议**：若影子评审晚于用户作答到达，AI 先拿影子立场与「用户实际作答」做 diff，仅将真正存在分歧或新增盲点的条目汇总，通过**宿主抽象结构化提问能力（无则编号纯文本列表）**在落盘前合并确认一次，绝不写死单一弹窗工具名。

### 2.12 棕地源码反提与派生视图刷新、弱模型红线与实战选靶契约 🔒（承影子 #12 + B5）

- **棕地源码反提（复用既有载体，不建 `current/`）**：
  - 入口：并入 `design-questionnaire`（存量代码仓 `feature` 模式第 1 步前置检查），由 `host-bootstrap` 棕地指引联动推荐。
  - 最小产出：标准/严格档直接生成初版 `PROJECT-OVERVIEW.md`（目录模块架构 + 实测可运行的构建/测试命令 + 代码提交惯例）与 `CONTEXT.md` 最小术语草稿；轻量档降级为入口文档或 `L0-vision` 现状小节；经人确认后进入设计。
  > **ADR-0021 局部演进对准（2026-12-18 · L2-build-batch3-4 W00 人审确认）**：承接 `ADR-0037` 总览分家决议与 `audit-check.py` 五项指纹防漏规则——轻量档零新建文件（仅对话校准 + 入口/`L0-vision` 现状基线）；标准/严格档按需落盘 `CONTEXT.md` 最小词表与 `AGENTS.md`，若启用总览则须**委托 `proj-overview` 成对更新 `PROJECT-OVERVIEW.md`（保持快速入门定位，不塞长清单）与 `PROJECT-OVERVIEW.html` + 五项指纹**。
- **feature 合并刷新派生视图**：主挂 `long-running-agent` 阶段收口固定项（严格档必检、标准档提醒、轻量档跳过），辅以 `project-state merge` 输出提醒与 `retro-Q` 体检巡检；批次 4 同步刷新本仓滞后的 `PROJECT-OVERVIEW.md`。
- **弱模型降级红线（承 B5）**：
  - **合法降级**：仅限交互/并行载体降格（结构化提问→编号纯文本选项 + 逃生舱 + 停顿等人；subagent→单线程/独立会话；`/compact`→新会话从落盘文件重建）。
  - **流程违规（不可接受）**：跳过提问自作主张、跳过单向门确认、未测标 `passes: true`、篡改断言凑通过、漏记必写留痕。
- **批次 4 实战选靶硬门槛（承 B5 + OD-36）**：含真实构建与测试命令的多模块存量业务仓 + ≥2 宿主（至少含 1 个非 Claude-Code 协议/独立入口异构宿主如 Codex 或 Antigravity）+ 故意注入 1 次违规实测 `git hooks` 拦截成功 + 实战报告显式声明 OD-36 N=1 证据边界（证可执行，不宣称普遍生产率因果）。

---

## 三、全局选型 + 被否决项（7 组契约级权衡）

| 选型议题 | 选定方案 | 被否决方案及否决理由 |
|---|---|---|
| ① 三宿主全局入口共链拓扑 | **按 `realpath` 归组自适应渲染**（独立文件写单宿主表，共链文件不拆软链写多宿主紧凑对照表） | 强拆软链抽离共享规则（破坏围栏外个人规则共享，且各宿主对 `@import` 支持未实证）；一刀切全写多宿主表（独立文件冗余） |
| ② 本仓双入口合并形态 | **`AGENTS.md` 唯一实体主锚 + `CLAUDE.md` 3–5 行 `@AGENTS.md` 极薄指针** | 删除 `CLAUDE.md`（破坏 Claude Code 自动加载）；git 软链（Windows 默认 clone 退化为纯文本指针）；以 `CLAUDE.md` 为主锚（违背跨工具元方法定位） |
| ③ 本仓搬迁时正典 48 处链接 | **单向门特批纯路径机械替换（零语义改动、免升版）+ 原子四件套联动** | `docs/` 留跳转桩文件（保留双源尾巴、破坏锚点跳转与 `i18n-check` 单源映射）；软链（跨平台脆弱） |
| ④ SQLite 通用化 `role` 约束 | **DDL 放宽为非空 + 写入口按项目 `role-rules.json` 动态强校验** | 写死本仓 10 枚举 CHECK（下游自定义业务角色直接崩库）；完全取消 `role` 校验（丧失 ADR-0029 写入口抗幻觉屏障） |
| ⑤ 预算与纯度门禁载体 | **独立静态脚本 `scripts/skill-budget-check.py` + 字节主控 + 先剥代码块** | 并入 `skills-sync-check.py`（后者强依赖本机全局宿主目录，无法在纯仓或无宿主环境单跑）；仅控行数（实测漏检 135 行 21.4 KB 的 `design-Q/SKILL.md`） |
| ⑥ `git hooks` 既有钩子共存 | **不篡改 `core.hooksPath` + 既有目标钩子重命名 `<hook>.local` 链式包装器** | 原钩子尾部追加代码块（实测本仓 `commit-msg` L34 提前 `exit 0`，尾部代码永不执行）；强制接管 `core.hooksPath`（静默屏蔽所有 `.git/hooks/` 既有钩子） |
| ⑦ 影子交互与棕地载体 | **尾部增量覆写（3 级优先级）+ 棕地复用 `PROJECT-OVERVIEW`/`CONTEXT` 既有载体** | 尾部全量三态重勾（与主区制造双真相源并增加重复操作）；新建 `current/` 或临时现状卡文件（制造新一层文档漂移债） |

---

## 四、部署、迁移与同步运维契约

1. **同步与回译双轨纪律（承 L0 Q5-D）**：
   - `skills-sync-check.py`（4 宿主同步）：每次修改 `skills/` 分发文件后必即时同步全部实体锚点（`~/.claude/skills`、`~/.codex/skills`，软链锚点自动跟随）并跑通 0 违规，**零滞后**。
   - `i18n-check.py`（`en/` 英文镜像）：批次 1–2 在独立功能分支连续翻修全部 11 个 `SKILL.md` 期间，允许显式登记为对 ADR-0025 逐批提交门的一次性限定偏离，合并至批次 2 定型时一次性完整回译并 `--stamp`；**任何合并入 `main` 或对外 `push` 前必须 `i18n-check.py` 0 违规**（若在 `main` 上逐批提交，则每批收口即回译）。
2. **历史文档不可篡改指针规范（承 B3）**：
   - `harness/adr/0030-host-bootstrap-skill-family-eleventh.md` 与 `harness/design/host-bootstrap/L1-contract-host-bootstrap.md` 不修改原历史正文，仅在头部/关联节增补指向 `ADR-0033` 与本 L1 文档的「局部演进指针」。
3. **在途小批落位与顺序（承 B7 + 盲点 4）**：
   - `global-agents-language`：在批次 1 写全局 `hb` 围栏之前或同期独立写入围栏外区域，**同时核对并覆盖独立物理文件 `~/.codex/AGENTS.md`**（不只改共享软链文件）。
   - `delegate` 文卷索引：并入批次 1–2 翻修 `skills/delegate/SKILL.md` 时一次性落为顶部 5 行速查索引节（同受 10 KB/15 KB 正文预算约束）。
   - `questionnaire-readability`：先逐条核对仓内与 4 宿主实态，确认全部落盘后勾销 `TODO.md` 滞后项（若发现漏项并入批次 1 顺修）。

---

## 五、ADR 识别（三条件核对）

对照 ADR 三条件（难逆转 + 缺上下文会困惑 + 经过真实权衡）：
- 本改造的九项顶层跨工具架构权衡已完整沉淀在 [ADR-0033](../../adr/0033-cross-host-meta-methodology-architecture.md)（`accepted`）。
- 本层新增的本仓标准化（`docs/` → `harness/` + `AGENTS.md`/`CLAUDE.md` 单源合并）属于对既有 [OD-25](../../OPEN-DECISIONS.md) 与 TODO 挂账 c 的正式收口，与 [ADR-0011](../../adr/0011-abandon-plan-r-hardcode-harness.md)（硬编码 `harness/`）方向一致；正典 48 处机械路径修复特例在 ADR-0018/ADR-0033 关联注记与 OD-25 收口段留痕即可。
- **结论**：本层**不新立重复 ADR**，避免 ADR 编号稀释（承 B6 裁决）。

---

## 六、L1 自检（六必含与 L0 验收追溯核对）

- **六必含核对**：① 模块与边界 ✅（§一 M1–M7） / ② 接口契约含 🔒 硬约束 ✅（§二 2.1–2.12） / ③ 全局选型 + 被否决项 ✅（§三 7 组） / ④ 部署运维 ✅（§四） / ⑤ ADR 识别 ✅（§五） / ⑥ 导览块契约项声明 ✅（文档头部）。
- **L0 11 条硬验收追溯**：验收 1→§2.4 / 验收 2→§2.3–2.4 / 验收 3→§2.1–2.2,§2.5 / 验收 4→§2.6 / 验收 5→§2.7 / 验收 6→§2.8 / 验收 7→§2.9 / 验收 8→§2.12 / 验收 9→§2.10 / 验收 10→§2.12 / 验收 11→§2.11 —— **11/11 全覆盖无遗漏**。
