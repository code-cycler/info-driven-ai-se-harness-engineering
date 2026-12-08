#!/usr/bin/env python3
"""skill-budget-check.py · 11 个方法论 Skill 静态预算与纯度门禁脚本(cross-host P4a)。

纯标准库静态校验(无本机全局目录依赖,可在纯仓与 git hooks 内独立运行)。
仅扫描中文源 `skills/<name>/**/*.md` 分发文件(排除 CHANGELOG.md / DESIGN.md / scripts/ /
非 .md 文件;免卡 en/ 译文字符上限)。

四项规则(L1 §2.7 / L2 P4a):
  ① description 预算(仅 SKILL.md):中文源 len() 单条 <=250 字(阻断)、合计 <=2,500 字(阻断),
     禁含 ADR-\\d+ 与相对 markdown 链接;
  ② 正文字节(仅 SKILL.md 去 frontmatter 后 UTF-8 字节):>10 KiB(10240 B) 警戒、>15 KiB(15360 B) 阻断;
  ③ 正文纯度(全部分发 .md):扫描前**仅剥离围栏代码块(```/~~~),严禁剥离行内反引号**,
     拦截历史日期(202\\d-\\d{2}-\\d{2})、feature 编号(\\bF\\d{3,4}\\b)、仓外父路径(\\.\\./\\.\\./)与
     单宿主硬编码(AskUserQuestion / SendMessage / /compact / CLAUDE.md / claude-progress);
  ④ 显式白名单(顶部集中声明):`<!-- compat: ... -->` 兼容注记片段免于纯度误报。

退出码:
  0 = 无阻断且无警戒(全过)
  1 = 仅警戒(无阻断;--strict 模式下同样视为不通过返回 1)
  2 = 有阻断(或参数/目录错误)
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

# ---------------------------------------------------------------------------
# 顶部集中声明的白名单与排除规则(L1 §2.7 规则 ④)
# ---------------------------------------------------------------------------

# 历史层/仅项目侧文件(ADR-0024):不进入全球分发包
EXCLUDED_FILENAMES = {"CHANGELOG.md", "DESIGN.md"}
# 排除目录:内置脚本目录(含 scripts/*.py 及可能附带说明)与缓存目录
EXCLUDED_DIRS = {"scripts", "__pycache__", ".pytest_cache"}
# Markdown 安全兼容注记豁免(cross-host L1 §2.7 / HARNESS-RULES §6):仅剥离注释标签自身,不豁免同行注释外文本
COMPAT_COMMENT_RE = re.compile(r"<!--\s*compat:.*?-->")

# ---------------------------------------------------------------------------
# 阈值与纯度正则常量
# ---------------------------------------------------------------------------

DESC_MAX_CHARS = 250
DESC_TOTAL_MAX_CHARS = 2500
BODY_WARN_BYTES = 10 * 1024   # 10 KiB = 10240 B
BODY_BLOCK_BYTES = 15 * 1024  # 15 KiB = 15360 B

DESC_ADR_RE = re.compile(r"ADR-\d+")
DESC_REL_LINK_RE = re.compile(r"\[[^\]]*\]\((?!https?://|mailto:|#)[^)]+\)")

PURITY_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("purity-date", re.compile(r"202\d-\d{2}-\d{2}")),
    ("purity-feature-id", re.compile(r"\bF\d{3,4}\b")),
    ("purity-parent-link", re.compile(r"\.\./\.\./")),
    ("purity-tool-ask", re.compile(r"\bAskUserQuestion\b")),
    ("purity-tool-msg", re.compile(r"\bSendMessage\b")),
    ("purity-cmd-compact", re.compile(r"(?<![A-Za-z0-9_.-])/compact(?![A-Za-z0-9_/-])")),
    ("purity-host-claude-md", re.compile(r"\bCLAUDE\.md\b")),
    ("purity-host-claude-progress", re.compile(r"claude-progress")),
]


def resolve_repo_root(explicit_flag: str | None = None) -> Path:
    """公共根探测序:显式 --repo-root > git rev-parse --show-toplevel > 向上找 harness/ 或 skills/ > cwd。"""
    if explicit_flag:
        return Path(explicit_flag).resolve()
    cwd = Path.cwd().resolve()
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            cwd=cwd,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        if out:
            return Path(out).resolve()
    except (subprocess.SubprocessError, FileNotFoundError):
        pass
    for candidate in (cwd, *cwd.parents):
        if (candidate / "harness").is_dir() or (candidate / "skills").is_dir():
            return candidate
    return cwd


def split_frontmatter(text: str) -> tuple[str | None, str]:
    """拆分 YAML frontmatter 与正文。返回 (frontmatter_text_or_None, body_text)。"""
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].rstrip("\r\n") != "---":
        return None, text
    for idx in range(1, len(lines)):
        if lines[idx].rstrip("\r\n") == "---":
            fm = "".join(lines[1:idx])
            body = "".join(lines[idx + 1 :])
            return fm, body
    return None, text


def extract_description(fm: str) -> str | None:
    """解析 YAML frontmatter 中的 description(支持单行/引号及 |/>/缩进多行)。"""
    lines = fm.splitlines()
    for i, line in enumerate(lines):
        m = re.match(r"^description\s*:\s*(.*)$", line)
        if not m:
            continue
        raw = m.group(1).strip()
        if raw in ("|", "|-", ">", ">-", "|+", ">+"):
            block_lines: list[str] = []
            for j in range(i + 1, len(lines)):
                nxt = lines[j]
                if not nxt.strip():
                    block_lines.append("")
                    continue
                if re.match(r"^[ \t]+", nxt):
                    block_lines.append(nxt.strip())
                else:
                    break
            sep = " " if raw.startswith(">") else "\n"
            return sep.join(part for part in block_lines if part != "").strip()
        # 单行或多行续写
        parts = [raw] if raw else []
        for j in range(i + 1, len(lines)):
            nxt = lines[j]
            if re.match(r"^[ \t]+", nxt) and nxt.strip():
                parts.append(nxt.strip())
            else:
                break
        joined = " ".join(parts).strip()
        if len(joined) >= 2 and joined[0] == joined[-1] and joined[0] in ('"', "'"):
            joined = joined[1:-1]
        return joined
    return None


def iter_distributable_md(skills_dir: Path) -> list[Path]:
    """枚举 `skills/<name>/**/*.md` 分发文件,排除历史层与内置脚本目录。"""
    files: list[Path] = []
    if not skills_dir.is_dir():
        return files
    for sdir in sorted(p for p in skills_dir.iterdir() if p.is_dir() and p.name not in EXCLUDED_DIRS):
        for p in sorted(sdir.rglob("*.md")):
            if not p.is_file():
                continue
            rel = p.relative_to(sdir)
            if p.name in EXCLUDED_FILENAMES:
                continue
            if any(part in EXCLUDED_DIRS for part in rel.parts):
                continue
            files.append(p)
    return files


def strip_fenced_blocks_preserve_lines(text: str) -> list[tuple[int, str]]:
    """仅剥离围栏代码块(```...``` / ~~~...~~~),保留原始行号映射;严禁剥离行内反引号。"""
    result: list[tuple[int, str]] = []
    fence_char: str | None = None
    fence_len = 0
    for lineno, line in enumerate(text.splitlines(), 1):
        stripped = line.lstrip(" \t")
        if fence_char is None:
            m = re.match(r"^(`{3,}|~{3,})(.*)$", stripped)
            if m:
                marker = m.group(1)
                rest = m.group(2)
                # 若同行的反引号成对闭合(实为行内代码),不当作围栏开启
                if marker[0] == "`" and "`" in rest:
                    result.append((lineno, line))
                else:
                    fence_char = marker[0]
                    fence_len = len(marker)
                continue
            result.append((lineno, line))
        else:
            m = re.match(rf"^({re.escape(fence_char)}{{{fence_len},}})\s*$", stripped)
            if m:
                fence_char = None
                fence_len = 0
            continue
    return result


def scan_repo(repo_root: Path) -> dict:
    """扫描指定仓库的 `skills/` 目录并返回结构化校验结果。"""
    skills_dir = repo_root / "skills"
    if not skills_dir.is_dir():
        return {
            "repo_root": str(repo_root),
            "error": f"skills 目录不存在: {skills_dir}",
            "blocking": [{"file": str(skills_dir), "rule": "missing-skills-dir", "message": "skills 目录不存在"}],
            "warnings": [],
            "skills": [],
            "total_description_chars": 0,
        }

    dist_files = iter_distributable_md(skills_dir)
    blocking: list[dict] = []
    warnings: list[dict] = []
    skill_metrics: list[dict] = []
    total_desc_chars = 0

    for p in dist_files:
        rel = p.relative_to(repo_root).as_posix()
        text = p.read_text(encoding="utf-8")

        if p.name == "SKILL.md" and p.parent.parent == skills_dir:
            fm, body = split_frontmatter(text)
            if fm is None:
                blocking.append({
                    "file": rel,
                    "line": 1,
                    "rule": "missing-frontmatter",
                    "message": "SKILL.md 缺少 YAML frontmatter",
                })
                desc = None
            else:
                desc = extract_description(fm)
                if desc is None or not desc.strip():
                    blocking.append({
                        "file": rel,
                        "line": 1,
                        "rule": "missing-description",
                        "message": "frontmatter 缺少 description 字段",
                    })
                else:
                    dlen = len(desc)
                    total_desc_chars += dlen
                    if dlen > DESC_MAX_CHARS:
                        blocking.append({
                            "file": rel,
                            "line": 1,
                            "rule": "desc-len",
                            "message": f"description 字符数 {dlen} 超过上限 {DESC_MAX_CHARS}",
                        })
                    if DESC_ADR_RE.search(desc):
                        blocking.append({
                            "file": rel,
                            "line": 1,
                            "rule": "desc-adr",
                            "message": "description 禁含 ADR-\\d+ 引用",
                        })
                    if DESC_REL_LINK_RE.search(desc):
                        blocking.append({
                            "file": rel,
                            "line": 1,
                            "rule": "desc-rel-link",
                            "message": "description 禁含 markdown 相对链接",
                        })

            body_bytes = len(body.encode("utf-8"))
            if body_bytes > BODY_BLOCK_BYTES:
                blocking.append({
                    "file": rel,
                    "line": 1,
                    "rule": "body-bytes-block",
                    "message": f"正文 {body_bytes} B ({body_bytes / 1024:.2f} KiB) 超过阻断上限 {BODY_BLOCK_BYTES} B (15 KiB)",
                })
            elif body_bytes > BODY_WARN_BYTES:
                warnings.append({
                    "file": rel,
                    "line": 1,
                    "rule": "body-bytes-warn",
                    "message": f"正文 {body_bytes} B ({body_bytes / 1024:.2f} KiB) 超过警戒线 {BODY_WARN_BYTES} B (10 KiB),建议外拆同目录参考件",
                })
            skill_metrics.append({
                "skill": p.parent.name,
                "desc_chars": len(desc) if desc is not None else 0,
                "body_bytes": body_bytes,
                "body_kib": round(body_bytes / 1024, 2),
            })

        # 规则 ③: 全部分发 .md 纯度扫描(仅剥围栏代码块与 <!-- compat: ... --> 片段,不剥行内反引号)
        for lineno, raw_line in strip_fenced_blocks_preserve_lines(text):
            cleaned_line = COMPAT_COMMENT_RE.sub("", raw_line)
            for rule_name, pat in PURITY_PATTERNS:
                m = pat.search(cleaned_line)
                if m:
                    blocking.append({
                        "file": rel,
                        "line": lineno,
                        "rule": rule_name,
                        "message": f"命中纯度禁用模式 {m.group(0)!r}",
                    })

    if total_desc_chars > DESC_TOTAL_MAX_CHARS:
        blocking.append({
            "file": "skills/*/SKILL.md",
            "line": 0,
            "rule": "desc-total",
            "message": f"全部 SKILL.md description 合计 {total_desc_chars} 字超过上限 {DESC_TOTAL_MAX_CHARS}",
        })

    return {
        "repo_root": str(repo_root),
        "scanned_files": len(dist_files),
        "skill_count": len(skill_metrics),
        "total_description_chars": total_desc_chars,
        "skills": skill_metrics,
        "blocking": blocking,
        "warnings": warnings,
    }


def compute_exit_code(report: dict, strict: bool = False) -> int:
    if report.get("blocking"):
        return 2
    if report.get("warnings"):
        return 1
    return 0


def run_selftest() -> int:
    """内置自测(覆盖 8 组正反用例):独立临时目录运行,全过返回 0。"""
    def write_skill(root: Path, name: str, desc: str, body: str, extra: dict[str, str] | None = None, multiline: bool = False) -> None:
        sdir = root / "skills" / name
        sdir.mkdir(parents=True, exist_ok=True)
        if multiline:
            fm = f"---\nname: {name}\ndescription: >-\n  {desc}\n---\n"
        else:
            fm = f"---\nname: {name}\ndescription: {desc}\n---\n"
        (sdir / "SKILL.md").write_text(fm + body, encoding="utf-8")
        if extra:
            for rel, content in extra.items():
                fp = sdir / rel
                fp.parent.mkdir(parents=True, exist_ok=True)
                fp.write_text(content, encoding="utf-8")

    # 1. 合规基线
    with tempfile.TemporaryDirectory() as d:
        r = Path(d)
        write_skill(r, "alpha", "简短合规描述。", "正文说明:调用宿主结构化提问能力。\n")
        rep = scan_repo(r)
        assert compute_exit_code(rep) == 0, f"Case 1 failed: {rep}"

    # 2. description 单条 >250 字阻断
    with tempfile.TemporaryDirectory() as d:
        r = Path(d)
        write_skill(r, "alpha", "字" * 251, "合规正文\n")
        rep = scan_repo(r)
        assert compute_exit_code(rep) == 2 and any(x["rule"] == "desc-len" for x in rep["blocking"]), f"Case 2 failed: {rep}"

    # 3. 11 条 description 合计 >2500 字阻断(单条均 <=250)
    with tempfile.TemporaryDirectory() as d:
        r = Path(d)
        for i in range(11):
            write_skill(r, f"s{i:02d}", "词" * 235, "合规\n")
        rep = scan_repo(r)
        assert compute_exit_code(rep) == 2 and any(x["rule"] == "desc-total" for x in rep["blocking"]), f"Case 3 failed: {rep}"

    # 4. 多行 YAML description 含 ADR 编号或相对链接阻断
    with tempfile.TemporaryDirectory() as d:
        r = Path(d)
        write_skill(r, "alpha", "规则见 ADR-0033 与 [文档](../a.md)", "正文\n", multiline=True)
        rep = scan_repo(r)
        rules = {x["rule"] for x in rep["blocking"]}
        assert compute_exit_code(rep) == 2 and {"desc-adr", "desc-rel-link"} <= rules, f"Case 4 failed: {rep}"

    # 5. 正文 >10 KiB 且 <=15 KiB -> exit 1 仅警戒(--strict 同返回 1)
    with tempfile.TemporaryDirectory() as d:
        r = Path(d)
        body = ("短行合规说明\n" * 600)
        assert BODY_WARN_BYTES < len(body.encode("utf-8")) <= BODY_BLOCK_BYTES
        write_skill(r, "alpha", "合规", body)
        rep = scan_repo(r)
        assert compute_exit_code(rep, strict=False) == 1 and compute_exit_code(rep, strict=True) == 1, f"Case 5 failed: {rep}"

    # 6. 21 KiB 短行正文阻断(>15 KiB,防行数漏检)
    with tempfile.TemporaryDirectory() as d:
        r = Path(d)
        line = "ab\n"  # 3 B 短行,7200 行 = 21.6 KiB
        body = line * 7200
        assert len(body.encode("utf-8")) > 21 * 1024
        write_skill(r, "alpha", "合规", body)
        rep = scan_repo(r)
        assert compute_exit_code(rep) == 2 and any(x["rule"] == "body-bytes-block" for x in rep["blocking"]), f"Case 6 failed: {rep}"

    # 7. 行内反引号命中阻断 vs 围栏代码块(``` 与 ~~~)豁免
    with tempfile.TemporaryDirectory() as d:
        r = Path(d)
        clean_fenced = (
            "正文安全说明\n"
            "```json\n"
            '{"tool": "AskUserQuestion", "date": "2026-11-05", "file": "CLAUDE.md"}\n'
            "```\n"
            "~~~bash\n"
            "python3 ../../scripts/foo.py /compact SendMessage F087\n"
            "~~~\n"
        )
        write_skill(r, "alpha", "合规", clean_fenced)
        rep_ok = scan_repo(r)
        assert compute_exit_code(rep_ok) == 0, f"Case 7a (fenced exempt) failed: {rep_ok}"

        r2 = Path(d) / "sub"
        write_skill(r2, "beta", "合规", "正文调用 `AskUserQuestion` 与写入 `CLAUDE.md`。\n")
        rep_bad = scan_repo(r2)
        bad_rules = {x["rule"] for x in rep_bad["blocking"]}
        assert compute_exit_code(rep_bad) == 2 and {"purity-tool-ask", "purity-host-claude-md"} <= bad_rules, f"Case 7b failed: {rep_bad}"

    # 8. CHANGELOG/DESIGN/scripts/*.py/非 .md 排除 + <!-- compat: ... --> 白名单豁免(且同行注释外不豁免)
    with tempfile.TemporaryDirectory() as d:
        r = Path(d)
        body = "<!-- compat: 兼容读旧 .claude/claude-progress.txt 与 CLAUDE.md -->\n进度写 progress.txt。\n"
        extra = {
            "CHANGELOG.md": "2026-12-08 F087 AskUserQuestion CLAUDE.md ../../foo\n",
            "DESIGN.md": "2026-12-08 F087 SendMessage /compact\n",
            "scripts/state-db.py": "# 2026-12-08 F087 AskUserQuestion claude-progress.txt\n",
            "scripts/README.md": "2026-12-08 F087 AskUserQuestion\n",
            "HOST-MATRIX.json": '{"ask_user": "AskUserQuestion", "date": "2026-12-08"}\n',
        }
        write_skill(r, "alpha", "合规", body, extra=extra)
        rep = scan_repo(r)
        assert compute_exit_code(rep) == 0, f"Case 8a failed: {rep}"

        # 同行注释外夹带违规仍须拦截
        r_smuggle = Path(d) / "smuggle"
        write_skill(r_smuggle, "alpha", "合规", "调用 `AskUserQuestion` <!-- compat: 兼容旧路径 -->\n")
        rep_smuggle = scan_repo(r_smuggle)
        assert compute_exit_code(rep_smuggle) == 2, f"Case 8b (outside compat not exempt) failed: {rep_smuggle}"

    print("skill-budget-check.py --selftest 全部 8 组(10 项断言)通过")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="11 个 skill 静态预算与纯度门禁(不依赖本机全局目录)")
    parser.add_argument("--repo-root", default=None, help="显式指定目标仓库根目录")
    parser.add_argument("--json", action="store_true", help="输出结构化 JSON 报告")
    parser.add_argument("--strict", action="store_true", help="严格模式(警戒亦视为不通过)")
    parser.add_argument("--verbose", action="store_true", help="输出各 skill 指标明细与全量命中行")
    parser.add_argument("--selftest", action="store_true", help="运行内置正反单元测试")
    args = parser.parse_args()

    if args.selftest:
        return run_selftest()

    repo_root = resolve_repo_root(args.repo_root)
    report = scan_repo(repo_root)
    code = compute_exit_code(report, strict=args.strict)
    report["exit_code"] = code
    report["strict"] = args.strict

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return code

    print(
        f"skill-budget-check: 扫描 {report.get('scanned_files', 0)} 个分发 .md "
        f"(SKILL.md={report.get('skill_count', 0)}, description 合计={report['total_description_chars']}/{DESC_TOTAL_MAX_CHARS} 字)"
    )
    if args.verbose and report.get("skills"):
        print("-- 各 skill 指标 --")
        for s in report["skills"]:
            print(f"  {s['skill']}: desc={s['desc_chars']}字, 正文={s['body_bytes']} B ({s['body_kib']} KiB)")
    if report["warnings"]:
        print(f"-- 警戒({len(report['warnings'])}) --")
        for item in report["warnings"]:
            print(f"  [警戒][{item['rule']}] {item['file']}:{item['line']}: {item['message']}")
    if report["blocking"]:
        print(f"-- 阻断({len(report['blocking'])}) --")
        shown = report["blocking"] if args.verbose else report["blocking"][:25]
        for item in shown:
            print(f"  [阻断][{item['rule']}] {item['file']}:{item['line']}: {item['message']}")
        if not args.verbose and len(report["blocking"]) > 25:
            print(f"  ... 其余 {len(report['blocking']) - 25} 条省略,加 --verbose 查看全量")

    if code == 0:
        print("skill-budget-check 通过: 0 阻断, 0 警戒。")
    elif code == 1:
        print("skill-budget-check 仅警戒(无阻断;建议外拆超 10 KiB 正文)。")
    else:
        print("skill-budget-check 失败: 存在阻断级预算或纯度违规。")
    return code


if __name__ == "__main__":
    sys.exit(main())
