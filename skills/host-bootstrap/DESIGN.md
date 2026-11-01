# host-bootstrap · DESIGN

> 项目侧设计决策记录(历史层,仅项目侧持有;规则本体 = SKILL.md)。来源:design-questionnaire feature-host-bootstrap 三层设计套([L0](../../harness/design/host-bootstrap/L0-vision-host-bootstrap.md) / [L1 契约](../../harness/design/host-bootstrap/L1-contract-host-bootstrap.md) / [L2](../../harness/design/host-bootstrap/L2-build-host-bootstrap.md))+ grill-host-bootstrap W01 压测(10/10,修订全执行)+ [ADR-0030](../../harness/adr/0030-host-bootstrap-skill-family-eleventh.md)。

## 设计决策(时间线背景见 CHANGELOG)

| # | 决策 | 出处 |
|---|---|---|
| D1 | 三合一范围:移植(宿主能力适配)+ 落装(skills 分发 + 入口文档)+ 引导(使用指引);不拆两 skill | L0 入口闸门 + 收尾面板 |
| D2 | 主受众 = 新采纳本方法论的用户;绿地/棕地双模式(探测自动判别) | L0-W00 补充声明 + W01-Q1 |
| D3 | 附属文件五件形态:双侧一致 3(SKILL/MATRIX/TEMPLATES)+ 仅项目侧 2(DESIGN/CHANGELOG) | L1-W00 #1;ADR-0024 分工 |
| D4 | 宿主差异以 HOST-MATRIX.json 种子矩阵承载,数据非逻辑,正文零产品名 | L1-W00 #4/#9;ADR-0030 决策 3;L0 验收② |
| D5 | 矩阵只存落装静态信息;能力位唯一权威 = project-state host 档案(不复制不映射,不直写状态机) | grill W01-Q2 瘦身裁决;L1 §2.5 |
| D6 | 未知宿主协议:探测 + 问人 → 人确认后当场入矩阵(unverified 起步) | L1-W00 #5 |
| D7 | dsh / pi / hermes 不进种子矩阵(公开信息不足,走未知宿主协议) | L0-W00 工具名单调研 |
| D8 | sync-check 改造 = 双路径硬编码 → 矩阵驱动 N 锚(--anchors 可覆盖;容错三档;回归基准 = 现版输出等价) | grill W01-Q1 重定义 + Q8 |
| D9 | hb 围栏独立于 psm 围栏;入口文档三初态分支(新建/为空/symlink) | L1-W00 #7;grill W01-Q9 |
| D10 | 入口文档单向门化:已有内容只追加合并不覆盖;写全局层前 confirm + diff + 留痕 | ADR-0030 决策 6 |
| D11 | 首装 vs 升级两分:版本差且源 = main → 覆盖留 diff 摘要;手改痕迹 → 抢救协议问人 | grill ⚠Q7 逐条确认(2026-11-01) |
| D12 | 产物三件落点 = 目标项目根 `harness/bootstrap/` | L1-W00 #10 |
| D13 | 粒度三档,新采纳者推最小切片五 skill(主路径闭环成员) | L1-W00 #11;L0-W01-Q2 |
| D14 | 升级提醒义务(拷贝宿主);常态监控不属本 skill,滞后容忍 = 用户自选 | L1-W00 #13;grill W01-Q10 |
| D15 | i18n:SKILL.md 由 glob 自动纳入白名单;落装产物语言跟随目标环境 | L1 §四;grill W01-Q4 |
| D16 | 体检基准 = 本仓 main HEAD(可指定) | L0-W01-Q4 |

## 实现期注记

- 规划段 F065–F068 对应 L2 四阶段(2026-11-02 落盘);实现停点裁决 = 本会话继续。
- 全局侧分发与家族 10→11 联动批 = F067(P2)单批;本阶段(P0)后 skills-sync-check 报本 skill 全局侧缺失 = 预期过渡态。

## 复验与观察项

- Codex 矩阵条目 user 路径 unverified:✅ 已销项(F068/P3 实测)——真实路径 = `~/.codex/skills/`(原 `~/.agents/skills/` 报道失实,人确认修正升 verified);unverified 标记防住错误落装,机制自证。
- OD-2「方法论可迁移」:✅ 已回写(2026-11-02 补注)——双宿主棕地实证;**绿地全链未获实证**(两宿主均非零起点),留待真实新环境,DESIGN 复验项随之转移:
  - 绿地七步首例:下一个真实新环境(新机/新工具)落装时,回验 SKILL.md 七步表述与三初态分支实战适配性。
  - G2 `~/.zcode/skills/grill` 退役残留:处置归人(建议 destructive-update 退役台账机制承接)。
- 未知宿主条目质量依赖「问人」质量——首例真实未知宿主落装后复验矩阵协议表述(ADR-0030 后果注记)。
