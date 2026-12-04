---
name: frontend-design
description: |
  Create and refine distinctive, production-grade frontend interfaces with disciplined craft
  and zero generic AI slop. Use when building, redesigning, or polishing web components, pages,
  landing pages, SaaS dashboards, React/Vue/HTML/CSS UIs, or applying targeted design actions
  (bolder, quieter, distill, harden, clarify, polish, onboard). Enforces 4 Surface Modes, a
  mechanical Craft Floor, domain restraint, and modular atomic playbooks.
license: Complete terms in LICENSE.txt
metadata:
  version: "2.0.0"
---

# Frontend Design

Build and refine production-grade interfaces with intentional visual craft, strict anti-slop discipline, and mode-appropriate restraint.

## Step 1: Set Context & Surface Mode (Before Writing Code)

1. **Check Dual Context:** If `PRODUCT.md` (product truth, audience, verified facts) or `DESIGN.md` (tokens, typography, component system) exist in the workspace, read and honor them. If a style preset skill is requested (e.g., `luxury-brand-design`), treat it as the active `DESIGN.md`.
2. **Classify the Surface Mode:**
   - **Persuade** (landing pages, launches, pricing): Category-first clarity, real proof, decisive CTA, bold focal moment.
   - **Operate** (SaaS apps, dashboards, editors, admin tools): Restraint, scannability, predictable conventions, `tabular-nums`, rock-solid states.
   - **Read** (docs, articles, changelogs, reports): Calm hierarchy, `65–75ch` measure, generous line-height, single reading path.
   - **Experience** (portfolios, studios, interactive showcases): Authored pacing, bold typographic/spatial POV, one signature interaction.
3. **Lock Refinement vs. Redesign:**
   - **Refinement (default for existing UI):** Preserve brand palette, layout skeleton, and verified copy; fix targeted defects cleanly.
   - **Redesign (only when explicitly requested):** Commit fully to a cohesive new visual world; never blend old and new styles halfway.

## Step 2: Apply the Craft Floor (Always Active)

Before generating or modifying UI code, load [references/craft-floor.md](references/craft-floor.md) and enforce:
- **9 Verify Checks:** WCAG AA contrast (no muddy gray on colored backgrounds), single elevation declaration, heading spacing rhythm (more space above than below), `65–75ch` body measure, one authored motion moment, all 6+ states, themed browser surfaces (`::selection`, scrollbars, focus rings), factual copy, full brief coverage.
- **Anti-AI Refuse Redlines:** Ban nested cards, eyebrow tags above every section, left colored accent bars on rounded cards, emoji standing in for icons, gradient headings, unrequested Inter/Space Grotesk + purple gradient convergence, and arbitrary `01/02/03` numbering.
- **Domain Restraint:** Keep WebGL/dark cyber aesthetics confined to software/gaming/tech domains where earned; use authentic photography, flat surfaces, and crisp typography for physical products, local places, and professional services.

## Step 3: Load Only the Needed Atomic Playbook

When the user asks for a targeted design adjustment or finishing pass, load **only** the matching playbook from `references/playbooks/` instead of guessing:

| Atomic Command | Trigger / User Intent | Playbook |
|----------------|----------------------|----------|
| **`bolder` / `quieter`** | "More striking / distinctive" OR "Too loud / tone it down" | [references/playbooks/bolder-quieter.md](references/playbooks/bolder-quieter.md) |
| **`distill`** | "Simplify / declutter / too dense / reduce cognitive load" | [references/playbooks/distill.md](references/playbooks/distill.md) |
| **`harden`** | "Production-ready / edge states / mobile fixes / i18n / a11y" | [references/playbooks/harden.md](references/playbooks/harden.md) |
| **`clarify`** | "Fix copy / remove AI tone / better CTAs & error messages" | [references/playbooks/clarify.md](references/playbooks/clarify.md) |
| **`polish`** | "Final QA pass / align details / pre-ship visual check" | [references/playbooks/polish.md](references/playbooks/polish.md) |
| **`onboard`** | "First-run flow / empty states / progressive setup" | [references/playbooks/onboard.md](references/playbooks/onboard.md) |

> Need pre-code UX discovery (`Shape`) or a scored usability review (Cognitive Load + Nielsen 0–4 Rubric)? Invoke `ux-designer`.

## Step 4: Pre-Delivery Verification Gate

Before delivering code or claiming completion:

1. **Run Static Copy Lint:**
   ```bash
   python3 /home/ubuntu/skills/frontend-design/scripts/copy_lint.py <target-file-or-dir>
   ```
   Resolve every `FAIL` (placeholders, dead `href="#"`, banned AI slop) and review `WARN` items. Teams may pass `--config <custom-rules.json>` to customize term lists.
2. **Real-Browser Multi-Viewport Check (when runnable):**
   Inspect rendered output at desktop (`1440×900`) and mobile (`390×844`) to verify:
   - Primary headline and CTA visible above the fold without clipping
   - Zero horizontal overflow (`scrollWidth <= innerWidth`)
   - Zero broken images (`naturalWidth === 0`)
   - Touch targets `≥44×44px` on mobile and full keyboard focus visibility
3. **Mode & Craft Floor Sign-Off:** Confirm the aesthetic intensity matches the active Surface Mode and no `[BAN]` item from `craft-floor.md` was introduced.
