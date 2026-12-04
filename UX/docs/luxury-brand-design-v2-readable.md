# luxury-brand-design (v2.0.0) — 开发者阅读版完整源码汇总

> 源目录：`/home/ubuntu/skills/luxury-brand-design`

## 目录结构

```text
DESIGN.md
SKILL.md
templates/cartier-base.css
```

---

## 文件：`DESIGN.md`

````markdown
# DESIGN.md — Luxury Brand Style Pack (Cartier-Inspired)

> **Contract Role:** Drop-in visual system (`DESIGN.md`) compatible with `ux-designer` and `frontend-design` v2.0. Pair with a project-specific `PRODUCT.md` (product truth, audience, verified facts). Override brand accent tokens without changing structural discipline.

## 1. Surface Mode Compatibility

| Surface Mode | Fit | Guidance |
|--------------|-----|----------|
| **Persuade** | Primary | Landing pages, product launches, brand campaigns, release announcements, HTML emails |
| **Experience** | Primary | Editorial showcases, lookbooks, portfolios, exhibition microsites |
| **Read** | Supported | Long-form brand essays, reports, changelogs (keep body measure `65–75ch`, suppress quote banners mid-article) |
| **Operate** | Restricted | Not recommended for high-frequency SaaS dashboards or dense editors unless explicitly requested; if used, switch body to `400` weight, disable scroll-reveal motion, and prioritize compact density |

## 2. Core Visual Philosophy

1. **Restraint:** Fewer colors, zero shadows, zero gradients, zero border-radius on primary geometry.
2. **Breathing Space:** Generous margins and background alternation (`--cream` / `--white`) replace heavy dividing lines.
3. **Hierarchy Through Weight & Proportion:** Differentiate levels via serif/sans pairing, size, and `300–500` weights—never `700` bold shouting.
4. **Symmetry & Precision:** Crisp hairlines (`1px`), sharp corners (`0px`), and balanced `1080px` grids.
5. **Material Honesty:** Real photography and live typography carry the luxury feel—never decorative effects.

## 3. Color Tokens (WCAG AA Verified)

```css
:root {
  /* Ink — warm neutral hierarchy (all readable tiers pass WCAG AA ≥4.5:1 on --cream) */
  --ink:        #1a1a1a;   /* primary headings & text (16.1:1) */
  --ink-mid:    #4a4742;   /* secondary text & nav links (8.6:1) */
  --ink-light:  #66625c;   /* tertiary descriptions & captions (5.6:1) */
  --ink-faint:  #b0aba3;   /* hairline borders & disabled outlines ONLY — never readable text */

  /* Surfaces — warm editorial neutrals */
  --cream:      #f8f6f1;   /* default page ground */
  --cream-dark: #eee9df;   /* subtle hover / alternate band */
  --white:      #ffffff;   /* card & alternate section surface */
  --ivory:      #faf9f5;   /* soft alternate surface */

  /* Brand Accents — max 2–3 small elements per viewport */
  --accent-red: #a4243b;   /* Cartier red: section divider bar, outline badges (6.7:1) */
  --gold:       #b8975a;   /* warm metallic hairlines */
  --gold-dark:  #8c6d3f;   /* darker gold accents */
  --gold-light: #d4c4a0;   /* highlight text on --ink dark bands (10.1:1) */

  /* Dark-surface text (for quote banners & footer on --ink) */
  --ink-on-dark:       rgba(255, 255, 255, 0.88);
  --ink-muted-on-dark: #b8b3ab; /* 8.3:1 on --ink */

  /* Semantic feedback tokens */
  --status-success: #2f5d46;
  --status-error:   #9e1f32;
  --status-warning: #8c6420;
}
```

**Accent Budget:** Limit `--accent-red` and `--gold` to at most 2–3 small elements per viewport (a `32px × 1px` rule, a hairline badge border, or a single highlight word).

## 4. Typography System

