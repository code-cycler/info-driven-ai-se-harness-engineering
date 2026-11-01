---
mode: feature
wave: 0
stage: L2-build
created: 2026-11-01
status: archived
---
# 问卷 feature-host-bootstrap L2-build W00 · Preview(决策默认值 yes/no 速答)

> **本波是 preview 预答层**(独立 wave 0):把 AI 有明确默认倾向的决策点逐条列出,人只做 yes/no 速答。
>
> **作答规则**:
>
> - **预勾选 = opt-in 开关**(opt-in 默认关):仅当你启动本 skill 时明确说「预勾选」,要点才预勾 `[x]`(勾 = 采纳默认);未启用时全部 `[ ]`,人逐条作答
> - **取消勾选(留空)= 不采纳** → 该要点转入 W01 单独拷问(出选项深究)
> - **单向门要点(发布 / 删除 / 花钱 / 脱敏等不可逆)永不预勾**,强制人逐条显式勾选确认
> - 本波**不用 🤔**(yes/no 二选一,无中间态);真定不了 → 取消勾选即可,转 W01 深究
> - 若「大体同意但要改一两处」 → 取消勾选,转 W01 时在深究题里给自定义值
>
> 默认来源标注于〔〕。上游约束:[L1 契约](../../design/host-bootstrap/L1-contract-host-bootstrap.md)(接口契约五项/选型三项/ADR-0030 = 硬约束;七步序 = 流程性约束)。L2 入口校准已确认(2026-11-01 闸门同面板):四阶段拆分。

## 决策默认值清单

### A · 阶段拆分(四阶段 + 依赖链)

- [X] **1 P0 本体编写**:项目侧五件齐——`skills/host-bootstrap/` SKILL.md(双模式七步主流程 + 决策规则:粒度三档/单向门 confirm/降级矩阵第四级)+ HOST-MATRIX.json(三种子:ZCode / Claude Code / Codex[skills_paths=unverified])+ ENTRY-TEMPLATES.md(全局/项目级模板含 hb 围栏)+ DESIGN.md + CHANGELOG.md〔L1 §一 + ADR-0030 决策 1〕
- [X] **2 P1 sync-check 多锚改造**:`scripts/skills-sync-check.py` 锚单值 → 锚列表(默认读 HOST-MATRIX.json,`--anchors` 覆盖)+ 铁律 8 表述「双侧」→「N 侧」(CLAUDE.md + doctor-harness HARNESS-RULES 同步);纯代码改动,不碰 skill 本体〔L1 §2.3〕
- [X] **3 P2 双侧同步 + 家族 10→11 联动批**:全局侧分发(SKILL+矩阵+模板三件,ADR-0024 洁净开箱)+ 五处计数(CLAUDE 两节 / philosophy / practical / README)+ 方法论 §3.3.1 路由表加行 + CONTEXT skill 家族节 + en 镜像(SKILL.md 进 TRANSLATABLE)+ TODO 适配实据条收口注记〔ADR-0030 决策 5 + ADR-0028 联动先例〕
- [X] **4 P3 双宿主 dogfood**:ZCode 重装体检(棕地:探测→差距清单→补齐)+ Codex 从零落地(绿地:七步全链;**环境未就绪降级** = 矩阵 unverified 保留 + OD-2 注记「Codex 实证推迟」+ 换任一就绪宿主替补);产物三件落目标环境 `harness/bootstrap/`;OD-2 状态更新回写〔L0 验收①⑤ + 闸门汇报项〕
- [X] **5 依赖链单向**:P0 → P1(矩阵可读)→ P2(本体+改造定稿才分发联动)→ P3(装好才 dogfood);P3 不依赖 P2 的 en 镜像(镜像滞后可并行)——可并行窗口:P1 与 P2 前半(全局侧分发)〔阶段表依赖链要求〕

### B · 每阶段 DoD(脚本化优先)

