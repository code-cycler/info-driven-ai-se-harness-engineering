# P0 hooks 实测证据(F053 · project-state-machine)

> 台账销项文件。规格:[L2-build P0 节](L2-build-project-state-machine.md);实测日期 2026-10-28。
> 证据三件 = ①命令与配置 ②输出 ③最小脚本(全文内链,本体在 `.zcode/`)。
> 台账 2 项 = ①ZCode Stop 实配 ②Claude Code 事件集核对(设计期 grill/L1 标注 pending)。

## 1. ZCode Stop 最小实配(台账①)

**配置本体**(仓库内,可复现):

- `.zcode/config.json`——项目级 hooks 配置(`hooks.enabled: true` + `hooks.events.Stop`,schema 依 diagnosing-hooks 官方文档:配置文件用 `hooks.events.<Event>` 包装,与插件文件的外层 `hooks` wrapper 不同):

```json
{
  "hooks": {
    "enabled": true,
    "events": {
      "Stop": [
        {
          "hooks": [
            {
              "type": "command",
              "command": "bash \"${ZCODE_PROJECT_DIR}/.zcode/hooks/stop-echo.sh\"",
              "timeout": 10
            }
          ]
        }
      ]
    }
  }
}
```

- `.zcode/hooks/stop-echo.sh`——最小 echo 脚本:读 stdin(hook input JSON),追加一行到 `/tmp/zcode-stop-hook.log`(超 64KB 截断);exit 0、无 stdout(空输出合法,exit 0 = pass 不阻断)。

**手动喂样例验证**(diagnosing-hooks 定位流程第 5 步"Run it by hand",2026-10-28 18:46):

```
$ echo '{"session_id":"manual-sample","hook_event_name":"Stop",...}' | bash .zcode/hooks/stop-echo.sh
exit=0
$ cat /tmp/zcode-stop-hook.log
2026-10-28T18:46:56+0800 stop-echo pid=28766 in=98B {"session_id":"manual-sample",...}
```

链路结论:脚本本体、stdin 读取、日志落盘、exit code 全部正常;config JSON 语法合法。

**真实触发观察(三轮判定链,2026-10-28)**:

- **观察 1(18:53,上回合结束)**:Stop 未触发。归因:config(18:46 建)晚于该任务启动(≈18:40)——同任务内不热加载。
- **观察 2(18:57,本回合 Bash 探针)**:本回合任务启动(≈18:55)后才加入 config 的 `PreToolUse`(matcher `Bash`,挂同脚本带 `pretooluse` 标签)未触发——与「hooks 于任务启动时加载」假设一致(第二独立证据;两条观察共同排除「每次事件重读 config」)。
- **终判(19:01,本回合)**:上回合结束(≈18:58)Stop 仍未触发——日志仅剩 18:46 手动条目;当日 ZCode 日志(`~/.zcode/v2/logs/2026-10-28.log`,全天约 2.7MB)hook 关键词 **0 命中**,hooks runner 从未初始化。
- **归因闭环(回合内三重排查)**:① 官方插件 `android-emulator` / `ios-simulator` 虽带 `hooks/hooks.json` 但内容为空对象 `{"hooks": {}}`——无插件实际贡献 hook,「plugin hooks 自动启用 runner」条件不成立;② runner 仅能靠本配置 `hooks.enabled: true` 启动,未生效;③ 无独立 ZCode CLI 入口(`zcode` 不在 PATH),宿主内进程级复验不可行。
- **实测结论(台账①销项)**:**ZCode 桌面版当前版本对 configuration-file hooks 未生效**——schema/脚本/链路层全部验证可用(手动),宿主 runner 层未启用(版本能力缺口或另有未文档化开关;diagnosing-hooks 官方文档与本版本行为不一致)。实配本体保留在位(`.zcode/config.json` + 脚本),作为**宿主支持后的即插复验样本**:任意未来会话(宿主更新或重启后)查 `/tmp/zcode-stop-hook.log` 增量即知 hooks 能力是否上线——零成本长期探测,不阻塞任何阶段。
- **回退执行(第 6 节触发)**:hook 轨降级,CRUD 以 skill 流程内嵌为主线承载;能力探测矩阵 hooks 位 = ZCode 桌面版「探测未生效」(非「七事件可用」——设计期 L1 标注按此修正);L1 契约不返工(降级矩阵与投影自声明行兜底本就是契约预设路径)。

## 2. Claude Code 事件集核对(台账②)

**现配核对**:`~/.claude/settings.json` 现配 hooks = `Notification` + `PermissionRequest`(均挂 ESP32 super-terminal 外部项目脚本),与本 feature 无耦合;无项目级 `.claude/settings.json` hooks。

**差异表**(ZCode 七事件来源 = diagnosing-hooks 官方 skill 文档;Claude Code 来源 = code.claude.com/docs/en/hooks,2026-10-28 抓取):

