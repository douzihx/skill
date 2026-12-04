# frontend-design (v2.0.0) — 开发者阅读版完整源码汇总

> 源目录：`/home/ubuntu/skills/frontend-design`

## 目录结构

```text
SKILL.md
references/craft-floor.md
references/playbooks/bolder-quieter.md
references/playbooks/clarify.md
references/playbooks/distill.md
references/playbooks/harden.md
references/playbooks/onboard.md
references/playbooks/polish.md
scripts/copy_lint.py
```

---

## 文件：`SKILL.md`

````markdown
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
````

## 文件：`references/craft-floor.md`

````markdown
# Craft Floor & Anti-Slop Redlines

Apply this floor to every UI build or iteration after direction and Surface Mode are settled. A confirmed brief or committed visual world may intentionally override a default **except** items marked **[BAN]**.

---

## 1. Verify (9 Mechanical Craft Checks)

Check all nine items together on real rendered output (desktop `1440×900` and mobile `390×844`):

1. **Contrast:** Body and placeholder text ≥4.5:1; large text (≥18px bold / ≥24px) ≥3:1. On colored surfaces, tint secondary text from that surface hue or foreground—never muddy neutral gray.
2. **Depth & Elevation:** Declare elevation once per surface (border **or** soft offset shadow, never a 1px border under a wide soft shadow). Shadows must carry directional offset and soft blur; zero-offset colored neon halos are decoration.
3. **Spacing Rhythm:** Tight grouping inside clusters, generous separation between unrelated blocks, and **more space above a heading than below it**.
4. **Typography Floor:** Body line length `65–75ch`; display scale max `6rem`; letter-spacing floor `-0.04em` (`-0.02em` to `-0.03em` reads cleaner); balanced headings (`text-wrap: balance`); `tabular-nums` for metrics/tables; test real copy at every breakpoint for zero overflow.
5. **Authored Motion:** One purposeful motion moment per viewport—never scattered micro-bounces or identical fade-up animations on every section. Prefer exponential ease-out (`cubic-bezier(0.22, 1, 0.36, 1)`) from a visible default; honor `prefers-reduced-motion`.
6. **Complete States:** Implement `default`, `hover`, `active`, `focus-visible`, `disabled`, `loading`, `error`, and `empty` states with real content and working controls.
7. **Browser Surfaces:** Theme `::selection`, `caret-color`, focus rings, underline offset, and custom scrollbars from the active palette instead of raw browser defaults.
8. **Factual Copy:** Use the product's real language; `Verb + Object` controls; plain error messages with recovery. Never replace factual copy or invent claims without explicit approval.
9. **Brief Coverage:** Every requirement from `PRODUCT.md` or the user brief is present and findable within seconds, with zero broken images (`naturalWidth === 0`) or horizontal scrollbars.

---

## 2. Refuse (Anti-AI Slop Redlines)

Default AI habits to eliminate unless explicitly earned by the brief (items marked **[BAN]** are never permitted):

### Page Scaffolds
- Identical equal-size `icon + heading + 2-line text` card grids used as generic page filler.
- **Nested cards** (cards inside cards) **[BAN]**.
- Generic hero-metric template (giant number + tiny label + 3 supporting stat boxes + gradient accent).
- **Eyebrow / kicker tag above every section heading** **[BAN]** — delete decorative uppercase kickers.
- Arbitrary `01 / 02 / 03` section numbers when sequence carries no real operational meaning.
- Modals opened by reflex for tasks requiring neither interruption nor protected focus.

### Surface & Visual Habits
- **Gradient text** on headings (use scale, weight, or real typographic contrast instead).
- Glassmorphism / `backdrop-filter: blur()` used as default decoration rather than a functional overlay.
- **One-sided colored accent stripe** down the left edge of a rounded card (border-left, inset shadow, or pseudo-element) **[BAN]** — use a full border, subtle tint, or leading icon/label.
- Hard offset brutalist shadows (`box-shadow: 4px 4px 0`) outside a genuinely neobrutalist visual world.
- Decorative sparklines, progress rings, or soft-shadowed pills standing in for real content.
- Monospace fonts worn as a "tech costume" rather than for code, timestamps, IDs, or tabular data.
- **Emoji or raw Unicode glyphs standing in for UI icons** **[BAN]** — use a consistent SVG icon set (e.g., Lucide, Phosphor, Heroicons) with uniform stroke weight.
- Generic AI convergence defaults: unrequested Inter/Roboto/Space Grotesk everywhere, purple-on-white SaaS gradients, `feTurbulence` fake noise overlays, or sketchy pseudo-hand-drawn SVG scenes.
- Picking dark mode by habit instead of matching the physical usage environment and Surface Mode.

