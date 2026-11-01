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
import os
import re
import sqlite3
import sys
import tempfile
from datetime import datetime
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

EXIT_OK, EXIT_CONSTRAINT, EXIT_NOT_FOUND, EXIT_INIT_REFUSED, EXIT_EXPORT_FAILED, EXIT_REIMPORT_REFUSED, EXIT_QUERY_REJECTED = 0, 2, 3, 1, 5, 6, 4

PROJECTION_CARRIERS = ("TODO.md", "CLAUDE.md")  # psm 围栏两处载体(与 state-check 断言①同口径)
FENCE_RE = re.compile(r"<!-- psm:begin -->.*?<!-- psm:end -->", re.S)


class ExportAborted(Exception):
    """投影前悬空校验失败——写事务已 COMMIT,投影未发生(恢复:修复数据后 export)。"""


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
    """全量导入(调用方负责事务边界:BEGIN ... import_state ... COMMIT)。"""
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


# ---- role 推断引擎(R9:读 role-rules.json,表内顺序 = 优先级,首条命中) ----

def infer_role(root: Path, path: str) -> str | None:
    rules = json.loads((root / "harness/state/role-rules.json").read_text(encoding="utf-8"))["rules"]
    for r in rules:  # 表已自排:exact 组在前、归档前缀先于所属目录前缀;default 兜底在表尾
        if r["match"] == "exact":
            if r["path"] == path:
                return r["role"]
        elif r["match"] == "prefix":
            if path.startswith(r["path"]):
                return r["role"]
        elif r["match"] == "default":
            return r["role"]
    return None


def is_excluded(root: Path, path: str) -> bool:
    """排除规则(F069):首条命中规则带 exclude=true = 永不登记(batch-scan 跳过 + register 拒绝)。
    与 infer_role 同一顺序优先级——exact 豁免条目(如 waste/waste.log 台账自身)先命中即不排除。"""
    rules = json.loads((root / "harness/state/role-rules.json").read_text(encoding="utf-8"))["rules"]
    for r in rules:
        if r["match"] == "exact":
            if r["path"] == path:
                return bool(r.get("exclude"))
        elif r["match"] == "prefix":
            if path.startswith(r["path"]):
                return bool(r.get("exclude"))
        elif r["match"] == "default":
            return bool(r.get("exclude"))
    return False


# ---- 悬空引用校验(应用层,投影前;任何来源的悬空在下一次投影被抓) ----

def _feature_ids_in(text: str) -> set:
    """解析 'F060–F064' / 'F061' 形态的 feature id 集(en dash 区间;单枚与区间混排)。"""
    ids: set = set()
    consumed = []
    for m in re.finditer(r"F(\d{3})\s*[–-]\s*F(\d{3})", text):
        a, b = int(m.group(1)), int(m.group(2))
        if a < b and b - a < 60:
            ids.update(f"F{n:03d}" for n in range(a, b + 1))
            consumed.append(m.span())
    for m in re.finditer(r"F(\d{3})", text):
        if any(s <= m.start() < e for s, e in consumed):
            continue
        ids.add(f"F{int(m.group(1)):03d}")
    return ids


def validate_dangling(root: Path, conn: sqlite3.Connection) -> None:
    problems = []
    known_features = None
    for nid, links in conn.execute("SELECT id, links FROM tree_nodes WHERE links IS NOT NULL"):
        L = json.loads(links)
        for key in ("design", "questionnaires"):
            if key in L and not (root / L[key]).is_dir():
                problems.append(f"树节点 {nid} links.{key} → {L[key]} 目录不存在")
        for a in L.get("adr", []):
            if not (root / a).is_file():
                problems.append(f"树节点 {nid} links.adr → {a} 文件不存在")
        if "todo" in L:
            todo_path = L["todo"].split("(")[0]
            if not (root / todo_path).is_file():
                problems.append(f"树节点 {nid} links.todo → {todo_path} 文件不存在")
        if "feature_list" in L:
            if known_features is None:
                fl = root / ".claude/feature_list.json"
                known_features = ({f["id"] for f in json.loads(fl.read_text(encoding="utf-8"))["features"]}
                                  if fl.is_file() else set())
            missing = _feature_ids_in(L["feature_list"]) - known_features
            if missing:
                problems.append(f"树节点 {nid} links.feature_list 引用不存在的 id:{sorted(missing)}")
    if problems:
        raise ExportAborted("悬空引用(" + ";".join(problems) + ")")


