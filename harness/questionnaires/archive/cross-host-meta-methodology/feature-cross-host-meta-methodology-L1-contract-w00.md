---
mode: feature
wave: 0
stage: L1-contract
created: 2026-12-08
status: archived
---

> **归档摘要（2026-12-08）**：本卷为 L1 契约层不预勾对照轮，主清单 12/12 + 批量区 7/7 + 尾部增量改采影子 9/9 + 源码实测盲点 5/5 全部显式勾选（0 留空、0 异常、0 逃生舱；影子一致率 10/19 ≈ 53%，新影子增量交互 dogfood 一次成功）。2026-12-08 L1 层闸门无补充定稿，3 条单向门最终措辞已确认。落盘去向：[L1-contract-cross-host-meta-methodology.md](../../../design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) · [TODO.md](../../../../TODO.md)。

# 问卷 L1-contract W00 · Preview（跨工具元方法 · 7 大契约域默认值确认）

> **本波定位**：`cross-host-meta-methodology` 的 **L1 契约层预答卷**（独立 wave 0），覆盖模块边界、接口与数据格式硬约束、全局选型（含被否决项）、部署迁移运维与 ADR 识别。
>
> **状态提示**：后台影子独立评审已送达，分歧表、增量采纳区与 5 条实测盲点已附在本卷最下方，强烈建议作答前先扫一眼。
>
> **作答规则（本波关闭预勾 · 全部 `[ ]`）**：
>
> - **本波不预勾**：主清单全部 12 条与批量区总确认框均留空 `[ ]`，请逐条亲手审阅后勾选 `[x]`。
> - **勾 `[x]`**：同意按该默认契约落盘进 L1 文档。
> - **留空 `[ ]`**：不同意、想换方案或想微调 → 自动转入 L1-W01 出多选项细谈（本波不用 🤔 逃生舱）。
> - **批量区**：整节只勾底部一个总确认框；个别有异议，在「挑出:」下写编号和一句理由即可。

---

## 术语速查（一次只读本文件即可作答）

- **ADR-0033 / ADR-0030 / ADR-0031**：分别为跨工具元方法九原则决议、`host-bootstrap` 入库决议、不可破坏历史保史决议（问卷原文永不销毁）。
- **OD-25 / OD-30 / OD-36**：分别为本仓 `CONTEXT`/`OD` 留在 `docs/` 的历史豁免、全仓 skill 计数单源检查、N=1 实战证据边界。
- **`hb` 围栏 / `psm:` 围栏**：前者是 `host-bootstrap` 写入入口文档的落装路由区，后者是 `project-state` 写入的状态投影区，互不混用。
- **`@AGENTS.md` 指针**：Claude Code 支持在 `CLAUDE.md` 中写 `@AGENTS.md` 自动引入同目录文件内容，可实现双文件名共用一份实体正文。
- **`core.hooksPath`**：Git 配置项，启用后会跳过 `.git/hooks/` 下全部既有钩子（会静默屏蔽本仓已有的 `commit-msg`）。
- **🔒 硬约束**：L1 契约项标记，代表下游 L2 与实现代码必须严格遵守的接口与边界，不得擅改。

---

## 决策默认值清单（高风险·单向门 🔴 + 中风险·广影响 🟡，本波全部 `[ ]` 不预勾）

> 说明：前 3 条直面实测发现的架构硬冲突（正典 48 处链接、三宿主全局入口共链、本仓双入口合并），置顶供你优先拍板；本次继续采用分段短句形态。

- [X] **1 【实测硬冲突 · 单向门】本仓 `CONTEXT`/`OD` 迁入 `harness/` 时的正典 48 处链接解法** · **高风险·单向门** 🔴 `〔置信:高〕` 🔒

  - **实测事实**：`docs/CONTEXT.md` 全仓引用 128 处，`docs/OPEN-DECISIONS.md` 引用 245 处。两份正典内有 **23 处中文 + 25 处英文**相对链接指向它们，搬走文件若不动正典会立即断链且 `i18n-check` 报错。
  - **默认契约**：两份文件本体（含 `en/` 镜像）迁入 `harness/` 与 `en/harness/`；对两份正典及英文镜像仅做**纯路径链接机械修复**（如 `../CONTEXT.md` 改 `../../harness/CONTEXT.md`），零文字与主张改动、免升版正典，并在 `OD-25` 收口段留痕。
  - **推理**：比在 `docs/` 留跳转桩文件更彻底、不留双源尾巴，同时恪守「不改一字正典主张」的 L0 单向门实质。
  - **来源**：H4 源码实测；L0 W01 Q3-A 与 L0 W00 `#5`。
