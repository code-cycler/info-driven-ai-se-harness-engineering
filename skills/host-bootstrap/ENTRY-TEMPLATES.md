# ENTRY-TEMPLATES · 入口文档模板(host-bootstrap)

> 全局/项目级入口文档的落装模板。**hb 围栏与 psm 围栏职责分立**:`<!-- hb:begin/end -->` = 本项目落装与宿主原语速查(host-bootstrap 写);`<!-- psm:begin/end -->` = 状态机投影(project-state 写)——两者互不复用前缀。围栏区更新 = 覆盖式(仅围栏内),**围栏外一律不动**(L0 不覆盖语义)。

## 抽象能力意图四组标准短句(全家族唯一引用源)

11 个分发版 `SKILL.md` 及配套引擎正文统一引用以下抽象短句,不出现单一工具专有名词;各会话结合全局 `hb` 围栏的本宿主原语对照表执行,缺项时按后半句自动降级:

1. **结构化提问**:调用宿主结构化提问能力;无则用编号纯文本列出选项并附逃生舱,停顿等待用户回复
2. **子代理并行**:派发独立只读子代理执行;无原生子代理则由主会话隔离上下文串行完成
3. **多线程通信**:使用宿主代理间通信原语协调多 worktree;无则由人开独立会话通过落盘文件接力
4. **上下文压缩**:执行宿主上下文压缩机制,或新开会话直接从落盘文件重建上下文

## 跨宿主脚本调用双锚定位约定

含内置辅助脚本的 skill(`project-state`、`doctor-harness` 等)须在各宿主全局目录保持逐字节一致,脚本调用统一遵循双锚定位,不写死任一宿主的全局路径:

- **主锚(相对当前 SKILL.md)**:正文统一写 `python3 <当前 skill 所在目录>/scripts/<脚本>.py`——AI 加载当前 `SKILL.md` 时天然知晓该文件所在绝对路径,即可定位同级 `scripts/`。
- **第二锚(全局 hb 围栏)**:全局入口文档 `hb` 围栏中写明 `本机已落装 skills → <user-skills-dir>`,供跨会话重建上下文时复核脚本所属目录。

## 三行自声明(围栏内首行起,固定)

```markdown
<!-- hb:begin -->
<!-- 生成于 <YYYY-MM-DDTHH:MM:SS+08:00> · 源版本 <本仓 HEAD 短 hash> · <单宿主或共链宿主标注> · 围栏外内容不属于本项目,更新只动围栏内 -->
…路由块正文(见下模板)…
<!-- hb:end -->
```

- 时间戳 = 落装动作时刻;源版本 = 落装时所取本仓 HEAD 短 hash(升级提醒比对基准)。
- **写入前按 `realpath` 归组**:解析矩阵 `entry_doc.global_path` 的真实物理路径,同物理路径的共链宿主合并为一份多宿主围栏,绝不拆断既有软链。

## 模板一 · 全局入口文档(按 `realpath` 归组二选一)

### 模板一 A · 单宿主独立物理文件(3–5 行专属原语速查)

适用:`realpath` 下仅归属单个宿主(如仅存在独立全球入口文件的宿主)。读取 `HOST-MATRIX.json` 对应宿主 `primitives` 填入:

```markdown
<!-- hb:begin -->
<!-- 生成于 <ts> · 源版本 <hash> · 独立宿主: <host> · 围栏外内容不属于本项目,更新只动围栏内 -->
## 方法论 harness 工程包(落装路由 · <host>)
- 本机已落装 skills:<N 个,按粒度档> → `<user-skills-dir>`(清单见目标项目 harness/bootstrap/)
- 宿主原语速查:结构化提问=`<ask_user|无→纯文本>` | 子代理=`<subagent|无→串行>` | 代理通信=`<agent_messaging|无→文件接力>` | 压缩=`<context_compact|无→重开重建>` | hooks=`<hooks_config_dir|null>`
- 意图路由与自纠偏(跨新老项目通用):想清楚(未敲定先 design-Q/单点深钻,动作已清只 action-Q)/挑毛病(grill-Q)/动手干(long-running+delegate)/看全局(proj-overview/project-state/retro/doctor/host-bootstrap);遇多模块或未想清却直奔开干时先给 1 句反偏提醒再动
- 体检与升级:对 AI 说「host-bootstrap 体检」(棕地模式,基准 = 本仓 main HEAD)
<!-- hb:end -->
```

