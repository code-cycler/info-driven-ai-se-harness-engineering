# long-running-agent 多 worktree 协作与 Schema/恢复手册

> 本文件按需加载：仅当用户选择多线程开工、请求多 worktree 并行、需要完整 JSON Schema 示例或需执行代码异常恢复流程时读取。主规则见 [SKILL.md](./SKILL.md)。

## 1. 准备模式与执行模式(多线程拓展能力)

- **定位与开关**：本 skill 默认**单代理模式**（单 worktree 内一次仅做一个功能）。多 worktree 并行属于可选拓展能力，**必须由人显式确认才开启，AI 绝不擅自开辟 worktree 或并行开工**。
- **跨宿主协作传输原则**：优先使用宿主原生代理间通信原语（主会话协调并向各驻 worktree 后台子代理派发任务包与接收完成通知；无原生通信原语时，降级为由人开启多个独立终端或会话并通过落盘文件接力）。
- **与规划段的关系**：准备模式 = 规划段的多线程超集（既反推 `feature_list.json`，又划分并行线程与任务包）；两者都不动实现代码，都以人类审查确认作为开工闸门。

### 准备模式(只规划、不动代码)

1. 从最低构建语义层 LN 文件（单层交付从 L0 验收标准）反推 `harness/feature_list.json`；
2. 规划并行线程（每个 worktree 对应一个 feature 分支 + 一份任务包）；
3. **强制停顿**：向用户出示线程列表与任务包，等待人审查并明确批准开工哪些线程。

**任务包 Schema（每包五字段）**：

| 字段 | 说明 |
|---|---|
| `线程名 / 分支` | 目标 worktree 分支命名（如 `feat/<模块>`） |
| `范围` | 锚定 L0 验收条目与对应 feature ID |
| `DoD` | 本线程可验证交付标准与测试要求 |
| `依赖与边界` | 上下游线程依赖关系与接口契约边界 |
| `禁止越界项` | 明确不得修改的公共模块、主锚文件或他人区间 |

### 执行模式与合并防线

人类确认后，主会话派发后台子代理各驻独立 worktree 按任务包实现（或由人开独立会话执行），主会话只管进度汇总与**合并顺序**。

- **代码级合并冲突三层防线**：
  1. **源头边界切分**：准备模式尽量按模块边界切分任务包，减少同文件交叉；
  2. **依赖链串行合并**：严格按上游 → 下游依赖顺序逐支合并，不并发乱并；
  3. **真冲突停点裁决**：一旦发生真实 `git merge` 冲突，立即停在该线程交由人裁决后再继续（不依赖虚幻的文件所有权锁，不承诺绝对零冲突）。
- **线程失败回退**：单个 worktree 回滚不影响其他线程；把该任务包在处理报告标为「失败/回退」，并将 `feature_list.json` 中对应功能重新置回 `passes: false`。

## 2. 完整 JSON 示例

### `harness/feature_list.json` 格式示例

```json
{
  "project_name": "项目名称",
  "created_at": "<YYYY-MM-DDTHH:MM:SSZ>",
  "features": [
    {
      "id": "FEAT-001",
      "category": "functional",
      "priority": "high",
      "name": "功能名称（兼容旧字段 description）",
      "steps": ["测试步骤1", "测试步骤2", "测试步骤3"],
      "passes": false,
      "last_tested": null,
      "created_at": "<ISO-8601>",
      "verification": null,
      "notes": ""
    }
  ]
}
```

### 端到端测试标记示例

```json
// [OK] 全部测试通过且必填客观 verification 后才置 true
{
  "passes": true,
  "last_tested": "<ISO-8601>",
  "verification": {
    "command": "<实际运行的测试或门禁命令>",
    "exit_code": 0,
    "verified_at": "<ISO-8601>",
    "evidence": "<实测通过的关键出力摘要>"
  },
  "notes": "所有端到端用例通过"
}

// [X] 禁止未测试、last_tested 为空或缺少真实 verification 就置 true
{ "passes": true, "last_tested": null, "verification": null }

// [OK] 测试失败保持 false 并写明原因
{ "passes": false, "last_tested": "<ISO-8601>", "verification": null, "notes": "用例 3 边界失败,待修复" }
```

## 3. 失败模式与异常恢复流程

### 常见失败模式与对策

| 问题 | 对策 |
|---|---|
| 过早宣布项目完成 | 启动时先读 `feature_list.json`，选下一个未完成项继续 |
| 留下缺陷或无记录代码 | 启动读 `progress.txt` + `git log` + 跑基础测试；结束必提交并更新进度 |
| 未验证就标完成 | 按 `steps` 逐条跑完端到端测试，全过才能改 `passes: true` |
| 一次摊子铺太大 | 单 worktree 内严格一次一个功能，提交整洁后再取下一项 |

### 异常恢复步骤

当代码库处于测试失败或污染状态时：

1. **识别问题**：跑基础测试确认失败面；查 `git log` 定位最后稳定提交；读 `harness/progress.txt` 还原近期变更；
2. **恢复稳定基线**：优先 `git revert` 撤销问题提交（或经确认谨慎回退到稳定版本），重跑测试确认基线恢复；
3. **重新推进**：把恢复操作写入 `harness/progress.txt` 顶部，拆小步重新实现。
