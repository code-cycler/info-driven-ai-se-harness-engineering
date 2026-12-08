# grill-with-docs Examples & Reference Layouts

> Loaded on demand from [SKILL.md](./SKILL.md) when formatting structured questions, creating `harness/` / multi-context directory layouts lazily, or reviewing session probing examples.

## 1. Structured Question Examples & Format

When asking questions via the host's structured-questioning primitive (or numbered plain-text list + escape hatch when unavailable):

### Candidate-answer question patterns
- "Which approach should we use?" -> List viable approaches as 2–4 concise options, marking `(Recommended)` on the first option when appropriate.
- "Is this X or Y?" -> Two options: `X` and `Y`.
- "How should we handle edge case Z?" -> List concrete fallback/handling strategies.
- "What's the scope of this feature?" -> List scope slices.

### Open-ended question pattern
Provide 2–3 "thinking direction" options that help structure the reply, letting the user pick a direction or type freely via the custom/`Other` channel.

### Interactive prompt formatting
- Use a crisp `question` prompt and short topic `header` (max 12 chars, e.g. `"Data Model"`, `"Edge Case"`, `"Naming"`).
- Give each option a short `label` (1–5 words) and a concise `description` explaining the concrete tradeoff.
- Use visual `preview` blocks when comparing code snippets, schemas, or ASCII layouts clarifies differences.
- Enable multi-select only when multiple options are genuinely valid at the same time.
- Always append `"🤔 Can't decide — defer/de-risk"` (ZH: `"🤔 我定不了 → 推迟/降风险"`) as the final option.

## 2. Codebase Layout Reference (Codebase-Bound Mode)

Create files **lazily** — only when the first resolved term (`CONTEXT.md`), first qualifying decision (`harness/adr/`), or first deferred decision (`OPEN-DECISIONS.md`) arises. `OPEN-DECISIONS.md` lives at `harness/` root when `harness/` exists, otherwise under `docs/` or beside `CONTEXT.md` (per `doctor-harness` `HARNESS-RULES.md` §6).

### Single-context repository
```
/
├── harness/
│   ├── CONTEXT.md
│   ├── OPEN-DECISIONS.md      ← deferred/provisional decisions + revisit triggers
│   └── adr/
│       ├── 0001-event-sourced-orders.md
│       └── 0002-postgres-for-write-model.md
└── src/
```

### Multi-context repository (`CONTEXT-MAP.md` at root)
```
/
├── CONTEXT-MAP.md
├── harness/
│   └── adr/                   ← system-wide decisions
└── src/
    ├── ordering/
    │   ├── CONTEXT.md
    │   └── harness/adr/       ← context-specific decisions
    └── billing/
        ├── CONTEXT.md
        └── harness/adr/
```

## 3. Domain Probing Dialogue Examples

- **Challenge against the glossary**: *"Your glossary defines 'cancellation' as X, but you seem to mean Y — which is it?"*
- **Sharpen fuzzy language**: *"You're saying 'account' — do you mean the Customer or the User? Those are different concepts."*
- **Discuss concrete scenarios**: Invent boundary cases around relationships and force explicit boundary definitions.
- **Cross-reference with code**: Verify user claims against the implementation immediately: *"Your code cancels entire Orders, but you just said partial cancellation is possible — which is right?"*