# ---- 投影机械:state.md 覆盖式生成 + 两处 psm 围栏刷新(R4 三件套) ----

def _rel_links(value: str) -> str:
    """仓库相对路径 → state.md(harness/state/)相对链接。"""
    return os.path.relpath(value, "harness/state")


def build_state_md(conn: sqlite3.Connection) -> str:
    meta = dict(conn.execute("SELECT key, value FROM meta"))
    rows = list(conn.execute("SELECT path, role, lifecycle, freshness_note FROM entities ORDER BY path"))
    nodes = list(conn.execute("SELECT id, type, title, status, started, ended, links, note, merged_into "
                              "FROM tree_nodes ORDER BY id"))
    mainline = meta["mainline"]
    role_dist: dict = {}
    for _, role, _, _ in rows:
        role_dist[role] = role_dist.get(role, 0) + 1
    parts = [
        "# 项目状态机 · 人读派生视图(state.md)",
        "",
        "> **派生声明**:本文件由 [state.json](state.json) 覆盖式生成(生成器 = scripts/state-db.py export,"
        "写后投影),以 state.json 为准;批间时序以 git 提交序为准。机械状态(最后提交距今)不入档,"
        "查询时从 git 实时派生——本表不展示。规格源:[L1 契约](../design/project-state-machine/"
        "L1-contract-project-state.md);role 推断规则见 [role-rules.json](role-rules.json)(人可改)。",
        "",
        "## 概览",
        "",
        f"- 实体 **{len(rows)}** 个(时点 = {meta['generated_at']})",
        "- role 分布:" + " / ".join(f"{r} {n}" for r, n in
                                    sorted(role_dist.items(), key=lambda kv: -kv[1])),
    ]
    merged = [n for n in nodes if n[3] == "合并"]
    active = [n for n in nodes if n[3] == "活跃"]
    main_status = next((n[3] for n in nodes if n[0] == mainline), "主线指针悬空!")
    parts.append(f"- 状态树:节点 {len(nodes)},主线指针 = `{mainline}`({main_status})"
                 + (f";活跃:{'/'.join(n[0] for n in active)}" if active else "")
                 + (f";前链 {'/'.join(n[0] for n in merged)} 已合并" if merged else ""))
    parts += ["", "## 实体状态表", "", "| 路径 | role | lifecycle |", "|---|---|---|"]
    for path, role, lc, fn in rows:
        parts.append(f"| {path} | {role} | {lc}({fn}) |" if fn is not None
                     else f"| {path} | {role} | {lc} |")
    parts += ["", "## 演进状态树", "", "```mermaid", "flowchart TD"]
    for nid, ntype, title, status, started, ended, links, note, merged_into in nodes:
        gid = re.sub(r"[^A-Za-z0-9]", "_", nid).upper()
        parts.append(f'    MAIN["主线 mainline"] --> {gid}["{nid}<br/>{ntype} · {status}'
                     f'<br/>{started} 至 {ended if ended else "…"}"]')
    parts += ["```", "", "| id | 类型 | 标题 | 状态 | 起止 | 链接 |", "|---|---|---|---|---|---|"]
    for nid, ntype, title, status, started, ended, links, note, merged_into in nodes:
        L = json.loads(links) if links else {}
        cells = []
        if "design" in L:
            cells.append(f"[设计套]({_rel_links(L['design'])})")
        if "questionnaires" in L:
            cells.append(f"[问卷]({_rel_links(L['questionnaires'])})")
        for a in L.get("adr", []):
            m = re.match(r"(\d{4})-", Path(a).name)
            cells.append(f"[ADR-{m.group(1) if m else Path(a).stem}]({_rel_links(a)})")
        if "todo" in L:
            cells.append(f"[TODO 块]({_rel_links(L['todo'].split('(')[0])})")
        parts.append(f"| {nid} | {ntype} | {title} | {status}{'(主线)' if nid == mainline else ''} "
                     f"| {started} 至 {ended if ended else '—'} | {' · '.join(cells)} |")
    parts += ["", "注:各节点全轨迹与死亡快照说明见 state.json 树节点 note。", "",
              "## 宿主能力档案(host)", "", "| 宿主 | hooks | subagent | skill | 证据 |", "|---|---|---|---|---|"]
    for name, pj in conn.execute("SELECT name, profile_json FROM host_profiles ORDER BY ord"):
        p = json.loads(pj)
        if "degrade" in p:
            parts.append(f"| {name} | {p['degrade']} | — | — | — |")
        else:
            parts.append(f"| {name} | {p.get('hooks', '—')} | {p.get('subagent', '—')} "
                         f"| {p.get('skill', '—')} | {p.get('evidence', '—')} |")
    parts.append("")
    return "\n".join(parts)


