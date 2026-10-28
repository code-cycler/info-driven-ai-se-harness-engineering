# project-state · DESIGN

> 项目侧设计决策记录(历史层,仅项目侧持有;规则本体 = SKILL.md)。来源:design-questionnaire feature-project-state-machine 三层设计套([L0](../../harness/design/project-state-machine/L0-vision-project-state-machine.md) / [L1 契约](../../harness/design/project-state-machine/L1-contract-project-state.md) / [L2](../../harness/design/project-state-machine/L2-build-project-state-machine.md))+ grill-project-state-machine W01 压测(R1–R9 修订回灌)+ [ADR-0027](../../harness/adr/0027-unified-state-model-projection-oneway.md) / [ADR-0028](../../harness/adr/0028-project-state-skill-family-tenth.md)。

## 设计决策(时间线背景见 CHANGELOG)

| # | 决策 | 出处 |
|---|---|---|
| D1 | 统一状态模型 + 投影单向化(状态机 → 载体),载体围栏区禁手改 | ADR-0027;L1-W01 Q6 |
| D2 | 主档四顶层(meta/entities/tree/host)键序稳定,无 events(git 即变更史) | L1-W01 Q2 |
| D3 | 原语两组:实体组(register/query/update/retire/batch-scan)+ 树组(fork/merge/suspend/kill) | L1-W01 Q1 |
| D4 | 全文件强制记录 + 分级拦截(用户推翻「三层义务分层」默认) | L0-W00 #7 留空 + 补充声明 |
| D5 | 遗忘/破坏式更新推迟哲学级 feature(OD-29 第⑤条重访触发) | L0-W01 Q3 用户裁决 |
| D6 | 能力探测抽象三能力位(hooks/subagent/skill),不硬编码产品名 | L0-W01 Q6 |
| D7 | 漂移修复两分法:文件-文件自动修载体 / 文件-现实升人(ADR-0016 语义) | L1-W01 Q3 |
| D8 | 断言②接管语义:以状态机统计为源,audit-check 实数段并行兜底至 P6 | grill W01 Q6(R6b) |
| D9 | 首期投影两处(TODO 头部 + CLAUDE 状态节)+ 三处只读侧断言;canonical 写入风险压后 | L1-W00 #5 高 stakes 人确认 |
| D10 | 断言①期望格式:当前状态行从 meta.status_line 派生(非树节点行) | 实现期 P3 定稿(语义对齐 L2) |
| D11 | hooks「事件存在 ≠ runner 生效」:ZCode 桌面版 runner 未实测到生效,hook 轨降级主线承载,实配留位即插复验 | 实现期 P0 三重证据(p0-hooks-evidence.md) |

## dogfood 修订期(实现期即 dogfood,P1+P6 内建,收尾面板裁决跳过独立 dogfood)

- P2 断言③首跑抓出 3 个未登记文件(状态机自证);P4 断言①真实抓到一次投影过期(改 meta.next 未刷围栏)——两处均为断言机制按设计工作的实证,当场修复。
- L2 P2-4 与 L1(grill R6b)规格张力:按 L1 裁决(audit 计数段兜底至 P6),L2 补对齐注记。
- sync-check 双路径兼容(P0):`~/.zcode/skills` 实为 symlink 桥接,失配定性修正为「隐式依赖」。

## 复验与观察项

- 失忆测试 / 人读性投影人复核:随 P6 收口(见 TODO)。
- 宿主 hooks 能力上线探测:`/tmp/zcode-stop-hook.log` 增量即知(实配在位零成本复验);上线后 SessionStart 断言选装(P0 评估)与 hook 自动登记轨恢复评估。
- 全仓 batch-scan(P6):登记率渐进至全量,断言②升准。
