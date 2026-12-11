# H2 实测证据：多宿主原生 Agent Hooks 与本地 Git Hooks 现状（cross-host 批次 3）

> **探测日期**：`2026-12-11`
> **对应闸门**：[L2-build-batch1-2.md §五 销项 H2](L2-build-batch1-2.md#五依赖失败回滚与-l2-build-batch3-4-解锁实测闸门) 与 [L1 §2.9 契约](L1-contract-cross-host-meta-methodology.md#29-双层确定性门禁与-local-链式钩子共存契约--承影子-9)
> **诚实标注原则**：严格区分「应用本机已运行生效（verified）」「应用内置规格已实证但未重启跑通实会话（spec-verified / runner-unverified）」与「不支持或未提供接口（null）」。

---

## 一、四宿主原生 Agent Hooks 本机探测结果

| 宿主 | 配置载体路径 | 协议与 Schema 关键差异 | 本机实证结论 | 模板落位与状态标签 |
|---|---|---|---|---|
| **Claude Code** (`2.1.281`) | `~/.claude/settings.json` / `.claude/settings.json` | 顶层 `{"hooks": {"<Event>": [...]}}`；`PreToolUse` 读 snake_case JSON（`tool_name` / `tool_input`）；`exit 2` + `stderr` 硬阻断 | **verified**：本机 `/Users/miao/.local/bin/claude`（`2.1.281`）CLI 在位；全局 `~/.claude/settings.json` 已实配并运行 `PreToolUse`、`PostToolUse`、`Stop` 等 8 类事件挂载外部守护脚本；模板 `guard.py` 已在沙盒实测阻断 `--no-verify`（exit `2`） | `hook-templates/agents/claude-code/`（`status: verified`） |
| **Antigravity** | `.agents/hooks.json` / `~/.gemini/config/hooks.json` | 顶层为**具名 hook 键**（如 `{"harness-guard": {"enabled": true, "PreToolUse": [...]}}`），禁用未知字段；输入输出为 **camelCase protojson**（`toolCall.name`、`toolCall.args.CommandLine`、`continuationActive`）；**非零退出码会 fail-open**，`PreToolUse` 阻断必须 **`exit 0` + stdout `{"decision":"deny","reason":...}`** | **spec-verified / runner-unverified**：已核对本机应用内置规范 `` `~/.gemini/antigravity/builtin/skills/agy-customizations/docs/hooks.md` ``；模板 `guard.py` 已通过 camelCase stdin/stdout 契约自测（输出 `deny` + exit `0`）；因修改/新增工作区 `.agents/hooks.json` 需新开会话方加载，运行器实会话触发标 `unverified` | `hook-templates/agents/antigravity/`（`status: unverified`；`spec_verified: true`） |
| **ZCode** | `.zcode/config.json` | 外层为 `{"hooks": {"enabled": true, "events": {"<Event>": [...]}}}`；`PreToolUse` / `Stop` 与 snake_case 契约兼容 | **verified**：承接 [p0-hooks-evidence.md](../project-state-machine/p0-hooks-evidence.md) 与状态机 `2026-11-01` 复验（`/tmp/zcode-stop-hook.log` 已见 `Stop` 与 `PreToolUse` 真实触发）；模板 `guard.py` 已通过自测 | `hook-templates/agents/zcode/`（`status: verified`） |
| **Codex** | 无（`~/.codex/config.toml` 仅含 `[features]`） | 本机 `~/.codex/` 无 hooks 配置接口，独立 `codex` CLI 未入 `PATH` | **不支持 / 降级底线**：`HOST-MATRIX.json` 保持 `hooks_config_dir: null`，完全依赖跨工具 `git hooks` 底线层 | 降级至 `hook-templates/git/` |

---

## 二、本仓 `.git/hooks/` 既有状态探测

1. `git config --get core.hooksPath` 返回空（未自定义全局/仓级 hooks 目录）。
2. `.git/hooks/` 目录下当前仅存在既有可执行脚本 `.git/hooks/commit-msg`（`2814` 字节，自动剥离 AI 协作署名）。
3. 结论：安装 `pre-commit` / `pre-push` 模板时**绝不覆盖或改动 `.git/hooks/commit-msg`**；如未来目标仓已有自定义 `pre-commit` 或设置了 `core.hooksPath`，须经人工确认后才走 `<hook>.local` 链式接管或输出片段由人接入。
