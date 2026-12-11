#!/usr/bin/env python3
"""state-db.py · 项目状态机 SQLite 写介质信任锚(project-state 通用自包含版)

db = CRUD 唯一写介质(schema CHECK 枚举 + role-rules.json 动态强校验 + 主键唯一机械拒幻觉);
state.json 由 db 机械导出,保持唯一主档地位(git diff 可读 / 手编兜底 / 无锁合并)。

用法:
  python3 state-db.py [--repo-root PATH] init [--rebuild]
  python3 state-db.py [--repo-root PATH] register <path> [--role ROLE] [--freshness-note NOTE]
  python3 state-db.py [--repo-root PATH] update <path> field=value ...
  python3 state-db.py [--repo-root PATH] retire <path>
  python3 state-db.py [--repo-root PATH] batch-scan [path ...]
  python3 state-db.py [--repo-root PATH] query --sql "SELECT ..."
  python3 state-db.py [--repo-root PATH] export
  python3 state-db.py [--repo-root PATH] re-import
  python3 state-db.py --selftest

退出码:
  0 成功 / 1 init 或 --rebuild 拒绝 / 2 约束或双 feature_list 冲突 / 3 未找到 / 4 query 拒 / 5 导出失败 / 6 re-import 拒
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

DB_VERSION = 2

# DDL(v2:entities.role 放宽为非空文本,合法集合改由目标项目 harness/state/role-rules.json 在写入口强校验)
DDL = """
CREATE TABLE entities (
  path           TEXT PRIMARY KEY,
  role           TEXT NOT NULL CHECK (length(trim(role)) > 0),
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

META_KEY_ORDER = ["schema_version", "generated_at", "description", "source_of_truth",
                  "bootstrap", "next", "status_line"]
DB_ONLY_META_KEYS = ["mainline", "host_detected_at", "host_current", "last_export_hash"]

LIFECYCLE_ENUM = ("草稿", "生效", "已收口", "已退役")
TYPE_ENUM = ("feature", "stage", "branch")
STATUS_ENUM = ("活跃", "合并", "挂起", "废弃")

EXIT_OK, EXIT_CONSTRAINT, EXIT_NOT_FOUND, EXIT_INIT_REFUSED, EXIT_EXPORT_FAILED, EXIT_REIMPORT_REFUSED, EXIT_QUERY_REJECTED = 0, 2, 3, 1, 5, 6, 4

ENTRY_CANDIDATES = ("AGENTS.md", "CLAUDE.md", "GEMINI.md")
PSM_CANDIDATES = ("TODO.md", "AGENTS.md", "CLAUDE.md", "GEMINI.md")
FENCE_BEGIN = "<!-- psm:begin -->"
FENCE_END = "<!-- psm:end -->"
FENCE_RE = re.compile(r"<!-- psm:begin -->.*?<!-- psm:end -->", re.S)


class ExportAborted(Exception):
    """投影前悬空校验失败——写事务已 COMMIT,投影未发生(恢复:修复数据后 export)。"""


class ConstraintError(Exception):
    """Python 层约束校验失败(返回 EXIT_CONSTRAINT = 2)。"""


def resolve_repo_root(explicit_flag: str | None = None) -> Path:
    """公共根探测序:显式 --repo-root > git rev-parse --show-toplevel > 从 cwd 向上找 harness/ > cwd。"""
    if explicit_flag is not None:
        if not explicit_flag.strip():
            raise ConstraintError("--repo-root 不能为空")
        return Path(explicit_flag).resolve()
    cwd = Path.cwd().resolve()
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            cwd=cwd, capture_output=True, text=True, check=True,
        ).stdout.strip()
        if out:
            return Path(out).resolve()
    except (subprocess.SubprocessError, FileNotFoundError):
        pass
    for candidate in (cwd, *cwd.parents):
        if (candidate / "harness").is_dir():
            return candidate
    return cwd


def resolve_feature_list(root: Path) -> Path | None:
    """双路径 feature_list.json 探测:优先 harness/,回退 .claude/;共存报阻断冲突 exit 2。"""
    new_p = root / "harness" / "feature_list.json"
    old_p = root / ".claude" / "feature_list.json"
    if new_p.is_file() and old_p.is_file():
        raise ConstraintError(
            "双路径 feature_list.json 冲突:harness/feature_list.json 与 .claude/feature_list.json 同时存在,拒绝静默选边——请合并后清理旧路径"
        )
    if new_p.is_file():
        return new_p
    if old_p.is_file():
        return old_p
    return None


