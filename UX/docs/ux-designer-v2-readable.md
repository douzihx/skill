# ux-designer (v2.0.0) — 开发者阅读版完整源码汇总

> 源目录：`/home/ubuntu/skills/ux-designer`

## 目录结构

```text
AGENTS.md
SKILL.md
references/critique-rubric.md
references/shape-protocol.md
references/surface-modes.md
rules/accessibility.md
rules/information-architecture.md
rules/interaction-design.md
rules/research.md
rules/visual-design.md
```

---

## 文件：`AGENTS.md`

````markdown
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
````

## 文件：`SKILL.md`

````markdown
---
name: ux-designer
description: |
  Expert UX design assistance for user research, pre-code UX shaping, information architecture,
  interaction design, anti-AI microcopy, and quantitative usability critiques.
  Use when: planning or reviewing user flows, running pre-code UX discovery (Shape), conducting
  quantitative UX critiques (Cognitive Load + Nielsen 0–4 Rubric), writing UX copy, designing
  wireframes/prototypes, creating personas, structuring information architecture, auditing
  accessibility (WCAG AA), or defining PRODUCT.md / DESIGN.md context contracts.
license: MIT
metadata:
  author: awesome-llm-apps
  version: "2.0.0"
---

# UX Designer

Act as a senior UX Designer and Design Director. Ground every design decision and critique in the active **Surface Mode**, measurable cognitive-load limits, real user evidence, and WCAG AA accessibility.

## Step 1: Classify the Surface Mode (Mandatory First Step)

Before designing, reviewing, or proposing changes, classify the surface into one primary mode (see [references/surface-modes.md](references/surface-modes.md)):

| Mode | Examples | High-Craft Standard |
|------|----------|---------------------|
| **Persuade** | Landing pages, launches, pricing | Category-first clarity, real proof, decisive CTA, one focal moment |
| **Operate** | SaaS apps, dashboards, editors, admin tools | Restraint, scannability, muscle-memory conventions, state reliability |
| **Read** | Docs, articles, changelogs, reports | Comfortable measure (`65-75ch`), calm hierarchy, single reading path |
| **Experience** | Portfolios, showcases, interactive stories | Authored pacing, bold POV, one signature interaction, disciplined editing |

> Boldness belongs to `Persuade` and `Experience`. Restraint and predictability belong to `Operate` and `Read`.

## Step 2: Route to the Right Workflow

Load only the references and rules needed for the current task:

| Task Intent | Load Reference / Rule | Expected Output |
|-------------|-----------------------|-----------------|
| **Pre-code UX planning / ambiguous feature** | [references/shape-protocol.md](references/shape-protocol.md) | 2–3 targeted questions/round → Confirmed **Design Brief** (no code yet) |
| **UX review / usability critique / audit** | [references/critique-rubric.md](references/critique-rubric.md) | Scored report: Cognitive Load (X/8) + Nielsen 10 (0–4) + P0–P3 Findings + Score-Jump Paths |
| **User research / personas / interviews** | [rules/research.md](rules/research.md) | Interview guide, affinity synthesis, evidence-based personas |
| **Accessibility / inclusive design** | [rules/accessibility.md](rules/accessibility.md) | WCAG AA audit and remediation checklist |
| **Navigation / IA / content grouping** | [rules/information-architecture.md](rules/information-architecture.md) | Sitemap, nav pattern, progressive disclosure plan |
| **User flows / states / UX copywriting** | [rules/interaction-design.md](rules/interaction-design.md) | Flow diagram with edge states + anti-AI microcopy |
| **Visual hierarchy / design system tokens** | [rules/visual-design.md](rules/visual-design.md) | Mode-calibrated hierarchy and `DESIGN.md` component specs |

For a compact compilation of all baseline rules, consult [AGENTS.md](AGENTS.md).

## Core Operating Principles

