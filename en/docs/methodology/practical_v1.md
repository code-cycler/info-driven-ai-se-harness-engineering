---
lang: en
en-source: docs/methodology/practical_v1.md
zh-hash: bbfd5864b2fa
---
[中文](../../../docs/methodology/practical_v1.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

# Practice · Cross-Host AI-Native Development Operating Guide (how to use)

> One of the products of the methodology's three-way split ([ADR-0007](../../../harness/adr/0007-methodology-three-way-split.md)): the **practice file** — the "how to use" operating guide (four natural intents / skill timing / cross-host tool boundaries / context operation chains). v1 line start (2026-08-04), updated 2026-12-11 per [ADR-0033](../../../harness/adr/0033-cross-host-meta-methodology-architecture.md) and [ADR-0035](../../../harness/adr/0035-four-epistemic-guardrails-and-intent-routing.md).
> **Non-canonical**: revisions take the lightweight process (small commits; exempt from OD-4 master-copy sync and four-way lock checks).
> Three-way relationship: methodology = [methodology_v5.md](methodology_v5.md) (the how); philosophy = [philosophy_v7.md](philosophy_v7.md) (the why); practice = this file (the how-to-use).

## §0 Four natural intents at a glance (minimal human entry)

The 11 self-contained skills remain distributed individually underneath; in daily work simply pick by your current intent instead of memorizing all 11 names:

| What you want to do | Natural intent | Trigger first | Core outputs |
|---|---|---|---|
| **Think clearly** | start an idea / align action details / deep-dive a blocker | `design-questionnaire` / `action-questionnaire` / `grill-with-docs` | D0 problem reframing confirmation, LN layered designs, glossary & decision records |
| **Poke holes** | stress-test an existing plan or draft | `grill-questionnaire` | Wave-1 strongest counter-case falsification + D1–D9 gap report (never edits artifacts) |
| **Get it built** | multi-session execution & pure-execution delegation | `long-running-agent` / `delegate` | `feature_list.json` + `progress.txt` + `delegation-log.md` |
| **See the whole board** | recover mastery, guard state against drift, health-check & retrospect | `proj-overview` / `project-state` / `doctor-harness` / `host-bootstrap` / `retro-questionnaire` | Dual MD/HTML overviews, `state.json` assertions, layout health-checks & retro improvements |

## Quick start: the skill workflow in one diagram

This series expounds the methodology core; the 11 cross-host skills are its execution bodies. A typical single feature path from idea to delivery:

```mermaid
flowchart TD
    A["💡 An idea"] --> B["🏗️ design-questionnaire<br/>D0 reframing + multi-wave questionnaire → LN design / ADR"]
    B --> C["🔍 grill-questionnaire<br/>Wave-1 falsification + D1–D9 stress test"]
    C --> D["🐶 dogfood self-verification<br/>(embedded artifact verification across tool/process work)"]
    D --> E["⚡ long-running-agent<br/>cross-session implementation → feature_list all green"]
    E --> F["📊 retro-questionnaire<br/>retrospective sedimentation + Action Items"]
    F -.->|new ideas / lessons| A

    G["🎯 grill-with-docs<br/>single-point deep dive during implementation (D0 + Q&A)"] -.->|insert at any stage| E
    H["⚙️ delegate<br/>delegating pure-execution decisions (cross-cutting)"] -.-> B
    H -.-> C
    H -.-> E
    I["📋 action-questionnaire<br/>detail confirmation before actions (lightweight prelude)"] -.->|before implementation| E
    J["🗺️ proj-overview / project-state<br/>dual mastery views & anti-drift state machine (cross-cutting)"] -.-> E
    K["🩺 doctor-harness / host-bootstrap<br/>repo-internal governance & multi-host install (cross-cutting)"] -.-> B
```

- **Triggering**: in supported hosts via slash commands (e.g. `/design-questionnaire`) or natural-language triggers in conversation (see each skill's `SKILL.md`).
- **Handoff protocol**: design-Q proactively proposes grill-Q at close; grill-Q proposes long-running for implementation at close; grill-with-docs (including general mode) and delegate can insert at any stage; action-Q is a lightweight prelude before designs enter implementation or action items land.
- **dogfood is not a standalone skill** — it is product self-verification embedded at each stage's close (see [methodology §3.2](methodology_v5.md), stage 3).
- Full loop optional — every skill works standalone; adapt per task type in [methodology §0](methodology_v5.md).

---

### 7.4 Context management

- Write frequently needed project background into the project entry doc (`AGENTS.md` / `CLAUDE.md`) or Memory.
- Persist intermediate conclusions from long conversations into Markdown promptly.
- At the start of each new session, feed relevant design docs and ADRs as context.

### 7.5 The context layer system ★ v2, five layers

v1 had four layers; v2 adds the **Skill layer** (the carrier that sediments the methodology into executable tools):

```mermaid
flowchart TD
    A["🌐 Global entry rule doc<br/>cross-project conventions & host hb fences<br/>auto-loaded in every session"]
    A --> B["📁 Project entry doc (AGENTS.md etc.)<br/>project-level rules & governance tier<br/>auto-loaded on directory entry"]
    B --> S["🧰 Skill (methodology execution body)<br/>reusable cross-host rule bundles<br/>loaded on demand when triggered"]
    S --> C["🧠 Memory<br/>persistent memory across sessions<br/>recalled on demand"]
    C --> D["📄 Session-landed Markdown<br/>current-task context<br/>referenced manually"]

    style A fill:#e1f5fe
    style B fill:#fff3e0
    style S fill:#fce4ec
    style C fill:#f3e5f5
    style D fill:#e8f5e9
```

| Layer | Typical location | What goes there | Loading |
| --- | --- | --- | --- |
| **Global entry doc** | Host-determined (see Appendix B & seed matrix) | cross-project norms & host primitive quick-ref (`hb` fence) | auto-loaded in every session |
| **Project entry doc** | `<project root>/AGENTS.md` (or host default entry) | project conventions, routing & `psm`/`hb` fences | auto-loaded on directory entry |
| **Skill** ★ | User-level or project-level skills directory | methodology execution bodies — cross-host rule packages & bundled scripts | on-demand trigger (slash command or natural language) |
| **Memory** | Host project memory directory | key decisions & experience persisted across sessions | recalled on demand |
| **Session-landed files** | in-project Markdown / `harness/` | design docs, decision records, intermediate conclusions | manual reference |

**Usage principle**: before writing, judge how broad a scope the information needs. Skills are cross-project global capabilities, distinct in kind from session/project files — hence their own layer.

### 7.6 Session recovery strategy

AI coding sessions do not run forever — context fills up, attention decays, tasks get interrupted.

**When to proactively open a new session**: context nears the effective ceiling (≈ 120k for 200k models, ≈ 400k for 1m models); conversation topic shifts fundamentally; the AI hallucinates or forgets earlier constraints.

**Overload countermeasure chain: sediment first, then compact** ★ v3 — host compaction squeezes dialogue history and risks losing design details. Always run **design-Q or equivalent to sediment decisions to disk (`L0–L2` / ADR / CONTEXT / archived questionnaires) before triggering host compaction or starting a new session**. After sedimentation, compaction loses only dialogue chatter, not decisions.

**New-session recovery checklist** (fed to the AI in order):

1. Project entry doc (`AGENTS.md`, auto-loaded) or mastery view `PROJECT-OVERVIEW.md`
2. Current stage design documents (`L0-vision` / `L1-contract` / `L2-build`)
3. Latest session-landed files
4. Current Git diff or unfinished task list (`harness/feature_list.json`)
5. One sentence: where we stopped last time and what to continue next

**Prefer long-running-agent for long projects**: recovery upgrades from "manually feeding the checklist" to rebuilding directly from disk (`harness/feature_list.json` + `harness/progress.txt` + archived questionnaires). See [methodology §3.2](methodology_v5.md), stage 5.

**On interruption, immediately**: write 3–5 lines of current progress as a "session snapshot" in Markdown and commit or stash uncommitted changes.

---

## §8 Cross-host practice essentials

### 8.1 Toolchain

| Tool | Minimum explanation / adaptation | Purpose |
| --- | --- | --- |
| AI coding host | Claude Code / ZCode / Codex / Antigravity, etc. | main dev environment (static primitives in `HOST-MATRIX.json`) |
| Skill family | 11 self-contained cross-host packages | methodology execution bodies (see §8.3) |
| Git | + local `git hooks` | version control, instant rollback & deterministic baseline gates |
| Markdown | — | carrier of all designs/decisions/records |

> Operating conventions for personal tools (PDF reading, image analysis, Markdown typesetting, etc.) belong in your global entry doc; see Appendix A.

### 8.2 Context and token management

An AI host's context window is not equal to "effective working space":

| Model context | Recommended effective ceiling | Behavior beyond |
| --- | --- | --- |
| 200k (e.g. Sonnet) | ≈ 120k tokens | forgetting early instructions, ignoring detail constraints |
| 1m (e.g. Opus) | ≈ 400k tokens | attention dilution, vague answers |

**Stay lean**: trigger host compaction or open a new session between stages; avoid feeding the whole codebase at once.

### 8.3 Skill timing ★ v2 classification table

The 11 independent packages grouped by the Four Natural Intents:

| Natural intent | Class | skill | Trigger timing | Typical scenarios |
| --- | --- | --- | --- | --- |
| Think clearly | **Confirm** | action-questionnaire | detail confirmation before informal actions | "align on this", "confirm the details", "preflight"; before multi-file writes |
| Think clearly | **Generate** | design-questionnaire | new project / feature design | "help me design this", "initialize the project design" |
| Think clearly | **Single-point** | grill-with-docs | implementation-phase single-point ambiguity (codebase-bound default; general mode leaves zero trace) | "is this technical choice sound?"; codebase-bound design/plan review |
| Poke holes | **Stress-test** | grill-questionnaire | stress-testing existing artifacts | "stress-test this ADR", "review this design", "find the holes" (offline batch) |
| Get it built | **Long-horizon** | long-running-agent | cross-session long projects | multi-session projects spanning context windows |
| Get it built | **Delegate** | delegate | decision delegation (pilot) | when pure-execution decisions pile up |
| See the whole board | **Master** | proj-overview | generate dual-format mastery views when lost or reloading | "project map", "I'm lost", "re-orient" |
| See the whole board | **State** | project-state | state-machine updates / drift repair (entities + tree + projection + assertions) | "state machine update", "state drift", "batch registration" |
| See the whole board | **Govern** | doctor-harness | harness layout / migration / validation | "where does this file go", harness cleanup |
| See the whole board | **Bootstrap** | host-bootstrap | multi-host install, health-checks & onboarding | "environment bootstrap", "host adaptation", "reinstall health-check" |
| See the whole board | **Retrospect** | retro-questionnaire | stage / project retrospective | "retro this stage", "what went wrong this time" |
| (External) | **Review** | code-review class | pre-commit / stage review | reviewing current diff |

**action-Q mechanism note** (added 2026-08-04): action-questionnaire is a **confirmation-list questionnaire (confirm-list)** countering AI's hallucinated self-directed decisions before informal actions ([methodology §1.1](methodology_v5.md) / (a)-type blind spots); feature-sized work escalates to design-Q / grill-Q / long-running.

**External tools** (invoked on demand): Playwright MCP (browser testing), Web Search / Web Fetch (docs/APIs), IDE diagnostics & Notebook execution.

**Principle**: skills are task-specific shortcuts — batch decisions go to the questionnaire family, while deep causal single-point ambiguities go to grill-with-docs ([methodology §4.2/§4.3](methodology_v5.md)).

#### L3 minimal independent-verification triage

| Situation | Minimum independent verification |
| --- | --- |
| AI-written oracle / tests | human reviews the tests themselves so they don't bless the bug |
| User-playable artifact | human actually plays/tests the UX; AI self-assessment alone is insufficient |
| One-way-door operations (deletion / release / payment / external publishing) | human confirmation before execution + post-check of real effects |
| Ordinary code with independent oracle | run objective tests + risk-based human review |
| Pure-execution reversible items | pre-declared sampling re-checks allowed |

### 8.4 Permission management

| Policy | Description |
| --- | --- |
| **Project-level permissions** | allow read-only and test commands (`git status`, tests, `ls`) |
| **Shell commands** | read-only allowed; destructive/publish (`rm`, `git push`, `npm publish`) stay confirmed |
| **External tools / MCP** | frequent read-only diagnostics allowed; external writes keep confirmation |
| **Global vs project** | general rules go global; project rules go project config |

> Permissions balance safety and speed; `delegate`'s emergency kill switch also honors the permission boundary.

---

## Appendix A: Tool operating conventions (cross-references)

| Convention | Summary |
| --- | --- |
| PDF reading selection | read text-layer PDFs in batches (≥ 10 pages); render scanned PDFs before vision/OCR; never read page-by-page |
| Image analysis | prefer visual inspection or remote URL; check size & format bounds |
| Markdown typesetting | avoid half-width `~` for ranges; use en dash `–` for numbers/times, "to" in prose |
| File version naming | forbid `final`/`new`/`copy`; increment `_v1`/`_v2` sequentially |
| Retired directories | ignore `waste/`, `deprecated/`, `archive/` during searches |

---

## Appendix B: Typical cross-host paths for the five context layers

Full primitive mapping lives in `skills/host-bootstrap/HOST-MATRIX.json`:

| Layer | Claude Code | ZCode | Codex | Antigravity |
| --- | --- | --- | --- | --- |
| Global entry doc | `~/.claude/CLAUDE.md` | `~/.zcode/AGENTS.md` | `~/.codex/AGENTS.md` | `~/.gemini/GEMINI.md` |
| Project entry doc | `<root>/CLAUDE.md` (thin pointer to `AGENTS.md` recommended) | `<root>/AGENTS.md` | `<root>/AGENTS.md` | `<root>/AGENTS.md` |
| Skill ★ | `~/.claude/skills/<name>/` | `~/.zcode/skills/<name>/` | `~/.codex/skills/<name>/` | `~/.agents/skills/<name>/` |
| Memory | host project memory dir | host project memory dir | host session/global notes | host brain & session artifacts |
| Session-landed files | `<root>/harness/` or design `*.md` | same | same | same |