def fence_text(meta: dict) -> str:
    return ("<!-- psm:begin -->\n"
            "<!-- 指针:全量机器状态见 harness/state/state.json(人读见 harness/state/state.md)-->\n"
            f"<!-- 自声明:生成于 {meta['generated_at']} · 以 state.json 为准 · 围栏内禁手改(漂移即断言失败)-->\n"
            f"- 当前状态:{meta['status_line']}\n- 下一步:{meta['next']}\n"
            "<!-- psm:end -->")


def refresh_fences(root: Path, conn: sqlite3.Connection) -> list:
    meta = dict(conn.execute("SELECT key, value FROM meta"))
    fence = fence_text(meta)
    touched = []
    for rel in PROJECTION_CARRIERS:
        f = root / rel
        text = f.read_text(encoding="utf-8")
        new, n = FENCE_RE.subn(lambda _: fence, text, count=1)
        if n == 0:
            raise ExportAborted(f"{rel} 缺 psm 围栏(投影载体被破坏,升人)")
        if new != text:
            f.write_text(new, encoding="utf-8")
            touched.append(rel)
    return touched


def project(root: Path, conn: sqlite3.Connection, trigger: str) -> bool:
    """写后必投影三件套:state.json 原子替换 + state.md 重生成 + 两处围栏刷新 + last_export_hash。
    内容全同 = 真 no-op 零写入(L1「内容无差异 = no-op」;防对他人未提交载体的顺手覆盖,2026-11-01 事故回灌)。"""
    validate_dangling(root, conn)
    text = build_export_text(conn)
    json_path = root / "harness/state/state.json"
    md_path = root / "harness/state/state.md"
    md_text = build_state_md(conn)
    fence = fence_text(dict(conn.execute("SELECT key, value FROM meta")))
    carriers = []
    for rel in PROJECTION_CARRIERS:
        f = root / rel
        cur = f.read_text(encoding="utf-8") if f.is_file() else None
        new = FENCE_RE.sub(lambda _: fence, cur, count=1) if cur is not None and FENCE_RE.search(cur) else None
        carriers.append((rel, f, cur, new))
    json_changed = (not json_path.exists()) or json_path.read_text(encoding="utf-8") != text
    md_changed = (not md_path.exists()) or md_path.read_text(encoding="utf-8") != md_text
    fence_changed = any(new is None or new != cur for _, _, cur, new in carriers)
    if not (json_changed or md_changed or fence_changed):
        stored = dict(conn.execute("SELECT key, value FROM meta")).get("last_export_hash")
        if stored == sha12(text):
            print(f"投影 no-op({trigger}):三件产物内容全同,零写入")
            return False
    if json_changed:
        tmp = json_path.with_suffix(".json.tmp")
        tmp.write_text(text, encoding="utf-8")
        os.replace(tmp, json_path)
    if md_changed:
        md_path.write_text(md_text, encoding="utf-8")
    for rel, f, cur, new in carriers:
        if new is None:
            raise ExportAborted(f"{rel} 缺 psm 围栏(投影载体被破坏,升人)")
        if new != cur:
            f.write_text(new, encoding="utf-8")
    conn.execute("INSERT OR REPLACE INTO meta VALUES('last_export_hash', ?)", (sha12(text),))
    conn.commit()
    print(f"投影 ✓({trigger}):state.json {'已更新' if json_changed else '无差异'}"
          f" · state.md {'重生成' if md_changed else '无差异'} · 围栏{'已刷' if fence_changed else '无差异'}")
    return json_changed


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def write_txn(root: Path, conn: sqlite3.Connection, writes, desc: str):
    """写事务(BEGIN IMMEDIATE → 写 → generated_at=now → COMMIT)后必投影。writes 抛 IntegrityError 转约束拒绝。"""
    conn.execute("BEGIN IMMEDIATE")
    try:
        writes()
        conn.execute("UPDATE meta SET value=? WHERE key='generated_at'", (now_iso(),))
        conn.commit()
    except sqlite3.IntegrityError as exc:
        conn.rollback()
        print(f"约束拒绝(2):{exc}", file=sys.stderr)
        sys.exit(EXIT_CONSTRAINT)
    project(root, conn, trigger=desc)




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
        with conn:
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


