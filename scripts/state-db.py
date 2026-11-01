#!/usr/bin/env python3
"""state-db.py · 项目状态机 SQLite 写介质信任锚(ADR-0029 / state-sqlite L1 契约)

db = CRUD 唯一写介质(schema CHECK 枚举 + 主键唯一机械拒幻觉值);
state.json 由 db 机械导出,保持唯一主档地位(三重契约:git diff 可读 / 手编兜底 / 无锁合并)。

F060 范围:DDL(实际数据反推)+ 导出器 + init 子命令(建库导入 + 首导出验证 + 幂等 + 未导出事务拒绝)。
后续 feature 增写路径(F061)/查询与断言⑤(F062),规格见 harness/design/state-sqlite/L1-contract-state-sqlite.md。
退出码:0 成功 / 1 init 拒绝(库既存且有未导出事务,或 json 与 db 分叉) / 5 导出异常。
"""

import argparse
import hashlib
import json
import sqlite3
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DB_VERSION = 1

# ---- DDL(蓝本 = L1 示例,已按 state.json 实际数据反推校准;差异留痕) ----
# 反推差异 1(2026-11-01 实测):host_profiles 增 ord 列——profiles 键序(zcode→claude-code→unknown)
#   非字典序,是导出格式契约的一部分,必须有列承载,否则导出丢序、往返幂等失败(「数据定 schema」,grill-Q R1)。
DDL = """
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
  links       TEXT,
  note        TEXT,
  merged_into TEXT
);
CREATE TABLE meta (
  key   TEXT PRIMARY KEY,
  value TEXT NOT NULL
);
CREATE TABLE host_profiles (
  name         TEXT PRIMARY KEY,
  profile_json TEXT NOT NULL,
  ord          INTEGER NOT NULL
);
CREATE INDEX idx_entities_role ON entities(role);
CREATE INDEX idx_entities_lifecycle ON entities(lifecycle);
"""

# ---- 导出键序模板(R2:格式契约,不是数据;与现手工格式逐字节同构的保证) ----
# state.json meta 键的固定语义序;模板外新键按字典序追加在尾。
META_KEY_ORDER = ["schema_version", "generated_at", "description", "source_of_truth",
                  "bootstrap", "next", "status_line"]
# db meta 特有键:不进 json 的簿记键 + 从 tree/host 顶层收编的标量(导出时回填原位)。
DB_ONLY_META_KEYS = ["mainline", "host_detected_at", "host_current", "last_export_hash"]

ROLE_ENUM = ('核心状态', '治理', '方法论 canonical', '设计套', '问卷', '代码', '脚本', '镜像', '归档', '其他')
LIFECYCLE_ENUM = ('草稿', '生效', '已收口', '已退役')
TYPE_ENUM = ('feature', 'stage', 'branch')
STATUS_ENUM = ('活跃', '合并', '挂起', '废弃')

EXIT_OK, EXIT_INIT_REFUSED, EXIT_EXPORT_FAILED = 0, 1, 5


# ---- 反推校验(「数据定 schema」:扫描实际字段集/枚举,与 DDL 对比;差异以数据为准并留痕) ----

def scan_and_report(state: dict) -> bool:
    """扫描 state.json 全字段集与枚举,对照 DDL 报告一致性。返回是否全一致(仅提醒,不阻断 init——往返幂等测试才是硬检测)。"""
    problems = []
    ent_keys = set()
    for e in state["entities"].values():
        ent_keys |= set(e)
    expected_ent = {"role", "lifecycle", "freshness_note"}
    if ent_keys - expected_ent:
        problems.append(f"entities 出现 DDL 外字段:{sorted(ent_keys - expected_ent)}(以反推为准,需迁 schema)")

    roles = {e["role"] for e in state["entities"].values()}
    if roles - set(ROLE_ENUM):
        problems.append(f"role 枚举出格:{sorted(roles - set(ROLE_ENUM))}(以反推为准,需扩 CHECK)")
    lcs = {e["lifecycle"] for e in state["entities"].values()}
    if lcs - set(LIFECYCLE_ENUM):
        problems.append(f"lifecycle 枚举出格:{sorted(lcs - set(LIFECYCLE_ENUM))}(以反推为准,需扩 CHECK)")

    node_keys = set()
    for n in state["tree"]["nodes"]:
        node_keys |= set(n)
    expected_node = {"id", "type", "title", "status", "started", "ended", "links", "note", "merged_into"}
    if node_keys - expected_node:
        problems.append(f"tree 节点出现 DDL 外字段:{sorted(node_keys - expected_node)}(以反推为准,需迁 schema)")
    types = {n["type"] for n in state["tree"]["nodes"]}
    if types - set(TYPE_ENUM):
        problems.append(f"节点 type 出格:{sorted(types - set(TYPE_ENUM))}")
    sts = {n["status"] for n in state["tree"]["nodes"]}
    if sts - set(STATUS_ENUM):
        problems.append(f"节点 status 出格:{sorted(sts - set(STATUS_ENUM))}")

    meta_extra = set(state["meta"]) - set(META_KEY_ORDER)
    if meta_extra:
        print(f"  反推注记:meta 存在模板外键 {sorted(meta_extra)},导出时按字典序追加在尾")
    prof_fieldsets = {tuple(sorted(p)) for p in state["host"]["profiles"].values()}
    print(f"  反推扫描:实体 {len(state['entities'])} / 字段集 {sorted(ent_keys)} / 树节点 {len(state['tree']['nodes'])}"
          f" / host 档案 {len(state['host']['profiles'])} 套(字段集 {sorted(prof_fieldsets)},异构→JSON 列式)")
    if problems:
        print("  反推差异(以数据为准,L1 示例 DDL 不合):", file=sys.stderr)
        for p in problems:
            print(f"    - {p}", file=sys.stderr)
        return False
    print("  反推校验:字段集与枚举全部落于 DDL,一致 ✓")
    return True


