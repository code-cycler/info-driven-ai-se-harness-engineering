---
mode: feature
wave: 0
stage: L1-contract
created: 2026-11-01
status: archived
---
# 问卷 feature-host-bootstrap L1-contract W00 · Preview(决策默认值 yes/no 速答)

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
> 默认来源标注于〔〕。上游约束:[L0-vision-host-bootstrap.md](../../design/host-bootstrap/L0-vision-host-bootstrap.md)(验收五条 + 范围四不做为硬约束)。

## 决策默认值清单

### A · 模块与边界(四件套 × skill 文件形态)

- [X] **1 skill 附属文件五件形态**:`SKILL.md`(主流程+决策规则)+ `HOST-MATRIX.json`(种子矩阵数据,W00-#12 数据非逻辑)+ `ENTRY-TEMPLATES.md`(全局/项目级入口文档模板,含标记区围栏)+ `DESIGN.md`(项目侧设计决策)+ `CHANGELOG.md`(项目侧治理历史;全局侧分发洁净开箱 = SKILL+矩阵+模板,ADR-0024 双侧形态分工先例)〔家族 skill 文件形态先例 + HARNESS-RULES 第九节〕
- [X] **2 四件套 × 模块边界表**:① skills 分发(矩阵驱动:路径查表→软链/拷贝→diff 前置)② 全局入口(模板+标记区注入,写前 confirm)③ 项目级入口(同②,按宿主入口名)④ sync-check 多锚(scripts 代码改造,接口见 #6)——每件一句职责 + 输入输出,进 L1 模块表〔L0 范围第 1 条展开〕
- [X] **3 双模式支线承载在 SKILL.md 主流程**(绿地四件套全链 / 棕地体检→差距→补齐),探测判据三源(skills 目录命中 / 入口标记区存在 / host 档案存在)任一命中即棕地——判据表进 L1 接口契约〔L0 §一 + W01-Q1〕

### B · 接口契约

- [X] **4 种子矩阵 schema(json,role-rules.json 先例)**:每宿主一条 = `host 名 / entry_doc(名+层级:global|project|分层发现)/ skills_paths(用户级+项目级,数组)/ 能力位(hooks 事件集+runner 实效 / subagent / skill 机制)/ 确认状态(verified|unverified)+ 证据出处 / 最后探测日期`;初始种子 = ZCode + Claude Code + Codex 三条(全 verified 或 Codex skills 路径标 unverified);dsh/pi/hermes **不进矩阵**(走 #5 未知宿主协议)〔role-rules.json json 先例 + W00 调研快照〕
- [X] **5 未知宿主协议**:矩阵查无此宿主 → 探测(目录/文档常见名扫描)+ 问人(AskUserQuestion:入口文档名?skills 目录?)→ 人确认后**当场写入矩阵**(unverified 起步,探测毕升 verified)——矩阵可增长,新增条目落地清单留痕〔L0 #12 问人不猜 + #4 数据文件豁免硬编码〕
- [X] **6 sync-check 多锚接口**:改造 `scripts/skills-sync-check.py` 全局侧锚点 = 单值 → 锚列表(默认读 HOST-MATRIX.json 的 skills_paths,`--anchors` 可覆盖);语义不变(逐锚 check-only 不选边);铁律 8 表述随 SKILL.md 同步修订「双侧」→「N 侧」——**改造属代码改动,回归 DoD 进 L2**〔TODO 适配实据② + 铁律 8〕
- [X] **7 入口文档标记区格式**:`<!-- hb:begin -->` / `<!-- hb:end -->` 围栏(对齐 psm 围栏先例),内含三行自声明(生成时间戳 / 源版本 = 本仓 HEAD 短 hash / 「围栏外内容不属于本项目,更新只动围栏内」);**绝不复用 `psm:` 前缀**(职责不同:psm = 状态机投影,hb = 落装内容)〔psm 围栏先例 + W00 #6 不覆盖语义〕
- [X] **8 能力探测对接契约**:本 skill 读 project-state host 档案(`harness/state/state.json` 的 `host` 顶层键)——探测原语调用 project-state(或在无状态机项目降级为直接探测三能力位);探测结果回写 host 档案走 project-state 更新原语,本 skill 不直写 state.json〔L0 #8 调用不重造 + ADR-0028 探测权威〕

### C · 全局选型 + 被否决项

- [X] **9 矩阵格式选型 json(被否决:yaml/md 表格)**:json = role-rules.json 先例 + 可被 sync-check 直接读(yaml 需解析依赖);md 表格人读友好但机器解析脆(含 `|` 转义)。人读需求由矩阵内注释字段 + 使用指引承载〔选型表含被否决列要求〕
- [X] **10 落装产物落点**:三件产物(落地清单/探测报告/使用指引)落**目标环境项目根** `harness/bootstrap/`(哈,注意:落装目标项目若已有 harness/ 则并入,无则建)——不落本仓〔ADR-0011 硬编码 harness 精神外推 + 产物属于宿主项目〕
- [X] **11 最小切片名单五 skill 锚定**:design-questionnaire / grill-questionnaire / long-running-agent / retro-questionnaire / action-questionnaire(主路径五环节闭环成员;横切五件不在最小切片)〔README 主路径 + W01-Q2〕

### D · 部署运维(落装流程序)

- [X] **12 落装流程七步序**:①模式判别(探测三源)→ ②能力探测(三能力位+降级矩阵定档)→ ③粒度问人(三档)→ ④skills 分发(diff 前置+软链/拷贝)→ ⑤入口文档(全局 confirm→项目级)→ ⑥产物三件落盘 → ⑦使用指引(按受众裁剪)——顺序依据:先探后装、先全局后项目、产物最后汇总〔L0 场景 1 展开〕
- [X] **13 升级提醒义务机制**:拷贝安装(非软链)的宿主,体检/补装时比对矩阵记录的源版本 vs 本仓当前 HEAD → 落后即在差距清单首行提示「git pull 后重拷或转软链」;软链安装自动跟进免提醒〔W00 #7 + L0 场景 3〕

### E · ADR 识别(三条件核对)

- [X] **14 立新 ADR-0030(第 11 个 skill 入库与三邻边界)**:内容 = 家族 10→11 + 边界三分(host-bootstrap 对外落地 / doctor-harness 对内治理 / project-state 探测权威)+ 多锚改造决策 + 家族计数全仓联动义务(CLAUDE/README/CONTEXT/方法论 §3.3.1/en 镜像,ADR-0028 同款五处联动清单);三条件核对:① 跨 skill 生态位决策(非局部)✅ ② 长期约束(家族成员集)✅ ③ 多方案取舍(单 skill vs 拆装/引导两 skill)✅〔ADR-0028 第 10 个先例 + ADR 三条件〕
- [X] **15 问卷/入口文档 i18n 义务注记**:本 skill 产物(使用指引)按目标环境语言产出(跟随用户语言),不进本仓 TRANSLATABLE 白名单;SKILL.md 本体**进白名单**(en 镜像义务,与家族 10 skill 同批)〔ADR-0025 白名单机制〕

## 补充声明

<任何想补充的话……没有就留空。agent 处理时必读>(空)

---

## 处理报告(2026-11-01,agent 生成)

**preview 统计**:勾选采纳 15 / 取消(留空) 0 / 转 W01 正式题 0;opt-in 开关 = 关(无预勾);单向门气质要点 0(契约层无单向门;#7 hb 围栏格式与 #10 产物落点均常规)。

**全采处置**:零留空 + 骨架必答项已被 #1–#15 完整覆盖(模块表/接口契约/选型被否决/部署序/ADR 三条件核对),按 state-sqlite L1 先例(15/15 全采直接定稿)**不生成 W01**,直接定稿 L1 + 随批落 ADR-0030(#14 裁决)。

**逐题去向**:全部采纳 → L1-contract-host-bootstrap.md 对应节——#1/#2/#3 → 模块与边界;#4–#8(+#3 判据表)→ 接口契约;#9/#10/#11 → 全局选型+被否决项;#12/#13 → 部署运维;#14 → ADR-0030 落盘;#15 → L1 i18n 义务注记 + ADR-0030 联动清单。

**Codex 种子状态裁决**(#4 内含项):采纳「全 verified 或 Codex skills 路径标 unverified」的开放措辞 → 定稿取**后者**(Codex skills 路径 = unverified——2026-04 有发现回归报道,从严;入口文档/AGENTS.md 分层发现 = verified,codex debug agents-md 官方文档锚)。台账项 2(codex 路径)随此转为「L2 dogfood 实测销项」。

**未验证假设台账**:无新增;存量 3 项中 dsh/pi/hermes 画像(不进矩阵,走 #5 协议,无阻塞)与 codex skills 路径(矩阵标 unverified,L2 实测)均已获承载位。

**状态机更新**:L1 层文件 + ADR-0030 register(实体 +2)+ W00 归档路径迁移(实体净 +1)+ 树 note 更新(L1 定稿);meta.next → L1 层闸门。