- [X] **2 【实测硬冲突】三宿主全局入口文档共链的 `hb` 围栏拓扑契约** · **中风险·广影响** 🟡 `〔置信:高〕` 🔒

  - **实测事实**：本机 `~/.zcode/AGENTS.md` 与 `~/.gemini/GEMINI.md` 均软链指向 `~/.claude/CLAUDE.md`（仅 `~/.codex/AGENTS.md` 独立）。若写单宿主专属原语速查，写一家就会覆盖另两家。
  - **默认契约**：**保留软链不拆**，避免围栏外个人通用规则分裂成三份副本。将全局 `hb` 围栏升级为「**多宿主精简原语映射表**」（4–6 行，列出本机已验证宿主的提问/子代理/压缩原语，AI 按自身宿主名对号入座）；独立文件（如 Codex）亦可用同源表或单行切片。
  - **推理**：零副本漂移成本，同时守住「一份全局规则管多款工具」的简洁性。
  - **来源**：W01 影子盲点 1 实测证实；ADR-0033 决策 2。
- [X] **3 【本仓标准化】本仓 `CLAUDE.md` 与 `AGENTS.md` 双入口合并形态** · **中风险·广影响** 🟡 `〔置信:高〕` 🔒

  - **实测事实**：Claude Code 默认读项目根 `CLAUDE.md`，ZCode / Codex / Antigravity 默认读 `AGENTS.md`；本仓当前两份文件各写一部分，容易漂移。
  - **默认契约**：项目根 **`AGENTS.md` 升格为唯一实体单源主锚**（承接仓库定位、规范优先级、导航、铁律与 `psm:` 状态围栏）；`CLAUDE.md` 缩减为 **3 行极薄 `@AGENTS.md` 指针文件**（保留文件名供 Claude Code 自动加载，正文零重复）。
  - **推理**：比删 `CLAUDE.md` 更兼容 Claude Code，比软链更兼容 Windows/Git 跨平台，同时对齐跨工具 `AGENTS.md` 开放惯例。
  - **来源**：L0 W01 Q3-A；TODO 挂账 c；`HOST-MATRIX.json`。
- [X] **4 【批次 1 · 静态原语】`HOST-MATRIX.json` 静态原语 schema 与 11 个 skill 抽象意图措辞** · **中风险·广影响** 🟡 `〔置信:高〕` 🔒

  - **默认契约**：`HOST-MATRIX.json` 每条宿主记录新增 `primitives` 对象，固定 4 键：`ask_user`（结构化提问工具名或 `null`）、`subagent`（子代理工具名或 `null`）、`parallel_comm`（代理间通信工具名或 `null`）、`compact_cmd`（上下文压缩指令或 `null`）。11 个分发版 `SKILL.md` 与引擎/模板统一改写为抽象能力意图，并附统一纯文本降级句（如「调用宿主结构化提问能力；无则用编号纯文本列出选项并附逃生舱」）。
  - **来源**：ADR-0033 决策 2–3；源码实测 31 处 `AskUserQuestion` 与 25 处 `CLAUDE.md`。
- [X] **5 【批次 1 · 自包含脚本】3 个通用脚本入包路径、去本仓化与仓根过渡契约** · **中风险·广影响** 🟡 `〔置信:高〕` 🔒

  - **默认契约**：
    - 入包落位：`skills/project-state/scripts/{state-db.py,state-check.py}`、`skills/doctor-harness/scripts/harness-check.py`。
    - 去本仓化：默认 `--repo-root` 改为从当前工作目录 `cwd` 向上查找 `.git` 或 `harness/`；SQLite 去掉写死的 `role CHECK`，改为运行时从项目 `harness/state/role-rules.json` 动态校验（允许下游自定义角色）；`psm:` 投影载体改为按项目配置或自动扫描项目根含 `<!-- psm:begin -->` 的文件（`TODO.md` + 入口文档），不再写死 `CLAUDE.md`。
    - 仓根过渡与防线：本仓 `scripts/` 下 3 个旧脚本保留极薄转发层（透传参数与退出码，过期提示**仅输出到 `stderr`** 绝不污染 `--json` 等 `stdout`，退役窗 = 批次 4 验收且活引用清零后归 `waste/`）；本仓 7 文件家族计数检查回迁并重新激活 `scripts/audit-check.py` 既有的 `check_counts()`。
  - **来源**：ADR-0033 决策 4；L0 验收 3 & 约束 1–2；`state-db.py` 与 `audit-check.py` 实测。
