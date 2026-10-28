---
mode: feature
wave: 0
stage: L2-build
created: 2026-10-22
status: archived
---
# 问卷 feature-project-state-machine L2-build W00 · Preview(决策默认值 yes/no 速答)

> **归档摘要(2026-10-22 处理,同日归档)**:19/20 采纳,#19(会话预估)留空按补充声明定稿(「不强制限制会话数,long-running agent 由用户发起」);落盘 → [L2-build-project-state-machine.md](../../../design/project-state-machine/L2-build-project-state-machine.md)(七阶段表 + 依赖链 mermaid + 每阶段 DoD + 接口规格);转正式题 0(L2 骨架全覆盖无新盲点);L2 层闸门同日通过;处理报告全文见文件尾部。

> **本波是 preview 预答层**(独立 wave 0):把 AI 有明确默认倾向的决策点逐条列出,人只做 yes/no 速答。
>
> **作答规则**:
>
> - **预勾选 = opt-in 开关**(opt-in 默认关):本波未启用预勾,全部 `[ ]`,人逐条作答;勾 `[x]` = 采纳默认按默认落盘
> - **取消勾选(留空)= 不采纳** → 该要点转入 W01 单独拷问
> - **单向门要点永不预勾**;本波无单向门要点,一条高 stakes 双向门要点(#12 家族联动大面积)已附推理
> - 本波**不用 🤔**;真定不了 → 取消勾选转 W01;「大体同意但要改一两处」→ 取消勾选转 W01 给自定义值
>
> 默认来源标注于〔〕;高 stakes 附一句推理。
>
> **L2 入口闸门已确认(2026-10-22)**:七阶段拆分方向确认(P0 hooks 实测 → P1 状态机核心 → P2 断言脚本 → P3 投影写入 → P4 skill 集成修订 → P5 本体 + 家族联动 → P6 dogfood 收口);上游 L0/L1 已收口归档,ADR-0027/0028 在位;台账 pending 2 项(ZCode Stop 实配 / Claude Code 事件集)编入 P0。

## 决策默认值清单

### P0 · hooks 实测(销台账)

- [X] **1 P0 范围与 DoD**:两项实测——① ZCode `Stop` 最小 hook 实配(项目级 `.zcode/config.json` + echo 脚本;手动喂样例输入验证脚本链路 + 下次会话结束观察真实触发与日志);② Claude Code hooks 事件集核对(读 `~/.claude/settings.json` 现配 + 官方文档,产出与 ZCode 七事件的差异表);DoD = 命令、输出、最小脚本三件证据归档进本设计套目录,台账 2 项销项〔L1-W00#14 + L0 闸门裁决〕
- [X] **2 P0 失败回退**:Stop 实配失败(不触发 / 不能阻断)→ hook 轨降级,DoD 三问转主线(能力探测矩阵同步更新),L1 契约设计不变——「hook 是增强不是依赖」兜底条款生效,不返工设计〔L0-W00#20 + W01-Q6 降级矩阵〕

### P1 · 状态机核心

- [X] **3 自举首登记**:state.json 的首次初始化 = 本 feature 自身产物登记(L0 / L1 / L2 层文件、ADR-0027/0028、四份归档问卷、TODO 块、CONTEXT 两处)——吃自己狗粮作为首个案例,P1 DoD 即含「本 feature 工件可 query 到」〔L0 验收② 自举 dogfood〕
- [X] **4 实现载体 = 被动数据 + 规格,无服务**:状态机 = state.json(数据)+ skill 规格约束(操作纪律)+ 工具脚本(校验 / 派生 / 批量回填),**不起常驻进程、不做 API 服务**——repo 无工具链,一切以 md/json + python 脚本承载〔仓库定位(无 build/test 工具链)〕
- [X] **5 存量回填判据 = 规则表**:首期 role 推断规则表(路径前缀 → role:docs/methodology/ → 方法论 canonical;harness/design/ → 设计套;harness/questionnaires/ → 问卷;skills/ → 代码;scripts/ → 脚本;en/ → 镜像;archive / waste → 归档;根状态五件 → 核心状态;其余 → 其他默认),规则表进 L2 正文,人可改〔L1#3「其他」兜底 + doctor-harness 第八节先例〕

### P2 · 断言脚本

- [X] **6 state-check.py DoD**:四断言全实现 + exit code 语义(0 全过 / 1 有提醒级发现 / 2 有阻断级发现)+ 自测用例集 T1–Tn 全绿(每断言至少 1 正 1 反用例,i18n-check T1–T7 先例)+ `python3 scripts/state-check.py` 单命令可跑〔L1#断言判据 + W01-Q5〕
- [X] **7 audit 职责迁移同批**:断言②落地批内从 audit-check.py 删除对应计数检查段 + 两脚本头部注记「职责迁移:计数单源断言 → state-check(ADR-0027,日期)」;迁移前后 audit 其余检查不破坏〔W01-Q5〕

### P3 · 投影写入

- [X] **8 围栏落地**:TODO 头部(当前状态一行 + 下一步主线)与 CLAUDE.md 仓库状态节两处加围栏注释 + 首次投影写入;写前后对照(git diff)归档为 P3 证据〔L1#投影协议〕
- [X] **9 人读性回归**:围栏写入不得破坏两文件人读结构(TODO 头部元信息块语义不变、CLAUDE 状态节可读性不降)——DoD 含手动检查项〔proj-overview 文风先例 + L0 受众约束〕

### P4 · skill 集成修订

- [X] **10 修订清单五件**:design-Q SKILL 第 4 步加「状态机更新」子步 / long-running SKILL 阶段收口同步 / retro-Q SKILL action items 同步 / doctor-harness SKILL 三件写入与归档迁移触发 / proj-overview SKILL 快照源改状态机;全部双侧同步,sync-check 0 违规〔L1#CRUD 集成点表〕
- [X] **11 引擎文件不动**:修订只进各 SKILL.md 主流程,不动 QUESTIONNAIRE-FORMAT / PROCESSING-RULES 等引擎副本——状态机子步是流程步骤不是问卷格式规则,防 OD-8 四副本同步扩散〔OD-8 / ADR-0023〕

### P5 · skill 本体 + 家族联动(高 stakes)

- [X] **12 联动一次收口清单**——高 stakes:project-state 本体(SKILL.md + DESIGN.md + CHANGELOG 项目侧 + FORK-NOTES 双侧)+ 全局侧分发洁净同步 + 家族 9→10 五处计数(CLAUDE.md 两节 / philosophy_v7 计数句 / practical_v1 + §8.3 表 / README)+ 实操文件同步 + 方法论 §3.3.1 路由表 + CLAUDE 协作 mermaid 图加节点——推理:联动面 = F051 十处先例的规模,单批一次收口防半途状态(计数 9/10 并存是最易漂移窗口);双侧同步 + sync-check 0 + i18n(en 镜像 SKILL 回译 + TRANSLATABLE 扩容)同批;估计本阶段单独占一个工作会话〔ADR-0028 决策 4 + F051 先例〕
- [X] **13 SKILL.md 形态**:横切基础设施型措辞对齐 delegate 先例(frontmatter description 含触发词「状态机更新」「状态回填」「状态漂移」等);铁律含「AI 不替人决策(状态机只记录与断言)」「围栏外不碰」〔delegate 横切先例 + L0 负表〕

### P6 · dogfood 收口

- [X] **14 自举验收**:本 feature 全程工件(设计套三层 / 两 ADR / 四问卷 / TODO 块 / 状态树节点 project-state-machine 从 fork→merge 完整轨迹)在状态机中可 query 复原;断言①④全绿〔L0 验收②〕
- [X] **15 OD-30/31 回写收口**:两条 OD 状态 open → 已决(被 project-state-machine 吸收),回写收口事实与 ADR-0027 链接;OD-29 保持 open(第⑤条重访触发在位)〔L0 验收⑤〕
- [X] **16 治理收尾固定项**:根 CHANGELOG 中英双落 + STATUS-LOG 一条 + skill CHANGELOG + PROJECT-OVERVIEW 重生成(快照源已切换,首次从状态机取数)〔long-running 治理收尾先例 + L1#proj-overview 转消费方〕
- [X] **17 终验门**:六门全绿——脱敏 0 / sync-check 0 / i18n-check 0 / harness-check exit=0 / audit-check 无迁移残留 / state-check 0 阻断〔仓库四门 + 新两门〕

### 依赖与预估

- [X] **18 依赖链**:P0 独立前置 → P1 → P2(需 P1 schema)→ P3(需 P1 投影协议)→ P4(需 P1–P3 接口定型)→ P5(需 P4 修订定稿后联动)→ P6(收口);P2 与 P3 可并行(同依赖 P1),默认单线程串行(仓库惯例)〔闸门七阶段确认〕
- [ ] **19 预估**:3 个工作会话——会话 1 = P0 + P1;会话 2 = P2 + P3 + P4;会话 3 = P5 + P6(long-running 承载,feature_list 建条目)〔long-running 先例〕
- [X] **20 跨阶段回归**:每阶段 DoD 必含「不破坏现有功能」——四门(脱敏 / sync / i18n / harness-check)每阶段收口跑一遍,全绿才进下一阶段〔SKILL feature 裁剪·L2 不裁剪 + designq-digital-levels 先例〕

## 补充声明

<任何想补充的话:阶段增删、DoD 调整、预估修正……没有就留空。agent 处理时必读>不强制限制会话数，long running agent我来发起，当前会话上下文已足够长

---

## 处理报告 · L2-build W00(2026-10-22,归档前追加全文)

- **落盘**:19 条采纳项 → 新建 `harness/design/project-state-machine/L2-build-project-state-machine.md`(阶段拆分表 + 依赖链 mermaid / 每阶段详细设计与 DoD / 接口规格 / 依赖与预估);#19 按补充声明定稿(不强制会话数,long-running 用户发起,feature_list 条目发起时创建),不转 W01(方向已明确,防重问)。
- **新增 / 更新文件**:L2 文档(新建,设计套三层齐)/ TODO.md(L2 条目)。
- **异常**:无。**逃生舱**:无。
- **preview 统计**:勾选采纳 19 / 留空不采纳 1(#19,补充声明已定向)/ 转正式题 0。全采纳率 95%——连续全采纳链本波断开,疲劳顺勾提示解除。
- **未验证假设台账**:pending 2(ZCode Stop hook 实配 / Claude Code 事件集)→ P0 实测销项任务,证据归档即销。
- **本阶段覆盖度**:L2 骨架五必含全覆盖(阶段拆分 / 详细设计 / 接口规格 / 每阶段 DoD / 依赖与预估);动态盲点 0。
- **层闸门(2026-10-22,AskUserQuestion)**:覆盖清单出示 → 「无补充,过闸门」;design-Q 三层全链收口,进入单次收尾面板。
