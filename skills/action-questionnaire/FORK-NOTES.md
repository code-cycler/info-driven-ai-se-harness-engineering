# FORK-NOTES · action-questionnaire 有意分叉声明

> 仅含有意分叉条目(相对 design-Q canonical 引擎);完整设计决策见项目仓库 skills/action-questionnaire/DESIGN.md。分叉为永久分叉,不在四方同步范围内(OD-11)。

- W00 = **confirm-list(细节确认清单)**:语义从「决策默认值 + AI 默认倾向」(生成式)改为「行动细节 + AI 的理解」(确认式:AI 汇报理解,人核对);要点数建议 10–25 → **5–20**(行动轻量从简)
- 文件命名 `confirm-<slug>-w<NN>.md`,frontmatter `stage` 恒 `confirm`、`mode` 恒 `feature`
- 小波阈值 ≤2 → ≤4(创建期经验估值)→ **≤3**(四副本统一收紧;原估值待真实数据校准)
- 落盘无阶段文档;常规留痕 = 归档问卷(三条件升格 ADR/OD 照常)
- FORMAT 规则 7 强化:涉代码事实/外部依赖必须附核实证据(本 skill 铁律 2 的格式侧落地)
- 补充声明**第四类**:「用户先验结论 → 待验证假设」(分析中显式检验,不预设为结论,处理报告标注)——**仅本副本**(dogfood D-1 回修,用户裁决「只改 action-Q」)
- ~~【待同步·暂态差异】design-Q 引擎已于 decision-unburden F075(2026-11-05)修订……本副本预勾规则 15 **暂不随动**——待 design-Q 试点两 feature 数据后随 OD-14 回评一并裁决~~ → **回评毕(2026-11-20 questionnaire-readability 批,OD-14)**:预勾**维持 opt-in 默认关、不随翻转**——confirm-list「AI 汇报理解、人核对」语义下预勾 = AI 自我盖章(OD-11 永久分叉边界内,W01+ 兜底正式题一并维持,从简不动);**已同步共享修订**(出题文风三规则·规则 16 / 自包含问卷原则 / 解析异常表两行);**影子卷机制不接入,挂 OD-14 观察项**(等 design-Q 影子数据再积累几波后一并裁,2026-11-20 用户裁决)。