- [X] **6 【批次 1 · 单向门保史】`skills/` 下 6 个残留 `docs/` 文件精确归档与 4 宿主清理契约** · **高风险·单向门** 🔴 `〔置信:高〕` 🔒

  - **实测事实**：H3 已核实 6 个文件（4 份历史问卷原文 + 2 份 `retro-Q` 设计史料 `VISION.md`/`hld_v1.md`）在 4 个全局宿主中与项目侧逐字节一致，且 `harness/questionnaires/archive/` 中无同名副本。
  - **默认契约**：4 份归档问卷原文迁入本仓 `harness/questionnaires/archive/skill-self-history/`（同步入 `archive/README.md` 索引）；2 份 `retro-Q` 设计史料迁入 `harness/design/retro-questionnaire-legacy/` 并标历史只读；**绝不删、绝不进 `waste/`**；随后清理 `skills/*/docs/` 及 4 个全局宿主目录中的对应副本（实操先处理实体目录 `~/.claude/skills` 与 `~/.codex/skills`，软链宿主自动同步）。
  - **推理**：完整守住 ADR-0031 不可破坏清单，且彻底洁净全部分发包。
  - **来源**：L0 W01 Q4-A ① + 盲点 3；H3 实测结果。
- [X] **7 【批次 2 · 预算门禁】独立预算校验脚本 `scripts/skill-budget-check.py` 与阈值契约** · **中风险·广影响** 🟡 `〔置信:中〕` 🔒

  - **默认契约**：新增独立脚本 `scripts/skill-budget-check.py`（不塞进 `skills-sync-check.py`，守单一职责），仅扫描中文源 `skills/*/SKILL.md` 及分发文件（免卡 `en/` 译文上限）：
    - `description`：按中文字符 `len()` 计，单条 ≤250 字（阻断）、11 条合计 ≤2,500 字（阻断），禁含 ADR 编号或相对链接。
    - 正文防膨胀：单份 `SKILL.md` 正文（去 frontmatter）软警戒 200 行（提醒拆入同目录参考文件）、硬上限 320 行（阻断，防重蹈膨胀覆辙）。
    - 纯度正则：分发文件禁含历史日期（`202\d-\d{2}-\d{2}`）、feature 编号（`F\d{3}`）与仓外父路径链接（`\.\./\.\./`），命中即阻断；`HOST-MATRIX.json` 的 `last_probed` 与示例 JSON 时间戳走显式字段白名单豁免。
  - **来源**：ADR-0033 决策 5；L0 验收 5（含盲点 2 口径）。
- [X] **8 【批次 2 · 三档伸缩】项目级 `hb` 围栏治理档位声明与裁剪矩阵契约** · **中风险·广影响** 🟡 `〔置信:高〕` 🔒

  - **默认契约**：项目级 `hb` 围栏模板新增一行 `- 治理档位: 轻量 | 标准 | 严格`（默认未声明时按文件存在性推演：无 `harness/state/` 且无 `feature_list` → **轻量**；有 `harness/design/` 或 `feature_list` 但无状态机 → **标准**；已建 `harness/state/state.json` → **严格**）。
  - **三档自动裁剪矩阵**：
    - **轻量档**：只用按需单层 L0 或 `action-Q`，跳过状态机、`STATUS-LOG`、`skill CHANGELOG` 与 `PROJECT-OVERVIEW`。
    - **标准档**：启用 LN 分层设计、`long-running-agent` 与可选 `git hooks`，不强制状态机与 `STATUS-LOG`。
    - **严格档**：全量启用状态机、双层门禁、`STATUS-LOG` 与派生视图刷新（本仓声明为严格档）。
  - **来源**：ADR-0033 决策 6；L0 验收 6。