# ---- 导出器(db → state.json 文本,单向;协议见 L1「导出协议」) ----

def build_export_text(conn: sqlite3.Connection) -> str:
    meta = dict(conn.execute("SELECT key, value FROM meta"))
    out_meta = {}
    for k in META_KEY_ORDER + sorted(set(meta) - set(META_KEY_ORDER) - set(DB_ONLY_META_KEYS)):
        if k in meta:
            out_meta[k] = int(meta[k]) if k == "schema_version" else meta[k]
    entities = {}
    for path, role, lc, fn in conn.execute(
            "SELECT path, role, lifecycle, freshness_note FROM entities ORDER BY path"):
        e = {"role": role, "lifecycle": lc}
        if fn is not None:
            e["freshness_note"] = fn
        entities[path] = e
    nodes = []
    for nid, ntype, title, status, started, ended, links, note, merged in conn.execute(
            "SELECT id, type, title, status, started, ended, links, note, merged_into "
            "FROM tree_nodes ORDER BY id"):
        n = {"id": nid, "type": ntype, "title": title, "status": status, "started": started}
        if ended is not None:
            n["ended"] = ended
        if links is not None:
            n["links"] = json.loads(links)  # json.loads 保原键序,导出键序保真
        if note is not None:
            n["note"] = note
        if merged is not None:
            n["merged_into"] = merged
        nodes.append(n)
    profiles = {}
    for name, pj in conn.execute("SELECT name, profile_json FROM host_profiles ORDER BY ord"):
        profiles[name] = json.loads(pj)
    state = {
        "meta": out_meta,
        "entities": entities,
        "tree": {"mainline": meta["mainline"], "nodes": nodes},
        "host": {"detected_at": meta["host_detected_at"], "current": meta["host_current"],
                 "profiles": profiles},
    }
    # 反推差异 2(2026-11-01 实测):现主档无尾换行(文件以 '}' 结尾)——L1 导出协议写的 "+ '\n'"
    # 与现实不符;「与现手工格式逐字节同构」优先,不加尾换行。
    return json.dumps(state, ensure_ascii=False, indent=2)


def sha12(text: str) -> str:
    """导出内容 SHA-256 前 12 位(与 i18n-check stamp 同口径,R5)。"""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


# ---- db 连接与导入 ----

def open_db(db_path: Path, *, create: bool) -> sqlite3.Connection:
    if not create and not db_path.exists():
        raise SystemExit(f"错误: db 不存在({db_path})——先运行 init 建库")
    conn = sqlite3.connect(db_path, timeout=5.0)
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA busy_timeout=5000")
    v = conn.execute("PRAGMA user_version").fetchone()[0]
    if create:
        if v != 0:
            raise SystemExit(f"错误: db 已存在且 user_version={v},拒绝覆盖(升人裁决)")
        conn.executescript(DDL)
        conn.execute(f"PRAGMA user_version={DB_VERSION}")
        conn.commit()
    elif v != DB_VERSION:
        conn.close()
        raise SystemExit(f"错误: db user_version={v} ≠ 工具版本 {DB_VERSION},拒绝静默打开(显式迁移,升人)")
    return conn


