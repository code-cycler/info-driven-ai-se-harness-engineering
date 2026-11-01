# L1-contract-state-sqlite.md · 状态机 SQLite 信任锚与查询投影(state-sqlite)

> 导览:① 位置与职责 = 契约层(L1-contract)——跨实现阶段稳定的架构骨架:表结构 / 约束 / 子命令接口 / 导出与回流协议 / 断言⑤判据 / 部署运维 ② 覆盖:L1-W00(15/15 采纳,零留空;含一处采纳值自洽性修正见下)+ grill-Q R1–R9 回灌 ③ 上下游:继承 L0 验收六条(全链硬约束)+ L0 硬边界(六不做);约束实现期(long-running 从本层反推 feature_list) ④ **契约项声明(下层硬约束)**:表结构四表(示例 DDL,以反推为准)+ CHECK 枚举 / 导出协议(写后必投影三件套 + 键序模板 + COMMIT→rename)/ re-import 语义 / query_only / 断言⑤判据 / gitignore 落位——实现期不得偏离;偏离走 ADR-0021 治理性偏差路径。
> **采纳值自洽性修正(协议 2,上层契约优先)**:L1-W00 #4 采纳值「表结构三表」无法承载 state.json 四顶层中的 `host`(导出丢 host 即违反 L0 验收②往返幂等)——修正为**四表**(增 `host_profiles`),`mainline` / `host_detected_at` / `host_current` 以键值入 `meta` 表。修正非新决策,是采纳值与上游验收的自洽性修复;L1 层闸门明示人复核。
> **grill-Q 压测回灌(2026-11-01,R1–R9,全 B 采纳)**:R1 DDL 反推重生成(下节 DDL 降为示例)/ R2 导出键序模板 / R3 导出顺序 COMMIT→rename + 分叉声明弱化 / R4 export 升级「写后必投影」三件套 / R5 meta 补 `last_export_hash` / R7 同工作树并发警告 / R9 role 推断引擎入模块表——详见 [grill-state-sqlite-w01 归档件](../../questionnaires/archive/state-sqlite/grill-state-sqlite-w01.md)。
> 来源问卷:[L1-W00](../../questionnaires/archive/state-sqlite/feature-state-sqlite-L1-contract-w00.md)(尾部附处理报告全文);上游 [L0](L0-vision-state-sqlite.md)。

## 模块与边界(新增 / 修改哪些)

| 模块 | 动作 | 职责一句话 |
|---|---|---|
| `scripts/state-db.py` | **新增** | db CRUD + 导出三件套(state.json / state.md / psm 围栏)+ re-import + `query --sql`(八子命令);唯一写入口 |
| state-db.py 内置 role 推断引擎 | 新增(函数级) | 读 role-rules.json(exact 前置 + prefix 前缀匹配,首条命中;顺序 = 优先级),register 缺省 role 的推断来源 |
| `scripts/state-check.py` | 修改 | 增断言⑤(db ↔ state.json 语义比对);其余四断言不动 |
| `harness/state/state.db` | 新增(gitignored) | 受约束写介质(四表 + CHECK) |
| `skills/project-state/SKILL.md` + en | 修订(中等增量) | 双轨存储两三行 / CRUD 五原语改述「经 db」/ query `--sql` / re-import 行 / 断言节加⑤ / 投影协议节注记「围栏刷新由 export 承担」 |
| `.gitignore` | 修改 | `state.db` + `state.db-wal` + `state.db-shm` |
| `skills/doctor-harness/HARNESS-RULES.md` §六 | 修订(双侧同步) | harness/state/ 类目改述:db 是写介质非派生物,gitignore 理由 = 可从 git 里 state.json 重建 + 二进制不进 git |

**不碰**:state.json 四顶层 schema(`schema_version` 不动)/ feature_list.json / 其余五门脚本内部 / 投影围栏协议(psm 不变——导出器产出的 state.json 格式与现手工格式逐字节同构:indent=2、ensure_ascii=False、尾换行)。

## 接口契约(硬约束)

### 表结构(`PRAGMA user_version = 1`;**示例 DDL——实现期第一步从 state.json 实际数据反推生成,R1**;F060 反推已回灌两差异:① `host_profiles` 增 `ord` 列——profiles 键序(zcode→claude-code→unknown)非字典序,导出格式契约须有列承载;② 现主档无尾换行,导出器不加 `'\n'`——下文导出协议第 3 步的「+ '\n'」以反推为准删除,「逐字节同构」优先)

