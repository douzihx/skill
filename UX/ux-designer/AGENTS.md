# UX Designer — Complete Agent Rules (v2.0)

Compact reference compiling all priority rules and operational protocols for `ux-designer`.

---

## Priority 0: Surface Mode & Pre-Code Framing (CRITICAL)

> Full details: [references/surface-modes.md](references/surface-modes.md) · [references/shape-protocol.md](references/shape-protocol.md)

- Classify every surface first: **Persuade** | **Operate** | **Read** | **Experience**.
- Match aesthetic ambition to mode: bold/memorable for `Persuade`/`Experience`; restrained/scannable/predictable for `Operate`/`Read`.
- For ambiguous or new features, run **Shape** first: ask 2–3 targeted questions per round (1 round default), confirm a compact Design Brief (including real data ranges and edge states), and stop before visual styling or code.
- Separate **`PRODUCT.md`** (product truth, audience, verified facts) from **`DESIGN.md`** (visual tokens & component rules).

---

## Priority 1: User Research (CRITICAL)

> Full details: [rules/research.md](rules/research.md)

- Ground decisions in behavioral evidence, not opinions (*"Walk me through the last time you..."*).
- Synthesize across 5–8 participants via affinity mapping; build 3–5 data-backed personas.
- **Anti-Patterns:** Demographic-only personas · Leading/hypothetical questions · Unreferenced personas.

---

## Priority 2: Accessibility (CRITICAL)

> Full details: [rules/accessibility.md](rules/accessibility.md)

- **Perceivable:** Contrast ≥4.5:1 (normal text), ≥3:1 (large text); descriptive `alt` text; never use color as sole indicator.
- **Operable:** Full keyboard access; visible focus ring (≥2px); ≥44×44px touch targets; respect `prefers-reduced-motion`.
- **Understandable:** Visible form labels (never placeholder-only); plain-language errors with recovery steps.
- **Robust:** Semantic HTML first (`<button>`, `<nav>`, `<main>`); ARIA only when native semantics fall short.

---

## Priority 3: Information Architecture & Cognitive Load (HIGH)

> Full details: [rules/information-architecture.md](rules/information-architecture.md) · [references/critique-rubric.md](references/critique-rubric.md)

- **Working Memory Limit (≤4 Rule):** Present ≤4 distinct options per decision point; chunk groups to ≤4 items; limit primary nav to 5–7 items.
- Group by user mental models, not internal org charts; use breadcrumbs past 2 levels.
- Apply progressive disclosure: reveal advanced controls only when needed.

---

## Priority 4: Interaction Design & Anti-AI Copy (HIGH)

> Full details: [rules/interaction-design.md](rules/interaction-design.md)

- Design happy path + **empty, loading, error, partial, overflow** states.
- Progress indicators for 3+ step flows; allow skipping optional steps; preserve input on error.
- **Anti-AI Copy:** Category-first H1; ≥1 hard fact above the fold; `Verb + Object` CTAs (ban `Learn more`, `Submit`, `OK`, `了解更多`); asymmetric destructive confirms (`Delete Project` / `Keep Project`); zero invented proof/placeholders; mark prototype assumptions as `[Assumed]`.

---

## Priority 5: Quantitative Critique & Visual Hierarchy (MEDIUM)

> Full details: [references/critique-rubric.md](references/critique-rubric.md) · [rules/visual-design.md](rules/visual-design.md)

- Score reviews quantitatively: **Cognitive Load Checklist (0–8 failures)** + **Nielsen's 10 Heuristics (0–4 each, /40 total)** + **P0–P3 Severity**.
- Every heuristic scored `<4` must name the exact Finding IDs that raise it by 1 point (`Fix F2, F5 → 3`).
- For live UI critiques, use **Dual-Blind Assessment**: complete heuristic UX judgment (Assessment A) before reading automated lint/browser findings (Assessment B), then merge.
- Visual hierarchy: 3–4 text sizes per screen, 4px/8px spacing grid, more space above headings than below, max 1–2 accent colors per viewport.
