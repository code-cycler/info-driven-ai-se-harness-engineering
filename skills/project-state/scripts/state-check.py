#!/usr/bin/env python3
"""项目状态机断言脚本(project-state 通用自包含版)。

通用断言(承统一状态模型:状态机为源,载体为投影;本仓计数已迁回仓根 audit-check.py):
  ① 派生区一致性【阻断/提醒】:动态扫描 TODO.md 与项目根非指针入口文档(AGENTS.md/CLAUDE.md/GEMINI.md)
     中含 <!-- psm:begin/end --> 的围栏(按 realpath 去重)vs 主档 state.json;至少须有 1 份非指针入口含围栏(防漏检)
  ③ 会话改动登记率【提醒】:本会话改动文件(未提交 + HEAD)vs entities 登记(非 git 仓跳过)
  ④ feature_list ↔ 状态树映射【阻断/提醒】:双路径探测(harness/ > .claude/,共存 exit 2);节点引用须存在
  ⑤ db ↔ state.json 一致性【阻断】:校验 user_version 与 DB_VERSION 一致且经导出器语义比对一致
  ⑥ 退役实体 ↔ waste.log 一致性【阻断】:双向校验 lifecycle=已退役 ↔ 退役台账

EXIT 码:0 = 全过;1 = 仅提醒级发现;2 = 有阻断级发现或参数冲突。
用法:
  python3 state-check.py [--repo-root PATH | REPO_POS] [--verbose] [--changes f1,f2]
  python3 state-check.py --selftest
"""
import argparse
import importlib.util
import json
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

RE_FRANGE = re.compile(r"F(\d{3,4})\s*[-–]\s*F(\d{3,4})")
RE_FONE = re.compile(r"F(\d{3,4})")

FENCE_BEGIN = "<!-- psm:begin -->"
FENCE_END = "<!-- psm:end -->"
RE_TS = re.compile(r"生成于\s+(\S+\s*\S*)\s*·")
ENTRY_CANDIDATES = ("AGENTS.md", "CLAUDE.md", "GEMINI.md")
PSM_CANDIDATES = ("TODO.md", "AGENTS.md", "CLAUDE.md", "GEMINI.md")
PURGE_ROLLBACK_SENTINEL = "none(不可回退,脱敏级)"


def resolve_repo_root(explicit_flag: str | None = None, pos_arg: str | None = None) -> Path:
    """公共根探测序:显式(--repo-root 或位置参数,互斥) > git rev-parse --show-toplevel > 向上找 harness/ > cwd。"""
    if explicit_flag is not None and pos_arg is not None:
        print("错误: --repo-root 与位置参数 repo 互斥,请仅传其一", file=sys.stderr)
        sys.exit(2)
    raw = explicit_flag if explicit_flag is not None else pos_arg
    if raw is not None:
        return Path(raw).resolve()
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


def resolve_feature_list(repo: Path) -> tuple[Path | None, str | None]:
    """双路径 feature_list.json 探测:优先 harness/,回退 .claude/;共存返回阻断信息(exit 2)。"""
    new_p = repo / "harness" / "feature_list.json"
    old_p = repo / ".claude" / "feature_list.json"
    if new_p.is_file() and old_p.is_file():
        return None, "[④] 双路径冲突:harness/feature_list.json 与 .claude/feature_list.json 同时存在,拒绝静默选边——请合并后删除旧路径"
    if new_p.is_file():
        return new_p, None
    if old_p.is_file():
        return old_p, None
    return None, None


def is_pointer_doc(path: Path) -> bool:
    """首行非空文本以 @ 开头视为极薄指针文件(如 @AGENTS.md),跳过 psm 期望检验。"""
    try:
        for line in path.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if s:
                return s.startswith("@")
    except OSError:
        return False
    return False


def feature_ids_in(text: str) -> set:
    ids: set = set()
    consumed: list = []
    for m in RE_FRANGE.finditer(text):
        a, b = int(m.group(1)), int(m.group(2))
        if a < b and b - a < 60:
            ids.update(f"F{n:03d}" for n in range(a, b + 1))
            consumed.append(m.span())
    for m in RE_FONE.finditer(text):
        if any(s <= m.start() < e for s, e in consumed):
            continue
        ids.add(f"F{int(m.group(1)):03d}")
    return ids