- [X] **9 【批次 3 · 单向门钩子】双层确定性门禁与既有钩子共存契约** · **高风险·单向门** 🔴 `〔置信:高〕` 🔒

  - **默认契约**：
    - **底线层（全工具必选）**：在 `skills/host-bootstrap/hook-templates/git/` 提供标准 `pre-commit`（跑脱敏脚本 + 预算/状态快速断言）与 `pre-push`（跑全量校验 + 项目既有测试命令）模板；安装流程采用「原位检测 `.git/hooks/<name>`，若已有文件则在其尾部追加 `# harness-hook:begin/end` 独立调用块，无则新建」——**严禁直接覆写原文件，严禁设置 `core.hooksPath`**，确保本仓既有 `.git/hooks/commit-msg` 与下游 Husky 等钩子无损共存。
    - **可选增强层**：在 `skills/host-bootstrap/hook-templates/agents/<host>/` 放置可选原生 Agent Hooks 模板（如拦 `--no-verify` / 禁区写入 / Stop 收口提醒），文件头必标 `status: verified | unverified`，未实测宿主标 `unverified` 且绝不阻塞闭环。
  - **推理**：原位标记块追加既彻底避开 `core.hooksPath` 屏蔽既有钩子的暗坑，又允许幂等升级和一键卸载（按标记块删除）。
  - **来源**：ADR-0033 决策 7；L0 验收 7 + Q4-A ②；`.git/hooks/commit-msg` 实测。
- [X] **10 【批次 4 · 路径与客观锚】`long-running-agent` 迁 `./harness/`、三脚本联动与验证字段契约** · **中风险·广影响** 🟡 `〔置信:高〕` 🔒

  - **默认契约**：
    - 新路径与去工具名：默认产物改为 `./harness/feature_list.json` 与 `./harness/progress.txt`（去掉 `claude-` 前缀）。
    - 兼容探测：读侧与 `state-db.py`、`state-check.py`、`audit-check.py` 三个脚本统一改为「优先读 `harness/feature_list.json`，不存在则回退读 `.claude/feature_list.json`」（兼容老项目与本仓过渡）。
    - 最小客观验证 schema：`feature_list.json` 每条 feature 新增可选 `verification` 对象（`command` / `exit_code` / `verified_at` / `summary`）；在代码项目中将 `passes` 置 `true` 前必须填写非空真实命令且 `exit_code == 0`，明确禁止修改或弱化测试断言来凑通过。
  - **来源**：ADR-0033 决策 9；L0 验收 9；三脚本硬编码实测。
- [X] **11 【补充需求 · 影子交互】影子机制双入口增量交互与解析优先级契约** · **中风险·广影响** 🟡 `〔置信:高〕` 🔒

  - **默认契约**：吸收 W01 影子关于「防止主区与尾部双真相源冲突」的修正——
    - **问卷内交互（同步落 `design-Q` + `retro-Q`）**：主区勾选仍为唯一基准；尾部「影子分歧」表下方增加「增量采纳区」（每条分歧仅在你想**覆写主区改采影子**或**转下波**时才勾 `[x] 改采影子` / `[x] 转下波`，留空 = 维持主区答案，零重复操作）；「整体遗漏盲点」每条带独立 `[ ] 纳入处理` 勾选框。
    - **晚到兜底**：若影子在用户答完后才返回，由 AI 调用「宿主结构化提问能力（无则纯文本编号列表）」在落盘前合并提示一次确认，不写死弹窗工具名。
    - **边界声明**：`design-Q`、`retro-Q`、`grill-Q`、`action-Q` 四家同步更新 `FORK-NOTES.md` 说明影子交互适用边界。
  - **来源**：L0 W01 Q1-C / Q1.1-C + W01 影子 Q1 纠偏。
- [X] **12 【批次 4 · 对象层补位】棕地源码反提入口与 feature 合并刷新派生视图契约** · **中风险·广影响** 🟡 `〔置信:高〕` 🔒

  - **默认契约**：不增第 12 个 skill。
    - **棕地源码反提**：并入 `design-questionnaire`（`feature` 模式第 1 步探索）与 `host-bootstrap`（棕地接入前置步）；当目标仓无 `PROJECT-OVERVIEW.md` 或无 `CONTEXT.md` 时自动触发，产出固定 4 项轻量现状卡（目录与核心模块 / 真实构建与测试命令 / 既有代码与提交惯例 / 最小术语候选），写入探索摘要供人一眼核对。
    - **合并刷新派生视图**：在 `long-running-agent` 阶段收口清单与 `project-state` `merge` 操作后增加强制提醒（严格档作为收口 checklist 必检项）：「本次改动若改变模块、ADR、OD 或术语，立即刷新 `PROJECT-OVERVIEW.md` 与 `CONTEXT.md`」；并在本改造批次 4 同步把本仓滞后的 `PROJECT-OVERVIEW.md` 刷至最新。
  - **来源**：ADR-0033 决策 8；L0 验收 8。

