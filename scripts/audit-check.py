#!/usr/bin/env python3
"""skill 体系内容真实性断言脚本(audit-check.py · OD-30 单源防线)。

检查三类内容真实性/可读性信号:
  A. skill 计数一致性:全仓计数表述(COUNT_FILES)vs 状态机 state.json 实体统计(缺省回退 skills/ 实数)
     ——由 state-check.py 断言②回迁本脚本统一承担(保留 TODO 头部与各文档计数同步防线)
  B. TODO 主线 vs feature_list:双路径探测(harness/ > .claude/,共存直接 exit 2);
     passes=true 的 feature 仍列于 TODO 未勾 `- [ ]` → 违规;TODO 已勾 `- [x]` 而 passes 未 true → 提示
  C. 可读性超长句提示(非门禁 · 永不阻断):
     - 活跃问卷(harness/questionnaires/*.md,不含 -shadow.md):中文正文段落按 `。；;` 切分后 >60 字
       (表格单元格/列表项/代码块/en 镜像豁免,global Q4-D / engine Q2-A / engine Q9-A)
     - 对外件集(README / CHANGELOG / docs/methodology/*.md / skills/*/SKILL.md):>120 字连续句
       (排除含分号与括注的结构句,CONTEXT Q4-D)

用法:
  python3 scripts/audit-check.py [--repo-root PATH | REPO_POS] [--verbose]

EXIT 码:0 = 无违规(含可读性提示);1 = 有违规;2 = 参数错或双路径 feature_list.json 冲突。
"""
import argparse
import json
import re
import sys
from pathlib import Path

# 计数表述扫描面(2026-12-08 P2 原子切换至唯一治理主锚 AGENTS.md 与 harness/CONTEXT.md)
COUNT_FILES = [
    "AGENTS.md",
    "README.md",
    "TODO.md",  # 只扫头部状态区(前 12 行)
    "docs/methodology/practical_v1.md",
    "docs/methodology/philosophy_v7.md",
    "harness/CONTEXT.md",
    "en/README.md",
]
CN_NUM = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "十": 10}
HIST_WORDS = ("收为", "增为", "曾经", "历史", "v4 时期", "旧编号", "✅")
RE_ZH = re.compile(r"([0-9]{1,2}|[一二三四五六七八九十]{1,3})\s*个\s*(?:核心\s*)?(?:方法论\s*)?skill")
RE_EN = re.compile(r"the\s+([0-9]{1,2})\s+core", re.IGNORECASE)
RE_FRANGE = re.compile(r"F(\d+)\s*[-–]\s*F(\d+)")
RE_FONE = re.compile(r"F(\d{3,4})")
RE_TODO_OPEN = re.compile(r"^\s*-\s*\[\s\]\s")
RE_TODO_DONE = re.compile(r"^\s*-\s*\[x\]\s", re.IGNORECASE)
RE_CJK = re.compile(r"[\u4e00-\u9fff]")
RE_MD_LINK = re.compile(r"\[([^\]]+)\]\([^)]+\)")
RE_LIST_ITEM = re.compile(r"^(?:[-*+]|\d+\.)\s")


def iter_prose_lines(text: str):
    """产出正文段落行 (lineno, stripped_line),跳过 frontmatter/代码块/标题/引用/表格/列表/注释。"""
    in_fm = False
    in_code = False
    for idx, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if idx == 1 and s == "---":
            in_fm = True
            continue
        if in_fm:
            if s == "---":
                in_fm = False
            continue
        if s.startswith("```") or s.startswith("~~~"):
            in_code = not in_code
            continue
        if in_code or not s:
            continue
        if s.startswith(("#", ">", "|", "---", "***", "<!--")) or RE_LIST_ITEM.match(s):
            continue
        yield idx, s


def check_readability(repo: Path) -> tuple[list[str], list[str], int, int]:
    """扫描活跃问卷 >60 字中文段落句与对外件 >120 字连续句;仅提示,永不计入违规。"""
    q_advisories: list[str] = []
    ext_notes: list[str] = []

    q_dir = repo / "harness" / "questionnaires"
    if q_dir.is_dir():
        for p in sorted(q_dir.glob("*.md")):
            if not p.is_file() or p.name.endswith("-shadow.md"):
                continue
            rel = p.relative_to(repo)
            text = p.read_text(encoding="utf-8", errors="replace")
            for idx, s in iter_prose_lines(text):
                clean = RE_MD_LINK.sub(r"\1", s)
                for seg in re.split(r"[。；;]", clean):
                    seg = seg.strip()
                    if len(seg) > 60 and RE_CJK.search(seg):
                        q_advisories.append(
                            f"[readability-60] {rel}:{idx}: {len(seg)}字 —— {seg[:50]}..."
                        )

    ext_files = [
        p
        for p in (
            [repo / "README.md", repo / "CHANGELOG.md"]
            + sorted((repo / "docs" / "methodology").glob("*.md"))
            + sorted((repo / "skills").glob("*/SKILL.md"))
        )
        if p.is_file()
    ]
    for p in ext_files:
        rel = p.relative_to(repo)
        text = p.read_text(encoding="utf-8", errors="replace")
        for idx, s in iter_prose_lines(text):
            clean = RE_MD_LINK.sub(r"\1", s)
            for seg in clean.split("。"):
                seg = seg.strip()
                if "；" in seg or ";" in seg or "（" in seg or "(" in seg:
                    continue
                if len(seg) > 120 and RE_CJK.search(seg):
                    ext_notes.append(
                        f"[readability-120] {rel}:{idx}: {len(seg)}字 —— {seg[:50]}..."
                    )

    return q_advisories, ext_notes, len(q_advisories), len(ext_notes)


