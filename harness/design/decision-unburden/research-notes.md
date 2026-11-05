# research-notes.md · decision-unburden 外部调研留档(37 条)

> 来源:2026-11-04 调研 subagent(18 次检索)产出 37 条,主 agent 抽查核实后引用进 W00 出题依据。
> **核实状态分级**(铁律 5 留痕):
> - ✅ 已独立核实:Felt et al. 2012 数据(17%/3%)——主 agent WebSearch 交叉验证;**修正**:发表会议为 ACM CCS 2012,调研报告误标 SOUPS 2012(hotsec12-final19.pdf 为同团队位置论文,数据句出自 CCS 论文图注)
> - 📚 教科书级共识转述(未逐字核原文,引用时标注「转述」):Parasuraman 四阶段模型、automation bias 两型分类
> - 🌐 官方文档级(Claude Code / Gemini / Aider / VS Code / Chrome / GitHub 各条附 URL,可回溯):中等可信
> - ⚠️ 来源弱,引用降级:Codex 现行文档(learn.chatgpt.com 域名可疑,锚点应改 openai/codex GitHub README)、Cursor(无独立官方文档页,仅论坛帖)、第 12 条「随机无辅助 trials」(调研自报未在搜索中直接命中原文)

## 一、自动化级别经典理论(LOA)