def load_role_rules(root: Path) -> tuple[list[dict], set[str]]:
    """读取目标项目 harness/state/role-rules.json 并提取合法 role 集合;缺失/损坏拒写(exit 2)。"""
    rules_path = root / "harness/state/role-rules.json"
    if not rules_path.is_file():
        raise ConstraintError(
            f"缺少 {rules_path}——请先初始化 harness/state/role-rules.json 再执行状态机写操作"
        )
    try:
        data = json.loads(rules_path.read_text(encoding="utf-8"))
        rules = data["rules"]
        if not isinstance(rules, list):
            raise ValueError("rules 须为列表")
    except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        raise ConstraintError(f"role-rules.json 解析失败({rules_path}: {exc})") from exc
    allowed = {
        r["role"] for r in rules
        if isinstance(r, dict) and isinstance(r.get("role"), str) and r["role"].strip()
    }
    if not allowed:
        raise ConstraintError(f"role-rules.json 未声明任何有效 role({rules_path})")
    return rules, allowed


def is_pointer_doc(path: Path) -> bool:
    """首行非空内容以 @ 开头视为极薄指针文件(如 @AGENTS.md),跳过 psm 扫描与投影。"""
    try:
        for line in path.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if s:
                return s.startswith("@")
    except OSError:
        return False
    return False


def discover_psm_carriers(root: Path) -> list[tuple[str, Path, str]]:
    """动态发现含 <!-- psm:begin --> 围栏的非指针载体文件(按 realpath 去重)。"""
    seen_real: set[Path] = set()
    carriers: list[tuple[str, Path, str]] = []
    for rel in PSM_CANDIDATES:
        p = root / rel
        if not p.is_file():
            continue
        if rel in ENTRY_CANDIDATES and is_pointer_doc(p):
            continue
        real = p.resolve()
        if real in seen_real:
            continue
        text = p.read_text(encoding="utf-8")
        if FENCE_BEGIN in text or FENCE_END in text:
            seen_real.add(real)
            carriers.append((rel, p, text))
    return carriers


# ---- 反推校验 ----

def scan_and_report(root: Path, state: dict) -> bool:
    """扫描 state.json 字段集与枚举,对照 DDL 与 role-rules.json 报告一致性。"""
    problems = []
    ent_keys = set()
    for e in state["entities"].values():
        ent_keys |= set(e)
    expected_ent = {"role", "lifecycle", "freshness_note"}
    if ent_keys - expected_ent:
        problems.append(f"entities 出现 DDL 外字段:{sorted(ent_keys - expected_ent)}(以反推为准,需迁 schema)")

    _, allowed = load_role_rules(root)
    roles = {e["role"] for e in state["entities"].values()}
    if roles - allowed:
        problems.append(f"role 出格(不在 role-rules.json):{sorted(roles - allowed)}")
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
        print("  反推差异(以数据为准):", file=sys.stderr)
        for p in problems:
            print(f"    - {p}", file=sys.stderr)
        return False
    print("  反推校验:字段集与枚举全部符合 DDL 及 role-rules.json,一致 ✓")
    return True


# ---- 导出器(db → state.json 文本,单向;与手工格式逐字节同构,无尾换行) ----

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
            n["links"] = json.loads(links)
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
    return json.dumps(state, ensure_ascii=False, indent=2)


def sha12(text: str) -> str:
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
            conn.close()
            raise SystemExit(f"错误: db 已存在且 user_version={v},拒绝覆盖(升人裁决)")
        conn.executescript(DDL)
        conn.execute(f"PRAGMA user_version={DB_VERSION}")
        conn.commit()
    elif v != DB_VERSION:
        conn.close()
        raise SystemExit(
            f"错误: db user_version={v} ≠ 工具版本 {DB_VERSION},拒绝静默打开——请先跑 init --rebuild 安全迁移或升人"
        )
    return conn


