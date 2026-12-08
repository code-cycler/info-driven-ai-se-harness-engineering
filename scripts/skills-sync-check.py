#!/usr/bin/env python3
"""skill 双侧同步校验脚本(2026-08-19 机制化,confirm-skills-sync-mechanism-w00 全确认;
2026-08-20 ADR-0024 升级类规则)。

对比 repo skills/ 下每个 skill 与各全局侧锚点 <锚>/<同名>/ :
  ① 双向存在性(仅项目有 / 仅全局有的文件)——**历史层类规则豁免**(见下)
  ② 两侧共有文件的逐字节内容一致

双路径兼容(2026-10-28,F053/P0 step3,grill W01 Q8):候选全局侧 = ~/.claude/skills
(Claude Code)与 ~/.zcode/skills(ZCode 实际加载路径),存在即逐侧独立校验,输出行
带侧标签;任一侧违规 exit 1。修正前脚本仅锚定 ~/.claude/skills,ZCode 侧漂移不在
校验范围(依赖用户手工保持两侧一致这一未声明假设)。

矩阵驱动 N 锚(2026-11-02,host-bootstrap F066,ADR-0030 决策 4;L1 §2.3):锚点解析
三层优先级——① --anchors 显式覆盖(逗号分隔路径);② 种子矩阵
skills/host-bootstrap/HOST-MATRIX.json 驱动:取全部 status=verified 宿主的
skills_paths.user(unverified 宿主跳过并在 stderr 注记——防未实测路径静默进校验面);
③ 回退双路径现状(上方 F053 双路径)。**容错三档**(grill W01-Q8):矩阵文件缺失 →
回退双路径 + stderr 提示;json 解析失败/schema 校验失败 → 回退双路径 + stderr 显式
警告(防静默误读);矩阵合法 → 矩阵驱动。锚点按标签排序去重(输出序稳定,与双路径
版输出字节等价——回归基准见 F066 DoD);来源/诊断信息一律走 stderr,stdout 只承载
校验报告。check-only 不选边语义不变。

双侧常态性形态分工(ADR-0024,2026-08-20):规则本体(SKILL.md/引擎文件/FORK-NOTES)
双侧逐字节一致;历史层(CHANGELOG)仅项目侧存在。两类类规则:
  - HISTORY_LAYER:仅项目侧存在 = 合法(输出提示行,不算违规);仅全局侧存在 = 违规
  - GLOBAL_ONLY:仅全局侧存在 = 合法(如 DOGFOOD-LOG 外部实操私有日志);仅项目侧存在 = 违规
  类文件若两侧共有,内容仍须逐字节一致(常规共有文件逻辑)。

check-only:只报告差异,绝不修改文件、不做自动选边——哪侧内容正确是语义判断
(2026-08-18 双侧同步的教训:同一批漂移里修订在全局侧对、路径修复在项目侧对,
自动选边必然错一半),处置永远由人决定。

裁决例外(EXCEPTIONS):用户裁决双侧有意不逐字节一致的文件,豁免「内容不同」
不算违规(存在性差异不豁免——存在性由 HISTORY_LAYER/GLOBAL_ONLY 类规则管)。
新增例外必须改代码并注明裁决出处,保持例外显式、可追溯。例外项若两侧重新一致,
输出提示建议移除白名单。

双向扫描(2026-09-27 skill-audit 修复批 Q5④):原逻辑以项目侧 skills/ 为遍历锚,
全局侧独有的 skill 完全不在扫描范围——「全局新增、项目未入库」方向的单侧漂移
无法检出。现补:全局侧独有 skill 目录 → 已登记例外(GLOBAL_SKILL_EXEMPT)仅提示;
未登记 → 违规(新增例外同样必须改代码注明裁决出处)。

用法:
  python3 scripts/skills-sync-check.py                            # repo 根 = 脚本上级目录;锚点 = 矩阵驱动(缺则回退双路径)
  python3 scripts/skills-sync-check.py /path/to/repo              # 显式指定 repo 根
  python3 scripts/skills-sync-check.py --anchors p1,p2            # 显式覆盖锚点(逗号分隔,支持 ~)

EXIT 码:0 = 无违规;1 = 有违规(供提交前例行检查/钩子使用)。
"""
import argparse
import json
import sys
from pathlib import Path