```sql
CREATE TABLE entities (
  path           TEXT PRIMARY KEY,
  role           TEXT NOT NULL CHECK (role IN ('核心状态','治理','方法论 canonical','设计套','问卷','代码','脚本','镜像','归档','其他')),
  lifecycle      TEXT NOT NULL CHECK (lifecycle IN ('草稿','生效','已收口','已退役')),
  freshness_note TEXT
);
CREATE TABLE tree_nodes (
  id          TEXT PRIMARY KEY,
  type        TEXT NOT NULL CHECK (type IN ('feature','stage','branch')),
  title       TEXT NOT NULL,
  status      TEXT NOT NULL CHECK (status IN ('活跃','合并','挂起','废弃')),
  started     TEXT NOT NULL,
  ended       TEXT,
  links       TEXT,        -- JSON 对象字符串;结构由应用层校验
  note        TEXT,
  merged_into TEXT         -- merge 语义字段(节点并入 mainline 时记录)
);
CREATE TABLE meta (
  key   TEXT PRIMARY KEY,
  value TEXT NOT NULL
);
CREATE TABLE host_profiles (
  name         TEXT PRIMARY KEY,
  profile_json TEXT NOT NULL   -- 整档案 JSON 列式:宿主档案字段异构(zcode hooks 为 dict、unknown 仅 degrade),固定列装不下
);
CREATE INDEX idx_entities_role ON entities(role);
CREATE INDEX idx_entities_lifecycle ON entities(lifecycle);
```

- **R1 反推规则**:实现期第一步 = 脚本扫描 state.json 全部字段集生成/校验 DDL(「数据定 schema」);本节 DDL 降为示例,字段集与实际不符时以反推为准;往返幂等测试即 schema 完备性的自动检测(导出丢字段 = 字节立即不等,原型实测验证该机制有效)。
- meta 表固定键:`schema_version / generated_at / status_line / next / description / source_of_truth / bootstrap / mainline / host_detected_at / host_current / last_export_hash`——`mainline` 与 host 元信息以键值承载(修正项,见导览);`last_export_hash` = 每次导出时更新的导出内容 SHA-256 前 12 位(与 i18n-check 同口径),re-import 拒绝窗口的检测依据(R5)。
- **枚举封闭 = 机械断言本体**:新 role / lifecycle / status / type 值必须先迁 schema(`PRAGMA user_version` 递增 + 显式迁移),人可见。

### 子命令接口(state-db.py)

| 子命令 | 入参 | 行为 | 错误码语义 |
|---|---|---|---|
| `init` | (默认读 `harness/state/state.json`) | 建库 + 全量导入 + 首导出;库已存在且与 json 一致 = no-op 成功 | `1` 库已存在且有未导出事务(拒绝覆盖,升人) |
| `register` | `<path> [--role R] [--freshness-note N]` | 插入实体(role 缺省按 role-rules 推断)后**自动导出** | `2` 重复路径(PK 拒绝)/ 非法 role(CHECK 拒绝)——退出码区分约束类型 |
| `update` | `<path> <field=value>...` | 更新字段后自动导出 | `3` 实体不存在;`2` 非法值(CHECK) |
| `retire` | `<path>` | `lifecycle→已退役`(标记非删除)后自动导出 | `3` 不存在 |
| `batch-scan` | `[paths...]`(缺省 = 全仓扫描) | 批量 register;输出「已登记 / 新登记 / 拒绝明细」报告 | 聚合退出码(任一 `2` 即 `2`) |
| `query` | `--sql "SELECT ..."` | 只读连接(`PRAGMA query_only=ON`)直连 state.db,结果按表格输出 | `4` 非 SELECT / SQL 语法错 |
| `export` | (无) | 导出三件套:state.json + state.md 重生成 + 两处 psm 围栏刷新;内容无差异 = no-op 提示 | `5` 导出异常(临时文件清理后退出) |
| `re-import` | (无) | json 全量覆盖 db(容忍键序;末次导出 hash 存 meta,db 有未导出事务 = hash 不匹配 → 拒绝) | `6` 未导出事务在位(升人) |

### 导出协议(原子单向,写后必投影三件套)【硬约束,R2/R3/R4】

