# P3 投影写入证据(F056 · project-state-machine)

> 首次投影:2026-10-28;载体两处 = TODO.md 头部(原「当前状态一行 + 下一步主线」两行人写行)+ CLAUDE.md「仓库状态」节(原「**当前(2026-09-27)**」行,已过期内容顺带被投影接管);投影源 = [state.json](../../../harness/state/state.json) meta(status_line/next);断言①复跑转绿(围栏在位且与主档一致)。

## 写前后 git diff(工作树 vs a91e91f)

```diff
diff --git a/CLAUDE.md b/CLAUDE.md
index 321c441..2577f9a 100644
--- a/CLAUDE.md
+++ b/CLAUDE.md
@@ -87,6 +87,11 @@ flowchart LR
 
 ## 仓库状态
 
-**当前(2026-09-27)**:方法论双 canonical(methodology_v5 + philosophy_v7)+ 9 skill 体系稳定;governance-history-split 治理历史分离已收口([ADR-0024](harness/adr/0024-governance-history-split-dual-form.md),F039–F043 全 passes);i18n 英文镜像首期完成(en 16 件,[ADR-0025](harness/adr/0025-english-mirror-drift-governance-integration.md));proj-overview v2 完成(F052:认读第一入口 + 治理文件 summary,[ADR-0026](harness/adr/0026-proj-overview-derived-view-route.md))。
+<!-- psm:begin -->
+<!-- 指针:全量机器状态见 harness/state/state.json(人读见 harness/state/state.md)-->
+<!-- 自声明:生成于 2026-10-28T20:50:00+08:00 · 以 state.json 为准 · 围栏内禁手改(漂移即断言失败)-->
+- 当前状态:方法论双 canonical(v5/v7)+ 9 skill;project-state-machine 实现期进行中(P0 hooks 实测回退闭环 + P1 状态机自举 32 实体 + P2 四断言自测 10/10 已完成,P3 投影写入落地中);howtospeak 双波压测闭环(2026-10-18)——历史状态时间线见 harness/STATUS-LOG.md
+- 下一步:进行中 feature:project-state-machine(P3 投影写入 → P4 集成修订 → P5 skill 本体 + 家族 9→10 → P6 收口);并行:① 失忆测试(PROJECT-OVERVIEW 三问走三分钟导读档,结果回填 proj-overview DESIGN)② howtospeak W02 执行包(W02-Q3/Q4/Q5/Q8,见 TODO 🟣 块)③ W02-Q9 立项评估;其余待办:CONTRIBUTING / git author / 术语审计 B 方案 / OD-29 信息衰减轻量切片
+<!-- psm:end -->
 **历史时间线**:内部工作状态见 [harness/STATUS-LOG.md](harness/STATUS-LOG.md);对外可感知变更见 [CHANGELOG.md](CHANGELOG.md)。
 **下一步主线**:见 [TODO.md](TODO.md)。
diff --git a/TODO.md b/TODO.md
index 25bcfcc..19bcad3 100644
--- a/TODO.md
+++ b/TODO.md
@@ -2,8 +2,12 @@
 
 > 追踪文件。建仓:2026-07-28(建仓前经 grill-questionnaire 两波压测驱动筹建)。
 > 维护纪律(2026-10-18,howtospeak W01 Q3-D/Q9-C):① **验证拖欠治理**——验收类条目(带时间窗的测试/验收)超窗 >30 天 → 条目标注「已超窗 N 天」并降级记 OD;② **已完成块滚动归档**——✅ 块满 5 条(默认,可调)即压缩入 STATUS-LOG/归档,主文件只留活动项与索引。
-> 当前状态一行:方法论双 canonical(v5/v7)+ 9 skill(proj-overview v2 完成,F052);howtospeak 双波压测闭环(2026-10-18,Winston 透镜 + 可读性六学科透镜):README 承诺式改造落地 + 可读性治理首批(OD-32)+ 冷读者测试轻量机制化(OD-33 收口)——历史状态时间线见 [harness/STATUS-LOG.md](harness/STATUS-LOG.md)。
-> 下一步主线(2026-10-18 更新):**① 失忆测试**(PROJECT-OVERVIEW 已重生成,三问走三分钟导读档,结果回填 skills/proj-overview/DESIGN.md 预留位);② **W02 执行包**(W02-Q3 定义前置存量补齐 / Q4 句长信号 / Q5 proj-overview 文风锚试点 / Q8 难懂三通道,见 🟣 块);③ W02-Q9 skill 主观能动性条款 design-Q 立项评估 + 哲学挑战一修复包 canonical 修订候选;其余:CONTRIBUTING / git author / 术语审计 B 方案 / OD-29 信息衰减轻量切片。
+<!-- psm:begin -->
+<!-- 指针:全量机器状态见 harness/state/state.json(人读见 harness/state/state.md)-->
+<!-- 自声明:生成于 2026-10-28T20:50:00+08:00 · 以 state.json 为准 · 围栏内禁手改(漂移即断言失败)-->
+- 当前状态:方法论双 canonical(v5/v7)+ 9 skill;project-state-machine 实现期进行中(P0 hooks 实测回退闭环 + P1 状态机自举 32 实体 + P2 四断言自测 10/10 已完成,P3 投影写入落地中);howtospeak 双波压测闭环(2026-10-18)——历史状态时间线见 harness/STATUS-LOG.md
+- 下一步:进行中 feature:project-state-machine(P3 投影写入 → P4 集成修订 → P5 skill 本体 + 家族 9→10 → P6 收口);并行:① 失忆测试(PROJECT-OVERVIEW 三问走三分钟导读档,结果回填 proj-overview DESIGN)② howtospeak W02 执行包(W02-Q3/Q4/Q5/Q8,见 TODO 🟣 块)③ W02-Q9 立项评估;其余待办:CONTRIBUTING / git author / 术语审计 B 方案 / OD-29 信息衰减轻量切片
+<!-- psm:end -->
 
 ## 已完成(2026-07-28 建仓)
 
```

## 人读性回归(AI 核对,P6 dogfood 时人复核)

- TODO 头部:元信息块(追踪文件说明 + 维护纪律两条)原样保留在围栏外;原第 5/6 行语义(当前状态 + 下一步 ①②③ + 其余待办)全量并入投影两行——信息不丢失;新增指针/自声明注释行不渲染,视觉与原头部等价。
- CLAUDE.md 状态节:「历史时间线」「下一步主线:见 TODO.md」两行人写行保留;「当前」过期行(09-27,9 skill 时代)由投影行接管——可读性不降,时效性升(顺带治 skill-audit 发现的状态节腐化模式)。
- 围栏内禁手改(断言①兜底);人更新走双通道:对话发起(正道)或手编 state.json(透明兜底,工具容忍并重排键序)。
