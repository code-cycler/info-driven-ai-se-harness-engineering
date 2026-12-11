#!/usr/bin/env python3
"""gate.py · 本仓统一治理门禁与安全同步总管(ADR-0036)。

三个核心子命令:
  1. check        一键汇总运行全仓门禁(脱敏 / 技能预算 / 多宿主同步 / 英文镜像 / 布局合规 / 内容真实性 / 状态机断言 / 公共引擎围栏)
  2. sync-engine  以 design-questionnaire 为唯一母本,将 <!-- engine-common:<name>:begin/end --> 围栏块单向同步至其余三家问卷引擎
  3. sync-skills  以本仓 skills/ 为源,向 HOST-MATRIX.json 已验证宿主的全局目录执行安全单向分发(过滤 HISTORY_LAYER/GLOBAL_ONLY;覆盖全局独改前告警)

用法:
  python3 scripts/gate.py check [--repo-root PATH] [--verbose]
  python3 scripts/gate.py sync-engine [--repo-root PATH] [--dry-run]
  python3 scripts/gate.py sync-skills --from-repo [--repo-root PATH] [--force] [--dry-run]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ENGINE_PARENT = "design-questionnaire"
ENGINE_REPLICAS = ("grill-questionnaire", "retro-questionnaire", "action-questionnaire")
ENGINE_FILES = ("QUESTIONNAIRE-FORMAT.md", "PROCESSING-RULES.md")
FENCE_RE = re.compile(
    r"<!-- engine-common:([a-z0-9-]+):begin -->\n(.*?)\n<!-- engine-common:\1:end -->",
    re.DOTALL,
)

HISTORY_LAYER = {"CHANGELOG.md", "DESIGN.md"}
GLOBAL_ONLY = {"DOGFOOD-LOG.md"}
IGNORED_DIRS = {"__pycache__", ".pytest_cache", ".git"}
IGNORED_FILES = {".DS_Store"}


def resolve_repo_root(explicit: str | None = None) -> Path:
    if explicit:
        return Path(explicit).resolve()
    return Path(__file__).resolve().parent.parent


def extract_fences(text: str) -> dict[str, str]:
    return {m.group(1): m.group(2) for m in FENCE_RE.finditer(text)}


def check_engine_fences(repo: Path) -> tuple[int, str]:
    """校验所有问卷引擎的公共围栏与 design-questionnaire 母本是否完全一致。"""
    mismatches: list[str] = []
    for fname in ENGINE_FILES:
        src_path = repo / "skills" / ENGINE_PARENT / fname
        if not src_path.is_file():
            mismatches.append(f"缺失母本: {src_path.relative_to(repo)}")
            continue
        master = extract_fences(src_path.read_text(encoding="utf-8"))
        for sk in ENGINE_REPLICAS:
            dst_path = repo / "skills" / sk / fname
            if not dst_path.is_file():
                mismatches.append(f"缺失副本: {dst_path.relative_to(repo)}")
                continue
            rep = extract_fences(dst_path.read_text(encoding="utf-8"))
            for name, body in rep.items():
                if name not in master:
                    mismatches.append(f"{dst_path.relative_to(repo)}: 未知围栏 {name}")
                elif body != master[name]:
                    mismatches.append(
                        f"{dst_path.relative_to(repo)}: 公共围栏 `{name}` 与母本漂移(运行 `python3 scripts/gate.py sync-engine` 修复)"
                    )
    if mismatches:
        return 1, "\n".join(mismatches)
    return 0, "4 套问卷引擎公共围栏与母本一致 ✓"


def cmd_sync_engine(repo: Path, dry_run: bool) -> int:
    changed = 0
    for fname in ENGINE_FILES:
        src_path = repo / "skills" / ENGINE_PARENT / fname
        master = extract_fences(src_path.read_text(encoding="utf-8"))
        for sk in ENGINE_REPLICAS:
            dst_path = repo / "skills" / sk / fname
            orig = dst_path.read_text(encoding="utf-8")

            def _repl(m: re.Match[str]) -> str:
                name = m.group(1)
                if name in master:
                    return f"<!-- engine-common:{name}:begin -->\n{master[name]}\n<!-- engine-common:{name}:end -->"
                return m.group(0)

            updated = FENCE_RE.sub(_repl, orig)
            if updated != orig:
                changed += 1
                rel = dst_path.relative_to(repo)
                if dry_run:
                    print(f"[dry-run] 将同步公共围栏: {rel}")
                else:
                    dst_path.write_text(updated, encoding="utf-8")
                    print(f"已同步公共围栏: {rel}")
    if changed == 0:
        print("4 套问卷引擎公共围栏已与母本完全一致(0 改动)")
    return 0


def _host_anchors(repo: Path) -> list[tuple[str, Path]]:
    matrix = repo / "skills" / "host-bootstrap" / "HOST-MATRIX.json"
    data = json.loads(matrix.read_text(encoding="utf-8"))
    anchors: list[tuple[str, Path]] = []
    seen_real: set[Path] = set()
    hosts_raw = data.get("hosts", [])
    items = hosts_raw.items() if isinstance(hosts_raw, dict) else [(c.get("host", "unknown"), c) for c in hosts_raw]
    for host, cfg in items:
        if cfg.get("status") != "verified":
            continue
        user_dir = cfg.get("skills_paths", {}).get("user")
        if not user_dir:
            continue
        p = Path(user_dir).expanduser()
        real = p.resolve() if p.exists() else p
        if real in seen_real:
            continue
        seen_real.add(real)
        anchors.append((host, p))
    return anchors


def _iter_repo_dist_files(skill_dir: Path) -> dict[str, Path]:
    out: dict[str, Path] = {}
    for p in sorted(skill_dir.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(skill_dir)
        if any(part in IGNORED_DIRS for part in rel.parts) or p.name in IGNORED_FILES:
            continue
        if len(rel.parts) == 1 and p.name in HISTORY_LAYER:
            continue
        out[rel.as_posix()] = p
    return out


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def cmd_sync_skills(repo: Path, from_repo: bool, force: bool, dry_run: bool) -> int:
    if not from_repo:
        print("安全拒绝: 请显式传入 --from-repo 以确认单向分发方向(项目仓 → 全局宿主目录)", file=sys.stderr)
        return 2
    skills_root = repo / "skills"
    repo_skills = sorted(d for d in skills_root.iterdir() if d.is_dir() and not d.name.startswith("."))
    anchors = _host_anchors(repo)
    copied = 0
    removed = 0
    seen_skill_real: set[Path] = set()
    for host, anchor_root in anchors:
        if not anchor_root.exists():
            print(f"[跳过] {host}: 全局目录不存在 ({anchor_root})")
            continue
        for sdir in repo_skills:
            sname = sdir.name
            target_skill = anchor_root / sname
            real_skill = target_skill.resolve() if target_skill.exists() else target_skill
            if real_skill in seen_skill_real:
                continue
            seen_skill_real.add(real_skill)
            dist_files = _iter_repo_dist_files(sdir)
            if not target_skill.exists() and not dry_run:
                target_skill.mkdir(parents=True, exist_ok=True)
            for rel_s, src_file in dist_files.items():
                dst_file = target_skill / rel_s
                if not dst_file.exists():
                    copied += 1
                    if dry_run:
                        print(f"[dry-run] 新增 {host}/{sname}/{rel_s}")
                    else:
                        dst_file.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(src_file, dst_file)
                        print(f"新增: {host}/{sname}/{rel_s}")
                elif _sha(src_file) != _sha(dst_file):
                    if dst_file.stat().st_mtime > src_file.stat().st_mtime and not force:
                        print(
                            f"[保护告警] {host}/{sname}/{rel_s} 全局侧修改时间新于项目仓,拒绝静默覆盖(加 --force 强制覆盖)",
                            file=sys.stderr,
                        )
                        return 1
                    copied += 1
                    if dry_run:
                        print(f"[dry-run] 更新 {host}/{sname}/{rel_s}")
                    else:
                        shutil.copy2(src_file, dst_file)
                        print(f"更新: {host}/{sname}/{rel_s}")
            if target_skill.is_dir():
                for gfile in sorted(target_skill.rglob("*")):
                    if not gfile.is_file():
                        continue
                    rel_g = gfile.relative_to(target_skill)
                    if any(part in IGNORED_DIRS for part in rel_g.parts) or gfile.name in IGNORED_FILES:
                        continue
                    if len(rel_g.parts) == 1 and gfile.name in GLOBAL_ONLY:
                        continue
                    if rel_g.as_posix() not in dist_files:
                        removed += 1
                        if dry_run:
                            print(f"[dry-run] 清理全局残留 {host}/{sname}/{rel_g.as_posix()}")
                        else:
                            gfile.unlink()
                            print(f"清理全局残留: {host}/{sname}/{rel_g.as_posix()}")
    print(f"sync-skills 完成: 写入 {copied} 文件, 清理残留 {removed} 文件 (anchors={len(anchors)})")
    return 0


def cmd_check(repo: Path, verbose: bool) -> int:
    checks = [
        ("1. 脱敏检查", [sys.executable, str(repo / "scripts/desensitize.py"), "."]),
        ("2. Skill 预算纯度", [sys.executable, str(repo / "scripts/skill-budget-check.py"), "--strict"]),
        ("3. 宿主同步校验", [sys.executable, str(repo / "scripts/skills-sync-check.py"), str(repo)]),
        ("4. 英文镜像校验", [sys.executable, str(repo / "scripts/i18n-check.py"), str(repo)]),
        ("5. 布局合规校验", [sys.executable, str(repo / "skills/doctor-harness/scripts/harness-check.py"), "--repo-root", str(repo), "--strict"]),
        ("6. 内容真实与保鲜", [sys.executable, str(repo / "scripts/audit-check.py"), "--repo-root", str(repo)]),
        ("7. 状态机六断言", [sys.executable, str(repo / "skills/project-state/scripts/state-check.py"), "--repo-root", str(repo)]),
    ]
    summary: list[tuple[str, int, str]] = []
    worst = 0
    for label, cmd in checks:
        proc = subprocess.run(cmd, cwd=repo, capture_output=True, text=True)
        out = (proc.stdout + ("\n" + proc.stderr if proc.stderr.strip() else "")).strip()
        summary.append((label, proc.returncode, out))
        if proc.returncode != 0:
            worst = max(worst, proc.returncode)

    eng_rc, eng_out = check_engine_fences(repo)
    summary.append(("8. 引擎公共围栏", eng_rc, eng_out))
    if eng_rc != 0:
        worst = max(worst, eng_rc)

    print("=== 本仓统一门禁汇总报告 (gate.py check) ===")
    for label, rc, out in summary:
        badge = "PASS" if rc == 0 else (f"WARN({rc})" if rc == 1 and "状态机" in label else f"FAIL({rc})")
        print(f"- [{badge}] {label}")
        if verbose or rc != 0 or "可读性提示" in out or "[overview]" in out:
            for ln in out.splitlines():
                if verbose or rc != 0 or "[readability" in ln or "[overview]" in ln or "可读性提示" in ln:
                    print(f"    {ln}")
    return worst


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="本仓统一治理门禁与同步总管(ADR-0036)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_chk = sub.add_parser("check", help="一键运行全仓 8 项校验并汇总报告")
    p_chk.add_argument("--repo-root", default=None)
    p_chk.add_argument("--verbose", action="store_true")

    p_se = sub.add_parser("sync-engine", help="以 design-Q 为母本同步 4 家问卷引擎公共围栏")
    p_se.add_argument("--repo-root", default=None)
    p_se.add_argument("--dry-run", action="store_true")

    p_ss = sub.add_parser("sync-skills", help="从项目仓向已验证宿主安全单向分发 skills")
    p_ss.add_argument("--from-repo", action="store_true")
    p_ss.add_argument("--repo-root", default=None)
    p_ss.add_argument("--force", action="store_true")
    p_ss.add_argument("--dry-run", action="store_true")

    args = ap.parse_args(argv)
    repo = resolve_repo_root(args.repo_root)
    if args.cmd == "check":
        return cmd_check(repo, args.verbose)
    if args.cmd == "sync-engine":
        return cmd_sync_engine(repo, args.dry_run)
    if args.cmd == "sync-skills":
        return cmd_sync_skills(repo, args.from_repo, args.force, args.dry_run)
    return 2


if __name__ == "__main__":
    sys.exit(main())
