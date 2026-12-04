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
