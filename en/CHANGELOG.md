---
lang: en
en-source: CHANGELOG.md
zh-hash: ba59ccac2d8d
---

[中文](../CHANGELOG.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](docs/CONTEXT.md). Incremental protocol: each new zh entry ships with its en counterpart (append-only mirror).

# Changelog

> The single record of repository-level, externally visible changes (migrated from the README's "release notes" section, 2026-08-20).

> **Recording rules**: this file is the single record of repository-level, externally visible changes — every change **perceivable to adopters** (skill behavior / artifact structure / methodology content) must be recorded; purely internal repository governance (questionnaire archiving, link repairs, etc.) is not. Reverse-chronological. Skills carry no independent version numbers; this file is the only window for perceiving `skills/` changes.

## design-Q→long-running handoff goes plan-first (skill behavior change, 2026-10-29)

- **Closing-handoff semantics change**: the handoff between design-questionnaire's closing panel question 4 and long-running-agent §5.4 changes from "straight into the implementation phase after the stress test" to "into the **planning segment** only" — reverse-derive feature_list.json and persist it, writing no implementation code; after planning completes, an **implementation stop-point inquiry** (four options: continue in this session / continue after compacting context / implement in a new session (recommended) / hold off for now) lets the human decide whether, and in which context, to enter implementation. Motivation: by the stress-test close of a heavy session the context is already bloated, while the implementation phase rebuilds from files on disk anyway (long-running §5.3) — once planning is persisted, starting a fresh context costs nothing; the multi-threaded preparation-mode semantics are unchanged (= the planning segment's multi-threaded superset). en mirrors translated in the same batch.

## project-state admitted: the 10th skill + the project state machine lands end to end (2026-10-28, project-state-machine)

- **Skill family 9→10 (skill behavior change)**: `project-state` (project state machine, cross-cutting infrastructure type, [ADR-0028](../harness/adr/0028-project-state-skill-family-tenth.md)) admitted — file-level entity state (role/lifecycle + git-derived freshness) + the evolution state tree (unique mainline pointer) + host capability probing; CRUD in two primitive groups embedded into design-Q / long-running / retro-Q / doctor-harness main flows (P4 integration, engine untouched). Family-count wording synced repo-wide (CLAUDE / philosophy_v7 / practical_v1 / README / methodology §3.3.1 / CONTEXT, zh & en).
- **Mainline-status single-sourcing (artifact structure change)**: the TODO header and CLAUDE status section are henceforth the state machine's projection zones (psm fences, no hand edits; update via conversation or hand-editing harness/state/state.json); new scripts/state-check.py with four assertions (projection consistency · blocking / count single source · reminder / registration rate · reminder / feature_list↔tree · blocking, exit 0/1/2); audit-check.py's count check migrated and deleted ([ADR-0027](../harness/adr/0027-unified-state-model-projection-oneway.md); OD-30/31 closed).
- **Hooks field result**: the ZCode desktop's configuration-file hooks runner measured dead in the current version (P0 triple evidence); the hook track degrades to mainline carrying, with the fixture left in place for plug-in re-verification. en mirrors translated in the same batch.

## README gains an "Epilogue" section: a question never asked aloud (2026-10-18)

