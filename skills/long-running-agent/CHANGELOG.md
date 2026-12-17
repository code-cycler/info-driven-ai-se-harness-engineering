# long-running-agent · CHANGELOG

> 本 skill 治理历史。本 skill 无 DESIGN.md;无规则本体级双侧分叉,故无 FORK-NOTES。追加式,只增不改。

## 2026-12-18 · verification 客观验证、防 HB_SKIP_TESTS=1、字段对齐与收尾总览刷新(cross-host 批次 4 ②)

- **变更**:① [SKILL.md](SKILL.md)(正文控制 8719 B ≤ 9420 B 硬上限)§3 字段表对齐 `name`(兼容 `description`)、`created_at` 与就地括注 `verification` 四键(`command`/`exit_code`/`verified_at`/`evidence`,不扩写 `CONTEXT.md`);② §6 强制含可执行验证命令条目置 `passes: true` 时必填真实 `command` 与 `exit_code == 0`,要求提交前核对 `git diff` 禁删改弱化测试断言,并禁止使用 `HB_SKIP_TESTS=1` 等旁路;③ §7 严格档新增刷新 `CONTEXT.md` 与 `PROJECT-OVERVIEW.md`/`.html` 双视图义务(标准档提示按需刷新、轻量档明示跳过);④ [MULTI-WORKTREE.md](MULTI-WORKTREE.md) 第 2 节 JSON 示例与状态示例同步升级(全占位符,过纯度校验);⑤ 补译 `en/skills/long-running-agent/SKILL.md` 并分发至 4 宿主。
- **出处**:[L2-build-batch3-4](../../harness/design/cross-host-meta-methodology/L2-build-batch3-4.md) + [grill W01](../../harness/questionnaires/archive/cross-host-meta-methodology/grill-cross-host-meta-methodology-batch3-4-w01.md)(R5–R8)。

## 2026-12-11 · 第 6 节植入第一性原理根因穿透排障铁律(ADR-0035)

