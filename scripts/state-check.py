#!/usr/bin/env python3
"""项目状态机断言脚本(P2/F055,规格 = L1 契约「断言判据」节 + L2-build P2)。

四断言(承 ADR-0027 统一状态模型:状态机为源,载体为投影):

  ① 派生区一致性【阻断】:投影围栏区(`<!-- psm:begin/end -->`)vs 主档 state.json
     ——围栏未落地 = 提醒(P3 前过渡态);围栏在而内容/时间戳与主档不符 = 阻断(文件-文件
     漂移,自动修载体属修复协议,本脚本只断言不改)
  ② 家族计数单源【提醒】:全仓计数表述(读侧)vs 状态机实体统计(skill 目录去重数);
     状态机未全量前恒为提醒(P6 batch-scan 全量后升为准);audit-check 计数段
     (skills/ 实数)并行兜底至 P6 删除——接管 ≠ 换数据源为 skills/ 实数(L1 契约,
     grill W01 Q6;L2 P2-4 按 L1 对齐:2026-10-28 实现期注记)
  ③ 会话改动登记率【提醒】:本会话改动文件(未提交 + 最近一次提交)vs entities 登记;
     未登记清单 = batch-scan 输入(分级拦截:核心状态文件漏记在 P4 后升阻断,现提醒)
  ④ feature_list ↔ 状态树映射【阻断】:节点引用的 feature id 必须存在(阻断);
     状态机启用(树最早节点 started)后创建的 feature 未被任何节点覆盖 = 提醒
  ⑤ db ↔ state.json 一致性【阻断】(state-sqlite F062,ADR-0029 写介质信任锚):
     db 全表语义(经导出器重建)vs 主档 state.json 逐层比对——分叉(手编未回流 / db 未投影 /
     崩溃窗口)即阻断;db 缺失 = 提醒引导 init,.gitignore 已声明 state.db(= 项目采用 db 轨)
     后缺失升阻断;db 损坏/user_version 不匹配 = 阻断(恢复:init 重建)
  ⑥ 退役实体 ↔ 退役台账一致【阻断】(destructive-update F070,ADR-0031 语义的机械防线;
     条文 = L1 契约二,waste.log 格式 = 契约三,# 注释行跳过、无 tier 存量条目历史豁免):
     (⇒) lifecycle=已退役 的实体 ⇒ waste.log 必有匹配条目(实体路径以条目 path(旧路径)
     或 dest(waste/ 落位)前缀匹配——覆盖「实体键 = waste/ 新路径」存量形态);
     (⇐) tier∈{hard,purge} 条目 ⇒ 双锚:条目 path 实体(若登记)必已退役 + dest 下实体
     (若登记,台账 waste.log 自身除外)必已退役;purge 条目 rollback 必为哨值
     "none(不可回退,脱敏级)"

EXIT 码:0 = 全过;1 = 仅提醒级发现;2 = 有阻断级发现。
check-only:只报告,绝不修改文件。

用法:
  python3 scripts/state-check.py [--verbose] [--changes f1,f2] [repo根]
  python3 scripts/state-check.py --help        # 断言清单自述
  python3 scripts/state-check.py --selftest    # 内建正反用例(①–⑥ 每断言 ≥1 正 ≥1 反)
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

# ── 断言② 计数表述扫描面(独立副本:P6 audit-check 删除计数段后本脚本自持) ──
COUNT_FILES = [
    "CLAUDE.md",
    "README.md",
    "TODO.md",  # 只扫头部状态区(前 6 行)
    "docs/methodology/practical_v1.md",
    "docs/methodology/philosophy_v7.md",
    "docs/CONTEXT.md",
    "en/README.md",
]
CN_NUM = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "十": 10}
HIST_WORDS = ("收为", "增为", "曾经", "历史", "v4 时期", "旧编号", "✅")
RE_ZH = re.compile(r"([0-9]{1,2}|[一二三四五六七八九十]{1,3})\s*个\s*(?:核心\s*)?(?:方法论\s*)?skill")
RE_EN = re.compile(r"the\s+([0-9]{1,2})\s+core", re.IGNORECASE)
RE_FRANGE = re.compile(r"F(\d+)\s*[-–]\s*F(\d+)")
RE_FONE = re.compile(r"F(\d{3,4})")

# ── 断言① 投影协议(P3 投影写入器与本断言共用格式) ──
FENCE_BEGIN = "<!-- psm:begin -->"
FENCE_END = "<!-- psm:end -->"
RE_TS = re.compile(r"生成于\s+(\S+\s*\S*)\s*·")
PROJECTION_CARRIERS = ["TODO.md", "CLAUDE.md"]  # 首期两处(L1 投影协议)


def to_int(tok: str) -> "int | None":
    if tok.isdigit():
        return int(tok)
    if tok == "十":
        return 10
    if len(tok) == 1:
        return CN_NUM.get(tok)
    if len(tok) == 2 and tok[0] == "十":
        v = CN_NUM.get(tok[1])
        return 10 + v if v else None
    if len(tok) == 2 and tok[1] == "十":
        v = CN_NUM.get(tok[0])
        return v * 10 if v else None
    return None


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
        raise SystemExit(f"错误: 状态机主档不存在({p})——先跑 P1 自举")
    state = json.loads(p.read_text(encoding="utf-8"))
    if list(state.keys()) != ["meta", "entities", "tree", "host"]:
        raise SystemExit(f"错误: state.json 顶层键序错: {list(state.keys())}(应 meta/entities/tree/host)")
    return state


# ── 断言① 派生区一致性 ──
def expected_projection(state: dict) -> list:
    """围栏内期望内容行(时间戳行除外——单独比对 ts 与 meta.generated_at)。
    格式 = L1 投影协议「当前状态一行 + 下步主线」(P3 定稿:status_line 从 meta 派生,
    非 tree 节点行——TODO 头部语义是项目整体状态,树节点只是其一)。"""
    st = state["meta"].get("status_line", "")
    nxt = state["meta"].get("next", "")
    return [
        f"<!-- 指针:全量机器状态见 harness/state/state.json(人读见 harness/state/state.md)-->",
        f"- 当前状态:{st}" if st else "- 当前状态:<!-- 待补 -->",
        f"- 下一步:{nxt}" if nxt else "- 下一步:<!-- 待定 -->",
    ]


def assert1(repo: Path, state: dict) -> tuple:
    blocking, remind = [], []
    exp = expected_projection(state)
    for rel in PROJECTION_CARRIERS:
        f = repo / rel
        if not f.is_file():
            remind.append(f"[①] {rel}: 载体文件不存在(围栏无从落地)")
            continue
        text = f.read_text(encoding="utf-8")
        if FENCE_BEGIN not in text or FENCE_END not in text:
            remind.append(f"[①] {rel}: 投影围栏未落地(P3 前过渡态;落地后未落地=阻断)")
            continue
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
                # 粒度 = 日期级(投影日 vs 主档生成日;细于日级的漂移由内容行兜)
                blocking.append(f"[①] {rel}: 围栏时间戳({m.group(1).strip()[:10]})≠ 主档生成日({state['meta']['generated_at'][:10]})——投影过期")
        if body != exp:
            blocking.append(f"[①] {rel}: 围栏内容与主档不符(文件-文件漂移):期望 {exp} vs 实际 {body}")
    return blocking, remind


# ── 断言② 家族计数单源(读侧) ──
def assert2(repo: Path, state: dict) -> list:
    remind = []
    stated: dict = {}
    for rel in COUNT_FILES:
        f = repo / rel
        if not f.is_file():
            continue
        lines = f.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines[:6] if rel == "TODO.md" else lines, 1):
            if any(w in line for w in HIST_WORDS):
                continue
            for m in list(RE_ZH.finditer(line)) + list(RE_EN.finditer(line)):
                n = to_int(m.group(1))
                if n is not None:
                    stated.setdefault(n, []).append(f"{rel}:{i}")
    registered = len({p.split("/")[1] for p in state["entities"] if p.startswith("skills/") and p.count("/") >= 2})
    if len(stated) > 1:
        detail = "; ".join(f"{n}←{loc[0]}" for n, loc in sorted(stated.items()))
        remind.append(f"[②] 计数表述互相不一致: {detail}(读侧断言)")
    if stated:
        n = next(iter(stated))
        if registered != n:
            remind.append(f"[②] 状态机已登记 skill 目录 {registered} != 表述 {n}(未全量属预期,batch-scan 渐进;P6 全量后此行为准)")
    return remind


# ── 断言③ 会话改动登记率 ──
def collect_changes(repo: Path) -> "list[str] | None":
    try:
        # core.quotepath=false:中文路径默认八进制转义,会与 entities 键(真实中文)不匹配 → 断言③误报(2026-11-01 实锤)
        out = subprocess.run(["git", "-c", "core.quotepath=false", "status", "--short"], cwd=repo, capture_output=True, text=True, check=True).stdout
        head = subprocess.run(
            ["git", "-c", "core.quotepath=false", "diff-tree", "--no-commit-id", "--name-only", "-r", "HEAD"],
            cwd=repo, capture_output=True, text=True, check=True).stdout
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
    unreg = [p for p in paths if p not in state["entities"]]
    if unreg:
        pct = round((len(paths) - len(unreg)) / len(paths) * 100)
        core_miss = [p for p in unreg if p in ("TODO.md", "CHANGELOG.md", "PROJECT-OVERVIEW.md", "harness/STATUS-LOG.md", ".claude/feature_list.json")]
        sev = "核心状态文件漏记(P4 后升阻断)" if core_miss else "未登记"
        remind.append(f"[③] 会话改动 {len(paths)} 文件登记率 {pct}%:{sev} {len(unreg)} 个({', '.join(unreg[:8])}{'…' if len(unreg) > 8 else ''})——batch-scan 输入")
    return remind, notes


# ── 断言④ feature_list ↔ 状态树映射 ──
def assert4(repo: Path, state: dict) -> tuple:
    blocking, remind = [], []
    fl = repo / ".claude" / "feature_list.json"
    if not fl.is_file():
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
                remind.append(f"[④] feature {f['id']} 创建于状态机启用后({f['created_at'][:10]} ≥ {since})但未被树节点覆盖")
    return blocking, remind


# ── 断言⑤ db ↔ state.json 一致性(state-sqlite;语义比对复用导出器,免格式化误报) ──

def _load_state_db_module(repo: Path):
    import importlib.util
    # 用与本脚本同批部署的 state-db.py(而非被测仓库副本):断言⑤的导出器版本 = state-check 自身版本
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
        gitignore = (repo / ".gitignore")
        adopted = gitignore.is_file() and "state.db" in gitignore.read_text(encoding="utf-8")
        if adopted:
            blocking.append("[⑤] state.db 缺失但 .gitignore 已声明 db 轨(采用后缺失 = 异常)——"
                            "恢复:python3 scripts/state-db.py init(从 git 里 state.json 重建)")
        else:
            remind.append("[⑤] state.db 不存在(db 轨未启用或未 init)——启用:python3 scripts/state-db.py init")
        return blocking, remind
    try:
        mod = _load_state_db_module(repo)
        import sqlite3
        conn = sqlite3.connect(db_path)
        try:
            db_state = json.loads(mod.build_export_text(conn))
        finally:
            conn.close()
    except Exception as exc:
        blocking.append(f"[⑤] db 读取/导出失败({exc})——疑似损坏或版本不匹配,恢复:init 重建(升人)")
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
        diffs.append(f"树不一致(mainline db={dt.get('mainline')!r} vs json={jt.get('mainline')!r};"
                     f"节点数 {len(dt.get('nodes') or [])} vs {len(jt.get('nodes') or [])})")
    if db_state.get("host") != state.get("host"):
        diffs.append("host 档案不一致")
    blocking.append("[⑤] db ↔ state.json 语义分叉:" + " | ".join(diffs[:8]) + ("…" if len(diffs) > 8 else "")
                    + "——恢复路径:db 侧新 = export 投影 / json 侧新 = re-import 回流 / 无法判断 = 升人")
    return blocking, remind


# ── 断言⑥ 退役实体 ↔ 退役台账一致(F070;waste.log JSON 行台账,# 注释行跳过) ──

PURGE_ROLLBACK_SENTINEL = "none(不可回退,脱敏级)"


def _load_waste_log(repo: Path) -> list:
    """解析 waste/waste.log(每行一 JSON 对象;# 注释行与空行跳过)。文件缺失 = 空表(软遗忘不强制台账)。"""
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
            raise ValueError(f"waste.log 第 {ln} 行非 JSON:{exc}——台账格式见 destructive-update L1 契约三")
    return entries


def _waste_entry_matches(entry: dict, entity_path: str) -> bool:
    """实体路径 vs 台账条目锚:旧路径 path 或 waste/ 落位 dest 的前缀匹配(空值不匹配)。"""
    for k in ("path", "dest"):
        v = str(entry.get(k, "") or "")
        if v and entity_path.startswith(v):
            return True
    return False


def assert6(repo: Path, state: dict) -> tuple:
    blocking = []
    entries = _load_waste_log(repo)
    ents = state["entities"]
    # (⇒) lifecycle=已退役 ⇒ 台账有匹配条目(锚 = 实体旧路径;path 或 dest 前缀匹配)
    for p in sorted(p for p, e in ents.items() if e.get("lifecycle") == "已退役"):
        if not any(_waste_entry_matches(en, p) for en in entries):
            blocking.append(f"[⑥] 实体 {p} 已退役但 waste.log 无匹配条目(锚 = 旧路径 path / 落位 dest)"
                            "——台账补录或恢复 lifecycle(条文 = destructive-update L1 契约二)")
    # (⇐) tier∈{hard,purge} 条目 ⇒ 双锚 + purge 哨值(无 tier 存量条目历史豁免,不校验)
    for en in entries:
        if en.get("tier") not in ("hard", "purge"):
            continue
        path, dest = str(en.get("path", "")), str(en.get("dest", ""))
        if en.get("tier") == "purge" and en.get("rollback") != PURGE_ROLLBACK_SENTINEL:
            blocking.append(f"[⑥] purge 条目 {path} rollback 必为哨值 {PURGE_ROLLBACK_SENTINEL!r}"
                            f"(实际 {en.get('rollback')!r})——purge 无回退,字段语义 = 显式声明")
        if path:
            for pp in sorted(ents):
                if pp.startswith(path) and ents[pp].get("lifecycle") != "已退役":
                    blocking.append(f"[⑥] 台账 {path}(tier={en.get('tier')})下实体 {pp} lifecycle="
                                    f"{ents[pp].get('lifecycle')}(应已退役)")
        if dest:
            for dp in sorted(ents):
                if dp == "waste/waste.log" or not dp.startswith(dest):
                    continue  # 台账自身非退役对象(F070 裁定)
                if ents[dp].get("lifecycle") != "已退役":
                    blocking.append(f"[⑥] 台账 dest {dest} 下实体 {dp} lifecycle="
                                    f"{ents[dp].get('lifecycle')}(应已退役)")
    return blocking, []


def run_all(repo: Path, changes=None, verbose=False, quiet=False) -> int:
    state = load_state(repo)
    b1, r1 = assert1(repo, state)
    r2 = assert2(repo, state)
    r3, n3 = assert3(repo, state, changes)
    b4, r4 = assert4(repo, state)
    b5, r5 = assert5(repo, state)
    b6, r6 = assert6(repo, state)
    blocking, remind, notes = b1 + b4 + b5 + b6, r1 + r2 + r3 + r4 + r5 + r6, n3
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


# ── 内建自测 T1–T10(每断言 ≥1 正 ≥1 反;fixture 临时目录,零污染) ──
def selftest() -> int:
    results = []

    def mk_fixture(entities_extra=None, tree_node=None, fl_features=None, todo_fence=None, claude_fence=None,
                   count_texts=None, init_db=False, diverge_db=False, gitignore_db=False, waste_log=None):
        root = Path(tempfile.mkdtemp(prefix="psm-selftest-"))
        st = root / "harness" / "state"
        st.mkdir(parents=True)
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
        for rel, text in (count_texts or {"README.md": "本仓有 3 个 skill。"}).items():
            if rel in PROJECTION_CARRIERS:
                continue  # 载体文件由围栏逻辑写,计数表述不覆盖
            f = root / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(text, encoding="utf-8")
        (root / ".claude").mkdir()
        fl = {"features": fl_features if fl_features is not None else [
            {"id": "F001", "created_at": "2026-10-22T00:00:00+08:00", "passes": False},
            {"id": "F002", "created_at": "2026-10-22T00:00:00+08:00", "passes": False}]}
        (root / ".claude" / "feature_list.json").write_text(json.dumps(fl), encoding="utf-8")
        good_fence = (
            f"{FENCE_BEGIN}\n<!-- 自声明:生成于 2026-10-28T19:35:00+08:00 · 以 state.json 为准 · 围栏内禁手改 -->\n"
            + "\n".join(expected_projection(state)) + f"\n{FENCE_END}\n")
        (root / "TODO.md").write_text(todo_fence if todo_fence is not None else good_fence, encoding="utf-8")
        (root / "CLAUDE.md").write_text(claude_fence if claude_fence is not None else good_fence, encoding="utf-8")
        if gitignore_db:
            (root / ".gitignore").write_text("state.db\nstate.db-wal\nstate.db-shm\n", encoding="utf-8")
        if waste_log is not None:
            wdir = root / "waste"
            wdir.mkdir(parents=True, exist_ok=True)
            (wdir / "waste.log").write_text(waste_log, encoding="utf-8")
        if init_db or diverge_db:
            import subprocess
            r = subprocess.run([sys.executable, str(Path(__file__).parent / "state-db.py"),
                                "--repo-root", str(root), "init"], capture_output=True, text=True)
            if r.returncode != 0:
                raise RuntimeError(f"fixture init 失败:{r.stderr}")
            if diverge_db:  # init 后直改 db 造语义分叉(绕过导出器 = 模拟「db 有未投影写」)
                import sqlite3
                c = sqlite3.connect(st / "state.db")
                c.execute("UPDATE entities SET lifecycle='已收口' WHERE rowid=1")
                c.commit()
                c.close()
        return root, state

    def run_case(name, expect_code, **kw):
        changes = kw.pop("changes", [])
        root, _ = mk_fixture(**kw)
        code = run_all(root, changes=changes, quiet=True)
        ok = code == expect_code
        results.append((name, expect_code, code, ok))
        print(f"  T:{name}: 期望 exit {expect_code} / 实际 {code} —— {'✓' if ok else '✗'}")

    ents = {f"skills/s{i}/SKILL.md": {"role": "代码", "lifecycle": "生效"} for i in (1, 2, 3)}
    base = dict(entities_extra=ents)
    # 注:⑤「db 缺失且未采用」恒叠加一条提醒——不含 init_db 的用例期望值已计入(+1 档,契约字面:F062 steps)
    run_case("①正:围栏一致(db 未 init,⑤叠加提醒)", 1, **base)
    run_case("①反:围栏内容漂移 → 阻断", 2, **{**base, "todo_fence": f"{FENCE_BEGIN}\n<!-- 自声明:生成于 2026-10-28 · x -->\n- 主线:被手改了\n{FENCE_END}"})
    run_case("①反:无围栏(过渡态)→ 提醒", 1, **{**base, "todo_fence": "头部无围栏", "claude_fence": "亦无"})
    run_case("②反:登记数 ≠ 表述(未全量)→ 提醒", 1,
             **{**base, "count_texts": {"README.md": "共 9 个 skill"}})
    run_case("②正:登记数 = 表述(⑤叠加提醒)", 1, **{**base, "entities_extra": {f"skills/s{i}/SKILL.md": {"role": "代码", "lifecycle": "生效"} for i in (1, 2, 3)},
             "count_texts": {"README.md": "共 3 个 skill", "CLAUDE.md": "共 3 个 skill"}})
    run_case("③反:改动未登记 → 提醒", 1, changes=["untracked/new.md"], **base)
    run_case("③正:改动全登记(⑤叠加提醒)", 1, changes=["skills/s1/SKILL.md"], **base)
    run_case("④正:节点引用 feature 均存在(⑤叠加提醒)", 1, **base)
    run_case("④反:节点引用不存在 feature → 阻断", 2, **{**base, "fl_features": [{"id": "F001", "created_at": "2026-10-01T00:00:00+08:00", "passes": True}]})
    run_case("④反:新 feature 未被节点覆盖 → 提醒", 1, **{**base, "fl_features": [
        {"id": "F001", "created_at": "2026-10-22T00:00:00+08:00", "passes": False},
        {"id": "F002", "created_at": "2026-10-22T00:00:00+08:00", "passes": False},
        {"id": "F050", "created_at": "2026-10-25T00:00:00+08:00", "passes": False}]})
    run_case("⑤正:db 与 json 语义一致(init 后)——全绿代表", 0, **{**base, "init_db": True})
    run_case("⑤反:db 直改未投影 → 阻断", 2, **{**base, "init_db": True, "diverge_db": True})
    run_case("⑤反:db 缺失但 .gitignore 已声明 → 阻断", 2, **{**base, "gitignore_db": True})
    run_case("⑤基线:db 缺失且未采用 → 提醒", 1, **base)
    # ⑥(F070):retired_ents = waste/ 新路径键实体(grill 存量形态);wl_hard = 六字段 hard 条目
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

    ok = all(r[3] for r in results)
    print(f"\n自测 {len(results)} 用例: {'全绿 ✓' if ok else '存在失败 ✗'}")
    return 0 if ok else 1


def main() -> int:
    args = sys.argv[1:]
    if "--help" in args or "-h" in args:
        print(__doc__)
        return 0
    if "--selftest" in args:
        return selftest()
    changes = None
    if "--changes" in args:
        i = args.index("--changes")
        changes = [p for p in args[i + 1].split(",") if p]
        args = args[:i] + args[i + 2:]
    verbose = "--verbose" in args
    args = [a for a in args if a != "--verbose"]
    repo = Path(args[0]).resolve() if args else Path(__file__).resolve().parent.parent
    return run_all(repo, changes=changes, verbose=verbose)


if __name__ == "__main__":
    sys.exit(main())
