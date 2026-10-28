# ADR-0028: 第 10 个 skill(project-state)入库与四邻边界

- 状态:accepted(2026-10-22,project-state-machine design-Q L1-W01 Q6-B 人裁决)
- 决策日期:2026-10-22

## 背景

状态机 CRUD 接口横切 9 个 skill(design-Q 处理落盘 / long-running 阶段收口 / retro action items / doctor-harness 治理历史),需要执行体承载状态模型 + CRUD + 断言 + 探测四项职责。OD-30 重访触发条件②为「下次家族规模变化(第 10 个 skill 入库 / 退役)」——本决策天然命中。备选方案(并入 doctor-harness / 纯规范文档不成 skill)经 L0-W00#15 高 stakes 深权衡后被否决。

## 决策

1. **新建家族第 10 个 skill:project-state**(横切基础设施型,同 delegate 横切位);skill 本体落 `skills/project-state/`(双侧同步,铁律 8);状态机主档落 `harness/state/`(ADR-0011 硬编码 harness 区)。
2. **职责四边界(只做四件事)**:状态模型 + CRUD + 断言 + 探测——**不做**视图渲染(proj-overview 域)、布局治理(doctor-harness 域)、执行编排(long-running 域)。
3. **四邻契约**:doctor-harness 职责不动(治理历史三件写入与归档 / 迁移触发状态批量更新);proj-overview 转只读消费方(状态快照从状态机取数,现为 TODO 头部直引,SKILL 修订随实现期);long-running 的 feature_list.json 原样兼容(阶段收口同步树节点);action-Q / grill-Q / grill-with-docs / delegate 不逐个改 SKILL(文件生命周期 + 归档事件通用覆盖)。
4. **家族 9→10 联动一次收口**(实现期):五处计数(CLAUDE.md 两节 / philosophy / practical / README)+ i18n(en 镜像)+ 双侧同步 + 实操 §8.3 表,随 skill 入库单批完成。
5. **通用性预留**:能力探测抽象(三能力位:hooks 事件集 / subagent / skill 机制)不写产品名名单——为「适配所有类 Claude 工具」feature(TODO 已立)预留接口。

## 替代方案(被否决)

- **并入 doctor-harness**:「状态记录」与「harness 布局治理」职责混淆;状态机横切 9 skill,doctor-harness 是治理工具,职责粒度不匹配。
- **纯规范文档不成 skill**:无执行体,状态维护回到「自觉 + 手动」,OD-30/31 痛点无解药。

## 后果

- (+) 职责清晰:状态事实的唯一执行体,断言与探测有明确归属。
- (−) 家族规模联动成本一次付(五处计数 + i18n + 双侧同步 + 实操表);由 OD-30 重访触发②命中提供治理窗口。
- (−) 通用性维护义务:宿主环境差异(ZCode / Claude Code / 未知宿主)随能力探测矩阵长期维护;Claude Code 事件集为未验证假设(L2 实测)。

## 关联

- 来源:[project-state-machine L0](../design/project-state-machine/L0-vision-project-state-machine.md) / [L1](../design/project-state-machine/L1-contract-project-state.md) + [L1-W01](../questionnaires/feature-project-state-machine-L1-contract-w01.md) Q6-B。
- 相关:[ADR-0027](0027-unified-state-model-projection-oneway.md)(状态模型决策)、[ADR-0011](0011-abandon-plan-r-hardcode-harness.md)(harness 硬编码)、[ADR-0023](0023-skill-md-layered-slimming.md)(skill 分层)、[OD-30](../../docs/OPEN-DECISIONS.md)(重访触发②命中)、delegate(横切先例)。