def import_state(conn: sqlite3.Connection, state: dict) -> None:
    """全量导入(调用方负责事务边界)。"""
    for k, v in state["meta"].items():
        conn.execute("INSERT INTO meta VALUES(?, ?)", (k, str(v)))
    conn.execute("INSERT INTO meta VALUES('mainline', ?)", (state["tree"]["mainline"],))
    conn.execute("INSERT INTO meta VALUES('host_detected_at', ?)", (state["host"]["detected_at"],))
    conn.execute("INSERT INTO meta VALUES('host_current', ?)", (state["host"]["current"],))
    for path in sorted(state["entities"]):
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


# ---- role 推断引擎 ----

def infer_role(root: Path, path: str) -> str | None:
    rules, _ = load_role_rules(root)
    for r in rules:
        if r["match"] == "exact":
            if r["path"] == path:
                return r.get("role")
        elif r["match"] == "prefix":
            if path.startswith(r["path"]):
                return r.get("role")
        elif r["match"] == "default":
            return r.get("role")
    return None


def is_excluded(root: Path, path: str) -> bool:
    rules, _ = load_role_rules(root)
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


# ---- 悬空引用校验 ----

def _feature_ids_in(text: str) -> set:
    ids: set = set()
    consumed = []
    for m in re.finditer(r"F(\d{3,4})\s*[–-]\s*F(\d{3,4})", text):
        a, b = int(m.group(1)), int(m.group(2))
        if a < b and b - a < 60:
            ids.update(f"F{n:03d}" for n in range(a, b + 1))
            consumed.append(m.span())
    for m in re.finditer(r"F(\d{3,4})", text):
        if any(s <= m.start() < e for s, e in consumed):
            continue
        ids.add(f"F{int(m.group(1)):03d}")
    return ids


def validate_dangling(root: Path, conn: sqlite3.Connection) -> None:
    fl_path = resolve_feature_list(root)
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
                known_features = ({f["id"] for f in json.loads(fl_path.read_text(encoding="utf-8"))["features"]}
                                  if fl_path and fl_path.is_file() else set())
            missing = _feature_ids_in(L["feature_list"]) - known_features
            if missing:
                problems.append(f"树节点 {nid} links.feature_list 引用不存在的 id:{sorted(missing)}")
    if problems:
        raise ExportAborted("悬空引用(" + ";".join(problems) + ")")


# ---- 投影机械 ----

def _rel_links(value: str) -> str:
    return os.path.relpath(value, "harness/state")


def build_state_md(conn: sqlite3.Connection) -> str:
    meta = dict(conn.execute("SELECT key, value FROM meta"))
    rows = list(conn.execute("SELECT path, role, lifecycle, freshness_note FROM entities ORDER BY path"))
    nodes = list(conn.execute("SELECT id, type, title, status, started, ended, links, note, merged_into "
                              "FROM tree_nodes ORDER BY id"))
    mainline = meta["mainline"]
    role_dist: dict = {}
    lc_dist: dict = {}
    for _, role, lc, _ in rows:
        role_dist[role] = role_dist.get(role, 0) + 1
        lc_dist[lc] = lc_dist.get(lc, 0) + 1
    attention_rows = [(p, r, lc, fn) for p, r, lc, fn in rows if lc != "生效" or fn is not None]
    parts = [
        "# 项目状态机 · 人读派生视图(state.md)",
        "",
        "> **派生声明**:本文件由 [state.json](state.json) 覆盖式生成(生成器 = project-state state-db.py export,"
        "写后投影),以 state.json 为准;批间时序以 git 提交序为准。全量常态「生效」实体存储于 [state.json](state.json)"
        "(或经 `state-db.py query --sql` 按需检索),本视图仅展示状态树、宿主档案与需关注/非标准状态实体;"
        "role 推断规则见 [role-rules.json](role-rules.json)(人可改)。",
        "",
        "## 概览",
        "",
        f"- 实体 **{len(rows)}** 个(时点 = {meta['generated_at']})",
        "- role 分布:" + " / ".join(f"{r} {n}" for r, n in
                                    sorted(role_dist.items(), key=lambda kv: -kv[1])),
        "- lifecycle 分布:" + " / ".join(f"{lc} {n}" for lc, n in
                                         sorted(lc_dist.items(), key=lambda kv: -kv[1])),
    ]
    merged = [n for n in nodes if n[3] == "合并"]
    active = [n for n in nodes if n[3] == "活跃"]
    main_status = next((n[3] for n in nodes if n[0] == mainline), "主线指针悬空!")
    parts.append(f"- 状态树:节点 {len(nodes)},主线指针 = `{mainline}`({main_status})"
                 + (f";活跃:{'/'.join(n[0] for n in active)}" if active else "")
                 + (f";前链 {'/'.join(n[0] for n in merged)} 已合并" if merged else ""))
    parts += ["", f"## 需关注与特别注记实体(共 {len(attention_rows)} 个;常态无注记实体已折叠归 state.json)", ""]
    if attention_rows:
        parts += ["| 路径 | role | lifecycle / 注记 |", "|---|---|---|"]
        for path, role, lc, fn in attention_rows:
            parts.append(f"| {path} | {role} | {lc}({fn}) |" if fn is not None
                         else f"| {path} | {role} | {lc} |")
    else:
        parts.append("当前全部实体均为常态「生效」且无特别注记。")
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


