---
mode: feature
wave: 0
stage: L1-contract
created: 2026-11-01
status: archived
---
# 问卷 feature-state-sqlite L1-contract W00 · Preview(决策默认值 yes/no 速答)

> **本波是 preview 预答层**(独立 wave 0):把 AI 有明确默认倾向的决策点逐条列出,人只做 yes/no 速答。
>
> **作答规则**:
>
> - **预勾选 = opt-in 开关**(opt-in 默认关):未启用时全部 `[ ]`,人逐条作答;勾 `[x]` = 采纳默认
> - **取消勾选(留空)= 不采纳** → 该要点转入 W01 单独拷问
> - **单向门要点永不预勾**(本波无单向门)
> - 本波**不用 🤔**;真定不了 → 留空转 W01
> - 若"大体同意但要改一两处" → 取消勾选,转 W01 时给自定义值
>
> 默认来源标注于〔〕。上游已定前提(L0 硬约束,本波不再盘问):写介质信任锚定位 / 全原语经 db + re-import / state.json 机械导出 / 三重契约不变 / 验收五条 / 风险四条。

## 决策默认值清单

### A · 模块与边界(新增 / 修改哪些)

- [X] **1 新工具 = 独立脚本 `scripts/state-db.py`**:子命令 `init / register / update / retire / batch-scan / query / export / re-import`;与 state-check.py 职责分离——check 只读断言,db 脚本 = CRUD + 导出,不合并〔ADR-0028 四邻边界先例 + 单一职责〕
- [X] **2 state-check.py 扩断言⑤(语义比对)**:读 db 全表 vs 解析 state.json 逐实体 / 节点 / meta 语义比对(非字节比对,免格式化误报),阻断级;**db 文件缺失 = 提醒并引导 `init`(首次 bootstrap 合法),既存后缺失升阻断**〔W01-Q2 + 断言分级先例〕
- [X] **3 SKILL.md 修订面(中等增量,W01-Q4-C 细化)**:主档结构节加「双轨存储」两三行 + CRUD 节五原语改述「经 db」+ query 行加 `--sql` + 新增 re-import 行 + 断言节加⑤;en 回译同批 + 双侧同步〔ADR-0023 精简分层〕

### B · 接口契约(表 / 约束 / 导出 / 导入 / 查询)

- [X] **4 表结构 = 三表 + 四组 CHECK 枚举(高 stakes)**:`entities(path TEXT PRIMARY KEY, role CHECK IN 10 枚举, lifecycle CHECK IN 草稿/生效/已收口/已退役, freshness_note NULL)` / `tree_nodes(id PRIMARY KEY, type CHECK, title, status CHECK IN 活跃/合并/挂起/废弃, started, ended, links JSON, note)` / `meta(key PRIMARY KEY, value)`——**枚举封闭是特性非缺陷**:新 role 值必须显式迁移 schema(人可见的机械断言本体)〔L0 信任锚目标 + role-rules 现有 10 值实测〕
- [X] **5 悬空引用校验 = 应用层非 SQL trigger**:工具写接口内校验(tree 节点引用的设计套目录存在 / feature id 在 feature_list)——v0 复杂度控制,trigger 不用〔W01-Q3 注入演示第③条对应〕
- [X] **6 导出协议 = 原子单向 + 写后必导出**:写操作与导出同事务(写表 → 读全表 ORDER BY 保键序 → `json.dumps(indent=2, ensure_ascii=False)` → 临时文件 + rename 原子替换);**不依赖人记得跑 export**——工具内建〔L0 验收②往返幂等 + 键序稳定硬约束承接〕
- [X] **7 re-import 语义 = json 全量覆盖 db + 拒绝窗口**:手编 state.json(兜底通道)后全量回流;db 存在未导出写事务时(单写者下极小窗口)拒绝执行并升人裁决〔W01-Q1.1-C「内容冲突升人」的操作化〕
- [X] **8 `query --sql` = 只读连接**:连接即 `PRAGMA query_only=ON`,仅 SELECT;直连持久 state.db(不建副本)〔防查询路径误写 = 机械断言延伸〕

