# FORK-NOTES · grill-questionnaire 有意分叉声明

> 仅含有意分叉条目;完整设计决策见项目仓库 skills/grill-questionnaire/DESIGN.md。

- 引擎 QUESTIONNAIRE-FORMAT 规则 15:❌ 跑偏标注为本副本专属行(每题 🤔 之后、★推荐之前),其余三副本不加
- 引擎 PROCESSING-RULES:❌ 跑偏解析行 + 「同波 ≥2 题被标 → 停波回炉」+ 处理报告「质量信号」节为本副本专属
- frontmatter `stage` 固定取 `grill`(无 LN 层概念,压测对象非生成式设计)
- 本 skill 无 preview/W00 独立波(压测单次完整为主、按需补波,W 编号 NN 从 01 递增;对齐 retro-Q 的结构声明粒度补记)
- 命名行本地化:FORMAT 命名行用 `grill-<slug>-w<NN>.md`(slug = 工件短名,kebab-case;NN 从 01 递增),不用引擎模板 LN 层名枚举(skill-audit 修复批 Q2 裁决)
- 归档粒度:处理报告全文制 2026-09-27 skill-audit 修复批已四方同步(design-Q D34 决策收口至本副本,此前本副本为摘要制,漂移已消除)
- 预勾规则 14 维持 **opt-in 默认关**:design-Q 已于 decision-unburden F075(2026-11-05)翻转为预勾默认开,本副本**有意分叉不随翻转**——对抗性压测场景,预勾默认开削弱对抗(OD-14 首轮裁决理由仍成立,防「压测被默认值殖民」);**2026-11-20 OD-14 回评确认维持**。design-Q 同批新增的决策分级/低风险批量区/置信度标注亦不适用于压测出题
- **2026-11-20 questionnaire-readability 批四方同步**:共享修订已同步(出题文风三规则·规则 16 / 自包含问卷原则 / 解析异常表两行);**影子卷机制不接入,挂 OD-14 观察项**(等 design-Q 影子数据再积累几波后一并裁,2026-11-20 用户裁决)
