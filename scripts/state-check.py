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

EXIT 码:0 = 全过;1 = 仅提醒级发现;2 = 有阻断级发现。
check-only:只报告,绝不修改文件。

用法:
  python3 scripts/state-check.py [--verbose] [--changes f1,f2] [repo根]
  python3 scripts/state-check.py --help        # 断言清单自述
  python3 scripts/state-check.py --selftest    # 内建正反用例(T1–T10)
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


def run_all(repo: Path, changes=None, verbose=False, quiet=False) -> int:
    state = load_state(repo)
    b1, r1 = assert1(repo, state)
    r2 = assert2(repo, state)
    r3, n3 = assert3(repo, state, changes)
    b4, r4 = assert4(repo, state)
    blocking, remind, notes = b1 + b4, r1 + r2 + r3 + r4, n3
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
                   count_texts=None):
        root = Path(tempfile.mkdtemp(prefix="psm-selftest-"))
        st = root / "harness" / "state"
        st.mkdir(parents=True)
        node = tree_node or {"id": "t-feature", "type": "feature", "title": "T", "status": "活跃",
                             "started": "2026-10-22", "ended": None,
                             "links": {"feature_list": "F001–F002"}, "note": ""}
        state = {
            "meta": {"schema_version": 1, "generated_at": "2026-10-28T19:35:00+08:00", "status_line": "T 当前状态", "next": "T 下一步"},
            "entities": dict(entities_extra or {}),
            "tree": {"mainline": node["id"], "nodes": [node]},
            "host": {"current": "zcode", "profiles": {}},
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

    run_case("①正:围栏内容与主档一致", 0, **base)
    run_case("①反:围栏内容漂移 → 阻断", 2, **{**base, "todo_fence": f"{FENCE_BEGIN}\n<!-- 自声明:生成于 2026-10-28 · x -->\n- 主线:被手改了\n{FENCE_END}"})
    run_case("①反:无围栏(过渡态)→ 提醒", 1, **{**base, "todo_fence": "头部无围栏", "claude_fence": "亦无"})
    run_case("②反:登记数 ≠ 表述(未全量)→ 提醒", 1,
             **{**base, "count_texts": {"README.md": "共 9 个 skill"}})
    run_case("②正:登记数 = 表述", 0, **{**base, "entities_extra": {f"skills/s{i}/SKILL.md": {"role": "代码", "lifecycle": "生效"} for i in (1, 2, 3)},
             "count_texts": {"README.md": "共 3 个 skill", "CLAUDE.md": "共 3 个 skill"}})
    run_case("③反:改动未登记 → 提醒", 1, changes=["untracked/new.md"], **base)
    run_case("③正:改动全登记", 0, changes=["skills/s1/SKILL.md"], **base)
    run_case("④正:节点引用 feature 均存在", 0, **base)
    run_case("④反:节点引用不存在 feature → 阻断", 2, **{**base, "fl_features": [{"id": "F001", "created_at": "2026-10-01T00:00:00+08:00", "passes": True}]})
    run_case("④反:新 feature 未被节点覆盖 → 提醒", 1, **{**base, "fl_features": [
        {"id": "F001", "created_at": "2026-10-22T00:00:00+08:00", "passes": False},
        {"id": "F002", "created_at": "2026-10-22T00:00:00+08:00", "passes": False},
        {"id": "F050", "created_at": "2026-10-25T00:00:00+08:00", "passes": False}]})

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
