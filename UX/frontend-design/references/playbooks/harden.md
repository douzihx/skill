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
