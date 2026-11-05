# ADR-0032: 决策减负三机制——分级出题 + 预勾默认开 + 白名单放权(影子第二意见)

- 状态:accepted(2026-11-04,decision-unburden design-Q L1-W00 #17 人显式勾选,层闸门 + 收尾面板全 ★)
- 决策日期:2026-11-04

## 背景

体系的人决策负担病理有三(用户发起 2026-11-04「本项目人决策负担太重」):①确认型决策占比过高——本仓近三 feature 问卷波全采率 100%(state-sqlite L0-W01 7/7 ★、L1 15/15;host-bootstrap L1 15/15、L2 14/14、grill-Q 10/10 ★),低风险题逐条问人对人的信息增量趋近于零;②减负机制建而未启——OD-14 预勾 2026-08-03 因「想当然」信号收紧为 opt-in 默认关、OD-23 delegate 本仓零 delegation.md 实例、OD-13 影子 pilot 升级被条件化;③流程未分层——§4.5 分层了决策但未分层出题。外部实证支撑:Felt et al. 2012(ACM CCS,已独立核实)安装时权限弹窗仅 17% 用户注意、3% 答对含义——逐次确认在低风险域必然退化为盖章;Parasuraman/Sheridan/Wickens (2000) L4→L5 分界——建议生成可放权、执行需人批;五家 AI 编码工具(Claude Code/Codex/Gemini/Cursor/Aider)共同梯度「逐次问→按类放权→全自动」。调研 37 条留档 [research-notes](../design/decision-unburden/research-notes.md)。

## 决策

1. **决策分级出题**:四级**文字标签**(高风险·单向门🔴 / 中风险·广影响🟡 / 低风险·双向门🟢 / 纯执行⚪——文字在前,符号为辅,用户指示「不要只用符号」);判据锚客观信号(单向门清单完整枚举 / 跨文件联动 ≥5 处),不锚 AI 主观判断;误判 ≥2 次强制升中风险不回降。低风险与纯执行层要点入 W00「低风险批量区」——整节一勾 + 逐条挑出通道(可见性不丢,交互粒度降为 1)。
2. **预勾开关翻转**:design-Q 预勾从 opt-in 默认关翻转为**默认开 + 人可说「不预勾」关闭**。OD-14 首轮(2026-08-01)预授权定性 + 边界(单向门永不预勾/排序对抗/三设防)全部保留;翻转依据 = 设防三件套(取消率/落盘确认点/3 波警告)本就是为「想当然」设计的监测器,上次教训应是启用监测而非锁死开关;批量区挑出率并入取消率统计。grill-Q 不翻转(对抗性压测场景,OD-14 首轮裁决理由仍成立)。
3. **delegate 破冰(白名单放权)**:本仓立 delegation.md(strict 模式,3 类白名单起步:commit 措辞/问卷归档/TODO 条目化,每类差异化收回条件)+ delegation-log 逐例留痕;主循环协议节落 **AGENTS.md 通用主锚**(项目定位扩展:面向一切类 Claude Code 工具,按工具选默认文件,W00 补充声明裁决)+ CLAUDE.md Claude Code 入口;问卷家族(design-Q/action-Q/retro-Q,grill-Q 除外)启动时前置放权询问(检测三分支 + 防打扰衰减),建议升级记账不打断 + 放权面板批量/≤3 快问双轨。
4. **影子第二意见**:subagent 代答采「独立第二意见」形态——去倾向化问卷(去 ★/去推荐理由/去推荐排序)+ 中立背景包 + 创造性作答(可多选/合成/自由书,用户 W01 补充声明);全波次(W00 与 W01+,用户知情接受 token 成本翻倍);diff = 实质立场比对,人只裁分歧题——**铁律 1「AI 不替人决策」不动,最终选择权仍在人**;影子卷归档留痕。
5. 契约细节(schema/格式措辞/六步实现序)归 [L1-contract](../design/decision-unburden/L1-contract-decision-unburden.md),本 ADR 只锁定核心决策与理由——单点事实。

## 替代方案(被否决)

- **维持 opt-in 默认关**(OD-14 2026-08-03 现状):减负机制自身被人决策关卡锁死——启用预勾、启用 delegate、升级影子各需一轮显式人裁决,「是否放权」的元决策成本超过放权收益;dogfood「减少判断负担 ✓」已证有效而长期锁死。
- **全代答(subagent 直接作答落盘)**:违反铁律 1;OD-13 shapez 实证「AI 自评可玩 ≠ 人可玩」,验收产物不能替代选择时的意志。
- **逐次问现状 + 提醒用户认真看**(训练式缓解):Bahner 2008 实证训练只能降 commission 错误防不了 omission;Felt 17%/3% 实证提醒在低唤醒监督任务下无效。
- **黑名单式放权**(未列禁区即默认可执行,mode: full 语义):Cursor denylist 被绕过的安全研究反面教训;mode: full 保留为 OD-13 双轨对照专用形态不日常启用。
- **影子卷仅 W00 层跑**(★推荐被否,用户选全波次):成本换覆盖——W01+ 深究题的影子新论点价值被用户采认,一致率/成本回评挂 OD-14 重访。

## 后果

- (+) 人处理题数趋近分歧数(OD-13「90% 都对」的直接兑现);「是否放权」成为显式元决策(VS Code Trust/Chrome 三态/GitHub environment rules 三先例的「开始时一次性配置」形态);一致率/挑出率成为决策质量的持续数据源(OD-14/OD-13 统计路径)。
- (+) OD-27(全量问人张力)/OD-14(预勾摇摆)/OD-23(delegate 零实例)三 OD 随实现收口;OD-13 影子模式获问卷侧常态化形态。
- (−) 批量区与预勾默认开可能把「想当然」从逐题级转移到整包级——防线 = 三设防扩展挑出率 + 影子分歧双通道(防盲从与防漏检分立,EU AI Act Art.14 监督能力对齐);试点两 feature 后回评。
- (−) 影子全波次 token 成本约翻倍(用户知情裁决);一致率持续 ≈100% 且零新论点时评估降频。
- (−) 通用主锚转 AGENTS.md 后,既有入口结构(CLAUDE.md 主文档/AGENTS.md 路由)出现双锚过渡态——本 feature 只落协议节主从,完整分治挂 TODO(防混批);en 镜像义务同步扩大。

## 关联

- 来源:decision-unburden [L0](../design/decision-unburden/L0-vision-decision-unburden.md) / [L1](../design/decision-unburden/L1-contract-decision-unburden.md) + 问卷三波(L0-W00 22/23 / L0-W01 六题 / L1-W00 18/18)+ [research-notes](../design/decision-unburden/research-notes.md)(37 条,Felt 已独立核实)。
- 相关:[OD-14](../../docs/OPEN-DECISIONS.md)(两轮摇摆史载体,随实现追加修订轮)、[OD-23](../../docs/OPEN-DECISIONS.md)(破冰首实例)、[OD-27](../../docs/OPEN-DECISIONS.md)(随实现收口)、[OD-13](../../docs/OPEN-DECISIONS.md)(影子常态化 + 90/10 原话)、[ADR-0019](0019-methodology-nonnegotiable-guardrails.md)(单向门底线不动)、[ADR-0024](0024-governance-history-split-dual-form.md)(分发洁净形态)、方法论 §4.5(决策分层 canonical,分级出题的实现承载)。
