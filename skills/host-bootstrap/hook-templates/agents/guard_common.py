#!/usr/bin/env python3
"""guard_common.py · 多宿主 Agent Hooks 共享守卫逻辑（cross-host L1 §2.9）。

只负责「判定规则本身」（零宿主格式假设）：
1. 拦截通过 --no-verify 绕过 git hooks 底线、或非 lease 的危险强推 / 破坏式清库命令；
2. 拦截直接修改 <!-- psm:begin/end --> 围栏或手改状态机衍生视图的写入动作；
3. 会话停止（Stop）时检查是否存在未提交改动，产出收口提醒。
各宿主适配器（claude-code / zcode / antigravity）负责各自 stdin/stdout 契约与退出码。
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

NO_VERIFY_RE = re.compile(r"\bgit\b[^\n;&|]*\b(commit|push)\b[^\n;&|]*--no-verify(?:\b|$)")
FORCE_PUSH_RE = re.compile(r"\bgit\b[^\n;&|]*\bpush\b[^\n;&|]*(?:\s--force(?:\s|$)|\s-f(?:\s|$))")
PSM_MARKER_RE = re.compile(r"<!--\s*psm:(?:begin|end)\s*-->")


def check_command(cmd: str) -> str | None:
    """若命令试图绕过底线门禁或触碰破坏性推库红线，返回中文阻断原因；否则返回 None。"""
    if not cmd:
        return None
    if NO_VERIFY_RE.search(cmd):
        return "阻断：禁止使用 --no-verify 绕过跨工具 git hooks 底线检查（L1 §2.9）。"
    if FORCE_PUSH_RE.search(cmd) and "--force-with-lease" not in cmd:
        return "阻断：禁止无保护 git push --force/-f（单向门高危操作，须改用 --force-with-lease 或由人确认）。"
    return None


def check_file_edit(file_path: str, content_snippet: str = "") -> str | None:
    """检查写入路径与片段是否越权手改状态机派生区或 psm 围栏。"""
    if not file_path:
        return None
    norm = file_path.replace("\\", "/")
    if norm.endswith("/harness/state/state.md") or norm == "harness/state/state.md":
        return "阻断：harness/state/state.md 为只读派生视图，禁止手改；请改用 state-db.py（ADR-0029）。"
    if PSM_MARKER_RE.search(content_snippet):
        return "阻断：<!-- psm:begin/end --> 围栏区受状态机单向投影保护，禁止直接编辑；请运行 state-db.py export / re-import。"
    return None


def dirty_worktree_summary(cwd: str | None) -> str | None:
    """检查工作区是否存在未提交改动，供 Stop 事件发出非阻断收口提醒。"""
    root = Path(cwd) if cwd else Path.cwd()
    if not root.is_dir():
        return None
    try:
        res = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=root,
            capture_output=True,
            text=True,
            timeout=3,
        )
    except (subprocess.SubprocessError, OSError):
        return None
    if res.returncode != 0:
        return None
    lines = [ln for ln in res.stdout.splitlines() if ln.strip()]
    if not lines:
        return None
    return (
        f"收口提醒：当前工作区尚有 {len(lines)} 项未提交改动。"
        "若阶段已结束，请按治理档位完成进度落盘、状态投影与门禁校验。"
    )
