# project-state · CHANGELOG(项目侧历史层)

## 2026-12-18 · 树组 merge 新增 CONTEXT 与总览联动微钩(cross-host 批次 4 ①)

- **变更**:[SKILL.md](SKILL.md#crud-原语) 树组 `merge` 补入 1 句提醒型微钩——阶段收口合并时提醒核对 `CONTEXT.md` 词汇表并委托 `proj-overview` 刷新人读总览(保持单责边界,未引入虚构命令行子命令);同步更新 `en/skills/project-state/SKILL.md` 并分发至 4 宿主。
- **出处**:[L2-build-batch3-4](../../harness/design/cross-host-meta-methodology/L2-build-batch3-4.md) + [grill W01](../../harness/questionnaires/archive/cross-host-meta-methodology/grill-cross-host-meta-methodology-batch3-4-w01.md)(R1)。

## 2026-12-11 · state.md 去全量裸表瘦身(双模信息架构 · ADR-0034)

- **变更(裁决/修订)**:升级 [scripts/state-db.py](scripts/state-db.py) 的 `build_state_md()` 与 [SKILL.md](SKILL.md#主档结构harnessstate-双轨) 描述——移除 `state.md` 中近 400 行全量常态「生效」文件路径裸表(归 `state.json` 与 `query --sql` 承载),`state.md` 聚焦展示概览分布(含 `role` 与 `lifecycle` 统计)、需关注/非标准或带特别注记实体表、演进状态树与宿主能力档案。
- **影响**:[SKILL.md](SKILL.md#主档结构harnessstate-双轨) / [scripts/state-db.py](scripts/state-db.py)。
- **出处**:`grill-with-docs` 路线 A Q1 用户裁决 + [ADR-0034](../../harness/adr/0034-dual-modality-info-architecture-and-overview-v3.md)。

## 2026-12-08 · 跨宿主纯度迁移、双锚脚本调用与三档裁剪(cross-host P4b / F089)

- **变更(先迁后删 · ADR-0024)**:① 将 [SKILL.md](SKILL.md) 中历史实测日期(`2026-10-28`)、`../../` 仓外链接及硬编码 `CLAUDE.md` 留存于本 CHANGELOG 既有条目及 DESIGN.md 后从分发正文移除；② 压缩 `description` 至 ≤220 字（剔除 ADR 编号与相对链接），将脚本调用统一改为 `python3 <当前 skill 所在目录>/scripts/{state-db,state-check}.py`（双锚定位），更新 `psm:` 投影描述为动态非指针入口与三档治理裁剪（轻量跳过 / 标准可选 / 严格强制 + 断言）。
- **出处**:[L1 §2.5/§2.7–§2.8](../../harness/design/cross-host-meta-methodology/L1-contract-cross-host-meta-methodology.md) + [L2 P4b](../../harness/design/cross-host-meta-methodology/L2-build-batch1-2.md) + F089。

## 2026-11-01 · SQLite 写介质信任锚修订(state-sqlite F063;ADR-0029)

- **变更**:SKILL.md 中等增量六处(en 同批回译):① 主档结构节改「双轨」——新增 `state.db` 条目(SQLite 写介质:CRUD 唯一写入口,CHECK 枚举/主键/悬空引用机械拒幻觉值;state.json 机械导出,唯一主档与三重契约保持;命令恒在无显式开关,`.gitignore` 承载);② CRUD 实体组改述「经 `state-db.py` 受约束写入口,写后必投影三件套」,未启用 db 的项目 = AI 直改 state.json(与手编兜底同源);③ `query --sql`(query_only 只读,仅 SELECT);④ 新增 `re-import` 原语行(手编回流;db 有未导出事务拒绝升人);⑤ 断言节加⑤(db↔state.json 一致性,阻断;db 缺失提醒引导 init,.gitignore 声明后升阻断);⑥ 投影协议节注记「围栏与 state.md 刷新由 export 写后投影承担(时间戳=generated_at 单源)」。
- **原因**:state-sqlite feature 实现期 P3(规格 [L1 契约](../../harness/design/state-sqlite/L1-contract-state-sqlite.md)「模块与边界」);ADR-0029 写介质信任锚裁决;工具落地 = scripts/state-db.py 八子命令(F060–F062)。
- **背景**:F060 DDL 反推+init / F061 CRUD+导出三件套+re-import(幻觉注入四条拒绝实证) / F062 query --sql+断言⑤(selftest 14 用例)。dogfood 有效性观察 = OD-34。

## 2026-10-28 · 入库(家族第 10 个 skill;project-state-machine P5/F058)

- **变更**:skill 本体入库(SKILL.md + DESIGN.md + CHANGELOG.md 项目侧 + FORK-NOTES.md 双侧 + en 回译);全局侧分发洁净形态;家族 9→10 全仓联动(CLAUDE.md 两节 / philosophy_v7 计数句 / practical_v1 计数与 §8.3 表 / README 结构树与计数 / 方法论 §3.3.1 路由表 / CLAUDE 协作图 / CONTEXT 家族节 / en 镜像 / TRANSLATABLE 扩容)。
- **原因**:project-state-machine feature 实现期 P5(规格 [L2](../../harness/design/project-state-machine/L2-build-project-state-machine.md));ADR-0028 入库裁决;OD-30 重访触发②命中。
- **背景**:P0 hooks 实测(runner 未生效,回退主线承载)→ P1 状态机自举(35 实体)→ P2 state-check.py 四断言(自测 10/10)→ P3 投影两处落地 → P4 五件家族 skill 集成修订(引擎零改动)→ P5 本条。完整时间线见 `.claude/claude-progress.txt` 与 git log。