### 模板一 B · 多宿主软链共用的物理文件(4–6 行多宿主紧凑原语对照表)

适用:多个宿主的 `entry_doc.global_path` 解析到同一物理文件(多宿主共享入口软链)。**严禁拆断软链**,在自声明行显式列出共链宿主列表,并渲染紧凑原语表供各会话按当前宿主名对号入座:

```markdown
<!-- hb:begin -->
<!-- 生成于 <ts> · 源版本 <hash> · 共链宿主: <host-1 / host-2 / ...> · 围栏外内容不属于本项目,更新只动围栏内 -->
## 方法论 harness 工程包(落装路由)
- 本机已落装 skills:<N 个,按粒度档> → <host-1> `<dir-1>` | <host-2> `<dir-2>` | <host-3> `<dir-3>`(清单见目标项目 harness/bootstrap/)
- 宿主静态原语速查(按当前运行宿主对号入座;缺项走抽象降级):
  | 宿主 | 结构化提问 | 子代理 | 代理通信 | 压缩 | hooks 配置 |
  |---|---|---|---|---|---|
  | <host-1> | <ask_user> | <subagent> | <agent_messaging> | <context_compact> | <hooks_config_dir|null> |
  | <host-2> | <ask_user> | <subagent> | <agent_messaging> | <context_compact> | <hooks_config_dir|null> |
- 意图路由与自纠偏(跨新老项目通用):想清楚(未敲定先 design-Q/单点深钻,动作已清只 action-Q)/挑毛病(grill-Q)/动手干(long-running+delegate)/看全局(proj-overview/project-state/retro/doctor/host-bootstrap);遇多模块或未想清却直奔开干时先给 1 句反偏提醒再动
- 体检与升级:说「host-bootstrap 体检」(基准 = 本仓 main HEAD)
<!-- hb:end -->
```

## 模板二 · 项目级入口文档(目标项目根,level 含 project/layered 时写入)

- 目标文件优先按宿主 `entry_doc.project_name` 定位;若项目同时存在既有主锚指针关系(如单一指针文件指向主锚),遵循「写主锚、不污染薄指针」原则。
- `- 治理档位:` 为项目三档声明行(`轻量` / `标准` / `严格`),**升级更新 hb 围栏时必须保留用户既有档位值,绝不覆盖重置**。

```markdown
<!-- hb:begin -->
<!-- 生成于 <ts> · 源版本 <hash> · 围栏外内容不属于本项目,更新只动围栏内 -->
## 本项目已接入方法论 harness(落装路由)
- 治理档位: <轻量 | 标准 | 严格>
- 项目级 skills:<路径或「无(该宿主无项目级机制,仅全局档)」>
- 方法论正文与家族路由:<本仓引用路径或克隆路径>/docs/methodology/
- 落装产物:本目录 `harness/bootstrap/`(探测报告 / 落地清单 / 使用指引三件)
<!-- hb:end -->
```

## 三种非常规初态分支

| 初态 | 动作 |
|---|---|
| ① 文档不存在 | 新建 = 围栏区 + 围栏外最小骨架(一行「本文件由宿主 AI 工具读取」);自声明保留 |
| ② 文档存在但为空 | 同①(空文件视同不存在;围栏外任何既有字符都不动) |
| ③ 文档是 symlink | 跟随 `realpath` 写入真实目标(落地清单标注 symlink 链路,绝不拆断既有软链);写入被拒(如目标只读)→ 跳过留「未做」记录,流程继续不中止 |

## 写入前置(confirm 单向门)

写全局层入口前强制:**confirm 人确认 + diff 预览 + 落地清单留痕**;confirm 被拒 → 该件跳过留「未做」记录,流程继续。已有内容只追加/合并,不覆盖——本项目内容仅存在于 `hb` 围栏区内。