---

## 3. Domain & Industry Restraint Matrix

Match visual materials to the real-world business domain (inspired by `taste-skill` domain gating):

| Domain Category | Allowed Visual Materials | Restricted / Avoid by Default |
|-----------------|--------------------------|-------------------------------|
| **Software / DevTools / AI / Gaming** | Crisp UI demos, code/data surfaces, intentional dark or light themes, controlled WebGL/shaders or motion when purposeful | Generic glowing purple orbs, fake terminal chrome without real data, cluttered stat walls |
| **Consumer Hardware / Physical Products** | High-resolution real product photography, clean studio surfaces, tactile material palettes, clear specs/pricing | Dark cyber-neon glassmorphism, abstract floating 3D blobs hiding the actual product |
| **Local Places (Cafés, Hotels, Studios, Clinics)** | Authentic photography, flat warm/neutral surfaces, clear typography, hours/address/booking clarity | WebGL/shaders, dark sci-fi themes, SaaS bento-card grids, fake customer review carousels |
| **Professional Services & B2B Consulting** | Editorial typography, calm neutral surfaces, structured case facts, clear contact/booking paths | Playful SaaS illustrations, neon gradients, exaggerated marketing superlatives |
| **Internal Ops / Dashboards (`Operate` Mode)** | High-legibility neutrals, semantic status tokens, `tabular-nums`, dense scannable tables/forms | Hero banners, decorative gradients, scroll-reveal fade-ins, novel navigation layouts |

---

## 4. Refinement vs. Redesign Contract

Never silently cross the boundary between refinement and redesign:

- **Refinement (Default for existing UI):** Preserve the existing brand palette, layout skeleton, component tokens (`DESIGN.md`), and verified factual copy (`PRODUCT.md`). Improve hierarchy, spacing, states, microcopy, or targeted defects without altering identity.
- **Redesign (Only when explicitly requested):** Commit fully to a new visual world—replace palette, typography, layout rhythm, and surface treatment cohesively. Never produce a half-hearted compromise that mixes old and new systems.
````

## 文件：`references/playbooks/bolder-quieter.md`

````markdown
# Atomic Playbook: Bolder / Quieter

Adjust visual energy and expressiveness deliberately without breaking usability, contrast, or the active Surface Mode.

## When to Invoke
- **`bolder`**: The interface feels timid, generic, or forgettable in `Persuade` or `Experience` mode.
- **`quieter`**: The interface feels loud, visually noisy, or tiring—especially in `Operate` or `Read` mode.

---

## `bolder` Protocol (Amplify Intentional Presence)

1. **Check Mode Guardrail:** Only push dramatic visual boldness on `Persuade` or `Experience` surfaces (or explicitly requested editorial highlights). On `Operate`/`Read`, increase clarity and contrast rather than adding theatrics.
2. **Commit to Scale Contrast:** Widen the ratio between display headlines and body text (e.g., `clamp(2.5rem, 5vw, 4.75rem)` paired with a crisp `1rem` body). Tighten headline tracking to `-0.02em` to `-0.03em`.
3. **Sharpen Color Dominance:** Replace timid, evenly distributed palettes with a decisive surface ground (90%), structured secondary neutrals, and one sharp, high-contrast accent used intentionally.
4. **Upgrade Spatial Composition:** Replace symmetrical generic card grids with asymmetric splits, editorial alignment, generous negative space, or a single focal centerpiece.
5. **Author One Signature Moment:** Introduce one memorable interaction or transition (e.g., scroll-linked reveal, crisp hover state, or orchestrated hero entrance) rather than sprinkling small animations everywhere.
6. **Respect Craft Floor:** Never achieve "bold" via banned slop (gradient text, neon glow halos, heavy drop shadows, or emoji icons).

---

## `quieter` Protocol (Dial Down Visual Noise)

