# action-questionnaire · CHANGELOG

> 本 skill 治理历史(创建起源/dogfood 案例/引擎同步时间线)。追加式,只增不改;规则现值见 SKILL.md 与引擎文件,设计决策见 [DESIGN.md](./DESIGN.md),有意分叉见 [FORK-NOTES.md](./FORK-NOTES.md)。

## 2026-12-11 · 提取核实步内嵌轻量 D0 症状/手段自检(ADR-0035)

- **变更(裁决/修订)**:[SKILL.md](SKILL.md#1-提取与核实) 第 1 步补入第一性原理轻量 D0 自检——若拟执行动作仅在缝补表象症状或把手段当目标,于 `confirm-list` 首条高亮提示更本质的根因修法供人核对。
- **出处**:`grill-with-docs` 路线 B Q1 用户裁决 + [ADR-0035](../../harness/adr/0035-four-epistemic-guardrails-and-intent-routing.md)。

## 2026-12-11 · 规则 16 文风粒度同步 + 质量信号计数 + OD-14 W01+ 触发器(OD-8)

- **变更**:① `QUESTIONNAIRE-FORMAT.md` 规则 16「出题文风三规则」同步 canonical 粒度(60 字仅限中文正文段落、`en/` 豁免、表格仅「来源」列豁免 ≤2 代号、防过度拆碎与 `audit-check` 60 字提示扫描);② `SKILL.md` / `en/skills/action-questionnaire/SKILL.md` / `PROCESSING-RULES.md` 处理报告补充「出题与处理报告前自查」及 `质量信号` 计数行;③ `FORK-NOTES.md` 修正影子观察期论据并明确重议触发器(「以小波直问为主、W01+ 频率极低;首次正式产出 W01+ 文件即重议接入影子」)。
- **原因**:`global-agents-language W01` 与 `readability-engine W01` 共享修订经 `OD-8` 同步及 `Q7-D` 裁决落地。
- **出处**:`OD-14` / `OD-32` / `OD-8` / 双压测归档问卷(2026-12-11)。

## 2026-12-08 · P4b 瘦身拆 ACTION-DETAILS.md 与全文件纯度清理(cross-host P4b / F089)

- **变更(先迁后删 · ADR-0024)**:① 将 `SKILL.md`、引擎两件与 `FORK-NOTES.md` 中的历史日期(`2026-11-05`/`11-20`)、`F075` 编号、`../../` 仓外链接与工具硬编码(`AskUserQuestion`/`CLAUDE.md`)保留在本 CHANGELOG 既往条目及 DESIGN.md 后从分发文档剥离;② `SKILL.md` 压缩 `description` 并外拆 [ACTION-DETAILS.md](./ACTION-DETAILS.md)(实测前置与复用重验细则/confirm-list 样例细节),主文件完整保留铁律节、三步主流程与小波阈值/升级提醒门禁,接入 4 组抽象能力短句。
- **出处**:[L1 §2.7–§2.8](../../harness/design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) + [L2 P4b](../../harness/design/cross-host-meta-methodology/L2-build-batch1-2.md) + F089。

## 2026-11-20 · 预勾维持不随动(回评毕)+ 共享修订 + 影子观察项(questionnaire-readability,OD-14 回评)

- **变更**:①FORK-NOTES 待同步行处置——预勾**维持 opt-in 默认关、不随 design-Q 翻转**(confirm-list「AI 汇报理解、人核对」语义下预勾 = AI 自我盖章;OD-11 永久分叉边界内,W01+ 兜底正式题一并维持从简不动);②共享修订同步:FORMAT 规则 16 出题文风三规则 +「文件结构」自包含问卷原则(confirm-list 行动背景同受约束)+ PROCESSING 解析异常表两行;③影子卷机制**不接入,挂 OD-14 观察项**。
- **原因**:OD-14 正式回评——action-Q 小波直问为主、影子无载体;confirm-list 语义与预勾不相容。
- **出处**: [L0-vision](../../harness/design/questionnaire-readability/L0-vision-questionnaire-readability.md) / OD-14 回评结论段(2026-11-20)。

## 2026-11-05 · design-Q 预勾翻转暂不随动(待同步注记,decision-unburden F075)

- **变更**:FORK-NOTES 登记【待同步·暂态差异】——design-Q 预勾翻转为默认开 + 新增决策分级/置信度标注,本副本预勾规则 15 暂维持 opt-in 默认关。
- **原因**:OD-8 修订前置检查命中;差异属「应同步但延迟」——decision-unburden L0 裁决:待 design-Q 试点两 feature 数据后走 OD-8 重访同步(挂 OD-14),并在 OD-11 永久分叉边界内评估。
- **出处**: decision-unburden L0 范围「明确不做」/ feature F075 step 7

## 2026-09-27 · skill-audit 修复批(副本侧,confirm-skill-audit-fix 裁决 Q1/Q5③ + 中-9)

- **变更**:① 归档规则同步为 D34「处理报告全文制」(保留「行动完成后追加执行结果摘要」附加句);② PROCESSING-RULES 新增「修订前置检查(OD-8 执行步骤)」节;③ FORMAT 规则 4 编号引用修正(「按规则 13」→14);④ 「preview」废弃称谓清除 ×3 处(SKILL 主流程 1 + FORMAT 1 + description 1,含 en 镜像)——裁决 Q15 更名 confirm-list 的残留。
- **原因**:2026-09-27 skill 体系全量审查([报告 01](../../harness/design/skill-audit/01-report-questionnaire-skills.md) 高-1/中-4/中-9);D34 未同步本副本。
- **影响**:PROCESSING-RULES/SKILL/FORMAT(已双侧同步);明细 = [归档问卷处理报告](../../harness/questionnaires/archive/)。
- **出处**:问卷 confirm-skill-audit-fix-w00/w01 + [修复计划 05](../../harness/design/skill-audit/05-fix-plan.md) 批次 B。

## 2026-08-20 · P1 治理历史迁移(governance-history-split F040)

- **变更**:① SKILL.md 8 处日期注记剥离(含 description 内 1 处)+ 头部索引行 + 分工表阈值过时值 ≤4→≤3 顺手修正;② DESIGN.md 收敛(定位/裁决表 Q1–Q15+W02/被否决项/dogfood 范围决策/已知限制)——dogfood 案例两例详录、引擎同步记录 ×3、skill-spec-revamp 同步(superseded)、复用前重验扩散叙述迁本 CHANGELOG;③ 有意分叉清单(6 条)从 DESIGN 迁 FORK-NOTES.md(双侧一致);④ 引擎 FORMAT/PROCESSING 日期剥离 + 头部拆分。
- **原因**:ADR-0024 治理历史分离 P1。
- **影响**: SKILL.md、DESIGN.md、QUESTIONNAIRE-FORMAT.md、PROCESSING-RULES.md、FORK-NOTES.md(新)
- **出处**: [L1 契约](../../harness/design/governance-history-split/L1-contract-gov-history-split.md) + ADR-0024

## 2026-08-18 · 引擎规则 4 修正(✍️ 位置)

- **变更**:FORMAT 规则 4——「✍️ 自定义」改为「紧跟所有选项之后、固定为题目最后一位」,消除与规则 13 排序矛盾;本副本模板本已合规,仅规则 4 措辞统一;四副本 × 双侧同批同步。
- **出处**: grill-Q first-principles W01 补充声明

## 2026-08-08 · 小波阈值收紧(≤4 → ≤3)

- **变更**:有意分叉 #3 的阈值由 ≤4 收紧为 ≤3(四副本统一,grill-harness-file-mgmt-w01 压测补充声明用户裁决);DESIGN 裁决表 Q2/Q3 与 FORMAT/SKILL 同步。
- **出处**: grill-harness-file-mgmt-w01(archive/harness-file-mgmt/)

## 2026-08-07 · 复用前重验扩散 + skill-spec-revamp 同步与撤销

- **变更**:① 「复用前重验」从 design-Q 未验证假设生命周期管理(D30)扩散到本 skill(confirm-list 引用之前确认过但从未实测的信息先重验;落 SKILL 第 1 步,与分叉 #6 衔接);② skill-spec-revamp 落盘路径配置化(方案 R)同步到本 skill——**2026-08-07 撤销**(ADR-0011),路径回归硬编码 `harness/`;HLD/LLD 判别法则不扩散到本 skill(无内容骨架)。
- **出处**: confirm-design-q-unverified-assumptions-w00 小波裁决 + ADR-0011

## 2026-08-03 · 预勾开关化 + 实测前置同步

- **变更**:预勾选 opt-in 开关默认关 + 选项排序统一 + 单向门永不预勾(OD-14 修订,confirm-pregou-switch-w00 全确认);「实测与调研前置」标准流程入 SKILL(confirm-testing-preflight-w00 全确认)。四副本同步(OD-8 重访触发①命中)。
- **出处**: OD-14 + 归档确认清单(archive/_misc/)

## 2026-07-31 · dogfood 两个案例(门槛过关)

- **变更**:① **首案例 = skill 家族生态位重叠分析**(confirm-skill-niche-overlap-w00):流程全走(定界→核实 8 份 SKILL→W00 14 条→全勾一轮终结→处理报告→执行→归档→小波 2 题);发现 **D-1 规格缺口**(补充声明第四类「用户先验结论」原三类去向未覆盖 → 回修为本副本分叉 #6)、D-2 顺畅(confirm-list 形态对「先核实再动手」有效)、D-3 轻摩擦(全勾零异常 W00 的两次串行等待,是否优化留使用数据)——门槛过关,canonical 同步(7→8)解锁;② **第二案例 = 生态位区分**(confirm-grill-niche-distinguish-w00):新观察 = 补充声明作「留空项纠偏答案」通道有效 / 小波直问处理开放型确认项有效 / 类目边界校准(第四类未误伤既有规则)。
- **出处**: 归档问卷(archive/_misc/)

## 2026-07-30 · 创建(15 题压测裁决落地)

- **变更**:grill-Q 对「行动前细节确认 skill」提案 15 题压测(11 勾选 + 4 自定义)→ 独立新 skill 创建:SKILL.md + 引擎副本 ×2(含 W00 节改 confirm-list)+ DESIGN.md;15 题裁决见 DESIGN「压测裁决全录」;第 4 份引擎副本分叉治理定 OD-11(不触发 OD-8 重议,有意分叉声明);canonical 同步(7→8)先过门槛后执行。
- **出处**: [grill-preaction-confirm-skill-w01](../../harness/questionnaires/archive/preaction-confirm/grill-preaction-confirm-skill-w01.md) + OD-11
