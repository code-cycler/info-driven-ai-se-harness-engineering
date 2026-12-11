#!/usr/bin/env python3
"""harness 布局合规校验脚本(doctor-harness 场景 C)。

检查 harness/ 区三件(design/ + questionnaires/ + adr/)的布局合规,四检查:
  ① 问卷命名正则(init/feature/grill/retro/confirm,放行可选 -shadow 后缀)
  ② ADR 编号连续(0001 起,无跳号)
  ③ 归档位置(processed/archived 状态的问卷在 archive/)
  ④ LN 分层(check_ln_design:LN 层文件不裸放 design/ 根、L0 须 vision 起头、含 L1+ 必有 L0)

用法:
  python3 harness-check.py [--repo-root PATH | HARNESS_DIR] [--json] [--strict] [--selftest]

退出码:
  无 --strict: 目录存在且合法 0(含报告);目录不存在 1;参数错 2
  有 --strict: 无违规 0;有违规或目录不存在 1;参数错 2
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

# 问卷命名模式(HARNESS-RULES.md 三节;archive/ 内文件同为命名检查对象;放行可选 -shadow 后缀)
NAME_PATTERNS = {
    "init": re.compile(
        r"^(vision|hld|lld|L\d+-[a-z0-9-]+)-w\d{2}(?:a|b)?(?:-shadow)?\.md$"
    ),
    "feature": re.compile(
        r"^feature-[a-z0-9-]+-(vision|hld|lld|L\d+-[a-z0-9-]+)-w\d{2}(?:a|b)?(?:-shadow)?\.md$"
    ),
    "grill": re.compile(
        r"^grill-[a-z0-9-]+-w\d{2}(?:a|b)?(?:-shadow)?\.md$"
    ),
    "retro": re.compile(
        r"^retro-[^/]+-w\d{2}(?:a|b)?(?:-shadow)?\.md$"
    ),
    "confirm": re.compile(
        r"^confirm-[a-z0-9-]+-w\d{2}(?:a|b)?(?:-shadow)?\.md$"
    ),
}

# 已知豁免(存量已偏离,不清扫;HARNESS-RULES.md 三节豁免清单;含脱敏替换后的 confirm-项目A-reference-w00.md)
EXEMPT_PREFIXES = ("feature-skill-", "feature-skills-", "confirm-项目A-reference-")

ADR_RE = re.compile(r"^(\d{4})-[a-z0-9-]+\.md$")

# LN 层级设计文档(HARNESS-RULES.md 第七节)
LN_FILE_RE = re.compile(r"^L(\d+)-[a-z0-9-]+\.md$")
LN_ANY_RE = re.compile(r"^L\d+-", re.IGNORECASE)
L0_VISION_RE = re.compile(r"^L0-vision-[a-z0-9-]+\.md$")
LEGACY_DESIGN_RE = re.compile(r"^(VISION|HLD|LLD)(_|-)?[a-z0-9_-]*\.md$", re.IGNORECASE)


def resolve_repo_root(explicit_flag: str | None = None) -> Path:
    """公共根探测序:显式 --repo-root > git rev-parse --show-toplevel > 从 cwd 向上找 harness/ > cwd。"""
    if explicit_flag:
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


def check_ln_design(ddir: Path, violations: list) -> None:
    """④ LN 层级设计文档校验(HARNESS-RULES.md 第七节)。"""
    if not ddir.is_dir():
        return
    for p in sorted(ddir.glob("*.md")):
        if LN_ANY_RE.match(p.name):
            violations.append(f"design/{p.name}: LN 层文件应归 design/<feature>/ 子目录,不应裸放")
    for sub in sorted(ddir.iterdir()):
        if not sub.is_dir() or sub.name.startswith("."):
            continue
        files = [f.name for f in sub.iterdir() if f.is_file() and f.suffix == ".md"]
        ln_files = [f for f in files if LN_ANY_RE.match(f)]
        legacy = [f for f in files if LEGACY_DESIGN_RE.match(f)]
        has_ln = bool(ln_files)
        for f in ln_files:
            m = LN_FILE_RE.match(f)
            if not m:
                violations.append(f"design/{sub.name}/{f}: LN 文件名不符合 L<N>-<功能kebab>.md")
            elif f.startswith("L0-") and not L0_VISION_RE.match(f):
                violations.append(f"design/{sub.name}/{f}: L0 文件须以 vision 起头(L0-vision-…)")
        if has_ln:
            nums = [int(LN_FILE_RE.match(f).group(1)) for f in ln_files if LN_FILE_RE.match(f)]
            if nums and 0 not in nums:
                violations.append(f"design/{sub.name}/: 含 L1+ 层文件而无 L0(L0 恒在)")
        _ = legacy


def check_naming(qdir: Path, violations: list) -> None:
    """① 问卷命名正则:questionnaires/(含 archive/)下 .md 须匹配任一模式或豁免。"""
    if not qdir.is_dir():
        return
    for p in sorted(qdir.rglob("*.md")):
        name = p.name
        if name.startswith(EXEMPT_PREFIXES) or "README" in name:
            continue
        if not any(pat.match(name) for pat in NAME_PATTERNS.values()):
            violations.append(f"{p.relative_to(qdir.parent)}: 命名不符合问卷模式(init/feature/grill/retro/confirm)")


def check_adr_sequence(adr_dir: Path, violations: list) -> None:
    """② ADR 编号连续:adr/ 下 NNNN-slug.md 编号从 0001 起,无跳号。"""
    if not adr_dir.is_dir():
        return
    nums = []
    for p in sorted(adr_dir.glob("*.md")):
        m = ADR_RE.match(p.name)
        if m:
            nums.append(int(m.group(1)))
        else:
            violations.append(f"adr/{p.name}: ADR 文件名不符合 NNNN-slug.md")
    nums.sort()
    if not nums:
        return
    if nums[0] != 1:
        violations.append(f"adr/: ADR 编号应从 0001 起,实际首个 = {nums[0]:04d}")
    for i in range(1, len(nums)):
        if nums[i] != nums[i - 1] + 1:
            violations.append(f"adr/: ADR 编号跳号 {nums[i-1]:04d} → {nums[i]:04d}(缺 {nums[i-1]+1:04d})")


def check_archive_location(qroot: Path, violations: list) -> None:
    """③ 归档位置:问卷状态 processed/archived 应已移入 archive/;archive/ 外不应有 archived 状态问卷。"""
    archive_dir = qroot / "archive"
    for p in sorted(qroot.glob("*.md")):
        if p == archive_dir:
            continue
        if p.is_file():
            text = p.read_text(encoding="utf-8")
            if re.search(r"^status:\s*(processed|archived)\s*$", text, re.MULTILINE):
                violations.append(f"{p.relative_to(qroot.parent)}: status 为 processed/archived 但未在 archive/")


def report_design_layout(ddir: Path) -> None:
    """④ design/ 分层报告模式:列出 design/ 下裸放文件与子目录现状。"""
    if not ddir.is_dir():
        return
    layout = {"裸放": [], "子目录": []}
    for p in sorted(ddir.iterdir()):
        if p.name.startswith("."):
            continue
        if p.is_dir():
            files = [f.name for f in p.iterdir() if f.is_file() and f.suffix == ".md"]
            layout["子目录"].append(f"  {p.name}/ ({len(files)} md: {', '.join(files[:5])}{'…' if len(files) > 5 else ''})")
        elif p.suffix == ".md":
            layout["裸放"].append(f"  {p.name}")
    print("[design/ 分层报告 — 人工核对判定句]")
    print(f"  裸放({len(layout['裸放'])}):")
    for f in layout["裸放"]:
        print(f)
    print(f"  子目录({len(layout['子目录'])}):")
    for d in layout["子目录"]:
        print(d)


def collect(harness_root: Path) -> list:
    violations = []
    check_naming(harness_root / "questionnaires", violations)
    check_adr_sequence(harness_root / "adr", violations)
    check_archive_location(harness_root / "questionnaires", violations)
    check_ln_design(harness_root / "design", violations)
    return violations


def run_selftest() -> int:
    """隔离在 /tmp 验证:-shadow.md 放行、非法命名与 --strict、--repo-root 与位置参数互斥及向上探测。"""
    results: list[tuple[str, bool]] = []
    script = Path(__file__).resolve()
    tmp = Path(tempfile.mkdtemp(prefix="harness-check-selftest-"))
    try:
        # 1. 无 git 仓库:从深层 subdir cwd 向上发现 harness/
        r1 = tmp / "nogit"
        (r1 / "harness" / "questionnaires" / "archive" / "demo").mkdir(parents=True)
        (r1 / "harness" / "design" / "demo").mkdir(parents=True)
        (r1 / "harness" / "adr").mkdir(parents=True)
        (r1 / "harness" / "design" / "demo" / "L0-vision-demo.md").write_text("# L0\n", encoding="utf-8")
        (r1 / "harness" / "adr" / "0001-demo.md").write_text("# ADR\n", encoding="utf-8")
        (r1 / "harness" / "questionnaires" / "archive" / "demo" / "feature-demo-L0-vision-w00.md").write_text("x", encoding="utf-8")
        (r1 / "harness" / "questionnaires" / "archive" / "demo" / "feature-demo-L0-vision-w00-shadow.md").write_text("x", encoding="utf-8")
        (r1 / "harness" / "questionnaires" / "archive" / "demo" / "retro-demo-w01-shadow.md").write_text("x", encoding="utf-8")
        nested = r1 / "src" / "pkg"
        nested.mkdir(parents=True)

        p = subprocess.run([sys.executable, str(script), "--strict", "--json"], cwd=nested, capture_output=True, text=True)
        data = json.loads(p.stdout)
        results.append(("无 git 向上探测 + -shadow 放行 + --strict exit 0", p.returncode == 0 and data["count"] == 0))

        # 2. 有 git 仓库 + 显式 --repo-root 与位置参数互斥 exit 2
        r2 = tmp / "withgit"
        (r2 / "harness" / "questionnaires").mkdir(parents=True)
        subprocess.run(["git", "init", "-q"], cwd=r2, check=True)
        p_mut = subprocess.run(
            [sys.executable, str(script), "--repo-root", str(r2), str(r2 / "harness")],
            cwd=r2, capture_output=True, text=True,
        )
        results.append(("--repo-root 与位置参数互斥 exit 2", p_mut.returncode == 2))

        # 3. 非法命名:无 --strict exit 0;有 --strict exit 1
        (r2 / "harness" / "questionnaires" / "bad-name.md").write_text("x", encoding="utf-8")
        p_nonstrict = subprocess.run(
            [sys.executable, str(script), "--repo-root", str(r2), "--json"],
            cwd=tmp, capture_output=True, text=True,
        )
        p_strict = subprocess.run(
            [sys.executable, str(script), "--repo-root", str(r2), "--strict", "--json"],
            cwd=tmp, capture_output=True, text=True,
        )
        results.append(("非法命名无 --strict exit 0", p_nonstrict.returncode == 0 and json.loads(p_nonstrict.stdout)["count"] == 1))
        results.append(("非法命名有 --strict exit 1", p_strict.returncode == 1 and json.loads(p_strict.stdout)["count"] == 1))

        # 4. 旧位置参数 ./harness 兼容
        p_pos = subprocess.run(
            [sys.executable, str(script), str(r1 / "harness"), "--strict"],
            cwd=tmp, capture_output=True, text=True,
        )
        results.append(("旧位置参数直接指 harness/ 兼容", p_pos.returncode == 0))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    for label, ok in results:
        print(f"  {'✓' if ok else '✗'} {label}")
    all_ok = all(ok for _, ok in results)
    print(f"harness-check selftest: {len(results)}/{len(results) if all_ok else '?'} {'全绿 ✓' if all_ok else '失败 ✗'}")
    return 0 if all_ok else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="harness 布局合规校验脚本")
    ap.add_argument("harness_root", nargs="?", default=None, help="harness 目录(与 --repo-root 互斥)")
    ap.add_argument("--repo-root", default=None, help="项目根路径(自动拼接 <repo>/harness,与位置参数互斥)")
    ap.add_argument("--json", action="store_true", help="输出结构化 JSON")
    ap.add_argument("--strict", action="store_true", help="严格门禁模式:存在任何违规返回 exit 1")
    ap.add_argument("--selftest", action="store_true", help="在 /tmp 运行内建正反自测")
    args = ap.parse_args(argv)

    if args.selftest:
        return run_selftest()

    if args.repo_root and args.harness_root:
        print("错误: --repo-root 与位置参数 harness_root 互斥,请仅传其一", file=sys.stderr)
        return 2

    if args.harness_root:
        root = Path(args.harness_root)
    else:
        root = resolve_repo_root(args.repo_root) / "harness"

    if not root.is_dir():
        print(f"harness 目录不存在: {root}", file=sys.stderr)
        return 1

    violations = collect(root)

    if args.json:
        print(json.dumps({"harness_root": str(root), "violations": violations,
                          "count": len(violations)}, ensure_ascii=False, indent=2))
    else:
        for v in violations:
            print(v)
        report_design_layout(root / "design")

    if args.strict and violations:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