def load_state(repo: Path) -> dict:
    p = repo / "harness" / "state" / "state.json"
    if not p.is_file():
        raise SystemExit(f"错误: 状态机主档不存在({p})——先初始化 harness/state/state.json")
    state = json.loads(p.read_text(encoding="utf-8"))
    if list(state.keys()) != ["meta", "entities", "tree", "host"]:
        raise SystemExit(f"错误: state.json 顶层键序错: {list(state.keys())}(应 meta/entities/tree/host)")
    return state


def expected_projection(state: dict) -> list:
    st = state["meta"].get("status_line", "")
    nxt = state["meta"].get("next", "")
    return [
        "<!-- 指针:全量机器状态见 harness/state/state.json(人读见 harness/state/state.md)-->",
        f"- 当前状态:{st}" if st else "- 当前状态:<!-- 待补 -->",
        f"- 下一步:{nxt}" if nxt else "- 下一步:<!-- 待定 -->",
    ]


# ── 断言① 派生区一致性(动态载体 + realpath 去重 + 入口围栏防漏检) ──
def assert1(repo: Path, state: dict) -> tuple:
    blocking, remind = [], []
    exp = expected_projection(state)
    seen_real: set[Path] = set()
    entry_has_fence = False

    for rel in PSM_CANDIDATES:
        f = repo / rel
        if not f.is_file():
            continue
        if rel in ENTRY_CANDIDATES and is_pointer_doc(f):
            continue
        real = f.resolve()
        if real in seen_real:
            continue
        seen_real.add(real)
        text = f.read_text(encoding="utf-8")
        has_begin = FENCE_BEGIN in text
        has_end = FENCE_END in text
        if not has_begin and not has_end:
            if rel == "TODO.md":
                remind.append(f"[①] {rel}: 投影围栏未落地(过渡态;含围栏后漂移即阻断)")
            continue
        if has_begin != has_end:
            blocking.append(f"[①] {rel}: psm 围栏不完整(缺 begin 或 end)")
            continue
        if rel in ENTRY_CANDIDATES:
            entry_has_fence = True
        inner = text.split(FENCE_BEGIN, 1)[1].split(FENCE_END, 1)[0]
        lines = [l for l in inner.splitlines() if l.strip()]
        ts_lines = [l for l in lines if "生成于" in l]
        body = [l.strip() for l in lines if "生成于" not in l]
        if not ts_lines:
            blocking.append(f"[①] {rel}: 围栏缺自声明行(生成时间戳)")
        else:
            m = RE_TS.search(ts_lines[0])
            if not m:
                blocking.append(f"[①] {rel}: 自声明行时间戳格式无法解析")
            elif m.group(1).strip()[:10] != state["meta"]["generated_at"][:10]:
                blocking.append(
                    f"[①] {rel}: 围栏时间戳({m.group(1).strip()[:10]})≠ 主档生成日({state['meta']['generated_at'][:10]})——投影过期"
                )
        if body != exp:
            blocking.append(f"[①] {rel}: 围栏内容与主档不符(文件-文件漂移):期望 {exp} vs 实际 {body}")

    if not entry_has_fence:
        remind.append(
            "[①] 项目根未找到含 <!-- psm:begin/end --> 围栏的非指针入口文档(AGENTS.md/CLAUDE.md/GEMINI.md)——防入口围栏误删漏检"
        )
    return blocking, remind


# ── 断言③ 会话改动登记率 ──
def collect_changes(repo: Path) -> "list[str] | None":
    try:
        out = subprocess.run(
            ["git", "-c", "core.quotepath=false", "status", "--short", "-uall"],
            cwd=repo, capture_output=True, text=True, check=True,
        ).stdout
        head = subprocess.run(
            ["git", "-c", "core.quotepath=false", "diff-tree", "--no-commit-id", "--name-only", "-r", "HEAD"],
            cwd=repo, capture_output=True, text=True, check=True,
        ).stdout
    except (subprocess.SubprocessError, FileNotFoundError):
        return None
    paths = set()
    for line in (out + head).splitlines():
        p = line.strip().split()[-1] if line.strip() else ""
        if p and not p.startswith(".git"):
            paths.add(p)
    return sorted(paths)


