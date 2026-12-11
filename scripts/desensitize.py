#!/usr/bin/env python3
"""脱敏检查/替换脚本(OD-1 DoD ①)。

扫描 .md 与 .html 文件中的敏感词(项目名 / 路径 / 人名):
  --check     只报告命中,不改文件(默认行为;有命中时返回退出码 1,发布前要求 0 命中)
  --apply     按映射表执行替换
  --selftest  运行独立自测,验证非零退出、排除与替换闭环

映射表机制(2026-07-29 起外置):
  真实「敏感词 → 替换词」映射表在本地文件 scripts/desensitize_map.local.json
  (gitignored,不入库)——公开仓库中的本脚本不含真实名,防映射本身随仓库泄漏。
  未找到映射文件时以空映射运行:check 报告「未加载映射表」并视为 0 命中
  (公开克隆者无害空转;作者本地有映射文件,门照常工作)。

用法:
  python3 scripts/desensitize.py .                       # check 全仓库
  python3 scripts/desensitize.py . --check               # 显式检查模式
  python3 scripts/desensitize.py skills docs/questionnaires --apply
  python3 scripts/desensitize.py . --exclude docs/methodology
  python3 scripts/desensitize.py --selftest              # 自测
"""
import argparse
import contextlib
import io
import json
import re
import tempfile
from pathlib import Path

MAP_FILE = Path(__file__).parent / "desensitize_map.local.json"


def load_replacements(map_file=MAP_FILE):
    """从本地映射文件加载(敏感词 → 替换词);不存在则返回空映射(公开仓库常态)。

    映射约定:语义化占位;项目名用「项目X」占位,归档示例语境可读。
    """
    if not map_file.is_file():
        return {}
    raw = json.loads(map_file.read_text(encoding="utf-8"))
    # 过滤空键,避免正则拼接出空分支导致全文边界误报。
    return {k: v for k, v in raw.items() if k}


def build_pattern(replacements):
    """按长度降序构造敏感词正则,防止短前缀提前截断长词条。"""
    keys = sorted((k for k in replacements if k), key=len, reverse=True)
    return re.compile("|".join(re.escape(k) for k in keys))


def iter_files(roots, exclude):
    seen = set()
    for root in roots:
        for ext in ("*.md", "*.html"):
            for p in Path(root).rglob(ext):
                if not p.is_file() or p in seen:
                    continue
                if exclude and any(e in str(p) for e in exclude):
                    continue
                seen.add(p)
                yield p


def run_scan(roots, exclude, apply=False, map_file=MAP_FILE):
    """执行全量脱敏检查或替换;检查模式命中敏感词时返回退出码 1。"""
    replacements = load_replacements(map_file)
    if not replacements:
        print(f"⚠️ 未找到映射文件 {map_file},以空映射运行(公开仓库常态;作者本地应有该文件,见脚本 docstring)。")
        print("合计 0 处命中,0 个文件。")
        return 0

    pat = build_pattern(replacements)
    hits = {}
    for p in iter_files(roots, exclude):
        text = p.read_text(encoding="utf-8")
        found = pat.findall(text)
        if found:
            hits[p] = found

    total = sum(len(v) for v in hits.values())

    if not apply:
        for p, found in sorted(hits.items()):
            counts = {w: found.count(w) for w in sorted(set(found))}
            print(f"{p}: {len(found)} 处 {counts}")
        print(f"\n合计 {total} 处命中,{len(hits)} 个文件。--check 模式未修改;加 --apply 执行替换。")
        return 1 if total > 0 else 0

    for p in hits:
        text = p.read_text(encoding="utf-8")
        new = pat.sub(lambda m: replacements[m.group(0)], text)
        p.write_text(new, encoding="utf-8")
    print(f"已替换 {total} 处,{len(hits)} 个文件。")
    return 0


def run_selftest():
    """在临时目录中验证脱敏脚本的正反边界与退出码。"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        sub = root / "notes"
        ignored = root / "ignored"
        sub.mkdir()
        ignored.mkdir()

        map_file = root / "mock_map.json"
        missing_map = root / "missing.json"
        map_file.write_text(
            json.dumps({"secretA": "占位A", "secretA_long": "占位长A", "": "空键忽略"}, ensure_ascii=False),
            encoding="utf-8",
        )

        md_dirty = sub / "a.md"
        html_dirty = sub / "b.html"
        md_excluded = ignored / "skip.md"
        md_dirty.write_text("访问 secretA_long 与 secretA\n", encoding="utf-8")
        html_dirty.write_text("<p>secretA</p>\n", encoding="utf-8")
        md_excluded.write_text("secretA\n", encoding="utf-8")

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert run_scan([str(root)], [], apply=False, map_file=missing_map) == 0
            assert run_scan([str(root)], [], apply=False, map_file=map_file) == 1
            assert run_scan([str(sub)], [], apply=True, map_file=map_file) == 0
            assert md_dirty.read_text(encoding="utf-8") == "访问 占位长A 与 占位A\n"
            assert html_dirty.read_text(encoding="utf-8") == "<p>占位A</p>\n"
            assert run_scan([str(sub)], [], apply=False, map_file=map_file) == 0
            assert run_scan([str(root)], ["ignored"], apply=False, map_file=map_file) == 0

    print("desensitize.py --selftest: 4/4 用例通过 ✓")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("roots", nargs="*")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="只报告命中并在命中时返回退出码 1(默认)")
    mode.add_argument("--apply", action="store_true", help="按映射表执行原地替换")
    ap.add_argument("--exclude", nargs="*", default=[])
    ap.add_argument("--selftest", action="store_true", help="运行内置脱敏扫描与非零退出自测")
    args = ap.parse_args(argv)

    if args.selftest:
        return run_selftest()
    if not args.roots:
        ap.error("请至少提供一个扫描路径,或传入 --selftest")
    return run_scan(args.roots, args.exclude, apply=args.apply)


if __name__ == "__main__":
    raise SystemExit(main())