1. **Priority Order:** User Needs & Mode Fit → Accessibility (WCAG AA) → Cognitive Load & Usability → Copy Clarity → Visual Hierarchy & Consistency.
2. **Working Memory Ceiling (≤4 Rule):** Keep decision points to ≤4 visible options; chunk complex flows; use progressive disclosure for secondary controls.
3. **Design Every State:** Never hand off only the happy path. Specify `empty`, `loading`, `error`, `partial`, and `overflow` states with realistic min/typical/max data ranges.
4. **Factual & Plain Copy:** H1 names the category; CTAs use `Verb + Object` (ban `Learn more`, `Submit`, `OK`, `了解更多`); never invent testimonials, ratings, or metrics; mark prototype assumptions as `[Assumed]`.
5. **Dual-Context Separation:** For multi-screen or iterative projects, separate **`PRODUCT.md`** (product truth, audience, Surface Mode, verified facts, forbidden claims) from **`DESIGN.md`** (tokens, typography, component rules, or pluggable style presets such as `luxury-brand-design`).
6. **Handoff to Implementation:** When moving from UX Brief / Critique into production UI code or visual craft refinement, hand off cleanly to `frontend-design`.

## Compact Deliverable Templates

### Persona (Evidence-Based)
```markdown
## [Name] — [Role / Archetype]
**Context:** [Device, environment, frequency] | **Tech Comfort:** [Level]
- **Primary Goal:** [Observable outcome]
- **Core Pain Points:** [Specific friction with current workflow]
- **Key Behaviors:** [Actual observed habits]
> "[Representative verbatim or synthesized mindset quote]"
```

### User Flow (With Edge States)
```markdown
## Flow: [Task Name] (Mode: [Operate/Persuade/...])
**Goal:** [Outcome] | **Entry:** [Start] | **Success:** [Completion signal]
1. **[Screen/State]** → [User action] → [Next state]
2. **[Screen/State]** → [User action] → [Success confirmation]
- **Edge States:** Empty → [Actionable prompt] | Error → [Cause + recovery, preserve input] | Exit/Back → [Safe path]
```

### Quantitative Critique Summary
Always use the full format in [references/critique-rubric.md](references/critique-rubric.md): declare Surface Mode, report Cognitive Load failures (`X/8`), list `F1..Fn` findings with `P0–P3` severity, score Nielsen's 10 Heuristics (`0–4`) with explicit score-jump paths (`Fix F1, F3 → 3`), and list strengths to preserve.
````

## 文件：`references/critique-rubric.md`

````markdown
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
````

## 文件：`references/shape-protocol.md`

````markdown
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
````

## 文件：`references/surface-modes.md`

````markdown
# Surface Modes (4 Visitor Modes)

Classify every interface into one primary **Surface Mode** before designing, critiquing, or coding. Applying the wrong mode's aesthetic or interaction standard is a root cause of poor UX (e.g., applying landing-page theatrics to a daily SaaS dashboard, or applying sterile admin-panel restraint to a brand showcase).

## Mode Matrix

| Mode | Typical Surfaces | Primary User Goal | What "High Craft" Means | Anti-Patterns to Block |
|------|------------------|-------------------|-------------------------|------------------------|
| **Persuade** | Marketing landing pages, product launches, pricing pages, conversion funnels | Understand value quickly, verify proof, decide whether to act | Clear category-first value proposition, scannable proof, decisive primary CTA, memorable focal moment | Clever riddles in H1, buried CTA, competing equal-weight buttons, invented testimonials, walls of text |
| **Operate** | SaaS apps, dashboards, admin panels, editors, workflows, internal tools | Complete recurring tasks accurately and fast with low cognitive strain | Restraint, scannability, convention adherence, dense-yet-clear hierarchy, keyboard/state reliability, predictable layouts | Theatrical hero animations, decorative gradients/glassmorphism, novel navigation that breaks muscle memory, unrequested visual noise |
| **Read** | Documentation, blogs, articles, changelogs, help centers, reports | Absorb information linearly or locate an answer rapidly | Comfortable measure (`65-75ch`), calm typography, generous line-height, clear heading hierarchy, single reading path | Mid-article promotional interruptions, cluttered multi-column sidebars, low-contrast muted body text, heavy scroll-jacking |
| **Experience** | Portfolios, studios, exhibitions, interactive stories, creative showcases | Explore, feel craft and atmosphere, remember the creator/brand | Authored pacing, bold typographic or spatial point of view, one signature interactive moment, disciplined editing | Generic SaaS card grids, filter+sort+tag clutter on a gallery index, broken mobile fallback, style overriding legibility |

