---
lang: en
en-source: skills/design-questionnaire/PROCESSING-RULES.md
zh-hash: d77bf149a6e3
---

[中文](../../../skills/design-questionnaire/PROCESSING-RULES.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

# Parsing and Landing Rules (design-questionnaire engine · reusable component)

> This file and [QUESTIONNAIRE-FORMAT.md](./QUESTIONNAIRE-FORMAT.md) together form the questionnaire engine. Later skills (e.g. retro-questionnaire) reuse these two files, swapping in their own skeleton templates.

## Pre-revision check (OD-8 execution step)

Before modifying this file or QUESTIONNAIRE-FORMAT.md, you must first compare the corresponding sections of the other three copies (the same-named engine files of design-Q / grill-Q / retro-Q / action-Q): if the difference is a revision that should be synced → sync all four; if it is an intentional fork of this skill → declare it in this skill's DESIGN.md and FORK-NOTES.md. One of the two, with a record left; silent unilateral modification is not allowed.

## Parsing

After the user announces "done answering":

1. Questionnaire status: `pending` → `answered`.
2. Read tick states and custom text per question, handling anomalies per the table below.
3. Read the "supplementary declarations" zone (mandatory); handle content by type: new requirements → next wave or spec revision; answer addenda → landed per the map; format feedback → revise QUESTIONNAIRE-FORMAT.md. All dispositions go into the processing report.

| Anomaly | Handling |
|---|---|
| Multiple ticks on a single-choice question | Record the conflict, don't guess; list in the processing report, clarify in the next wave (labeled "last-wave conflict") |
| Skeleton mandatory question unticked with no custom text | Listed in the processing report's "unanswered" zone; re-issued next wave (labeled "last-wave unanswered") |
| Non-mandatory question unanswered | Treated as skipped; recorded; not re-issued |
| Conditional sub-question answered though condition unmet | Ignore that answer; recorded in the processing report |
| Custom text ambiguous or opening a new branch | Follow up in the next wave (source noted) |
| "Don't know / not sure / you decide / defer / up to you" in verbal quick-answers | Counts as ticking the 🤔 escape hatch; run the de-risking protocol |
| ✍️ custom line with textual content | The text prevails (having content = tick semantics; tick state is auxiliary); no text = unanswered, handled as unanswered (2026-11-20 questionnaire-readability batch) |
| Tick state conflicting with the supplementary statement / custom text | The statement / text prevails; a "can't understand" statement → re-present in plain language (adjusting the question form if needed, e.g. tables to paragraphs) before landing — never land directly (2026-11-20 questionnaire-readability batch) |

**Whitelist-package confirmation parsing (when the delegate interface triggers)**: whole-package confirmation → in-whitelist decisions land at the listed values (landing target = the corresponding layer document / the regular map; additionally list a "whitelist auto-decision list" in the processing report + append per-case to `delegation-log.md`); per-item pick-outs → picked items become formal questions for probing, the rest land at the values; whole-package rejection → all become formal questions, no auto-decisions this wave. Pick-out / rejection facts go into delegation-log (leaving a "human retraction" trace).

**preview parsing (per-layer W00)**: pre-ticking **on by default**: keeping the pre-tick `[x]` = adopt the default → land per the AI's default lean, with the processing report noting per item "source = W00 pre-answer"; untick (blank) = not adopted → moves into W01 as formal questions probed one-by-one (into the next wave if this wave's W01 is short); **one-way-door points require explicit human ticks; non-default states are re-checked item-by-item at processing**; keeping all W00 pre-ticks (full adoption) is legal — the processing report still lists the pre-answer list (and counts into the untick rate, see "pre-tick safeguard"); when a W00 pre-answer conflicts with a W01 formal-question answer, W01 prevails and the conflict is recorded in the processing report. When the user says "no pre-tick" at skill start: all `[ ]`, answered item-by-item by the human; no untick-rate concept.