def project(root: Path, conn: sqlite3.Connection, trigger: str) -> bool:
    """写后必投影三件套:state.json 原子替换 + state.md 重生成 + 动态 psm 围栏刷新 + last_export_hash。"""
    validate_dangling(root, conn)
    text = build_export_text(conn)
    json_path = root / "harness/state/state.json"
    md_path = root / "harness/state/state.md"
    md_text = build_state_md(conn)
    fence = fence_text(dict(conn.execute("SELECT key, value FROM meta")))
    raw_carriers = discover_psm_carriers(root)
    carriers = []
    for rel, f, cur in raw_carriers:
        if FENCE_BEGIN not in cur or FENCE_END not in cur:
            raise ExportAborted(f"{rel} psm 围栏不完整(缺 begin 或 end)")
        new = FENCE_RE.sub(lambda _: fence, cur, count=1)
        carriers.append((rel, f, cur, new))
    json_changed = (not json_path.exists()) or json_path.read_text(encoding="utf-8") != text
    md_changed = (not md_path.exists()) or md_path.read_text(encoding="utf-8") != md_text
    fence_changed = any(new != cur for _, _, cur, new in carriers)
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
    for _, f, cur, new in carriers:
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


# ---- 子命令 ----

def cmd_init(root: Path, args: argparse.Namespace) -> int:
    resolve_feature_list(root)  # 若双 feature_list 共存立即抛 ConstraintError -> exit 2
    json_path = root / "harness/state/state.json"
    db_path = root / "harness/state/state.db"
    if not json_path.is_file():
        print(f"拒绝:主档不存在({json_path})", file=sys.stderr)
        return EXIT_INIT_REFUSED
    json_text = json_path.read_text(encoding="utf-8")
    try:
        state = json.loads(json_text)
    except json.JSONDecodeError as exc:
        print(f"拒绝:主档 JSON 解析失败({exc})——主档损坏,升人排查;"
              f"恢复路径:git checkout harness/state/state.json 后重试", file=sys.stderr)
        return EXIT_INIT_REFUSED
    print(f"init:主档 {json_path.relative_to(root)}(实体 {len(state['entities'])},树节点 {len(state['tree']['nodes'])})")
    scan_and_report(root, state)

    if db_path.exists():
        if getattr(args, "rebuild", False):
            return _safe_rebuild(root, db_path, json_path, json_text, state)
        try:
            conn = open_db(db_path, create=False)
        except SystemExit as exc:
            print(exc, file=sys.stderr)
            return EXIT_INIT_REFUSED
        try:
            stored = dict(conn.execute("SELECT key, value FROM meta")).get("last_export_hash")
            current = sha12(build_export_text(conn))
            if stored is None or stored != current:
                print(f"拒绝:库已存在且 db 有未导出事务(hash {stored} ≠ 当前 {current})——"
                      f"拒绝覆盖,升人裁决(恢复路径:export 导出 / 或人工核对后重建)", file=sys.stderr)
                return EXIT_INIT_REFUSED
            if current == sha12(json_text):
                print("no-op:库已存在且与 state.json 一致 ✓(无需动作)")
                return EXIT_OK
            print("拒绝:db 干净但与 state.json 内容分叉(手编?)——re-import 回流或升人裁决",
                  file=sys.stderr)
            return EXIT_INIT_REFUSED
        finally:
            conn.close()

    return _create_fresh_db(root, db_path, json_text, state)


