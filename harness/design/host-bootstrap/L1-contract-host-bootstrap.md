# L1-contract-host-bootstrap.md · 类 Claude 工具适配·环境落地引导 skill(host-bootstrap)

> **导览**:① 位置与职责 = 契约层(跨实现阶段稳定的架构骨架;继承 L0 验收五条,约束 L2 阶段拆分与 DoD)② 覆盖 = 模块边界 / 接口契约 / 全局选型 / 部署运维 / ADR 识别(W00 15/15 全采,⏳ 清零,无 W01)③ 上下游:上游 [L0-vision-host-bootstrap.md](L0-vision-host-bootstrap.md)(验收五条 + 范围四不做 = 硬约束);下游 L2-build(阶段 DoD 硬约束)④ **契约项声明**:本层接口契约(#2–#8)/ 全局选型(#9–#11)/ ADR-0030 = 下层硬约束;部署序(#12)为流程性约束(实现期可微调步骤序,不可省步骤)。
> 问卷:[L0-W00](../../questionnaires/archive/host-bootstrap/feature-host-bootstrap-L0-vision-w00.md) / [L0-W01](../../questionnaires/archive/host-bootstrap/feature-host-bootstrap-L0-vision-w01.md) / [L1-W00](../../questionnaires/archive/host-bootstrap/feature-host-bootstrap-L1-contract-w00.md)。
> **后续演进指针(2026-12-08,不动历史正文)**:[ADR-0033](../../adr/0033-cross-host-meta-methodology-architecture.md) / [cross-host-meta-methodology L1](../cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md)（§2.3–2.4）对 §2.1 `HOST-MATRIX.json` schema 与 §2.4 全局 `hb` 围栏作后续局部演进——`entry_doc` 拆为 `global_path` + `project_name` + `level` 并新增静态 5 键 `primitives`，全局入口围栏按 `realpath` 归组（单宿主速查 / 多宿主共链对照表），项目级围栏增 `- 治理档位:` 行；动态能力实效权威仍归 `project-state`。

## 一、模块与边界

**skill 附属文件五件形态**(W00-#1):

| 文件 | 侧 | 职责 |
|---|---|---|
| `SKILL.md` | 双侧一致 | 主流程(双模式七步)+ 决策规则(粒度三档/单向门确认/降级矩阵) |
| `HOST-MATRIX.json` | 双侧一致 | 种子矩阵数据(schema 见 §二;数据非逻辑,W00-#12 豁免) |
| `ENTRY-TEMPLATES.md` | 双侧一致 | 全局/项目级入口文档模板(含 hb 标记区) |
| `DESIGN.md` | 仅项目侧 | 设计决策记录(ADR-0024 双侧形态分工) |
| `CHANGELOG.md` | 仅项目侧 | 治理历史 |

**四件套 × 模块边界表**(W00-#2):

| 模块 | 职责(一句) | 输入 → 输出 |
|---|---|---|
| ① skills 分发 | 矩阵驱动装 skills 到宿主路径;**首装 vs 升级两分**(grill W01-Q7 ⚠ 逐条确认:首装 = 目标不存在直接装;升级 = 目标存在且 diff 为版本差、源 = 本仓 main → git 可回退原则下正常覆盖,落地清单留 diff 摘要;仅非版本差语义漂移(用户手改痕迹)→ 抢救协议问人) | 矩阵 skills_paths + 粒度名单 → 软链/拷贝 + diff 前置证据 |
| ② 全局入口 | 宿主全局入口文档注入本项目路由 | 模板 + 矩阵 entry_doc → hb 围栏区写入(confirm 前置) |
| ③ 项目级入口 | 项目入口文档同语义落位 | 同②(层级 = project) |
| ④ sync-check 多锚 | 全局侧锚点单值改锚列表 | HOST-MATRIX.skills_paths → `--anchors` 覆盖参数;check-only 语义不变 |

**双模式支线**(W00-#3):承载于 SKILL.md 主流程——绿地走七步全链;棕地走 ②探测 → 差距清单 → 补齐(可从任一步进入)。**模式判据三源,任一命中即棕地**:目标宿主 skills 目录命中本项目 skill / 入口文档 hb 标记区存在 / host 档案存在。

## 二、接口契约(下层硬约束)

### 2.1 种子矩阵 schema(W00-#4,json)

`skills/host-bootstrap/HOST-MATRIX.json`,每宿主一条(**矩阵只存落装静态信息,不存能力探测结果**——能力位唯一权威 = host 档案,见 2.5;grill W01-Q2 瘦身裁决,消除双源漂移):

```json
{
  "host": "zcode",
  "entry_doc": {"name": "AGENTS.md", "level": "global|project|layered"},
  "skills_paths": {"user": "~/.zcode/skills/", "project": ".zcode/skills/ 或 null"},
  "status": "verified|unverified",
  "evidence": "出处(实测/文档/用户确认)",
  "last_probed": "YYYY-MM-DD"
}
```

**`project` 键可空**(null = 该宿主无项目级 skills 机制,分发时跳过并落地清单留痕;grill W01-Q6);**`user` 键必有**。初始种子三条:ZCode(verified;project = `.zcode/skills/` 本仓实测)/ Claude Code(verified)/ Codex(entry_doc = AGENTS.md 分层发现 verified;**user = `~/.agents/skills/` 标 unverified**(2026-04 有发现回归报道,L2-P3 实测销项);**project = null**(未验证))。**dsh / pi / hermes 不进矩阵**(走 2.2)。

### 2.2 未知宿主协议(W00-#5)

矩阵查无 → 探测(常见目录/文档名扫描)+ 问人(入口文档名?skills 目录?)→ 人确认后**当场写入矩阵**(unverified 起步,探测毕升 verified);新增条目入落地清单留痕。

### 2.3 sync-check 多锚接口(W00-#6;grill W01-Q1 重定义)

`scripts/skills-sync-check.py` **现状 = 双路径硬编码**(`~/.claude/skills` + `~/.zcode/skills`,2026-10-28 F053/P0 已修正;TODO 适配实据②的「单锚」描述过时)——本 feature 改造 = **去硬编码 → 矩阵驱动 N 锚**:默认读 HOST-MATRIX.json 的 skills_paths(user 级),`--anchors` 参数可覆盖;逐锚 check-only 不选边语义不变;铁律 8 表述随修订「双侧」→「N 侧」。**改造属代码改动,回归 DoD 进 L2(回归基准 = 现双路径版输出,两锚等价)**。

### 2.4 入口文档标记区格式(W00-#7)

`<!-- hb:begin -->` / `<!-- hb:end -->` 围栏;内含三行自声明:生成时间戳 / 源版本(本仓 HEAD 短 hash)/「围栏外内容不属于本项目,更新只动围栏内」。**绝不复用 `psm:` 前缀**(psm = 状态机投影,hb = 落装内容,职责分立)。围栏区更新 = 覆盖式(仅围栏内),围栏外一律不动(L0 #6 不覆盖语义)。**三种非常规初态分支**(grill W01-Q9,落 ENTRY-TEMPLATES):① 文档不存在 / ② 存在但为空 → 新建 = 围栏区 + 围栏外最小骨架(一行「本文件由宿主 AI 工具读取」),自声明保留;③ symlink → 跟随 realpath 写入(落地清单标注),拒绝则跳过留痕。

### 2.5 能力探测对接契约(W00-#8;grill W01-Q2 强化)

**能力位数据唯一权威 = project-state host 档案**(顶层 `host` 键;字段结构 = `events_documented` / `runner`(自由文本)/ `has_SessionEnd` 等以其既有 schema 为准,本 skill 不复制不映射——矩阵不含能力位)。探测原语调用 project-state;结果回写走 project-state 更新原语——**本 skill 不直写 state.json**。无状态机项目降级:直接探测三能力位,结果仅入探测报告不落档。

## 三、全局选型 + 被否决项

| 决策 | 选型 | 被否决(理由) |
|---|---|---|
| 矩阵格式(#9) | **json** | yaml(需解析依赖,无先例)/ md 表格(人读友好但机器解析脆,`\|` 转义) |
| 三件产物落点(#10) | **目标项目根 `harness/bootstrap/`**(已有 harness/ 并入,无则建) | 落本仓(产物属宿主项目)/ 落目标项目根裸放(污染根,违 ADR-0011 精神) |
| 最小切片名单(#11) | **五 skill**:design-questionnaire / grill-questionnaire / long-running-agent / retro-questionnaire / action-questionnaire(主路径闭环成员) | 全量 10(新采纳者认知负荷)/ 自由组合无锚(选择成本转嫁) |

## 四、部署运维(落装流程)

**七步序**(W00-#12,顺序依据 = 先探后装、先全局后项目、产物最后汇总):

1. 模式判别(判据三源)→ 2. 能力探测(三能力位 + 降级矩阵定档)→ 3. 粒度问人(三档,新采纳者推最小切片)→ 4. skills 分发(diff 前置 + 软链/拷贝)→ 5. 入口文档(全局 confirm → 项目级)→ 6. 产物三件落盘(`harness/bootstrap/`)→ 7. 使用指引(按受众双档裁剪)。

**升级提醒义务**(W00-#13;grill W01-Q10 补注):拷贝安装宿主,体检/补装时比对矩阵记录源版本 vs 本仓 HEAD → 落后即差距清单首行提示「git pull 后重拷或转软链」;软链安装免提醒。**多锚环境任一侧更新后,下一次 host-bootstrap 体检(棕地)自动覆盖各侧核对;常态监控不属本 skill 职责(非 daemon),滞后容忍 = 用户自选**(隐性期望显式化)。

**i18n 义务**(W00-#15;grill W01-Q4 修正):使用指引等产物跟随目标环境用户语言,不进本仓 TRANSLATABLE;**SKILL.md 由既有 glob `skills/*/SKILL.md` 自动纳入 TRANSLATABLE,无需改白名单**;en 镜像随 P2 同批交付。

## 五、ADR 识别

**ADR-0030**(W00-#14,三条件全中:跨 skill 生态位 / 长期家族成员集约束 / 单 skill vs 拆两 skill 取舍):第 11 个 skill 入库 + 三邻边界(host-bootstrap 对外落地 / doctor-harness 对内治理 / project-state 探测权威)+ sync-check 多锚改造决策 + 家族计数 10→11 全仓联动义务。随本层定稿落盘(accepted)。

## L1 自检(六必含核对)

模块与边界 ✅(§一)/ 接口契约 ✅(§二,五项)/ 全局选型+被否决 ✅(§三,三项)/ 部署运维 ✅(§四)/ ADR 识别 ✅(§五)/ 导览块契约项声明 ✅(头部)——全覆盖。
