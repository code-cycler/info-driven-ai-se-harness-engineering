#!/usr/bin/env python3
"""兼容薄转发:本体已迁至 skills/doctor-harness/scripts/harness-check.py(仅 stderr 提示,原样透传参数/输出/退出码)。"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "skills" / "doctor-harness" / "scripts" / "harness-check.py"
print(f"提示: scripts/harness-check.py 已迁至 {TARGET.relative_to(ROOT)},后续请改用新路径", file=sys.stderr)
sys.exit(subprocess.run([sys.executable, str(TARGET), *sys.argv[1:]]).returncode)
