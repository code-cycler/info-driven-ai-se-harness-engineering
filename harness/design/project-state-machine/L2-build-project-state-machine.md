# L2-build-project-state-machine.md · project-state-machine(项目状态机)

> 导览:① 位置与职责 = 构建层(L2-build)——分几步建 / 每步做什么 / 何时算完 ② 覆盖:七阶段详细设计 + 每阶段 DoD + 依赖链(L2-W00 19/20 采纳;#19 会话预估按用户补充声明改定:「不强制限制会话数,long-running agent 由用户发起」)③ 上下游:受 [L1 契约](L1-contract-project-state.md)全节约束;验收继承 [L0 六条](L0-vision-project-state-machine.md) ④ 契约项声明:每阶段 DoD(含四门回归)= 验收硬约束;终验六门 = 全链收口门
>
> 来源:[L2 W00](../../questionnaires/feature-project-state-machine-L2-build-w00.md)(19/20 采纳 + 补充声明,2026-10-22);上游 L0/L1 已收口归档,ADR-0027/0028 在位

## 阶段拆分(依赖链 + 每阶段独立 DoD)

| 阶段 | 内容 | 依赖 | 独立 DoD 锚 |
|---|---|---|---|
| P0 | hooks 实测(销台账 2 项) | 无(独立前置) | 证据三件归档 + 差异表产出 |
| P1 | 状态机核心(自举首登记) | P0(能力探测取实测值) | 本 feature 工件可 query |
| P2 | state-check.py 四断言 | P1(schema) | 自测用例全绿 + exit code 语义 |
| P3 | 投影写入两处 | P1(投影协议) | 围栏落地 + git diff 证据 |
| P4 | skill 集成修订五件 | P1–P3(接口定型) | sync-check 0 + 引擎零改动 |
| P5 | skill 本体 + 家族 9→10 联动 | P4(修订定稿) | 五处计数 10 一致 + i18n 0 |
| P6 | dogfood 收口 | P1–P5 全部 | 自举复原 + 六门全绿 |

```mermaid
flowchart TD
    P0["P0 hooks 实测"] --> P1["P1 状态机核心<br/>(自举首登记)"]
    P1 --> P2["P2 state-check.py"]
    P1 --> P3["P3 投影写入两处"]
    P2 --> P4["P4 skill 集成修订"]
    P3 --> P4
    P4 --> P5["P5 本体 + 家族联动"]
    P5 --> P6["P6 dogfood 收口"]
```

依赖链说明:P0 独立前置;P2 与 P3 同依赖 P1 可并行,默认单线程串行(仓库惯例);每阶段收口跑四门(脱敏 / sync-check / i18n-check / harness-check)全绿才进下一阶段(「不破坏现有功能」回归,承 designq-digital-levels 先例)。

## 详细设计(按阶段)

### P0 · hooks 实测(销台账)

1. **ZCode `Stop` 最小实配**:项目级 `.zcode/config.json` 配 `hooks.enabled: true` + `Stop` 事件挂 echo 脚本(写入临时文件);先手动喂样例输入验证脚本链路,再于会话结束观察真实触发与 ZCode 日志(outcome / duration / 错误流)。
2. **Claude Code 事件集核对**:读 `~/.claude/settings.json` 现配 hooks + 官方文档,产出与 ZCode 七事件的差异表(关注 SessionEnd / SubagentStop 等 ZCode 不支持项)。
3. **sync-check 路径核对**(grill W01 Q8):核对 skills-sync-check.py 全局侧锚定(`~/.claude/skills/`)vs 实际环境(本机实证 `~/.zcode/skills/`),失配则 P5 前修正脚本(路径探测 / 双路径兼容)——否则 P5「sync-check 0」为假绿。
4. **SessionStart 断言选装可行性**(选装项,grill W01 Q5):有 hook 宿主评估会话开始断言①速查(缩短 stale 投影污染窗口);无 hook 环境不装(L1 投影自声明行兜底)。
5. **证据归档**:命令、输出、最小脚本三件 → 本设计套目录 `p0-hooks-evidence.md`;台账 pending 2 项销项(实测结果无论成败均销,失败走回退)。
6. **失败回退**(W00#2):Stop 实配不触发 / 不能阻断 → hook 轨降级,DoD 三问转主线(能力探测矩阵同步更新),L1 契约设计不返工。
- **DoD**:证据三件归档 + 差异表在位 + 台账 2 项销项 + 四门绿。

### P1 · 状态机核心(自举首登记)

1. 建 `harness/state/state.json`(四顶层 + 键序稳定,L1 契约)+ `state.md` 人读派生(覆盖式生成)。
2. **自举首登记**(W00#3):首批实体 = 本 feature 自身产物——L0/L1/L2 层文件、ADR-0027/0028、四份归档问卷、TODO 块、CONTEXT 修订处;状态树首个节点 = `project-state-machine`(fork,进行中)。
3. role 推断规则表(人可改):`docs/methodology/` → 方法论 canonical;`harness/design/` → 设计套;`harness/questionnaires/` → 问卷;`skills/` → 代码;`scripts/` → 脚本;`en/` → 镜像;`*archive*` / `waste/` → 归档;根状态五件(TODO / CHANGELOG / STATUS-LOG / PROJECT-OVERVIEW / .claude/feature_list.json)→ 核心状态;其余 → 其他(默认)。
4. 实现载体 = 被动数据 + 规格 + 工具脚本(W00#4):不起常驻进程、不做 API 服务;操作纪律在 skill 规格层,校验 / 派生 / 批量回填为 python 脚本(随 P2/P5 落地)。
- **DoD**:state.json 四顶层结构 + 键序正确(可脚本断言)+ 本 feature 全部工件 query 可得 + state.md 派生一次 + 四门绿。

### P2 · state-check.py 四断言

1. 四断言实现(承 L1 断言判据表):① 派生区一致性(阻断)② 家族计数单源·读侧(提醒)③ 会话改动登记率(提醒)④ feature_list ↔ 树映射(阻断)。
2. exit code 语义:`0` 全过 / `1` 提醒级发现 / `2` 阻断级发现;单命令 `python3 scripts/state-check.py` 可跑。
3. 自测用例集 T1–Tn:每断言 ≥1 正 ≥1 反用例,自测全绿(i18n-check T1–T7 先例)。
4. **audit 职责迁移同批**(W00#7):断言②落地批内删除 audit-check.py 对应计数检查段;两脚本头部注记「职责迁移:计数单源断言 → state-check(ADR-0027,日期)」;audit 其余检查不破坏。**实现期对齐注记(2026-10-28 P2)**:按 [L1 契约](L1-contract-project-state.md)断言②接管语义(grill R6b 修订,后出且为上游):audit 计数段(skills/ 实数)**并行兜底至 P6 删除**,P2 批内不删——P2–P6 期间状态机未全量(实体渐进登记),需 audit 实数段继续保绿;P6 batch-scan 全量后删除该段,断言②升为唯一计数断言。两脚本头部迁移注记照加。
- **DoD**:四断言自测全绿 + exit code 实证 + audit 迁移 diff + 四门绿。

### P3 · 投影写入两处

1. 围栏落地:TODO 头部(当前状态一行 + 下一步主线)与 CLAUDE.md 仓库状态节加 `<!-- psm:begin -->` / `<!-- psm:end -->` 围栏 + 首次投影写入。
2. 证据:写前后 git diff 归档(本设计套目录或 P3 小节内链)。
3. 人读性回归(手动检查项):TODO 头部元信息块语义不变;CLAUDE 状态节可读性不降。
- **DoD**:两处围栏在位 + 首次投影成功 + diff 证据 + 人读性手动检查通过 + 四门绿。

### P4 · skill 集成修订五件(引擎不动)

1. design-Q SKILL 第 4 步「处理与落盘」尾部加「状态机更新」子步(本波产物登记 + 层闸门 = 树节点状态更新)。
2. long-running SKILL 阶段收口同步树节点;retro-Q SKILL action items 同步;doctor-harness SKILL 治理历史三件写入 + 归档 / 迁移触发批量更新。
3. proj-overview SKILL:状态快照源 TODO 头部 → 状态机(生成时取数);**同批 [ADR-0026](../../adr/0026-proj-overview-derived-view-route.md) 加修订注记**(快照源变更属其路线本体,遵循其修订注记惯例;grill W01 Q7)。
4. **引擎文件零改动**(W00#11):只动各 SKILL.md 主流程,QUESTIONNAIRE-FORMAT / PROCESSING-RULES 等引擎副本不碰(防 OD-8 四副本扩散);全部双侧同步。
5. **HARNESS-RULES 布局类目增补(P1 前置执行,grill W01 Q9)**:doctor-harness 治理增补 `harness/state/` 类目(第六节落点 + harness-check 口径)——不补则 P1 建目录属越规开工;治理批注随 P5 收口。
- **DoD**:五件修订在位 + 双侧同步 + sync-check 0 + 引擎文件 git diff 为空 + 四门绿。

### P5 · project-state 本体 + 家族 9→10 联动(高 stakes,单批一次收口)

1. 本体:SKILL.md(横切基础设施型,触发词「状态机更新 / 状态回填 / 状态漂移」;铁律:AI 不替人决策、只记录与断言、围栏外不碰)+ DESIGN.md + CHANGELOG(项目侧)+ FORK-NOTES(双侧);全局侧分发洁净同步。
2. 家族联动清单(单批):CLAUDE.md 两节(skill 家族节 + 落盘速查表行)/ philosophy_v7 计数句 / practical_v1 执行体计数 + §8.3 表 / README 结构树与计数 / 方法论 §3.3.1 路由表 / CLAUDE 协作 mermaid 图加节点 / en 镜像(SKILL 回译 + TRANSLATABLE 扩容)。
- **DoD**:五处计数「10」全一致 + sync-check 0 + i18n-check 0 + 脱敏 0 + harness-check 0(联动面 = F051 十处规模先例,防 9/10 并存漂移窗口)。

### P6 · dogfood 收口

1. **自举验收**:本 feature 全程工件(三层设计套 / 两 ADR / 四问卷 / TODO 块 / 状态树节点 fork→merge 完整轨迹)在状态机中 query 可复原;断言①④全绿。
2. **OD 回写**:OD-30 / OD-31 状态 open → 已决(被 project-state-machine 吸收,链接 ADR-0027);OD-29 保持 open(第⑤条遗忘重访触发在位)。
3. **治理收尾固定项**:根 CHANGELOG 中英双落 + STATUS-LOG 一条 + skill CHANGELOG + PROJECT-OVERVIEW 重生成(首次从状态机取数)。
4. **终验六门**:脱敏 0 / sync-check 0 / i18n-check 0 / harness-check exit=0 / audit-check 无迁移残留 / state-check 0 阻断。
- **DoD**:六门全绿 + 自举复原演示 + OD 回写完成。

## 接口规格

- `state-check.py`:无参数全跑;stdout 分级列出四断言发现(阻断 / 提醒);exit `0/1/2`(见 P2);`--help` 自述断言清单。
- 原语操作(实体组 / 树组)与主档 schema:规格在 [L1 契约](L1-contract-project-state.md)(引用不重复);P1 落地时以 L1 为唯一规格源。

## 依赖与预估(W00#18/#20 + 补充声明定稿)

- 依赖链见阶段表与 mermaid;每阶段四门回归,全绿进下一阶段。
- **会话节奏(补充声明定稿,2026-10-22)**:不强制限制会话数,阶段自然推进;**long-running agent 由用户发起**,feature_list 条目于发起时创建(P0–P6 全程或按需分段承载)。
