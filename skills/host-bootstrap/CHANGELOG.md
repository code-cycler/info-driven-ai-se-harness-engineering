# host-bootstrap · CHANGELOG(项目侧历史层)

## 2026-12-18 · 棕地桥接提示与禁 HB_SKIP_TESTS=1 伪造通过句(cross-host 批次 4)

- **变更**:① [SKILL.md](SKILL.md#七步主流程) 步 7 `使用指引` 补入 1 句棕地桥接——已有源码但无 `harness/design/` 与 `CONTEXT.md` 时下一步建议触发 `design-questionnaire` 自动反提最小词汇表与入口运行命令;② [HOOKS-GUIDE.md](HOOKS-GUIDE.md) `pre-push` 条明确严禁为将 `feature_list.json` `passes` 置 `true` 或掩盖失败而使用 `HB_SKIP_TESTS=1` 等临时跳过旁路;③ 同步回译 `en/skills/host-bootstrap/SKILL.md` 并分发至 4 宿主。
- **出处**:[L2-build-batch3-4](../../harness/design/cross-host-meta-methodology/L2-build-batch3-4.md) + [grill W01](../../harness/questionnaires/archive/cross-host-meta-methodology/grill-cross-host-meta-methodology-batch3-4-w01.md)(R5)。

## 2026-12-17 · 全局 `hb` 围栏写入跨新老项目四意图自纠偏提示([ADR-0037](../../harness/adr/0037-human-context-ergonomics-and-overview-split.md))
- **变更**:重写 [ENTRY-TEMPLATES.md](ENTRY-TEMPLATES.md) 模板 1A/1B 末行为 2 行「跨新老项目通用四意图自纠偏紧凑提示 + 体检路由」，同步更新 [SKILL.md](SKILL.md) 第 5 步说明并按人逐份确认 diff 刷新本机共链 `~/.claude/CLAUDE.md` 与 `~/.codex/AGENTS.md`（同步拆除前者围栏外旧按文件数条款）。
- **出处**:`human-context-ergonomics` 第一批（L1 §2.4 + 提问波 B2），并同步至四宿主。

## 2026-12-11 · 批次 3：双层确定性门禁模板、无损安装器与 H2 多宿主 Hooks 适配(cross-host 批次 3)

- **变更**：① 新增跨工具 Git Hooks 底线模板 `hook-templates/git/{pre-commit,pre-push}` 与无损安装器 `scripts/install-git-hooks.py`（支持 `--dry-run`、`core.hooksPath` 保护阻断、既有钩子 `.local` 链式共存透传退出码、`--uninstall` 还原及 `--selftest` 3 组隔离仓自测）；② 新增可选原生 Agent Hooks 模板 `hook-templates/agents/`（抽离 `guard_common.py` 共用拦截规则，适配 Claude Code `exit 2`、ZCode `hooks.events` 与 Antigravity `camelCase + exit 0 deny JSON` 协议，诚实标注 `verified` / `unverified` 状态）；③ 新增按需参考文档 [HOOKS-GUIDE.md](HOOKS-GUIDE.md) 并接入 [SKILL.md](SKILL.md) 第 5 步，微调 [HOST-MATRIX.json](HOST-MATRIX.json) Antigravity hooks 路径与 `last_probed`；④ 留存实测证据 [h2-hooks-probe-evidence.md](../../harness/design/cross-host-meta-methodology/h2-hooks-probe-evidence.md)。
- **出处**：[L1 §2.9](../../harness/design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) + `cross-host` 批次 3。

## 2026-12-08 · P4b description 压缩、去仓外链接与三档写入接入(cross-host P4b / F089)

- **变更(先迁后删 · ADR-0024)**:[SKILL.md](SKILL.md) 压缩 `description` 至 ≤220 字（去除 `ADR-0030` 与仓外相对链接）、将 `ENTRY-TEMPLATES` 契约中的 `realpath` 归组写全局 `hb` 围栏与项目级 `- 治理档位: 轻量 | 标准 | 严格` 写入/保留逻辑同步至主流程第 5 步，保持 0 违规。
- **出处**:[L1 §2.3/§2.7–§2.8](../../harness/design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) + [L2 P4b](../../harness/design/cross-host-meta-methodology/L2-build-batch1-2.md) + F089。

## 2026-12-08 · P3 四宿主静态原语实测、矩阵/模板升级与 realpath 归组 hb 围栏(cross-host P3)

- **变更**:① 本机逐宿主实测 `zcode`/`claude-code`/`codex`/`antigravity` 静态原语(`ask_user`/`subagent`/`agent_messaging`/`context_compact`/`hooks_config_dir`),未实证的 Codex `hooks_config_dir` 诚实置 `null`；② 升级 [HOST-MATRIX.json](HOST-MATRIX.json) 将 `entry_doc` 拆为 `global_path` + `project_name` + `level`(消除 `"GEMINI.md / AGENTS.md"` 拼接串)并新增静态 5 键 `primitives`；③ 升级 [ENTRY-TEMPLATES.md](ENTRY-TEMPLATES.md) 收纳 4 组抽象能力短句单源、跨宿主脚本双锚定位、`realpath` 归组单/多宿主全局 `hb` 围栏模板及项目级 `- 治理档位:` 行；④ 在 [ADR-0030](../../harness/adr/0030-host-bootstrap-skill-family-eleventh.md) 与 [host-bootstrap L1](../../harness/design/host-bootstrap/L1-contract-host-bootstrap.md) 头部补演进指针；⑤ 按 `realpath` 归组更新全局与本仓项目级 `hb` 围栏并同步 4 宿主。
- **原因**:`cross-host-meta-methodology` P3([ADR-0033](../../harness/adr/0033-cross-host-meta-methodology-architecture.md)),使 4 宿主运行期拥有薄适配速查表且保持 `SKILL.md` 零硬编码与共链软链不断。
- **背景**:同批实测覆盖 `~/.zcode/cli/rollout`、`ZCode app.asar`、`~/.local/bin/claude`(2.1.281)、`ChatGPT.app codex-cli`(0.154.0-alpha.6.2) 与 Antigravity `agy-customizations`。

## 2026-12-06 · 新增 Antigravity 宿主矩阵条目并纳入 4 锚同步校验

- **变更**:① `HOST-MATRIX.json` 新增 `antigravity` 条目(`user = ~/.agents/skills/`、`project = .agents/skills/`、`entry_doc = GEMINI.md / AGENTS.md`、`status = verified`);② 本机 `~/.agents/skills/` 落装全家族 11 个 skill(软链指向 `~/.claude/skills/`,替换并备份原 2 个 2026-08-20 旧版目录),`~/.zcode/skills/host-bootstrap` 同步统一为软链;③ `HOST-MATRIX.json` 同步分发至 `~/.claude/skills/host-bootstrap/` 与 `~/.codex/skills/host-bootstrap/`(Antigravity 与 ZCode 通过软链共享),`skills-sync-check.py` 扩展至 4 锚校验。
- **原因**:用户确认在 Antigravity 全局安装本仓 skill 并与 ZCode 保持双端共链同步;按未知宿主协议实测探测后入矩阵。
- **背景**:`~/.gemini/GEMINI.md` 与 `~/.zcode/AGENTS.md` 均已软链至 `~/.claude/CLAUDE.md`,项目根共用 `AGENTS.md`。

## 2026-11-02 · 双宿主 dogfood + 矩阵 Codex 条目实测修正(F068/P3)

- **变更**:① Codex 矩阵条目修正——user 路径 `~/.agents/skills/`(2026-04 文档报道,unverified)→ `~/.codex/skills/`(本机实测,家族 8 skill 在位),status 升 verified(「探测+问人」协议,人确认);② 双宿主 dogfood:ZCode 棕地体检(判据 2/3 命中,差距 G1/G4 补齐,G2 grill 退役残留记录归人)+ Codex 棕地补齐(8→11,分发洁净形态)+ 三入口 hb 围栏注入(两全局 = 单向门 confirm,项目级随面板);③ 产物三件首产(目标项目 `harness/bootstrap/`);④ OD-2 触发②首次命中补注入档。
- **原因**:host-bootstrap feature 实现期 P3([L2 §二 P3](../../harness/design/host-bootstrap/L2-build-host-bootstrap.md));L0 验收①⑤(绿地未获实证,按降级预案如实注记——两宿主均棕地,绿地留待真实新环境)。
- **背景**:unverified 标记价值实证——防住基于过期文档报道的错误落装;矩阵三副本(repo + 双全局侧)字节一致同步。

## 2026-11-02 · 入库(家族第 11 个 skill;host-bootstrap F065/P0)

- **变更**:skill 本体入库五件——SKILL.md(双模式七步主流程 + 决策规则)/ HOST-MATRIX.json(种子矩阵三宿主条目)/ ENTRY-TEMPLATES.md(入口文档模板 + hb 围栏 + 三初态分支)双侧一致;DESIGN.md / CHANGELOG.md 仅项目侧(ADR-0024 分工)。全局侧分发与家族 10→11 联动批 = F067(P2)单批,本阶段后 skills-sync-check 报全局侧缺失为预期过渡态。
- **原因**:host-bootstrap feature 实现期 P0(规格 [L2](../../harness/design/host-bootstrap/L2-build-host-bootstrap.md) §二);[ADR-0030](../../harness/adr/0030-host-bootstrap-skill-family-eleventh.md) 入库与三邻边界裁决;OD-2 重访触发②首次命中(dogfood 随 F068/P3)。
- **背景**:design-Q 三层全链(L0/L1/L2,2026-11-01)+ grill-Q 单波压测 10/10 + 修订 10/10 全执行(含 ⚠Q7 首装 vs 升级两分逐条确认)→ long-running 规划段 F065–F068(2026-11-02);完整时间线见 `.claude/claude-progress.txt` 与 git log。
