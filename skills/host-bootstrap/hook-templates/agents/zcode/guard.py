#!/usr/bin/env python3
"""ZCode 原生 Hooks 守卫适配器（status: verified）。

输入与阻断协议兼容 Claude Code 子集（stdin snake_case JSON + exit 2 阻断），直接复用 claude-code 适配器主入口避免重复逻辑。
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "claude-code"))
from guard import main

if __name__ == "__main__":
    sys.exit(main())
