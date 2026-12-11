#!/usr/bin/env python3
"""install-git-hooks.py · 跨工具无损 Git Hooks 安装器（cross-host L1 §2.9）。

核心防线（单向门保护）:
1. 先检 git config core.hooksPath: 若已配置，绝不修改或覆写，仅打印供用户手工合入的片段。
2. 绝不触碰未指定的钩子（如既有的 commit-msg）。
3. 若目标钩子已存在且不含 hb 围栏:
   - 未传 --chain-existing 时拒绝静默覆写（exit 2），提示先请人确认;
   - 传 --chain-existing 后将其重命名为 <hook>.local，包装器先执行 <hook>.local 并透传退出码，
     再执行 hb 门禁段（彻底避免原钩子提前 exit 0 跳过后置检查）。
4. 支持 --uninstall 干净卸载并还原 <hook>.local。
"""

from __future__ import annotations

import argparse
import os
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

HOOK_NAMES = ("pre-commit", "pre-push")
BEGIN_PREFIX = "# >>> hb-hook:begin"


def resolve_repo_root(explicit: str | None = None) -> Path:
    if explicit:
        return Path(explicit).resolve()
    cwd = Path.cwd().resolve()
    try:
        top = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            cwd=cwd,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        if top:
            return Path(top).resolve()
    except (subprocess.SubprocessError, FileNotFoundError):
        pass
    for cand in (cwd, *cwd.parents):
        if (cand / ".git").exists() or (cand / "harness").is_dir():
            return cand
    return cwd


def template_path(hook: str) -> Path:
    return Path(__file__).resolve().parent.parent / "hook-templates" / "git" / hook


def git_config_hooks_path(repo: Path) -> str:
    res = subprocess.run(
        ["git", "config", "--get", "core.hooksPath"],
        cwd=repo,
        capture_output=True,
        text=True,
    )
    return res.stdout.strip() if res.returncode == 0 else ""


