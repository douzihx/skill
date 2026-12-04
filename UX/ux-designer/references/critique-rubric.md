# Quantitative UX Critique Rubric

Use this rubric for every design review, usability audit, or UI critique. Replace vague qualitative impressions with scored, actionable findings tied to concrete score-improvement paths.

## Dual-Blind Assessment Protocol (For Deep Reviews)

When conducting a comprehensive critique on a live UI or codebase, prevent mechanical lint output from anchoring UX judgment:
1. **Assessment A (Design Director Lens — Independent):** Evaluate Surface Mode fit, Cognitive Load (8-item checklist), Nielsen's 10 Heuristics (0–4 scale), Emotional/Peak-End flow, and Persona walkthrough **before** inspecting automated lint/console output.
2. **Assessment B (Mechanical Evidence Lens — Independent):** Run deterministic checks (accessibility contrast, broken images, touch target sizes ≥44px, horizontal overflow across desktop/mobile viewports, copy-lint).
3. **Synthesis:** Merge A and B into one prioritized report, cross-referencing finding IDs (`F1`, `F2`, ...).

For fast or static-spec reviews without a live runtime, run Assessment A directly and note any runtime checks deferred.

---

## Part 1: Cognitive Load Assessment (8-Item Checklist)

Evaluate the interface against all 8 items. Humans hold **≤4 items in working memory** at once (Cowan's revision of Miller's Law):
- **≤4 options:** Manageable
- **5–7 options:** Pushing limits; group or progressively disclose
- **8+ options:** Overloaded; users skip, misclick, or abandon

| # | Check | Pass Criteria |
|---|-------|---------------|
| 1 | **Single Focus** | User can complete the primary task without competing distractions |
| 2 | **Chunking** | Information is grouped into digestible chunks (≤4 items per group) |
| 3 | **Visual Grouping** | Related items share proximity, container, or alignment |
| 4 | **Visual Hierarchy** | Most important element on screen is unmistakable within 2 seconds |
| 5 | **One Thing at a Time** | Decisions are sequenced rather than demanded simultaneously |
| 6 | **Minimal Choices** | ≤4 visible options at any single decision point |
| 7 | **Working Memory** | User does not need to memorize info from a prior screen/step to act now |
| 8 | **Progressive Disclosure** | Advanced controls and secondary detail stay hidden until needed |

**Cognitive Load Score (count failures):**
- **0–1 failures:** Low load (Healthy)
- **2–3 failures:** Moderate load (Address soon)
- **4+ failures:** High load (Critical redesign required)

---

## Part 2: Nielsen's 10 Heuristics (0–4 Scale)

Score honestly: **4 means genuinely excellent**, not "acceptable." Every score below 4 **must** specify which exact Finding IDs raise it to the next integer (e.g., `Fix F2, F5 -> 3`).

| Score | Meaning |
|-------|---------|
| **0** | Broken / Absent — severe usability failure or missing core feedback |
| **1** | Poor — major friction; users frequently stall or misinterpret |
| **2** | Partial — main path works, but noticeable gaps or edge-case failures remain |
| **3** | Good — reliable, clear, minor polish opportunities only |
| **4** | Excellent — effortless, cohesive, anticipates edge cases cleanly |

### The 10 Heuristics

1. **Visibility of System Status:** Async loading states, action confirmations, multi-step progress, active nav location, inline form validation.
2. **Match Between System & Real World:** Plain user language (no leaked internal jargon), logical order, familiar metaphors, natural scan flow.
3. **User Control & Freedom:** Undo/redo, cancel on forms/modals, clear back/exit paths, easy filter/search reset, no dead ends.
4. **Consistency & Standards:** Consistent terminology, predictable action outcomes, platform conventions, cohesive visual/component system.
5. **Error Prevention:** Destructive confirmations with consequences, input constraints/smart defaults, autosave/draft recovery, clear labels.
6. **Recognition Rather Than Recall:** Visible key options, inline hints/tooltips, recent items/history, labeled icons (not mystery icon-only nav).
7. **Flexibility & Efficiency of Use:** Keyboard shortcuts, bulk actions, recent/favorites, power-user accelerators that never clutter novice paths.
8. **Aesthetic & Minimalist Design:** High signal-to-noise ratio; every element serves the active Surface Mode; zero decorative clutter.
9. **Help Users Recognize, Diagnose & Recover from Errors:** Plain-language errors stating what failed AND exact recovery step; preserve valid input.
10. **Help & Documentation:** Contextual inline guidance, scannable task-oriented help, actionable empty states (not walls of text).

**Composite Band (Total / 40):**
- **34–40:** Ship-ready / High craft
- **26–33:** Functional, targeted fixes needed
- **18–25:** Significant UX friction, revise before shipping
- **0–17:** Structural redesign required

---

## Part 3: Severity Classification (P0–P3)

| Severity | Definition | Action SLA |
|----------|------------|------------|
| **P0 (Blocker)** | Prevents task completion, causes data loss, or violates critical WCAG AA (e.g., keyboard trap, invisible contrast, broken core flow) | Must fix before release |
| **P1 (Major)** | Causes high friction, confusion, or abandonment risk; degrades primary user goal | Fix in current iteration |
| **P2 (Minor)** | Noticeable polish, hierarchy, or consistency issue; workaround is obvious | Schedule for next pass |
| **P3 (Suggestion)** | Nice-to-have enhancement or micro-delight | Optional / Backlog |

---

## Critique Output Template

```markdown
## UX Critique: [Surface / Feature Name]
**Surface Mode:** [Persuade | Operate | Read | Experience]
**Cognitive Load:** [X/8 failures — Low / Moderate / High]
**Heuristic Total:** [XX/40 — Band]

### Prioritized Findings
| ID | Severity | Location | Issue | User Impact | Concrete Fix |
|----|----------|----------|-------|-------------|--------------|
| F1 | P0 | ... | ... | ... | ... |
| F2 | P1 | ... | ... | ... | ... |

### Nielsen Heuristic Scorecard
| # | Heuristic | Score (0–4) | Path to Next Score |
|---|-----------|-------------|--------------------|
| 1 | Visibility of System Status | 2 | Fix F1, F4 → 3 |
| ... | ... | ... | ... |

### Cognitive Load Failures
- [List failed items from the 8-item checklist with exact count/evidence]

### Strengths to Preserve
- [What works well and must not be broken during fixes]
```