def cmd_query(root: Path, conn: sqlite3.Connection, args) -> int:
    sql = args.sql.strip().rstrip(";").strip()
    if not sql.lower().startswith("select"):
        print("查询拒绝(4):仅接受 SELECT 语句(只读连接,写操作由 register/update/retire/batch-scan 承载)",
              file=sys.stderr)
        return EXIT_QUERY_REJECTED
    conn.execute("PRAGMA query_only=ON")  # 连接级只读:任何写被 SQLite 机械拒绝(双保险)
    try:
        cur = conn.execute(sql)
    except sqlite3.Error as exc:
        print(f"查询失败(4):{exc}", file=sys.stderr)
        return EXIT_QUERY_REJECTED
    cols = [d[0] for d in cur.description] if cur.description else []
    rows = cur.fetchall()
    widths = [len(str(c)) for c in cols]
    for r in rows:
        for i, v in enumerate(r):
            widths[i] = max(widths[i], len(str(v)))
    def fmt(vals):
        return " | ".join(str(v).ljust(widths[i]) for i, v in enumerate(vals))
    if cols:
        print(fmt(cols))
        print("-+-".join("-" * w for w in widths))
    for r in rows:
        print(fmt(r))
    print(f"({len(rows)} 行)")
    return EXIT_OK


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="项目状态机 SQLite 写介质(ADR-0029)")
    ap.add_argument("--repo-root", default=str(REPO_ROOT),
                    help="仓库根(默认:脚本所在仓库);隔离测试时指向副本")
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("init", help="建库 + 全量导入 + 首导出验证(幂等;未导出事务拒绝)")
    p = sub.add_parser("register", help="登记实体(文件);role 缺省按 role-rules 推断")
    p.add_argument("path")
    p.add_argument("--role")
    p.add_argument("--freshness-note")
    p = sub.add_parser("update", help="更新实体字段(role/lifecycle/freshness_note)")
    p.add_argument("path")
    p.add_argument("fields", nargs="+", metavar="field=value")
    p = sub.add_parser("retire", help="lifecycle → 已退役(标记非删除)")
    p.add_argument("path")
    p = sub.add_parser("batch-scan", help="批量登记(缺省 = git 跟踪文件全仓扫描)")
    p.add_argument("paths", nargs="*", metavar="path")
    p = sub.add_parser("query", help="只读 SQL 查询(query_only;仅 SELECT)")
    p.add_argument("--sql", required=True)
    sub.add_parser("export", help="手动触发投影三件套(state.json/state.md/围栏)")
    sub.add_parser("re-import", help="state.json 全量覆盖 db(手编兜底回流;db 脏则拒绝)")
    args = ap.parse_args(argv)
    root = Path(args.repo_root).resolve()
    if args.command == "init":
        return cmd_init(args)
    db_path = root / "harness/state/state.db"
    if not db_path.exists():
        print(f"错误: db 不存在({db_path})——先运行 init", file=sys.stderr)
        return EXIT_INIT_REFUSED
    conn = open_db(db_path, create=False)
    try:
        return {
            "register": lambda: cmd_register(root, conn, args),
            "update": lambda: cmd_update(root, conn, args),
            "retire": lambda: cmd_retire(root, conn, args),
            "batch-scan": lambda: cmd_batch_scan(root, conn, args),
            "query": lambda: cmd_query(root, conn, args),
            "export": lambda: cmd_export(root, conn),
            "re-import": lambda: cmd_reimport(root, conn),
        }[args.command]()
    except ExportAborted as exc:
        print(f"导出异常(5):{exc}——写事务已提交但投影未发生;"
              f"修复后 export 重投影,或升人裁决", file=sys.stderr)
        return EXIT_EXPORT_FAILED
    finally:
        conn.close()


