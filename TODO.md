# TODO · 当前待办与观察清单(热入口)

> 人读与 AI 热加载入口([ADR-0034](harness/adr/0034-dual-modality-info-architecture-and-overview-v3.md)):仅保留**未完待办 `- [ ]`** 与近期观察项。
> 历史已完成批次与详细验收流水已全量滚动归档至冷台账 [harness/STATUS-LOG.md](harness/STATUS-LOG.md);未决风险见 [harness/OPEN-DECISIONS.md](harness/OPEN-DECISIONS.md)。
> 维护纪律:① 带时间窗的验收项超窗 >30 天标注超窗天数并降级记入 `OPEN-DECISIONS.md`;② 阶段/批次收口后即刻将 `- [x]` 明细迁入 `harness/STATUS-LOG.md`,保持本文件一屏可读。

<!-- psm:begin -->
<!-- 指针:全量机器状态见 harness/state/state.json(人读见 harness/state/state.md)-->
<!-- 自声明:生成于 2026-12-18T01:51:00+08:00 · 以 state.json 为准 · 围栏内禁手改(漂移即断言失败)-->
- 当前状态:完成跨工具批次4前半段（Antigravity 本仓闭环实测与全绿门禁），待外部真仓多宿主实战
- 下一步:完成人工逐行审阅并推送至远端，随后携 Antigravity 与 ZCode 进入真实多模块业务代码仓，完成批次4后半段多宿主闭环实测与双层钩子实跑
<!-- psm:end -->

## 一、当前主线 · 跨工具元方法架构收官([跨宿主元方法决策](harness/adr/0033-cross-host-meta-methodology-architecture.md))

- [x] **前置主线 · 人机双上下文分治第一批热修（在赴双宿主实战前完成）**:按[第一批实现契约](harness/design/human-context-ergonomics/L1-contract-human-context-ergonomics.md)落实总览分家(`.md` 快速入门 / `.html` 全覆盖项目字典)、五项明文指纹保鲜、状态投影白话化、全局入口四意图纠偏提示与全仓四意图统一 → 核验:统一门禁全绿、全局入口改动经人审阅确认后携 `Antigravity` 与 `ZCode` 进真实仓跑批次 4
- [ ] **批次 3 · 双层确定性门禁落地**:① 全工具通用 `git hooks`(`pre-commit` / `pre-push` 调用 `scripts/gate.py check`)并把一键安装指引并入 `host-bootstrap`;② 支持原生 Agent Hooks 宿主的可选增强模板(会话中途拦截 `--no-verify`、禁区写入与收口提醒) → 核验:至少在 2 个不同宿主下实测 git hooks 拦截生效且无原生 hooks 宿主平滑降级
- [ ] **批次 4 · 对象层补位与真实代码仓跨宿主实战([收口跨宿主实证待决项](harness/OPEN-DECISIONS.md))**:① 补「棕地源码反提」前置步骤并入既有接入流程(本仓已完成接入与总览/复盘联动);② 为 `long-running-agent` 补齐最小客观验证证据条款与防旁路门禁(本仓已完成升级与全绿校验);③ 选一个真实业务代码仓在 ≥2 个宿主跑通完整闭环(待外部真仓实战) → 核验:真实代码仓多宿主实战报告落盘并推进跨宿主实战待决项收口

## 二、近期观察与自验窗口(自验 / 试点回评)

- [ ] **掌控视图双格式失忆与掌控感验证([总览双视图决策](harness/adr/0034-dual-modality-info-architecture-and-overview-v3.md) / [分家决策](harness/adr/0037-human-context-ergonomics-and-overview-split.md))**:隔 ≥3 天只读 `PROJECT-OVERVIEW.md` 或 `PROJECT-OVERVIEW.html`,≤15 分钟回答当前主线、关键决策定位与下一步第一动作 → 核验:人判通过并回写 `skills/proj-overview/DESIGN.md`
- [ ] **全局写作语言规范自验(全局说人话规范)**:下次任一工具产出问卷、设计层文件或处理报告按短句与术语规则自检后交付 → 核验:报告含质量信号计数且未触发用户「说人话」重写信号
- [ ] **问卷分段排版与预勾设防观察([问卷排版待决项](harness/OPEN-DECISIONS.md))**:下次设计问卷主清单改分段形态采集反馈;若下波再现零取消则强制关闭预勾对照一轮,复盘累计 3 次后强制重评预勾 → 核验:下次问卷处理报告与第 3 次复盘节点
- [ ] **下放可控性与待放权候选评估([放权可控性待决项](harness/OPEN-DECISIONS.md))**:观察授权配置中的升级问人率与误判收回记录;下次复盘评估将「跨会话实现治理收尾固定项」转入白名单 → 核验:运行满 3 次或 30 天复盘窗口
- [ ] **沉淀草稿与条件式验收句式试写(外部对标试写)**:下次处理报告试附决策/待决/术语变更草稿;下次愿景层验收标准试写条件式句式(`WHEN/IF/THEN`) → 核验:下次设计问卷会话回评

## 三、中长期积压候选(按需立项,不阻塞主线)

- [ ] **推进受挫三字段实测与验证卡补齐([返工采样待决项](harness/OPEN-DECISIONS.md))**:下次复盘按「重构或缝补深度 + 四选一粗归因 + 可选耗时」采集返工事件,并择机同步哲学四项核心验证卡证据 → 核验:首份含三字段采集的复盘文档落盘
- [ ] **开源发布配套与传播准备([开源协同](harness/OPEN-DECISIONS.md) / [传播定位待决项](harness/OPEN-DECISIONS.md))**:补 `CONTRIBUTING.md` 与含「哪部分难懂」反馈项的 Issue 模板;确认提交作者隐私止血策略;稳定后提交精选清单收录 → 核验:公开发布门检查时
- [ ] **存量术语、旧设计套与断言精修**:执行领域术语与元词汇全面审计(分期审计方案)及对外件术语首现括注补齐;存量旧三件设计套按需迁分层设计文档制;评估将待决项状态字段与决策链接存活检查并入统一门禁 → 核验:单独发起专项清理批时
