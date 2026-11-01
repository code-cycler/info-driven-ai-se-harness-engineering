# L2-build-host-bootstrap.md · 类 Claude 工具适配·环境落地引导 skill(host-bootstrap)

> **导览**:① 位置与职责 = 构建层(分几步建/每步做什么/何时算完)② 覆盖 = 四阶段拆分 + 每阶段详细设计与 DoD + 接口规格 + 依赖预估(W00 14/14 全采,⏳ 清零,无 W01)③ 上下游:受 [L1 契约](L1-contract-host-bootstrap.md) 硬约束(接口五项/选型三项/ADR-0030);继承 [L0 验收五条](L0-vision-host-bootstrap.md)(全链硬约束,long-running 反推源 = 本层阶段表)④ **契约项声明:每阶段 DoD 为验收硬约束**。
> 问卷:[L2-W00](../../questionnaires/archive/host-bootstrap/feature-host-bootstrap-L2-build-w00.md)(14/14,归档中)。

## 一、阶段拆分(四阶段 + 依赖链)

| 阶段 | 内容(一句) | 依赖 | 独立可验证 |
|---|---|---|---|
| **P0 本体编写** | 项目侧五件齐(SKILL.md / HOST-MATRIX.json / ENTRY-TEMPLATES.md / DESIGN.md / CHANGELOG.md) | 无 | DoD-P0 |
| **P1 sync-check 多锚改造** | 双路径硬编码 → 矩阵驱动 N 锚(读矩阵 + `--anchors`)+ 铁律 8「双侧」→「N 侧」表述同步(grill W01-Q1 重定义) | P0(矩阵可读) | DoD-P1 |
| **P2 双侧同步 + 联动批** | 全局侧分发三件 + 家族 10→11 五处计数 + §3.3.1 路由表 + CONTEXT + en 镜像 + TODO 适配条收口 | P0 + P1(本体与改造定稿才分发) | DoD-P2 |
| **P3 双宿主 dogfood** | ZCode 重装体检(棕地)+ Codex 从零落地(绿地)+ OD-2 回写 | P2(装好才 dogfood;en 镜像滞后可并行) | DoD-P3 |

**可并行窗口**:P1 与 P2 前半(全局侧分发)。

## 二、每阶段详细设计

### P0 本体编写

1. `SKILL.md`:双模式七步主流程(模式判别→能力探测→粒度问人→skills 分发→入口文档→产物三件→使用指引)+ 决策规则(粒度三档/单向门 confirm/降级矩阵第四级/失败路径三分);正文零产品名。
2. `HOST-MATRIX.json`:三种子(ZCode / Claude Code / Codex[skills_paths=unverified]),schema 依 L1 §2.1。
3. `ENTRY-TEMPLATES.md`:全局/项目级入口文档模板,含 `<!-- hb:begin/end -->` 围栏 + 三行自声明(时间戳/源版本 HEAD 短 hash/围栏外不动)+ **三初态分支**(grill W01-Q9:不存在/为空 → 新建骨架+围栏;symlink → realpath 写入,拒绝跳过留痕)。
4. `DESIGN.md`(项目侧):三层设计决策记录 + 问卷裁决链。
5. `CHANGELOG.md`(项目侧):首条 = 本 feature 入库。

### P1 sync-check 多锚改造

1. `scripts/skills-sync-check.py`:**现状 = 双路径硬编码**(F053/P0)——改**矩阵驱动 N 锚**;默认读 `skills/host-bootstrap/HOST-MATRIX.json` 的 skills_paths.user;`--anchors path1,path2` 覆盖。**容错三档**(grill W01-Q8):矩阵文件缺失 → 回退现双路径现状 + 提示;json 解析失败/schema 校验失败 → 同回退 + **stderr 显式警告**(防静默误读);矩阵合法 → 矩阵驱动。
2. 铁律 8 表述同步:CLAUDE.md + `skills/doctor-harness/HARNESS-RULES.md`(双侧)「双侧」→「N 侧」。

