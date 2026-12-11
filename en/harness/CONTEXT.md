---
lang: en
en-source: harness/CONTEXT.md
zh-hash: 325e094c61fc
---
[中文](../../harness/CONTEXT.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../harness/adr/0025-english-mirror-drift-governance-integration.md)). The English Glossary at the end of this file is the single source of truth for translated terms.

# CONTEXT — Glossary

> A pure glossary: concept definitions only — no decisions (see [harness/adr/](../../harness/adr/)) and no implementation details.
> First created: 2026-07-28.
>
> **Normative navigation (2026-08-14, grill-Q methodology-improvement W01 Q10)**: the single authority for adjudicating document conflicts = [AGENTS.md](../../AGENTS.md) (methodology claims > ADR > CONTEXT terms > skill specs > practice file); it is not duplicated here. This table adds only the layer AGENTS.md does not cover: **intra-suite layer adjudication — an HLD's contracts (interface contracts / global technology choices / module boundaries) take precedence over LLD detail; when an LLD conflicts, the HLD governs, and changing a contract must go through the [ADR-0021](../../harness/adr/0021-design-implementation-deviation-governance.md) governance-deviation path** (W01 Q1 ruling; the spec landed together with design-Q's digital-levels revamp — see the corresponding TODO entry).

## Dual pillars

The methodology's core ideas, multiplied together — either at zero makes the product zero (details in [methodology_v5 §1](../docs/methodology/methodology_v5.md)):

- **Pillar one · Information as the Core**: the essence of collaborating with AI is information flow; the bottlenecks are the quality and quantity of effective context, and countering AI's hallucinated self-directed decisions in an information vacuum.
- **Pillar two · Engineering Mastery = AI × Software Engineering**: AI is the accelerator; software engineering discipline (design-first / TDD / code review / ADRs / retrospectives) is the skeleton.

## Pillar-one terminology layering (v3)

The layer membership of pillar-one terms (details in the methodology file [§1.1 / §2.1](../docs/methodology/methodology_v5.md) and the philosophy file [§1.2](../docs/methodology/philosophy_v7.md)):