1. Parasuraman, Sheridan & Wickens (2000) 四阶段信息加工模型:自动化可分别施加于「信息获取 → 信息分析 → 决策选择 → 行动执行」,主张按阶段选择性施加而非全有全无 | [IEEE Trans. SMC-A](https://ieeexplore.ieee.org/document/844354),被引 7300+ | 📚
2. 10 级自动化刻度专门用于「决策/行动选择」阶段(信息获取与分析另用低/高二分) | 同上 + [Semantic Scholar](https://www.semanticscholar.org/paper/14ae6f2231e09e226b99002aa04b5c70f3c59f2b) | 📚
3. 10 级刻度中段:L1 无辅助 → L2 给出全部备选 → L3 收窄 → L4 建议单一方案 → **L5 执行建议但需人批准 → L6 受限时间否决窗口 → L7 自动执行并告知 → L8 仅在询问时告知 → L9 机器决定是否告知 → L10 完全自动** | 同上原文 | 📚
4. L4→L5 是「建议权」与「执行权」的分界——建议永远可自动生成,执行才需人批准 | 同上 L4/L5 定义 | 📚
5. 作者明确建议:自动化级别选择应基于人类绩效的实证评估,不同任务阶段可取不同级别 | 同上 | 📚
6. 10 级刻度最早出自 Sheridan & Verplank (1978)《Human and Computer Control of Undersea Teleoperators》 | [NASA NTRS 存档](https://ntrs.nasa.gov/citations/19790007441) | 📚

## 二、Automation Bias / Complacency

7. Parasuraman & Manzey (2010, *Human Factors* 52(3):381–410,被引 3000+):omission errors(自动化没提示就不行动)与 commission errors(有矛盾信息仍跟随建议)两型——「AI 出问卷人勾选」属 commission 型 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/21077562) / [Sage](https://journals.sagepub.com/doi/10.1177/0018720810376055) | 📚
8. 理论解释:automation bias 源于注意力分配——自动化承担主要认知负载后,监督成为低唤醒被动任务 | 同上 | 📚
9. Goddard et al. (2011, *JAMIA* 系统综述,医疗决策支持):automation bias 频发且后果可见,但很多设防措施证据混杂 | [PMC 全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC3240751) | 🌐
10. Goddard 综述列出有证据的界面级缓解:**降低信息密度、动态更新置信度标注、命令式建议改支持性信息呈现** | 同上 | 🌐
11. Bahner, Hüper & Manzey (2008):针对 automation bias 的专门训练显著降低 commission 错误但对 omission 无效——「教育用户」只能防盲从防不了漏检 | [Semantic Scholar](https://www.semanticscholar.org/paper/7835d6bf615e9f7d5d2f4f3e232e9ca41fa142bf) | 🌐
12. 「随机插入无辅助 trials 保持人手动技能」作为设计对策被综述提及,但独立实证未在检索中命中 | [Sage 综述](https://journals.sagepub.com/doi/10.1177/0018720810376055) | ⚠️ 引用降级:主 agent 未复核原文

## 三、EU AI Act 与 meaningful human control

13. EU AI Act 第 14 条(Human Oversight):高风险 AI 须可被自然人有效监督 | [artificialintelligenceact.eu/article/14](https://artificialintelligenceact.eu/article/14) | 🌐
14. 第 14 条监督者能力清单:理解系统能力限制、**保持对 automation bias 的警觉**、正确解读输出、决定不使用、干预/覆盖(override)、**中断或停机(stop button)** | 同上 + [euaiact.com](https://www.euaiact.com/key-issue/4) | 🌐
15. 第 14 条明文要求告知/培训监督者注意 automation bias 风险 | [Bearingpoint 解读](https://www.bearingpoint.com/en-us/insights-events/insights/the-ai-act-requires-human-oversight) | 🌐
16. 注意:条文未使用 HITL/HOTL/OOTL 术语,三分框架是评论界解释 | 同上 + [Enqvist (2023)](https://www.tandfonline.com/doi/full/10.1080/17579961.2023.2245683) | 🌐
17. Enqvist (2023) 批评:Art.14 只覆盖投放前设计监督,缺运行中持续监督义务 | 同上 | 🌐
18. meaningful human control(Santoni de Sio & van den Hoven 2018, *Front. Robot. AI* 5:15)两条件:tracking(系统追踪人的道德理由)+ tracing(因果链可回溯到责任主体)——后者对应 delegation-log 类留痕 | [引用链](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2024.1323980/full) | 🌐

## 四、AI 编码工具放权/审批模式(官方实践)

**Claude Code**
19. 四会话级 permission mode:`default`(逐次问)/`acceptEdits`(自动接受编辑)/`plan`(只读)/`bypassPermissions`(全跳过,官方标注不宜敏感环境) | [官方 IAM 文档](https://docs.anthropic.com/en/docs/claude-code/iam) | 🌐
20. settings.json permissions 块:allow/ask/deny 三类规则表,工具级模式语法(如 `Bash(npm run test)`),deny 优先;项目/全局分层——白名单批量授权是官方一等公民 | 同上 | 🌐
21. PreToolUse hook 在每次工具调用前运行(含无需权限的调用),可返回 allow/deny/ask——程序化拦截器与询问流正交两层 | [Hooks 参考](https://code.claude.com/docs/en/hooks) | 🌐

**OpenAI Codex CLI**
22. 2025-04 三档:suggest / auto-edit / full-auto(靠沙箱兜底);非 git 目录用后两档警告——「版本控制兜底换自动放权」是官方设计 | [发布报道](https://indianexpress.com/article/technology/artificial-intelligence/openai-new-codex-cli-ai-coding-agent-open-source-9949235) | 🌐
23. 现行改为正交两维:`--sandbox`(read-only/workspace-write/danger-full-access)× `--ask-for-approval`(untrusted/on-failure/on-request/never)——能力限制与审批时机分离 | [镜像文档](https://learn.chatgpt.com/docs/agent-approvals-security) | ⚠️ 域名可疑,锚点应改 openai/codex GitHub README

**Cursor**
24. Agent Auto-Run(YOLO):终端命令免逐次审批,配命令白名单+黑名单 | [论坛说明](https://forum.cursor.com/t/how-to-enable-actual-yolo-auto-run-mode/67491) | ⚠️ 无独立官方文档页
25. 安全研究:denylist 模式匹配可被绕过——**黑名单式放权脆弱** | [Backslash Security](https://www.backslash.security/blog/cursor-ai-security-flaw-autorun-denylist) | 🌐
26. 新版默认 Auto-Run in Sandbox,但白名单在沙箱模式下被静默忽略的 bug——沙箱与白名单叠加未打磨好 | [论坛 bug 报告](https://forum.cursor.com/t/command-allowlist-is-silently-ignored-when-auto-run-in-sandbox-is-enabled/152136) | ⚠️

**Aider**
27. 默认每次修改后自动 git commit(`--no-auto-commits` 关);粒度是提交级放权,无编辑级审批 | [官方 options](https://aider.chat/docs/config/options.html) | 🌐

**Gemini CLI**
28. 四档 approval mode:default / auto_edit(自动批准编辑类工具)/ yolo(全会话可切)/ plan——「按工具类别放权」官方先例 | [官方配置文档](https://google-gemini.github.io/gemini-cli/docs/get-started/configuration.html) | 🌐

29. 五家横向:共同梯度「逐次问 → 按类放权 → 全自动」;分歧在默认值(Claude Code/Gemini/Codex 保守,Aider 默认全自动)与全自动兜底物(Codex 沙箱/Aider git/Claude Code deny+hooks) | 综合 19–28 | 综合

## 五、「开始时一次性配置放权范围」先例

30. VS Code Workspace Trust:打开新文件夹一次性 trust dialog,未信任 = Restricted Mode(终端/任务/调试/扩展全禁),决定持久化——**风险在会话开始时一次性结算,非执行中逐次拦截** | [官方文档](https://code.visualstudio.com/docs/editing/workspaces/workspace-trust) + [1.57 发布说明](https://code.visualstudio.com/updates/v1_57) | 🌐
31. Chrome 权限:每类权限三态默认 ask/block/allow + 按站点例外清单,站点规则覆盖全局默认——「全局默认 + 按对象例外」双层结构 | [官方帮助](https://support.google.com/chrome/answer/114662) + [contentSettings API](https://developer.chrome.com/docs/extensions/reference/api/contentSettings) | 🌐
32. GitHub Actions environment protection rules:流程定义时预配保护规则(必要 reviewers/等待计时器/分支限制),运行期自动等待;「禁止自审」防自我批准 | [官方文档](https://docs.github.com/actions/deployment/targeting-different-environments/using-environments-for-deployment) + [Changelog](https://github.blog/changelog/2023-10-16-actions-prevent-self-reviews-for-secure-deployments-across-actions-environments) | 🌐
33. Felt et al. (2012, ACM CCS):安装时权限弹窗仅 **17%** 用户注意、**3%** 答对权限含义——高频逐次弹窗必然习惯化盖章,应重新设计询问时机与粒度 | [论文](https://www.usenix.org/system/files/conference/hotsec12/hotsec12-final19.pdf)(数据句出自 CCS 论文) + [ResearchGate](https://www.researchgate.net/publication/241770660_Android_permissions_User_attention_comprehension_and_behavior) | ✅ 已独立核实
34. Wijesekera et al. (USENIX Security 2015):runtime 权限弹窗高频打扰与忽略行为实地记录,支持「会话级/对象级预授权优于逐次弹窗」 | [论文 PDF](https://comp97109.doc.ic.ac.uk/reading/wijesekera_usec_15.pdf) | 🌐

## 对设计的三点启示(调研 agent 注,非事实)

- (a) Parasuraman L4→L5 分界与 Codex auto-edit、Gemini auto_edit 指向同一工程共识:**建议生成永远放权,执行动作按风险分级**;
- (b) EU AI Act Art.14 与 Bahner 2008 共同表明:放权机制须内置「防盲从」与「防漏检」双通道,单靠训练/提醒只能防前者;
- (c) Felt 17%/3% 是「低风险决策逐次问卷 → 橡皮图章」最硬实证,是问卷收敛为会话开始时一次性配置的直接论据。
