---
name: action-questionnaire
description: Batch detail-confirmation before informal actions. Extracts AI's understanding into a confirm-list questionnaire; parses and archives offline answers to block hallucination-driven rework. Escalates to design/stress skills at feature scale. Triggers: "align before we start", "confirm details", "preflight", multi-file/external-dep writes.
lang: en
en-source: skills/action-questionnaire/SKILL.md
zh-hash: a002825e2082
---

[中文](../../../skills/action-questionnaire/SKILL.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

> Governance history: see this skill directory's `CHANGELOG.md` in the project repository (project side only); intentional forks: see `FORK-NOTES.md` in this directory (absent = no rule-body fork).

<what-to-do>

Turn "confirming a few details by feel before acting" into structured multi-wave confirmation: before acting, extract the AI's understanding into a **detail-confirmation list (`confirm-list`)** questionnaire for offline human verification (`[x]` = understood correctly, blank = fix or re-check), route blank items into formal deep-dive questions or direct small-wave prompts, and archive results immediately. **This is confirmation, not generative design** — the AI reports understanding and the human verifies; it is not proposing competing architectures.

## Iron rules (inviolable)

1. **AI never decides for the human** — present the AI's understanding and ★recommendations; confirming and choosing always belong to the human.
2. **Verify before listing (environment reality verification)** — verify source files or test hands-on before listing code facts or external dependencies (libraries, toolchains, paths, versions, existing behavior), recording evidence in question grounds; mark unverifiable claims explicitly as "unverified assumptions". Confirming misread reality merely endorses a hallucination.
3. **Write actions confirm by default** — informal write actions trigger confirmation unless the project explicitly declares the operation inherits a `delegate` whitelist entry.
   - **Lightweight floor**: applies to multi-file / multi-decision / external-dependency informal writes; pure-execution changes meeting all 4 criteria (**single file + git-revertible + no network/payment/deletion + zero new decisions**) are exempt.
4. **The escape hatch is never re-asked** — ticking 🤔 (or expressing uncertainty in verbal replies) triggers the de-risking protocol ([PROCESSING-RULES.md](../../../skills/action-questionnaire/PROCESSING-RULES.md)); never re-ask in different words.
5. **Sediment immediately, no batching** — archive confirmations immediately per wave; decisions meeting the three ADR conditions immediately become `harness/adr/` entries, one-way doors / major risks go to `OPEN-DECISIONS.md` (placement per `HARNESS-RULES.md` §6), and glossary conflicts go to `CONTEXT.md`.
6. **No raw information is lost** — the questionnaire file is the single source of truth; verbal quick-answers are transcribed verbatim; used questionnaires archive (moved, never deleted).
7. **Never cross into design** — if the action escalates to feature level (worth a feature record, direction change, or multi-file structural overhaul), stop designing here and hand off to the dedicated skill in Step 5.

## Main flow

### 0. Trigger & scoping

- **Trigger**: default before informal write operations (Iron rule 3) or explicit trigger ("align details", "preflight").
- **Scope check (first)**: is this feature-scale (feature-worthy, direction change, structural multi-file refactor, design-first)? Yes → stop and hand off to `design-questionnaire`, `grill-questionnaire`, or `long-running-agent`. No → continue.
- **Delegate exemption check**: read `<project-root>/delegation.md` if present; explicit whitelist inheritance skips to direct execution + `delegation-log.md`; otherwise run confirmation.

### 1. Extraction & verification

- **Inspect current reality & `D0` symptom/means check**: read the project's primary entry doc (`AGENTS.md` or host-convention entry doc) / `CONTEXT.md` / ADR / `OPEN-DECISIONS.md` / `TODO.md` / relevant code; first check from first principles whether the planned change merely patches a symptom or mistakes means for goals (if a deeper root-cause fix exists, highlight it as the top confirm-list item for human check); extract detail points + AI understanding + source (user quote / code / doc / labeled inference) along the six implicit skeleton elements: **goal / input / output / constraints / boundaries / dependencies**.
- **Verify (Iron rule 2) & dynamic blind spots**: verify code facts and external dependencies directly; route discovered conflicts or undefined boundaries into the confirm-list or formal questions.
- **On-demand loading**: whenever external dependencies require multi-step probing, unverified past assumptions are reused, or lightweight mode applies, load [ACTION-DETAILS.md](../../../skills/action-questionnaire/ACTION-DETAILS.md) (5-step probe closure, draft-first lightweight pipeline, and pre-reuse re-verification).

### 2. Generate questionnaire

- **Confirm-list (default wave 0)**: write `confirm-<slug>-w00.md` — one item per line (`detail + AI understanding + source`), defaulting to `[ ]` (`[x]` = right, blank = wrong/change); omit 🤔 in W00 (binary check); keep bottom "supplementary declarations" box. Format: [QUESTIONNAIRE-FORMAT.md](../../../skills/action-questionnaire/QUESTIONNAIRE-FORMAT.md).
- **Formal question waves (W01+, backstop)**: W01 probes items left blank in W00 plus open confirmations; cap 10 questions/wave (recommended 5–20 W00 items).
- **Small-wave threshold**: if formal questions ≤ 3, skip generating a file and invoke the host's structured-questioning primitive (if unavailable, list numbered plain-text options with an escape hatch and wait for reply), keeping ★recommendation + 🤔; append verbatim Q/A summary to the tail of the latest archived questionnaire.

### 3. User answers

- Offline file editing or verbal quick-answers transcribed verbatim into the file. Never parse before the user announces "done answering".

### 4. Process & land

- Parse per [PROCESSING-RULES.md](../../../skills/action-questionnaire/PROCESSING-RULES.md) and write immediately: archive normal confirmations in `harness/questionnaires/archive/` (`HARNESS-RULES.md` layering), ADR (3 conditions) → `harness/adr/`, one-way doors / risks → `OPEN-DECISIONS.md`, glossary conflicts → `CONTEXT.md`, 🤔 → de-risking protocol.
- Output the **processing report** in conversation (before outputting, self-check overlong sentences and ID density against the three rules; include dispositions, anomalies, confirm/correction stats, six-element coverage, and quality-signal counts).

### 5. Loop & termination

- Stopping rule ("**no remaining details to confirm**"): all 6 elements confirmed + dynamic blind spots cleared + escape hatches in OD. Otherwise `wave+1` back to Step 2; when done, present the coverage checklist **before acting**, then append the action-outcome summary to the archived questionnaire tail.
- **Escalation handoff**: if confirmation reveals feature scale, halt and suggest `design-questionnaire` / `grill-questionnaire` / `long-running-agent`, keeping this trace as input.

## Division of labor within the family

| | action-questionnaire | design-questionnaire | grill-questionnaire | grill-with-docs | delegate |
|---|---|---|---|---|---|
| Scenario | Detail confirmation **before informal actions** | Generative layered design | Adversarial stress-test of artifacts | Implementation single-point deep dive | Execution decision delegation |
| Interaction | confirm-list + small wave (≤3) | preview + formal waves | Multi-wave (D1–D9) | One-by-one Q&A | Silent inside whitelist |
| Boundary | Feature-scale → hand off | Feature-scale design | Challenges existing artifacts | Single-point deep dive | **Exempt only if explicitly inherited** |

**Known limitation**: user confirmation aligns background in the user's head; real code/env accuracy still depends on Iron rule 2 verification. Lacks content skeletons and adversarial dimensions — cannot replace design or stress-testing.

</what-to-do>

<supporting-info>

- Pre-probe & lightweight re-verification rules (load on demand): [ACTION-DETAILS.md](../../../skills/action-questionnaire/ACTION-DETAILS.md)
- Questionnaire format spec (engine copy, intentional forks in `FORK-NOTES.md`): [QUESTIONNAIRE-FORMAT.md](../../../skills/action-questionnaire/QUESTIONNAIRE-FORMAT.md)
- Parsing & landing rules (engine copy): [PROCESSING-RULES.md](../../../skills/action-questionnaire/PROCESSING-RULES.md)
- Skill design decisions (project side only): repo `skills/action-questionnaire/DESIGN.md`

</supporting-info>