1. 写事务 `BEGIN IMMEDIATE` → 执行写操作 → `UPDATE meta SET value=<now> WHERE key='generated_at'` → `COMMIT`;
2. COMMIT 成功后:读全表(`entities ORDER BY path` / `tree_nodes ORDER BY id`)构造四顶层 dict——meta 按**固定语义键序模板**组装(导出器常量:`schema_version → generated_at → description → source_of_truth → bootstrap → next → status_line`,新键追加在尾;键序是格式契约不是数据,R2);
3. `json.dumps(dict, ensure_ascii=False, indent=2)`(无尾换行——现主档 0 尾换行,F060 实测;原文字「+ '\n'」与现实不符,以反推为准)写临时文件 → `os.replace` 原子替换 `state.json`;同批更新 `last_export_hash`;
4. **投影三件套(R4)**:同批重生成 `state.md`(覆盖式)与刷两处 psm 围栏(TODO 头部 / CLAUDE 状态节,内容 = 指针行 + 自声明行(时间戳 = `generated_at` 单源)+ 当前状态行 + 下一步行)——「写后必导出」升级为「写后必投影」,state.json / state.md / psm 围栏三重派生物零手工。
- **分叉窗口声明(R3,诚实弱化)**:db COMMIT 与文件 rename 不在同一原子域,崩溃级分叉窗口存在(崩溃在 COMMIT 后 rename 前 = db 新 json 旧,安全侧——db 恢复源恒新);防线 = 断言⑤每次提交前语义比对可检出 + 恢复路径 = `init` 重建或 `re-import`;「窗口可检出 + 可恢复」≠「永不分叉」,不做过强声明。

### 悬空引用校验(应用层,非 SQL trigger)

写接口内校验:tree 节点 `links` 引用的设计套目录存在、`feature_list` 引用的 feature id 存在(对齐断言④既有语义);v0 不用 trigger。

### query 只读【硬约束】

连接即 `PRAGMA query_only=ON`——查询路径任何写操作被 SQLite 机械拒绝;仅 SELECT 语句通过。

## 全局选型(含被否决项)

| 选型点 | 采纳 | 被否决 | 理由 |
|---|---|---|---|
| journal 模式 | **WAL + busy_timeout=5000** | rollback journal | 读写不互斥,query 与写并发安全 |
| schema 迁移 | `PRAGMA user_version` 整数递增 | 第三方迁移框架 | 零依赖铁律 |
| 悬空引用校验 | 应用层(写接口内) | SQL trigger | v0 复杂度控制 |
| 断言⑤比对 | 语义比对(解析后逐项) | 字节比对 | 免格式化差异误报 |
| 表数 | 四表 + meta 键 | 三表(W00 原采纳值) | 三表丢 host 顶层,违反 L0 验收②(自洽性修正) |

## 部署运维

- **bootstrap**:本仓启用 = `state-db.py init`(从现 state.json 一次性建库导入,317 实体规模,实测毫秒级建库预期);
- **升级**:`user_version` 对照——不匹配即提示显式迁移子命令,拒绝静默降级打开;
- **恢复演练**(OD-34 证据源):db 损坏 / 丢失 → `rm state.db*` → `init`(从 git 里 state.json 重建)——恢复源唯一且恒在 git;
- **并发**:单写者约定(同一时刻一个写者);`BEGIN IMMEDIATE` + busy_timeout 兜底;多会话(隔离场景)= git 合并 state.json 后 `re-import`;**同工作树多会话(R7,实测活证据在案)**:同一未提交 state.json 后写覆盖前写,git 无保护——警告双开写状态机区;策略 = 每批状态机更新立即 commit(提交即锚点,可 checkout 恢复)+ 断言③(会话改动登记率)天然暴露他方产物;
- **六门影响**:desensitize 零改(二进制不扫)/ sync(SKILL.md 双侧)/ i18n(en 回译)/ harness-check(state/ 布局)/ audit 零改 / state-check(⑤扩展)。

## ADR 识别(三条件核对)

[ADR-0029](../../adr/0029-sqlite-write-medium-trust-anchor.md):① 跨实现阶段稳定(表结构/协议是写路径架构)✅ ② 影响 skill 家族与断言体系(SKILL.md + state-check)✅ ③ 高代价返工(写路径切换是信任架构级变更)✅——三条件全中,ADR 落盘与本层同批。

## 实现期备注

本 feature 无 L2;long-running 从本层「接口契约」+「模块与边界」反推 feature_list(预期粒度:DDL 反推脚本 + 工具脚本 / 断言⑤ / SKILL.md+HARNESS-RULES 修订 / bootstrap+验收六条 demo)。L0 验收六条(注入演示 / 往返幂等 / 查询一致性 / 主档零改动 / 六门 / 崩溃注入)即实现期 DoD 基底。
