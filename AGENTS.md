# AGENTS.md

本文件是**本仓库唯一通用治理主锚 + 入口路由**(面向 Claude Code / ZCode / Codex / Antigravity 及一切 AI 编码工具;项目根 [CLAUDE.md](./CLAUDE.md) 已收敛为 `@AGENTS.md` 极薄指针)。

## 启动顺序

1. 读本文件(仓库定位 / 规范优先级 / 关键文档导航 / 决策点协议 / 编辑铁律)
2. 按下方「关键文档导航」选读本次改动相关文档
3. 文档冲突时按下方「规范优先级」节裁决(方法论主张 > ADR > CONTEXT > skill 规格 > 实操)

## 仓库定位

`info-driven-ai-se-harness-engineering` 是一套面向**个人开发者**的 **AI native 开发方法论 + 可直接运行的跨宿主 skill 执行体**。没有应用层编译构建链——仓库内容全部是 Markdown 文档 + 跨宿主 skill 配置 + 纯标准库 Python 治理与校验脚本。

两大支柱(相乘,缺一为零,完整立论见 [methodology_v5.md](docs/methodology/methodology_v5.md)):
1. **以信息为核心** —— 信息流转;瓶颈在有效上下文的质与量 + 对抗 AI 在信息真空中的幻觉式自作主张决策。
2. **驾驭工程 = AI × 软件工程** —— AI 是加速器,工程纪律是骨架(v4 补机制层:「无护栏 → AI 产出悄悄劣化」)。

## 规范优先级

文档冲突时按此裁决(**唯一权威处**,不复制到其他文件;冲突必显式说明,不静默选择):

> **方法论主张(方法论 + 哲学文件,canonical)> ADR > CONTEXT 术语 > skill 规格(SKILL.md + DESIGN.md 同层)> 实操文件**

协调注:ADR 中的术语定义以 CONTEXT 为准——ADR 记决策(含历史措辞),CONTEXT 记活术语。

## 关键文档导航

- 方法论三块(ADR-0007):[methodology_v5.md](docs/methodology/methodology_v5.md)(怎么做,canonical)+ [philosophy_v7.md](docs/methodology/philosophy_v7.md)(为什么,canonical;v7 连续章节、历史编号兼容与双文件交叉治理)+ [practical_v1.md](docs/methodology/practical_v1.md)(怎么用,非 canonical 轻量修订);[methodology_v3/v2](docs/methodology/archive/) 与 [philosophy_v4/v5/v6](docs/methodology/archive/) 为历史母本。
- [harness/CONTEXT.md](harness/CONTEXT.md) —— 纯术语表(双支柱 / 第一支柱术语分层 / 术语治理 / **项目学科地图 + AI 黑盒(v7 第四学科视角锚点)** / Grill 家族 / skill 家族)。
- [harness/OPEN-DECISIONS.md](harness/OPEN-DECISIONS.md) —— 活体待决与观察项([已收口归档](harness/OPEN-DECISIONS-ARCHIVE.md),豁免 i18n)。改"已决"事项前先查这里与 `harness/adr/`。
- [harness/adr/](harness/adr/) —— ADR-0001 source of truth / 0002 License / 0003 发布形态 / 0007 三块拆分 / 0008–0010 v4 落地 / 0011 硬编码 harness / 0012–0013 doctor-harness 分层 / **0014 学科挂接分层策略 / 0015 去黑盒第四学科视角独立锚点(v5) / 0033 跨工具元方法架构 / 0034 双模架构与总览 v3 / 0035 四认知护栏与四自然意图 / 0036 治理瘦身统一门禁与引擎围栏**。
- [harness/design/](harness/design/) 与 [harness/questionnaires/](harness/questionnaires/) —— **AI 流程产物**(设计文档套 / 归档问卷),与项目文件 docs/ 物理分离(三区模型)。
- 工具命令(核心校验):总入口 `python3 scripts/gate.py check`(一键跑完 8 项汇总门禁);分项如下:① 脱敏检查 `python3 scripts/desensitize.py .`(扫描 `*.md` 与 `*.html`,发布前 DoD 要求 0 命中;映射表本地 gitignored;push 前三道门 = 脚本 0 命中 + 语义人审 + 脱敏报告,见 [OD-1](harness/OPEN-DECISIONS.md);**不要在 .md 中复述映射表里的真实名**);② skill N 侧同步检查 `python3 scripts/skills-sync-check.py`(改任一侧 skill 后提交前跑,0 违规才提交;推送用 `python3 scripts/gate.py sync-skills --from-repo`,check-only 不选边,见铁律 8);③ i18n 英文镜像漂移检查 `python3 scripts/i18n-check.py`(范围收口为对外文档 + `en/README`/`en/CHANGELOG`/`en/skills/*/SKILL.md`,内部引擎/待决已退役至 `waste/en/`——见 [ADR-0025](harness/adr/0025-english-mirror-drift-governance-integration.md) 与 [ADR-0036](harness/adr/0036-governance-slimming-gate-and-engine-fences.md))。