- **Information gap** = the root-cause framework of rework, in two types: the human-human gap (solved by AI-replacing roles) and the human-AI gap (solved by questionnaire alignment); rework is its visible symptom.
- **Information flow** = the process model: context enters the model, the model produces results, results sediment into new information.
- **Effective context** = the quality metric (metric layer): the amount of information hard to hallucinate from that precisely hits the current task; empirical values ≈ 120k for 200k models, ≈ 400k for 1m models.
- **Background absence** = the hallucination root cause (mechanism-layer trigger), in two classes (a)(b) (below).
- **Information vacuum** = the vivid alias of background absence: the vacuum zone where the AI acts on its own.
- **Mechanism layer / metric layer / symptom layer** = the three-layer thesis model (a causal chain, not peer categories): mechanism layer (AI's hallucinated self-directed decisions, root cause) → metric layer (effective context) → symptom layer (rework).
- **vibe coding** = coding without briefing background or setting constraints, AI improvising; the methodology's primary governance target.
- **(a)(b) blind spots** = the two classes of background absence: (a) known but unwritten → captured by preview / questionnaires; (b) not even known to yourself (implicit assumptions) → forced out by adversarial grilling.

## Progression-stall spectrum (2026-09-09, grill-with-docs deep-dive crystallization)

> Source: the deep dive on Challenge 1 of the philosophy v7 challenge report (free-floating): "rework has no operational definition → the core causal chain is immune to testing". The user adjudicated across four questions: spectrum + anchored subclass / three-field event scheme / post-hoc death snapshot / full sedimentation. Challenge 1 is thereby downgraded from "epistemologically fatal" to "high — repaired, pending field testing" (residue: the individual developer's structural lack of control/baseline; only self time-series revisit signals can accumulate).

- **Progression stall (推进受挫)** = the symptom layer's top-level concept (author's original intent, retroactively stated; the gap vs the written "rework" is a live example of class-(a) blind spots): a progression obstacle caused by the mechanism layer, with a three-outcome spectrum — **shelving / abandonment** (project-level death) / **rework** (the observable symptom while the project keeps moving). Passes the three-condition neologism gate: project-management abandonment/stalled has no counterpart for the unified three-outcome spectrum; author-specific structure.
- **Rework (返工)** = progression stall's **measurable anchored subclass**, continuing to serve as the symptom layer of the three-layer model (the top-level concept does not replace it). Operational definition (**three-field event scheme**): a **rework event** = output once considered "done/usable" whose core assumption is overturned and which requires renewed investment to resume progression — attribution is not asked at event level; attribution is carried by a field. Three fields collected at retro: ① **depth**: **structural rework** (a contract-layer assumption overturned — interface / architecture / data model / technology choice; the change radius crosses module boundaries) / **patch rework** (contract untouched, local implementation repair); ② **rough attribution**, pick one of four: information gap / capability boundary / requirement drift / integration surprise (not seeking precision, seeking MC-01's "counterexamples appearing consecutively" becoming identifiable); ③ effort estimate (optional, not mandatory). Status: normatively defined, not yet field-tested (upgrades to "tested in this repository" after the first retro collection).
- **Frustrated death / natural death (受挫死/自然死)** = the death-state dichotomy of the shelving/abandonment outcome: **frustrated death** = unresolved rework backlog at death (stuck feature_list items / an unfixable bug chain / stalled TODO); **natural death** = clean wrap-up or clean hand-off (an individual project's normal metabolism, unrelated to the causal chain). All determination material is objective repository state, enabling the **post-hoc death snapshot** (determined retroactively from feature_list/TODO/git at any time after death, no deathbed cooperation needed; the retro-Q triggering scenarios include "upon project shelving/abandonment (suggested, not mandatory)"); only the free-text cause of death is unreconstructable (lowest signal value, loss accepted).

## Two types of drift (2026-09-25, grill-with-docs deep-dive crystallization)

> Source: the "performance in large projects" deep dive: the user's "files drift out of date" intuition, sharpened against the codebase into two types — existing mechanisms (iron rules / three sync scripts / OD-8) cover only the first type; the second has principle but no process — a genuine methodology gap (governed by OD-29).

- **File-to-file drift (文件-文件漂移)** = the same fact written in multiple places falling out of sync (single-source failure). v5 §11.17 "engine drift" / §11.22 "standard-wording divergence" are both instances; existing governance = core-definition substrings identical across copies (ADR-0005) + per-file-pair scripts (skills-sync-check / i18n-check) + OD-8's keep-and-declare stance. Discipline reference: sync debt from violating single source of truth.
- **File-to-reality drift (文件-现实漂移)** = sedimented documents lagging behind the code and the project's actual state (documentation rot). Existing countermeasures are only iron rule 6 "update the docs first when they diverge from the implementation" (principle-level self-discipline) and proj-overview's "stale view → check the source" (downstream fallback); there is no detection / refreshing process. Distinct from the first type: eliminating duplication (single-sourcing) does not eliminate it — a single source can also lag behind reality.
- **Entangled drift (纠缠态)** = the failure threshold when both types co-occur: multiple copies mutually out of sync and all lagging reality, so no reader (human or AI) can tell which to trust — information assets flip into information liabilities.
- Repair-path bifurcation (2026-10-22, project-state-machine L1-W01 Q3; details in the [L1 contract](../../harness/design/project-state-machine/L1-contract-project-state.md) "Deployment & operations" section + [ADR-0027](../../harness/adr/0027-unified-state-model-projection-oneway.md)): file-to-file drift → the state machine is authoritative, auto-repairing the carriers' derived zones (leaving a trail); file-to-reality drift → [ADR-0016](../../harness/adr/0016-method-claim-assurance-contract.md)'s "suspected-invalid → suspend-adoption → human adjudication" semantics, suspending the relevant assertions pending human adjudication; the bifurcation carrier = state-check.py assertion tiering.
- Boundary: the retro rough-attribution field "requirement drift" refers to external requirement change and is not one of this section's two types (internal document drift).

## Human-machine division-of-labor terms

- **Judgment-type decision** = a decision requiring the choice of goals, options, priorities, or risk trade-offs, or confirming whether requirements / design / tests match intent; it changes or confirms "what to do, why, and whether the result is accepted" — it cannot be treated as pure execution merely because execution cost is low.
- **Pure-execution decision** = a decision that, within human-approved goals and specs, only selects execution details that change no intent, scope, or risk boundary; it answers "how, per established requirements", not "what should be done".
- **Their relationship** = "AI must not autonomously make judgment-type decisions" does not mean AI cannot perform actions with local choices; only choices explicitly confined to pure execution are within scope of the delegation discussion.

**Minimal discrimination table (v7, continuing W02)**:

| Discriminating question | Classification | Default handling | Example |
|---|---|---|---|
| Does it change goals, priorities, or the "why"? | Judgment-type decision | the human must choose and confirm | changing "build an export" into "build real-time sync" |
| Does it change risk boundaries, acceptance criteria, or irreversible state? | Judgment-type decision | the human must review; pause the action if needed | deleting data, releasing a version, changing acceptance gates |
| Does it only choose reversible execution details within approved goals, specs, and boundaries? | Pure-execution decision | delegable under whitelist, traceability, and emergency-off constraints | adjusting function names or file order within an approved field mapping |
| Cannot tell whether it changes any of the above? | Doubtful | treat as judgment-type; ask the human first | AI claims "just an optimization" but impact scope is unclear |

This table is a terminology discrimination contract, not delegate's complete whitelist or runtime implementation spec.

## Decision-unburden terms (decision-unburden, 2026-11-05)

- **Decision tiering, four labels** = the decision-layering system on design-Q's question-posing side, **text first, symbols as an aid**: high-risk·one-way-door (🔴) / medium-risk·broad-impact (🟡) / low-risk·two-way-door (🟢) / pure-execution (⚪); criteria anchor on objective signals (the one-way-door list / cross-file linkage ≥5 places), never on AI subjectivity; misjudgments accumulating ≥2 times force a raise to medium risk with no demotion. Single source of the criteria and defenses = design-Q QUESTIONNAIRE-FORMAT's "decision tiering and confidence labeling" section.
- **Automation bias · rubber-stamping** = the empirically documented phenomenon of humans over-complying with automated output; this project anchors Felt et al. 2012 (ACM CCS — at install-time permission popups only 17% of users paid attention, 3% could answer correctly what they had granted) — **extrapolation-boundary note**: Felt evidenced the "attention decay under high-frequency low-stakes confirmation" mechanism (applicable at the mechanism level); their scenario (passive popups / one-shot / zero investment) differs in kind from this project's active questionnaires — the in-domain evidence = the 100% full-adoption rate + guardrail observations; the mechanisms preventing its recurrence = the three safeguards (cancel rate / pre-landing confirmation point / 3-wave warning) + the batch-zone pick-out rate + the shadow second opinion.
- **LOA L4–L5 boundary** = in Parasuraman / Sheridan / Wickens (2000)'s levels-of-automation model, the theoretical boundary "decision-recommendation generation may be delegated (L4), decision execution requires human approval (L5)" — the theoretical source of both this delegate whitelist semantics (the AI proposes escalation, the human approves list changes) and the ★recommendation mechanism.
- **Delegation ask** = the pre-flight three-branch ask at the start of the questionnaire family (design-Q / action-Q / retro-Q): no delegation.md → propose drafting (anchored at the L0 layer gate); present and enabled → ask "enable the whitelist package confirmation this time?"; present but disabled → silent, ask for everything; paired with anti-nag decay counters (defer_counters, machine-writable exemption) so the meta-decision does not degrade into a new popup (Felt's lesson). Never enabled in grill-Q (adversarial scenario). Single source of the spec = design-Q SKILL's "Pre-delegation ask" section.
- **One-way-door list ↔ never-delegate list (paired disambiguation)** = same-origin enumeration, two layers of use — do not conflate: the **one-way-door list** (release / deletion / spending / desensitization / canonical revision / skill-family add-remove) is for **question-side tiering criteria** (design-Q decision tiering: hitting the list = high-risk·one-way-door, never pre-ticked, never in the batch zone); the **never-delegate list** (the delegation.md forbidden zones) is for **delegation-side forbidden-zone determination** (judgment rights / security / merge-release / product intent / deletion / self-classification — never delegated to AI). The two lists overlap on items like "deletion / release / desensitization" but sit at different semantic layers — the former governs "how this question is posed", the latter "who makes this class of decisions"; delegation.md's forbidden zones keep consistency with the tiering criteria via the one-way-door full enumeration + the judgment-rights clause (preventing a §4.5-vs-FORMAT enumeration clash, grill decision-unburden R3).

## Terminology governance (2026-08-05 audit)

Repo-level design P2 terminology compromise audit (2026-08-05): each word was adjudicated by direction (replace where a discipline-standard word exists with overlapping semantics; retain where no discipline counterpart exists or the discipline word's semantics drift) — **all 8 terms retained**: the core terms all carry author-specific semantic structure that standard discipline words cannot replace losslessly; the discipline-reference annotations:

| Term | Discipline reference | Verdict | Reason |
|---|---|---|---|
| 信息断层 (information gap) | Human factors: information-processing defects / information gaps | retained | the two-type distinction (human-human / human-AI) is author-specific structure; discipline words have no such distinction |
| 信息流转 (information flow) | Generic: information flow | retained | a process model; a generic concept |
| 有效上下文 (effective context) | Human factors: cognitive load / working memory (semantically related) | retained | no single standard word; **the two scales are non-convertible (2026-08-10 grill-Q W01 Q5): 120k/400k tokens = dilution of model attention ≠ human cognitive load (human decision fatigue) — related by analogy only** |
| 背景缺失 (background absence) | Human factors: loss of situation awareness | retained | the (a)(b) distinction is the author's core concept; **discipline precision (2026-08-10 grill-Q W01 Q4): background absence = the perception layer of situation awareness (Endsley); AI guess-completion = mental-model / schema-driven (Norman), not situation awareness itself** |
| 信息真空 (information vacuum) | no direct counterpart | retained | a vivid alias, a mechanism-layer key phrase; subordinate to background absence (already defined); not merged for now (merging would rewrite an ADR-0005 core substring) |
| 机制层/度量层/症状层 (mechanism/metric/symptom layers) | model-structure names | retained | a causal-chain model, not a coined-concept class |
| vibe coding | industry term | retained | not coined |
| (a)(b) 盲区 ((a)(b) blind spots) | none | retained | the author's core distinction |

**Three-condition gate for new words** (mandatory for future terms): ① no discipline-standard counterpart; ② necessary to the methodology (not expressible with existing words); ③ clearly defined (in this table or at first definition in the body).

**Three style principles** (2026-10-18, howtospeak W02 Q6-B; two-tier applicability boundary and variation clause in the "Readability baseline" section): ① **no unregistered new metaphors land on disk** — complementary to the three-condition gate: the gate governs "entering the glossary", the ban governs "don't use it if it isn't in the glossary"; ② **one assertion per sentence** (aligned with the global rule "one claim per sentence") — a sentence carries one claim; clarifying restatement at critical points is a legitimate variation (see readability baseline · variation clause); ③ **layered statement first** — data / claims / operations listed in layers, preferred over nested long sentences.

**Definition-first for terms** (2026-10-18, Q3-B hard rule): in external files, every controlled term's **first occurrence** must carry a one-line inline gloss or an adjacent link (existing stock backfilled in batches, see TODO); new files comply as they are written.

## Extrinsic-lens concept separation (howtospeak, 2026-10-18 grill-Q W01)

> Source: [grill-howtospeak-w01](../../harness/questionnaires/archive/howtospeak/grill-howtospeak-w01.md) (lens = MIT OCW "How To Speak", Patrick Winston). Extrinsic concepts are triaged by the new-word three-condition gate: the three terms below pass the gate (① no discipline-standard counterpart ② necessary for methodology landing ③ clearly defined); purely decorative extrinsic concepts (empowerment promise / fence / cycling / hapax legomenon etc.) are not registered — cite the source where used.

- **salient idea** = the project/document's master proposition — the one-sentence protruding statement of "what it is about"; distinct from slogan (how it is remembered) and symbol (the visual anchor). W01 Q5 ruling: this project's salient idea = the "information gap → rework; Q&A alignment is the countermeasure" chain (**landed sentence, approved 2026-10-18** = the README "What this is" quote block: "the root of AI rework is the information gap; manage the information — align, persist, never lose — and rework disappears while discipline gets cheap.")
- **cold-reader test** = uninformed validation: a reader with zero project context (AI pilot version = a fresh-session cold AI; original version = a person unfamiliar with the project) reads the target document within a time limit, then retells the key claims, compared against author intent. Course basis: "people who know what you're doing will hallucinate material that isn't there" — informed reviewers (including the building AI) cannot self-test readability/persuasiveness. Two variants: the entry-persuasion layer (README 5 minutes) / the claim-fidelity layer (methodology retelling). **Destination (2026-10-18 OD-33 ruling) = light institutionalization**: run the methodology retelling before canonical version bumps and the entry test after major README changes, as a revision-checklist reminder, not a hard DoD gate.
- **media awareness** = choosing the information-repetition strategy by medium type: random-access medium (documents) → single source of truth + derived views; linear medium (conversation/sessions) → key constraints restated at checkpoints (the engineered form of cycling); derived medium (views) → source files are authoritative. Methodology-section candidate (Q7-B, ⚠ under canonical review).
- **slogan / symbol (communication handles)** = a one-sentence memory handle / a visual memory anchor; separated from salient idea (W01 Q6 ruled concept separation to prevent conflation). Not established now; deferred to the OD-6 revisit (market-validation signal) to be done together.

## Readability baseline (2026-10-18, grill-Q howtospeak W02)

> Source: [grill-howtospeak-w02](../../harness/questionnaires/archive/howtospeak/grill-howtospeak-w02.md) (Q1-C / Q2-B / Q4-D + custom / Q6-B + supplementary statement). The three criteria are an **expository borrowing from ISO 24495-1:2023 (Plain Language), not a certification, not a verified method** (consistent with the discipline-attachment honesty-note precedent).

- **Three criteria**: the reader can **find** (navigation / anchors / tiered guides), **understand** (definition-first terms / sentence constraints), and **use** (minimal adoption slice / operating norms) the information they need.
- **Two-tier applicability** (Q1-C fixed the exemption boundary; 2026-11-20 questionnaire-readability batch switched tiering; 2026-12-11 W01 stress-test & conflict ruling): follows **audience-and-purpose tiering** (judged at delivery by who reads it and why, replacing legacy "by file type") — **mandatory tier** = outputs a human must decide on or must understand (including **interactive artifacts** where humans read and tick/decide in-session, such as questionnaires, confirm-lists, layer files, design docs, reports, pending processing reports, OD decision items, and `TODO.md` tick/verification lines), governed by all readability rules from delivery; **non-mandatory tier** = purely record or machine-oriented specs (state files, logs, ledgers, the two engine spec files `QUESTIONNAIRE-FORMAT.md`/`PROCESSING-RULES.md`, archived questionnaires, and pure backtrack logs such as `STATUS-LOG.md`; split per line purpose within a file). Tier judged at delivery; archived files move to record tier. The original external list (`README` / `methodology_v5` / `philosophy_v7` / `practical_v1` / `skill SKILL.md` / `CHANGELOG` / `en` mirrors) remains mandatory quick-ref, with `en/` mirrors exempt from the Chinese 60-character soft sentence limit (`engine Q2-A`). Aligns with the global entry's AI writing language rule; on conflict, reader-purpose tiering wins.
- **Variation clause** (supplementary statement + Q4 custom): "one assertion per sentence / short sentences first" allows and encourages **clarifying short-sentence restatement at critical, obscure, misreading-prone points** ("in other words…" style, the written counterpart of spoken just to confirm / does that mean); **the root purpose = accurate communication; preventing misunderstanding takes priority over preventing redundancy** — local cycling in written media at critical points, complementary to the "media awareness" entry.
- **Overlong-sentence signal** (Q4-D; expanded 2026-12-11 engine Q9-A): `audit-check` reports >120-character continuous sentences for the external-file set and >60-character Chinese prose sentences for active questionnaires (`harness/questionnaires/*.md`, split by `。`/`；`, tables and lists exempt), advisory only (never a blocking gate).
- The three style principles and the definition-first hard rule are in the "Terminology governance" section; the skill output style anchor is in proj-overview (piloting).

## Dual-modality information architecture (2026-12-11, Route A deep-dive crystallization)

- **Hot/cold and three-modality split** = partitions artifact shapes and hot/cold boundaries by hard consumer constraints (human working memory vs. model effective context window), separating human views from AI audit ledgers: **① Human-read hot entries** (architecture & unresolved items only: `PROJECT-OVERVIEW.{md,html}` mastery views, `TODO.md` open tasks, `OPEN-DECISIONS.md` open/watching items); **② AI/audit cold ledgers** (loaded on demand only, out of hot context: `state.json`/`state.db`, `STATUS-LOG.md` completed batches, `OPEN-DECISIONS-ARCHIVE.md` closed decisions, `delegation-log.md`, `waste.log`, archived questionnaires; `state.md` drops raw entity tables to keep distribution stats and exceptions); **③ Human-AI shared contract surfaces** (`AGENTS.md`, `SKILL.md`, LN contracts, ADRs, `CONTEXT.md`, canonical prose — conclusions upfront, historical logs sunk to bottom or standalone `CHANGELOG`). Complementary to readability baseline: sentence polish vs. file-level load & hot/cold isolation.

## Four epistemic & stress-test guardrails (2026-12-11, Route B deep-dive crystallization, ADR-0035)

- **D0 problem-reframing check (questioning the problem itself)** = pre-gate trace at design and deep-dive entry: decompose preset means/symptoms vs. underlying real needs to catch `XY Problem` (mistaking means for goals); when a deeper problem or subtractive fix exists, present both side-by-side at entry calibration for human judgment (challenging flawed framing is the AI's fiduciary duty and respects human sign-off authority).
- **First-principles root-cause trace** = bottom-up constraint for fixing governance pain or bugs: strip legacy patches and surface symptoms down to physical/cognitive limits or code causal roots; prefer deleting/merging legacy rules over additive patches, and forbid masking bugs or editing assertions to fabricate green runs.
- **D9 second-order & long-term evolution effects + complexity-offset principle** = `grill-questionnaire`'s 9th fixed dimension (complementing `D4`'s first-order failures), tracing cross-module coupling ripples, behavioral distortion (rubber-stamping/fatigue), net complexity growth, and maintenance cost after landing; paired with the **complexity-offset principle** in `L0` and philosophy — every newly added recurring artifact, rule, or gate must state added daily friction and which legacy mechanism is removed or merged to offset it.
- **Evidence-backed adversarial red team (pre-mortem)** = stress-test and shadow stance breaking same-model sycophancy: `grill-Q` Wave 1 starts from the premise that the whole plan is wrong from the strongest minimalist/opponent stance and promotes lethal counterexamples to Q1; `design-Q`/`retro-Q` shadow subagents hunt counterexamples, boundary breaks, and simpler alternatives first before stating an evidence-backed stance.
- **Four-intent human navigation** = top-level human entry mapping over the 11 self-contained packages: **Think clearly** (`design-Q` / `action-Q` / `grill-with-docs`), **Poke holes** (`grill-Q`), **Get it built** (`long-running` / `delegate`), **See the whole board** (`proj-overview` / `project-state` / `doctor-harness` / `host-bootstrap` / `retro-Q`).

## Project discipline map (2026-08-10, grill-Q discipline-mapping W01 output)

> The philosophy body anchors only the "thesis-core disciplines" (whose mechanisms directly support the methodology's theses); this section carries the **full discipline landscape** — disciplines with practice correspondence but no thesis contribution. Anchoring criteria and tiering strategy in [ADR-0014](../../harness/adr/0014-discipline-mapping-strategy.md).
>
> **Nature annotation (2026-08-18, grill-Q first-principles W01 Q4)**: this map is **expository decoration / inspiration provenance** — the thesis logic does not depend on this table (load test: delete all discipline footnotes and none of the four theses collapses); the table's value = retrieval entry and inspiration tracing, not argumentative grounds, generating no verification obligations.

### Thesis-core disciplines (enter the philosophy body)

| Discipline | Thesis mechanism it supports | Philosophy anchor |
|---|---|---|
| Human factors engineering | background absence → loss of situation awareness / guess-completion (mental models) | §1 |
| Software engineering | no guardrails → AI output quietly degrading | §2 |
| Operations research | judgment cost as a limited resource (80/20) | §3 |
| Safety science / reliability engineering / resilience engineering | system-level safety + failure anticipation + WAI/WAD | the v5 **fourth discipline perspective** anchor (clarified 2026-08-10 as non-pillar; originally "fifth discipline perspective", renamed 2026-08-13) |

> **Safety / reliability / resilience terminology boundary** (to prevent conflation in bridge-building research): **safety science** (Leveson STAMP; safety = system-level control) **≠ reliability engineering** (Reason / HRO; latent conditions + failure anticipation) **≠ resilience engineering** (Hollnagel Safety-II; **WAI = Work-As-Imagined / WAD = Work-As-Done**; the gap between them is the adaptation space). The philosophy uses "safety science" as the umbrella; details live in this map.

### Practice-corresponding disciplines (this map's layer; not in the philosophy body)

| Discipline | Project practice mapping | Roadmap layer |
|---|---|---|
| Systems engineering | five-stage loop / system-level constraints / three-zone model (docs·harness·skills) / harness engineering | L0 meta layer |
| Cognitive science | the base discipline of human factors (**human factors = applied cognitive science**); the underlayer of AI hallucination / cognitive failure | L0 meta layer |
| Configuration management (CM) | `_vN` versioning / `waste/` retirement / harness-check / SemVer + baselines + change control | L2 |
| Quality management (QMS) | the three desensitization gates / DoD / controlled documents / CAPA | L3 |
| Project management (PM) | VISION / HLD / LLD / retro / TODO / PMBOK initiate-plan-close | L4 |
| Knowledge management (KM) | ADR / CONTEXT / OPEN-DECISIONS / move-only archiving / SECI externalization / lessons learned | L5 |

### v7 governance-evolution mapping

When a discipline enters this project's governance, it must be translated from knowledge names into executable boundaries. The table below is the full-field current mapping; the philosophy body keeps only a reading summary. **Minimal evidence** is the lowest verifiable record this project can bear — not discipline empiricism or proof of downstream effect.

| Discipline knowledge | Governance mechanism | Minimal artifact | Minimal evidence | Trigger |
|---|---|---|---|---|
| **Systems engineering / requirements engineering** | requirements tracing, invariants, V&V, change-impact analysis | method invariants, verification cards, affected-reference lists | each invariant points to a single authority and one minimal verification record | when core claims propagate across files or skills |
| **Epistemology / measurement science** | distinguish claims, proxy indicators, independent evidence, causal conclusions; keep falsifiable boundaries | claim status, indicator definitions, evidence scope | what the indicator actually measures matches the claim boundary | when effect-wording like "effective / fast / quality improved" appears |
| **Configuration management / quality management** | baselines, single authority, non-conformances, corrective & preventive action (CAPA), controlled change | version records, conflict records, recovery actions, retro items | pre/post-change references, states, and recovery paths reconstructable | when canonical files or irreversible governance boundaries change |
| **Cognitive science / HCI** | counter automation bias, default effects, decision fatigue; calibrate human trust in AI | human-review tiering, default-cancel rate, fatigue / rework signals | human confirmation records comparable with later rework / misjudgment signals | when human-machine interface mechanisms change (pre-ticking, delegate, AI self-assessment…) |
| **Knowledge management / organizational learning** | make tacit judgment explicit; let retros enter the next round of norms; distinguish single- and double-loop learning | ADRs, CONTEXT, lessons learned, revisit conditions | recurring problems traceable from retro records to norm revisions or explicit non-fixes | when retros find rules failing or the same problem recurring |
| **Information security / threat modeling** | trust boundaries, least privilege, abuse scenarios, exfiltration and prompt-injection defenses | threat model, forbidden-zone list, desensitization and permission checks | every high-risk capability has forbidden zones, confirmation points, auditable records | when AI touches external systems, secrets, payment, release, or deletion capabilities |
| **Formal methods / assurance cases** | raise independent-verification strength via invariants, counterexamples, property tests, or evidence-argument graphs | counterexample sets, coverage matrices, argument graphs | counterexample coverage or argument chains reviewable independent of AI self-assessment | when AI-code ratio, risk level, or incident signals exceed OD-19 triggers |
| **Cybernetics / decision theory** | observability, feedback loops, reversibility, information value, escalation thresholds | monitoring indicators, escalation gates, shadow-comparison records | multi-round records show the basis of indicator change and escalation decisions | when multiple dogfoods have produced comparable data and upgrade cost is acceptable |

**Minimal entry/exit template for the first three rows (v7)**: entry = the trigger genuinely hit, and a single authority, minimal artifact, and minimal evidence determined; exit = minimal evidence recorded, failure signals and rollback / revisit conditions written, and the first retro found no unacknowledged boundary conflict. If any condition fails, stay "roadmap / unverified" or pause irreversible actions — do not promote to mandatory process. This template is the current governance target, not yet sufficiently validated by dogfood.

> **Introduction order**: a personal project first executes the minimal slice of the systems/requirements engineering, epistemology/measurement science, and configuration/quality management rows; information security, cognitive science/HCI, and knowledge management/organizational learning enter by practice scenario; formal methods and cybernetics/decision theory stay as risk- or data-triggered enhancement layers. This order is the default route, not a mandatory full adoption.

## The AI black box (v7 fourth-discipline thesis anchor · grill-with-docs deep-dive crystallization, 2026-08-10)

> Safety science as the fourth discipline perspective's thesis anchor; v7 inherits and extends the anchoring ([philosophy_v7 §4](../docs/methodology/philosophy_v7.md)). Dive source: the grill-with-docs "de-blackboxing" single-point dive (2026-08-10, 6 crystallized points).

- **AI black box** = three mutually independent, stackable dimensions of AI opacity (①②③ = philosophy §4.1's L1/L2/L3; 2026-08-14 grill-Q philosophy-v7 W01 Q5): ① **opaque decision process** (reasoning chain invisible); ② **untraceable decision basis** (why X not Y — no trace); ③ **output correctness not independently verifiable** (functional correctness has an objective oracle but it is usually AI-written — a nested black box; judgment-type outputs can only be human-reviewed, see [philosophy_v7 §4.1](../docs/methodology/philosophy_v7.md)). Evidence for any one dimension cannot substitute for the other two.
- **Orthogonal to pillar one**: pillar one governs "AI decides **wrong**" (information dimension; countermeasure = supply information); de-blackboxing governs "the AI's decision **process is invisible**" (audit dimension; countermeasures = traces / traceability). The two are independent — enough information can still leave a black box; full traces can still leave wrong decisions. Hence qualified as an independent fourth-discipline anchor.
- **Black-box risks (three bad outcomes)**: latent accumulation (reliability, Reason's latent conditions) + loss-of-control amplification (safety, STAMP system-level loss of control) + trust hijacking (human factors, black box → abandoned review → blind faith).
- **Countermeasure direction**: consolidate the project's audit instruments into the "against the black box" thesis — the black box is checked, not fully opened (no countermeasure for L1 reasoning chains; traces = the AI's self-reported reasons); instrument status is verified against the four-way "defined in spec / callable by the execution body / actually tested in this repository / adopters must wire", not the stateless "defined / available"; the formal-V&V gap (results independently verifiable) is left to [OD-19](../../harness/OPEN-DECISIONS.md).
- **Degree (the elastic boundary)**: WAI sets the floor (critical / one-way-door / safety-class mandatory traces), WAD leaves room only in execution details; autonomous decisions already made must still be traced immediately; batch or after-the-fact recording is limited to non-autonomous decisions or pre-declared sampling — preventing de-blackboxing from degrading into documentation ritualism (a meta-principle failure mode).

> **"Process model" terminology conflict**: this table's "information flow = process model" (context → model → result → new information) is retained; STAMP's process model uses the full name "**safety-control process model**" (one of Leveson's three constructs: the controller's internal representation of the controlled system; an inaccurate model → control failure) — different notions, kept distinct.

## The five-stage loop

The development workflow's main path (details in [methodology_v5 §3](../docs/methodology/methodology_v5.md)): design-Q → grill-Q → dogfood → long-running → retro-Q; delegate cross-cuts. grill-Q / dogfood / retro / delegate are orthogonal methodologies insertable at any stage, not locked into linear phases.

## The Grill family

The decision engine, in two branches (details in [methodology_v5 §4.3](../docs/methodology/methodology_v5.md)):

- **Batch questionnaire family**: design-Q / grill-Q / retro-Q / action-Q (multi-wave questionnaires, answered offline; action-Q = the confirm-list confirm-style fork, its engine-family membership unchanged — added 2026-08-13, grill-Q philosophy-v5 W02 Q3, aligning with philosophy §3.1's membership; from v7 that section is §3.1).
- **Single-point deep-dive family**: grill-with-docs (one question one answer, waiting each round; codebase-bound mode default + general mode carrying the general scenarios — the original grill retired 2026-08-19, its niche carried by general mode, see [OD-12](../../harness/OPEN-DECISIONS.md)).
- **80/20 judgment-cost principle** (the two branches' tiering criterion; grill-Q's original design principle, author's note 2026-07-31): the batch family handles foreseeable, offline-answerable basic questions; the single-point family handles critical questions with deep dependency chains, unformed decisions, or a need for instant feedback. 80/20 is a routing heuristic, not a time quota or statistical conclusion; the four routing criteria and handoffs are in [methodology_v5 §3.3.1](../docs/methodology/methodology_v5.md) / [§4.2](../docs/methodology/methodology_v5.md).
- **Three cognitive states** (2026-08-19, grill-with-docs "grill family boundary and mis-routing governance" dive crystallization) = the **cognitive-layer criterion** for routing the two branches, split by "where is the answer material right now", wired to methodology §4.1's (a)(b) blind-spot taxonomy: ① **know · offline-answerable** (the material is in the human's head, just unwritten — type (a)) → batch family; ② **know the direction · decision unformed** (answers must be generated round by round through the dependency chain, needing instant feedback) → single-point family; ③ **don't know what you don't know** (implicit assumptions — type (b)) → forced out by adversarial dimensions (grill-Q D1/D5/D7, or the dive's concrete-scenario boundary testing). **The criterion-layer definition of mis-routing** = the AI misjudges cognitive state when posing questions (treating ②③ as ① and asking in batch, or misunderstanding the artifact's frame so the whole questionnaire grills the wrong target); in-system gates = grill-Q's entry-calibration gate + item-level ❌ mis-routing marker (see grill-Q SKILL/FORMAT rule 15). **Three boundaries** (re-stressed grill-boundary-canonical-w01): this criterion is a **routing criterion, not a truth criterion** — wrong cognition (material present but wrong, "thinks they know but knows wrong") belongs to the verification layer (D7 contradictions with reality / verify-before-asking), not this criterion (Q2); cognitive state is **proposed by the AI, confirmed by the human** — the AI never determines it alone (Q3); the scenario where the human enlists AI precisely because they **lack the task knowledge** (learning / exploration) is out of scope — the material exists on neither side; follow methodology §0's task-level processes (Q3 custom). **Wiring status**: ✅ wired (2026-08-19, re-stress adopted and executed) — philosophy §3.1's "cognitive states" row added; methodology §4.1 wiring sentence / §4.3 priority sentence / §3.3.1 pointer note / §8 item 25 landed.

## The skill family

The methodology's executable carriers, 11 core skills: design-questionnaire / grill-questionnaire / grill-with-docs / retro-questionnaire / long-running-agent / delegate + **action-questionnaire** (the confirm-list questionnaire: a detail-confirmation list before informal write actions, a lightweight prelude, admitted 2026-08-01) + **doctor-harness** (harness evolution governance: layering/migration/validation/traces, cross-cutting like delegate, admitted 2026-08-08) + **proj-overview** (human-readable project-mastery view generator: read-only derived, the derived-view route responding to metasystem bloat, [ADR-0026](../../harness/adr/0026-proj-overview-derived-view-route.md), admitted 2026-09-25) + **project-state** (project state machine: entity state + evolution tree + one-way projection + four assertions, the unified-state-model route, [ADR-0028](../../harness/adr/0028-project-state-skill-family-tenth.md), admitted 2026-10-28) + **host-bootstrap** (environment bootstrap guidance: seed-matrix-driven install / health-check / usage-guide trinity, cross-cutting tool type facing outward — the family's distribution channel toward new host environments, [ADR-0030](../../harness/adr/0030-host-bootstrap-skill-family-eleventh.md), admitted 2026-11-02). **grill retired 2026-08-19** (to `waste/skills/grill/`; its general × single-point niche is carried by grill-with-docs general mode, see [OD-12](../../harness/OPEN-DECISIONS.md)). This repository is its single source of truth ([ADR-0001](../../harness/adr/0001-source-of-truth.md)); the single entry routing, inputs / outputs / decision power / hard boundaries / handoff conditions are in [methodology_v5 §3.3.1](../docs/methodology/methodology_v5.md).

### Question dimensions quick reference (2026-08-19, retro skill-family W01 supplementary statement)

> Each skill's questioning/confirmation dimensions were scattered across the SKILL.md files, discoverable only by reading them one by one; they are aggregated here at the entry point for family discoverability. Dimension details are authoritative in each skill's skeleton files; this table is a guide only.
> **Sync pointer (2026-08-20, readme-revamp W01 Q2)**: when revising this table's dimension column, the README's "skill question/confirmation dimensions quick reference" table must sync (README is the guide copy; authority = this table).

| skill | Question / confirmation dimensions | Skeleton source |
|---|---|---|
| design-questionnaire | D0 problem-reframing check + layered skeletons (L0-vision includes second-order complexity offset + L1+/L2 on demand) + real-environment verification + unverified-assumption ledger + evidence-backed red-team shadow | [STAGE-SKELETONS.md](../../skills/design-questionnaire/STAGE-SKELETONS.md) |
| grill-questionnaire | Wave-1 strongest counter-case falsification upfront + fixed 9 dimensions D1–D9 (unstated assumptions / one-way doors / alternatives / failure modes / blind spots / verifiability / contradictions with reality / terminology consistency / second-order & long-term evolution effects) | [GRILL-SKELETON.md](../../skills/grill-questionnaire/GRILL-SKELETON.md) |
| action-questionnaire | lightweight D0 symptom/means check + implicit six-element skeleton (goal / input / output / constraints / boundaries / dependencies) + real-environment verification | each SKILL.md's "提取与核实" section |
| retro-questionnaire | methodology four sections (what went well / what went wrong and hypothesized causes / architectural drift / what was learned) + harness health-check + Action Items + evidence-backed red-team shadow | [RETRO-SKELETONS.md](../../skills/retro-questionnaire/RETRO-SKELETONS.md) |
| grill-with-docs | first-question D0 problem-reframing & first-principles check + no fixed skeleton (codebase-bound adds vocabulary challenge / code verification; general mode zero trace) | [SKILL.md](../../skills/grill-with-docs/SKILL.md) |
| long-running / delegate / doctor-harness | non-questioning (constraint system / delegation governance / harness governance) | each SKILL.md |
| proj-overview | non-questioning (read-only derived human-readable overview generation; no questionnaire, no adversarial dimensions) | [SKILL.md](../../skills/proj-overview/SKILL.md) |
| project-state | non-questioning (state machine: CRUD + projection + assertions; no questionnaire, no adversarial dimensions) | [SKILL.md](../../skills/project-state/SKILL.md) |
| host-bootstrap | non-questioning (environment bootstrap guidance; mode triage by three sources + granularity three tiers ask-the-human + unknown-host ask-the-human; no questionnaire, no adversarial dimensions; under [ADR-0033](../../harness/adr/0033-cross-host-meta-methodology-architecture.md)'s static/dynamic split, owns static primitive mapping + `realpath`-grouped `hb` fences) | [SKILL.md](../../skills/host-bootstrap/SKILL.md) |

## The methodology's three documents (ADR-0007)

methodology_v3's single file split into three independent files, each independently revisable (split finalized 2026-08-03/04; details in [ADR-0007](../../harness/adr/0007-methodology-three-way-split.md) and the [HLD](../../harness/design/hld-methodology-separation.md)):

- **The methodology file** = the complete exposition of "how" (processes / methods / disciplines; §0/§1–§5/§7/§8/§9 + appendices C/D); **canonical member**, retaining the "standalone / self-contained" claim.
- **The philosophy file** = the exposition of "why" (failure modes and information gaps / human-machine division of labor / meta-principles; v7 §1–§5); **canonical member** (belonging to "methodology claims").
- **The practice file** = the "how to use" operating guide (skill timing / tool conventions / context operation chains; quick start / §8 / appendices A·B / §7.4–7.6); **non-canonical**, revised via the lightweight process (small commits; exempt from OD-4 master-copy sync and the four-way lock checks).

After the split, "方法论" (methodology) is double-meaninged: the umbrella (the methodology system) vs one of the three documents (the methodology file) — the documents use "the methodology file" for the concrete file; "methodology" defaults to the umbrella.

- **Canonical review** (defined 2026-08-13, grill-Q philosophy-v5 W02 Q8 — previously the word appeared only in the philosophy header and OD-18, undefined) = the mandatory action before revising a canonical member (the methodology file + the philosophy file): grill-Q stress-testing (or line-by-line human review) + user approval; master-copy sync per [OD-4](../../harness/OPEN-DECISIONS.md). The current canonical philosophy file is v7; dual-file cross-governance per [ADR-0018](../../harness/adr/0018-canonical-dual-challenge-governance.md).
- **Canonical version-bump criteria** (2026-08-18, grill-Q first-principles W02 T5): **structural change is what bumps the version** — renumbering / section add-remove / thesis change / normative-priority change; content syncs, annotation additions, and wording fixes all go through **in-version revision** (a revision-log line in the file header, no bump). Retroactive note: content revisions after v5 / v7 (including 2026-08-18 first-principles W01's ten items, W02's five) are all in-version revisions, not retroactively renumbered; at the next bump, do the compatibility mapping and repository-wide citation review per ADR-0017.

## Harness terminology boundary

> First defined: 2026-08-13, from grill-Q philosophy-v5 W04.

- **Methodology harness** = the process-execution body composed of methodology documents, skill execution bodies, and decision/process traces; this project's `harness/` directory carries its designs, ADRs, and questionnaire products.
- **Runtime harness** = a runnable system coordinating Agent, Context, Model, Capability, Result, persistence, and recovery.
- **This project's scope** = this project provides the methodology harness, not the runtime harness; the shared name does not make them one implementation or one body of evidence.

## Evidence status and scope (2026-08-13, grill-Q philosophy-v5 W04)

> **N=1 single-subject qualifier (2026-08-18, grill-Q first-principles W01 Q9)**: all evidence in this repository is produced by a **single author + AI**; the philosophy's "independent human review" clause is currently unsatisfiable (no second person in the system; dual-file cross-challenging prevents drift, not shared blind spots) — external issues / PRs / adoption feedback serve as the proxy evidence source. Every status word below inherits this qualifier automatically.

> **AI same-source questioning qualifier (2026-08-19, grill-with-docs grill-skills dive A)**: the Grill family's questioner (AI) and the stress-tested artifact (often AI-drafted) are same-source — **the human's adjudication independence is within questions, not beyond them**: question coverage is decided by the AI; a shared blind spot that never becomes a question never reaches the human's adjudication (philosophy §4.1's L3 nested black box, isomorphically replayed at the stress-testing layer). Countermeasure follows the N=1 precedent: external issues / PRs / adoption feedback as the proxy evidence source. Revisit trigger = an external report of "rework caused by a grill-uncovered blind spot".

> **Known-gap note (2026-08-18, grill-Q first-principles W02 T4)**: the acceptance side's (humans reviewing AI output) **load management has no dedicated mechanism** — current countermeasures = 80/20 tiering + L3 risk tiering (both unquantified); review fatigue → rubber-stamping = the known entry point of trust hijacking. Revisit trigger = an instance of "human review passed, production incident" (shared with [OD-19](../../harness/OPEN-DECISIONS.md) trigger ②).

> **Survivorship-bias qualifier (2026-09-09, grill-with-docs Challenge-1 deep dive)**: progression stall of the shelving/abandonment type is a known measurement blind spot — for gradual-bleed shelving, the observation window often closes before data should have been collected. Countermeasure = the post-hoc death snapshot (frustrated/natural death determinable retroactively from objective repository state; see the "Progression-stall spectrum" section), but snapshot compliance is expected to be low (human factors: no one wants to do a retro when a project dies); expected destination = the blind spot persists, labeled only, not pretending to be measurable. Revisit trigger = the first post-hoc death snapshot actually happening, or a formal downgrade to "acknowledged blind spot, zero apparatus" when ≥2 project deaths pass with zero snapshots.

- **Normative requirement** = a boundary the methodology says should be followed; not equal to having been executed or verified.
- **Heuristic** = an empirical rule or analogy guiding judgment; not a statistical conclusion or discipline empiricism.
- **Pilot** = limited-scope exploration begun, results still to be re-checked against preset conditions; not a stable mechanism.
- **Provisional** = a design or interface written but explicitly marked pending; downstream must not rely on its long-term compatibility; differs from "pilot": a pilot is a process mechanism running, provisional is the artifact's content itself unsettled (introduced 2026-08-14, grill-Q methodology-improvement W01 Q10, following the peer-benchmark repo's provisional-design marker).
- **Verified** = a concrete assertion backed by explicit script, test-run, dogfood, or human-review evidence; must point to an evidence entry.
- **Unverified** = an assertion or device capability proposed but currently without sufficient evidence.
- **Known gap** = a part explicitly acknowledged to lack systematic countermeasures or independent evidence.
- **Audit-instrument status four-way split (v7 W01)** = "defined in spec / callable by the execution body / actually tested in this repository / adopters must wire"; the four answer, respectively, whether it should exist, whether it can be invoked, whether this repository has run it, and what adopting projects must add — none can impersonate another.

These status words apply only to core claims and the audit-instrument list. **This repository's evidence scope** is document/skill execution consistency and process governance — not proof of downstream development efficiency or quality causality; downstream effects must be dogfooded / retro-verified by the adopting projects themselves. Status governance and verification cards per [ADR-0016](../../harness/adr/0016-method-claim-assurance-contract.md).

**Unified claim-status template (v7)**: core claims and audit instruments are organized as "**claim → applicability → current status → minimal evidence → failure signal → revisit condition**". That order is the audit path, not a demand that every paragraph grow a table; the philosophy keeps the principles, and verification cards, test records, and concrete statuses live in the practice file or the `harness/` zone.

**Risk-triggered evidence-first (v7 W02)**: claims involving tool behavior, code behavior, external dependencies, or irreversible actions must carry the original source or reproducible command and output; unverifiable items are marked "unverified". Low-risk reversible actions may continue with status; high-risk or one-way-door actions pause and request human confirmation. Passing tests, a skill having run, or a document existing each cannot alone infer downstream effects or overall correctness.

## Claude Code (its position in this repository)

An attributive, naming the methodology's first practice carrier; not the repository's brand, not "exclusive". The methodology's ideas (dual pillars / five-stage loop / Grill) are tool-agnostic and portable; the execution body's evolution direction is established as **cross-host abstract intent + thin host adapter** ([ADR-0033](../../harness/adr/0033-cross-host-meta-methodology-architecture.md)), incrementally removing hardcoded single-host tool dependencies from existing skills ([OD-2](../../harness/OPEN-DECISIONS.md)).

## Cross-Host Meta-Methodology Terms (2026-12-06, grill-with-docs crystallization, ADR-0033)

- **Abstract intent & thin host adapter**: skill bodies state host-agnostic capability intents and fallback paths without hardcoding specific tool names; per-host primitive mappings live as data in the seed matrix and are injected into each host's global entry `hb` fence at bootstrap time, preserving byte-identical `SKILL.md` across hosts with zero build step.
- **Static primitive mapping ↔ dynamic runtime probing (paired disambiguation)**: static/dynamic split of host info (partially revising [ADR-0030](../../harness/adr/0030-host-bootstrap-skill-family-eleventh.md)) — inherent **static primitive mappings** (interactive ask tool / subagent & parallel primitives / entry-doc name / skills paths) belong to `host-bootstrap`'s seed matrix; machine-version-dependent **dynamic runtime probing** (e.g., whether the local hooks runner actually fires) stays with `project-state`'s host profile.
- **Project governance tier**: a one-line declaration in a downstream project's entry doc (e.g., the project-level `hb` fence in `AGENTS.md`) choosing **light / standard / strict** governance (falling back to file-existence heuristics when omitted), so the entire skill family scales automatically and never imposes heavy meta-governance on small projects when all skills are installed globally.
- **Dual-layer deterministic gate**: cross-tool guardrail split — the **baseline layer** runs on tool-agnostic `git hooks` + standalone CLIs (enforcing desensitization, assertions, and tests before commit/push); the **optional enhancement layer** uses host-native Agent Hooks for in-session interception (blocking disallowed writes or reminding on stop).
- **Brownfield code discovery**: an onboarding pre-step for existing codebases — scanning source code first to extract current architecture, build/test commands, conventions, and a minimal glossary, confirmed by the human before entering normal iteration.
- **Shadow incremental adoption (three-level resolution priority)**: shadow review runs concurrently with immediate delivery ("main questionnaire delivered at once + background de-biased shadow generation & reply → diff reaches human before landing"), with three operational parameters defined here: **hard deadline** = cutoff by which the diff must reach the pre-landing confirmation point; **pre-landing confirmation point** = checkpoint after the processing report before writing adopted defaults to disk; **pre-landing review item** = an item surfaced for optional review without forcing full re-answers if a diff arrives late ("shadow in progress" is a status label, not a formal term). The questionnaire tail carries an "Incremental Adoption Zone" (`- [ ] 改采影子 #<N>` / `- [ ] 转下波 #<N>`, unticked `[ ]` by default) and "Overall Missed Blind Spots". Resolution obeys strict 3-level priority: **custom text > main-zone defaults + non-conflicting tail shadow overrides > explicit conflict prompt to human** (🔴 one-way doors always require an explicit recheck highlight; late-arriving diffs trigger a single confirmation via the host structured-questioning primitive or numbered plain-text fallback).

## Desensitization

This repository's content has had the author's project names / paths / personal identifiers removed (release gate per [OD-1](../../harness/OPEN-DECISIONS.md); check script [scripts/desensitize.py](../../scripts/desensitize.py)). The "项目A / 项目B …" (Project A / Project B …) in archived questionnaires are desensitization placeholders.

## English Glossary (2026-08-23, i18n-support L1 contract)

> The single source of truth for terms used in the English mirror (`en/`) ([ADR-0025](../../harness/adr/0025-english-mirror-drift-governance-integration.md)); new translations = drafted by the agent, confirmed by the human, then entered here — translations follow this table, **self-translating per file is forbidden**. The first batch of high-frequency terms was extracted per file during the first-phase translations and confirmed in review; the Chinese definitions remain authoritative at their "definition anchor" — this table only adds the translated names. Consistent with the philosophy document's precedent of bilingual term juxtaposition (WAI/WAD).

| 术语 (zh, canonical) | EN | Definition anchor |
|---|---|---|
| 镜像(发布镜像) | release mirror | [OD-10](../../harness/OPEN-DECISIONS.md) — the skill release/distribution-copy sense; **not to be conflated** with "translation mirror" below (disambiguated 2026-08-23) |
| 英文镜像 | translation mirror | [ADR-0025](../../harness/adr/0025-english-mirror-drift-governance-integration.md) — this repository's `en/` translation-mirror tree (i18n-support feature); the Chinese source is the sole canonical, English is one-way derived |
| 翻译义务清单 | TRANSLATABLE | [i18n-check.py](../../scripts/i18n-check.py) — the commitment set for the en-mirror drift check ("entering the list incurs a translation obligation", growing per phase); formerly "翻译白名单". **Not the same as** delegate's "下放白名单" or sync-check's "EXCEPTIONS 例外白名单" — bare "whitelist" wording is deprecated (disambiguated 2026-08-23, grill-Q Q8) |
| 双支柱 | two pillars | this file's "Dual pillars" section |
| 以信息为核心 | Information as the Core | this file's "Dual pillars" section (pillar one) |
| 驾驭工程 = AI × 软件工程 | Engineering Mastery = AI × Software Engineering | this file's "Dual pillars" section (pillar two) |
| 信息流转 | information flow | this file's "Pillar-one terminology layering" section |
| 有效上下文 | effective context | this file's "Pillar-one terminology layering" section |
| 信息真空 | information vacuum | this file's "Pillar-one terminology layering" section |
| 幻觉式自作主张决策 | hallucinated self-directed decisions | this file's "Pillar-one terminology layering" section (background-absence entry) |
| 5 环节闭环 | five-stage loop | this file's "Five-stage loop" section |
| skill 家族 | skill family | this file's "Skill family" section |
| 横切 | cross-cutting | this file's "Five-stage loop" section |
| 对抗压测 | adversarial stress test | this file's "Grill family" section (grill-Q D1–D9) |
| 逃生舱 | escape hatch | each SKILL.md's answering rules (the 🤔 de-risking protocol) |
| 单点深钻 | single-point deep dive | this file's "Grill family" section (single-point deep-dive family) |
| 单向门 | one-way door | each questionnaire's "one-way-door items are never pre-ticked" rule |
| 三区模型 | three-zone model | README's "Repository structure (three-zone model)" section |
| 最小采用切片 | minimal adoption slice | README's "Minimal adoption slice" section |
| 生产车间 | production workshop | README's "Minimal adoption slice" section / CLAUDE.md's repository positioning |
| 复盘 | retrospective | this file's "Five-stage loop" section (retro-Q) |
| 凸出想法 | salient idea | this file's "Extrinsic-lens concept separation" section (translation pending confirmation) |
| 冷读者测试 | cold-reader test | this file's "Extrinsic-lens concept separation" section (translation pending confirmation) |
| 介质自觉 | media awareness | this file's "Extrinsic-lens concept separation" section (translation pending confirmation) |
| 传播把手 | slogan / symbol | this file's "Extrinsic-lens concept separation" section (translation pending confirmation) |
| 脱敏 | desensitization | this file's "Desensitization" section |
| 信息断层 | information gap | this file's "Pillar-one terminology layering" section |
| 机制层 / 度量层 / 症状层 | mechanism layer / metric layer / symptom layer | this file's "Pillar-one terminology layering" section |
| 判断性决策 | judgment-type decision | this file's "Human-machine division-of-labor terms" section |
| 纯执行类决策 | pure-execution decision | this file's "Human-machine division-of-labor terms" section |
| 认知状态三态 | three cognitive states | this file's "Grill family" section |
| 双向门 | two-way door | the de-risking protocol's gate-type table (methodology §4.4) |
| 降风险协议 | de-risking protocol | methodology §4.4 |
| 层闸门 | layer gate | design-Q's layer-gate protocol |
| 环节 | stage (main-path) | methodology §3 |
| 正交(可插入) | orthogonal (insertable) | methodology §3.3 |
| 治理性偏差 | governance-level deviation | [ADR-0021](../../harness/adr/0021-design-implementation-deviation-governance.md) |
| 契约优先 | contract-first | methodology §5.3 sequencing discipline |
| 时序纪律 | sequencing discipline | methodology §5.3 |
| 未验证假设台账 | unverified-assumption ledger | design-Q STAGE-SKELETONS §1 |
| 证据前置 | evidence-first | methodology §3.3.2 |
| 爆炸半径 | blast radius | grill-Q D4 |
| 失败模式 | failure mode | methodology §8 / philosophy §5 |
| 批量问卷族 | batch questionnaire family | this file's "Grill family" section |
| 单点深钻族 | single-point deep-dive family | this file's "Grill family" section |
| 嵌套黑盒 | nested black box | this file's "AI black box" section (L3) |
| 信任劫持 | trust hijacking | this file's "AI black box" section |
| 潜伏沉积 | latent accumulation | philosophy §4.3 |
| 失控放大 | loss-of-control amplification | philosophy §4.3 |
| 元原则 | meta-principles | philosophy §5 |
| 情境意识 | situation awareness | philosophy §1 (Endsley) |
| 认知负荷 | cognitive load | philosophy §1 (non-convertible with effective context) |
| 潜伏条件 | latent conditions | philosophy §4.3 (Reason) |
| 验证卡 | verification card | [ADR-0016](../../harness/adr/0016-method-claim-assurance-contract.md) |
| 不可裁剪治理核心 | non-negotiable governance core | [ADR-0019](../../harness/adr/0019-methodology-nonnegotiable-guardrails.md) |
| 影子模式 | shadow mode | philosophy §3.2 ([OD-13](../../harness/OPEN-DECISIONS.md)) |
| 决策分层 | decision tiering | methodology §4.5 |
| 铁律(不可违反) | iron rules (inviolable) | each SKILL.md's "Iron rules" section |
| 工件 | artifact | grill-Q SKILL.md "Terms" section |
| 主流程 | main flow | each SKILL.md's "Main flow" section |
| 处理报告 | processing report | each SKILL.md step 4 |
| 小波阈值 | small-wave threshold | design-Q / grill-Q / action-Q / retro-Q SKILL.md |
| 落盘 | land (write to disk) | high-frequency across all SKILL.md (paired with "sediment immediately") |
| 压测 | stress test | grill-Q SKILL.md (D1–D9) |
| 关键声明清单 | key-claim list | grill-Q SKILL.md step 1 |
| 绿地子模式 | greenfield submode | grill-Q SKILL.md step 0 |
| 代码库绑定模式 | codebase-bound mode | grill-Q / grill-with-docs SKILL.md |
| 纯逻辑模式 | pure-logic mode | grill-Q SKILL.md step 0 |
| 判断权 | judgment rights | delegate SKILL.md iron rule 1 |
| 全权模式 | full-authority mode (`mode: full`) | delegate SKILL.md "Full-authority mode" section / OD-13 |
| 排除集 | exclusion set | delegate SKILL.md "Full-authority mode" section |
| 建议升级(权) | escalation-proposal right | delegate SKILL.md iron rule 2 |
| 只增不改 | append-only, never edited | delegate SKILL.md iron rule 4 |
| 治理历史 | governance history | each SKILL.md's header index line / ADR-0024 |
| 有意分叉 | intentional fork | each SKILL.md's header index line / FORK-NOTES.md |
| 引擎副本 | engine copy | each SKILL.md's supporting-info (OD-8) |
| 旧三件 | legacy trio (VISION/HLD/LLD) | design-Q / long-running SKILL.md |
| 层文件(LN 制) | layer files (LN naming) | design-Q / long-running SKILL.md |
| 五源读取 | five-source reading | retro-Q SKILL.md step 1 |
| 架构偏离 | architectural deviation | retro-Q SKILL.md (one of the four sections) |
| 一次一个功能 | one feature at a time | long-running SKILL.md §6 |
| 单次收尾面板 | single closing panel | design-Q SKILL.md step 5 |
| 收尾停点 | closing stop point | design-Q / long-running SKILL.md |
| 入口校准闸门 | entry-calibration gate | design-Q / grill-Q SKILL.md |
| 环境现实验证 | environment reality verification | design-Q / action-Q SKILL.md |
| 推进受挫 | progression stall | 本文件「推进受挫谱系」节(2026-09-09 起草,译名待人确认) |
| 返工事件 | rework event | 本文件「推进受挫谱系」节(三字段事件制) |
| 三字段事件制 | three-field event scheme | 本文件「推进受挫谱系」节 |
| 重构型 / 缝补型 | structural rework / patch rework | 本文件「推进受挫谱系」节 |
| 受挫死 / 自然死 | frustrated death / natural death | 本文件「推进受挫谱系」节 |
| 补测式死亡快照 | post-hoc death snapshot | 本文件「推进受挫谱系」节 |
| 人读派生视图 | human-readable derived view | [ADR-0026](../../harness/adr/0026-proj-overview-derived-view-route.md)——proj-overview 产物语义(只读派生、以源文件为准);human-confirmed 2026-09-25 |
| 认读第一入口 | first-reading entry (translated name pending human confirmation) | [ADR-0026](../../harness/adr/0026-proj-overview-derived-view-route.md)——PROJECT-OVERVIEW.md 定位语义:人重载上下文的第一入口;与 CLAUDE.md(偏 AI 会话)、README(偏对外采用)三入口各有侧重、允许重叠(2026-09-26 grill-proj-overview-v2 W01 Q7-B 入表) |
| 两类漂移 | two types of drift | this file's "Two types of drift" section (2026-09-25 grill-with-docs deep-dive crystallization) |
| 文件-文件漂移 | file-to-file drift | this file's "Two types of drift" section — the same fact written in multiple places falling out of sync |
| 文件-现实漂移 | file-to-reality drift | this file's "Two types of drift" section — documents lagging behind code/the project's actual state; single-sourcing does not eliminate it |
| 纠缠态 | entangled drift | this file's "Two types of drift" section — both types co-occurring, no way to tell which to trust; translated name adjudicated by the user 2026-09-25 |
| 项目状态机 | project state machine (translated name pending human confirmation) | [project-state-machine L0](../../harness/design/project-state-machine/L0-vision-project-state-machine.md) — the unified state-model layer: per-file entity state + evolution state tree + CRUD integration; existing status files (TODO / CHANGELOG / STATUS-LOG / PROJECT-OVERVIEW / feature_list) become its carriers / projections, adding no new record files; mechanical state derives from git, the state machine records only semantic state (2026-10-22 design-Q L0 project initiation, W00#1; schema details backfilled after L1 lands). **Disambiguation (2026-10-22 grill-project-state-machine W01 Q10)**: distinct in word family from [ADR-0016](../../harness/adr/0016-method-claim-assurance-contract.md)'s "method-level minimal state protocol" (the states of method **claims**: suspected-invalid → suspend-adoption → …) — this term refers to file / evolution state; the drift-repair path borrows its state semantics |
| 棕地 | brownfield (standard SE term) | [project-state-machine L0](../../harness/design/project-state-machine/L0-vision-project-state-machine.md) "project-shape fallback" item — paired with greenfield: all existing-stock projects, subdivided into two adoption-level sub-levels "governed / ungoverned" (2026-10-22 W01-Q4 adjudication "two shapes + adoption sub-levels", no third invented shape word). Reused 2026-11-02 by host-bootstrap as the health-check mode entry (brownfield if any of the three triage sources hits: host skills dir match / entry-doc hb fence / host profile); "pending human confirmation" removed (in actual use via the first en translation, grill W01-Q5) |
| 绿地模式 | greenfield mode | [host-bootstrap L0](../../harness/design/host-bootstrap/L0-vision-host-bootstrap.md) — the full-chain install mode (seven steps) when the target environment shows no trace of the family (none of the three triage sources hits); paired with brownfield (added 2026-11-02, F067) |
| 宿主 | host | [host-bootstrap L0](../../harness/design/host-bootstrap/L0-vision-host-bootstrap.md) / [ADR-0030](../../harness/adr/0030-host-bootstrap-skill-family-eleventh.md) / [ADR-0033](../../harness/adr/0033-cross-host-meta-methodology-architecture.md) — the AI coding tool environment that runs this skill family (entry doc / skills paths / tool primitives vary by host); 2026-12-06 ADR-0033 static/dynamic split: static tool primitive mappings belong to the seed matrix, while local runtime effectiveness probing remains with the state machine's host profile (added 2026-11-02, F067; revised 2026-12-06) |
| 落装 | host bootstrap | [host-bootstrap L0](../../harness/design/host-bootstrap/L0-vision-host-bootstrap.md) — the umbrella action of installing the skill family onto a target host environment (skills distribution + entry-doc hb-fence injection + usage guide, trinity); differs from bare "copy install" by including entry-doc injection and health-check semantics (ADR-0030) (added 2026-11-02, F067) |
| 种子矩阵 | seed matrix (HOST-MATRIX.json) | [host-bootstrap L1 §2.1](../../harness/design/host-bootstrap/L1-contract-host-bootstrap.md) / [ADR-0033](../../harness/adr/0033-cross-host-meta-methodology-architecture.md) — HOST-MATRIX.json: the data carrier of static host differences (entry doc / skills paths / static tool primitive mappings / verification status), data-not-logic; unknown hosts enter the matrix on the spot via probe + ask-the-human (starting unverified) (ADR-0030 decision 3; expanded 2026-12-06 by ADR-0033 to cover static primitive mappings) |
| 采用度 | adoption level (borrowing SE adoption semantics, translated name pending human confirmation) | [project-state-machine L0](../../harness/design/project-state-machine/L0-vision-project-state-machine.md) "project-shape fallback" item — how deeply a project has taken up this methodology (governed / ungoverned), orthogonal to the greenfield / brownfield shape dimension; a project moving from ungoverned to governed = an adoption-level transition, not a shape-word change (2026-10-22 W01-Q4) |
| 三档遗忘 | three-tier forgetting (disposition dimension) | [ADR-0031](../../harness/adr/0031-iron3-information-loss-layering.md) — the **disposition** tiering of information carriers: soft forgetting (mark stale / down-weight / fold, reversible) / hard forgetting (moved out of the live-doc area, waste/ + retirement-ledger trail, explicit human adjudication) / thorough forgetting (git history cleared too, desensitization / security scenarios only). Cross-referenced at first mention with "three-level triage" (diagnosis dimension): first diagnose what the problem is, then pick the disposition tier (added 2026-11-02, destructive-update) |
| 判定三级 | three-level triage (diagnosis dimension) | destructive-update [L1 contract §5](../../harness/design/destructive-update/L1-contract-destructive-update.md) — the **diagnosis** tiering of duplicate-function findings: (a) dual-write single-sourcing (wording-aligned, not functional overlap) / (b) functional overlap (destructive only when all three conditions hold: same-problem objects + change-in-one-requires-sync-in-other + survivor-covers-all-scenarios) / (c) niche routing disambiguation. Cross-referenced at first mention with "three-tier forgetting" (disposition dimension): triage gives the verdict, tiers give the means (added 2026-11-02; grill W01-Q9 paired-disambiguation adjudication) |
| 不可破坏清单 | non-destructible list | [ADR-0031](../../harness/adr/0031-iron3-information-loss-layering.md) decision 3 — the never-hard-forgotten negative-space boundary: current canonical body text / ADR decisions & rationale / users' verbatim questionnaire answers / the desensitization map (added 2026-11-02, destructive-update) |
| 影子增量采纳(3 级解析优先级) | shadow incremental adoption (three-level resolution priority) | this file's "Cross-Host Meta-Methodology Terms" section + design-Q/retro-Q `PROCESSING-RULES.md` — shadow runs in parallel after immediate delivery (covering operational parameters "hard deadline / pre-landing confirmation point / pre-landing review item"; "shadow in progress" is a status label only); tail adoption & blind-spot checkboxes stay unticked by default; resolves as "custom text > main defaults + non-conflicting shadow overrides > human prompt on explicit conflict" (added 2026-12-08, F090; extended 2026-12-11, engine Q10-D) |
| 交互工件 | interactive artifact | this file's "Readability baseline · Two-tier applicability" section + `global-agents-language` L0 — AI-generated output that the human reads and uses on the spot to make choices/ticks (e.g., questionnaires, confirm-lists, layer files, pending processing reports), never bypassed by project record-tier exemptions (added 2026-12-11, global W01 Q9-B) |
| 读者与用途制 | audience-and-purpose tiering | this file's "Readability baseline · Two-tier applicability" section — tiering principle judging readability enforcement at delivery time by who reads the output and for what purpose, replacing legacy file-type tiering (added 2026-12-11, global W01 Q9-B) |
| 强制档 / 不强制档 | mandatory tier / non-mandatory tier | this file's "Readability baseline · Two-tier applicability" section — human-decided/comprehended outputs belong to the mandatory tier; pure logs, ledgers, machine-oriented engine specs, and archived questionnaires belong to the non-mandatory tier (added 2026-12-11, global W01 Q9-B + engine Q1-D) |
| 双模信息架构(冷热与模态三分野) | dual-modality information architecture (hot/cold & three-modality split) | this file's "Dual-modality information architecture" section + [ADR-0034](../../harness/adr/0034-dual-modality-info-architecture-and-overview-v3.md) — separate human-read hot entries, AI/audit cold ledgers & shared contracts by consumer limits (added 2026-12-11) |
| D0 问题重定义检视 | D0 problem-reframing check | this file's "Four epistemic & stress-test guardrails" section + [ADR-0035](../../harness/adr/0035-four-epistemic-guardrails-and-intent-routing.md) — pre-gate separation of preset means/symptoms vs. real goals to catch XY Problem (added 2026-12-11) |
| D9 二阶与长期演化影响 | D9 second-order & long-term evolution effects | this file's "Four epistemic & stress-test guardrails" section + [ADR-0035](../../harness/adr/0035-four-epistemic-guardrails-and-intent-routing.md) — trace cross-module ripples, behavior distortion, net complexity & long-term maintenance cost (added 2026-12-11) |
| 复杂度对冲原则 | complexity-offset principle | this file's "Four epistemic & stress-test guardrails" section + [ADR-0035](../../harness/adr/0035-four-epistemic-guardrails-and-intent-routing.md) — any new recurring rule/gate/artifact must state added friction and removed/merged offsets (added 2026-12-11) |
| 有据反方红队(事前验尸) | evidence-backed adversarial red team (pre-mortem) | this file's "Four epistemic & stress-test guardrails" section + [ADR-0035](../../harness/adr/0035-four-epistemic-guardrails-and-intent-routing.md) — start from the premise that the plan fails to find counterexamples & simpler paths with evidence (added 2026-12-11) |
| 四大自然意图导览 | four-intent human navigation | this file's "Four epistemic & stress-test guardrails" section + [ADR-0035](../../harness/adr/0035-four-epistemic-guardrails-and-intent-routing.md) — Think clearly / Poke holes / Get it built / See the whole board (added 2026-12-11) |

> Second batch, 31 entries (from the methodology/philosophy/practical/OPEN-DECISIONS/CONTEXT translations): proposed per file batch and **confirmed by human review (2026-08-25)**; landed in the zh table above (single source) and mirrored here. Third batch, 28 entries (from the 8 SKILL.md translations): **confirmed by human review (2026-08-26, spot-check waived)**; cumulative 80 entries. Batch 4 of 4 entries (from the host-bootstrap admission, first en translation of its SKILL.md) plus 1 brownfield note removal, pending human review (2026-11-02, F067). Batch 5 of 3 entries (from the destructive-update canonical revision batch: three-tier forgetting / three-level triage / non-destructible list, paired disambiguation), confirmed by human review (2026-11-02, F071).

## Appendix: Cross-Host Refactoring Codes & CLI Reference

> Placed in a dedicated appendix separate from the main glossary (2026-12-08 cross-host-meta-methodology grill-W01 Q8-B ruling) for quick lookup during the refactoring period and easy retirement afterward; does not replace main glossary entries.

### Module Codes (M1–M7)

| Code | Module | Core Responsibility | Batch |
|---|---|---|---|
| **M1** | Host Adaptation & Entry Topology | Expand `HOST-MATRIX.json` static primitives, keep single-source 4 abstract capability phrases in `ENTRY-TEMPLATES.md`, render `realpath`-grouped global/project `hb` fences | Batch 1 |
| **M2** | Skill Bodies & Budget Purity | Strip hardcoded single-host tool names and broken links from all 11 skills, archive 6 legacy files, add `scripts/skill-budget-check.py`, split oversized `SKILL.md` files, and wire three-tier trimming | Batches 1–2 |
| **M3** | Cross-Repo Scripts & Count Restore | Package `state-db`/`state-check`/`harness-check` into `skills/*/scripts/` without repo-local assumptions (`DB_VERSION=2`), leave thin `stderr` wrappers at repo root, restore `audit-check` counts | Batch 1 |
| **M4** | Dual-Layer Deterministic Gates | Cross-tool `git hooks` baseline dispatcher + `.local` chaining and optional native Agent Hooks templates | Batch 3 |
| **M5** | Object Layer & Objective Impl Anchor | Integrate brownfield discovery into existing flow, migrate `long-running-agent` to `./harness/` with `verification` evidence, refresh derived views on close, run multi-host combat loop | Batch 4 |
| **M6** | Dual-Entry Shadow Incremental UX | Add tail incremental adoption + missed blind spots, 3-level resolution priority, and late-arrival confirmation in `design-Q`/`retro-Q`; align 3 existing `FORK-NOTES.md` | Batches 1–2 |
| **M7** | Self-Bootstrap & In-Flight Closeout | Atomically move `CONTEXT`/`OPEN-DECISIONS` into `harness/`, merge `AGENTS.md`/`CLAUDE.md` to single source, close in-flight items | Batches 1–2 |

### Batches 1–2 Stage Codes (P0–P5 ↔ Feature)

| Stage | Feature | Key Deliverables |
|---|---|---|
| **P0-1** | `F081` | Cache filtering in `skills-sync-check.py` + archive 6 legacy `docs/` files + clear 4 host copies + tick `questionnaire-readability` TODO |
| **P0-2** | `F082` | Land `global-agents-language` prose independently into shared `~/.claude/CLAUDE.md` and standalone `~/.codex/AGENTS.md` |
| **P1-1** | `F083` | Package 3 generic scripts into `skills/*/scripts/` + `DB_VERSION=2` safe rebuild + `--repo-root` + root `stderr` thin forwarders |
| **P1-2** | `F084` | Restore counts & dual `feature_list` conflict check in `scripts/audit-check.py` + sync `HARNESS-RULES` §3/§6 |
| **P2** | `F085` | Single atomic move of `docs/{CONTEXT,OPEN-DECISIONS}.md` into `harness/` + `AGENTS.md`/`CLAUDE.md` merge + close `OD-25` |
| **P3** | `F086` | Probe 4 host `primitives`, upgrade matrix/templates, render `realpath`-grouped global `hb` fences & repo `- 治理档位: 严格` |
| **P4a** | `F087` | Add `scripts/skill-budget-check.py` budget/purity gate + 8-group `--selftest` |
| **P4c** | `F088` | Update canonical `design-Q` shadow incremental adoption + diff-sync `retro-Q` + update 3 `FORK-NOTES.md` |
| **P4b** | `F089` | Migrate provenance into 11 `CHANGELOG.md` first + split 5 oversized `SKILL.md` (≤9.5 KiB) + apply 4 abstract phrases/3 tiers/purity + sync 4 hosts |
| **P5** | `F090` | Update `CONTEXT` appendix + batch-translate & `--stamp` `en/` + 7 verification gates + 5 `/tmp` isolated tests + governance closeout |

### 5 Core Script CLI & Exit-Code Reference

| Script Path | Root Probing Option | Key Subcommands / Flags | Exit Codes |
|---|---|---|---|
| `skills/project-state/scripts/state-db.py` | `--repo-root` (explicit > git > upward `harness/` > `cwd`) | `init [--rebuild]` / `register` / `update` / `retire` / `batch-scan` / `query --sql` / `export` / `re-import` / `--selftest` | `0` ok / `1` init denied / `2` constraint or dual `feature_list` conflict / `3` missing / `4` query denied / `5` export error / `6` re-import denied |
| `skills/project-state/scripts/state-check.py` | `--repo-root` or positional path (mutually exclusive) | `--verbose` / `--changes` / `--selftest` | `0` clean / `1` reminders only / `2` blocking errors (incl. dual `feature_list`) |
| `skills/doctor-harness/scripts/harness-check.py` | `--repo-root` or `./harness` (mutually exclusive) | `--json` / `--strict` / `--selftest` | no `--strict`: `0` (missing dir `1`); `--strict`: `0` clean / `1` violations / `2` bad args |
| `scripts/skill-budget-check.py` | `--repo-root` or positional path | `--json` / `--strict` / `--verbose` / `--selftest` | `0` clean / `1` warn only (`--strict` escalates) / `2` blocking errors |
| Root `scripts/{state-db,state-check,harness-check}.py` | Pass-through | Pass-through arguments | Preserves target exit code; deprecation notice sent only to `stderr` |
