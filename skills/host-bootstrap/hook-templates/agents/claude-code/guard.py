#!/usr/bin/env python3
"""Claude Code 原生 Hooks 守卫适配器（status: verified）。

输入：stdin snake_case JSON（tool_name / tool_input / cwd / stop_hook_active）。
PreToolUse 阻断协议：写入 stderr 提示原因并返回 exit 2。
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from guard_common import check_command, check_file_edit, dirty_worktree_summary


def handle_pretooluse(payload: dict) -> tuple[int, str, str]:
    tname = str(payload.get("tool_name", ""))
    tinput = payload.get("tool_input") or {}
    if tname == "Bash":
        reason = check_command(str(tinput.get("command", "")))
        if reason:
            return 2, "", reason
    elif tname in ("Write", "Edit", "MultiEdit"):
        snippet = str(tinput.get("content") or tinput.get("new_string") or "")
        reason = check_file_edit(str(tinput.get("file_path", "")), snippet)
        if reason:
            return 2, "", reason
    return 0, "", ""


def handle_stop(payload: dict) -> tuple[int, str, str]:
    if payload.get("stop_hook_active"):
        return 0, "", ""
    msg = dirty_worktree_summary(payload.get("cwd"))
    if msg:
        return 0, json.dumps({"systemMessage": msg}, ensure_ascii=False), ""
    return 0, "", ""


def run_selftest() -> int:
    rc, _, err = handle_pretooluse({"tool_name": "Bash", "tool_input": {"command": "git commit --no-verify -m x"}})
    assert rc == 2 and "--no-verify" in err
    rc2, _, _ = handle_pretooluse({"tool_name": "Bash", "tool_input": {"command": "git commit -m ok"}})
    assert rc2 == 0
    rc3, _, err3 = handle_pretooluse({"tool_name": "Edit", "tool_input": {"file_path": "harness/state/state.md", "new_string": "x"}})
    assert rc3 == 2 and "state.md" in err3
    rc4, out4, _ = handle_stop({"stop_hook_active": True, "cwd": "."})
    assert rc4 == 0 and out4 == ""
    print("claude-code guard selftest: 4/4 全绿 ✓")
    return 0


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        return run_selftest()
    mode = sys.argv[1] if len(sys.argv) > 1 else "pretooluse"
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    rc, out, err = handle_stop(payload) if mode == "stop" else handle_pretooluse(payload)
    if out:
        print(out)
    if err:
        print(err, file=sys.stderr)
    return rc


if __name__ == "__main__":
    sys.exit(main())