## 双 License(编辑前必须知道分区)

| 区域 | License | 文件 |
|---|---|---|
| 方法论文字 | **CC-BY 4.0** | [docs/methodology/](docs/methodology/)、[docs/LICENSE](docs/LICENSE) |
| skill 配置 / 代码 | **MIT** | [skills/](skills/)、[scripts/](scripts/)、根 [LICENSE](LICENSE) |

改文章走署名转载语义;改 skill / 脚本是 MIT 自由复用。分区不要混(ADR-0002)。

## skill 家族协作

11 个 skill 构成 **5 环节闭环 + 横切**(衔接协议详见方法论 [§4.3](docs/methodology/methodology_v5.md#43-两族-grill) 与各 SKILL.md「主流程」末尾;v5 连续化前的旧编号 §5.3 已映射至 §4.3;proj-overview 2026-09-25 入库见 [ADR-0026](harness/adr/0026-proj-overview-derived-view-route.md);project-state 2026-10-28 入库见 [ADR-0028](harness/adr/0028-project-state-skill-family-tenth.md);host-bootstrap 2026-11-02 入库见 [ADR-0030](harness/adr/0030-host-bootstrap-skill-family-eleventh.md)):

```mermaid
flowchart LR
    DQ["design-Q<br/>生成式设计"] -->|收尾提议| GQ["grill-Q<br/>对抗式压测(D1–D9)<br/>①可离线答"]
    GQ -->|压测后| DOG["dogfood<br/>产物自验(非 skill·内嵌机制,正交可插入)"]
    DOG -->|自验通过| LR["long-running<br/>跨会话实现"]
    LR --> RETRO["retro<br/>复盘"]
    RETRO -.->|新需求/经验| DQ
    DEL["delegate(横切:任意环节下放纯执行决策<br/>决策点协议入口见 AGENTS.md 主锚)"] -.-> DQ
    AQ["action-Q(横切:任意环节前轻量前奏<br/>confirm-list 细节确认)"] -.-> DQ
    GW["grill-with-docs<br/>(实现期单点深钻,一问一答,正交可任意插入<br/>含通用模式承载原 grill 场景<br/>②未成形·需即时反馈)"] -.-> DQ
    DH["doctor-harness(harness 演进治理<br/>分层/迁移/校验/留痕,横切如 delegate)"] -.-> DQ
    PO["proj-overview(人读项目掌控视图生成<br/>只读派生,横切)"] -.-> DQ
    PS["project-state(项目状态机:实体+树+投影+断言<br/>状态基础设施,横切)"] -.-> DQ
    HB["host-bootstrap(环境落地引导:落装/体检/引导<br/>横切工具型,向外;doctor 对内/PS 探测权威)"] -.-> DQ
```

**落盘路径速查**(产物均落**宿主项目** `项目根/harness/`,硬编码不配置化——方案 R 已于 2026-08-07 放弃、回归硬编码,见 [ADR-0011](harness/adr/0011-abandon-plan-r-hardcode-harness.md)):

| skill | 产物落点 |
|---|---|
| action-Q | 确认结果 → 问卷归档 `harness/questionnaires/archive/`(只移不删);ADR 三条件 → `harness/adr/`;单向门/重大风险 → `harness/OPEN-DECISIONS.md`;术语冲突 → `harness/CONTEXT.md` |
| design-Q | L0-vision / `harness/design/` LN 层文件 / `harness/adr/` / `harness/OPEN-DECISIONS.md` / `harness/CONTEXT.md`;问卷 `harness/questionnaires/<stage>-w<NN>.md` → 归档 `archive/` |
| grill-Q | 发现 → `CONTEXT`/`adr`/`OPEN-DECISIONS`;**工件修订建议只进处理报告,绝不替改工件** |
| grill-with-docs | 绑库模式:CONTEXT 词条即时更新 / `harness/adr/`(三条件)/ OPEN-DECISIONS(位置按 HARNESS-RULES 第六节);通用模式零留痕(人要求才写) |
| retro-Q | `docs/retro/<主题>_vN.md` + `TODO.md`;问卷 `harness/questionnaires/retro-<主题>-w<NN>.md` |
| long-running | `harness/feature_list.json`(passes 只能端到端测试通过才 true)+ `harness/progress.txt`(写顶部;跨宿主统一路径) |
| delegate | `<项目根>/delegation.md`(白名单·禁区·开关·defer_counters·待放权清单)+ `delegation-log.md`(追加式,只增不改) |
| doctor-harness | 组织 harness/ 区(分层/迁移/校验/留痕)+ **治理历史载体维护**(CHANGELOG/FORK-NOTES/STATUS-LOG 布局与增量记录,ADR-0024);规则权威 `skills/doctor-harness/HARNESS-RULES.md`(第九节 = 治理历史布局);校验 `skills/doctor-harness/scripts/harness-check.py` |
| proj-overview | 人读掌控双视图(认读第一入口)→ 项目根 `PROJECT-OVERVIEW.md` + `PROJECT-OVERVIEW.html`(只读派生,八段式不设人为数量上限 + 架构分层 BFS + 机制穿透 DFS + 原文锚定综合摘要;覆盖式重生成——[ADR-0026](harness/adr/0026-proj-overview-derived-view-route.md) / [ADR-0034](harness/adr/0034-dual-modality-info-architecture-and-overview-v3.md)) |
| project-state | 状态机主档 `harness/state/`(state.json 机读 + state.md 人读 + role-rules.json + state.db);投影 → TODO 头部 + 入口文档状态节(psm 围栏);断言 `skills/project-state/scripts/state-check.py`(exit 0/1/2);CRUD 原语 `skills/project-state/scripts/state-db.py`——[ADR-0028](harness/adr/0028-project-state-skill-family-tenth.md) / [ADR-0029](harness/adr/0029-sqlite-write-medium-trust-anchor.md) |

两族分流判据锚 = **认知状态三态**(① 知道·可离线 → 批量;② 未成形·需即时反馈 → 单点;③ 不知道自己不知道 → 对抗维度逼出),详见 [CONTEXT](harness/CONTEXT.md)「Grill 家族」节(2026-08-19,复压 grill-boundary-canonical-w01 Q8)。

**引擎副本与公共围栏(OD-8 + ADR-0036,编辑 skill 时必读)**:`QUESTIONNAIRE-FORMAT.md` / `PROCESSING-RULES.md` 在 4 家问卷 skill 保持自包含分发副本(遵循 ADR-0033,不抽跨目录运行时共享文件);其中完全公共段落纳入 `<!-- engine-common:<name>:begin/end -->` 命名围栏,以 `design-questionnaire` 为唯一母本,改后跑 `python3 scripts/gate.py sync-engine` 单向同步其余三家;围栏外特有段落允许有意识漂移并在对应 `DESIGN.md` 声明。

## 决策点协议(通用治理,decision-unburden F077)

会话中任意环节遇到**执行层决策点**时的统一处理入口:

1. 先查 `<项目根>/delegation.md`(存在且 frontmatter `enabled: true` 才继续;否则见第 3 句);
2. 决策类**在白名单内且状态 active** → AI 自主执行 + **立即写** `delegation-log.md`(只增不改);**白名单外或触及禁区** → 问人——AI 只有建议升级权(记账不打断,入 delegation.md「待放权清单」,自然停点经放权面板处理,见 delegate skill §3.5);
3. `delegation.md` 缺失或开关关闭 = **全部问人**(开关关是人的显式意志)。

配套:白名单/禁区/收回条件/deferred 计数器语义见 [delegation.md](./delegation.md) 与 delegate skill;与铁律 1「AI 不替人决策」的关系:白名单 = 人预先显式批准的决策类,自主执行仍在人授权框架内;判断权(产品/工程/安全/合并)与单向门清单永不下放。

**按工具选默认文件(R9 锚定)**:本协议节数据源 = host-bootstrap [HOST-MATRIX.json](skills/host-bootstrap/HOST-MATRIX.json) 的 `entry_doc` 字段(**单源**:claude-code → CLAUDE.md,zcode / codex / antigravity → AGENTS.md;本仓库主锚 = `AGENTS.md`,[CLAUDE.md](./CLAUDE.md) 为 `@AGENTS.md` 指针);新宿主走矩阵未知宿主协议(查无 → 探测 + 问人 → verified),**不新造映射**。

> EN note: Decision-point protocol — at any execution-layer decision point, check the project-root `delegation.md` first; whitelist-and-active → autonomous execution with immediate logging to delegation-log.md; outside the whitelist or touching a forbidden zone → ask the human (escalation is recorded, never interrupting). Missing file or switch off → ask for everything. Per-tool default file: single source = HOST-MATRIX entry_doc.

## 编辑本仓库的铁律

这些是方法论自身反复强调、违反即产出劣化的纪律:

1. **AI 不替人决策** —— 出题 / 验证 / 落盘是 agent 的角色;选择永远是人做的。改 skill 或文档时同理,遇到决策点问人,不自行拍板。
2. **即时沉淀,不批处理** —— 处理完即刻写文件,不攒到末尾。
3. **原始信息不丢失(分层,[ADR-0031](harness/adr/0031-iron3-information-loss-layering.md))** —— **决策与理由永不丢**(每处破坏留可回溯最小记录:台账条目 / ADR / 提交说明);**载体本体可按分对象矩阵**([L1 契约](harness/design/destructive-update/L1-contract-destructive-update.md))降级 / 折叠 / 退役——已用问卷 `archive/`(只移不删);废弃文件归 `waste/` + [台账](waste/waste.log) 留痕,不直接删除;硬遗忘及以上人显式裁决,AI 永不自主执行。
4. **先验证再写** —— 引用进文档 / 问卷的事实(尤其"代码 vs 文档"矛盾、外部依赖能否真正跑通)必须核实原文,不凭转述。
5. **文件版本命名** —— `_v1` / `_v2` 递增,禁 `final` / `new` / `copy`。
6. **不一致的设计文档比没有更危险** —— 实现与文档脱节时先更新文档。
7. **流程图统一用 mermaid**(2026-08-14 用户裁决)—— 全仓库流程 / 架构 / 协作关系图一律 mermaid 代码块,禁 ASCII 字符画图(Git 可 diff、渲染器直出);存量 ASCII 图随所在文件下次修订时替换,skills/ 双副本文件随同步窗口统一处理。
8. **skill N 侧同步**(2026-08-19 机制化;**2026-08-20 ADR-0024 语义升级:双侧常态性形态分工**;**2026-11-02 host-bootstrap F066/ADR-0030:锚点 N 化**——sync-check 矩阵驱动,锚点集 = HOST-MATRIX.json verified 宿主或 `--anchors` 覆盖)—— **规则本体**(SKILL.md/引擎文件/FORK-NOTES.md/内置 `scripts/`)N 侧(全部锚点)逐字节一致;**历史层**(CHANGELOG.md,治理历史)仅项目侧存在;**全局侧私有类**(DOGFOOD-LOG.md)仅全局侧存在。改 `skills/` 或任一全局锚侧后,提交前跑 `python3 scripts/skills-sync-check.py`(0 违规才提交;类规则 HISTORY_LAYER/GLOBAL_ONLY + 裁决例外白名单内置脚本,新增例外须改代码注明出处);脚本 check-only 只报漂移不选边,哪侧为准是语义判断、永远由人定。全局侧无版本控制(非 git)——**删除全局侧文件前必跑 diff 前置检查**(各锚侧一致才可删,不一致先抢救)。布局权威 = [HARNESS-RULES.md 第九节](skills/doctor-harness/HARNESS-RULES.md)。

## Codex 专属约束

- 发布前脱敏门:`python3 scripts/desensitize.py .` 必须 0 命中(映射表在本地 gitignored,不提交;不要在 .md 中复述映射表真实名)
- 本仓库无应用 build / test 工具链,验证以统一门禁 `python3 scripts/gate.py check`(含脱敏/预算/同步/镜像/布局/内容真实与保鲜/状态机/引擎围栏)为主

## 仓库状态

<!-- psm:begin -->
<!-- 指针:全量机器状态见 harness/state/state.json(人读见 harness/state/state.md)-->
<!-- 自声明:生成于 2026-12-11T23:03:46+08:00 · 以 state.json 为准 · 围栏内禁手改(漂移即断言失败)-->
- 当前状态:方法论双 canonical(v5/v7)+ 11 skill;cross-host 批次 1–2(F081–F090)已合入 main;完成路线 A/B/C(ADR-0034–0036)全量落地——冷热双模剥离、proj-overview v3 双视图(MD/HTML)、四认知护栏与四意图导览、gate.py 统一门禁、harness 收拢、i18n 对外收口与引擎围栏(404 实体)——历史见 harness/STATUS-LOG.md
- 下一步:cross-host-meta-methodology 解锁批次 3–4(git hooks + 双宿主 Agent Hooks 实测 + 真实代码仓跨宿主闭环推进 OD-2 收口) / proj-overview v3 双视图隔期失忆自验 / dogfood 验收 6 与形态 #B7 采集 / OD-14、OD-23 与 OD-34 观察窗口持续采集 / F073 试点挂起待 b 级实锤
<!-- psm:end -->
**历史时间线**:内部工作状态见 [harness/STATUS-LOG.md](harness/STATUS-LOG.md);对外可感知变更见 [CHANGELOG.md](CHANGELOG.md)。
**下一步主线**:见 [TODO.md](TODO.md)。

<!-- hb:begin -->
<!-- 生成于 2026-12-08T19:52:00+08:00 · 源版本 c50e13b · 围栏外内容不属于本项目,更新只动围栏内 -->
## 本项目已接入方法论 harness(落装路由)
- 治理档位: 严格
- 项目级 skills:无(仅全局档;本仓为方法论 source 仓库本身)
- 方法论正文与家族路由:[docs/methodology/](docs/methodology/)(§3.3.1 路由表)
- 落装产物:本目录 [harness/bootstrap/](harness/bootstrap/)(探测报告 / 落地清单 / 使用指引三件)
<!-- hb:end -->