- **A closing "Epilogue" section added to the README** (README content change): in a 2026-10-18 session the author asked the AI "is there a deeper question I keep circling but have never asked aloud"; the AI answered from this repository's own records (challenge report / ODs / archived questionnaires), and the answer — condensed at the author's direction — now closes the front page: the core question "Can I actually trust you?" (the epistemological scale: every device for verifying the AI was written by the AI) + three pieces of supporting evidence (nearly all nine skills are trust devices / challenge #2 of the challenge report unanswered since 2026-09-08 / the OD-13 DOGFOOD object-level exam taken exactly once) + the closing loop (the question itself is the live scene of challenge #5's reversed information gap; human judgment first). The en mirror ships in the same batch.
- Incidental stock fix: the zh/en README TOC lines for "What you now have" / "Changelog" reordered to match the body.

## howtospeak stress-test revision batch: README promise-style rework + methodology reading route and media awareness (2026-10-18, grill-howtospeak)

- **README promise-style rework** (W01 Q1/Q5/Q10, approved drafts): the "What this is" section gains a salient one-sentence quote block ("the root of AI rework is the information gap; manage the information — align, persist, never lose — and rework disappears while discipline gets cheap") and an empowerment-promise line; the "minimal adoption slice" section gains a what-you-get line up front; a "What you now have" closing section + TOC line is added before "Notes" — opening promise and closing takeaway now mirror each other.
- **Methodology v5 two version-internal revisions** (canonical, human-review + user-approval channel): a "Reading route" added at the top (W02 Q7-B); a "media awareness" block added after the §5 intro (random medium → single source of truth / linear medium → checkpoint restatement / derived medium → source wins, W01 Q7-B; gathers persisting / progress files / derived views into one teachable principle).
- **Readability governance first batch landed** (W02, OD-32): CONTEXT gains a "readability baseline" section (three criteria as an ISO-informed borrowing + two-tier applicability + a variation clause allowing clarifying restatement at critical points) + terminology-governance extensions (three style principles + a definition-first hard rule for terms); OD-32 gains the ownership map and the one-vote-out rule.
- **Cold-reader test lightly institutionalized** (OD-33 closed): run the methodology retelling before canonical version bumps and the entry test after major README changes, as a checklist reminder rather than a hard DoD gate; both cold-AI pilots (README entry + methodology retelling) passed with zero information loss.
- Supporting (internal governance, one-line summary): new OD-32/OD-33, the CONTEXT "extrinsic-lens concept separation" section, two TODO maintenance disciplines (validation-overdue / rolling archive), W01 archived under howtospeak/; details in the archived questionnaire's processing report.

## Skill-system audit fix batch: unified full-text archival across four skills, etc. (2026-09-27, skill-audit)

- **Questionnaire-engine D34 closure (adopter-visible change to archival artifacts)**: design-Q / grill-Q / retro-Q / action-Q now uniformly append the **full processing report** (per-question destinations / anomalies / escape-hatch handling / next-wave candidates / coverage) to archived questionnaires, with a summary section retained at the top — the 2026-08-20 single-sided revision is now synchronized across all four copies; archival retrospection granularity is consistent.
- **grill-with-docs file-structure examples unified to the harness layout** (single/multi-context trees moved from `docs/adr/` to `harness/adr/`, matching ADR-FORMAT; OPEN-DECISIONS placement per HARNESS-RULES §6 with the OD-25 exception noted).
- **long-running-agent gains a fixed governance-closeout block** (non-trimmable: TODO checkbox + CHANGELOG/STATUS-LOG entries) — mechanizing the F052 lesson against stale mainline status.
- **retro-questionnaire gains downstream handoff** (feature-level new needs from Action Items → propose design-Q / grill-Q; action-Q before landing).
- **Questionnaire engines gain a "pre-revision check" section** (all four PROCESSING-RULES: before editing an engine file, diff the other three copies — synchronize or declare, never silently diverge).
- **action-questionnaire drops the deprecated "preview" wording** (×3, residue of ruling Q15's rename to confirm-list).
- Accompanying internal governance in one line: seven count/status drifts fixed (CLAUDE.md status section / README zh+en / philosophy_v7 / practical_v1 / CONTEXT table), new gate `scripts/audit-check.py`, bidirectional scanning in `skills-sync-check.py`, new OD-30/31; per-item detail in the archived questionnaire processing report and [harness/design/skill-audit/](../harness/design/skill-audit/).

## proj-overview v2: first-reading entry + governance-file summary (2026-09-26, ADR-0026 revision note)

- **Skill spec upgrade** (two-layer design-Q + nine-question grill-Q stress loop): audience widened from "the owner's amnesia recovery" to "any developer"; the artifact's positioning upgraded to the **first-reading entry** (where a human's context reload begins; with CLAUDE.md leaning AI sessions and README leaning external adoption, the three entries each have an emphasis); a **governance-file summary duty** added (every ADR/OD entry on one line with a source link — ADR summaries = direct quote or tight paraphrase of the decision section's first sentence, no cross-section synthesis; OD status read directly from the source field, AI classification forbidden); the ≤ 250-line hard cap abolished (the derived nature is the constraint: line count grows linearly with the source-file surface + typed self-check); all mermaid graphs forced vertical TD; a three-tier reading guide (3-minute recovery / 15-minute framework / lookup); DFS chains switched to dynamic selection (mainline/backlog/just-closed, 3–5 chains).
- **Supporting governance**: all 29 OD entries gained a status field (open 8 / watching 11 / closed 10; status now mandatory when writing ODs); methodology §3.3.1 routing-row description synced + revision-log line (canonical in-version revision); README / CLAUDE.md existing descriptions synced + two en mirrors retranslated; CONTEXT gains the term "first-reading entry" (认读第一入口). View regenerated: 230 lines, eight sections (full tables of 26 ADRs + 29 ODs).
- **Acceptance**: the amnesia test now targets v2 (window recalculated from 09-26; the three questions ride the 3-minute reading tier); the v2 dogfood feedback template's three questions pre-seeded in DESIGN.md.
- **Landing-spot revision (same day, 2026-09-26)**: the artifact moved from `harness/PROJECT-OVERVIEW.md` to the **repo root** `PROJECT-OVERVIEW.md` (alongside README/CLAUDE/TODO — first-reading-entry discoverability first, user adjudication); HARNESS-RULES §6 category landing spot synced with a doctor-harness CHANGELOG entry; methodology §3.3.1 row path synced (in-version revision); all in-view links recalculated (0 broken).

## 9th skill added: proj-overview, the human-readable project-mastery view (2026-09-25, ADR-0026)

- **New `skills/proj-overview/`** (cross-cutting tool type; pure generation, no interaction): scans the project's structural / governance / functional file surfaces (three-tier graded reading) and generates a single read-only derived view, `harness/PROJECT-OVERVIEW.md` — five linear sections (positioning / structural panorama / decision threads / status snapshot / DFS deep chains) + mermaid relationship graphs (one BFS hierarchical-decomposition pass + one DFS functional logic-chain pass), ≤ 250 lines, overwrite-style regeneration. **The positioning adopters will notice**: harness files previously carried a dual duty, human-read and AI-read — AI context rebuilding needs rigorous, detailed source files, while a human entering from a different point in time needs a cognition-friendly view; this skill derives the "human-read" duty into a one-page mastery view (adds no source of authority; the source files govern).
- **Snapshot contract**: the current-status snapshot = the project's status-tracking file header (the TODO header) as the single authoritative source; the AI never ghost-writes it; when the header clearly disagrees with recent git activity, the human is prompted to update first.
- **Governance linkage**: HARNESS-RULES section 6 gains the "human-readable derived view" artifact category (loose drift, not covered by checks); the methodology §3.3.1 routing table gains a row (in-version revision); the en mirror ships in the same batch; all "8 core skills" wording repo-wide updated to 9.
- **First validation of the artifact**: this repository's first view has been generated (135 lines, 4 graphs render-verified); final acceptance = the amnesia test (human-judged, ≥ 3-day window).

## i18n first phase complete: full English-mirror chain delivered (2026-08-26, ADR-0025)

- **First-phase translation surface closed**: the top-level `en/` mirror tree, 15 files all green (README + the methodology trio + CONTEXT + OPEN-DECISIONS + 8 SKILL.md files + this CHANGELOG; docs/LICENSE is an en-native notice file, not counted); the `en/skills/` link policy = engine / governance-history files point to the Chinese originals (L1 §1.4); grill-with-docs runs under the special-case clause (English body verbatim, only residual Chinese translated).
- **Changes perceivable to adopters**: the repository is now readable as a complete English tree (Chinese remains the single authoritative source; on conflict, Chinese governs); `scripts/i18n-check.py`'s TRANSLATABLE obligation list closed out via stage-by-stage expansion (README → the five docs files → skills/*/SKILL.md → CHANGELOG.md); the English-side incremental protocol = each new CHANGELOG entry ships with its en counterpart (append-only; this entry is the first dual landing).
- **Terminology**: the CONTEXT "English Glossary" section totals 80 entries (first batch 18 / second 31 / third 28); translations follow that table — per-file self-translation is forbidden.

## i18n kickoff: English mirror started (2026-08-23, ADR-0025)

- **This entry = a revisit trace**: readme-revamp (2026-08-20) had decided "no English README (listed as a future option, to be revisited when external demand appears)" — this user-initiated i18n kickoff (feature-i18n-support) met the trigger condition, and that decision was formally overturned (see the [readme-revamp design-doc note](../harness/design/readme-revamp/L0-vision-readme-first-impression.md) and [ADR-0025](../harness/adr/0025-english-mirror-drift-governance-integration.md)).
- **Changes perceivable to adopters**: the repository gains a top-level `en/` English-mirror directory (Chinese is the single authoritative source; English is a one-way derivative); a language-switch line at the top of the root README; and a new `scripts/i18n-check.py` (English-mirror drift check: missing mirror / orphan / stale / missing markers / broken link, five classes; the fourth manual pre-commit gate). Translation proceeds in phases: the first phase covered README, with the methodology trio / CONTEXT / OPEN-DECISIONS / the 8 SKILL.md files / CHANGELOG following in batches; historical versions (archive/) and internal-governance products are not translated.

## skill evolution (2026-08-20, governance-history split + dual-side shape division, ADR-0024)

- **Each skill gains a `CHANGELOG.md` (governance history, held only by this repository)**: all dated ruling-provenance annotations moved out of SKILL.md, which now keeps only current rule values + a one-line header index — **SKILL.md resident-context density improved** (pillar one landing on the repository's own shape); the three questionnaire skills also gain `FORK-NOTES.md` (intentional-fork declarations, identical on both sides). Design decisions remain in each `DESIGN.md` (converged into a pure decision table).
- **Dual-side standing shape division (install-shape change)**: `~/.claude/skills/` (user-global) becomes the **distribution-clean shape** — only SKILL.md + engine/template files + FORK-NOTES, no longer DESIGN.md / CHANGELOG.md (works out of the box, no evolution noise); this repository's `skills/` = the workshop-complete shape. For already-installed users: the global side's DESIGN.md/CHANGELOG.md were removed with the upgrade; all history remains in this repository (zero information loss; doctor-harness hands-on details are held privately in the global side's `DOGFOOD-LOG.md`).
- **Supporting mechanisms**: `skills-sync-check.py` upgraded with class rules (history-layer files existing project-side only = legal; DESIGN/CHANGELOG are history layer); the project CLAUDE.md's iron rule 8 semantics updated accordingly; `harness/STATUS-LOG.md` created to carry the repository's internal state history (CLAUDE.md's status section slimmed to a 3-line snapshot).

## README revamp + release notes moved out (2026-08-20)

- **README upgraded to the external first-impression shape**: "the 8 core skills" went from a one-line table to card form (per skill: positioning / triggers / outputs / core dimensions or mechanisms); a new "skill questioning/confirmation dimensions quick reference" table (authority = CONTEXT's "questioning dimensions quick reference" section; the README is a navigation copy); the minimal adoption slice promoted to its own heading; section order reorganized + lightweight badges.
- **Release notes moved to this file**: all historical entries of the README's "release notes" section migrated to the repository-root CHANGELOG.md (GitHub recognizes it automatically); the README's original spot keeps only a one-line link. Recording rules unchanged.
- **Accompanying drift fixes**: three grill-retirement leftovers in practice §8.3 + the sync pointer at the CONTEXT quick-reference section head (F035).

## skill evolution (2026-08-19, grill-family governance day: retirement + spec revisions + boundary mechanisms)

- **grill retired, family 9 → 8**: `/grill` removed (into `waste/skills/grill/`, recoverable); its "general × single-point deep-dive" niche is carried by grill-with-docs' new **general mode** (not codebase-bound + zero trace; entry confirmation + mid-course switch-back double fallback). Adopters with grill installed: uninstall it; use grill-with-docs directly for general questions.
- **Lightweight mode (action-Q / grill-Q / design-Q)**: for light tasks the AI proposes and the human decides, walking a slimmed pipeline (tiered research / small-wave direct asking / no archiving) with "preliminary conclusions first + light human verification"; the don't-assume / verify-first iron rules are not waived by lightness.
- **grill-Q anti-misframe mechanisms**: entry-calibration gate (before questioning, confirm with the human the "artifact-understanding summary + key-claim list + stress-test focus") + a per-question ❌ misframe annotation (≥ 2 questions marked in the same wave → stop the wave and re-calibrate the frame) + blocking escape hatches can divert to a grill-with-docs single-point deep dive + a processing-report quality-signals section.
- **SKILL.md layering principle established** ([ADR-0023](../harness/adr/0023-skill-md-layered-slimming.md)): rules stay in SKILL, lessons move to DESIGN; only the same mistake recurring ≥ 2 times earns a permanent promotion; progressive enforcement.
- **In-version canonical revisions** (no version bump): philosophy §3.1's routing table gains a "cognitive states" row (the two-family routing anchor); methodology §4.1/§4.3 wiring (three cognitive states + conflict-of-criteria priority + when in doubt, the stricter reading). Re-stress-tested via grill-boundary-canonical-w01 (9 questions, [archived questionnaire](../harness/questionnaires/archive/_misc/grill-boundary-canonical-w01.md)).

## skill evolution (2026-08-19, dual-side sync institutionalized)

- **Skill dual-side sync check online**: new [scripts/skills-sync-check.py](../scripts/skills-sync-check.py) — after changing either `skills/` (this repository) or `~/.claude/skills/` (user-global), run the check before committing, **0 violations or no commit**; the script is check-only and picks no side — which side is right is a semantic judgment, always the human's (ruling-exception whitelist built in). Background: the 2026-08-18 bidirectional merge (9-skill reconciliation + 8/14 revisions back-ported) exposed a "fixed in-project, missed in-global" gap; institutionalized closure.

## skill evolution (2026-08-16/17, design-Q layered LN revamp)

- **design-Q artifact structure upgraded to LN naming**: the VISION/HLD/LLD trio → **LN layered design** — L0-vision (the goal layer) always present, L1+/L2 added dynamically on demand, the legacy trio demoted to alias compatibility; the skeleton enhancements (HLD/LLD discrimination rules + anti-simplification minimum-contents + collapse tiers) retained, see [ADR-0022](../harness/adr/0022-design-questionnaire-digital-levels.md).
- **doctor-harness takes over layered governance**: HARNESS-RULES gains section 7 (LN layout / guide block / legacy exemption) and section 8 (legacy-structure restructuring flow + old-set migration map); this repository's existing design suites (the repo/ trio) git-mv'd through an LN-migration drill.
- **Full-loop closure**: F027–F034 all green (end-to-end tests passed); DOGFOOD case 1 user-verified; the first retro document produced (retro-questionnaire's first run).

## methodology_v5 (2026-08-14, methodology section-continuity and contract-first)

- **Methodology file upgraded to v5**: continuous numbering §0 through §9 across the body (the v4 mapping table at the file top) + repository-wide reference review; §4.3 (old §5.3) two-family table adds action-Q; §5.3 (old §7.3) adds "sequencing discipline" — contract-layer changes must **update the canonical design first, then continue irreversible actions** (ADR-0021 generalized).
- **Accompanying items**: CONTEXT gains normative navigation and the "provisional" status word; the same round kicked off the design-Q digital-levels revamp, dogfood definition disambiguation, and the 704-line methodology audit (see [TODO.md](../TODO.md)).
- **Version disposition**: v4 kept in [`docs/methodology/archive/`](../docs/methodology/archive/) as the historical master.

## v7 (2026-08-14, philosophy as an independent article and dual-file governance)

- **Philosophy file upgraded to v7**: the body unified into continuous sections §1–§5, an independent reading entry added, with the v3 old-section mapping, compatibility aliases / redirection notes, and historical questionnaire/ADR traceback retained; the terminology boundary between the methodology harness and the runtime harness added.
- **Honest governance boundaries**: the current known-gap status, the first three disciplines' minimal entry/exit templates, and the rework / de-blackboxing proxy indicators explicitly marked as reflection prompts rather than effect verification or automatic acceptance gates.
- **Version disposition**: v6 kept in [`docs/methodology/archive/`](../docs/methodology/archive/) as the historical master, v7 becoming current canonical; philosophy and methodology (upgraded to v5 the same day) are governed as peer canonical dual files under [ADR-0018](../harness/adr/0018-canonical-dual-challenge-governance.md).

## v6 (2026-08-13, philosophy governance evolution)

- **Philosophy file upgraded to v6**: on top of v5's safety-science fourth-discipline view and "de-blackboxing AI", a full-text reading route and section transitions; §8.6 clarified as "the methodology's own governance loop", with a unified claim-status template and a discipline governance roadmap.
- **Governance evolution path**: systems/requirements engineering, epistemology and measurement science, configuration management/QMS, cognitive science/HCI, knowledge management/organizational learning, information security/threat modeling, formal methods, cybernetics/decision theory mapped onto governance mechanisms, minimal artifacts, and entry conditions — without turning them into mandatory process for a personal project.
- **Version disposition**: v5 kept in archive as the historical master; v6 was current canonical, now succeeded (and archived together) by v7.

## v5 (2026-08-11, philosophy thesis restructure)

- **Philosophy file upgraded to v5**: added **§8 the safety-science view: de-blackboxing AI** (the fourth-discipline view; the black-box three-level definition + orthogonal to pillar one + three risks + consolidating existing auditable-instrument countermeasures + the WAI/WAD elastic boundary); the top-of-file discipline mounts expanded to four (human factors / software engineering / operations research / safety science); the meta-principles failure-mode table gains "black-box trust hijacking". v4 to archive.
- **Discipline-mount layering** ([ADR-0014](../harness/adr/0014-discipline-mapping-strategy.md)): the philosophy body mounts only "thesis-core disciplines"; CONTEXT's "project discipline map" carries the panorama (systems engineering / CM / QMS / PM / KM / cognitive science + the security / reliability / resilience terminology trichotomy).
- **A complete write→review→implement loop**: grill-Q philosophy-v4 (W01/W02, 18 revisions) → discipline-mapping → grill-with-docs (6 de-blackboxing crystallizations) → design-Q (VISION/HLD/LLD + [ADR-0015](../harness/adr/0015-deblackbox-anchor.md)) → design-suite stress test (10 revisions) → long-running drafting (commit 530d0f4).

## skill evolution (2026-08-08, doctor-harness the 9th skill)

- **Harness evolution-governance skill online**: organizes the harness zone (layering / migration / validation / record-keeping); rules authority [HARNESS-RULES.md](../skills/doctor-harness/HARNESS-RULES.md) (ADR-0012/0013); validation script [scripts/harness-check.py](../scripts/harness-check.py) (three checks: naming regex / ADR number continuity / archive location).
- **Archive subdirectories**: 41 archived questionnaires migrated by feature/topic into 10 subdirectories under `harness/questionnaires/archive/`, with a [README index](../harness/questionnaires/archive/README.md).
- **Format feedback landed**: single-wave questionnaire cap 10, small-wave (direct Q&A) threshold 3, unified across the four copies (design-Q / grill-Q / retro-Q / action-Q); new [MIGRATION-FLOW](../skills/doctor-harness/MIGRATION-FLOW.md) migration-process doc.

## skill evolution (2026-08-07, design-Q spec cleanup)

- **Landing paths back to the hardcoded `harness/`** (2026-08-07, Plan R withdrawn; see [ADR-0011](../harness/adr/0011-abandon-plan-r-hardcode-harness.md)): questionnaire/ADR landing paths for design-Q + grill-Q/retro-Q/action-Q + long-running are **all hardcoded to `<project root>/harness/`** (design/ + questionnaires/ + adr/); CONTEXT/OPEN-DECISIONS/TODO are project-inherent files, paths untouched.
- **design-Q skeleton enhancements**: HLD/LLD discrimination rules (phase-invariant vs incremental + the two-sentence discriminators) + anti-simplification minimum-contents (H1–H5/L1–L5, 10 items, constraining content not just structure) + collapse tiers. design-Q skeleton only; not spread to grill/retro/action.

## v4 (2026-08-05)

- **Methodology + philosophy upgraded to v4**: audience narrowed to the **individual developer**; pillar two gains the mechanism-layer thesis ("no guardrails → AI output quietly degrades"); the philosophy file disciplined (human-factors engineering / software engineering / operations research — three views).
- **Terminology version note**: all 8 terms **retained** (no rewording), with discipline-reference annotations + the three-condition gate for new terms added (see the [CONTEXT terminology-governance section](docs/CONTEXT.md)); old skill copies need no term migration, but landing paths (harness/) and normative priority follow this repository.
- **Repository structure**: harness/ (design docs + archived questionnaires) and docs/ (project files) physically separated; AGENTS.md added (Codex entry routing).
- **Normative priority**: methodology claims (canonical) > ADR > CONTEXT terms > skill specs > practice (see [CLAUDE.md](../CLAUDE.md)); v3 kept as the historical master.
