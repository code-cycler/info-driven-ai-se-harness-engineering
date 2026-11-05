# AGENTS.md

本文件是**通用治理主锚 + 仓库入口路由**(双职能,decision-unburden R2 修订:本项目面向一切类 Claude Code 的 agent 工具,跨工具通用治理节落此文件;GitHub 亦读此入口)。Claude Code 会话请读 [CLAUDE.md](./CLAUDE.md)(其同步引用通用治理节)。

## 启动顺序

1. 读 [CLAUDE.md](./CLAUDE.md)(仓库定位 / 规范优先级 / 关键文档导航)
2. 按 CLAUDE.md「关键文档导航」选读本次改动相关文档
3. 文档冲突时按 CLAUDE.md「规范优先级」节裁决(方法论主张 > ADR > CONTEXT > skill 规格 > 实操)

## 决策点协议(通用治理,decision-unburden F077)

会话中任意环节遇到**执行层决策点**时的统一处理入口:

1. 先查 `<项目根>/delegation.md`(存在且 frontmatter `enabled: true` 才继续;否则见第 3 句);
2. 决策类**在白名单内且状态 active** → AI 自主执行 + **立即写** `delegation-log.md`(只增不改);**白名单外或触及禁区** → 问人——AI 只有建议升级权(记账不打断,入 delegation.md「待放权清单」,自然停点经放权面板处理,见 delegate skill §3.5);
3. `delegation.md` 缺失或开关关闭 = **全部问人**(开关关是人的显式意志)。

配套:白名单/禁区/收回条件/deferred 计数器语义见 [delegation.md](./delegation.md) 与 delegate skill;判断权(产品/工程/安全/合并)与单向门清单永不下放。

**按工具选默认文件(R9 锚定)**:本协议节数据源 = host-bootstrap [HOST-MATRIX.json](skills/host-bootstrap/HOST-MATRIX.json) 的 `entry_doc` 字段(**单源**:claude-code → CLAUDE.md,zcode / codex → AGENTS.md;本文件即通用主锚);新宿主走矩阵未知宿主协议(查无 → 探测 + 问人 → verified),**不新造映射**。

> EN note: Decision-point protocol — at any execution-layer decision point, check the project-root `delegation.md` first; whitelist-and-active → autonomous execution with immediate logging to delegation-log.md; outside the whitelist or touching a forbidden zone → ask the human (escalation is recorded, never interrupting). Missing file or switch off → ask for everything. Per-tool default file: single source = HOST-MATRIX entry_doc.

## 指向 docs 的链接

- 方法论三块:[methodology_v5.md](docs/methodology/methodology_v5.md) / [philosophy_v7.md](docs/methodology/philosophy_v7.md) / [practical_v1.md](docs/methodology/practical_v1.md)
- 术语表:[docs/CONTEXT.md](docs/CONTEXT.md) / 决策记录:[harness/adr/](harness/adr/) / 待决事项:[docs/OPEN-DECISIONS.md](docs/OPEN-DECISIONS.md)
- AI 流程产物:[harness/design/](harness/design/) / [harness/questionnaires/](harness/questionnaires/)

## Codex 专属约束

- 发布前脱敏门:`python3 scripts/desensitize.py .` 必须 0 命中(映射表在本地 gitignored,不提交;不要在 .md 中复述映射表真实名)
- 本仓库无 build / test 工具链,验证以断链检查 + 脱敏为主

<!-- hb:begin -->
<!-- 生成于 2026-11-02T00:52:00+08:00 · 源版本 eddaa3c · 围栏外内容不属于本项目,更新只动围栏内 -->
## 本项目已接入方法论 harness(落装路由)
- 项目级 skills:无(仅全局档;本仓为方法论 source 仓库本身)
- 方法论正文与家族路由:[docs/methodology/](docs/methodology/)(§3.3.1 路由表)
- 落装产物:本目录 [harness/bootstrap/](harness/bootstrap/)(探测报告 / 落地清单 / 使用指引三件)
<!-- hb:end -->
