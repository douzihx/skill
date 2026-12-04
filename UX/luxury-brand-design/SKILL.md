---
name: luxury-brand-design
description: |
  Standard pluggable DESIGN.md style pack (Cartier-inspired luxury minimalism) for the
  ux-designer + frontend-design v2.0 workflow. Provides WCAG AA verified warm-neutral tokens,
  serif/sans editorial typography, zero-shadow hairline components, and a drop-in CSS base.
  Use when user requests luxury style, Cartier style, high-end editorial design, elegant
  minimalist aesthetics, or wants to apply a luxury DESIGN.md preset to web pages, landing
  pages, release announcements, or HTML emails.
metadata:
  version: "2.0.0"
  preset_type: "DESIGN.md"
  compatible_modes: "Persuade, Experience, Read"
---

# Luxury Brand Design — Standard `DESIGN.md` Style Pack

This skill is a **pluggable visual style preset (`DESIGN.md`)** designed to work seamlessly with `ux-designer` (product truth, UX structure, `PRODUCT.md`) and `frontend-design` (Craft Floor, atomic playbooks, pre-delivery lint & viewport gates).

## How to Plug Into the Workflow

1. **Confirm Mode Compatibility:** Best suited for **`Persuade`**, **`Experience`**, and **`Read`** surfaces. If the active surface is **`Operate`** (a daily SaaS dashboard or dense tool), warn the user before applying; if they still want luxury branding on an `Operate` app, switch body weight to `400`, disable scroll reveals, and keep `Operate` density and scannability intact.
2. **Load the Visual Contract:** Read [DESIGN.md](DESIGN.md) as the project's active visual system. If the user is starting a new project, copy `DESIGN.md` into the project root beside `PRODUCT.md`.
3. **Bootstrap Styling:** Copy [templates/cartier-base.css](templates/cartier-base.css) into the project as the base token and component stylesheet, overriding `--accent-red` / `--gold` only if the brand brief supplies its own accent colors.
4. **Enforce Craft Floor & Atomic Playbooks:** Pair this style pack with `frontend-design`:
   - Honor every `[BAN]` item in `frontend-design/references/craft-floor.md` (no decorative eyebrows above every heading, no arbitrary `01/02/03` numbering, no nested cards, no emoji UI icons).
   - Use `frontend-design` playbooks (`clarify`, `harden`, `polish`, `distill`) and `copy_lint.py` before delivery.

## Bundled Assets

| File | Purpose |
|------|---------|
| [DESIGN.md](DESIGN.md) | Complete drop-in visual specification (mode fit, WCAG AA color tokens, typography scale, component states, motion, browser surfaces, guardrails) |
| [templates/cartier-base.css](templates/cartier-base.css) | Production-ready CSS token & component base with WCAG AA contrast, `:focus-visible`, `≥44px` touch targets, `tabular-nums`, and `prefers-reduced-motion` |