def cmd_register(root: Path, conn: sqlite3.Connection, args) -> int:
    path = args.path
    if not (root / path).exists():
        print(f"约束拒绝(2):{path} 文件不存在——登记幻觉文件被拒(机械断言:实体必须对应真实文件)",
              file=sys.stderr)
        return EXIT_CONSTRAINT
    if is_excluded(root, path):
        print(f"约束拒绝(2):{path} 命中 role-rules 排除规则——退役区永不登记(F069,ADR-0031)",
              file=sys.stderr)
        return EXIT_CONSTRAINT
    inferred = args.role is None
    role = args.role or infer_role(root, path)
    if role not in ROLE_ENUM:
        print(f"约束拒绝(2):role「{role}」不在枚举 {ROLE_ENUM}", file=sys.stderr)
        return EXIT_CONSTRAINT

    def writes():
        conn.execute("INSERT INTO entities VALUES(?, ?, ?, ?)",
                     (path, role, "生效", args.freshness_note))
    write_txn(root, conn, writes, f"register {path}")
    print(f"register ✓ {path}(role={role}{',推断' if inferred else ',显式'},lifecycle=生效)")
    return EXIT_OK


def cmd_update(root: Path, conn: sqlite3.Connection, args) -> int:
    if not conn.execute("SELECT 1 FROM entities WHERE path=?", (args.path,)).fetchone():
        print(f"未找到(3):实体 {args.path} 不存在", file=sys.stderr)
        return EXIT_NOT_FOUND
    sets, vals = [], []
    for fv in args.fields:
        field, _, value = fv.partition("=")
        if field not in ("role", "lifecycle", "freshness_note"):
            print(f"约束拒绝(2):字段「{field}」不在白名单(role/lifecycle/freshness_note)", file=sys.stderr)
            return EXIT_CONSTRAINT
        sets.append(f"{field}=?")
        vals.append(None if (field == "freshness_note" and value == "") else value)
    vals.append(args.path)

    def writes():
        conn.execute(f"UPDATE entities SET {', '.join(sets)} WHERE path=?", vals)
    write_txn(root, conn, writes, f"update {args.path}")
    print(f"update ✓ {args.path}({', '.join(args.fields)})")
    return EXIT_OK


