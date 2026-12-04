# Atomic Playbook: Polish

Execute a disciplined final pre-ship pass to elevate micro-craft, visual alignment, browser surfaces, and multi-viewport fidelity without changing product scope or identity.

## When to Invoke
User asks to "polish", "finish up", "do a final QA pass", or immediately before delivering any production frontend artifact.

## Pre-Ship Inspection Protocol

### 1. Micro-Typography & Alignment
- Verify baseline and vertical alignment of icons beside text, badges beside titles, and form inputs beside submit buttons.
- Confirm headings use `text-wrap: balance`, body copy stays within `65–75ch`, and numbers/tables use `font-variant-numeric: tabular-nums`.
- Check heading vertical spacing: more whitespace above every section heading than below it.

### 2. Surface & Browser Craft
- Confirm elevation is declared once per component (clean border **or** soft offset shadow—never both stacked clumsily).
- Theme browser-native details: `::selection`, `caret-color`, `:focus-visible` ring, `text-underline-offset`, and scrollbars.
- Verify no banned AI slop leaked in (no decorative eyebrows, no nested cards, no left accent bars on rounded cards, no emoji UI icons).

### 3. Static Copy & Link Gate
Run `copy_lint.py` on the built/source HTML/JSX/TSX/Vue files and fix all `FAIL` items (placeholders, dead `href="#"`, banned vague CTAs, AI filler).

### 4. Real-Browser Multi-Viewport Check (When Runtime Is Available)
Inspect rendered screenshots at desktop (`1440×900`) and mobile (`390×844`):
- Above-the-fold primary headline and primary CTA fit cleanly without clipping.
- Zero horizontal overflow (`document.documentElement.scrollWidth <= window.innerWidth`).
- Zero broken images (`img.complete && img.naturalWidth > 0`).
- All interactive controls meet `≥44×44px` touch target minimum on mobile.
- Text contrast passes WCAG AA (`≥4.5:1` body, `≥3:1` large text) in all supported themes.