def to_int(tok: str) -> int | None:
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


def feature_ids_in(line: str) -> set[str]:
    """仅提取显式未完待办行中的追踪 F 编号(跳过括号补充注记与冷回溯文本,避免正文写编号触发误判)。"""
    # 剥离括号/括注中的补充引用(如 `（含 F075–F080）` / `(F081)`)与行尾「核验:」后文字
    core = line.split("→ 核验:", 1)[0]
    core = re.sub(r"[（(][^（）()]*[）)]", "", core)
    ids: set[str] = set()
    consumed: list[tuple[int, int]] = []
    for m in RE_FRANGE.finditer(core):
        a, b = int(m.group(1)), int(m.group(2))
        if a < b and b - a < 60:
            ids.update(f"F{n:03d}" for n in range(a, b + 1))
            consumed.append(m.span())
    for m in RE_FONE.finditer(core):
        if any(s <= m.start() < e for s, e in consumed):
            continue
        ids.add(f"F{int(m.group(1)):03d}")
    return ids


def actual_skill_count(repo: Path) -> tuple[int, str]:
    """优先从 state.json 统计已登记 skill 目录数,缺省回退 skills/ 实际子目录数。"""
    sp = repo / "harness" / "state" / "state.json"
    if sp.is_file():
        try:
            state = json.loads(sp.read_text(encoding="utf-8"))
            dirs = {
                p.split("/")[1]
                for p in state.get("entities", {})
                if p.startswith("skills/") and p.count("/") >= 2
            }
            if dirs:
                return len(dirs), "state.json"
        except (OSError, json.JSONDecodeError, TypeError):
            pass
    skills_dir = repo / "skills"
    return len([d for d in skills_dir.iterdir() if d.is_dir() and not d.name.startswith(".")]), "skills/"


def check_counts(repo: Path, actual: int) -> tuple[list[str], list[str]]:
    violations: list[str] = []
    notes: list[str] = []
    for rel in COUNT_FILES:
        f = repo / rel
        if not f.is_file():
            notes.append(f"[count] {rel}: 文件不存在(跳过)")
            continue
        lines = f.read_text(encoding="utf-8").splitlines()
        head_only = rel == "TODO.md"
        for i, line in enumerate(lines, 1):
            if head_only and i > 12:  # 只扫头部状态区(前 12 行)
                break
            if any(w in line for w in HIST_WORDS):
                continue
            for m in list(RE_ZH.finditer(line)) + list(RE_EN.finditer(line)):
                n = to_int(m.group(1))
                if n is None:
                    continue
                if n != actual:
                    violations.append(
                        f"[count] {rel}:{i}: 计数 {n} != 实际 {actual} —— {line.strip()[:80]}"
                    )
                else:
                    notes.append(f"[count] {rel}:{i}: 计数 {n} = 实际(OK)")
    return violations, notes


def resolve_feature_list(repo: Path) -> tuple[Path | None, str | None]:
    """双路径 feature_list.json 探测:优先 harness/,回退 .claude/;共存返回阻断冲突消息。"""
    new_p = repo / "harness" / "feature_list.json"
    old_p = repo / ".claude" / "feature_list.json"
    if new_p.is_file() and old_p.is_file():
        return None, "[todo] 双路径冲突:harness/feature_list.json 与 .claude/feature_list.json 同时存在,拒绝静默选边——请合并后删除旧路径"
    if new_p.is_file():
        return new_p, None
    if old_p.is_file():
        return old_p, None
    return None, None