1. **Strip Decorative Chrome:** Remove unrequested gradients, glassmorphism blurs, floating badges, eyebrow tags, arbitrary section numbers, and unnecessary container borders.
2. **Compress Visual Weight:** Step headings down in weight (`700 → 500/600`), neutralize competing button styles so only **one** primary CTA holds solid fill per view, and demote secondary controls to ghost/outline/text links.
3. **Calm the Palette:** Reduce accent saturation or footprint to ≤10% of the viewport; shift pure `#000`/`#fff` harshness to refined off-black/off-white neutrals while preserving ≥4.5:1 contrast.
4. **Restore Breathing Room:** Increase whitespace around content groups and enforce `65–75ch` reading measure on text blocks.
5. **Tame Motion:** Replace entrance animations with fast, subtle state transitions (`150–250ms` ease-out) or remove motion entirely on recurring `Operate` controls.
````

## 文件：`references/playbooks/clarify.md`

````markdown
# Atomic Playbook: Clarify

Rewrite vague, robotic, or jargon-heavy UI copy into plain, direct, human language that earns user trust.

## When to Invoke
User asks to "improve the copy", "make it clearer", "remove AI tone", or `scripts/copy_lint.py` reports failures/warnings.

## Execution Steps

1. **Run Static Lint First (when files exist):**
   ```bash
   python3 /home/ubuntu/skills/frontend-design/scripts/copy_lint.py <target-file-or-dir>
   ```
   Fix every `FAIL` item immediately; review and resolve `WARN` items.
2. **Apply the 5 Plain-Copy Upgrades:**
   - **H1:** State the concrete category + audience/location in 2–8 words. Cut metaphors, riddles, and slogans.
   - **CTAs:** Replace generic labels (`Learn more`, `Explore`, `Submit`, `OK`, `了解更多`, `立即探索`) with `Verb + Object` (`Download PDF`, `Start 14-day trial`, `Save draft`).
   - **Headings:** Replace clever abstractions with concrete nouns or verifiable claims (`Pricing`, `Works with Postgres and Snowflake`).
   - **Form Labels & Errors:** Visible labels naming what goes in; errors stating both the rule and the fix (`Enter an email like name@company.com`).
   - **Destructive Dialogs:** Name the exact target and consequence, using asymmetric buttons (`Delete "Q4 Plan"` / `Keep Plan`).
3. **Enforce Factual Honesty:**
   - Delete invented testimonials, fake star ratings, fabricated customer counts, and placeholder strings (`Lorem ipsum`, `[TODO]`, `Acme Corp` unless requested).
   - Never alter verified product facts, prices, or legal copy from `PRODUCT.md` without explicit user permission.
   - Mark any necessary prototype approximations as `[Assumed]` / `data-assumed`.
4. **Read-Aloud Test:** Read every headline, button, and error aloud. If it sounds like a brochure or chatbot rather than a knowledgeable colleague speaking directly to a user, rewrite it shorter and plainer.
````

## 文件：`references/playbooks/distill.md`

````markdown
# Atomic Playbook: Distill

Subtract clutter, collapse redundant hierarchy, and strip an interface down to its highest-signal structure.

## When to Invoke
User asks to "simplify", "declutter", "make it cleaner", or a UX critique flags high Cognitive Load (`≥2/8` failures) or overcrowded screens.

## Execution Steps

1. **Identify the Single Primary Job:** Name the one action or takeaway this viewport exists to deliver. Everything else is secondary.
2. **Enforce Working Memory Ceiling (≤4 Rule):**
   - Audit every toolbar, card group, filter bar, and decision point.
   - Keep **1 primary action + 1–2 secondary actions** visible; move overflow actions into a clearly labeled menu (`More actions`).
   - Group sibling options past 4 items or push advanced settings behind progressive disclosure (expandable drawer/section).
3. **Eliminate Structural Redundancy:**
   - Flatten nested containers and remove wrapper cards that only hold one simple element.
   - Replace repetitive `icon + heading + paragraph` card grids with tighter typographic lists, tables, or single-column editorial layouts when items are homogeneous.
   - Merge duplicate labels, redundant subtitles, and decorative eyebrows/kickers.
