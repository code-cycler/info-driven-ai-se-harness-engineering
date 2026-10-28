# ADR-0027: 统一状态模型与投影单向化(project-state-machine)

- 状态:accepted(2026-10-22,project-state-machine design-Q L1-W01 Q6-A 人裁决)
- 决策日期:2026-10-22

## 背景

「skill 家族计数 + 项目主线状态」类事实在五处双写(CLAUDE.md 状态节与 skill 家族节、TODO 头部、philosophy_v7 计数句、practical_v1、README),skill-audit 41 条发现中 ≥7 条由双写漂移产生(OD-30);会话尾巴类发现 ≥5 条(OD-31);全部状态落盘依赖 agent「记得写」,机器防线(audit-check.py)仅覆盖计数子集。[ADR-0016](0016-method-claim-assurance-contract.md) 决策 3 明确「不在哲学中建立统一状态机或恢复 API,具体状态交给 skill / 实操层」——本 ADR 行使该预留空间,在 skill / 实操层建立统一状态机。

## 决策

1. **项目状态机为项目状态事实的唯一权威**:AI 读事实源 = `harness/state/state.json`(机读主档);机械状态(改没改 / 何时 / 归属)从 git 元数据派生,不入档;状态机只记 git 给不了的语义状态(角色 / 生命周期 / 新鲜度三维)。
2. **现有状态文件保留为载体 / 投影,不合并**:TODO / CHANGELOG / STATUS-LOG / PROJECT-OVERVIEW / feature_list 的既有治理语义(ADR-0024 / ADR-0026)全部保持;投影**单向**:状态机 → 载体,派生区以 HTML 注释围栏(`<!-- psm:begin -->` / `<!-- psm:end -->`)显式标注,围栏内手改 = 断言失败,围栏外人写区不碰。
3. **主线唯一权威从 TODO 头部升级为状态机**:TODO 头部(当前状态一行 + 下一步主线)转为投影区。
4. **首期写入面最小化**:写入投影首期仅 TODO 头部 + CLAUDE.md 仓库状态节两处;README 计数 / philosophy·practical 计数句 / PROJECT-OVERVIEW 三处首期只做读侧断言,canonical 写入(单向门级风险)随 dogfood 分批扩容。
5. **全文件强制记录(AI 读状态),漏记后果分级**:核心状态文件(TODO / CHANGELOG / STATUS-LOG / feature_list)漏记 = 阻断;其余文件漏记 = 提醒 + 子代理批量补录——分级的是漏记后果(执行层),记录义务是全文件强制。
6. **漂移修复两分法**:文件-文件漂移(载体 vs 状态机)→ 状态机权威自动修载体围栏区,留痕;文件-现实漂移(状态机 vs 实际)→ ADR-0016「疑似失效 → 暂停采用 → 人裁决」。

## 替代方案(被否决)

- **合并现有状态文件为单一状态文件**:推翻 ADR-0024(治理历史分离)与 ADR-0026(只读派生),丢失各载体既有读者群与治理语义;「模型统一 + 载体保留 + 写入单向化」以更小代价拿到单源化收益(L1-W00#5 高 stakes 人确认)。
- **维持五处双写 + audit-check 机器断言(OD-30 占位方案)**:断言只拦计数子标,漂移持续生产;本 ADR 为其升级替换,OD-30 随设计落地收口。
- **在哲学 canonical 中建状态机**:ADR-0016 已否决(实现细节过多);哲学保留方法级最小状态协议。

## 后果

- (+) 单源化直接对治 OD-30(五处双写)与 OD-31(会话尾巴):断言①④ 阻断级 + Stop hook / DoD 三问收口闸。
- (+) 状态记录从「各自独立设计 + 自觉维护」转为「单一模型 + 多载体投影 + 机器防线」,任意文件(含未知类型)有默认状态兜底。
- (−) 状态机自身成为新单点:漂移修复协议必须常在(两分法已定,见 L1 部署运维节);维护成本由「反形式主义 + 三维最小集 + 分级拦截」控制。
- (−) 遗忘 / 破坏式更新机制缺失为已知缺口(人脑记忆类比:可记住 / 可检索已有,缺可遗忘)——用户裁决推迟哲学级 feature,OD-29 第⑤条挂重访触发;本 ADR 范围内状态字段更新沿用既有编辑惯例(覆盖式 + git 追溯)。
- (回退预案,2026-10-22 grill-project-state-machine W01 Q3):若状态机自身失效——**触发信号**:状态机相关纠缠态漂移连续 2 次,或 P6 后断言①/④持续红且修复无效——按序回退:① 投影区内容转正(围栏内容固化为常规文本)② 围栏注释清除 ③ audit-check 计数检查段恢复(git 取回)④ CLAUDE.md 指针行删除 ⑤ 五处双写恢复手写惯例;回退期间暂停断言②接管并人工核对计数;回退事实记 STATUS-LOG。

## 关联

- 来源:[project-state-machine L0](../design/project-state-machine/L0-vision-project-state-machine.md) / [L1](../design/project-state-machine/L1-contract-project-state.md) 设计套 + [L1-W01](../questionnaires/feature-project-state-machine-L1-contract-w01.md) Q6-A。
- 相关:[ADR-0016](0016-method-claim-assurance-contract.md)(边界延伸)、[ADR-0024](0024-governance-history-split-dual-form.md) / [ADR-0026](0026-proj-overview-derived-view-route.md)(载体语义保持)、[ADR-0028](0028-project-state-skill-family-tenth.md)(执行体)、[OD-30](../../docs/OPEN-DECISIONS.md) / [OD-31](../../docs/OPEN-DECISIONS.md)(收口衔接)、[OD-29](../../docs/OPEN-DECISIONS.md) 第⑤条(遗忘推迟)。