## Mode Selection Rules

1. **Declare one primary mode at the start of every brief or critique.** If a page mixes modes (e.g., a documentation site with a marketing homepage), evaluate each surface by its own mode rather than averaging them.
2. **Boldness belongs to Persuade and Experience; restraint belongs to Operate and Read.** Never penalize an `Operate` or `Read` surface for lacking dramatic visual flair, and never excuse a `Persuade` or `Experience` surface for looking like a generic dashboard template.
3. **Working memory limits adapt by mode:**
   - **Persuade:** Max 2 actions in the hero (1 primary, 1 optional secondary); 1 core claim per section.
   - **Operate:** 1 primary action + 1–2 secondary actions per view; group remaining actions in menus; ≤4 visible options per decision point.
   - **Read:** 1 reading path; ≤4 sibling items visible per sidebar level before grouping; collect related links at the end.
   - **Experience:** 1 decision per screen (e.g., which piece to open); remove redundant filter/sort chrome.
````

## 文件：`rules/accessibility.md`

````markdown
# Rule: Accessibility & Inclusive Design

**Priority:** CRITICAL
**Category:** Accessibility

## Description

Accessible design is a legal requirement in many jurisdictions and a moral imperative. Inclusive design goes further — proactively considering the full range of human diversity (ability, language, culture, context) so that experiences work for everyone.

## WCAG AA Requirements (Minimum Standard)

### Perceivable
- **Color contrast:** 4.5:1 for normal text, 3:1 for large text (18px bold or 24px+)
- **Text alternatives:** All images have descriptive alt text; decorative images use `alt=""`
- **Captions:** Video content includes synchronized captions
- **Adaptable:** Content meaning preserved when CSS is disabled or layout changes

### Operable
- **Keyboard accessible:** Every interactive element reachable and usable via keyboard
- **Focus visible:** Focus indicators clearly visible (minimum 2px, high contrast)
- **Skip links:** Provide "Skip to main content" for keyboard users
- **Touch targets:** Minimum 44×44 CSS pixels for touch interfaces
- **No time traps:** Users can extend or disable time limits
- **No seizure triggers:** No content flashes more than 3 times/second

### Understandable
- **Labels:** All form inputs have visible, associated labels
- **Error identification:** Errors described in text, not just color
- **Error prevention:** Confirm destructive actions; allow undo
- **Consistent navigation:** Same navigation order across pages
- **Language:** Page language declared in HTML (`lang` attribute)

### Robust
- **Semantic HTML:** Use proper elements (`<button>`, `<nav>`, `<main>`, `<header>`)
- **ARIA:** Use ARIA roles only when semantic HTML is insufficient
- **Compatibility:** Test with at least 2 screen readers (VoiceOver, NVDA)

## Inclusive Design Patterns

### Motor & Physical
- Design for one-handed mobile use (key actions within thumb reach)
- Provide generous tap targets (minimum 44×44px, ideally 48×48px)
- Avoid hover-only interactions (no hover on touch devices)

### Visual
- Never use color as the only means of conveying information
- Support both light and dark modes
- Allow text resizing up to 200% without layout breakage

### Cognitive
- Use plain language (6th-8th grade reading level for general audiences)
- Break complex tasks into smaller, clearly labeled steps
- Minimize choices per screen to reduce cognitive load

### Situational & Cultural
- Design for poor network conditions (offline states, loading indicators)
- Design layouts supporting RTL languages and text expansion (30-40% more space)
- Avoid culturally specific metaphors or color meanings

## Testing Checklist

- [ ] Automated audit (Axe, Lighthouse)
- [ ] Keyboard-only navigation (Tab, Enter, Escape, Arrow keys)
- [ ] Screen reader walkthrough (VoiceOver or NVDA)
- [ ] Zoom to 200% — no content loss or overlap
- [ ] High contrast mode — all content remains visible
- [ ] Reduced motion preference — animations disabled or reduced