- **变更(裁决/修订)**:[SKILL.md](SKILL.md#6-端到端测试门控与禁止行为) 新增「第一性原理排障铁律」——遇测试失败、回归或异常时必须顺因果链定位底层机制断层并修复根因,严禁掩盖表象症状、硬编码绕过或弱化断言凑绿。
- **出处**:`grill-with-docs` 路线 B Q1 用户裁决 + [ADR-0035](../../harness/adr/0035-four-epistemic-guardrails-and-intent-routing.md)。

## 2026-12-08 · P4b 正文瘦身拆 MULTI-WORKTREE.md、progress 去前缀与三档裁剪接入(cross-host P4b / F089)

- **变更(先迁后删 · ADR-0024)**:① 将原 `SKILL.md`（14.38 KiB → ≤9.5 KiB）中历史日期(`2026-10-28`)、`F001`/`F052` 事故编号与过往时间线保留在本 CHANGELOG 既有条目后从分发正文剥离，`description` 从 709 字压至 ≤220 字；② §5.5 多 worktree 准备/执行模式细则与恢复剧本外拆至 [MULTI-WORKTREE.md](./MULTI-WORKTREE.md)，主文件完整保留铁律（一次一个功能 / passes 门禁）、规划段先行与实现停点四选项、治理收尾固定项及按需加载条件；③ 按 L1 §2.8 接入项目三档治理裁剪（轻量跳过 `STATUS-LOG`/skill CHANGELOG/状态机；标准保留 `feature_list`+`progress` 并跳过 `STATUS-LOG`/强制状态机；严格全量）；④ 按 L1 §2.10 将 `.claude/claude-progress.txt` 与 `.claude/feature_list.json` 默认表述改写为 `harness/progress.txt` 与 `harness/feature_list.json` + `<!-- compat: 兼容读旧 .claude/feature_list.json 与 .claude/claude-progress.txt -->`（`verification` 字段与实仓 dogfood 留批次 4）；⑤ 全部 `AskUserQuestion`/`SendMessage`/`/compact`/`CLAUDE.md` 改写为 4 组抽象能力短句。
- **出处**:[L1 §2.7–§2.10](../../harness/design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) + [L2 P4b](../../harness/design/cross-host-meta-methodology/L2-build-batch1-2.md) + F089。

## 2026-10-29 · design-Q 衔接改规划段先行(新增实现停点提问)

- **变更**:① §5.4 重写——单线程分支从「直接进入实现」改为「进入**规划段**:反推 feature_list.json 落盘,不动任何代码」;新增**实现停点提问**(AskUserQuestion 四选项:本会话继续 / 压缩上下文(`/compact`)后继续 / 新会话实现★(上下文已膨胀时的推荐) / 暂不衔接,选择永远由人做);② §5.5 定位语补与规划段关系(准备模式 = 规划段的多线程超集,自身语义不变);③ §7 触发契约第一条补规划段语义;④ description 改「规划段先行」。对侧 design-Q SKILL.md 收尾面板第 4 问同批修订,见其 CHANGELOG;en 镜像随批回译(stamp 9cd3f723c9bc)。
- **原因**:重型会话至压测收尾上下文已膨胀,直接进实现与本 skill「从落盘文件重建(§5.3)」理念相悖;规划产物落盘后实现期新会话零损失。用户经 action-Q 轻量模式确认(confirm-list 七条全确认 + 实现停点提问选「四选项显式建议」)。
- **影响**:SKILL.md#description/§5.4/§5.5/§7(已双侧同步)
- **出处**:本会话 action-Q 轻量确认(对话内确认摘要,免归档)

## 2026-09-27 · skill-audit 修复批(confirm-skill-audit-fix 裁决 Q5②)

- **变更**:① §10 会话结束检查清单后新增「治理收尾固定项(不可裁剪)」:TODO 勾销 + 根 CHANGELOG/STATUS-LOG 追加 + 本 skill CHANGELOG——F052 教训(DoD 漏列 TODO 勾销致主线状态滞后)机制化;② §5.3 HARNESS-RULES 引用补定位路径(doctor-harness skill 内,本仓库路径);③ 历史条目笔误「Effective harnesss」→「harnesses」。
- **原因**:2026-09-27 skill 体系全量审查([报告 02](../../harness/design/skill-audit/02-report-impl-governance-skills.md) 中-5 根因/低-5/低-8)。
- **影响**:SKILL.md(已双侧同步,含 en 镜像);明细 = [归档问卷处理报告](../../harness/questionnaires/archive/)。
- **出处**:问卷 confirm-skill-audit-fix-w00/w01 + [修复计划 05](../../harness/design/skill-audit/05-fix-plan.md) 批次 C + 根因文档 04 §二漏洞 2。

## 2026-08-20 · P1 治理历史迁移(governance-history-split F040)

- **变更**:SKILL.md 4 处日期注记剥离(「2026-08-16 P5」系出处)+ 头部索引行;新建本 CHANGELOG;维持无 DESIGN.md。JSON 示例中的时间戳字面量非治理注记,保留。
- **原因**:ADR-0024 治理历史分离 P1。
- **影响**: SKILL.md
- **出处**: [L1 契约](../../harness/design/governance-history-split/L1-contract-gov-history-split.md) + ADR-0024

## 2026-08-16/17 · P5 双模式拓展 + LN 制衔接(designq-digital-levels)

- **变更**:① §5.4 与 design-Q 的衔接(末层收尾、grill-Q 之后、多线程停点询问两分支);② §5.3 从落盘文件重建上下文(LN 制:层文件 + 归档问卷;feature 反推规则 = 最低构建语义层,无构建层从 L0 验收反推);③ §5.5 准备模式与执行模式(多 worktree 多 agent 拓展,优先 Claude Code 原生多 agent 通信;任务包五字段;三层合并防线;线程失败回退);④ 「一次只处理一个功能」收窄为限定式(单 worktree 会话内;多 worktree 并行 = 执行模式 + 人确认任务包边界,provisional 待首次真实使用复核);⑤ §2 初始化脚本废止(环境启动归项目工具链)。F027–F034 全链落地(commit 80a18c3…a9086be)。
- **出处**: [ADR-0022](../../harness/adr/0022-design-questionnaire-digital-levels.md) + designq-digital-levels HLD/LLD + retro-designq-digital-levels_v1

## 2026-03(初版)· 创建

- **变更**:基于 Anthropic《Effective harnesses for long-running-agents》建 skill——增量工作/清晰工件/整洁状态/端到端验证四理念;feature_list.json + claude-progress.txt 两核心文件;会话启动 checklist;测试验证要求(passes:true 只在端到端通过后)。
- **出处**: Anthropic 工程文章(文首链接)