---

## 低风险批量区（低风险·双向门 🟢 + 纯执行 ⚪，本波同样不预勾 `[ ]`）

> 批量要点无逐条勾选框；同意整包请在底部勾 `[x]`，个别想改动在「挑出:」下写编号和一句理由即可。

- **B1 模块边界与职责总表**：L1 固定列出 7 个改造模块（宿主适配 / 自包含脚本 / 预算与三档 / 双层钩子 / 对象层与客观锚 / 影子交互 / 本仓标准化）的一句话职责与输入输出契约。〔STAGE-SKELETONS L1 必含①〕
- **B2 全局选型与被否决清单（5 组）**：在 L1 固化 5 组选型与被否决理由（多宿主映射表 vs 拆软链、`AGENTS.md` 主锚 + `@AGENTS.md` 指针 vs 删 `CLAUDE.md`、独立 `skill-budget-check.py` vs 塞入 `sync-check`、原位追加标记块 vs `core.hooksPath`、尾部增量覆盖 vs 全量三态重勾）。〔STAGE-SKELETONS L1 必含③〕
- **B3 `skills-sync-check.py` 过滤规则与历史档指针规范**：`collect_files()` 自动跳过 `__pycache__`、`*.pyc` 与 `.DS_Store`；历史 `ADR-0030` 与旧 `host-bootstrap` L1 仅在顶部加修订指针，绝不篡改历史正文。〔ADR-0033；L0 约束 8〕
- **B4 `harness-check.py` 放行 `-shadow.md` 同步规则权威**：更新 `harness-check.py` 正则精确放行合法模式 `-shadow.md` 后缀时，同步更新唯一规则权威 `skills/doctor-harness/HARNESS-RULES.md`。〔L0 约束 8；源码实测〕
- **B5 弱模型降级红线与实战选靶防伪细则**：L1 明文切分「合法降级（编号纯文本选项 + 逃生舱 + 停顿等人）」与「不可接受违规（跳过提问自作主张或漏单向门）」；实战选靶补明须含存量/多模块代码并守 OD-36 N=1 证据边界。〔L0 约束 8〕
- **B6 ADR 识别结论（不新立重复 ADR）**：经三条件核对，九项架构决策已由 `ADR-0033` 承载；本层本仓布局标准化直接作为 `OD-25` 收口记录与 `ADR-0033` 关联执行项落盘，不另立重复 ADR 防止膨胀。〔STAGE-SKELETONS L1 必含⑤〕
- **B7 在途小批具体落位契约**：`delegate` 文卷索引落为 `skills/delegate/SKILL.md` 顶部 5 行速查索引节（同受正文预算约束）；`global-agents-language` 独立写入共享全局入口围栏外区域并同步核查 `~/.codex/AGENTS.md`；核实勾销已完成但漏勾的 `questionnaire-readability` TODO 项。〔L0 W01 Q2-C〕

- [X] 整包采纳上述全部默认

挑出（可选，一行一条；挑出项转 L1-W01 深究，其余随整包落盘）：
挑出:

---

## 补充声明

<!-- 任何想补充的话、契约补充或修改要求……没有就留空，agent 处理时必读 -->

---

## 影子分歧（第二意见 diff，人先看后答）

> 独立影子评审（零主会话上下文，仅读去倾向化影子卷 + `CONTEXT.md` + `L0 定稿` + `ADR-0033` + 源码核实）已返回。19 条中大方向一致 10 条（#1、#3、#5 主体、B1–B7），提出实质改进或纠偏 9 条，另从源码抓出 **5 条高价值硬伤/盲点**。
>
> **快捷表态规则（试用增量交互）**：主区勾选仍为基准；若对某条你想**直接改采影子方案**，勾下方对应「增量采纳」框即可（留空 = 以主区为准）；若同时没勾主区也没勾增量框 = 转 L1-W01 细谈。下方 5 条整体盲点同理，勾 `[x]` 即直接并入 L1 契约。

