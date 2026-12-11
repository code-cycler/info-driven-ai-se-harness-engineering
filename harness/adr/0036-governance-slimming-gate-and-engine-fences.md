# ADR-0036: 仓库治理减负瘦身——统一门禁总管(gate.py)、状态收拢入 harness、i18n 聚焦对外面与问卷引擎公共围栏

- 状态:accepted(2026-12-11,grill-with-docs 路线 C 绑库深钻 Q1–Q3 人显式裁决)
- 决策日期:2026-12-11

## 背景

随治理机制逐轮累加,本仓日常迭代面临四重维护摩擦(复杂度税超过业务改动本身):

1. **多脚本碎片与手工四宿主同步**:每次提交前需逐个执行 7 条校验脚本;修改 `skills/` 后缺乏过滤历史层与全局私有层的安全单向同步工具,需手工向 4 个宿主全局目录拷贝。
2. **正则误判反噬人话写作**:[audit-check.py](../../scripts/audit-check.py) 对 `TODO.md` 行内一切 `F\d{3}` 无差别按功能追踪项匹配,曾迫使维护者为避开脚本误报而改写正常回溯文字。
3. **状态路径历史尾巴与内部高频件英文回译税**:`.claude/{feature_list.json,claude-progress.txt}`(合计约 240 KB)尚未迁入跨宿主目录 `harness/`;且内部高频工作件(`OPEN-DECISIONS.md` 与单家引擎底层细则两件)被绑在提交级 `i18n` 强阻断清单中,每次内部记账或调引擎均被迫同步改写数百行英文译本。
4. **4 套问卷引擎手工四改与复制粘贴僵尸段**:4 个问卷类 skill 独立持有 `QUESTIONNAIRE-FORMAT.md` 与 `PROCESSING-RULES.md`,既有方案靠纯人工四处比对([OD-8](../OPEN-DECISIONS.md)),且 `grill-Q` 等副本中长期残留带免责声明、从不使用的 `vision/hld/lld` 复制粘贴死条文。

## 决策

1. **建立统一门禁与同步总管 `scripts/gate.py` + 根治正则反噬**:
   - `gate.py check` 一键串联全仓门禁并输出单表汇总报告。
   - `gate.py sync-skills --from-repo` 按 [HOST-MATRIX.json](../../skills/host-bootstrap/HOST-MATRIX.json) 已验证宿主执行安全单向分发(自动排除项目侧 `HISTORY_LAYER`、保护全局侧 `GLOBAL_ONLY`,删除或覆盖异常前先做差异核验)。
   - 修正 `audit-check.py` 匹配口径:仅校验未完待办 `- [ ]` 行的显式追踪目标,忽略括号补充注记与冷回溯引用,并附带掌控视图里程碑滞后非阻断提示。
2. **状态文件全收拢入 `harness/` + `i18n` 提交门禁聚焦对外阅读面(局部修订 ADR-0025 P6 扩容)**:
   - 将 `.claude/{feature_list.json,claude-progress.txt}` 原子迁入 `harness/{feature_list.json,progress.txt}`,正式销项跨宿主路径遗留(挂账 b)。
   - `scripts/i18n-check.py` 的 `TRANSLATABLE` 收敛至纯对外阅读面(`README.md`、三篇方法论、11 份 `skills/*/SKILL.md`、`harness/CONTEXT.md`、`CHANGELOG.md`);将高频内部工作件(`harness/OPEN-DECISIONS.md` 及 `design-questionnaire` 引擎细则两件)移出提交级强阻断,对应 3 份旧 `en/` 译本按 [ADR-0031](0031-iron3-information-loss-layering.md) 硬遗忘规程移入 `waste/en/`、登记六字段 `waste.log` 并执行状态机 `retire`。
3. **4 套问卷引擎「公共围栏单源 + 清理僵尸条文」(升级 OD-8 执行机制,守护 ADR-0033 自包含分发)**:
   - 保持 4 个问卷 skill 目录各自完整持有引擎文件、100% 独立自包含分发不变。
   - 以 `design-questionnaire` 为唯一母本,用命名公共围栏(`<!-- engine-common:<name>:begin/end -->`)框定四家共用的底层解析、逃生舱、可读性与归档协议,由 `gate.py sync-engine` / `gate.py check` 单向同步与一致性校验。
   - 围栏外仅保留各 skill 真实生效的专属规则,彻底删净其余 3 家复制残留的 `vision/hld/lld` 无用僵尸段落。

## 替代方案(被否决)

- **物理合并所有校验脚本为单一巨型文件(Q1 否决)**:无法合并已封装进独立 skill 包内的通用脚本(`state-db`/`state-check`/`harness-check`),且破坏职责隔离与单测清晰度。
- **保留内部 OD 与底层引擎细则的每次提交英文强阻断(Q2 否决)**:对外部英文读者边际价值极低,却对每次中文内部治理记账施加高额同步阻力。
- **抽离跨目录共享引擎 `skills/_shared/`(Q3 否决)**:违反 [ADR-0033](0033-cross-host-meta-methodology-architecture.md) 与 `agentskills.io`「拷贝单个 skill 文件夹即可独立运行」的自包含打包契约。

## 后果

- (+) 日常收口从「7 条检查命令 + 4 次手工目录拷贝 + 内部记账强行译英文 + 4 份引擎人工对行」收敛为 `gate.py` 一键同步与校验,兑现 [ADR-0035](0035-four-epistemic-guardrails-and-intent-routing.md) 复杂度对冲原则。
- (+) 3 份旧内部 `en/` 镜像退役直接完成本仓状态机 `retire` 原语、六字段 `waste.log` 与断言⑥双向校验的首次真实闭环。
- (−) 编辑 4 家引擎的公共围栏段时应只改 `design-questionnaire` 母本并运行 `gate.py sync-engine`(直改副本公共段会被 `gate.py check` 检出提示)。

## 关联

- 来源:2026-12-11 `grill-with-docs` 路线 C 绑库深钻(Q1–Q3 人裁决)。
- 升级/局部修订:[OD-8](../OPEN-DECISIONS.md)(从纯人工四方比对升级为公共围栏机械同步)、[ADR-0025](0025-english-mirror-drift-governance-integration.md)(收缩内部高频件翻译义务)、[ADR-0033](0033-cross-host-meta-methodology-architecture.md)(兑现状态迁 `harness/` 与保持单包自包含)。