### C · 全局选型

- [X] **9 journal = WAL + busy_timeout=5000**:读写不互斥(query 与写并发安全);`state.db-wal` / `state.db-shm` 随 db 一并 gitignore〔SQLite 标准实践〕
- [X] **10 schema 迁移 = `PRAGMA user_version` 整数递增**:不引第三方迁移框架(零依赖铁律,W00-#6)〔SQLite 惯例〕

### D · 部署运维

- [X] **11 落位与忽略**:`harness/state/state.db`(+ wal/shm)进 `.gitignore`;gitignore 理由 = **可从 git 里的 state.json 重建 + 二进制不进 git**(措辞区分:db 是写介质非派生物);HARNESS-RULES §六 harness/state/ 类目同步改述(双侧同步 + doctor-harness CHANGELOG)〔W00-#4 + HARNESS-RULES 治理〕
- [X] **12 bootstrap 与升级**:`init` = 从现有 state.json 一次性导入建库(本仓 316 实体实测规模);schema 变更 = user_version 对照 + 显式迁移子命令〔部署运维最小必含〕
- [X] **13 六门影响清单**:desensitize(二进制不扫,零改)/ sync(SKILL.md 双侧)/ i18n(en 回译)/ harness-check(state/ 新文件布局)/ audit(零改)/ state-check(⑤扩展)——提交前六门全绿为基线〔L0 验收⑤〕

### E · ADR 识别(L1 收口)

- [X] **14 ADR-0029 正式落盘**:`harness/adr/0029-sqlite-write-medium-trust-anchor.md`——四方评估(JSON 单主档 / 只读投影 / 可选主档 / 写介质信任锚,前三方记否决理由)+ 背景直引 W00 补充声明原文 + 决策(表 / 导出 / re-import / 断言⑤)+ 回退预案节;与 ADR-0027 互相引用不追写〔W01-Q6-C + ADR 治理先例〕

### F · 契约项声明

- [X] **15 下层硬约束清单**:表结构三表 / 四组 CHECK 枚举 / 原子导出协议 / re-import 语义 / query_only / 断言⑤判据 = 实现期硬约束;L0 验收五条继续全链有效——本层导览块「契约项声明」按此落盘〔STAGE-SKELETONs L1 模板〕

## 补充声明

<任何想补充的话……没有就留空。agent 处理时必读>

---

## 处理报告(2026-11-01,agent 生成)

**preview 统计**:勾选采纳 15 / 取消(留空)0 / 转 W01 0;opt-in 关;单向门 0。

**逐题去向**:15/15 全部采纳 → L1-contract 六节(#1–3 模块与边界 / #4–8 接口契约 / #9–10 选型 / #11–13 部署运维 / #14 ADR-0029 / #15 契约项声明);补充声明空。

**采纳值自洽性修正(协议 2,重要留痕)**:#4「表结构三表」无法承载 state.json 四顶层中的 `host`——导出丢 host 即违反 L0 验收②(db↔state.json 往返幂等)。按层间裁决协议(上层契约优先于下层细节)修正为**四表**(增 `host_profiles`)+ meta 键承载 `mainline / host_detected_at / host_current`。修正非新决策,是采纳值与上游验收的自洽性修复;已写入 L1 导览块与选型表,L1 层闸门明示人复核。

**新增/更新文件**:`harness/design/state-sqlite/L1-contract-state-sqlite.md`(六必含全:模块与边界 / 接口契约含 DDL 与子命令表 / 全局选型含被否决列 / 部署运维 / ADR 识别三条件核对 / 导览契约项声明);`harness/adr/0029-sqlite-write-medium-trust-anchor.md`(四方评估 + 回退预案,accepted);状态机同步。

**逃生舱处置**:无(15/15 显式采纳)。

**下一波候选**:无——L1 六必含全覆盖 + 动态盲点清零(四表修正已闭环),出覆盖清单过层闸门;闸门过 → design-Q 收尾面板(四问)。

**本层覆盖度**:L1 六必含全覆盖;W00 单波收口。
