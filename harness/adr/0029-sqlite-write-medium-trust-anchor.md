# ADR-0029: SQLite 写介质信任锚(state-sqlite)

- 状态:accepted(2026-11-01,state-sqlite design-Q L0-W01 Q1-C + L1-W00 #14 人裁决)
- 决策日期:2026-11-01

## 背景

project-state 状态机以 `harness/state/state.json` 为唯一机读主档(ADR-0027),其文本性承载三重契约:git diff 可读(键序稳定硬约束)/ 手编兜底(人写双通道)/ 无锁 git 合并(json 冲突 = 升人信号)。现有 query 原语只能逐条扫、无聚合能力。

用户发起「升级项目状态机为基于 sqlite 的数据库,相当于一个可选功能」,并在 L0 问卷补充声明中给出深化动机(原文直引):「需要充分考虑 md 版项目状态机存无两种情况和数据库记录、AI 写 md 可信度的问题,我采用数据库的一个考虑就是用机械断言对抗 AI 幻觉」——状态文本由 AI 写,正确性依赖 AI 自觉,缺写入口机械防线。

环境实测(2026-11-01):python 3.12.9 + sqlite3 标准库(sqlite 3.54.0)建库/查询跑通;`.db` 二进制文件 git diff 不可读、不可手编、不可文本合并——三重契约全破,故**任何直接以 SQLite 为主档的形态均不可行**。

## 决策

**SQLite = 写介质信任锚 + 查询投影;state.json 保持唯一主档地位不变。**

1. **写路径经 db 受约束接口**:CRUD 全原语(register / update / retire / batch-scan)经 `scripts/state-db.py` 写 SQLite——schema CHECK 枚举(非法 lifecycle / role / status / type)、主键唯一(重复路径)、应用层悬空引用校验,幻觉值在写入口被机械拒绝。
2. **state.json 由 db 机械导出**(覆盖式,「写后必投影」内建——写事务 COMMIT 后原子替换 state.json 并同批重生成 state.md + 刷两处 psm 围栏,三重派生物零手工,grill-Q R4):git diff 可读 / 手编兜底 / 无锁合并三重契约由导出保持;导出格式与现手工格式逐字节同构(键序模板 + DDL 从实际数据反推,grill-Q R1/R2)。**分叉窗口诚实声明(grill-Q R3)**:db COMMIT 与文件 rename 不在同一原子域,崩溃级窗口存在;防线 = 断言⑤提交前语义比对可检出 + `init`/`re-import` 可恢复,不做过强的「永不分叉」声明。
3. **re-import 兜底回流**:手编 state.json(铁律保留)后全量覆盖 db;db 存在未导出写事务时拒绝并升人。
4. **`query --sql` 只读连接**(query_only),提供过滤 / 聚合能力。
5. **断言⑤**:state-check 增 db ↔ state.json 语义比对(阻断级);「可选」= 无显式开关,命令恒在,采用度由使用行为表达(小项目不用 = 天然不启用)。
6. **表结构四表 + meta 键**(entities / tree_nodes / meta / host_profiles;L1-W00 #4「三表」因无法承载 host 顶层被自洽性修正为四表,上层验收优先)。

## 替代方案(被否决)

- **维持 JSON 单主档现状**:无约束无查询——正确性防线停留在「AI 自觉 + 事后断言」,不回应补充声明的写入口防线诉求。
- **SQLite 只读投影**(db 由 state.json 派生 + 一致性断言):派生同源,state.json 内容幻觉随派生进库,断言只抓 db 过期不抓内容错——对抗幻觉能力名存实亡。
- **SQLite 可选主档**(项目级切换,db 为主 json 为投影):二进制破三重契约(git diff / 手编 / 合并),契约级重构代价不成比例。
- **JSON Schema 事后校验**(state.json 保持直编 + `jsonschema` 校验,grill-Q R6 补评):事后非当时——幻觉值已落盘、检出时可能已被读;无查询能力;仍是「AI 自觉跑校验」(依赖记得跑,与旧模式同构)。工具链成本近零是其唯一优势,不足以补偿。
- **SQL trigger 悬空引用校验 / 字节级断言比对 / 第三方迁移框架**:分别败于 v0 复杂度 / 格式化误报 / 零依赖铁律(见 L1 选型表)。

## 后果

- (+) 写入口机械断言:AI 幻觉值(非法枚举 / 重复路径 / 悬空引用)在写入时被拒,防线从「事后」前移到「当时」;L0 验收含三条注入拒绝实证。
- (+) SQL 过滤 / 聚合查询能力;git 里的 state.json 恒为 db 恢复点,信任环闭合(db 损坏 → init 重建)。
- (−) 新增工具链维护面(state-db.py + 断言⑤ + SKILL.md / HARNESS-RULES 修订 + en 回译);写操作多一跳(db → 导出)。
- (−) 「AI 绕过 db 直编 JSON」旁路永远存在(文本可编辑),防线 = 断言⑤ + 导出器 diff 拒绝静默覆盖——旁路为已知缺口,记 L0 风险④。
- (−) 两个核心价值主张(对抗幻觉 / 查询采用率)尚无实战证据——OD-34 观察中。

## 回退预案

**触发信号**(对齐 OD-34 重访触发):实现落地后约束误拒连续 2 次(合法写入被挡)/ 导出器缺陷致 state.json 损坏实锤 / 落地后 ≥30 天查询零使用 / 维护成本感知超预期(人反馈)。

**回退步骤**(任一触发 → 人裁决后执行):① 写路径一次性切回 JSON 直编(state-db.py 降级为仅 `query --sql`,或整件退役)② db 降级只读投影或删除(断言⑤相应调整)③ state-check 断言⑤保留(若 db 仍存)或移除(若退役)④ 回退事实记 STATUS-LOG + 本 ADR 追记回退注记。三重契约全程不受影响(state.json 从未离开 git)。

## 关联

- 来源:[state-sqlite L0](../design/state-sqlite/L0-vision-state-sqlite.md) / [L1](../design/state-sqlite/L1-contract-state-sqlite.md) 设计套 + [L0-W00 补充声明](../questionnaires/archive/state-sqlite/feature-state-sqlite-L0-vision-w00.md)。
- 相关:[ADR-0027](0027-unified-state-model-projection-oneway.md)(统一状态模型——本 ADR 是其写路径的信任强化,投影单向化不变)/ [ADR-0028](0028-project-state-skill-family-tenth.md)(project-state skill 边界)/ [OD-34](../../docs/OPEN-DECISIONS.md)(db 轨 dogfood 有效性,观察中)。