def assert3(repo: Path, state: dict, changes=None) -> tuple:
    remind, notes = [], []
    paths = changes if changes is not None else collect_changes(repo)
    if paths is None:
        notes.append("[③] 非 git 仓库,断言③跳过")
        return remind, notes
    if not paths:
        notes.append("[③] 本会话无改动文件")
        return remind, notes
    core_files = {
        "TODO.md", "CHANGELOG.md", "PROJECT-OVERVIEW.md",
        "harness/STATUS-LOG.md", ".claude/feature_list.json",
        "harness/feature_list.json", "harness/progress.txt",
        ".claude/progress.txt", ".claude/claude-progress.txt",
    }
    unreg = [
        p for p in paths
        if p not in state["entities"]
        and not p.startswith("waste/")
        and (repo / p).exists()
    ]
    if unreg:
        pct = round((len(paths) - len(unreg)) / len(paths) * 100)
        core_miss = [p for p in unreg if p in core_files]
        sev = "核心状态文件漏记(升阻断注意)" if core_miss else "未登记"
        remind.append(
            f"[③] 会话改动 {len(paths)} 文件登记率 {pct}%:{sev} {len(unreg)} 个"
            f"({', '.join(unreg[:8])}{'…' if len(unreg) > 8 else ''})——batch-scan 输入"
        )
    return remind, notes


# ── 断言④ feature_list ↔ 状态树映射 ──
def assert4(repo: Path, state: dict) -> tuple:
    blocking, remind = [], []
    fl, conflict = resolve_feature_list(repo)
    if conflict:
        blocking.append(conflict)
        return blocking, remind
    if not fl:
        remind.append("[④] feature_list.json 不存在(跳过)")
        return blocking, remind
    feats = json.loads(fl.read_text(encoding="utf-8"))["features"]
    known = {f["id"] for f in feats}
    covered: set = set()
    for node in state["tree"]["nodes"]:
        refs = feature_ids_in(str(node.get("links", {}).get("feature_list", "")))
        missing = refs - known
        if missing:
            blocking.append(f"[④] 树节点 {node['id']} 引用不存在的 feature: {sorted(missing)}")
        covered |= refs
    started_dates = sorted(n["started"] for n in state["tree"]["nodes"] if n.get("started"))
    since = started_dates[0] if started_dates else None
    if since:
        for f in feats:
            if str(f.get("created_at", "")) >= since and f["id"] not in covered:
                remind.append(
                    f"[④] feature {f['id']} 创建于状态机启用后({f['created_at'][:10]} ≥ {since})但未被树节点覆盖"
                )
    return blocking, remind


# ── 断言⑤ db ↔ state.json 一致性 ──
def _load_state_db_module():
    src = Path(__file__).resolve().parent / "state-db.py"
    spec = importlib.util.spec_from_file_location("state_db_mod", src)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _diff_entities(db_ents: dict, json_ents: dict) -> list:
    diffs = []
    only_db = sorted(set(db_ents) - set(json_ents))[:5]
    only_json = sorted(set(json_ents) - set(db_ents))[:5]
    if only_db:
        diffs.append(f"db 独有实体 {len(set(db_ents) - set(json_ents))} 个:{only_db}")
    if only_json:
        diffs.append(f"json 独有实体 {len(set(json_ents) - set(db_ents))} 个:{only_json}")
    for p in sorted(set(db_ents) & set(json_ents)):
        if db_ents[p] != json_ents[p]:
            diffs.append(f"实体 {p}:db={db_ents[p]} vs json={json_ents[p]}")
        if len(diffs) >= 8:
            break
    return diffs