### P2 双侧同步 + 家族 10→11 联动批

1. 全局侧分发:SKILL.md + HOST-MATRIX.json + ENTRY-TEMPLATES.md 三件(ADR-0024 洁净开箱;DESIGN/CHANGELOG 仅项目侧)。
2. 五处计数 10→11:CLAUDE.md 协作图节 + 状态节 / philosophy / practical / README「10 个核心 skill」。
3. 方法论 §3.3.1 路由表加 host-bootstrap 行(横切工具型)+ CONTEXT skill 家族节。
4. en 镜像:SKILL.md 进 TRANSLATABLE + 回译 + stamp。
5. TODO 适配实据条收口注记(三条实据均获承载位)。
6. **CONTEXT 五词条补登记**(grill W01-Q5):宿主(host)/ 落装 / 种子矩阵(HOST-MATRIX)/ 绿地模式 / 棕地模式(复用 project-state 译名,顺手销「待人确认」注)——本批落盘(时点 = P2,用户裁决)。

### P3 双宿主 dogfood

1. **ZCode 重装体检(棕地)**:模式判别(三源)→ 差距清单(main HEAD 基准)→ 补齐 → 产物三件落 `harness/bootstrap/`。
2. **Codex 从零落地(绿地)**:七步全链;**环境未就绪降级** = 矩阵 unverified 保留 + OD-2 注记「Codex 实证推迟」+ 换任一就绪宿主替补(不虚报验收)。
3. OD-2 状态更新回写(重访触发②首次命中;成功与失败都算证据)。

## 三、接口规格(错误处理)

- **无新脚本原则**:探测复用 project-state / 校验复用既有三脚本(desensitize / skills-sync-check / harness-check + state-check);P1 是改造不是新建。
- **失败路径三分**:矩阵缺 host → 未知宿主协议(探测 + 问人,不猜);软链失败 → 降级拷贝 + 落地清单标注;confirm 被拒 → 该件跳过留「未做」记录,流程继续不中止。

## 四、每阶段 DoD(脚本化 + 回归)

| 阶段 | DoD(全可脚本/文件验证) |
|---|---|
| P0 | 五件齐(wc/grep)+ HOST-MATRIX.json 可解析(python json.load)+ SKILL.md 正文零产品名硬编码(grep;矩阵文件豁免)+ 脱敏 0 命中 |
| P1 | `--anchors` 生效(双锚实测 `~/.claude/skills/` + `~/.zcode/skills/`)+ **默认矩阵驱动输出与现双路径版等价(回归;grill W01-Q1 基准修正)** + 容错三档实测(缺失/损坏/合法三态各跑一次)+ check-only 不选边语义不变 |
| P2 | skills-sync-check 0 违规(多锚)+ i18n-check 0(镜像就位;glob 自动纳入,无需改白名单)+ 「10 个核心 skill」living 清零——**精确 grep 清单七处**(grill W01-Q3:README:16/84/86/213 + CLAUDE.md:41 + CONTEXT:178 + practical_v1:10;历史留痕除外)+ harness-check 0 + state-check 全绿 |
| P3 | 两宿主各一份产物三件(落目标环境)+ L0 验收五条逐项核验表 + OD-2 状态更新 diff 证据 |

## 五、依赖与预估

- **外部依赖**:Codex 环境就绪性(用户侧;未就绪走 P3 降级)/ ZCode 本机已就绪(实证宿主)。
- **预估**:P0–P2 单会话可毕(纯文档 + 轻代码);P3 跨环境(ZCode 半小时级 / Codex 视装机)。
- **实现承载**:long-running(P3 前发起;feature_list 从本层阶段表反推,F 编号四条对应 P0–P3)。

## 收尾预登记

P3 本身即 dogfood → design-Q 收尾面板 dogfood 问免(内建,L2-W00 #14 裁决);面板实问三问 = 多线程 / grill-Q 压测(对象:设计套三层 + ADR-0030)/ long-running 规划段衔接。
