---
name: delegate
description: Project-level governance for delegating pure-execution decision classes. Manages project-root delegation.md and append-only delegation-log.md; autonomous execution only inside active whitelist, escalation proposal outside, never judgment rights. Triggers: "delegate", "delegation", setup/revoke, view log.
lang: en
en-source: skills/delegate/SKILL.md
zh-hash: 2438e70d001e
---

[中文](../../../skills/delegate/SKILL.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

> Governance history: see this skill directory's `CHANGELOG.md` in the project repository (project side only); intentional forks: see `FORK-NOTES.md` in this directory (absent = no rule-body fork).

# delegate · Decision-Class Delegation

> Make "delegate routine decisions to the AI while humans keep judgment rights" governable, auditable, and revocable.
> Origin: host project OD-23 (delegate pilot and controllability verification); pilot edition — report feedback there.

## Document quick index

| Concern | Lookup entry |
|---|---|
| Template & init | [templates/delegation-template.md](../../../skills/delegate/templates/delegation-template.md) (enabled in strict/standard tiers; skipped in lightweight when omitted) |
| Whitelist & forbidden zones | § Main flow 2 (whitelist active → autonomous + immediate log; check sensitive-term map before commits; unlisted → log in "pending delegation list") |
| Delegation panel & quick ask | § Main flow 3.5 (process at natural stop points: ≥4 items batch panel / ≤3 items invoke host structured-questioning primitive) |
| Revocation, log & full-authority | § Main flow 3–4 & "Full-authority mode" (revocation condition stops immediately; `delegation-log.md` is append-only) |

## Iron rules (inviolable)

1. **Judgment rights are never delegated** — product, engineering, security, and merge judgment belong permanently to humans; this skill handles only execution-layer decision classes.
2. **No self-classification by AI** — unlisted decision points always go to the human; the AI may only propose escalation.
3. **Forbidden zones win** — if a decision touches both whitelist and never-delegate zone, treat it as forbidden.
4. **Log every case, never batch** — write to `delegation-log.md` immediately upon each autonomous choice; append-only, never edited.
5. **List changes require human initiation** — only humans authorize whitelist edits (recorded in `delegation.md` Changelog). **Sole machine-writable exemption**: frontmatter `defer_counters` (event counters only; humans may reset, machine never overwrites human-edited values).
6. **Revocation wins immediately** — hitting a per-entry revocation condition flips that class to `suspended` on the spot; when `enabled: false`, ask the human for everything.

## File conventions

| File | Role | Nature |
|---|---|---|
| `<project-root>/delegation.md` | Whitelist, forbidden zones, revocation triggers, switch (`enabled`/`mode`), anti-nag counters (`defer_counters`), pending list, Changelog | Single source of truth; edits human-initiated (except `defer_counters`) |
| `<project-root>/delegation-log.md` | Auditable queue: one row per autonomous decision | Append-only log; never edited |

Both live under version control. Templates: [templates/](../../../skills/delegate/templates/).

## Main flow

### 1. init (project start or first enablement)

1. Read the project's primary entry doc (`AGENTS.md` or host-convention entry doc) and existing conventions; draft `delegation.md` from `templates/delegation-template.md` listing candidate classes with scope and revocation triggers.
2. **Human item-by-item review**: edit/confirm every class and every forbidden zone.
3. Record initial Changelog entry (human-initiated) and **create empty `delegation-log.md` (with table header) immediately**.
4. Before whitelist confirmation, ask the human for everything.

### 2. Daily execution (at a decision point)

1. Classify the point:
   - **In active whitelist** → act autonomously and write `delegation-log.md` immediately (class, decision, grounds, reversibility). For commit messages: self-check against the project's local desensitization map first — any hit blocks autonomous commit and escalates to human review.
   - **Touches forbidden zone** → never autonomous; hand to human per repo flow.
   - **Unlisted** → ask the human normally; if recurring, **propose escalation without interrupting**: append to the "pending delegation list" in `delegation.md` for batch review at natural stop points (§3.5).
2. Always check that `delegation.md` exists and `enabled: true` before acting; missing file or `enabled: false` means ask for everything.

### 3. Revocation

- **Single class**: revocation trigger hits (e.g., naming ambiguity 1×) → flip class to `suspended`, update Changelog & log, inform human clearly; only human action restores it.
- **Global**: human sets `enabled: false` (or verbally revokes) → immediately ask for everything and log in Changelog.

### 3.5 Delegation panel (batch stop point for pending escalation list)

- **Trigger** = natural stop points (retro / task close / layer gate) — never interrupt mid-flow.
- **Two tracks by queue size**:
  - **≥4 items → batch panel**: preview style (one line per item + occurrences) with **three states**: accept package / pick out specific items for deep dive / reject package & clear.
  - **≤3 items → quick ask**: invoke the host's structured-questioning primitive (if unavailable, list numbered plain-text options with an escape hatch and wait for reply) — binary accept/reject per item.
- Clear handled entries from the pending list and record approved additions or rejections in `delegation.md` Changelog.

### 4. Review (task end / retro)

- **Mandatory log check**: verify `delegation-log.md` exists (if missing, flag process gap, recreate, and backfill recoverable facts marked "post-hoc recovery").
- Summarize entry counts, class distribution, escalations, and revocations (**zero entries** must explicitly state "zero autonomous AI decisions this period").
- Bring metrics (escalation rate, post-hoc veto rate, misjudgment revocations, subjective fatigue contrast) back to host `OD-23`.

### 5. Preview documents (migrated to `design-questionnaire`)

Preview (`W00`) now lives exclusively inside `design-questionnaire`; `delegate` no longer maintains preview rules.

## List-change governance & full-authority mode (`mode: full`)

- Adding/changing/removing classes requires human initiation + Changelog entry (zero exceptions).
- **`mode: full` (challenger contrast mode, `strict` default)**: human-initiated toggle flipping whitelist semantics to an **exclusion set** ("executable unless listed in forbidden zones"). Unchanging floor: forbidden zones, **publish / pay / external comms / delete data**, judgment rights, and append-only logging all stay non-autonomous; read-only probes remain autonomous while classification still returns to human/exclusion rules; revocation wins immediately.

## Relation to other skills

- Orthogonal to `design-questionnaire` / `grill-questionnaire` (which govern human batch decisions); `delegate` governs which execution decisions stop interrupting humans.
- 🤔 escape hatch (one-off de-risking) does not substitute for permanent `delegate` whitelists.
