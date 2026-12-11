# 原生 Agent Hooks 可选增强模板（host-bootstrap）

> **定位声明（L1 §2.9）**：所有必选确定性底线均由 `hook-templates/git/` 的跨工具 Git Hooks 承担；本目录仅提供各宿主原生 Agent Hooks 的**可选增强模板**（拦 `--no-verify`、禁区写入与收口提醒），核心闭环对其零依赖。

## 宿主实证状态一览

| 宿主目录 | 配置载体位置 | 本机实证状态 | 协议关键差异 |
|---|---|---|---|
| `claude-code/` | 全局或项目配置目录下的 `settings.json` | `status: verified` | 顶层 `hooks` 容器；snake_case JSON；`exit 2` 硬阻断 `PreToolUse` |
| `zcode/` | `.zcode/config.json` | `status: verified` | 外层 `hooks.events` 容器；兼容 snake_case 与 `exit 2` 阻断 |
| `antigravity/` | `.agents/hooks.json`（全局 `~/.gemini/config/hooks.json`） | `status: unverified`（应用内置规格已核实，待新会话运行器实测） | 顶层为具名 hook 键，禁未知顶层字段；camelCase JSON；`PreToolUse` 阻断必须 **`exit 0` + 输出 JSON `{"decision":"deny"}`**（非零退出码会 fail-open） |
| Codex（无配置目录） | 无 | `hooks_config_dir: null`（不支持） | 保持降级，全权依赖 `git hooks` 底线层 |

## 使用方式

1. 确认目标宿主与本机运行器状态，绝不默认强开未验证的实验开关；
2. 将对应模板配置合入宿主配置文件的 `hooks` 段（注意指向落装后的 `guard.py` 绝对路径或仓库相对路径）；
3. 修改或增设工作区 hooks 配置后，须新开会话让宿主加载生效，并在真会话中实测拦截一次后再将该宿主标记升级为 `verified`。