- [X] **6 P0 DoD**:五件齐(wc/grep 证据)+ HOST-MATRIX.json 可解析(python json.load 脚本验)+ 矩阵零产品名硬编码于 SKILL.md 正文(grep;矩阵文件豁免)+ 脱敏 0 命中〔DoD 可脚本化 + L0 验收②〕
- [X] **7 P1 DoD**:`--anchors` 参数生效(双锚实测:`~/.claude/skills/` + `~/.zcode/skills/`)+ 单锚调用输出与改造前等价(回归)+ check-only 不选边语义不变〔代码改造回归要求〕
- [X] **8 P2 DoD**:skills-sync-check 0 违规(多锚模式)+ i18n-check 0(SKILL.md 镜像就位)+ 「10 个核心 skill」全仓 living 清零(grep;历史留痕除外)+ harness-check 0 + state-check 全绿〔ADR-0028 五门先例〕
- [X] **9 P3 DoD**:两宿主各一份落地清单 + 探测报告 + 使用指引(落目标环境)+ L0 验收五条逐项核验表(grep/文件存在性)+ OD-2 状态更新 diff 证据〔L0 验收 = 全链硬约束〕

### C · 接口规格与错误处理

- [X] **10 无新脚本原则**:探测复用 project-state / 校验复用既有三脚本;本 feature 不新增 scripts/(P1 是改造不是新建)——防脚本膨胀〔L0 #8 调用不重造 + 脚本 6 个现状〕
- [X] **11 失败路径三分**:矩阵缺 host → 未知宿主协议(问人,不猜);软链失败(权限/不支持)→ 降级拷贝 + 落地清单标注;confirm 被拒 → 该件跳过留「未做」记录,流程继续不中止〔L1 §2.2 + W00 #7 降级拷贝 + #10 落地清单「做了什么/没做什么」〕

### D · 依赖与预估

- [X] **12 外部依赖两点**:Codex 环境就绪性(用户侧装机,未就绪走 #4 降级);ZCode 本机已就绪(实证宿主)〔闸门汇报 + host 档案〕
- [X] **13 预估**:P0–P2 单会话可毕(纯文档+轻代码);P3 跨环境(装机 + 试跑),ZCode 半小时级 / Codex 视环境;**实现承载 = long-running(P3 前发起)**〔收尾面板④衔接 + feature_list 反推〕

### E · 收尾衔接预登记

- [X] **14 收尾面板预适配**:P3 本身即 dogfood → 收尾面板 dogfood 问免(内建,记裁决);grill-Q 压测建议保留(设计套三层 + ADR-0030 压一遍)〔design-Q 收尾面板规则 + project-state 先例(dogfood 跳过(P1+P6 已内建))〕

## 补充声明

<任何想补充的话……没有就留空。agent 处理时必读>(空)

---

## 处理报告(2026-11-01,agent 生成)

**preview 统计**:勾选采纳 14 / 取消(留空) 0 / 转 W01 正式题 0;opt-in 开关 = 关;单向门气质要点 0。

**全采处置**:零留空 + 五必含全覆盖(阶段拆分 #1–#5 / 详细设计随 L2 定稿展开 / 接口规格 #10–#11 / 每阶段 DoD #6–#9 / 依赖预估 #12–#13),不生成 W01,直接定稿 L2——三层全链 W00 全采模式(L0 18 要点 17 采 + L1 15/15 + L2 14/14,仅 L0 出过 W01 四题)。

**逐题去向**:全部采纳 → L2-build-host-bootstrap.md——#1–#5 → 阶段拆分表 + 依赖链;#6–#9 → 每阶段 DoD;#10–#11 → 接口规格与失败路径;#12–#13 → 依赖与预估;#14 → 收尾面板预适配(dogfood 问免,记裁决)。

**收尾面板预适配(#14)**:P3 即 dogfood → 收尾面板三问(多线程 / grill-Q 压测 / long-running 规划段);压测对象 = 设计套三层 + ADR-0030。

**状态机更新**:L2 层文件 register + W00 归档迁移(实体净 +1)+ 树 note(L2 定稿,三层全链收口待闸门)+ meta.next → L2 层闸门 + 收尾面板。

