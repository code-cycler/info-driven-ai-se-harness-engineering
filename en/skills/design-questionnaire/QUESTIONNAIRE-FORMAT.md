---
lang: en
en-source: skills/design-questionnaire/QUESTIONNAIRE-FORMAT.md
zh-hash: 308e04c7b203
---

[中文](../../../skills/design-questionnaire/QUESTIONNAIRE-FORMAT.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

# Questionnaire Format Spec (design-questionnaire engine · reusable component)

> This file and [PROCESSING-RULES.md](./PROCESSING-RULES.md) together form the questionnaire engine. Later skills (e.g. retro-questionnaire) reuse these two files, swapping in their own skeleton templates.

## File conventions

- Active questionnaire directory: `harness/questionnaires/` (lazily created — built only when the first questionnaire is generated)
- Naming:
  - init mode: `<stage>-w<NN>.md` (stage ∈ LN layer names (`L0-vision` | `L1-contract` | `L2-build` | self-declared; legacy vision/hld/lld are aliases); NN increments from 00, **w00 = the independent preview wave**, w01+ are formal-question waves)
  - feature mode: `feature-<slug>-<stage>-w<NN>.md` (slug is the feature short name, kebab-case; w00 likewise the preview)
  - Same-wave over-cap splits into sub-waves: `<stage>-w<NN>a.md`, `<stage>-w<NN>b.md`
  - Shadow questionnaire (subagent second-opinion version, see the "Shadow questionnaire" section): `<main questionnaire filename minus .md>-shadow.md`, same wave number as the main questionnaire, archived with it
- Archiving: after processing, move into `harness/questionnaires/archive/`, filename unchanged; move only, never delete; **the shadow questionnaire archives in the same batch as the main one** (no information loss, never delete scratch files)

## frontmatter (mandatory)

```yaml
---
mode: init | feature
wave: 0             # 0 = independent preview wave; 1+ = formal-question wave
stage: L0-vision | L1-contract | L2-build | <self-declared layer name>  # design-Q LN naming; legacy vision/hld/lld are aliases
created: YYYY-MM-DD
status: pending | answered | processed | archived
---
```

status transitions: `pending` (generated, awaiting answers) → `answered` (user done, awaiting parsing) → `processed` (landed, awaiting archive) → `archived`.

Void branch: `pending`/`answered` → `superseded` (replaced by an extra-questionnaire path before being fully answered, voided) → archive per HARNESS-RULES.md section 4 (status → `archived` + void note appended at the tail; move only, never delete).

## Decision tiering and confidence labeling (four tiers, text labels first)

Every question/point is **tiered first, then formatted**; tier labels put **text first, symbols as an aid** (symbols alone are forbidden). Tiering criteria anchor on objective signals (the one-way-door list / the linked-file count), never on the AI's subjective "this one is easy" — to prevent the AI from self-labeling medium risk as low risk to enlarge the batch zone.

| Tier label | Criterion | Questionnaire shape |
|---|---|---|
| **high-risk·one-way-door** 🔴 | Hits the one-way-door list (full enumeration: **release / deletion / spending / desensitization / canonical revision / skill-family add-remove**) | Never pre-ticked, never in the batch zone; forced explicit human tick in W00; default lean must carry one line of reasoning (rule 13) |
| **medium-risk·broad-impact** 🟡 | Cross-file linkage ≥5 places | Tick item-by-item in the W00 main list; pre-ticking unrestricted; default lean recommended to carry reasoning |
| **low-risk·two-way-door** 🟢 | Two-way reversible and linkage <5 places | May enter the W00 "low-risk batch zone" (see the template in the "file structure" section) |
| **pure-execution** ⚪ | No judgment needed (direct application of format conventions / established mappings) | Same as above; first choice for the batch zone |

- Criteria: **① hits the one-way-door list → high risk; ② cross-file linkage ≥5 places → medium risk; remaining two-way doors → low risk; no judgment needed → pure execution**.
- **Mis-tiering defense**: same-category tier misjudgments accumulating ≥2 times → that category is forcibly raised to medium risk, **no demotion**. The misjudgment criterion anchors on **explicit human behavior** (not AI self-assessment): ① a batch-zone picked-out item, after W01 deep probing, ends with the **human choosing a non-default**, or ② a W00 blank item ends with the **human ruling against the default** — either one counts as 1; cross-wave aggregation goes through the retro "quality signals" section.
- **Confidence labeling**: inline `〔confidence: high/medium/low〕` after a default lean / ★recommendation — **high** = directly supported by an existing ruling/precedent; **medium** = well-reasoned with no counterexample; **low** = speculative elements / unverified assumptions. **High-impact points (high-risk·one-way-door / medium-risk·broad-impact) must be labeled**; the low-risk batch zone may omit. Tiering and confidence are mutually independent: tiering = the consequence dimension, confidence = the judgment-grip dimension.

## File structure

**Self-contained questionnaire principle** (2026-11-20 questionnaire-readability batch): when a questionnaire cites any in-repo identifier — OD / ADR / pending item / dimension — its header must carry a "glossary quick-reference" section: one plain-language sentence per identifier, saying what it is and how it relates to this question; the table collects only the identifiers actually cited in this questionnaire, preventing bloat into a glossary copy. Question-setter's obligation: whatever background is needed to answer goes into the quick-reference table or the question stem itself — never require the reader to open other files — **one interaction, one file**.

Each stage = **W00 (preview, an independent questionnaire) + W01+ (formal-question waves)**, two file kinds, **delivered separately and strictly sequenced**: formal-question waves from W01 on are generated **only after W00 is delivered → answered → processed** (the old "post-W00 append-zone placeholder" mechanism is abolished — deep-probe questions are directly numbered as Q items).

### W00 · preview questionnaire template (`<stage>-w00.md`)

```markdown
---
mode: init
wave: 0
stage: L0-vision | L1-contract | L2-build | <self-declared layer name>  # design-Q LN naming; legacy vision/hld/lld are aliases
created: YYYY-MM-DD
status: pending
---

# Questionnaire <stage> W00 · Preview (decision defaults, fast yes/no answering)

> **This wave is the preview pre-answer layer** (independent wave 0): decision points where the AI has a clear default lean are listed one per line; the human only makes fast yes/no calls (high-risk·one-way-door + medium-risk·broad-impact points) or one package confirmation (low-risk batch zone).
>
> **Answering rules**:
> - **Pre-ticking on by default**: main-list points and the batch-zone package check default `[x]` (tick = adopt the default); saying "**no pre-tick**" at skill start turns it off entirely (all `[ ]`, answered item-by-item by the human)
> - Main-list points: untick (blank) = not adopted → the point moves into W01 for separate interrogation (options probed deeply)
> - Batch-zone points: no per-item checkboxes, one package confirmation per section; individual objections → write a pick-out line under the confirmation line (see that section)
> - **One-way-door points (high-risk·one-way-door; list in the "decision tiering" section) are never pre-ticked**; forced explicit per-item human confirmation
> - This wave **uses no 🤔** (binary yes/no, no middle state); truly undecidable → just untick, deep-probed in W01
> - If "broadly agree but change one or two spots" → untick and give the custom value in the W01 deep-probe question
>
> Default sources noted in 〔〕; high-impact points (high-risk·one-way-door/medium-risk·broad-impact) must carry 〔confidence: high/medium/low〕 after the default lean. Pre-tick switch (OD-14 revision: flipped to on-by-default by decision-unburden): default ordering preserved; one-way-door exemption + pre-tick safeguards as double insurance.

## Decision-default list (high-risk·one-way-door + medium-risk·broad-impact points)

- [x] **1 <medium-risk·broad-impact decision point>**〔confidence: medium〕: <AI default lean> 〔source〕
- [ ] **2 <high-risk·one-way-door decision point>**〔confidence: high〕: <AI default lean>——<one line of reasoning: why this default, any length> 〔source〕(rule 13 reasoning tiering; one-way doors never pre-ticked, require explicit tick)
……

## Low-risk batch zone (low-risk·two-way-door 🟢 + pure-execution ⚪)

> Batch points carry **no checkboxes** (numbering + decision point + default + source); one package-confirmation line at the section tail; high-impact points are barred from this zone (admission tiering per the "decision tiering" section).

- **B1 <decision point>**: <AI default lean> 〔source〕
- **B2 <decision point>**: <AI default lean> 〔source〕
……

- [x] Adopt all the above defaults as a package

Pick out (optional, one per line; picked items deep-probed in W01, the rest land with the package):
pick out: #B2 <one-line reason>

## Supplementary declarations

<anything you want to add… leave blank if none. Read mandatorily at processing>
```

### W01+ · formal-question questionnaire template (from `<stage>-w01.md`)

```markdown
---
mode: init | feature
wave: 1
stage: L0-vision | L1-contract | L2-build | <self-declared layer name>  # design-Q LN naming; legacy vision/hld/lld are aliases
created: YYYY-MM-DD
status: pending
---

# Questionnaire <stage> W<NN> · <one-sentence theme>

> **Relation to W00**: this wave is generated after W00 is delivered → answered → processed (sequencing in the "file structure" section). Formal questions = deeper probes of W00's **blank (unadopted)** points + picked-out batch-zone items + mandatory open-ended skeleton items (multi-choice/directional, unsuited to W00's yes/no), numbered directly as Q items.

> **Filling rules**:
> 1. Tick `[x]` per question; single-choice by default; questions marked "(multi)" allow multiple ticks, option count unlimited
> 2. ★ = recommended option, with reasoning; **pre-ticking on by default** (say "no pre-tick" to turn it off entirely; see rule 13); **one-way-door questions are never pre-ticked** (see rule 16)
> 3. The 🤔 at each question's end is the escape hatch: ticked = I can't decide → the agent runs the de-risking protocol, never re-asks
> 4. No option fits → write freely after ✍️ custom
> 5. Items marked "condition: Qn chose X" are inline shallow branches; skip directly if the condition is unmet
> 6. Option ordering = non-recommended first → escape hatch second-to-last → recommendation last (rule 14)

## Q1. <question text>   [landing: <target document#section>]

<optional: question basis — facts/contradictions/blind spots found in exploration, one or two lines, with sources>

- [ ] A. <option>  —— <cost/risk>
- [ ] B. <option>  —— <positioning/pros-cons>
- [ ] 🤔 I can't decide → defer / de-risk
- [x] C. <option>  ★recommended —— <reasoning>〔confidence: medium〕(pre-ticking on by default; one-way-door questions never pre-ticked; high-impact questions must carry a confidence label)
- ✍️ custom: __________

### Q1.1 (condition: Q1 chose B) <shallow-branch sub-question>   [landing: <target document#section>]

- [ ] ……
- [ ] 🤔 I can't decide → defer / de-risk
- ✍️ custom: __________

---

## Supplementary declarations

<anything you want to add: new requirements, format feedback, scope adjustments, risks thought up on the spot… leave blank if none. Read mandatorily at processing>
```

## Shadow questionnaire (second-opinion answering, decision-unburden F078)

Every wave has **two readers**: the human reads the main questionnaire (current format unchanged); a subagent reads the de-biased shadow version — the shadow's role = **independent second opinion** (not a human simulation); iron rule 1 is untouched, the final choice always stays with the human (the human adjudicates disagreements).

- **Generation**: **parallel + hard deadline** with main-questionnaire delivery (2026-11-20 questionnaire-readability A4 sequencing revision: the main questionnaire is delivered to the human immediately, marked "shadow in progress"; shadow generation and the spawn start in the background; the diff's hard deadline = it must arrive before the pre-landing confirmation point — see PROCESSING's "diff determination" section); covers all waves (both W00 and W01+); filename `<main-name>-shadow.md`.
- **De-biasing two-layer definition (stress-test R6)**:
  - **Structural leaning must be removed**: ★ recommendation / recommendation reasoning / recommendation-last ordering (rule 14) — options ordered by **semantic natural order**;
  - **Informational material is kept**: option pros/cons notes / question-basis facts — absolute neutrality is unachievable; the operable form = removing structural anchoring + explicitly informing the shadow of the material's nature (instruction text in SKILL).
- **Two wave shapes**:
  - W01+ shadow: keeps question text + options (natural order, with pros/cons notes) + question basis + ✍️ free-write line; drops the 🤔 escape hatch (de-risking is meaningless for the shadow — a stance is required);
  - W00 shadow: the decision-default list's **main list and batch-zone points both hide the default-lean column**, keeping only decision point + source; the shadow independently gives a stance per point (lean value + one-line reasoning).
- **Answering**: spawn an independent subagent (zero main-session context); instruction text in SKILL §2 "Shadow generation and spawn"; creative answers allowed (multi-select / synthesize the best of multiple options / free-write).
- **Diff presentation**: shadow answers are compared with the main agent's stance; the disagreement list is appended to the **main questionnaire's tail** in a "shadow disagreements" section (format in PROCESSING-RULES.md); the human reads it **before** processing each wave.

## Rule details

1. **Option count unlimited**, but every option must carry one line of positioning, pros/cons, or cost — never a bare noun.
2. **★recommendation**: when the agent has a clear lean, mark exactly one (only one), with mandatory reasoning; no lean → mark none, never force one. High-impact questions (high-risk·one-way-door / medium-risk·broad-impact) **must** carry 〔confidence: high/medium/low〕 after the ★recommendation and the default lean (definition in the "decision tiering and confidence labeling" section).
3. **🤔 escape hatch**: **mandatory on every W01+ formal question**, fixed at the end of options and before ✍️ custom. **W00 preview uses no 🤔** (binary yes/no, no middle state). In verbal quick-answers, "don't know / not sure / you decide / defer / up to you" counts as ticking the escape hatch.
4. **✍️ custom**: mandatory on every W01+ question, immediately **after all options (including ★recommendation) and fixed as the question's last slot** — when the recommended option sits last per rule 14, "right after 🤔" would leave the ✍️ line structurally skipped by being separated off (grill-Q first-principles W01 once missed it on all 10 questions, caught back only by grep self-check). Verbal quick-answer custom content is transcribed verbatim onto that line, unpolished, unsummarized. **Post-generation self-check**: on W01+ formal questions the count of 🤔 escape hatches must equal the count of ✍️ custom lines — `grep -c '🤔 I can't decide'` and `grep -c '✍️ custom: ____'` should be equal; if not, the questionnaire is incomplete — complete it before delivery (dogfood lesson: the ✍️ custom line was twice omitted).
5. **Inline shallow branches limited to 1 level** (`Qn.m` allowed, `Qn.m.k` forbidden); deeper branches are not unfolded in this questionnaire but recorded in the processing report's "next-wave candidates".
6. **[landing:] hint**: mandatory on every W01+ question; values in PROCESSING-RULES.md's landing map. A mis-tagged landing at generation time may be corrected at processing, but must be stated in the processing report.
7. **Question basis**: any question arising from exploration findings (code contradictions, term conflicts, new branches from last round's answers) must note its basis and source under the question text, so the user can judge why the question exists.
8. **Question volume**: formal-question waves capped at 10 per wave; uncovered skeleton items take priority over dynamic blind spots; overflow splits into sub-waves. **W00 preview is exempt** (10–25 points recommended).
9. **Multi-choice mark**: single-choice by default; questions where multiple answers can genuinely hold simultaneously are marked "(multi)" at the question text's tail.
10. **Markdown layout**: numeric ranges use en dash (`–`); half-width `~` forbidden for ranges; follow the global layout conventions.
11. **Security**: keys, real private data, and unpublished trade secrets are forbidden in questionnaires (methodology §8.8); questions involving security-critical designs are flagged "requires line-by-line human review" in the question basis.
12. **Supplementary-declaration zone**: both W00 and W01+ end with a fixed "supplementary declarations" free-write zone. Read mandatorily when processing; content is handled by type: new requirements → next wave or spec revision; answer addenda → landed per the map; format feedback → revise this spec. All dispositions go into the processing report.
13. **preview (independent W00 per stage)**: each stage first generates an independent `<stage>-w00.md` (preview questionnaire), **never in the same file as W01**. One point per line = decision point + AI default lean + source; **high-stakes / one-way-door points** carry **one line of reasoning** after the default lean (why this default — one sentence, any length; L2 decision-basis retention is tiered per philosophy's "degree (elastic boundary)" — mandatory for critical/one-way-door, light for low stakes). Points are tier-labeled per the "decision tiering" section into two zones: the **main list** (high-risk·one-way-door + medium-risk·broad-impact points, ticked item-by-item) + the **low-risk batch zone** (low-risk·two-way-door + pure-execution points, one package check + pick-out channel, format per the W00 template); high-impact points must carry a confidence label after the default lean. 10–25 points recommended, covering the skeleton's mandatory items on which the AI has a clear lean. Whether each item is **pre-ticked is decided by the pre-tick switch (on by default)**: pre-ticked `[x]` by default (tick = adopt the default and land on it; the batch zone is a package check defaulting `[x]`); only when the user says "no pre-tick" at skill start is it turned off entirely (all `[ ]`, answered item-by-item by the human); **one-way-door points are never pre-ticked**, forced explicit human ticks; **untick (blank) = not adopted** (moves into W01 for probing; batch zone un-ticked as a package = the whole zone unadopted — parsing in PROCESSING-RULES.md). **W00 uses no 🤔** (binary yes/no); the supplementary-declaration field at the bottom is kept. W01 formal questions = deeper probes of W00's unticked (unadopted) points + batch-zone picked-out items + mandatory open-ended skeleton items unsuited to yes/no; mandatory items already tick-adopted in W00 are not re-asked, with the processing report noting the source = W00 pre-answer / batch zone.
14. **Option-level ordering (default behavior)**: each question's option order = **non-recommended options first → 🤔 escape hatch second-to-last → ★recommended option last** (exploiting linear reading: the recommendation is the "answer" the user reaches only at the end). ★recommendation still marked exactly one, with reasoning; ordering independent of the pre-tick switch.
15. **Question-level ordering (OD-14 pilot)**: "missing information / cannot field-test" questions go to the **very front** of the questionnaire — exposing information gaps earliest, handled while the user is freshest. "Cannot field-test" criteria (user-defined): ① the agent's capability (tools / scripts / bash commands) yields no results when field-tested; ② field-testing yields no valid conclusion. Whether the criteria hold is judged **at generation time** and labeled (not runtime classification); while the question goes first, its basis must note "not field-tested / no conclusion" and the field-test attempts already made.
16. **One-way-door question exemption**: questions involving **release / deletion / spending / desensitization** and other irreversible consequences (full enumeration in the one-way-door list of the "decision tiering" section) are **never pre-ticked** (pre-tick switch on or off alike), forcing per-item explicit human answers; at processing, non-default states are re-checked item-by-item (safeguards in PROCESSING-RULES.md "pre-tick safeguard").
17. **Three question-writing style rules** (2026-11-20 questionnaire-readability batch, aligned with the global-agents-language batch's new section): ① human-facing sentences carry a soft cap of 60 characters, one assertion per sentence; ② project terms / abbreviations must get a plain-language parenthetical on first appearance, or enter the header glossary quick-reference; ③ internal identifiers (OD-xx / F0xx class) at most 2 per sentence, limited to question stems and option prose, exempt in structural annotation lines. The numbers are calibration starting points — roll back on collateral damage. **Companion execution clause: after setting questions, the AI self-checks against the three rules once and fixes anything failing before delivery** (joining rule 4's grep self-check as the post-questioning self-check tradition).