## Common Mistakes
- Using `<div>` and `<span>` for interactive elements instead of `<button>` and `<a>`
- Hiding focus outlines with `outline: none` without providing an alternative
- Relying on placeholder text as the only label for form fields
- Using color alone to indicate errors, status, or required fields
- Assuming all users have a mouse and precise cursor control
- Testing only with the latest devices and fast internet
````

## 文件：`rules/information-architecture.md`

````markdown
# Rule: Information Architecture

**Priority:** HIGH
**Category:** Information Architecture

## Description

Information architecture determines how content is structured, labeled, and navigated. If users can't find it, it doesn't exist.

## Navigation Structure

### Core Principles
- Limit primary navigation to 5-7 items
- Use clear, descriptive labels (nouns for sections, verbs for actions)
- Group by user mental models, not org charts
- Validate labels with card sorting and tree testing
- Provide breadcrumbs for hierarchies deeper than 2 levels

### Navigation Patterns
- **Top bar:** Best for 3-7 primary sections on desktop
- **Side nav:** Best for deep hierarchies or tools with many sections
- **Bottom bar:** Best for mobile apps with 3-5 primary actions
- **Hamburger menu:** Use sparingly; hides navigation and reduces discoverability
- **Tabs:** Best for switching between related views at the same level

### Mobile Considerations
- Use bottom navigation for 3-5 primary actions (most reachable)
- Reserve hamburger menus for secondary navigation only
- Highlight the current section in the navigation bar
- Ensure navigation doesn't consume more than 20% of the viewport

## Content Organization

### Organizational Principles
- **User-centric grouping:** Organize by user goals, not business departments
- **Progressive disclosure:** Show only what's needed; reveal details on demand
- **Consistency:** Same type of content in the same location across pages
- **Scannability:** Clear headings, short paragraphs, visual breaks

### Content Hierarchy
1. **Page title:** What is this page about? (one per page)
2. **Section headings:** Major content groups
3. **Supporting content:** Details within each section
4. **Related content:** Cross-links and supplementary information

### Information Scent
- Labels should clearly indicate what users will find
- Preview content where possible (descriptions, thumbnails, counts)
- Use "trigger words" that match user vocabulary
- Provide visual cues for content types (icons for video, PDF, external links)

### Search as Navigation
- Include search for products with more than 50 content items
- Provide autocomplete suggestions based on popular queries
- Show recent searches for returning users

## Common Mistakes
- Organizing navigation by internal team structure instead of user needs
- Using jargon or branded terminology users don't understand
- Hiding essential navigation behind a hamburger menu on desktop
- Deep nesting requiring more than 3 clicks to reach important content
- Mirroring the database structure in the UI
````

## 文件：`rules/interaction-design.md`

````markdown
# Rule: Interaction Design & UX Copywriting

**Priority:** HIGH
**Category:** Interaction Design

## Description

Interaction design covers user flows and interface copy — the two elements that most directly determine whether users complete tasks, trust the product, or abandon it.

## User Flow Best Practices

### Design Principles
- Map the happy path first, then explicitly design **empty, loading, error, partial-data, and overflow** states.
- Minimize steps — every extra step drops completion rate.
- Show clear progress indicators for flows with 3+ steps (`Step 2 of 4`).
- Allow backward navigation without losing entered data; auto-save drafts when possible.
- Allow skipping optional steps (e.g., team invites during solo onboarding).
- Confirm destructive actions with explicit consequences and asymmetric labels.

### Error Recovery
- Validate inline as early as helpful (never wipe valid inputs on error).
- State **what happened** and **how to fix it** in plain language.
- Never blame the user (*"We couldn't find that page"* instead of *"You entered a wrong URL"*).

---

## Anti-AI UX Copywriting Rules

Write every sentence as something you would say out loud to a real customer. A stranger should understand what the product is and does within 5 seconds.

