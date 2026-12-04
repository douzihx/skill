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
