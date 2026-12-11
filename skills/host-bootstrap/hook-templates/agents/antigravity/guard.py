#!/usr/bin/env python3
"""Antigravity 原生 Hooks 守卫适配器（status: unverified；契约按内置 hooks.md 核实）。

契约要点（agy-customizations/docs/hooks.md）:
1. stdin / stdout 全部使用 camelCase JSON（strict protojson）;
2. PreToolUse 阻断必须返回 exit 0 且 stdout 输出 {"decision":"deny","reason":"..."}（非零退出码会 fail-open!）;
3. Stop 检查 continuationActive 防死循环，返回 {} 允许停止。
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from guard_common import check_command, check_file_edit, dirty_worktree_summary


def handle_pretooluse(payload: dict) -> dict:
    tc = payload.get("toolCall") or {}
    tname = str(tc.get("name", ""))
    args = tc.get("args") or {}
    if tname == "run_command":
        reason = check_command(str(args.get("CommandLine", "")))
        if reason:
            return {"decision": "deny", "reason": reason}
    elif tname in ("write_file", "edit_file", "write_to_file", "replace_file_content", "multi_replace_file_content"):
        path = str(args.get("Path") or args.get("TargetFile") or "")
        snippet = str(args.get("Content") or args.get("Replacement") or args.get("ReplacementContent") or "")
        reason = check_file_edit(path, snippet)
        if reason:
            return {"decision": "deny", "reason": reason}
    return {"decision": "allow"}


def handle_stop(payload: dict) -> dict:
    # 严禁在 continuationActive=true 时无限强制续跑；未提交工作区仅输出诊断，不强制阻塞退出
    _ = dirty_worktree_summary(payload.get("cwd"))
    return {}


def run_selftest() -> int:
    r1 = handle_pretooluse({"toolCall": {"name": "run_command", "args": {"CommandLine": "git push --no-verify"}}})
    assert r1.get("decision") == "deny" and "--no-verify" in r1.get("reason", "")
    r2 = handle_pretooluse({"toolCall": {"name": "run_command", "args": {"CommandLine": "git status"}}})
    assert r2.get("decision") == "allow"
    r3 = handle_pretooluse({"toolCall": {"name": "edit_file", "args": {"Path": "/repo/AGENTS.md", "Replacement": "<!-- psm:begin -->"}}})
    assert r3.get("decision") == "deny"
    r4 = handle_stop({"continuationActive": True, "cwd": "."})
    assert r4 == {}
    print("antigravity guard selftest: 4/4 全绿 ✓")
    return 0


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        return run_selftest()
    mode = sys.argv[1] if len(sys.argv) > 1 else "pretooluse"
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    res = handle_stop(payload) if mode == "stop" else handle_pretooluse(payload)
    print(json.dumps(res, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
