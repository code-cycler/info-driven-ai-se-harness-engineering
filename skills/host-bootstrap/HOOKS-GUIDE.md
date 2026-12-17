# 双层确定性门禁安装与配置指引（host-bootstrap）

> 按需加载参考文档（对应跨宿主门禁契约）。所有必选硬底线均由**第一层：跨工具 Git Hooks**承担；第二层原生 Agent Hooks 为可选增强，不作为闭环必要前提。

## 一、底线层：跨工具 Git Hooks 安装

模板位于本 skill 目录下的 `hook-templates/git/{pre-commit,pre-push}`，配合无损安装器使用：

```bash
python3 <当前 skill 所在目录>/scripts/install-git-hooks.py --repo-root <目标项目根> --dry-run
```

### 安装前必查的三道安全护栏（不可绕过）

1. **`core.hooksPath` 保护**：若目标仓库已设置 `git config core.hooksPath`，安装器拒绝覆盖该配置或修改仓库钩子目录，仅打印 `# >>> hb-hook:begin/end` 片段供人审核后自行合入。
2. **既有钩子无损 `.local` 链式共存**：若目标目录已存在非 `hb` 管理的 `pre-commit` 或 `pre-push`，须先预览并经人确认后附加 `--chain-existing`：安装器将其重命名为 `<hook>.local`，新包装器**先执行 `<hook>.local` 并透传其非零退出码**，通过后再执行 `hb` 检查段。
3. **未涉猎钩子零改动**：绝不修改仓库既有的 `commit-msg` 等无关钩子；支持随时用 `--uninstall` 卸载包装器并自动还原 `<hook>.local`。

### 分级校验与 `OD-1` 红线

- **`pre-commit`**（按项目入口 `- 治理档位:` 自动裁切，无声明时按文件存在性向下推演）：
  - `轻量`：仅当项目自带脱敏脚本时运行脱敏快检；
  - `标准`：增加 `harness-check.py --strict`（若存在 `harness/`）与静态预算纯度检查（若为方法论仓）；
  - `严格`：全量快检 + `state-check.py` 阻断级断言（`exit 2` 阻断，`exit 1` 仅提示不卡日常开发提交）。
- **`pre-push`**：优先运行仓库自带统一门禁脚本（若存在）；否则运行全量门禁、自动探测项目测试套件（**严禁为将 `feature_list.json` `passes` 置 `true` 或掩盖失败而使用 `HB_SKIP_TESTS=1` 等临时跳过旁路**）并打印 `OD-1` 人工语义复审提醒。
- **硬声明**：`git hooks` 只负责机械拦截，**绝不替代 `OD-1` 公开推送前对提交信息、决策日志与脱敏报告的人工逐行语义复审**。

## 二、可选增强层：原生 Agent Hooks

模板目录：`hook-templates/agents/`（详细协议与支持状态见该目录下 `README.md`）。核心要点：

- 仅当目标宿主在本机已配置或经人确认启用时安装；未知或尚未实会话验证的宿主（如 Antigravity 模板）保持 `unverified` 标注，不作为主流程前置条件。
- 无原生 hooks 接口的宿主（如 Codex，矩阵配置项为 `null`）全权依赖第一层 `git hooks` 底线。
- 适配命令中的脚本路径须指向目标宿主已落装的 `host-bootstrap` 全局目录（依据全局 `hb` 围栏写明的技能路径）。