def check_todo_vs_features(repo: Path) -> tuple[list[str], list[str], bool]:
    violations: list[str] = []
    notes: list[str] = []
    fl_path, conflict = resolve_feature_list(repo)
    if conflict:
        violations.append(conflict)
        return violations, notes, True
    todo_path = repo / "TODO.md"
    if fl_path is None or not todo_path.is_file():
        notes.append("[todo] feature_list.json 或 TODO.md 缺失(跳过)")
        return violations, notes, False
    data = json.loads(fl_path.read_text(encoding="utf-8"))
    features = data.get("features", []) if isinstance(data, dict) else data
    passes = {}
    for f in features:
        fid, ok = f.get("id"), f.get("passes")
        if isinstance(fid, str) and isinstance(ok, bool):
            passes[fid] = ok
    open_lines: list[tuple[int, set[str]]] = []
    for i, line in enumerate(todo_path.read_text(encoding="utf-8").splitlines(), 1):
        if not RE_TODO_OPEN.match(line):
            continue
        ids = feature_ids_in(line)
        if ids:
            open_lines.append((i, ids))
    for i, ids in open_lines:
        passed = {fid for fid in ids if passes.get(fid) is True}
        if passed and passed == ids:
            violations.append(
                f"[todo] TODO.md:{i}: 未完待办中 {len(passed)}/{len(ids)} feature 全部 passes=true 但仍为 `- [ ]` —— 主线状态滞后"
            )
        elif passed:
            notes.append(f"[todo] TODO.md:{i}: 行内 {len(passed)}/{len(ids)} 已 passes(部分完成,父条目未勾合法,提示)")
    return violations, notes, False


def check_overview_freshness(repo: Path) -> list[str]:
    """里程碑保鲜非阻断提醒:对比 PROJECT-OVERVIEW.{md,html} 与 ADR/状态机时间点(ADR-0034)。"""
    advisories: list[str] = []
    po_md = repo / "PROJECT-OVERVIEW.md"
    po_html = repo / "PROJECT-OVERVIEW.html"
    if not po_md.is_file() or not po_html.is_file():
        missing = [n for n, p in (("PROJECT-OVERVIEW.md", po_md), ("PROJECT-OVERVIEW.html", po_html)) if not p.is_file()]
        advisories.append(f"[overview] 缺少掌控视图双件({', '.join(missing)}),里程碑收口时请运行 proj-overview 刷新")
        return advisories
    po_mtime = min(po_md.stat().st_mtime, po_html.stat().st_mtime)
    adr_dir = repo / "harness" / "adr"
    newer_adrs = sorted(p.name for p in adr_dir.glob("*.md") if p.stat().st_mtime > po_mtime + 60) if adr_dir.is_dir() else []
    if newer_adrs:
        advisories.append(f"[overview] 检测到 {len(newer_adrs)} 份新 ADR 晚于双视图刷新({newer_adrs[0]} 等),建议里程碑收口时重刷双视图(非阻断)")
    return advisories


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="skill 体系内容真实性断言(计数一致 + TODO vs feature_list)")
    ap.add_argument("pos_repo", nargs="?", default=None, help="repo 根(与 --repo-root 互斥)")
    ap.add_argument("--repo-root", default=None, help="repo 根(与位置参数互斥)")
    ap.add_argument("--verbose", action="store_true", help="打印非违规明细")
    args = ap.parse_args(argv)

    if args.pos_repo is not None and args.repo_root is not None:
        print("错误: --repo-root 与位置参数 repo 互斥,请仅传其一", file=sys.stderr)
        return 2
    raw_repo = args.repo_root if args.repo_root is not None else args.pos_repo
    repo = Path(raw_repo).resolve() if raw_repo else Path(__file__).resolve().parent.parent

    skills_dir = repo / "skills"
    if not skills_dir.is_dir():
        print(f"错误: 未找到 skills/ 目录({skills_dir})", file=sys.stderr)
        return 1

    actual, src = actual_skill_count(repo)
    v1, n1 = check_counts(repo, actual)
    v2, n2, conflict = check_todo_vs_features(repo)
    q_adv, ext_notes, q_hits, ext_hits = check_readability(repo)
    ov_adv = check_overview_freshness(repo)
    violations = v1 + v2
    notes = n1 + n2 + q_adv + ext_notes + ov_adv

    print(f"内容真实性检查(计数源={src}:{actual} / 双路径 feature_list + TODO):")
    for line in violations:
        print(line)
    print(f"可读性提示(非门禁): 活跃问卷 >60 字中文段落句 {q_hits} 条 / 对外件 >120 字连续句 {ext_hits} 条")
    for line in q_adv:
        print(line)
    for line in ov_adv:
        print(line)
    print(f"-- 提示 {len(notes)} 条(OK 行/跳过/非违规与可读性明细;--verbose 可看)--")
    if args.verbose:
        for line in notes:
            print(line)

    if conflict:
        return 2
    if violations:
        print(f"\n共 {len(violations)} 处内容真实性违规。修复后复跑本脚本。")
        return 1
    print("内容真实性断言通过:家族计数与 TODO 主线均无冲突。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