def _safe_rebuild(root: Path, db_path: Path, json_path: Path, json_text: str, state: dict) -> int:
    """安全 --rebuild:仅当旧库 schema 可识别、无未导出事务且与 state.json 语义全等才备份重建至 DB_VERSION。"""
    old_conn = sqlite3.connect(db_path, timeout=5.0)
    try:
        old_v = old_conn.execute("PRAGMA user_version").fetchone()[0]
        if old_v not in (1, DB_VERSION):
            print(f"拒绝(1): 旧 db user_version={old_v} 不可识别(支持 1 或 {DB_VERSION}),拒绝 --rebuild,升人裁决",
                  file=sys.stderr)
            return EXIT_INIT_REFUSED
        try:
            stored = dict(old_conn.execute("SELECT key, value FROM meta")).get("last_export_hash")
            old_text = build_export_text(old_conn)
            old_state = json.loads(old_text)
        except sqlite3.Error as exc:
            print(f"拒绝(1): 读取旧 db 失败({exc})——疑似损坏,拒绝 --rebuild,升人排查", file=sys.stderr)
            return EXIT_INIT_REFUSED
        current = sha12(old_text)
        if stored is None or stored != current:
            print(f"拒绝(1): 旧 db 有未导出事务(hash {stored} ≠ 当前 {current})——拒绝 --rebuild,升人裁决",
                  file=sys.stderr)
            return EXIT_INIT_REFUSED
        if old_state != state:
            print("拒绝(1): 旧 db 与 state.json 语义分叉——拒绝 --rebuild,请先确认方向或手动 re-import/export",
                  file=sys.stderr)
            return EXIT_INIT_REFUSED
        old_conn.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    finally:
        old_conn.close()

    # 将旧库安全备份到临时目录(不污染项目 git status / .gitignore)
    ts = datetime.now().strftime("%Y%m%d%H%M%S")
    bak_dir = Path(tempfile.gettempdir()) / "state-db-rebuild-bak"
    bak_dir.mkdir(parents=True, exist_ok=True)
    bak_file = bak_dir / f"{root.name}.state.db.v{old_v}.{ts}.bak"
    shutil.copy2(db_path, bak_file)
    for suf in ("", "-wal", "-shm"):
        p = Path(f"{db_path}{suf}")
        if p.exists():
            p.unlink()

    rc = _create_fresh_db(root, db_path, json_text, state)
    if rc != EXIT_OK:
        shutil.copy2(bak_file, db_path)
        print(f"重建失败,已从备份恢复旧库({bak_file})", file=sys.stderr)
        return rc
    print(f"安全重建完成:v{old_v} → v{DB_VERSION}(旧库备份 = {bak_file})")
    return EXIT_OK


def _create_fresh_db(root: Path, db_path: Path, json_text: str, state: dict) -> int:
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
                  f"不覆盖主档,升人排查", file=sys.stderr)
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
    resolve_feature_list(root)
    sql = args.sql.strip().rstrip(";").strip()
    if not sql.lower().startswith("select"):
        print("查询拒绝(4):仅接受 SELECT 语句(只读连接,写操作由 register/update/retire/batch-scan 承载)",
              file=sys.stderr)
        return EXIT_QUERY_REJECTED
    conn.execute("PRAGMA query_only=ON")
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