# 历史层文件类(ADR-0024,2026-08-20):治理历史载体,仅项目侧存在 = 合法
HISTORY_LAYER = {"CHANGELOG.md", "DESIGN.md"}
# 全局侧私有类(ADR-0024 压测 Q2-C):外部实操日志(真实名禁入公开仓库),仅全局侧存在 = 合法
GLOBAL_ONLY = {"DOGFOOD-LOG.md"}

# 全局侧独有 skill 例外(2026-09-27 skill-audit Q5④):skill 名 → 裁决出处
GLOBAL_SKILL_EXEMPT = {
    "shadow": "OD-13:pilot 期不入 skill 家族、不进入分发面(TODO.md 明文仓库 skills/ 暂不放置)",
}
# 家族特征文件:全局独有目录若含任一 → 疑似家族 skill 项目侧缺失(违规);
# 不含 → 用户个人安装的无关 skill(汇总一条提示,不算违规——Q5④ 裁决语义为 warning)
FAMILY_MARKERS = [
    "FORK-NOTES.md", "QUESTIONNAIRE-FORMAT.md", "PROCESSING-RULES.md",
    "HARNESS-RULES.md", "GRILL-SKELETON.md", "RETRO-SKELETONS.md",
    "STAGE-SKELETONS.md", "MIGRATION-FLOW.md", "ADR-FORMAT.md",
    "CONTEXT-FORMAT.md", "OPEN-DECISIONS-FORMAT.md",
]

# 已知裁决例外:skill 相对路径 → 裁决出处(只豁免「内容不同」)
EXCEPTIONS = {
    # 2026-08-20 P4 清空:doctor-harness/CHANGELOG 临时例外已移除(全局侧文件删除,
    # 项目侧文件走 HISTORY_LAYER 类规则;外部实证分流 DOGFOOD-LOG,ADR-0024 F043)
}


# 缓存/临时产物过滤(2026-12-08 cross-host P0-1):防止 scripts/ 运行生成 __pycache__ 等触发误报
IGNORE_DIRS = {"__pycache__", ".pytest_cache"}
IGNORE_FILES = {".DS_Store"}
IGNORE_SUFFIXES = (".pyc", ".pyo", ".swp")


def is_ignored_artifact(rel: Path) -> bool:
    """判定相对路径是否属编译缓存/编辑器交换/系统元数据等应忽略产物。"""
    return (
        any(part in IGNORE_DIRS for part in rel.parts)
        or rel.name in IGNORE_FILES
        or rel.name.endswith(IGNORE_SUFFIXES)
    )


def collect_files(root: Path) -> set[str]:
    """收集目录下全部文件的相对路径集合(POSIX 风格,过滤缓存与临时产物)。"""
    return {
        p.relative_to(root).as_posix()
        for p in root.rglob("*")
        if p.is_file() and not is_ignored_artifact(p.relative_to(root))
    }


