# 项目状态机 · 人读派生视图(state.md)

> **派生声明**:本文件由 [state.json](state.json) 覆盖式生成,以 state.json 为准;生成时间 2026-10-28 20:15(+08:00);生成触发 = P2 断言③登记补录 + meta.next(P2/F055;首次生成 = P1 自举 F054)。机械状态(最后提交距今)不入档,查询时从 git 实时派生——本表不展示。规格源:[L1 契约](../design/project-state-machine/L1-contract-project-state.md);role 推断规则见 [role-rules.json](role-rules.json)(人可改)。

## 概览

- 实体 **39** 个(自举首批 = 本 feature 工件 + 根状态五件锚点 + 修订涉及文件;全仓登记随 batch-scan 渐进,义务 = 全文件强制记录)
- role 分布:核心状态 5 / 治理 9 / 设计套 5 / 归档 6 / 镜像 2 / 脚本 3 / 代码 6 / 其他 3
- 状态树:节点 1,主线指针 = `project-state-machine`(活跃)

## 实体状态表

| 路径 | role | lifecycle |
|---|---|---|
| .claude/claude-progress.txt | 其他 | 生效 |
| .claude/feature_list.json | 核心状态 | 生效 |
| .zcode/config.json | 其他 | 生效 |
| .zcode/hooks/stop-echo.sh | 其他 | 生效 |
| AGENTS.md | 治理 | 生效 |
| CHANGELOG.md | 核心状态 | 生效 |
| CLAUDE.md | 治理 | 生效 |
| PROJECT-OVERVIEW.md | 核心状态 | 生效(以源文件为准(只读派生视图,L1 语义覆盖声明例)) |
| TODO.md | 核心状态 | 生效 |
| docs/CONTEXT.md | 治理 | 生效 |
| docs/OPEN-DECISIONS.md | 治理 | 生效 |
| en/docs/CONTEXT.md | 镜像 | 生效 |
| en/docs/OPEN-DECISIONS.md | 镜像 | 生效 |
| harness/STATUS-LOG.md | 核心状态 | 生效 |
| harness/adr/0027-unified-state-model-projection-oneway.md | 治理 | 生效 |
| harness/adr/0028-project-state-skill-family-tenth.md | 治理 | 生效 |
| harness/design/project-state-machine/L0-vision-project-state-machine.md | 设计套 | 生效 |
| harness/design/project-state-machine/L1-contract-project-state.md | 设计套 | 生效 |
| harness/design/project-state-machine/L2-build-project-state-machine.md | 设计套 | 生效 |
| harness/design/project-state-machine/p0-hooks-evidence.md | 设计套 | 生效 |
| harness/design/project-state-machine/p3-projection-evidence.md | 设计套 | 生效 |
| harness/questionnaires/archive/project-state-machine/feature-project-state-machine-L0-vision-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/project-state-machine/feature-project-state-machine-L0-vision-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/project-state-machine/feature-project-state-machine-L1-contract-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/project-state-machine/feature-project-state-machine-L1-contract-w01.md | 归档 | 已收口 |
| harness/questionnaires/archive/project-state-machine/feature-project-state-machine-L2-build-w00.md | 归档 | 已收口 |
| harness/questionnaires/archive/project-state-machine/grill-project-state-machine-w01.md | 归档 | 已收口 |
| harness/state/role-rules.json | 治理 | 生效 |
| harness/state/state.json | 治理 | 生效 |
| harness/state/state.md | 治理 | 生效 |
| scripts/audit-check.py | 脚本 | 生效 |
| scripts/skills-sync-check.py | 脚本 | 生效 |
| scripts/state-check.py | 脚本 | 生效 |
| skills/design-questionnaire/SKILL.md | 代码 | 生效 |
| skills/doctor-harness/CHANGELOG.md | 代码 | 生效 |
| skills/doctor-harness/HARNESS-RULES.md | 代码 | 生效 |
| skills/long-running-agent/SKILL.md | 代码 | 生效 |
| skills/proj-overview/SKILL.md | 代码 | 生效 |
| skills/retro-questionnaire/SKILL.md | 代码 | 生效 |

## 演进状态树

```mermaid
flowchart TD
    MAIN["主线 mainline"] --> PSM["project-state-machine<br/>feature · 活跃<br/>2026-10-22 至今"]
```

| id | 类型 | 标题 | 状态 | 起止 | 链接 |
|---|---|---|---|---|---|
| project-state-machine | feature | 项目状态机(统一状态模型 + 投影单向化,ADR-0027/0028) | 活跃 | 2026-10-22 至今 | [设计套](../design/project-state-machine/) · [问卷归档](../questionnaires/archive/project-state-machine/) · TODO 块 · feature_list F053–F059 |

注:设计期(design-Q 三层 + grill 压测 R1–R9 回灌)已收口并入主线;P0 完成(hook 轨降级主线承载);P1 自举完成;P0–P4 完成(hook 轨降级 / 状态机自举 / 四断言 / 投影两处 / 五件集成修订);P5 本体 + 家族联动进行中。

## 宿主能力档案(host)

| 宿主 | hooks | subagent | skill | 证据 |
|---|---|---|---|---|
| zcode(当前) | 文档七事件 / **runner 未生效**(P0 实测;实配留位即插复验);无 SessionEnd、SubagentStop | ✅ | ✅ | [p0-hooks-evidence.md](../design/project-state-machine/p0-hooks-evidence.md) |
| claude-code | 事件集超集(含 SessionEnd/SubagentStop 等);runner 在用 | ✅ | ✅ | 同上(第 2 节) |
| 未知宿主 | 全降级:DoD 三问承载(L1 降级矩阵) | — | — | L1 契约 |