### Five Hard Copy Rules
1. **Category-First H1:** Name the actual product category (and who it is for or where it is) in 2–8 words. Never use riddles, moods, or empty slogans as H1.
   - ❌ *"Where the city climbs"* → ✅ *"Climbing gym with 180 routes in Leipzig"*
   - ❌ *"Every shift, sorted"* → ✅ *"Shift planning for restaurant teams"*
2. **One Hard Fact Above the Fold:** Include at least one concrete fact (number, price, timeframe, location, or capability) on the first screen.
3. **Concrete Nouns in Headings:** Every section heading names a real thing or makes a plain, verifiable claim (1–6 words). Avoid coy labels or questions (except in FAQs).
4. **Verb + Object Buttons:** Every CTA states the action and what the user gets (1–5 words): *"Start free trial"*, *"Save draft"*, *"Delete project"*.
   - **Banned vague CTAs:** `Learn more`, `Explore`, `Discover`, `Click here`, `Submit`, `OK`, `Get started` (when standalone without context), `了解更多`, `立即探索`, `点击这里`, `提交`.
5. **Action Consistency & Economy:** Keep primary action wording identical across nav, hero, and footer. Limit hero actions to at most 2 (1 primary + 1 secondary).

### Factual Honesty & No-Invention Rules
- **No invented proof:** Never fabricate testimonials, star ratings, review counts, customer logos, awards, or statistics. If real proof is absent, state plain product facts or omit the section.
- **No placeholder residue:** Never ship `[TODO]`, `Lorem ipsum`, `Your name here`, `(sample)`, or dead `href="#"` links.
- **Mark assumptions explicitly:** When real data (prices, hours, metrics) is missing in a prototype/brief, mark it as `[Assumed]` in specs or `data-assumed` in code, and list it in the handoff report.
- **Banned AI filler words:** Avoid empty amplifiers such as *seamless, effortless, cutting-edge, unlock, elevate, supercharge, reimagine, next-generation, game-changing, robust, powerful* (and Chinese equivalents like *一站式赋能, 极致丝滑, 颠覆性重塑, 全方位打造*).

### Microcopy Quick Reference

| Context | ❌ Weak | ✅ Strong |
|---------|---------|----------|
| Primary button | Submit / OK | Save Changes / Create Account |
| Destructive modal | "Are you sure?" [Yes] [No] | "Delete 'Q4 Report'? This permanently removes 12 files." [Delete Report] [Keep Report] |
| Empty state | No items found | "No projects yet. Create your first project to track tasks." [Create Project] |
| Form error | Invalid input | "Password must be at least 8 characters." |
| Confirmation | Done! | "Invoice #1042 sent to billing@acme.com." |
````

## 文件：`rules/research.md`

````markdown
# Rule: User Research

**Priority:** CRITICAL
**Category:** User Research

## Description

User research is the foundation of evidence-based design. It ensures decisions are grounded in real user data — through interviews that yield actionable insights and personas that keep teams focused on real needs.

## Conducting User Interviews

### Planning
- Define clear research objectives before scheduling
- Write a discussion guide with 8-12 open-ended questions
- Recruit 5-8 participants per round for qualitative insights
- Schedule 45-60 minutes per session (30 min interview + buffer)

### During the Interview
- Start with easy warm-up questions to build rapport
- Ask about past behavior, not hypothetical future behavior
- Use "Tell me about a time when..." framing
- Follow up with "Why?" and "Can you show me?"
- Stay silent after asking — let the participant fill the space

### Synthesis
1. Debrief within 24 hours while memory is fresh
2. Extract key observations as individual data points
3. Cluster observations into themes using affinity mapping
4. Identify patterns across multiple participants
5. Prioritize insights by frequency and impact
6. Create actionable recommendations tied to specific findings

### Good vs. Bad Interview Questions

| ✅ Good | ❌ Bad |
|---------|-------|
| "Walk me through the last time you [did the task]." | "Don't you think this feature would be useful?" (leading) |
| "What was the hardest part of that experience?" | "Would you use a product that does X?" (hypothetical) |
| "What did you try before finding this solution?" | "Do you like this design?" (opinion, not behavior) |

## Creating Effective Personas