| 条目               | 影子立场                                                                                                                                                          | 主 agent 默认                                                            | 一句差异说明                                                                              |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------- |
| **#2** 共链拓扑    | 按全局入口 `realpath` **自适应归组**：独立物理文件（如 Codex）写单宿主 3–5 行；被共链物理文件才写多宿主紧凑表并在自声明行标共链宿主                               | 统一写多宿主精简映射表                                                   | 影子方案在独立文件上更干净，共链文件不拆软链同样防覆盖                                    |
| **#4** 矩阵 schema | `primitives` 增第 5 键 `hooks_config_dir`；把 `entry_doc` **拆为 `global_path` + `project_name`**（修 Antigravity 拼接串）；抽象短句单源落 `ENTRY-TEMPLATES.md`   | `primitives` 4 键，未拆 `entry_doc` 字段                                 | **源码实测纠偏**：`HOST-MATRIX.json` L49 `"GEMINI.md / AGENTS.md"` 拼接串程序不可直接解析 |
| **#6** 6 文件落位  | 4 份问卷入 `archive/grill-questionnaire/`（1 份）与 `archive/retro-questionnaire/`（3 份），2 份史料入 `design/retro-questionnaire/`，全部 `git mv` 留史          | 建 `archive/skill-self-history/` 与 `design/retro-questionnaire-legacy/` | 影子核实 6 文件名天然过 `harness-check` 正则，按原 skill 名归档更自然、零新杂目录         |
| **#7** 预算主控    | **正文防膨胀以字节/字符数为主控**（如 10 KB 警、15 KB 阻），且纯度正则**必须先剥离围栏代码块**防误杀 `long-running` 合法 JSON 示例                                | 正文只卡行数（200 行警 / 320 行阻）                                      | **致命纠偏**：实测 `design-Q/SKILL.md` 仅 135 行却达 21.4 KB，卡行数会直接漏检            |
| **#8** 三档裁剪    | 升级围栏保留用户既有档位值不覆写；AI 不得静默升档；轻量档默认关闭影子评审进一步降税                                                                               | 未明写升级保留档位与轻量档关影子                                         | 影子补严了防覆盖用户设置与轻量档减负细节                                                  |
| **#9** 钩子共存    | 原钩子存在时，经人确认重命名为 `<hook>.local` + 包装器先执行 `.local` 透传退出码再跑 `hb` 段；绝不碰未涉钩子（如 `commit-msg`）；已设 `core.hooksPath` 则绝不篡改 | 原钩子尾部追加 `# harness-hook` 块                                       | **致命纠偏**：实测本仓 `commit-msg` 第 34 行会提前 `exit 0`，尾部追加根本跑不到           |
| **#10** 双路径冲突 | 三脚本探测 `harness/feature_list.json` 优先 > `.claude/` 回退；**两处同时存在直接报阻断冲突**                                                                     | 只写了新优先、旧回退                                                     | 影子堵住了新旧两份 `feature_list.json` 同时存在时静默分叉的暗坑                           |
| **#11** 解析优先级 | 明确 3 级优先级：① 补充声明/`✍️` 最高 ② 主区保持原默认 + 尾部勾采影子 = **无冲突直接采影子** ③ 主区有显式反选且与尾部矛盾 = 报冲突问人（单向门仍必复核）           | 只写了留空以主区为准                                                     | 影子堵住了预勾开启时用户懒得回翻取消主区 `[x]` 而被误判冲突的体验坑                       |
| **#12** 棕地载体   | 棕地反提直接复用既有载体：标准/严格档产初版 `PROJECT-OVERVIEW.md` + `CONTEXT.md` 草稿，轻量档落入口文档或 `L0-vision` 现状节，不另造「现状卡」                    | 产 4 项轻量现状卡写入探索摘要                                            | 影子坚持复用既有载体，连临时现状卡都不多造一层                                            |

### 增量采纳区（可选：仅勾你想**改采影子方案**的条目；留空 = 以主区为准）

- [X] **改采影子 #2**（按 `realpath` 归组自适应渲染）
- [X] **改采影子 #4**（`entry_doc` 拆 `global_path`/`project_name` + `primitives` 5 键 + 抽象短句单源）
- [X] **改采影子 #6**（按原 skill 名迁入 `archive/grill-questionnaire/`、`archive/retro-questionnaire/` 与 `design/retro-questionnaire/`）
- [X] **改采影子 #7**（正文防膨胀改用字节/字符数 10 KB 警 / 15 KB 阻 + 纯度扫描先剥代码块）
- [X] **改采影子 #8**（升级保留既有档位 + 禁静默升档 + 轻量档默认关影子）
- [X] **改采影子 #9**（既有钩子改用 `.local` 链式包装器共存，防原钩子提前 `exit 0` 跳过）
- [X] **改采影子 #10**（新旧两份 `feature_list.json` 同时存在时三脚本直接报阻断冲突）
- [X] **改采影子 #11**（采纳 3 级解析优先级，主区未改动 + 尾部勾采影子判无冲突）
- [X] **改采影子 #12**（棕地反提直接复用初版 `PROJECT-OVERVIEW.md` / `CONTEXT.md` / L0 现状节）