| 事件 | ZCode | Claude Code | 对本 feature 的影响 |
|---|---|---|---|
| SessionStart | ✅(matcher: startup/resume/clear/compact) | ✅ | 断言选装可行(两侧都有,见第 4 节) |
| UserPromptSubmit | ✅ | ✅ | — |
| PreToolUse | ✅ | ✅ | — |
| PermissionRequest | ✅ | ✅ | — |
| PostToolUse | ✅ | ✅ | — |
| PostToolUseFailure | ✅ | ✅ | — |
| Stop | ✅(可请求 continuation,至多 3 次) | ✅ | hook 轨主事件(两侧都有) |
| SessionEnd | ❌ | ✅ | 会话结束收口缺事件 → L1 投影自声明行兜底(已设计,无需返工) |
| SubagentStop | ❌ | ✅ | 子代理完成无事件 → subagent 能力位降级(能力探测矩阵在位) |
| Notification | ❌ | ✅ | 本 feature 不依赖 |
| PreCompact / PostCompact | ❌ | ✅(PreCompact) | 压缩前快照缺事件 → 依赖落盘文件重建(long-running §5.3 已然) |
| 其余扩展集(TaskCreated / ConfigChange / CwdChanged / InstructionsLoaded / SubagentStart / MessageDisplay / Elicitation 等) | ❌ | ✅ | 超集,本 feature 不依赖 |

**核心结论**:ZCode 七事件是 Claude Code 事件集的**真子集**;本 feature hook 轨只用 `Stop` + `SessionStart`(选装),两宿主均有 → hook 轨设计在类 Claude 工具族可移植,适配 feature(下个 feature)的事件集差异面集中在 SessionEnd / SubagentStop 的降级路径。台账②销项(实测完成:现配 + 官方文档双源核对)。

## 3. sync-check 路径核对(grill W01 Q8)

**实测发现(修正了压测期的失配定性)**:`~/.zcode/skills/` 下全部条目为**符号链接**,指向 `~/.claude/skills/` 同名目录(例:`grill-questionnaire -> ~/.claude/skills/grill-questionnaire`)。两目录内容一致靠 symlink 同源桥接,非手工同步。因此原脚本锚定 `~/.claude/skills/` 在当前架构下**无实际假绿**(ZCode 加载的物理文件就是被校验的文件);压测期「路径漂移」定性修正为「对 symlink 桥接约定的隐式依赖」——若未来链接结构变化(改实体目录 / 断链),原脚本即出现覆盖缺口。

**顺带发现**:`~/.zcode/skills/grill` 为**断链残留**(目标 `~/.claude/skills/grill` 已随 2026-08-19 grill 退役删除,zcode 侧链接未同步清理)。断链 `is_dir()` = False,不进校验范围,无害;记录在案,下次清理全局侧时顺手删除即可(不值得单开行动项)。

**修正落地(P5 前完成,本批直接执行)**:`scripts/skills-sync-check.py` 改**双路径兼容**——候选全局侧 `~/.claude/skills` 与 `~/.zcode/skills` 存在即逐侧独立校验(输出带侧标签,任一侧违规 exit 1),消除对 symlink 桥接的隐式依赖。修订后实测:exit=0,双全局侧各 8 个家族 skill 校验通过,zcode 侧独有无关 skill 4 个正常提示。

## 4. SessionStart 断言选装可行性(选装项,grill W01 Q5)

- **技术可行性**:ZCode 与 Claude Code 事件集均有 `SessionStart`(ZCode matcher 值 = startup / resume / clear / compact;**事件存在 ≠ 宿主 hooks runner 生效**——本宿主实测见第 1 节)。可挂 `python3 scripts/state-check.py`(P2 产物)做会话开始断言①速查。
- **收益**:resume / compact 后会话在读到 stale 投影前先跑断言,缩短污染窗口——与 L1 投影自声明行(静态兜底)形成双防线。
- **成本**:每次会话启动跑一次纯读脚本(秒级);`.zcode/config.json` 常驻维护一条 events 配置。
- **结论(第 1 节实测后修正)**:**宿主条件性选装**——ZCode 桌面版当前 hooks runner 未生效 → **本宿主不装**,投影自声明行兜底(L1 契约预设路径);Claude Code 等有 hook 宿主可选装,落点 P2 之后。`.zcode/config.json` 实配保留即插复验(第 1 节)。

## 5. 台账销项状态

| 台账项 | 状态 | 证据 |
|---|---|---|
| ① ZCode Stop 实配 | **销项 ✅**(实测完成,结果 = 宿主 hooks 未生效,回退执行;实配留作即插复验样本) | 第 1 节 |
| ② Claude Code 事件集核对 | 销项 ✅(ZCode 七事件 ⊂ Claude Code 事件集,真子集) | 第 2 节 |

## 6. 失败回退(W00#2,已触发并执行)

触发:Stop 实配三轮观察 + 回合内排查(第 1 节)确认宿主 hooks runner 未生效——「Stop 实配不触发」成立。执行:hook 轨降级,DoD 三问(CRUD 嵌 skill 循环 / hook 自动登记 / 断言脚本)转主线承载——CRUD = skill 流程内嵌(主)+ 断言脚本独立运行(P2,不依赖 hooks);能力探测矩阵 hooks 位更新为「ZCode 桌面版探测未生效」;L1 契约不返工(降级矩阵 + 投影自声明行兜底为契约预设)。**宿主支持后的重启通道**:实配在位,`/tmp/zcode-stop-hook.log` 增量即零成本探测(第 1 节);上线后 SessionStart 断言选装(第 4 节)与 hook 自动登记轨可恢复评估。
