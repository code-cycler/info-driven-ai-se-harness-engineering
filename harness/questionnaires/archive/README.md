# 归档问卷索引(harness/questionnaires/archive/)

> 已处理问卷归档区,按 feature/主题子目录组织(HARNESS-RULES 第四节)。只移不删,文件名不变。
> 子目录化迁移:2026-08-08(doctor-harness 治理,用户裁决「存量不挪 → 允许整批迁移」)。
> **同步义务**:新归档子目录必须同步入本表(HARNESS-RULES 第十节⑤,2026-11-02 规则化——本表曾漂移 3 个月 + 份数漂移 3 行,索引修补 = destructive-update F072)。

## 子目录一览

按归档入库年代分组(分组行 = 软遗忘年代折叠形态,子目录本体不动;分组依据 = git 首现日,非问卷创作日):

| 子目录 | 内容 | 份数 |
|---|---|---|
| **—— 2026-08-08 建仓初期批(子目录化迁移日整批入库)——** | | |
| `methodology/` | methodology v2/v3 设计 + 三块拆分 + 哲学 v4 压测(W01+W02)+ 学科挂接压测 | 12 |
| `repo-design/` | repo 级设计(repo 级设计落地) | 6 |
| `skill-spec-revamp/` | design-Q skill 规格整理(方案 R + 骨架改造) | 7 |
| `doctor-harness/` | doctor-for-harness 设计套 + 压测 | 5 |
| `skills-harness-consistency/` | 方案 R 撤销 / skill 一致性 | 1 |
| `ai-autonomy/` | AI 双轨照 pilot 压测(OD-13) | 2 |
| `preaction-confirm/` | action-Q 立项压测 | 1 |
| `merge-grill-family/` | grill 家族合并压测(作废框架) | 1 |
| `harness-file-mgmt/` | harness 文件管理规格压测 | 1 |
| `_misc/` | confirm 散件(非单一 feature 归属的行动确认;含 skill-audit 修复批 w00/w01,2026-11-02 散件归位) | 19 |
| **—— 2026-08-10 至 2026-08-25 批 ——** | | |
| `philosophy-v5/` | philosophy_v5 design-Q(feature,vision/hld/lld)+设计压测 | 9 |
| `philosophy-v6/` | philosophy_v6 成稿压测 W01/W02(连续章节与双文件治理) | 2 |
| `philosophy-v7/` | philosophy_v7 成稿压测 W01/W02(治理主张、实践闭环与 skill 生态) | 2 |
| `designq-digital-levels/` | design-Q 数字层级制(LN 制)设计 + doctor-harness P2 拓展先行压测 | 5 |
| `governance-history-split/` | 治理历史分离(规则本体与治理历史分载,ADR-0024)设计压测 | 4 |
| `readme-revamp/` | README 优化 feature(对外第一印象重构)design-Q L0-vision W00 + grill-Q L0 压测 W01 | 2 |
| `i18n-support/` | 英文镜像体系(i18n,ADR-0025)设计压测 | 4 |
| **—— 2026-09-25 至 2026-09-26 批 ——** | | |
| `human-project-view/` | 人读项目掌控视图(proj-overview 前身深钻)压测 | 5 |
| `proj-overview-v2/` | proj-overview v2 规格深钻(认读第一入口/八段式)压测 | 4 |
| **—— 2026-10-18 至 2026-11-02 批(近期活跃)——** | | |
| `howtospeak/` | Winston《How to Speak》透镜压测 W01(表达/验证/介质)+ W02(可读性六学科透镜) | 2 |
| `project-state-machine/` | 项目状态机 feature design-Q 全链:L0 W00+W01(强制记录 / 遗忘推迟 / SE 术语)+ L1 W00+W01(八域契约 / 原语 / 漂移修复 / ADR-0027/0028)+ L2 W00(七阶段 DoD)+ grill W01 压测(R1–R9 回灌,单波收口) | 6 |
| `host-bootstrap/` | host-bootstrap feature design-Q 三层全链(L0 W00/W01 双模式 + L1 契约/矩阵三初态 + L2 四阶段 DoD)+ grill W01 压测(R1–R10) | 5 |
| `state-sqlite/` | state-sqlite feature design-Q L0(W00/W01 信任架构升格)+ L1 契约 + grill W01 压测(R1–R9) | 4 |
| `destructive-update/` | destructive-update feature design-Q 两层(L0 W00 三原则硬约束 + L1 W00 矩阵八类/断言⑥/六字段)+ grill W01 压测(R1–R8) | 3 |
| **—— 2026-11-04 至 2026-11-07 批 ——** | | |
| `decision-unburden/` | decision-unburden feature design-Q 两层(L0 W00/W01 + L1 W00 18/18 全采)+ grill W01 压测(R1–R10)(2026-11-07 顺补登记,此前漏登) | 4 |
| `external-benchmark/` | external-benchmark 调研改进批(轻量单层 delegate dogfood 首跑):L0 W00 + 影子卷(-shadow)+ retro W01(体检节首跑) | 3 |
| `global-agents-language/` | 全局 AGENTS.md 写作语言规范 feature(OD-32 触发②正式立项·全局侧,单层交付):L0 W00 18/18 全采 + 影子卷(一致率 8/13≈62%,3 条框架新论点采纳)+ grill W01 压测(全 10 题,粒度·质量信号·每次备份·层级阈值) | 3 |
| `questionnaire-readability/` | questionnaire-readability 问卷引擎可读性更新批(范式裁决落地·影子时序改并行硬时限·OD-14 正式回评·四方同步):L0 W00 5/5+7/7 全采 + 影子卷(一致率 75%,3 分歧全吸收,第三方案胜出)+ grill W01 压测(全 10 题,超时兜底·en 豁免·OD 检索·日落条款·60 字扫描) | 3 |
| **—— 2026-12 批 ——** | | |
| `cross-host-meta-methodology/` | 跨工具元方法四批次总改造(ADR-0033):L0(W00+W01 不预勾对照)+ L1(W00 改采影子 9/9+盲点 5/5)+ L2-batch1-2(W00 改采影子 9/9+盲点 5/5,10 条 feature)+ L2-batch3-4(W00 分段卡片+改采影子 7/7+盲点 3/3,3 条 feature)+ 五影子卷 + grill W01(2 份:batch1-2 8 题 R1–R8 + batch3-4 8 题 R1–R8) | 12 |
| `grill-questionnaire/` | grill-questionnaire 自压测问卷(`grill-own-design-w01.md`;2026-12 从 `skills/grill-questionnaire/docs/` 保史迁入) | 1 |
| `retro-questionnaire/` | retro-questionnaire 创建期三波问卷(`vision-w01`/`vision-w02`/`hld-w01`;2026-12 从 `skills/retro-questionnaire/docs/` 保史迁入) | 3 |
| `human-context-ergonomics/` | 人机双上下文分治与工作流人因减负 feature:`L0-vision W00/W01`(含影子) + `L1-contract W00`(吸收 9/10 红队修正、盲点 1–3 与 `B2` 提问波收口) + `W00-shadow` | 6 |

## 检索说明

- long-running 重建上下文时,按 feature/主题定位归档问卷(而非平铺 grep);
- 新归档按 feature/主题入对应子目录;无对应子目录 → 建新子目录或入 `_misc/`(非 feature 归属);**建子目录与入本表同一动作**(第十节⑤);
- 归档文件保持「只移不删」,文件名不变;份数以实际计数为准(脚本核对:`ls <子目录>/*.md | wc -l` vs 本表)。
