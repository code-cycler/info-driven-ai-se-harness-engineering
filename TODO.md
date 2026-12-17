# TODO · 当前待办与观察清单(热入口)

> 人读与 AI 热加载入口([ADR-0034](harness/adr/0034-dual-modality-info-architecture-and-overview-v3.md)):仅保留**未完待办 `- [ ]`** 与近期观察项。
> 历史已完成批次与详细验收流水已全量滚动归档至冷台账 [harness/STATUS-LOG.md](harness/STATUS-LOG.md);未决风险见 [harness/OPEN-DECISIONS.md](harness/OPEN-DECISIONS.md)。
> 维护纪律:① 带时间窗的验收项超窗 >30 天标注超窗天数并降级记入 `OPEN-DECISIONS.md`;② 阶段/批次收口后即刻将 `- [x]` 明细迁入 `harness/STATUS-LOG.md`,保持本文件一屏可读。

<!-- psm:begin -->
<!-- 指针:全量机器状态见 harness/state/state.json(人读见 harness/state/state.md)-->
<!-- 自声明:生成于 2026-12-17T14:40:00+08:00 · 以 state.json 为准 · 围栏内禁手改(漂移即断言失败)-->
- 当前状态:完成 L0/L1 人机双上下文分治设计与 F091–F096 规划（设计提交 e871125，共 425 实体）；准备第一批轻量化热修后再赴双宿主跑跨工具批次 4
- 下一步:停在实现前确认点待拍板启动 F091–F096（总览快速入门/字典分家、明文指纹保鲜、状态投影白话与全局规则四意图自纠偏），随后带 Antigravity 与 ZCode 进真实业务仓跑批次 4
<!-- psm:end -->

## 一、当前主线 · 跨工具元方法架构收官([ADR-0033](harness/adr/0033-cross-host-meta-methodology-architecture.md))

- [ ] **前置主线 · 人机双上下文分治第一批热修（在赴双宿主实战前完成）**:按 [L1 契约](harness/design/human-context-ergonomics/L1-contract-human-context-ergonomics.md)落实总览分家(`.md` 快速入门/`.html` 全覆盖直跳字典)、`audit-check` 五项指纹保鲜、状态投影白话化、全局入口四意图纠偏提示与全仓四意图统一 → 核验:统一门禁全绿、全局入口 diff 经人确认后随即携 `Antigravity` + `ZCode` 进真实仓跑批次 4
- [ ] **批次 3 · 双层确定性门禁落地**:① 全工具通用 `git hooks`(`pre-commit` / `pre-push` 调用 `scripts/gate.py check`)并把一键安装指引并入 `host-bootstrap`;② 支持原生 Agent Hooks 宿主的可选增强模板(会话中途拦截 `--no-verify`、禁区写入与收口提醒) → 核验:至少在 2 个不同宿主下实测 git hooks 拦截生效且无原生 hooks 宿主平滑降级
- [ ] **批次 4 · 对象层补位与真实代码仓跨宿主实战(关闭 [OD-2](harness/OPEN-DECISIONS.md))**:① 补「棕地源码反提」前置步骤并入既有接入流程;② 为 `long-running-agent` 补齐最小客观验证证据条款(真实构建/测试命令与退出码记录、禁改断言凑通过);③ 选一个真实业务代码仓在 ≥2 个宿主跑通完整闭环 → 核验:真实代码仓多宿主实战报告落盘并推进 `OD-2` 收口

## 二、近期观察与自验窗口(dogfood / 试点回评)

- [ ] **掌控视图 v3 双格式失忆与掌控感验证([ADR-0034](harness/adr/0034-dual-modality-info-architecture-and-overview-v3.md))**:隔 ≥3 天只读 `PROJECT-OVERVIEW.md` 或 `PROJECT-OVERVIEW.html`,≤15 分钟回答当前主线、关键决策定位与下一步第一动作 → 核验:人判通过并回写 `skills/proj-overview/DESIGN.md`
- [ ] **全局写作语言规范自验(`global-agents-language` 验收 6)**:下次任一 skill 产出问卷、层文件或处理报告按可读性三规则自检后交付 → 核验:报告含质量信号计数且未触发用户「说人话」重写信号
- [ ] **问卷分段排版与预勾设防观察([OD-14](harness/OPEN-DECISIONS.md))**:下次 `design-Q` 主清单改分段形态采集反馈;若下波再现零取消则强制关闭预勾对照一轮,`retro-Q` 累计 3 次复盘后强制重评预勾 → 核验:下次问卷处理报告与第 3 次复盘节点
- [ ] **下放可控性与待放权候选评估([OD-23](harness/OPEN-DECISIONS.md))**:观察 `delegation.md` 升级问人率与误判收回记录;下次 `retro-Q` 评估将「`long-running` 治理收尾固定项」转入白名单 → 核验:运行满 3 次或 30 天复盘窗口
- [ ] **沉淀草稿与 EARS 验收句式试写(`external-benchmark` #B2 / #B7)**:下次处理报告试附 `ADR/OD/CONTEXT` 变更草稿;下次 `L0` 验收标准试写 `WHEN/IF/THEN` 句式 → 核验:下次 `design-Q` 会话回评

## 三、中长期积压候选(按需立项,不阻塞主线)

- [ ] **推进受挫三字段实测与验证卡补齐([OD-20](harness/OPEN-DECISIONS.md))**:下次复盘按「重构/缝补深度 + 四选一粗归因 + 可选耗时」采集返工事件,并择机同步哲学 `MC-01`–`MC-04` 验证卡证据 → 核验:首份含三字段采集的 `retro` 文档落盘
- [ ] **开源发布配套与传播准备([OD-3](harness/OPEN-DECISIONS.md) / [OD-6](harness/OPEN-DECISIONS.md))**:补 `CONTRIBUTING.md` 与含「哪部分难懂」反馈项的 Issue 模板;确认 git author 隐私止血策略;稳定后提交 awesome 清单收录 → 核验:公开发布门检查时
- [ ] **存量术语、旧设计套与断言精修**:执行领域术语与元词汇全面审计(B 方案)及对外件术语首现括注补齐;存量旧三件设计套按需迁 `LN` 制;评估将 `OD` 状态字段与 `ADR` 链接存活检查并入 `gate.py` → 核验:单独发起专项清理批时