def check_side(repo_skills: Path, global_skills: Path, side: str):
    """对单个全局侧执行完整校验;返回 (violations, exempted, stale, notes),行已带侧标签。"""
    violations: list[str] = []
    exempted: list[str] = []
    stale_exceptions: list[str] = []
    layer_notes: list[str] = []

    for skill_dir in sorted(p for p in repo_skills.iterdir() if p.is_dir()):
        skill = skill_dir.name
        gdir = global_skills / skill
        if not gdir.is_dir():
            violations.append(f"[{side}] {skill}: 全局侧缺失整个 skill 目录")
            continue

        p_files = collect_files(skill_dir)
        g_files = collect_files(gdir)

        for rel in sorted(p_files - g_files):
            if rel in HISTORY_LAYER:  # 历史层:仅项目侧存在 = 合法(ADR-0024)
                layer_notes.append(f"[{side}] {skill}/{rel}: 历史层,仅项目侧存在(合法)")
            else:
                violations.append(f"[{side}] {skill}/{rel}: 仅项目侧存在(全局缺失)")
        for rel in sorted(g_files - p_files):
            if rel in GLOBAL_ONLY:  # 全局侧私有类:仅全局侧存在 = 合法(ADR-0024 Q2-C)
                layer_notes.append(f"[{side}] {skill}/{rel}: 全局侧私有,仅全局侧存在(合法)")
            else:
                violations.append(f"[{side}] {skill}/{rel}: 仅全局侧存在(项目缺失)")
        for rel in sorted(p_files & g_files):
            key = f"{skill}/{rel}"
            if (skill_dir / rel).read_bytes() != (gdir / rel).read_bytes():
                if key in EXCEPTIONS:  # 例外按 skill/相对路径 精确匹配
                    exempted.append(f"[{side}] {key}: 豁免(裁决出处: {EXCEPTIONS[key]})")
                else:
                    violations.append(f"[{side}] {key}: 内容不一致")

    for key in EXCEPTIONS:
        skill, _, rel = key.partition("/")
        p_file = repo_skills / skill / rel
        g_file = global_skills / skill / rel
        if p_file.is_file() and g_file.is_file():
            if p_file.read_bytes() == g_file.read_bytes():
                stale_exceptions.append(f"[{side}] {key}: 例外项两侧已一致,可考虑移除白名单")

    # 双向扫描(Q5④,2026-09-27):补「全局侧独有 skill」方向盲区。
    # 分流:含家族特征文件 → 疑似家族 skill 漂移(违规);否则个人无关 skill(提示);
    # 已登记 GLOBAL_SKILL_EXEMPT → 不输出。
    repo_skill_names = {p.name for p in repo_skills.iterdir() if p.is_dir() and p.name not in IGNORE_DIRS}
    global_skill_names = {p.name for p in global_skills.iterdir() if p.is_dir() and p.name not in IGNORE_DIRS}
    unrelated: list[str] = []
    for gname in sorted(global_skill_names - repo_skill_names):
        if gname in GLOBAL_SKILL_EXEMPT:
            continue
        gdir = global_skills / gname
        gfiles = {
            p.name for p in gdir.rglob("*")
            if p.is_file() and not is_ignored_artifact(p.relative_to(gdir))
        }
        if gfiles & set(FAMILY_MARKERS):
            violations.append(f"[{side}] {gname}: 全局侧独有且含家族特征文件,疑似家族 skill 项目侧缺失——入库或在 GLOBAL_SKILL_EXEMPT 登记出处")
        else:
            unrelated.append(gname)
    if unrelated:
        layer_notes.append(f"[{side}] {', '.join(unrelated)}: 全局侧独有(个人安装的无关 skill,{len(unrelated)} 个,正常)")

    return violations, exempted, stale_exceptions, layer_notes