def assert5(repo: Path, state: dict) -> tuple:
    blocking, remind = [], []
    db_path = repo / "harness" / "state" / "state.db"
    if not db_path.exists():
        gitignore = repo / ".gitignore"
        adopted = gitignore.is_file() and "state.db" in gitignore.read_text(encoding="utf-8")
        if adopted:
            blocking.append(
                "[⑤] state.db 缺失但 .gitignore 已声明 db 轨(采用后缺失 = 异常)——"
                "恢复:运行 state-db.py init(从 git 里 state.json 重建)"
            )
        else:
            remind.append("[⑤] state.db 不存在(db 轨未启用或未 init)——启用:运行 state-db.py init")
        return blocking, remind
    try:
        mod = _load_state_db_module()
        conn = sqlite3.connect(db_path)
        try:
            uv = conn.execute("PRAGMA user_version").fetchone()[0]
            if uv != mod.DB_VERSION:
                blocking.append(
                    f"[⑤] db user_version={uv} ≠ 工具版本 {mod.DB_VERSION}——"
                    f"恢复:运行 state-db.py init --rebuild 安全迁移(或升人)"
                )
                return blocking, remind
            db_state = json.loads(mod.build_export_text(conn))
        finally:
            conn.close()
    except Exception as exc:
        blocking.append(f"[⑤] db 读取/导出失败({exc})——疑似损坏或版本不匹配,恢复:init --rebuild 或升人")
        return blocking, remind
    if db_state == state:
        return blocking, remind
    diffs = []
    if db_state.get("meta") != state.get("meta"):
        dm, jm = db_state.get("meta") or {}, state.get("meta") or {}
        bad = [f"{k}: db={dm.get(k)!r} vs json={jm.get(k)!r}"
               for k in sorted(set(dm) | set(jm)) if dm.get(k) != jm.get(k)]
        diffs.append("meta " + ";".join(bad[:3]))
    if db_state.get("entities") != state.get("entities"):
        diffs.extend(_diff_entities(db_state.get("entities") or {}, state.get("entities") or {}))
    if db_state.get("tree") != state.get("tree"):
        dt, jt = db_state.get("tree") or {}, state.get("tree") or {}
        diffs.append(
            f"树不一致(mainline db={dt.get('mainline')!r} vs json={jt.get('mainline')!r};"
            f"节点数 {len(dt.get('nodes') or [])} vs {len(jt.get('nodes') or [])})"
        )
    if db_state.get("host") != state.get("host"):
        diffs.append("host 档案不一致")
    blocking.append(
        "[⑤] db ↔ state.json 语义分叉:" + " | ".join(diffs[:8]) + ("…" if len(diffs) > 8 else "")
        + "——恢复路径:db 侧新 = export 投影 / json 侧新 = re-import 回流 / 无法判断 = 升人"
    )
    return blocking, remind