def git_dir(repo: Path) -> Path | None:
    res = subprocess.run(
        ["git", "rev-parse", "--git-dir"],
        cwd=repo,
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        return None
    p = Path(res.stdout.strip())
    return p if p.is_absolute() else (repo / p).resolve()


def make_executable(path: Path) -> None:
    mode = path.stat().st_mode
    path.chmod(mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def render_wrapper(hook: str, template_text: str, chained_local: bool) -> str:
    if not chained_local:
        return template_text
    lines = template_text.splitlines(keepends=True)
    shebang = lines[0] if lines and lines[0].startswith("#!") else "#!/usr/bin/env bash\n"
    body = "".join(lines[1:] if lines and lines[0].startswith("#!") else lines)
    chain_block = (
        f'LOCAL_HOOK="$(dirname "$0")/{hook}.local"\n'
        'if [ -x "$LOCAL_HOOK" ]; then\n'
        '  "$LOCAL_HOOK" "$@" || exit $?\n'
        'elif [ -f "$LOCAL_HOOK" ]; then\n'
        '  bash "$LOCAL_HOOK" "$@" || exit $?\n'
        'fi\n\n'
    )
    return shebang + chain_block + body


def install_hooks(
    repo: Path,
    hooks: list[str],
    chain_existing: bool,
    dry_run: bool,
) -> int:
    gdir = git_dir(repo)
    if gdir is None:
        print(f"错误: {repo} 不是有效 git 仓库", file=sys.stderr)
        return 2
    custom_path = git_config_hooks_path(repo)
    if custom_path:
        print(
            f"[保护阻断] 检测到仓库已配置 core.hooksPath={custom_path!r}，"
            "按 L1 §2.9 红线绝不修改或覆写该配置。",
            file=sys.stderr,
        )
        for hk in hooks:
            tp = template_path(hk)
            print(f"--- 请确认后手动整合进 {custom_path}/{hk} ---\n{tp.read_text(encoding='utf-8')}")
        return 0 if dry_run else 2

    hooks_dir = gdir / "hooks"
    if not dry_run:
        hooks_dir.mkdir(parents=True, exist_ok=True)

    for hk in hooks:
        tp = template_path(hk)
        if not tp.is_file():
            print(f"错误: 缺少模板文件 {tp}", file=sys.stderr)
            return 2
        tpl = tp.read_text(encoding="utf-8")
        dst = hooks_dir / hk
        local_bak = hooks_dir / f"{hk}.local"
        has_local = local_bak.exists()
        if dst.exists():
            existing = dst.read_text(encoding="utf-8", errors="replace")
            if BEGIN_PREFIX not in existing and not has_local:
                if not chain_existing:
                    print(
                        f"[需人工确认] 检测到既有钩子 {dst} 且未由 hb 管理；"
                        f"请先审阅后传入 --chain-existing 将其重命名为 {hk}.local 并链式接管。",
                        file=sys.stderr,
                    )
                    return 2
                if dry_run:
                    print(f"[dry-run] 重命名既有 {dst} -> {local_bak}")
                else:
                    shutil.move(str(dst), str(local_bak))
                    make_executable(local_bak)
                    print(f"已保留既有钩子: {local_bak}")
                has_local = True
        content = render_wrapper(hk, tpl, chained_local=has_local)
        if dry_run:
            print(f"[dry-run] 写入 {dst} (chain_local={has_local})")
        else:
            dst.write_text(content, encoding="utf-8")
            make_executable(dst)
            print(f"已安装: {dst} (chain_local={has_local})")
    return 0


def uninstall_hooks(repo: Path, hooks: list[str], dry_run: bool) -> int:
    gdir = git_dir(repo)
    if gdir is None:
        print(f"错误: {repo} 不是有效 git 仓库", file=sys.stderr)
        return 2
    hooks_dir = gdir / "hooks"
    for hk in hooks:
        dst = hooks_dir / hk
        local_bak = hooks_dir / f"{hk}.local"
        if dst.exists():
            txt = dst.read_text(encoding="utf-8", errors="replace")
            if BEGIN_PREFIX not in txt:
                print(f"[跳过] {dst} 非 hb 包装器，保持原样")
                continue
            if dry_run:
                print(f"[dry-run] 移除 {dst}")
            else:
                dst.unlink()
                print(f"已移除: {dst}")
        if local_bak.exists():
            if dry_run:
                print(f"[dry-run] 还原 {local_bak} -> {dst}")
            else:
                shutil.move(str(local_bak), str(dst))
                make_executable(dst)
                print(f"已还原原钩子: {dst}")
    return 0


def run_selftest() -> int:
    def run_git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True)

    with tempfile.TemporaryDirectory() as tmp:
        troot = Path(tmp)
        # 用例 1: 干净仓安装，不触碰 commit-msg
        r1 = troot / "r1"
        r1.mkdir()
        run_git(r1, "init")
        cm = r1 / ".git/hooks/commit-msg"
        cm.write_text("#!/bin/sh\necho keep\n", encoding="utf-8")
        make_executable(cm)
        assert install_hooks(r1, ["pre-commit", "pre-push"], chain_existing=False, dry_run=False) == 0
        assert (r1 / ".git/hooks/pre-commit").is_file()
        assert (r1 / ".git/hooks/pre-push").is_file()
        assert cm.read_text(encoding="utf-8") == "#!/bin/sh\necho keep\n"
        print("  ✓ 用例1: 干净仓安装 pre-commit/pre-push 且零改动既有 commit-msg")

        # 用例 2: 既有 pre-commit 未确认拒绝覆盖; 传 --chain-existing 后先跑 .local 再跑 hb，并支持 --uninstall 还原
        r2 = troot / "r2"
        r2.mkdir()
        run_git(r2, "init")
        old_pc = r2 / ".git/hooks/pre-commit"
        old_pc.write_text("#!/bin/sh\necho local-fail >&2\nexit 7\n", encoding="utf-8")
        make_executable(old_pc)
        assert install_hooks(r2, ["pre-commit"], chain_existing=False, dry_run=False) == 2
        assert install_hooks(r2, ["pre-commit"], chain_existing=True, dry_run=False) == 0
        assert (r2 / ".git/hooks/pre-commit.local").is_file()
        res_fail = subprocess.run([str(r2 / ".git/hooks/pre-commit")], cwd=r2, capture_output=True, text=True)
        assert res_fail.returncode == 7 and "local-fail" in res_fail.stderr
        (r2 / ".git/hooks/pre-commit.local").write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        make_executable(r2 / ".git/hooks/pre-commit.local")
        res_ok = subprocess.run([str(r2 / ".git/hooks/pre-commit")], cwd=r2, capture_output=True, text=True)
        assert res_ok.returncode == 0 and "[hb pre-commit]" in res_ok.stdout
        assert uninstall_hooks(r2, ["pre-commit"], dry_run=False) == 0
        assert not (r2 / ".git/hooks/pre-commit.local").exists()
        assert "#!/bin/sh\nexit 0\n" == (r2 / ".git/hooks/pre-commit").read_text(encoding="utf-8")
        print("  ✓ 用例2: 既有钩子保护拒覆 + .local 退出码透传/放行 + 卸载还原")

        # 用例 3: 已设 core.hooksPath 绝不改动或覆写
        r3 = troot / "r3"
        r3.mkdir()
        run_git(r3, "init")
        run_git(r3, "config", "core.hooksPath", ".myhooks")
        assert install_hooks(r3, ["pre-commit"], chain_existing=True, dry_run=False) == 2
        assert not (r3 / ".git/hooks/pre-commit").exists()
        assert git_config_hooks_path(r3) == ".myhooks"
        print("  ✓ 用例3: core.hooksPath 保护阻断与零覆写")

    print("install-git-hooks selftest: 3/3 全绿 ✓")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="无损安装跨工具 git hooks 底线门禁(hb)")
    ap.add_argument("--repo-root", default=None, help="目标仓库路径")
    ap.add_argument("--hooks", default="pre-commit,pre-push", help="逗号分隔钩子列表")
    ap.add_argument("--chain-existing", action="store_true", help="将既有非 hb 钩子重命名为 .local 链式执行")
    ap.add_argument("--uninstall", action="store_true", help="卸载 hb 包装器并还原 .local")
    ap.add_argument("--dry-run", action="store_true", help="仅预览动作不写文件")
    ap.add_argument("--selftest", action="store_true", help="运行隔离临时仓自测")
    args = ap.parse_args(argv)

    if args.selftest:
        return run_selftest()
    hooks = [h.strip() for h in args.hooks.split(",") if h.strip()]
    bad = [h for h in hooks if h not in HOOK_NAMES]
    if bad:
        print(f"错误: 不支持的钩子名 {bad}，可选 {HOOK_NAMES}", file=sys.stderr)
        return 2
    repo = resolve_repo_root(args.repo_root)
    if args.uninstall:
        return uninstall_hooks(repo, hooks, args.dry_run)
    return install_hooks(repo, hooks, args.chain_existing, args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