### 影子额外揪出的 5 条源码实测盲点（勾 `[x]` 即直接并入 L1 契约，不勾则留待后续）

- [X] **盲点 1【源码实测硬伤】`harness-check.py` 违规恒返回 `exit 0` + 三脚本参数不统一**：核实 `scripts/harness-check.py` 第 191 行存在违规仍返回 `exit 0`，直接接 `git hooks` 会静默放行；且三脚本根路径参数风格各异（位置参数 vs `--repo-root`）。→ 勾此项即在 L1 锁定 `harness-check.py` 增加 `--strict`（违规返回非零码）及三脚本统一支持 `--repo-root`（保留旧位置参数向后兼容）。
- [X] **盲点 2【源码实测漏口】`HOST-MATRIX.json` 的 `entry_doc` 需结构化拆 `global_path` 与 `project_name`**：修复 Antigravity `"GEMINI.md / AGENTS.md"` 拼接串不可程序解析的问题（与改采影子 #4 联动）。→ 勾此项即并入 L1 矩阵 schema 硬约束。
- [X] **盲点 3【本仓迁移原子契约补齐】Q3-A 迁移须联动 4 件套**：迁 `docs/CONTEXT.md` / `docs/OPEN-DECISIONS.md` 至 `harness/` 不只改正典 48 处链接，还必须原子同步 `scripts/i18n-check.py` 白名单、`en/docs/` → `en/harness/` 及其内部相对路径深度变化、`state.json` 实体键迁移与 `role-rules.json` 精确匹配规则。→ 勾此项即写入 L1 本仓原子迁移契约。
- [X] **盲点 4【Codex 独立入口同步】`global-agents-language` 需显式覆盖 `` `~/.codex/AGENTS.md` ``**：实测 `` `~/.codex/AGENTS.md` `` 是独立实体文件（未软链到 `` `~/.claude/CLAUDE.md` ``），只写共享文件会漏掉 Codex。→ 勾此项即写入 L1 在途小批落位契约。
- [X] **盲点 5【预算门禁指标与代码块剥离】防漏检 21.4 KB 短行文件 + 防误报示例 JSON**：正文防膨胀改字节/字符主控 + 纯度正则先剥围栏代码块（与改采影子 #7 联动）。→ 勾此项即并入 L1 预算门禁硬契约。

---

## 处理报告 · L1-contract W00（2026-12-08 落盘与过闸留痕）

- **落盘**：主清单 12/12 + 批量区 7/7 + 尾部改采影子 9/9（#2/#4/#6/#7/#8/#9/#10/#11/#12）+ 源码盲点 5/5 全部按 3 级解析优先级即时落盘至 [L1-contract-cross-host-meta-methodology.md](../../../design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md)（六必含全覆盖，L0 11 条硬验收 100% 追溯，无需 W01）。
- **单向门最终措辞复核确认（2026-12-08 L1 层闸门）**：#1 正典 48 处链接纯路径机械替换特例 + 四件套原子联动；#6 改采影子按原 skill 名 `git mv` 迁入 `archive/grill-questionnaire/`、`archive/retro-questionnaire/`、`design/retro-questionnaire/`；#9 改采影子 `.local` 链式包装器共存 + 禁篡改 `core.hooksPath`。
- **新增/更新文件**：新增 `L1-contract-cross-host-meta-methodology.md`（升「生效」）；更新 `TODO.md`、`harness/questionnaires/archive/README.md`、`delegation-log.md`（D2/D3 各追加 1 条）、`harness/state/state.json`。
- **质量信号**：不预勾轮全显式勾选，影子一致率 10/19（约 53%），尾部增量采纳区与盲点勾选区 14/14 全部发挥实效（新影子交互 dogfood 首个完整正证）。
- **L1 层闸门裁决（2026-12-08）**：无补充，L1 契约层定稿过闸，确认进入 `L2-build-batch1-2` 且继续保持「不预勾」。