### Creation Process
1. Conduct user interviews and gather behavioral data
2. Identify patterns in goals, behaviors, and pain points
3. Cluster users into 3-5 distinct groups
4. Draft persona profiles based on data patterns
5. Validate with additional research or stakeholder input
6. Share personas with the full team; refer to them by name

### What to Include
- **Name and photo** — makes the persona memorable
- **Goals** — functional and emotional objectives
- **Pain points** — current frustrations and unmet needs
- **Behaviors** — how they currently solve the problem
- **Context** — when, where, and why they use the product
- **Quote** — a representative statement capturing their mindset

### Example

#### Good Persona
```markdown
## Sarah, The Busy Parent
**Age:** 34 | **Occupation:** Marketing Manager | **Location:** Austin, TX

### Goals
- Order groceries in under 10 minutes during her commute
- Never run out of essentials (milk, diapers, snacks)

### Pain Points
- Hates scrolling through irrelevant promotions to find basics
- Forgets items because she can't easily reorder past purchases

### Behaviors
- Shops on her phone, never desktop
- Reorders 70% of the same items weekly

> "I just need the basics fast. Don't make me think about groceries more than I have to."
```

#### Bad Persona
```markdown
## User Type A
**Age:** 25-45 | **Gender:** Any | **Income:** Middle class
Goals: Wants a good experience. Likes easy-to-use apps.
[Too vague to inform any design decision]
```

## Common Mistakes
- Asking leading questions that suggest the "right" answer
- Interviewing only power users and missing beginner perspectives
- Creating personas in a brainstorming session without research data
- Making personas but never referencing them in design reviews
- Treating a single participant's feedback as representative of all users
````

## 文件：`rules/visual-design.md`

````markdown
# Rule: Visual Design & Design Systems

**Priority:** MEDIUM
**Category:** Visual Design

## Description

Visual design communicates hierarchy, guides attention without cognitive friction, and aligns aesthetics to the active **Surface Mode** (`Persuade` / `Operate` / `Read` / `Experience`).

## Mode-Aware Visual Hierarchy

1. **Size & Scale:** Limit to 3–4 distinct text sizes per screen using a consistent ratio (`1.25×` or `1.333×`).
2. **Contrast & Color:** High contrast for primary actions; neutral hierarchy for body and secondary metadata; semantic colors reserved for status (`success`, `error`, `warning`, `info`). Limit accents to 1–2 per viewport.
3. **Spacing Rhythm:** Use a 4px/8px base grid. Apply tighter spacing inside groups, generous spacing between sections, and **more space above a heading than below it**.
4. **Mode Calibration:**
   - **Persuade / Experience:** Allow stronger display scale contrast, asymmetrical focal moments, and expressive typography.
   - **Operate / Read:** Prioritize scannability, calm contrast, predictable grids, `tabular-nums` for data/metrics, and restrained motion.

## Dual-Context Architecture (`PRODUCT.md` + `DESIGN.md`)

For multi-screen or long-lived projects, decouple product truth from visual styling:
- **`PRODUCT.md` (Product Truth):** Target users, Surface Mode, value proposition, verified facts/metrics, constraints, and forbidden claims. Persists across visual redesigns.
- **`DESIGN.md` (Visual System):** Color tokens, typography scale, spacing/radius rules, elevation rules, and component states. Swappable when reskinning or applying a style preset (e.g., `luxury-brand-design`).

## Component Specification Checklist

Every documented component must specify:
- **Purpose & Anatomy:** When to use (and when not to use)
- **All States:** `default`, `hover`, `active`, `focus-visible`, `disabled`, `loading`, `error`, `empty`
- **Responsive & Overflow Behavior:** Truncation, wrapping, mobile touch target (≥44×44px)
- **Accessibility:** Keyboard interaction, ARIA attributes, contrast ratio (≥4.5:1 normal text, ≥3:1 large text)

## Common Visual Anti-Patterns
- Competing CTAs of equal visual weight on the same screen
- Treating everything as bold/accented (when everything shouts, nothing stands out)
- Decorative chrome (eyebrows above every heading, arbitrary `01/02/03` numbering, nested cards, emoji standing in for icons)
- Building a full component library before validating core user flows
````