def resolve_anchors(repo_root: Path, anchors_arg: str | None) -> list[tuple[str, Path]]:
    """锚点解析三层(2026-11-02,F066,ADR-0030 决策 4 / L1 §2.3):

    ① --anchors 显式覆盖(逗号分隔,expanduser);
    ② 种子矩阵驱动:status=verified 宿主的 skills_paths.user(unverified 跳过 + stderr 注记);
    ③ 回退双路径现状(F053)。
    容错三档(grill W01-Q8):矩阵缺失 → 回退 + stderr 提示;解析/schema 失败 → 回退 +
    stderr 显式警告;合法 → 矩阵驱动。返回 [(label, Path)],按标签排序去重(输出序稳定)。
    """
    def legacy() -> list[tuple[str, Path]]:
        return [
            ("~/.claude/skills", Path.home() / ".claude" / "skills"),
            ("~/.zcode/skills", Path.home() / ".zcode" / "skills"),
        ]

    def normalize(pairs: list[tuple[str, Path]]) -> list[tuple[str, Path]]:
        seen: dict[str, Path] = {}
        for label, path in pairs:
            seen.setdefault(label.rstrip("/"), path)
        return sorted(seen.items())

    if anchors_arg:
        pairs = [
            (raw.strip(), Path(raw.strip()).expanduser())
            for raw in anchors_arg.split(",")
            if raw.strip()
        ]
        if not pairs:
            print("错误: --anchors 未解析出任何路径", file=sys.stderr)
            sys.exit(1)
        return normalize(pairs)

    matrix_path = repo_root / "skills" / "host-bootstrap" / "HOST-MATRIX.json"
    if not matrix_path.is_file():
        print(f"提示: 种子矩阵不存在({matrix_path})——回退双路径现状(容错档①,ADR-0030 决策 4)", file=sys.stderr)
        return normalize(legacy())

    try:
        data = json.loads(matrix_path.read_text(encoding="utf-8"))
        hosts = data["hosts"]
        if not isinstance(hosts, list) or not hosts:
            raise ValueError("hosts 须为非空列表")
        pairs: list[tuple[str, Path]] = []
        skipped: list[str] = []
        for h in hosts:
            if not isinstance(h, dict):
                raise ValueError("宿主条目须为对象")
            user = h["skills_paths"]["user"]
            status = h["status"]
            if not isinstance(user, str) or not user:
                raise ValueError(f"宿主 {h.get('host', '?')} skills_paths.user 须为非空字符串")
            if status not in ("verified", "unverified"):
                raise ValueError(f"宿主 {h.get('host', '?')} status 非法: {status!r}")
            if status == "verified":
                pairs.append((user, Path(user).expanduser()))
            else:
                skipped.append(f"{h['host']}(unverified)")
        if not pairs:
            raise ValueError("矩阵无 status=verified 宿主条目")
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as e:
        print(f"警告: 种子矩阵解析/校验失败({matrix_path}: {e})——回退双路径现状,锚点集可能过期(容错档②,防静默误读,grill W01-Q8)", file=sys.stderr)
        return normalize(legacy())

    note = f"矩阵驱动 N 锚: {len(pairs)} 个 verified 宿主"
    if skipped:
        note += f";跳过 unverified: {', '.join(skipped)}(探测销项后自动纳入)"
    print(note, file=sys.stderr)
    return normalize(pairs)


def main() -> int:
    parser = argparse.ArgumentParser(description="skill 双侧同步校验(矩阵驱动 N 锚,check-only 不选边)")
    parser.add_argument("repo_root", nargs="?", default=None, help="repo 根(默认 = 脚本上级目录)")
    parser.add_argument("--anchors", default=None, help="显式覆盖锚点,逗号分隔(默认: 矩阵驱动,缺则回退双路径)")
    args = parser.parse_args()

    repo_root = Path(args.repo_root).resolve() if args.repo_root else Path(__file__).resolve().parent.parent
    repo_skills = repo_root / "skills"

    if not repo_skills.is_dir():
        print(f"错误: 未找到 repo skills/ 目录({repo_skills})", file=sys.stderr)
        return 1

    # 锚点解析(F066):--anchors > 矩阵驱动(verified)> 回退双路径;存在即逐侧校验
    sides = [(label, path) for label, path in resolve_anchors(repo_root, args.anchors) if path.is_dir()]
    if not sides:
        print("错误: 未找到任何全局 skill 目录(候选锚点均不存在;--anchors 可显式指定)", file=sys.stderr)
        return 1

    violations: list[str] = []
    exempted: list[str] = []
    stale_exceptions: list[str] = []
    layer_notes: list[str] = []
    for label, gdir in sides:
        v, e, s, n = check_side(repo_skills, gdir, label)
        violations += v
        exempted += e
        stale_exceptions += s
        layer_notes += n
    if len(sides) > 1:
        # 双锚措辞保留原字面(F066 回归等价基准);N>2 时泛化
        word = "双" if len(sides) == 2 else f"{len(sides)} "
        layer_notes.insert(0, f"{word}全局侧在位,逐侧校验: {', '.join(label for label, _ in sides)}")

    for line in violations:
        print(line)
    for line in exempted:
        print(line)
    for line in layer_notes:
        print(line)
    for line in stale_exceptions:
        print(line)

    if violations:
        print(f"\n共 {len(violations)} 处漂移。双侧哪侧为准需人判定后手动同步;处理后复跑本脚本。")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
