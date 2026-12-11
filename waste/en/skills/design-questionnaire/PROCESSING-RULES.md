---
lang: en
en-source: skills/design-questionnaire/PROCESSING-RULES.md
zh-hash: 856e58f4a708
---

[中文](../../../skills/design-questionnaire/PROCESSING-RULES.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

# Parsing and Landing Rules (design-questionnaire engine · reusable component)

> This file and [QUESTIONNAIRE-FORMAT.md](./QUESTIONNAIRE-FORMAT.md) together form the questionnaire engine. Later skills (e.g., `retro-questionnaire`) reuse both files, swapping only their skeleton templates.

## Pre-revision check (OD-8 execution step)

Before modifying this file or `QUESTIONNAIRE-FORMAT.md`, compare the corresponding sections across the other three engine copies (`design-Q` / `grill-Q` / `retro-Q` / `action-Q`): if a revision should sync across copies → sync all four; if it is an intentional skill fork → declare it in `DESIGN.md` and `FORK-NOTES.md`. Silent unilateral edits are forbidden.

## Parsing

After the user announces "done answering":

1. Questionnaire `status`: `pending` → `answered`.
2. Read tick states and custom text per question, handling anomalies per the table below:
3. Read the mandatory "supplementary declarations" box and route by type: new requirement → next wave / spec revision; answer addendum → mapped artifact; format feedback → revise `QUESTIONNAIRE-FORMAT.md`. Record every disposition in the processing report.

| Anomaly | Handling |
|---|---|
| Multiple ticks on single-choice question | Flag conflict, do not guess; log in report and re-clarify next wave (mark "last-wave conflict") |
| Mandatory skeleton question un-ticked with no custom text | Log under report "unanswered", re-emit next wave (mark "last-wave unanswered") |
| Non-mandatory question left blank | Treat as skipped, log, do not re-emit |
| Conditional sub-question answered when condition unmet | Ignore answer, log in processing report |
| Custom text vague or opens new branch | Follow up in next wave (cite provenance) |
| Verbal answer says "not sure / you decide / defer / up to you" | Treat identically to ticking 🤔 escape hatch → de-risking protocol |
| `✍️` custom line contains text | Custom text governs (carries tick semantics; checkbox auxiliary); blank = unanswered |
| Tick state contradicts supplementary declaration / custom text | Declaration / custom text governs; if declaration reports incomprehension ("看不懂"), re-present in plain language (adjusting layout e.g., table → paragraphs) before writing to disk |

**Whitelist-package confirmation parsing (delegate integration)**: whole-package confirm → land listed values (also list "Whitelist Auto-Decisions" in processing report + append each instance to `delegation-log.md`); pick out items → probe picked-out items as formal questions, land the rest; whole-package veto → convert all items into formal questions with zero auto-decision. Record vetoes/pick-outs in `delegation-log.md` ("human revocation").

**preview parsing (per-layer W00)**: pre-ticking is **on by default**: kept `[x]` adopts default (`Source = W00 pre-answer` in report); un-ticked (blank) rejects default and turns into a W01 formal question; **one-way-door items must be explicitly ticked and individually reviewed**; keeping all pre-ticks is legal (counted into cancel rate); on conflict between W00 pre-answer and W01 formal answer, W01 governs. If disabled at launch via「不预勾」, all items start `[ ]` with no cancel rate.

**Low-risk batch-zone parsing (per-layer W00)**: package `[x]` + no pick-outs → all batch defaults land (`Source = batch zone`); package `[x]` + pick-outs (e.g., `挑出:#B2`) → picked-out items route to W01 (counted in batch pick-out rate), rest land; un-ticked package = entire batch routes to W01; nonexistent pick-out ID = anomaly (treated as unanswered). Only low-risk two-way doors and pure-execution items qualify; any misfiled one-way door falls back to explicit review (+1 misjudgment counter).

**Shadow questionnaire & diff adjudication (dual-entry incremental interaction; timing = parallel + hard deadline)**: deliver main questionnaire immediately ("shadow in progress"), while launching de-biased shadow generation and read-only subagent reply concurrently in the background (or isolated main-session pass when unavailable); **diff check = substantive stance comparison** (different recommendation/stance or new unlisted argument = divergence; wording difference ignored). Append diff + un-ticked incremental adoption + missed blind spots (`[ ]` by default) to the **main questionnaire tail**; **hard deadline = must arrive before pre-landing confirmation (on 10-min timeout, run 1 synchronous retry; if still unavailable, log "shadow absent" and proceed without blocking)**:

```markdown
## Shadow Divergences (second-opinion diff, read before finalizing)

| Q / Point | Shadow stance | Main agent default | One-line difference |
|---|---|---|---|
| Q1 | B + rationale | C ★Recommended | Shadow challenges C's cost assumption |

### Incremental adoption zone (all default [ ]; leave blank to keep main choice)

- [ ] 改采影子 #1 (<Q1 shadow option summary>)
- [ ] 转下波 #1 (<item deferred to next wave>)

### Overall missed blind spots (all default [ ])

- [ ] 盲点 1 纳入处理:<one-line blind-spot description>
```

**Three-level resolution priority (eliminates conflicts between main choices and tail increments)**:
1. `Supplementary declarations` / `✍️ Custom text` outranks everything;
2. **Main section keeps original default (untouched pre-tick `[x]`, or non-pre-ticked main + tail increment both ticked) + tail ticks `改采影子` / `转下波` → non-conflicting: tail choice overrides directly** (ticked `纳入处理` blind spots absorb into current layer or next wave);
3. Explicit main reversal/custom text substantially contradicting tail tick → record conflict and confirm with the human before landing; **any 🔴 one-way door must always receive one explicit highlight confirmation before landing, even when `改采影子` is ticked**.

**Late-arrival fallback**: if shadow review arrives after the user already answered, diff shadow positions against the user's actual answers, surface only true divergences or new blind spots, and run one consolidated confirmation before landing via **the host's structured-questioning primitive (or numbered plain-text options + escape hatch, pausing for user reply)** — never overwrite human answers silently, and record as "pre-landing review item". Log agreement/divergence rates under processing report "Quality signals".

## Landing map

Write **immediately after each wave** (never batch). Lazily create missing target files honoring project naming rules (`_vN`).

| Answer target | Destination |
|---|---|
| `L0-vision` layer (`vision` legacy alias) | `harness/design/<feature>/L0-<slug>.md` |
| `L1-contract` layer (`hld` legacy alias) | `harness/design/<feature>/L1-<slug>.md` |
| `L2-build` layer (`lld` legacy alias) | `harness/design/<feature>/L2-<slug>.md` |
| Custom `L1+` layer | `harness/design/<feature>/L<N>-<slug>.md` |
| Term definitions | `CONTEXT.md` (glossary only — no decisions or implementation details) |
| Three-condition ADR decision | `harness/adr/NNNN-<slug>.md` |
| 🤔 escape hatch (one-way door) | `OPEN-DECISIONS.md` (`HARNESS-RULES.md` §6 placement) |
| 🤔 escape hatch (two-way door) | Adopt ★recommendation **AND log in OD** (`two-way / provisional / revisit trigger`) |
| Action items | `<project-root>/TODO.md` (`problem → action → verification timing`, lazily created) |

Legacy `VISION`/`HLD`/`LLD` names are exempted only for existing stock files; new outputs use `LN` naming.

ADR three conditions (all required): hard to reverse + confusing without context + real tradeoff.

## De-risking protocol (on escape hatch)

1. **Assess reversibility**: two-way doors adopt ★recommendation **and log in OD** (`recommendation + two-way + trigger`), noting low undo cost.
2. **Defer or shrink (one-way door)**: defer fully into OD or lock only a minimal reversible slice while deferring the irreversible remainder; pick the most reversible placeholder and explain tradeoffs in plain language.
3. **Last resort (must decide now AND irreversible)**: provide explicit recommendation + reasoning + undo-cost & revisit signal, reducing user's burden to accept/veto, and log as provisional in OD.
4. **Required OD fields**: question, deferral reason (knowledge gap / experience gap / unforeseeable), current placeholder, reversibility, and concrete **revisit trigger** ("revisit later" forbidden).

## Pre-tick safeguards (when pre-tick default-on is active)

1. **Default-cancel rate metric**: report `default-cancel rate` (`W00` and `W01+` separately) and merge **batch-zone pick-out rate** side-by-side (guarding against whole-package rubber-stamping).
2. **Pre-landing explicit confirmation point**: list all "Default-Adopted Items" (including whole-package batch items) for human approval before landing.
3. **3 consecutive zero-cancel waves → warning + mandatory contrast wave**: when cancel rate = 0 AND pick-out rate = 0 AND zero custom edits for 3 waves straight, warn of ritualized confirmation, review question quality, and **mandatorily disable pre-ticks for one contrast wave if the next wave is again zero-cancel** (elevated from suggestion to mandatory).
4. **One-way-door safeguard**: require individual manual confirmation before landing any one-way-door item still in a default state.

When disabled (`不预勾`), still track **full-adoption rate** across W00 waves as a guardrail signal (`≥3` consecutive waves → warn of fatigue-ticking) without conflating it with pre-tick mechanism evaluation.

## Processing report (mandatory per wave, in chat)

```markdown
## Processing Report · <stage> W<NN>

- Landed: Q1 → VISION.md#CoreScenario; Q3 → harness/adr/0018-xxx.md ...
- Created/Updated files: <list>
- Anomalies: Q5 multi-tick on single-choice → clarify W02; Q7 mandatory blank → re-emit W02
- Escape hatches: Q4 two-way → ★option B + OD; Q8 one-way → OD entry (trigger: "...")
- preview stats (W00 only): ticked X / blank Y / routed to formal Qs N (no 🤔); batch zone: package M / picked-out K / un-ticked batch to W01 Z
- Pre-tick stats (when default-on): default-adopted X (cancel rate Y% / batch pick-out W%) / one-way doors confirmed N / default list ready for confirmation
- Next-wave candidates: <new questions / deep branches>
- Stage coverage: skeleton X/Y covered; dynamic blind spots N remaining
- Quality signals: X Chinese prose sentences >60 chars / Y sentences >2 IDs (pre-delivery/pre-report self-check counts); shadow agreement rate Z% (if run)
```

## Archiving

1. After report sign-off, update `status: processed` → `archived`, move to `harness/questionnaires/archive/` with filename unchanged.
2. Append the **full processing report** at the bottom and add a link summary at the top before archiving (no raw info loss).
3. Move only, never delete.
4. Inline small-wave Q&As (`≤3` questions) append verbatim to the tail of the most recently archived questionnaire marked "Question Wave".
