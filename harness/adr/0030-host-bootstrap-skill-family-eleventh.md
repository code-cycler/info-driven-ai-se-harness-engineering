# ADR-0030: 第 11 个 skill(host-bootstrap)入库与三邻边界

- 状态:accepted(2026-11-01,host-bootstrap design-Q L1-W00 #14 人裁决)
- 决策日期:2026-11-01
- **后续演进指针(2026-12-08,不动历史正文)**:[ADR-0033](0033-cross-host-meta-methodology-architecture.md) 与 [cross-host-meta-methodology L1](../design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) §2.3–2.4 局部修订决策 2–3——`HOST-MATRIX.json` 扩展纳入静态工具原语映射 5 键并将 `entry_doc` 拆为 `global_path`/`project_name`/`level`,全局 `hb` 围栏按 `realpath` 归组渲染(动态实效探测仍归 `project-state` 档案)。

## 背景

TODO 长期立项位「类 Claude 工具适配 feature」(用户裁决:下个 feature;本项目不再强绑定 Claude Code/ZCode),已积累三条适配实据(入口文档差异 / sync-check 单锚漂移 / hooks 事件集差异);OD-2「方法论可迁移」重访触发②「有人尝试移植」由本 feature 首次命中。L0 定稿(2026-11-01 层闸门,五信号②③⑤命中加 L2)确立三合一范围:移植(宿主能力适配)+ 落装(skills 分发 + 入口文档)+ 引导(使用指引),主受众 = 新采纳本方法论的用户。

## 决策

1. **新建家族第 11 个 skill:host-bootstrap**(横切工具型,proj-overview / project-state 同款定位,不进五环节闭环);skill 本体落 `skills/host-bootstrap/`(SKILL.md + HOST-MATRIX.json + ENTRY-TEMPLATES.md 双侧一致;DESIGN.md / CHANGELOG.md 仅项目侧,ADR-0024 双侧形态分工)。
2. **三邻边界**:host-bootstrap = 本项目**向外落地**(新环境落装/体检/适配);doctor-harness = **仓内 harness 治理**(对内,职责不动);project-state = **探测权威**(host 档案 + 三能力位 + 降级矩阵——host-bootstrap 调用不重造,不直写 state.json)。落装后各 skill 自有产物由各 skill 自产,host-bootstrap 不代产。
3. **数据非逻辑**:宿主差异以 `HOST-MATRIX.json` 种子矩阵承载(初始三条:ZCode / Claude Code / Codex),未知宿主走「探测 + 问人 → 确认后入矩阵」协议——探测/路径逻辑零产品名硬编码(L0 验收②)。
4. **sync-check 多锚改造**(grill W01-Q1 措辞修正:现状已是双路径硬编码,F053/P0):`scripts/skills-sync-check.py` 双路径硬编码 → **矩阵驱动 N 锚**(默认读矩阵,`--anchors` 可覆盖;容错三档,损坏回退+stderr 警告),check-only 不选边语义不变;铁律 8 表述「双侧」→「N 侧」。回归 DoD 进 L2(基准 = 现双路径版输出等价)。
5. **家族计数 10→11 联动一次收口**(实现期;grill W01-Q3 修正:「五处计数」实为**约七处措辞,以 L2-P2 DoD 精确 grep 清单为准**——README ×4 / CLAUDE ×1 / CONTEXT ×1 / practical ×1):CLAUDE.md 两节 / philosophy / practical / README + 方法论 §3.3.1 路由表 + CONTEXT skill 家族节(**含五词条补登记**,grill W01-Q5)+ i18n(en 镜像,SKILL.md 由 glob 自动纳入 TRANSLATABLE)+ 双侧同步,随 skill 入库单批完成(ADR-0028 同款)。
6. **入口文档操作语义单向门化**:已有内容只追加/合并不覆盖,本项目内容以 `<!-- hb:begin/end -->` 标记区注入(绝不复用 `psm:` 前缀);写全局层前强制 confirm + diff 预览 + 落地清单留痕。

## 替代方案(被否决)

- **拆「装/引导」两 skill**:落装与引导共享同一探测上下文与矩阵,拆分造成接口面翻倍;三合一单 skill 流程内聚(L0 入口闸门人裁决)。
- **并入 doctor-harness**:doctor-harness 是仓内治理工具,把「向外落地」混入会模糊其边界(与 ADR-0028 否决「并入 doctor-harness」同理)。
- **只做适配不做落装引导**(TODO 原最小范围):新采纳者(主受众)拿到 skills 却无 onboarding 载体,违补充声明「主要面向新采纳本方法论的用户」。

## 后果

- (+) OD-2 获得首个实证通道:双宿主 dogfood(ZCode 体检 + Codex 从零)是「迁移假设」的第一次真实检验,成功与失败都算证据(L0 验收⑤)。
- (+) 三条适配实据全部获得承载位:入口差异 → 矩阵 entry_doc;sync 锚 → 多锚改造;hooks 差异 → 矩阵 runner_effective 位。
- (−) 家族规模联动成本一次付(五处计数 + i18n + 双侧同步 + §3.3.1);OD-22(skill 生态位与命名路由表)重访触发③「同一职责双重权威」需在联动批自查。
- (−) 矩阵长期维护义务:宿主工具演进(如 Codex skills 路径 unverified)需 dogfood 实测销项;未知宿主条目质量依赖「问人」质量。

## 关联

- 来源:host-bootstrap [L0](../design/host-bootstrap/L0-vision-host-bootstrap.md) / [L1](../design/host-bootstrap/L1-contract-host-bootstrap.md) + [L1-W00](../questionnaires/archive/host-bootstrap/feature-host-bootstrap-L1-contract-w00.md) #14。
- 相关:[ADR-0028](0028-project-state-skill-family-tenth.md)(第 10 个 skill 先例 + 能力探测抽象预留)、[ADR-0024](0024-governance-history-split-dual-form.md)(双侧形态分工)、[ADR-0027](0027-unified-state-model-projection-oneway.md)(host 档案归属)、[OD-2](../OPEN-DECISIONS.md)(重访触发②命中)、[TODO 适配实据条](../../TODO.md)。
