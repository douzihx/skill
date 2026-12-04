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
