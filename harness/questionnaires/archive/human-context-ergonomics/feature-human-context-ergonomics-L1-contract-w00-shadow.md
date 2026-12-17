---
mode: feature
wave: 0
stage: L1-contract
created: 2026-12-17
status: archived
---

# 问卷 L1-contract W00-shadow · 独立反方评审版

> **致独立反方评审（有据红队）**：本卷已剥离预勾、★ 推荐与推理措辞，请核对仓内实际源码与文件实据（`audit-check.py`、`ENTRY-TEMPLATES.md`、`state-db.py`、`PROJECT-OVERVIEW.{md,html}`、`SKILL.md` 预算等），指出本契约中是否存在过重设计、隐藏破坏、计数漂移或更简方案，并列出遗漏盲点。

## 主清单决策点（待独立立场评估）

1. **全局规则文件维护与 `hb` 围栏升级**：是否升级 `ENTRY-TEMPLATES.md` 全局 `hb` 围栏并同步刷新本机全局入口（含清理旧按文件数分流条款）？〔ENTRY-TEMPLATES.md / ~/.claude/CLAUDE.md:46 / ~/.codex/AGENTS.md〕
2. **决策留痕级别**：是否新建 `ADR-0037`（局部修订 `ADR-0034`）记录本次职责分家与人脑约束设计？〔harness/adr/0034-dual-modality-info-architecture-and-overview-v3.md〕
3. **`PROJECT-OVERVIEW.md` 四段结构**：固定页眉与指纹、一句话与底线、三层大骨架与四意图卡、直链 `TODO`/`html`/`CONTEXT`，清空 `ADR`/`OD` 长表与静态下一步。〔PROJECT-OVERVIEW.md / L0-vision〕
4. **`PROJECT-OVERVIEW.html` 接口改造**：删除 `372–379` 行静态下一步，扩充 `#globalSearch` 索引全部标签内容并支持跨标签自动跳切高亮。〔PROJECT-OVERVIEW.html:372–379,774–788〕
5. **`audit-check.py` 结构指纹协议**：在 `.md`/`.html` 页眉嵌入树节点与核心数指纹注释供脚本现算比对，取代 `st_mtime`。〔scripts/audit-check.py:250–264〕
6. **`TODO.md` 状态投影去黑话**：不动 `state-db.py`/`state-check.py`，直接将 `state.json` `meta` 改为白话并 `re-import` 刷新 `TODO.md` 与 `AGENTS.md`。〔skills/project-state/scripts/state-db.py:481–503 / state.json:8–9〕
7. **`SKILL.md` 规格对齐与四宿主同步**：同步修改 `proj-overview` 与 `host-bootstrap` 两份 `SKILL.md`、其 `en/` 镜像与四宿主全局目录。〔skills/proj-overview/SKILL.md / skills/host-bootstrap/SKILL.md〕

## 批量区要点（待独立立场评估）

- **B1** 全仓统一 `README.md` 与总览的四大自然意图分类。〔README.md:89–94 / PROJECT-OVERVIEW.md:138–150〕
- **B2** 全局 `hb` 围栏追加 3 行意图速查与模型纠偏提示。〔ENTRY-TEMPLATES.md:39–65〕
- **B3** 第一批核验清单（`gate.py check` + 指纹正反测试 + `.html` 检索实测）。〔scripts/gate.py〕
- **B4** 仅对变动对外文件执行英文回译 `--stamp`。〔scripts/i18n-check.py〕