```css
:root {
  --serif: 'Noto Serif SC', 'Songti SC', Georgia, serif;
  --sans:  'Noto Sans SC', 'PingFang SC', sans-serif;
  --mono:  'JetBrains Mono', 'Fira Code', monospace;
}
```

| Role | Family | Weight | Size | Tracking | Line-Height | Notes |
|------|--------|--------|------|----------|-------------|-------|
| Page Title (H1) | `--serif` | `400` | `clamp(2.4rem, 4.5vw, 3.6rem)` | `0.06em` | `1.2` | `text-wrap: balance`; category-first |
| Section Title (H2) | `--serif` | `400` | `clamp(1.5rem, 3vw, 2rem)` | `0.06em` | `1.3` | Followed by `32px × 1px` `--accent-red` bar |
| Card Title (H3) | `--serif` | `500` | `1rem` | `0.04em` | `1.35` | Never `700` bold |
| Body Copy | `--sans` | `300` | `0.92rem` (`14.7–16px`) | `0.02em` | `1.7` | Max measure `65–75ch` |
| Nav & Buttons | `--sans` | `400` | `0.78rem` | `0.12–0.16em` | `1.2` | Uppercase for Latin; normal for CJK |
| Data / Prices / Dates | `--sans` / `--mono` | `400` | inherit | `0.02em` | inherit | Always `font-variant-numeric: tabular-nums` |

## 5. Layout, Elevation & Component States

- **Container & Grid:** Max width `1080px`, centered; section padding `3.5rem 2.5rem` (desktop) / `2.25rem 1.25rem` (mobile); card gap `1.25rem`; 3-column desktop grid collapsing to 1 column below `900px`.
- **Heading Rhythm:** Always apply more vertical space above section headings than below them. Alternate `--cream` and `--white` section grounds instead of horizontal rules.
- **Elevation (Declared Once):** `0px` border-radius, **zero `box-shadow`** on cards or buttons. Use `1px solid rgba(26, 26, 26, 0.08)` hairlines that darken to `rgba(26, 26, 26, 0.22)` on hover.
- **Buttons (2 Variants Only, ≥44px Touch Target):**
  - **Primary:** Solid `--ink` fill, `--cream` text, `1px solid var(--ink)`; hover swaps to transparent fill + `--ink` text.
  - **Secondary:** Transparent fill, `--ink` text, `1px solid var(--ink-faint)`; hover darkens border to `--ink`.
- **Required Interactive States:**
  - `:focus-visible`: `2px solid var(--accent-red)` with `3px` offset (never `outline: none` without replacement).
  - `:disabled`: `opacity: 0.45; cursor: not-allowed; pointer-events: none`.
  - `loading / empty / error`: Calm hairline container using `--ivory` surface, plain-language copy, and `--status-error` inline feedback (never harsh red banners).

## 6. Motion & Browser Surfaces

- **Motion:** Single exponential easing `cubic-bezier(0.22, 1, 0.36, 1)`. Hover transitions `0.3s–0.4s`; optional hero/featured reveal `0.5s–0.7s` (never repetitive fade-ups on every section). Strictly honor `@media (prefers-reduced-motion: reduce)`.
- **Browser Surfaces:** Theme `::selection` (`background: var(--ink); color: var(--cream)`), `caret-color: var(--accent-red)`, `text-underline-offset: 4px`, and slim `4px` warm-neutral scrollbars.

## 7. Craft Floor Alignment & Guardrails

This preset inherits all `[BAN]` rules from `frontend-design/references/craft-floor.md` and adds luxury-specific constraints:
- **No decorative eyebrows/kickers** above every section heading (use the serif title + `32px × 1px` `--accent-red` bar directly).
- **No arbitrary `01 / 02 / 03` card numbers** unless order carries real sequential meaning.
- **No emoji as UI icons** — use thin-stroke (`1.25px`) monochrome SVG icons only.
- **No box-shadows, no border-radius, no gradients, no `700` bold headings, no nested cards.**
- **No invented proof** — preserve factual copy from `PRODUCT.md`.
````