def cmd_register(root: Path, conn: sqlite3.Connection, args) -> int:
    path = args.path
    if not (root / path).exists():
        print(f"约束拒绝(2):{path} 文件不存在——登记幻觉文件被拒(机械断言:实体必须对应真实文件)",
              file=sys.stderr)
        return EXIT_CONSTRAINT
    _, allowed = load_role_rules(root)
    if is_excluded(root, path):
        print(f"约束拒绝(2):{path} 命中 role-rules 排除规则——退役区永不登记",
              file=sys.stderr)
        return EXIT_CONSTRAINT
    inferred = args.role is None
    role = args.role or infer_role(root, path)
    if role not in allowed:
        print(f"约束拒绝(2):role「{role}」不在 role-rules.json 声明集合 {sorted(allowed)}", file=sys.stderr)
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
    _, allowed = load_role_rules(root)
    sets, vals = [], []
    for fv in args.fields:
        field, sep, value = fv.partition("=")
        if not sep or field not in ("role", "lifecycle", "freshness_note"):
            print(f"约束拒绝(2):参数「{fv}」格式错或字段不在白名单(role/lifecycle/freshness_note)", file=sys.stderr)
            return EXIT_CONSTRAINT
        if field == "role" and value not in allowed:
            print(f"约束拒绝(2):role「{value}」不在 role-rules.json 声明集合 {sorted(allowed)}", file=sys.stderr)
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
    resolve_feature_list(root)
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
    resolve_feature_list(root)
    _, allowed = load_role_rules(root)
    if args.paths:
        candidates = list(args.paths)
    else:
        try:
            candidates = subprocess.run(
                ["git", "-c", "core.quotepath=false", "ls-files"], cwd=root,
                capture_output=True, text=True, check=True,
            ).stdout.splitlines()
        except (subprocess.SubprocessError, FileNotFoundError):
            candidates = sorted(
                p.relative_to(root).as_posix()
                for p in root.rglob("*")
                if p.is_file() and ".git" not in p.parts
            )
    known = {p for (p,) in conn.execute("SELECT path FROM entities")}
    todo, rejected = [], []
    for p in candidates:
        if p in known or is_excluded(root, p):
            continue
        if p.startswith(".claude/") and p not in (".claude/claude-progress.txt", ".claude/progress.txt", ".claude/feature_list.json"):
            continue
        if not (root / p).exists() or (root / p).is_dir():
            rejected.append(f"{p}(文件不存在——幻觉路径被拒)" if not (root / p).exists()
                            else f"{p}(是目录,非文件)")
            continue
        role = infer_role(root, p)
        if role not in allowed:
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
    resolve_feature_list(root)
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
    scan_and_report(root, state)
    with conn:
        for t in ("entities", "tree_nodes", "meta", "host_profiles"):
            conn.execute(f"DELETE FROM {t}")
        import_state(conn, state)
    print(f"re-import ✓:json 全量覆盖 db(实体 {len(state['entities'])});三件套对齐 ↓")
    project(root, conn, trigger="re-import")
    return EXIT_OK


# ---- 内建隔离自测 ----