def cmd_retire(root: Path, conn: sqlite3.Connection, args) -> int:
    row = conn.execute("SELECT lifecycle FROM entities WHERE path=?", (args.path,)).fetchone()
    if not row:
        print(f"未找到(3):实体 {args.path} 不存在", file=sys.stderr)
        return EXIT_NOT_FOUND
    if row[0] == "已退役":
        print(f"retire no-op:{args.path} 已是已退役")
        return EXIT_OK

    def writes():
        conn.execute("UPDATE entities SET lifecycle='已退役' WHERE path=?", (args.path,))
    write_txn(root, conn, writes, f"retire {args.path}")
    print(f"retire ✓ {args.path}(lifecycle → 已退役,标记非删除)")
    return EXIT_OK


def cmd_batch_scan(root: Path, conn: sqlite3.Connection, args) -> int:
    if args.paths:
        candidates = list(args.paths)
    else:
        import subprocess
        candidates = subprocess.run(
            ["git", "-c", "core.quotepath=false", "ls-files"], cwd=root,
            capture_output=True, text=True, check=True).stdout.splitlines()
    known = {p for (p,) in conn.execute("SELECT path FROM entities")}
    todo, rejected = [], []
    for p in candidates:
        if p in known:
            continue
        if is_excluded(root, p):
            continue  # 排除规则(F069):waste/ 退役区永不登记,防状态机自身只增
        if p.startswith(".claude/") and p not in (".claude/claude-progress.txt", ".claude/feature_list.json"):
            continue  # 会话本地文件不入档(.gitignore 反排除两件除外)
        if not (root / p).exists() or (root / p).is_dir():
            rejected.append(f"{p}(文件不存在——幻觉路径被拒)" if not (root / p).exists()
                            else f"{p}(是目录,非文件)")
            continue
        role = infer_role(root, p)
        if role not in ROLE_ENUM:
            rejected.append(f"{p}(role 推断失败:{role})")
            continue
        todo.append((p, role))
    if todo:
        def writes():
            conn.executemany("INSERT INTO entities VALUES(?, ?, ?, ?)",
                             [(p, r, "生效", None) for p, r in todo])
        write_txn(root, conn, writes, f"batch-scan +{len(todo)}")
    else:
        print("batch-scan:无新登记")
    print(f"batch-scan 报告:已登记 {len(known)} / 新登记 {len(todo)}"
          + (f"({', '.join(p for p, _ in todo[:5])}{'…' if len(todo) > 5 else ''})" if todo else "")
          + (f" / 拒绝 {len(rejected)}:{'; '.join(rejected)}" if rejected else ""))
    return EXIT_CONSTRAINT if rejected else EXIT_OK


def cmd_export(root: Path, conn: sqlite3.Connection) -> int:
    project(root, conn, trigger="export")
    return EXIT_OK


def cmd_reimport(root: Path, conn: sqlite3.Connection) -> int:
    json_path = root / "harness/state/state.json"
    try:
        state = json.loads(json_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"拒绝:主档 JSON 解析失败({exc})——先修复或 git checkout 恢复", file=sys.stderr)
        return EXIT_INIT_REFUSED
    stored = dict(conn.execute("SELECT key, value FROM meta")).get("last_export_hash")
    if stored is None or stored != sha12(build_export_text(conn)):
        print(f"拒绝(6):db 有未导出事务(hash {stored} ≠ 当前重算)——覆盖将丢失 db 侧写入,升人裁决"
              f"(恢复路径:先 export 把 db 落到 json,再手编,再 re-import)", file=sys.stderr)
        return EXIT_REIMPORT_REFUSED
    with conn:  # 清表 + 重导同一事务(中途崩溃不留空库)
        for t in ("entities", "tree_nodes", "meta", "host_profiles"):
            conn.execute(f"DELETE FROM {t}")
        import_state(conn, state)
    print(f"re-import ✓:json 全量覆盖 db(实体 {len(state['entities'])});三件套对齐 ↓")
    project(root, conn, trigger="re-import")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
