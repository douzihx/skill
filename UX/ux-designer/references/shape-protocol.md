# Shape Protocol (Pre-Code UX Discovery)

Discover what should be built and how it should work before choosing visual styling or writing code. Output a confirmed, compact **Design Brief** and stop for alignment.

## Phase 1: Discovery Interview

Do not write code, pick CSS tokens, or propose canned aesthetic lanes during discovery.

### Cadence Rules
- Ask **2–3 high-leverage questions per round**, then pause for answers.
- **1 round is the default.** Run Round 2 only when answers expose a material unresolved decision.
- Never dump a full questionnaire, repeat settled facts, or turn obvious context into multiple-choice menus. State your working assumption and invite correction.
- A sparse prompt requires at least one question round; a precise, well-specified prompt needs only a compact confirmation brief.

### Round 1: Purpose, People & Mode
Select the 2–3 questions that most change the architecture:
1. **Job & Mode:** What problem must this surface solve, and which Surface Mode governs it (`Persuade` / `Operate` / `Read` / `Experience`)?
2. **Audience & Context:** Who specifically arrives here, in what situation, device context, and state of mind?
3. **Primary Outcome & Proof:** What is the single most important thing they must understand or complete, and what real product truth/evidence differentiates it from a generic template?

### Round 2: Material, States & Boundaries (Only if Unresolved)
1. **Real Data Ranges:** What real content, metrics, or assets must appear? What are realistic minimum, typical, and maximum lengths/counts?
2. **Critical States:** Which edge states matter most here (first-run, empty, loading, error, permission-restricted, overflow, power-user)?
3. **Scope & Non-Goals:** What is the target fidelity (wireframe / production screen / full flow), what existing elements must remain untouched, and what would make the result feel wrong even if polished?

## Phase 2: Design Brief Format

Produce the smallest useful brief (3–5 bullets for settled tasks; full 7-part structure for ambiguous or multi-screen work):

```markdown
## Design Brief: [Surface / Feature Name]

1. **Mode & Audience:** [Persuade / Operate / Read / Experience] — who arrives, context, and mental model.
2. **Outcome & Proof:** Primary user task, success criteria, and real product-specific facts/evidence (no invented claims).
3. **Structural Thesis:** Information hierarchy, primary layout topology, and the single focal moment.
4. **Scope & Boundaries:** Target fidelity, what stays untouched, and explicit anti-goals.
5. **States & Data Ranges:** Realistic min/typical/max copy and data ranges; required edge states (empty, loading, error, overflow).
6. **Interaction Intent:** Navigation, affordances, feedback, and error recovery (describe intent, not CSS).
7. **Constraints & Open Decisions:** Platform, accessibility (WCAG AA), localization, reusable components, and items the builder must not invent.
```

## Phase 3: Confirm & Stop

- Present the brief for explicit user confirmation (or one correction round) before moving to visual design or implementation.
- If running autonomously with no user available, mark all assumptions explicitly (`[Assumed]`), return the brief, and proceed only if the user's original prompt authorized full execution.