def run_selftest() -> int:
    """在 /tmp 运行全项隔离自测:无 __file__ 锚、自定义 role、cmd_update 拒幻觉、双 feature_list 冲突、安全 --rebuild、指针跳过。"""
    results: list[tuple[str, bool]] = []
    script = Path(__file__).resolve()
    tmp = Path(tempfile.mkdtemp(prefix="state-db-selftest-"))
    try:
        # 构造自定义业务仓库(非 git,带自定义 role「模块代码」与 AGENTS.md 围栏 + CLAUDE.md=@AGENTS.md 指针)
        r = tmp / "biz"
        (r / "harness" / "state").mkdir(parents=True)
        (r / "src").mkdir(parents=True)
        (r / "src" / "app.py").write_text("print('ok')\n", encoding="utf-8")
        (r / "AGENTS.md").write_text(
            "# AGENTS\n\n<!-- psm:begin -->\n- 待刷\n<!-- psm:end -->\n", encoding="utf-8"
        )
        (r / "CLAUDE.md").write_text("@AGENTS.md\n\n若工具未展开请读 AGENTS.md\n", encoding="utf-8")
        rules = {
            "rules": [
                {"match": "exact", "path": "AGENTS.md", "role": "治理"},
                {"match": "prefix", "path": "src/", "role": "模块代码"},
                {"match": "default", "path": "", "role": "其他"},
            ]
        }
        (r / "harness/state/role-rules.json").write_text(json.dumps(rules, ensure_ascii=False, indent=2), encoding="utf-8")
        init_state = {
            "meta": {
                "schema_version": 1,
                "generated_at": "2026-12-08T10:00:00+08:00",
                "description": "test",
                "source_of_truth": "harness/state/state.json",
                "bootstrap": "2026-12-08",
                "next": "step1",
                "status_line": "active",
            },
            "entities": {
                "AGENTS.md": {"role": "治理", "lifecycle": "生效"},
            },
            "tree": {
                "mainline": "biz-main",
                "nodes": [
                    {"id": "biz-main", "type": "feature", "title": "Biz", "status": "活跃", "started": "2026-12-08"}
                ],
            },
            "host": {"detected_at": "2026-12-08", "current": "codex", "profiles": {}},
        }
        (r / "harness/state/state.json").write_text(json.dumps(init_state, ensure_ascii=False, indent=2), encoding="utf-8")

        def call(args_list, cwd=r):
            return subprocess.run([sys.executable, str(script), *args_list], cwd=cwd, capture_output=True, text=True)

        # T1: 无 git 子目录向上探测 + init(v2)
        p1 = call(["init"], cwd=r / "src")
        ver = sqlite3.connect(r / "harness/state/state.db").execute("PRAGMA user_version").fetchone()[0]
        results.append(("无 git 子目录向上探测 + init user_version=2", p1.returncode == 0 and ver == 2))

        # T2: register 自定义业务 role + 投影跳过 CLAUDE.md 指针只更新 AGENTS.md
        p2 = call(["--repo-root", str(r), "register", "src/app.py"])
        agents_txt = (r / "AGENTS.md").read_text(encoding="utf-8")
        claude_txt = (r / "CLAUDE.md").read_text(encoding="utf-8")
        results.append(("register 自定义 role + 动态投影跳过指针文件", p2.returncode == 0 and "status_line" not in claude_txt and "- 当前状态:active" in agents_txt and "psm:begin" not in claude_txt))

        # T3: cmd_update 拒绝幻觉 role(exit 2) + 允许合法 role(exit 0)
        p3_bad = call(["--repo-root", str(r), "update", "src/app.py", "role=不存在角色"])
        p3_good = call(["--repo-root", str(r), "update", "src/app.py", "role=其他"])
        results.append(("cmd_update 拒绝幻觉 role exit 2", p3_bad.returncode == 2))
        results.append(("cmd_update 允许合法 role exit 0", p3_good.returncode == 0))

        # T4: init --rebuild 分叉拒绝 exit 1 vs 干净 v1→v2 成功 exit 0
        c = sqlite3.connect(r / "harness/state/state.db")
        c.execute("PRAGMA user_version=1")
        c.execute("UPDATE entities SET freshness_note='diverge'")
        c.commit()
        c.close()
        p4_div = call(["--repo-root", str(r), "init", "--rebuild"])
        results.append(("init --rebuild 检测到未导出分叉拒 rebuild exit 1", p4_div.returncode == 1))

        # 重造干净 v1 db 与 json 同构 → --rebuild 升级成功
        (r / "harness/state/state.db").unlink()
        for suf in ("-wal", "-shm"):
            if Path(f"{r / 'harness/state/state.db'}{suf}").exists():
                Path(f"{r / 'harness/state/state.db'}{suf}").unlink()
        v1_conn = sqlite3.connect(r / "harness/state/state.db")
        v1_conn.executescript(DDL)
        v1_conn.execute("PRAGMA user_version=1")
        now_state = json.loads((r / "harness/state/state.json").read_text(encoding="utf-8"))
        import_state(v1_conn, now_state)
        v1_conn.execute("INSERT INTO meta VALUES('last_export_hash', ?)", (sha12(build_export_text(v1_conn)),))
        v1_conn.commit()
        v1_conn.close()
        p4_ok = call(["--repo-root", str(r), "init", "--rebuild"])
        ver_after = sqlite3.connect(r / "harness/state/state.db").execute("PRAGMA user_version").fetchone()[0]
        results.append(("init --rebuild 干净 v1→v2 安全迁移 exit 0", p4_ok.returncode == 0 and ver_after == 2))

        # T5: 双 feature_list.json 冲突 exit 2
        (r / ".claude").mkdir(exist_ok=True)
        (r / ".claude/feature_list.json").write_text('{"features":[]}', encoding="utf-8")
        (r / "harness/feature_list.json").write_text('{"features":[]}', encoding="utf-8")
        p5 = call(["--repo-root", str(r), "export"])
        results.append(("双路径 feature_list.json 冲突阻断 exit 2", p5.returncode == 2))

        # T6: role-rules.json 缺失拒写 exit 2
        (r / "harness/feature_list.json").unlink()
        (r / "harness/state/role-rules.json").unlink()
        p6 = call(["--repo-root", str(r), "register", "CLAUDE.md"])
        results.append(("缺失 role-rules.json 拒写 exit 2", p6.returncode == 2))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    for label, ok in results:
        print(f"  {'✓' if ok else '✗'} {label}")
    all_ok = all(ok for _, ok in results)
    print(f"state-db selftest: {sum(1 for _, ok in results if ok)}/{len(results)} {'全绿 ✓' if all_ok else '失败 ✗'}")
    return 0 if all_ok else 1