def import_state(conn: sqlite3.Connection, state: dict) -> None:
    with conn:
        for k, v in state["meta"].items():
            conn.execute("INSERT INTO meta VALUES(?, ?)", (k, str(v)))
        conn.execute("INSERT INTO meta VALUES('mainline', ?)", (state["tree"]["mainline"],))
        conn.execute("INSERT INTO meta VALUES('host_detected_at', ?)", (state["host"]["detected_at"],))
        conn.execute("INSERT INTO meta VALUES('host_current', ?)", (state["host"]["current"],))
        for path in sorted(state["entities"]):  # Python 码点序 = SQLite BINARY 序,导出 ORDER BY 同构
            e = state["entities"][path]
            conn.execute("INSERT INTO entities VALUES(?, ?, ?, ?)",
                         (path, e["role"], e["lifecycle"], e.get("freshness_note")))
        for n in state["tree"]["nodes"]:
            conn.execute("INSERT INTO tree_nodes VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?)",
                         (n["id"], n["type"], n["title"], n["status"], n["started"],
                          n.get("ended"),
                          json.dumps(n["links"], ensure_ascii=False) if "links" in n else None,
                          n.get("note"), n.get("merged_into")))
        for i, (name, prof) in enumerate(state["host"]["profiles"].items()):
            conn.execute("INSERT INTO host_profiles VALUES(?, ?, ?)",
                         (name, json.dumps(prof, ensure_ascii=False), i))


# ---- init 子命令 ----

def cmd_init(args: argparse.Namespace) -> int:
    root = Path(args.repo_root).resolve()
    json_path = root / "harness/state/state.json"
    db_path = root / "harness/state/state.db"
    json_text = json_path.read_text(encoding="utf-8")
    try:
        state = json.loads(json_text)
    except json.JSONDecodeError as exc:
        print(f"拒绝:主档 JSON 解析失败({exc})——主档损坏(写入中断?),升人排查;"
              f"恢复路径:git checkout harness/state/state.json 后重试", file=sys.stderr)
        return EXIT_INIT_REFUSED
    print(f"init:主档 {json_path.relative_to(root)}(实体 {len(state['entities'])},树节点 {len(state['tree']['nodes'])})")
    scan_and_report(state)

    if db_path.exists():
        conn = open_db(db_path, create=False)
        try:
            stored = dict(conn.execute("SELECT key, value FROM meta")).get("last_export_hash")
            current = sha12(build_export_text(conn))
            if stored is None or stored != current:
                print(f"拒绝:库已存在且 db 有未导出事务(hash {stored} ≠ 当前 {current})——"
                      f"拒绝覆盖,升人裁决(恢复路径:export 导出 / 或人工核对后 rm state.db 重建)", file=sys.stderr)
                return EXIT_INIT_REFUSED
            if current == sha12(json_text):
                print("no-op:库已存在且与 state.json 一致 ✓(无需动作)")
                return EXIT_OK
            print("拒绝:db 干净但与 state.json 内容分叉(手编?)——re-import 回流(F061 提供)或升人裁决",
                  file=sys.stderr)
            return EXIT_INIT_REFUSED
        finally:
            conn.close()

    conn = open_db(db_path, create=True)
    try:
        import_state(conn, state)
        text = build_export_text(conn)
        if text != json_text:
            m = min(len(text), len(json_text))
            pos = next((i for i in range(m) if text[i] != json_text[i]), m)
            print(f"导出异常:导出文本与主档不一致(db {len(text)}B vs 主档 {len(json_text)}B,"
                  f"首个差异 @ {pos}:db 侧 {text[pos:pos + 40]!r} vs 主档 {json_text[pos:pos + 40]!r})——"
                  f"不覆盖主档,db 已建,升人排查", file=sys.stderr)
            return EXIT_EXPORT_FAILED
        conn.execute("INSERT INTO meta VALUES('last_export_hash', ?)", (sha12(text),))
        conn.commit()
        print(f"建库完成:{db_path.relative_to(root)}(user_version={DB_VERSION},WAL,"
              f"实体 {conn.execute('SELECT COUNT(*) FROM entities').fetchone()[0]})")
        print("往返幂等 ✓:db 导出文本与主档字节一致,主档零改动,last_export_hash 已记")
        return EXIT_OK
    finally:
        conn.close()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="项目状态机 SQLite 写介质(ADR-0029)")
    ap.add_argument("--repo-root", default=str(REPO_ROOT),
                    help="仓库根(默认:脚本所在仓库);隔离测试时指向副本")
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("init", help="建库 + 全量导入 + 首导出验证(幂等;未导出事务拒绝)")
    args = ap.parse_args(argv)
    if args.command == "init":
        return cmd_init(args)
    ap.error(f"未知子命令:{args.command}")


if __name__ == "__main__":
    sys.exit(main())