# ── 断言⑥ 退役实体 ↔ 退役台账一致 ──
def _load_waste_log(repo: Path) -> list:
    wl = repo / "waste" / "waste.log"
    if not wl.is_file():
        return []
    entries = []
    for ln, line in enumerate(wl.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        try:
            entries.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise ValueError(f"waste.log 第 {ln} 行非 JSON:{exc}")
    return entries


def _waste_entry_matches(entry: dict, entity_path: str) -> bool:
    for k in ("path", "dest"):
        v = str(entry.get(k, "") or "")
        if v and entity_path.startswith(v):
            return True
    return False


def assert6(repo: Path, state: dict) -> tuple:
    blocking = []
    entries = _load_waste_log(repo)
    ents = state["entities"]
    for p in sorted(p for p, e in ents.items() if e.get("lifecycle") == "已退役"):
        if not any(_waste_entry_matches(en, p) for en in entries):
            blocking.append(f"[⑥] 实体 {p} 已退役但 waste.log 无匹配条目(锚 = 旧路径 path / 落位 dest)——台账补录或恢复 lifecycle")
    for en in entries:
        if en.get("tier") not in ("hard", "purge"):
            continue
        path, dest = str(en.get("path", "")), str(en.get("dest", ""))
        if en.get("tier") == "purge" and en.get("rollback") != PURGE_ROLLBACK_SENTINEL:
            blocking.append(
                f"[⑥] purge 条目 {path} rollback 必为哨值 {PURGE_ROLLBACK_SENTINEL!r}(实际 {en.get('rollback')!r})"
            )
        if path:
            for pp in sorted(ents):
                if pp.startswith(path) and ents[pp].get("lifecycle") != "已退役":
                    blocking.append(f"[⑥] 台账 {path}(tier={en.get('tier')})下实体 {pp} lifecycle={ents[pp].get('lifecycle')}(应已退役)")
        if dest:
            for dp in sorted(ents):
                if dp == "waste/waste.log" or not dp.startswith(dest):
                    continue
                if ents[dp].get("lifecycle") != "已退役":
                    blocking.append(f"[⑥] 台账 dest {dest} 下实体 {dp} lifecycle={ents[dp].get('lifecycle')}(应已退役)")
    return blocking, []


def run_all(repo: Path, changes=None, verbose=False, quiet=False) -> int:
    state = load_state(repo)
    b1, r1 = assert1(repo, state)
    r3, n3 = assert3(repo, state, changes)
    b4, r4 = assert4(repo, state)
    b5, r5 = assert5(repo, state)
    b6, r6 = assert6(repo, state)
    blocking, remind, notes = b1 + b4 + b5 + b6, r1 + r3 + r4 + r5 + r6, n3
    if not quiet:
        print(f"状态机断言:实体 {len(state['entities'])} / 树节点 {len(state['tree']['nodes'])} / 主线 {state['tree']['mainline']}")
        for line in blocking:
            print(line)
        if remind:
            print(f"-- 提醒 {len(remind)} 条{'(明细)' if verbose else '(--verbose 看明细)'} --")
            if verbose:
                for line in remind:
                    print(line)
        else:
            print("-- 无提醒级发现 --")
        for line in notes:
            print(line)
        if blocking:
            print(f"\n共 {len(blocking)} 处阻断级发现。修复后复跑。")
    return 2 if blocking else (1 if remind else 0)


# ── 内建自测(①③④⑤⑥ + 通用化防回归/指针/冲突/--rebuild/--repo-root 互斥) ──
def selftest() -> int:
    results = []
    tmp_roots: list[Path] = []
    state_db_script = Path(__file__).resolve().parent / "state-db.py"
    self_script = Path(__file__).resolve()

    def mk_fixture(entities_extra=None, tree_node=None, fl_features=None, fl_at_harness=False,
                   dual_fl=False, todo_fence=None, entry_files=None, readme_text=None,
                   init_db=False, diverge_db=False, gitignore_db=False, waste_log=None,
                   role_rules=None, with_git=False):
        root = Path(tempfile.mkdtemp(prefix="psm-selftest-"))
        tmp_roots.append(root)
        st = root / "harness" / "state"
        st.mkdir(parents=True)
        rules = role_rules or {
            "rules": [
                {"match": "exact", "path": "TODO.md", "role": "核心状态"},
                {"match": "prefix", "path": "src/", "role": "业务代码"},
                {"match": "prefix", "path": "skills/", "role": "代码"},
                {"match": "default", "path": "", "role": "其他"},
            ]
        }
        (st / "role-rules.json").write_text(json.dumps(rules, ensure_ascii=False, indent=2), encoding="utf-8")
        node = tree_node or {"id": "t-feature", "type": "feature", "title": "T", "status": "活跃",
                             "started": "2026-10-22",
                             "links": {"feature_list": "F001–F002"}, "note": ""}
        state = {
            "meta": {"schema_version": 1, "generated_at": "2026-10-28T19:35:00+08:00", "next": "T 下一步", "status_line": "T 当前状态"},
            "entities": dict(entities_extra or {}),
            "tree": {"mainline": node["id"], "nodes": [node]},
            "host": {"detected_at": "2026-10-28", "current": "zcode", "profiles": {}},
        }
        (st / "state.json").write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
        if readme_text:
            (root / "README.md").write_text(readme_text, encoding="utf-8")
        fl = {"features": fl_features if fl_features is not None else [
            {"id": "F001", "created_at": "2026-10-22T00:00:00+08:00", "passes": False},
            {"id": "F002", "created_at": "2026-10-22T00:00:00+08:00", "passes": False}]}
        if fl_at_harness or dual_fl:
            (root / "harness" / "feature_list.json").write_text(json.dumps(fl), encoding="utf-8")
        if not fl_at_harness and not dual_fl:
            (root / ".claude").mkdir(exist_ok=True)
            (root / ".claude" / "feature_list.json").write_text(json.dumps(fl), encoding="utf-8")
        good_fence = (
            f"{FENCE_BEGIN}\n<!-- 自声明:生成于 2026-10-28T19:35:00+08:00 · 以 state.json 为准 · 围栏内禁手改 -->\n"
            + "\n".join(expected_projection(state)) + f"\n{FENCE_END}\n"
        )
        (root / "TODO.md").write_text(todo_fence if todo_fence is not None else good_fence, encoding="utf-8")
        entries = entry_files if entry_files is not None else {"CLAUDE.md": good_fence}
        for name, content in entries.items():
            (root / name).write_text(content if content != "__GOOD__" else good_fence, encoding="utf-8")
        if gitignore_db:
            (root / ".gitignore").write_text("state.db\nstate.db-wal\nstate.db-shm\n", encoding="utf-8")
        if waste_log is not None:
            wdir = root / "waste"
            wdir.mkdir(parents=True, exist_ok=True)
            (wdir / "waste.log").write_text(waste_log, encoding="utf-8")
        if with_git:
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        if init_db or diverge_db:
            r = subprocess.run(
                [sys.executable, str(state_db_script), "--repo-root", str(root), "init"],
                capture_output=True, text=True,
            )
            if r.returncode != 0:
                raise RuntimeError(f"fixture init 失败:{r.stderr}")
            if diverge_db:
                c = sqlite3.connect(st / "state.db")
                c.execute("UPDATE entities SET lifecycle='已收口' WHERE rowid=1")
                c.commit()
                c.close()
        if dual_fl:  # init 之后再落第二份,用于测 state-check 自身对双路径冲突的阻断
            (root / ".claude").mkdir(exist_ok=True)
            (root / ".claude" / "feature_list.json").write_text(json.dumps(fl), encoding="utf-8")
        return root, state

    def run_case(name, expect_code, **kw):
        changes = kw.pop("changes", [])
        root, _ = mk_fixture(**kw)
        code = run_all(root, changes=changes, quiet=True)
        ok = code == expect_code
        results.append((name, expect_code, code, ok))
        print(f"  T:{name}: 期望 exit {expect_code} / 实际 {code} —— {'✓' if ok else '✗'}")
        return root

    try:
        ents = {f"skills/s{i}/SKILL.md": {"role": "代码", "lifecycle": "生效"} for i in (1, 2, 3)}
        base = dict(entities_extra=ents)
        run_case("①正:围栏一致(db 未 init,⑤叠加提醒)", 1, **base)
        run_case("①反:围栏内容漂移 → 阻断", 2, **{**base, "todo_fence": f"{FENCE_BEGIN}\n<!-- 自声明:生成于 2026-10-28 · x -->\n- 主线:被手改了\n{FENCE_END}"})
        run_case("①反:无围栏(过渡态)→ 提醒", 1, **{**base, "todo_fence": "头部无围栏", "entry_files": {"CLAUDE.md": "亦无"}})
        run_case("①防漏检:只有指针 CLAUDE=@AGENTS 且 AGENTS 缺围栏 → 提醒(不静默0)", 1,
                 init_db=True, entities_extra=ents,
                 entry_files={"CLAUDE.md": "@AGENTS.md\n", "AGENTS.md": "# AGENTS 无围栏\n"})
        run_case("①泛化正:AGENTS 含围栏 + CLAUDE=@AGENTS 指针 + db一致 → exit 0", 0,
                 init_db=True, entities_extra=ents,
                 entry_files={"CLAUDE.md": "@AGENTS.md\n", "AGENTS.md": "__GOOD__"})
        run_case("①实测:不同 skill 计数文本已剥离不再触发断言②(init后 exit 0)", 0,
                 init_db=True, entities_extra=ents, readme_text="共 99 个 skill。")
        run_case("③反:改动未登记 → 提醒", 1, changes=["untracked/new.md"], **base)
        run_case("③正:改动全登记(⑤叠加提醒)", 1, changes=["skills/s1/SKILL.md"], **base)
        run_case("④正:harness/feature_list 新路径支持(init后 exit 0)", 0,
                 init_db=True, fl_at_harness=True, **base)
        run_case("④反:双路径 feature_list 共存冲突 → 阻断 exit 2", 2,
                 init_db=True, dual_fl=True, **base)
        run_case("④反:节点引用不存在 feature → 阻断", 2, **{**base, "fl_features": [{"id": "F001", "created_at": "2026-10-01T00:00:00+08:00", "passes": True}]})
        run_case("④反:新 feature 未被节点覆盖 → 提醒", 1, **{**base, "fl_features": [
            {"id": "F001", "created_at": "2026-10-22T00:00:00+08:00", "passes": False},
            {"id": "F002", "created_at": "2026-10-22T00:00:00+08:00", "passes": False},
            {"id": "F050", "created_at": "2026-10-25T00:00:00+08:00", "passes": False}]})
        run_case("⑤正:db 与 json 语义一致(init 后)——全绿代表", 0, **{**base, "init_db": True})
        run_case("⑤反:db 直改未投影 → 阻断", 2, **{**base, "init_db": True, "diverge_db": True})
        run_case("⑤反:db 缺失但 .gitignore 已声明 → 阻断", 2, **{**base, "gitignore_db": True})
        run_case("⑤基线:db 缺失且未采用 → 提醒", 1, **base)

        # ⑤ user_version 不匹配阻断
        r_v1, _ = mk_fixture(init_db=True, **base)
        c = sqlite3.connect(r_v1 / "harness/state/state.db")
        c.execute("PRAGMA user_version=1")
        c.commit()
        c.close()
        v1_code = run_all(r_v1, changes=[], quiet=True)
        results.append(("⑤反:db user_version=1 不匹配 → 阻断", 2, v1_code, v1_code == 2))
        print(f"  T:⑤反:db user_version=1 不匹配 → 阻断: 期望 exit 2 / 实际 {v1_code} —— {'✓' if v1_code == 2 else '✗'}")

        retired_ents = {**ents, "waste/skills/g/SKILL.md": {"role": "代码", "lifecycle": "已退役"}}
        wl_hard = ('{"ts":"2026-11-02","path":"skills/g/","dest":"waste/skills/g/","tier":"hard",'
                   '"reason":"T","rollback":"waste/skills/g/ 找回","by":"user-decision"}')
        run_case("⑥正:已退役实体 ↔ hard 条目双锚匹配(⑤叠加提醒)", 1,
                 entities_extra=retired_ents, waste_log=wl_hard)
        run_case("⑥反:已退役实体无台账条目 → 阻断", 2, entities_extra=retired_ents)
        run_case("⑥反:purge 条目 rollback 非哨值 → 阻断", 2, entities_extra=retired_ents,
                 waste_log=wl_hard.replace('"tier":"hard"', '"tier":"purge"'))
        run_case("⑥反:hard 条目 path 实体在但生效(双锚 ⇐)→ 阻断", 2, **base,
                 waste_log=wl_hard.replace("skills/g/", "skills/s1/").replace("waste/skills/g/", "waste/skills/s1/"))
        run_case("⑥豁免:无 tier 存量条目不做 ⇐ 校验(⑤叠加提醒)", 1, **base,
                 waste_log='{"ts":"2026-08-19","path":"skills/s1/","dest":"waste/skills/s1/",'
                          '"reason":"T 五字段历史形态","by":"user-decision"}')

        # 参数互斥 + CLI 自动探测(git vs 无 git 向上探测)
        r_git, _ = mk_fixture(init_db=True, with_git=True, **base)
        (r_git / "sub").mkdir()
        p_git = subprocess.run([sys.executable, str(self_script)], cwd=r_git / "sub", capture_output=True, text=True)
        results.append(("CLI:有 git 子目录向上探测 exit 0", 0, p_git.returncode, p_git.returncode == 0))
        print(f"  T:CLI:有 git 子目录向上探测: 期望 exit 0 / 实际 {p_git.returncode} —— {'✓' if p_git.returncode == 0 else '✗'}")

        p_mut = subprocess.run([sys.executable, str(self_script), "--repo-root", str(r_git), str(r_git)],
                               cwd=r_git, capture_output=True, text=True)
        results.append(("CLI:--repo-root 与位置参数互斥 exit 2", 2, p_mut.returncode, p_mut.returncode == 2))
        print(f"  T:CLI:--repo-root 与位置参数互斥: 期望 exit 2 / 实际 {p_mut.returncode} —— {'✓' if p_mut.returncode == 2 else '✗'}")
    finally:
        for tr in tmp_roots:
            shutil.rmtree(tr, ignore_errors=True)

    ok = all(r[3] for r in results)
    print(f"\nstate-check 自测 {len(results)} 用例: {'全绿 ✓' if ok else '存在失败 ✗'}")
    return 0 if ok else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="项目状态机断言脚本(通用版)")
    ap.add_argument("pos_repo", nargs="?", default=None, help="项目根(与 --repo-root 互斥)")
    ap.add_argument("--repo-root", default=None, help="项目根路径(与位置参数互斥)")
    ap.add_argument("--verbose", action="store_true", help="显示提醒明细")
    ap.add_argument("--changes", default=None, help="注入逗号分隔改动路径(覆盖 git status 扫描)")
    ap.add_argument("--selftest", action="store_true", help="在 /tmp 运行内建正反用例")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()

    repo = resolve_repo_root(args.repo_root, args.pos_repo)
    changes = [p for p in args.changes.split(",") if p] if args.changes is not None else None
    return run_all(repo, changes=changes, verbose=args.verbose)


if __name__ == "__main__":
    sys.exit(main())