4. **Tighten Copy Density:**
   - Cut introductory fluff and restatements of the heading.
   - Limit card descriptions to 1 concise sentence (≤18 words) with one concrete detail.
   - Let real UI previews or data speak instead of explaining them in prose.
5. **Verify Zero Value Loss:** Confirm every requirement from `PRODUCT.md` or the user brief remains findable in ≤2 clicks and no essential user control was silently deleted.
````

## 文件：`references/playbooks/harden.md`

````markdown
# Atomic Playbook: Harden

Stress-test and fortify an interface for production reality: edge states, extreme data lengths, responsiveness, accessibility, and failure recovery.

## When to Invoke
User asks to "make it production-ready", "handle edge cases", "fix layout breakage", or before shipping any interactive component/page.

## Execution Checklist

1. **All 6 Data & Async States:**
   - **Empty:** Explain why it is empty + provide one clear next action (never a blank white box).
   - **Loading:** Use stable skeleton placeholders or inline spinners that prevent layout shift (CLS).
   - **Error:** Plain-language diagnosis + recovery action (`Retry`, `Edit`, `Contact support`); preserve user input.
   - **Partial / Missing Fields:** Gracefully handle missing avatars, optional descriptions, or null metrics (`—` instead of `undefined`/`NaN`).
   - **Success / Confirmation:** Explicit, non-blocking feedback (toast, inline confirmation, updated state).
   - **Disabled / Read-only:** Clear visual affordance + brief reason why unavailable when non-obvious.
2. **Text & Data Overflow Hardening:**
   - Test with 3× longer strings (e.g., German/Chinese expansion, long emails, 60-char titles) and 0-length strings.
   - Apply intentional wrapping (`overflow-wrap: anywhere` on URLs/IDs), single-line truncation with `title`/tooltip where appropriate, and `min-w-0` on flex/grid children.
   - Use `font-variant-numeric: tabular-nums` on dynamic counters, prices, and table columns.
3. **Responsive & Touch Integrity:**
   - Verify zero horizontal overflow (`scrollWidth <= clientWidth`) at `1440px`, `1024px`, `768px`, `390px`, and `320px`.
   - Ensure all interactive controls meet `≥44×44px` touch target size on touch viewports.
   - Avoid hover-only critical controls (every hover action must have a touch/keyboard equivalent).
4. **Keyboard & Accessibility Hardening:**
   - Full `Tab` / `Shift+Tab` / `Enter` / `Space` / `Escape` navigation with visible `:focus-visible` rings.
   - Trap focus cleanly inside modals/drawers and return focus to the trigger on close.
   - Associate all `<label>` elements, `aria-invalid`, `aria-describedby` for form errors, and `aria-live="polite"` for async status updates.
   - Respect `@media (prefers-reduced-motion: reduce)`.
````

## 文件：`references/playbooks/onboard.md`

````markdown
# Atomic Playbook: Onboard

Design first-run experiences, progressive setup flows, and actionable empty states that get users to first value quickly without walls of text or forced gates.

## When to Invoke
User is designing or improving signup/onboarding flows, first-time dashboards, empty states, or feature adoption prompts.

## Core Rules

1. **Value Before Gatekeeping:** Let users inspect or experience core value before forcing account creation, email verification, or team invitations. Run email verification asynchronously with a non-blocking banner whenever security permits.
2. **Make Optional Steps Skippable:** Any step not strictly required for first use (team invites, avatar upload, billing details, integrations) must offer a clear secondary `"Skip for now"` exit.
3. **3+ Step Progress Clarity:** Display explicit progress (`Step 2 of 3 — Connect repository`), preserve entered data when navigating back, and keep each step to one clear decision (≤4 choices).
4. **Actionable Empty States:** Every empty list, table, or workspace must contain three parts:
   - What belongs here (plain 1-line explanation)
   - One primary `Verb + Object` button to create/import the first item
   - Optional secondary sample/template action (clearly labeled as starter template, never fake production data)
5. **Teach Through Action, Not Tooltips Tours:** Replace 7-step modal coachmark tours with inline contextual hints, smart defaults, and a single dismissible checklist (≤4 items) anchored to real tasks.
````

## 文件：`references/playbooks/polish.md`

````markdown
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
````

## 文件：`scripts/copy_lint.py`