## 文件：`SKILL.md`

````markdown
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
````

## 文件：`templates/cartier-base.css`

```css
/* ===== LUXURY BRAND DESIGN SYSTEM (Cartier-Inspired, v2.0) ===== */
/* Standard CSS foundation for luxury-brand-design/DESIGN.md       */
/* Customize --accent-red / --gold to match brand identity.        */

:root {
  /* Ink — WCAG AA verified on --cream (#f8f6f1) */
  --ink:               #1a1a1a;
  --ink-mid:           #4a4742;
  --ink-light:         #66625c;
  --ink-faint:         #b0aba3; /* borders/hairlines only */
  --ink-on-dark:       rgba(255, 255, 255, 0.88);
  --ink-muted-on-dark: #b8b3ab;

  /* Surfaces */
  --cream:             #f8f6f1;
  --cream-dark:        #eee9df;
  --white:             #ffffff;
  --ivory:             #faf9f5;

  /* Accents (max 2–3 small elements per viewport) */
  --accent-red:        #a4243b;
  --gold:              #b8975a;
  --gold-dark:         #8c6d3f;
  --gold-light:        #d4c4a0;

  /* Semantic */
  --status-success:    #2f5d46;
  --status-error:      #9e1f32;
  --status-warning:    #8c6420;

  /* Typography */
  --serif:             'Noto Serif SC', 'Songti SC', Georgia, serif;
  --sans:              'Noto Sans SC', 'PingFang SC', sans-serif;
  --mono:              'JetBrains Mono', 'Fira Code', monospace;

  /* Motion */
  --ease-luxury:       cubic-bezier(0.22, 1, 0.36, 1);
}

/* Reset & Browser Surfaces */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

::selection { background: var(--ink); color: var(--cream); }

body {
  font-family: var(--sans);
  background: var(--cream);
  color: var(--ink);
  caret-color: var(--accent-red);
  overflow-x: hidden;
  line-height: 1.7;
  font-weight: 300;
  letter-spacing: 0.02em;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

a { text-decoration: none; color: inherit; text-underline-offset: 4px; }
ul { list-style: none; padding: 0; }
img { max-width: 100%; display: block; }
h1, h2, h3 { text-wrap: balance; }
.tabular, td, time { font-variant-numeric: tabular-nums; }

:focus-visible {
  outline: 2px solid var(--accent-red);
  outline-offset: 3px;
}

/* Scrollbar */
::-webkit-scrollbar { width: 4px; height: 4px; }
::-webkit-scrollbar-track { background: var(--cream); }
::-webkit-scrollbar-thumb { background: var(--ink-faint); }

/* Authored Motion (single purposeful reveal) */
.reveal {
  opacity: 0;
  transform: translateY(16px);
  transition: opacity 0.65s var(--ease-luxury), transform 0.65s var(--ease-luxury);
}
.reveal.visible { opacity: 1; transform: translateY(0); }
.reveal-d1 { transition-delay: 0.08s; }
.reveal-d2 { transition-delay: 0.16s; }

/* Navigation */
.nav {
  position: sticky; top: 0; z-index: 100;
  display: flex; align-items: center; justify-content: space-between;
  padding: 0.75rem 3rem;
  background: rgba(248, 246, 241, 0.94);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-bottom: 1px solid rgba(26, 26, 26, 0.08);
}

.nav-brand {
  font-family: var(--serif);
  font-size: 1.05rem; font-weight: 500;
  letter-spacing: 0.12em;
}

.nav-links { display: flex; gap: 2.2rem; align-items: center; }
.nav-links a {
  display: inline-flex; align-items: center; min-height: 44px;
  font-size: 0.75rem; color: var(--ink-mid); font-weight: 400;
  letter-spacing: 0.16em; text-transform: uppercase;
  position: relative; transition: color 0.3s var(--ease-luxury);
}
.nav-links a::after {
  content: ''; position: absolute; bottom: 10px; left: 0;
  width: 0; height: 1px; background: var(--ink);
  transition: width 0.35s var(--ease-luxury);
}
.nav-links a:hover { color: var(--ink); }
.nav-links a:hover::after { width: 100%; }

/* Buttons — sharp corners, no shadow, ≥44px touch target */
.btn-primary,
.btn-secondary {
  display: inline-flex; align-items: center; justify-content: center; gap: 0.5rem;
  min-height: 44px; padding: 0.65rem 1.8rem;
  font-family: var(--sans); font-size: 0.78rem; font-weight: 400;
  letter-spacing: 0.12em; text-transform: uppercase;
  cursor: pointer; border-radius: 0;
  transition: background 0.35s var(--ease-luxury), color 0.35s var(--ease-luxury), border-color 0.35s var(--ease-luxury);
}

.btn-primary {
  background: var(--ink); color: var(--cream);
  border: 1px solid var(--ink);
}
.btn-primary:hover { background: transparent; color: var(--ink); }

.btn-secondary {
  background: transparent; color: var(--ink);
  border: 1px solid var(--ink-faint);
}
.btn-secondary:hover { border-color: var(--ink); }

.btn-primary:disabled,
.btn-secondary:disabled {
  opacity: 0.45; cursor: not-allowed; pointer-events: none;
}

/* Sections */
.section { padding: 3.5rem 2.5rem; }
.section--alt { background: var(--white); }
.section-inner { max-width: 1080px; margin: 0 auto; }

.section-title {
  font-family: var(--serif);
  font-size: clamp(1.5rem, 3vw, 2rem);
  color: var(--ink); line-height: 1.3;
  margin-top: 0.5rem; margin-bottom: 0.6rem;
  font-weight: 400; letter-spacing: 0.06em;
}
.section-bar { width: 32px; height: 1px; background: var(--accent-red); }
.section-desc {
  font-size: 0.92rem; color: var(--ink-light);
  line-height: 1.75; margin-top: 0.85rem; max-width: 68ch; font-weight: 300;
}

/* Cards — hairline border only, zero shadow, never nested */
.card-grid {
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.25rem;
  margin-top: 2rem;
}
.card {
  background: var(--white);
  border: 1px solid rgba(26, 26, 26, 0.08);
  overflow: hidden;
  transition: transform 0.45s var(--ease-luxury), border-color 0.35s var(--ease-luxury);
}
.card:hover { transform: translateY(-4px); border-color: rgba(26, 26, 26, 0.22); }

/* Quote Banner */
.quote-banner {
  background: var(--ink); color: var(--ink-on-dark);
  padding: 2.75rem 2rem; text-align: center; position: relative;
}
.quote-banner::before, .quote-banner::after {
  content: ''; position: absolute; left: 50%; transform: translateX(-50%);
  width: 40px; height: 1px; background: var(--gold);
}
.quote-banner::before { top: 0; }
.quote-banner::after { bottom: 0; }
.quote-banner strong { color: var(--gold-light); font-weight: 400; }

/* Footer */
.footer {
  background: var(--ink); color: var(--ink-muted-on-dark);
  text-align: center; padding: 1.5rem;
  font-size: 0.75rem; letter-spacing: 0.1em; font-weight: 300;
}

/* Responsive */
@media (max-width: 900px) {
  .nav { padding: 0.65rem 1.25rem; }
  .nav-links { gap: 1.2rem; }
  .section { padding: 2.25rem 1.25rem; }
  .card-grid { grid-template-columns: 1fr; }
}

/* Accessibility: Reduced Motion */
@media (prefers-reduced-motion: reduce) {
  .reveal { opacity: 1; transform: none; transition: none; }
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```

