#!/usr/bin/env bash
# P0 hooks 实测:Stop 事件最小 echo 实配(F053 step1,规格 L2-build P0 第 1 步)
# 行为:读 stdin(hook input JSON),追加一行到 /tmp/zcode-stop-hook.log;exit 0,无 stdout(空输出合法)
# 日志超 64KB 截断重启,防长期积累(/tmp 重启即清,双保险)
LOG=/tmp/zcode-stop-hook.log
input=$(cat)
if [ -f "$LOG" ] && [ "$(stat -f%z "$LOG" 2>/dev/null || echo 0)" -gt 65536 ]; then
  mv "$LOG" "$LOG.old"
fi
printf '%s stop-echo pid=%s in=%sB %s\n' "$(date '+%Y-%m-%dT%H:%M:%S%z')" "$$" "${#input}" "${input:0:160}" >> "$LOG"
exit 0