```python
#!/usr/bin/env python3
"""Lightweight, zero-dependency static UX copy linter for HTML/JSX/TSX/Vue/MD.

Checks for placeholder residue, dead links, vague CTAs, and EN/ZH AI filler words.
Supports custom rules via --config <rules.json> for team/admin configurability.
Exit code: 0 if no FAIL items, 1 if any FAIL items exist.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT_RULES = {
    "fail_placeholders": [
        r"\blorem ipsum\b",
        r"\[TODO[^\]]*\]",
        r"\[NEED[^\]]*\]",
        r"\byour name here\b",
        r"\bto be added\b",
        r"待补充",
        r"占位文本",
    ],
    "fail_dead_links": [
        r'href\s*=\s*["\']\s*#\s*["\']',
        r'href\s*=\s*["\']\s*["\']',
    ],
    "fail_slop_words": [
        r"\bseamless(?:ly)?\b",
        r"\beffortless(?:ly)?\b",
        r"\bcutting-edge\b",
        r"\bgame-chang(?:er|ing)\b",
        r"\bnext-generation\b",
        r"\bsupercharge\b",
        r"\breimagine\b",
        r"一站式赋能",
        r"极致丝滑",
        r"颠覆性重塑",
        r"全方位打造",
    ],
    "warn_vague_ctas": [
        r">\s*(?:learn more|read more|explore|discover|click here|submit|ok)\s*<",
        r">\s*(?:了解更多|立即探索|点击这里|查看更多)\s*<",
    ],
    "warn_overused_ai_names": [
        r"\b(?:Kestrel|Halcyon|Lumen|Nimbus|Fieldnote)\b",
    ],
}

ALLOWED_EXTS = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".md"}


def load_rules(config_path: str | None) -> dict[str, list[str]]:
    rules = {k: list(v) for k, v in DEFAULT_RULES.items()}
    if config_path:
        custom = json.loads(Path(config_path).read_text(encoding="utf-8"))
        for key, patterns in custom.items():
            if isinstance(patterns, list):
                rules[key] = patterns
    return rules


def collect_files(targets: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw in targets:
        p = Path(raw)
        if p.is_file():
            files.append(p)
        elif p.is_dir():
            for child in sorted(p.rglob("*")):
                if child.is_file() and child.suffix.lower() in ALLOWED_EXTS:
                    if not any(part in {"node_modules", ".git", "dist", "build"} for part in child.parts):
                        files.append(child)
    return files


def scan_file(path: Path, rules: dict[str, list[str]]) -> list[dict]:
    findings: list[dict] = []
    try:
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError as exc:
        return [{"file": str(path), "line": 0, "severity": "FAIL", "rule": "read_error", "match": str(exc)}]

    for lineno, line in enumerate(lines, start=1):
        for rule_name, patterns in rules.items():
            severity = "FAIL" if rule_name.startswith("fail_") else "WARN"
            for pat in patterns:
                for m in re.finditer(pat, line, flags=re.IGNORECASE):
                    findings.append({
                        "file": str(path),
                        "line": lineno,
                        "severity": severity,
                        "rule": rule_name,
                        "match": m.group(0).strip(),
                    })
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Static UX copy linter (EN/ZH anti-AI slop & placeholders).")
    parser.add_argument("targets", nargs="+", help="Files or directories to scan")
    parser.add_argument("--config", help="Optional JSON file overriding/extending rule regex lists")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args()

    rules = load_rules(args.config)
    files = collect_files(args.targets)
    all_findings: list[dict] = []
    for f in files:
        all_findings.extend(scan_file(f, rules))

    fail_count = sum(1 for item in all_findings if item["severity"] == "FAIL")
    warn_count = sum(1 for item in all_findings if item["severity"] == "WARN")

    if args.json:
        print(json.dumps({
            "files_scanned": len(files),
            "fail_count": fail_count,
            "warn_count": warn_count,
            "findings": all_findings,
        }, ensure_ascii=False, indent=2))
    else:
        print(f"Scanned {len(files)} file(s): {fail_count} FAIL, {warn_count} WARN")
        for item in all_findings:
            print(f"[{item['severity']}] {item['file']}:{item['line']} ({item['rule']}): {item['match']}")

    return 1 if fail_count > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
```

