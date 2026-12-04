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