**Low-risk batch-zone parsing (per-layer W00)**: package check "adopt all as a package" + no pick-out lines → the whole batch zone lands at the defaults, with the processing report noting per item "**source = batch zone**"; package check + pick-out lines → picked items (e.g. `pick out: #B2`) move to W01 for probing, the rest land at the defaults, and pick-out facts count into the batch-zone pick-out rate (see "pre-tick safeguard"); **package check left blank = the whole zone unadopted → the entire batch zone moves to W01** (consistent with the main list's blank semantics); a pick-out line referencing a nonexistent number = anomaly, recorded in the processing report, that item treated as unanswered. Batch-zone point admission = low-risk·two-way-door + pure-execution (criteria in FORMAT's "decision tiering" section); a high-risk·one-way-door point misplaced into the zone is reverted under one-way-door protection (moved to the main list, forced explicit tick) and counts as 1 misjudgment per the mis-tiering criterion.

**Shadow questionnaire and diff determination (decision-unburden F078, all waves W00 and W01+; sequencing revised 2026-11-20 by questionnaire-readability A4 to parallel + hard deadline)**: the main questionnaire is delivered to the human immediately upon generation (marked "shadow in progress"); shadow-version generation and the spawn of an independent subagent to answer start in the background at the same time (instructions and de-biasing spec in FORMAT's "Shadow questionnaire" section and SKILL §2); **diff determination = substantive-stance comparison** — the shadow's stance **differs** from the main agent's default/recommendation, or the shadow raises a **new argument not listed** in the main questionnaire = disagreement (wording differences are not disagreements); the disagreement list is appended to the main questionnaire's tail in a "shadow disagreements" section, with a **hard deadline = it must arrive before the pre-landing confirmation point (after the processing report is out, before the human confirms landing)** — if the human has answered but the diff hasn't arrived, wait for the human to read it before landing; if still late, list it as a "pre-landing review item" without forcing re-answers (the shadow's stance never overwrites the human's answers — it stays only as a second-opinion trace). "Shadow disagreements" section format:

```markdown
## Shadow disagreements (second-opinion diff, human reads first, answers after)

| question/point | shadow stance | main agent default/recommendation | one-line difference note |
|---|---|---|---|
| Q1 | B + reasoning | C ★recommended | shadow questions C's cost assumption |
```

Agreement/disagreement rates are recorded per wave in the processing report's "quality signals" line, feeding the OD-14/OD-13 data path (re-evaluated after the two-feature pilot).

## Landing map

All landings **execute immediately upon this wave's processing**, never batched. Lazily create target files that don't exist; naming follows the project's existing conventions (e.g. the `_vN` versioning rules).

| Answer type | Landing target |
|---|---|
| L0-vision layer questions (legacy name vision, alias) | `harness/design/<feature>/`'s `L0-<feature>.md` |
| L1-contract layer questions (legacy hld, alias) | `harness/design/<feature>/`'s `L1-<feature>.md` |
| L2-build layer questions (legacy lld, alias) | `harness/design/<feature>/`'s `L2-<feature>.md` |
| Self-declared-layer (L1+ any) questions | `harness/design/<feature>/`'s `L<N>-<feature>.md` (naming per STAGE-SKELETONS general rules) |
| Term-definition type | CONTEXT.md (project-inherent, path fixed; pure glossary — no decisions or implementation details) |
| Decisions meeting the ADR three conditions | `harness/adr/NNNN-<slug>.md` (numbering continues from existing) |
| 🤔 escape hatch (one-way door) | OPEN-DECISIONS.md (attribution per HARNESS-RULES.md section 6) |
| 🤔 escape hatch (two-way door) | Adopt the ★recommended option **and note it in OD** (marked "two-way door / adopted recommendation X / provisional" + revisit trigger). Adopting the recommendation still leaves a trace; no more "not into OD" (no-information-loss takes priority) |
| Action items (processing report / retro outputs) | `<project root>/TODO.md` (project-inherent, path fixed; problem → action → verification timing; lazily created) |

The legacy trio naming (VISION/HLD/LLD) is **legacy-file-exempt only**; new artifacts always use LN naming.

ADR three conditions (all required, else don't write): hard to reverse + confusing without context + genuinely weighed alternatives.

## De-risking protocol (on escape-hatch trigger)

1. **Judge reversibility**: two-way door (naming, internal structure, defaults, config) → adopt the ★recommended option, **noting it in OD at the same time** (recording "adopted recommendation + two-way door + revisit trigger"), telling the user it's cheap to change. Adopting the recommendation still leaves a trace.
2. **Defer or shrink** (one-way door): deferrable as a whole → into OD; a minimal reversible slice definable first → define the slice, the irreversible part into OD. Find the most reversible placeholder and explain each option's pros/cons to the user in plain language (filling the knowledge gap along the way).
3. **Last resort** (must decide now and irreversible): give a clear recommendation + the reasoning + a reversibility assessment (the cost of changing one's mind, and which signals should trigger re-examination); the user's role degrades to "veto or accept"; into OD marked provisional.
4. **OD-entry mandatory fields**: problem, deferral reason (knowledge gap / experience gap / unpredictable), current placeholder, reversibility, **revisit trigger** (a concrete signal; "we'll see later" is forbidden).

## Pre-tick safeguard (applies when pre-ticking is on by default and not turned off by "no pre-tick")

With pre-ticking **on by default** (the user hasn't said "no pre-tick"), guard against the default effect degrading into a rubber-stamp ritual:

1. **Untick-default rate metric**: every wave's processing report must carry the "untick-default rate" (unticked pre-ticks / total pre-ticks); W00 and W01+ tallied separately. **The batch-zone pick-out rate merges into the untick-rate statistical caliber**: batch-zone picked-out count / batch-zone point total, reported alongside the untick-default rate — the rubber-stamp defense extends from per-question level to whole-package level (once the batch zone and pre-ticking cut confirmation cost, "taken for granted" may shift into whole-package stamping).
2. **Explicit pre-landing confirmation point**: the processing report must list the "default-adoption list" (items landed at defaults without human modification, including batch-zone package-adopted items); no landing before user confirmation — the confirmation point sits between the processing report's output and the landing.
3. **3 consecutive waves with zero unticks → warn + suggest rollback**: 3 consecutive waves of "untick-default rate = 0 and batch-zone pick-out rate = 0" with no custom modifications → warn "pre-ticking may have degraded into ritual"; suggest turning the switch off or re-examining questionnaire quality.
4. **One-way-door question protection**: if a one-way-door question lands in default state (anomaly), force item-by-item re-check at the explicit pre-landing confirmation; landing is blocked if the re-check fails.

When the user says "no pre-tick" and turns it off: the pre-tick safeguard doesn't apply, but **quality signals are still observed**: each W00 processing report tallies the "**full-adoption rate**" (ticked-adopted count / total points); ≥3 consecutive fully-adopted waves → the processing report prompts "possible fatigue ticking; suggest re-examining point quality". Boundary: this is a guardrail observation (against the default effect, aligning with the second pillar "no guardrail → output quietly degrades"), **not mechanism-value statistics** (untick rate / moved-to-W01 counts and other W00-shape-validation statistics are not collected, preventing conflation).

## Processing report (mandatory per wave, output in-conversation)

```markdown
## Processing report · <stage> W<NN>

- Landings: Q1 → VISION.md#core-scenarios; Q3 → harness/adr/0018-xxx.md ……
- Files added/updated: <list>
- Anomalies: Q5 multi-tick on single-choice → clarify in W02; Q7 mandatory unanswered → re-issued in W02
- Escape hatches: Q4 judged two-way door → adopted recommendation B; Q8 one-way door → OD entry, trigger "……"
- preview statistics (W00 only): ticked-adopted X / blank-unadopted Y / moved-to-formal N (no 🤔 items); batch zone: package-adopted M / picked-out K / package-blank whole-zone-to-W01 Z
- pre-tick statistics (pre-ticking on by default): default-adopted X items (untick-default rate Y% / batch-zone pick-out rate W%) / one-way-door explicit confirmations N / default-adoption list listed, awaiting confirmation
- Next-wave candidates: <new questions / deep branches raised>
- Stage coverage: skeleton X/Y items covered; dynamic blind spots remaining N
```

## Archiving

1. Processing report output with no user objection → questionnaire status: `processed` → `archived`, moved into `harness/questionnaires/archive/`, filename unchanged.
2. Before archiving, append the **full processing report** to the file's tail (per-question disposition / anomalies / escape-hatch handling / next-wave candidates / coverage), keeping the summary section at the top (a quick list of landing-file links) — "no raw information is lost" covers parsing artifacts (the "why" of decisions); cross-session recovery (reopening layers under the rollback protocol / long-running back-derivation) depends on this retention.
3. Move only, never delete.
4. The Q&A and processing summary of quick-ask waves (≤3 questions, no questionnaire file generated) are appended to the tail of the most recently archived questionnaire, labeled "quick-ask wave".
