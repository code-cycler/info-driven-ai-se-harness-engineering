---
lang: en
en-source: skills/design-questionnaire/QUESTIONNAIRE-FORMAT.md
zh-hash: f6729044b61f
---

[中文](../../../skills/design-questionnaire/QUESTIONNAIRE-FORMAT.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

# Questionnaire Format Spec (design-questionnaire engine · reusable component)

> This file and [PROCESSING-RULES.md](./PROCESSING-RULES.md) together form the questionnaire engine. Later skills (e.g., `retro-questionnaire`) reuse both files, swapping only their skeleton templates.

## File conventions

- Active queue: `harness/questionnaires/` (lazily created on first questionnaire)
- Naming:
  - `init` mode: `<stage>-w<NN>.md` (`stage` ∈ `LN` layer names: `L0-vision` | `L1-contract` | `L2-build` | custom; legacy `vision/hld/lld` aliases accepted; `w00` = standalone preview wave, `w01+` = formal waves)
  - `feature` mode: `feature-<slug>-<stage>-w<NN>.md` (`kebab-case` slug; `w00` = preview)
  - Over-cap splits: `<stage>-w<NN>a.md`, `<stage>-w<NN>b.md`
  - Shadow copy: `<main-stem>-shadow.md`, same wave number, archived with main copy
- Archiving: move to `harness/questionnaires/archive/` keeping filename intact (move only, never delete; **archive shadow in same batch**).

## frontmatter (mandatory)

```yaml
---
mode: init | feature
wave: 0             # 0 = preview wave; 1+ = formal wave
stage: L0-vision | L1-contract | L2-build | <custom>  # LN naming; vision/hld/lld legacy aliases
created: YYYY-MM-DD
status: pending | answered | processed | archived
---
```

Lifecycle: `pending` → `answered` → `processed` → `archived`. Superseded path: `pending`/`answered` → `superseded` → move to archive per `HARNESS-RULES.md` §4 (`status: archived` + bottom superseded note).

## Decision tiering & confidence labels (four text labels)

Classify every item **before formatting**, placing **text labels before symbols** anchored to objective cues (one-way-door list / cross-file count), never AI guesswork:

| Tier label | Criterion | Format |
|---|---|---|
| **高风险·单向门** 🔴 | Hits one-way-door list (**publish / delete / spend / desensitize / canonical revision / skill-family change**) | Never pre-ticked, never batched; explicit W00 tick; 1-line reasoning required (Rule 13) |
| **中风险·广影响** 🟡 | Cross-file impact ≥5 places | Main W00 list itemized; pre-tick permitted; reasoning recommended |
| **低风险·双向门** 🟢 | Two-way reversible & <5 files impacted | Eligible for W00 "low-risk batch zone" |
| **纯执行** ⚪ | Zero judgment required (fixed format / deterministic map) | Same, preferred in batch zone |

- **Escalation guard**: ≥2 cumulative tiering misjudgments in the same class (human rejects batch pick-out after W01, or reverses W00 blank item vs AI default) permanently promotes that class to medium-risk.
- **Confidence**: inline `〔置信:高/中/低〕` after defaults/★recommendations (**High** = precedent/decision backed; **Medium** = reasoned with no counterexample; **Low** = speculative/unverified). Mandatory on high/medium-impact items; optional in batch zone.

## File structure

**Self-contained questionnaire principle**: any OD / ADR / backlog / dimension code referenced MUST appear in a header "Terminology Quick-Ref" table with 1-sentence plain explanations covering only codes cited in this file — **one interaction reads only one file**.

Each stage uses **W00 (`preview`, standalone) + W01+ (formal waves)** separated strictly in sequence: W01 generates ONLY after W00 is delivered, answered, and processed.

### W00 · preview template (`<stage>-w00.md`)

```markdown
---
mode: init
wave: 0
stage: L0-vision | L1-contract | L2-build | <自声明层名>
created: YYYY-MM-DD
status: pending
---

# 问卷 <stage> W00 · Preview(决策默认值 yes/no 速答)

> **本波是 preview 预答层**(独立 wave 0):把 AI 有明确默认倾向的决策点逐条列出,人只做 yes/no 速答(高风险·单向门 + 中风险·广影响要点)或整包确认(低风险批量区)。
>
> **作答规则**:
> - **预勾默认开**:主清单要点与批量区整包勾默认 `[x]`(勾 = 采纳默认);你启动本 skill 时说「**不预勾**」可整体关闭(全部 `[ ]`,人逐条作答)
> - 主清单要点:取消勾选(留空)= 不采纳 → 该要点转入 W01 单独拷问(出选项深究)
> - 批量区要点:无逐条勾选框,整节一个确认勾;个别有异议 → 在确认行下写挑出行(见该节)
> - **单向门要点(高风险·单向门,清单见「决策分级」节)永不预勾**,强制人逐条显式勾选确认
> - 本波**不用 🤔**(yes/no 二选一,无中间态);真定不了 → 取消勾选即可,转 W01 深究
> - 若"大体同意但要改一两处" → 取消勾选,转 W01 时在深究题里给自定义值
>
> 默认来源标注于〔〕;高影响要点(高风险·单向门/中风险·广影响)默认倾向后必标〔置信:高/中/低〕。预勾开关(OD-14 修订:decision-unburden 翻转为默认开):排序保留默认;单向门豁免 + 预勾设防为双保险。

## 决策默认值清单(高风险·单向门 + 中风险·广影响要点)

- [x] **1 <中风险·广影响决策点>**〔置信:中〕:<AI 默认倾向> 〔来源〕
- [ ] **2 <高风险·单向门决策点>**〔置信:高〕:<AI 默认倾向>——<一句推理:为什么此默认,不限字数> 〔来源〕(规则 13 留痕分级;单向门永不预勾,须显式勾选)
……

## 低风险批量区(低风险·双向门 🟢 + 纯执行 ⚪)

> 批量要点**无勾选框**(编号 + 决策点 + 默认 + 来源),节尾一行整包确认勾;高影响要点禁入本区(准入分级见「决策分级」节)。

- **B1 <决策点>**:<AI 默认倾向> 〔来源〕
- **B2 <决策点>**:<AI 默认倾向> 〔来源〕
……

- [x] 整包采纳上述全部默认

挑出(可选,一行一条;挑出项转 W01 深究,其余随整包落盘):
挑出:#B2 <一句理由>

## 补充声明

<任何想补充的话……没有就留空。agent 处理时必读>
```

### W01+ · formal template (`<stage>-w01.md`+)

```markdown
---
mode: init | feature
wave: 1
stage: L0-vision | L1-contract | L2-build | <自声明层名>
created: YYYY-MM-DD
status: pending
---

# 问卷 <stage> W<NN> · <一句话主题>

> **与 W00 的关系**:本波生成于 W00 交付→作答→处理之后(时序见「文件结构」节)。正式题 = W00 中**留空(不采纳)**要点的深究 + 开放型骨架必答项(多选/方向型,不适合 W00 的 yes/no),直接编入 Q 编号。
>
> **填写规则**:
> 1. 每题勾选 `[x]`;默认单选,标「(多选)」可勾多个,选项数不限
> 2. ★ = 推荐选项,附推荐理由;**预勾默认开**(你说「不预勾」可整体关闭;见规则 13);**单向门题永不预勾**(见规则 16)
> 3. 每题末尾 🤔 是逃生舱:勾了 = 我定不了 → agent 走降风险协议,绝不重问
> 4. 选项都不合适 → 在 ✍️ 自定义 后自由书写
> 5. 标「条件:Qn 选 X 才答」的是内联浅分支,条件不满足直接跳过
> 6. 选项排序 = 非推荐在前 → 逃生舱倒数第二 → 推荐最后(规则 14)

## Q1. <问题文本>   [落盘: <目标文档#章节>]

<可选:出题依据——探索发现的事实/矛盾/盲点,一两行,附出处>

- [ ] A. <选项>  —— <代价/风险>
- [ ] B. <选项>  —— <定位/利弊>
- [ ] 🤔 我定不了 → 推迟/降风险
- [x] C. <选项>  ★推荐 —— <理由>〔置信:中〕(预勾默认开;单向门题永不预勾;高影响题必标置信度)
- ✍️ 自定义: __________

### Q1.1 (条件: Q1 选 B 才答) <浅分支子问题>   [落盘: <目标文档#章节>]

- [ ] ……
- [ ] 🤔 我定不了 → 推迟/降风险
- ✍️ 自定义: __________

---

## 补充声明

<任何想补充的话:新需求、格式反馈、范围调整、临时想到的风险……没有就留空。agent 处理时必读>
```

## Shadow questionnaire (second-opinion responder)

Dual readers per wave: human reads the standard questionnaire; an independent read-only subagent (or isolated main-session pass when unavailable) answers the de-biased `<main>-shadow.md` copy as an **independent second opinion** (human keeps final authority).

- **Timing = parallel + hard deadline**: deliver main questionnaire immediately ("shadow in progress"), launch de-biased shadow generation + reply concurrently in the background (default off in `lightweight` tier); hard deadline before pre-landing confirmation — if timed out at 10 min, run 1 synchronous retry and on second failure mark "shadow absent" to proceed without blocking ([PROCESSING-RULES.md](./PROCESSING-RULES.md)).
- **Two-layer de-biasing definition**:
  - **Strip structural cues**: omit ★, recommendation rationale, and recommendation-last ordering (list options in natural semantic order);
  - **Keep informational material**: preserve option tradeoff notes and question grounds (the subagent prompt explicitly warns that grounds reflect the questioner's framing and may be challenged).
- **Wave shapes**:
  - `W01+` shadow: question + natural-order options with notes + grounds + `✍️` custom box (omit 🤔 escape hatch so shadow commits a stance);
  - `W00` shadow: **hide AI default-leaning column** across both main list and batch zone, keeping only decision point + source.
- **Reply**: dispatched subagent may multi-select, synthesize options, or write freely.
- **Diff & tail incremental UX**: append divergence table + un-ticked `[ ]` **Incremental Adoption Zone** (`- [ ] 改采影子 #<N>` / `- [ ] 转下波 #<N>`) and **Overall Missed Blind Spots** (`- [ ] 盲点 <N> 纳入处理:...`) at the main questionnaire tail; resolution & late-arrival rules live in `PROCESSING-RULES.md`.

## Detailed rules (1–17)

1. Every option states a brief positioning, tradeoff, or cost (no bare labels).
2. At most one ★recommendation per question with rationale (omit if none); high-impact defaults/★ require `〔置信:高/中/低〕`.
3. `🤔` is mandatory on every `W01+` question (second-to-last before `✍️`); omitted in `W00` previews.
4. `✍️` is always last on `W01+` questions; transcribe verbal custom text verbatim; self-check equal `grep -c` counts for `🤔` and `✍️` before delivery.
5. Shallow inline branching max 1 level (`Qn.m`, never `Qn.m.k`).
6. `[落盘:]` hint required on every `W01+` item.
7. State discovery basis/sources below the question stem when prompted by exploration conflicts.
8. Max 10 formal questions per wave (`W00` recommended 10–25 points); prioritize uncovered skeleton items over blind spots.
9. Mark multi-select explicitly (`(多选)`); default single-select.
10. Markdown ranges use en dash (`–`), never half-width `~`.
11. No secrets, private data, or confidential internals; mark security-critical items "requires human line-by-line review".
12. Keep bottom "supplementary declarations" box on both W00 and W01+; always read and report disposition.
13. W00 standalone preview precedes W01; high-stakes / one-way items carry 1-line default rationale + confidence; defaults pre-tick `[x]` (batch zone whole-package `[x]`) unless disabled via「不预勾」; one-way doors never pre-tick.
14. Option ordering: non-recommended → `🤔` → `★recommended` (always active regardless of pre-tick switch).
15. Question-level ordering: place "missing info / empirically unverifiable" questions **at the very front** while user attention is highest.
16. One-way-door items (publish / delete / spend / desensitize / canonical / skill-family) never pre-tick under any switch state.
17. Three writing-style rules (self-checked before delivery, aided by `audit-check`'s advisory 60-char active-questionnaire scan): 60-char soft sentence limit applies only to **Chinese prose paragraphs** (one claim per sentence; table cells, list items, code comments, and `en/` mirrors exempt from the char cap, without over-splitting cohesive tables/enums); explain project jargon/abbreviations on first appearance or in header table; ≤2 internal IDs (`OD-xx` / `F0xx`) per sentence in stems/options (`Source` table columns exempt; reasoning/default columns still count).