def _extract_repo_root_flag(argv: list[str]) -> tuple[str | None, list[str]]:
    """支持在子命令前或后传入 --repo-root PATH(或 --repo-root=PATH)。"""
    cleaned: list[str] = []
    explicit: str | None = None
    i = 0
    while i < len(argv):
        tok = argv[i]
        if tok == "--repo-root":
            if i + 1 >= len(argv):
                raise ConstraintError("--repo-root 缺少路径参数")
            if explicit is not None:
                raise ConstraintError("--repo-root 重复指定")
            explicit = argv[i + 1]
            i += 2
            continue
        if tok.startswith("--repo-root="):
            if explicit is not None:
                raise ConstraintError("--repo-root 重复指定")
            explicit = tok.split("=", 1)[1]
            i += 1
            continue
        cleaned.append(tok)
        i += 1
    return explicit, cleaned


def main(argv=None) -> int:
    raw = list(sys.argv[1:] if argv is None else argv)
    try:
        explicit_root, rest = _extract_repo_root_flag(raw)
    except ConstraintError as exc:
        print(f"参数错误(2):{exc}", file=sys.stderr)
        return EXIT_CONSTRAINT

    ap = argparse.ArgumentParser(description="项目状态机 SQLite 写介质(通用版)")
    ap.add_argument("--selftest", action="store_true", help="在 /tmp 运行隔离自测")
    sub = ap.add_subparsers(dest="command", required=False)
    p_init = sub.add_parser("init", help="建库 + 全量导入 + 首导出验证(幂等;未导出事务拒绝)")
    p_init.add_argument("--rebuild", action="store_true", help="安全验证旧库后备份重建至当前 DB_VERSION")
    p = sub.add_parser("register", help="登记实体(文件);role 缺省按 role-rules 推断")
    p.add_argument("path")
    p.add_argument("--role")
    p.add_argument("--freshness-note")
    p = sub.add_parser("update", help="更新实体字段(role/lifecycle/freshness_note)")
    p.add_argument("path")
    p.add_argument("fields", nargs="+", metavar="field=value")
    p = sub.add_parser("retire", help="lifecycle → 已退役(标记非删除)")
    p.add_argument("path")
    p = sub.add_parser("batch-scan", help="批量登记(缺省 = git ls-files 全仓扫描)")
    p.add_argument("paths", nargs="*", metavar="path")
    p = sub.add_parser("query", help="只读 SQL 查询(query_only;仅 SELECT)")
    p.add_argument("--sql", required=True)
    sub.add_parser("export", help="手动触发投影三件套(state.json/state.md/围栏)")
    sub.add_parser("re-import", help="state.json 全量覆盖 db(手编兜底回流;db 脏则拒绝)")
    args = ap.parse_args(rest)

    if args.selftest:
        return run_selftest()
    if not args.command:
        ap.print_help(sys.stderr)
        return EXIT_CONSTRAINT

    try:
        root = resolve_repo_root(explicit_root)
        if args.command == "init":
            return cmd_init(root, args)
        resolve_feature_list(root)  # 所有子命令先拦截双路径 feature_list 冲突
        db_path = root / "harness/state/state.db"
        if not db_path.exists():
            print(f"错误: db 不存在({db_path})——先运行 init", file=sys.stderr)
            return EXIT_INIT_REFUSED
        try:
            conn = open_db(db_path, create=False)
        except SystemExit as exc:
            print(exc, file=sys.stderr)
            return EXIT_INIT_REFUSED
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
    except ConstraintError as exc:
        print(f"约束拒绝(2):{exc}", file=sys.stderr)
        return EXIT_CONSTRAINT


if __name__ == "__main__":
    sys.exit(main())
