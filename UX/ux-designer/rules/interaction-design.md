# Rule: Interaction Design & UX Copywriting

**Priority:** HIGH
**Category:** Interaction Design

## Description

Interaction design covers user flows and interface copy — the two elements that most directly determine whether users complete tasks, trust the product, or abandon it.

## User Flow Best Practices

### Design Principles
- Map the happy path first, then explicitly design **empty, loading, error, partial-data, and overflow** states.
- Minimize steps — every extra step drops completion rate.
- Show clear progress indicators for flows with 3+ steps (`Step 2 of 4`).
- Allow backward navigation without losing entered data; auto-save drafts when possible.
- Allow skipping optional steps (e.g., team invites during solo onboarding).
- Confirm destructive actions with explicit consequences and asymmetric labels.

### Error Recovery
- Validate inline as early as helpful (never wipe valid inputs on error).
- State **what happened** and **how to fix it** in plain language.
- Never blame the user (*"We couldn't find that page"* instead of *"You entered a wrong URL"*).

---

## Anti-AI UX Copywriting Rules

Write every sentence as something you would say out loud to a real customer. A stranger should understand what the product is and does within 5 seconds.

### Five Hard Copy Rules
1. **Category-First H1:** Name the actual product category (and who it is for or where it is) in 2–8 words. Never use riddles, moods, or empty slogans as H1.
   - ❌ *"Where the city climbs"* → ✅ *"Climbing gym with 180 routes in Leipzig"*
   - ❌ *"Every shift, sorted"* → ✅ *"Shift planning for restaurant teams"*
2. **One Hard Fact Above the Fold:** Include at least one concrete fact (number, price, timeframe, location, or capability) on the first screen.
3. **Concrete Nouns in Headings:** Every section heading names a real thing or makes a plain, verifiable claim (1–6 words). Avoid coy labels or questions (except in FAQs).
4. **Verb + Object Buttons:** Every CTA states the action and what the user gets (1–5 words): *"Start free trial"*, *"Save draft"*, *"Delete project"*.
   - **Banned vague CTAs:** `Learn more`, `Explore`, `Discover`, `Click here`, `Submit`, `OK`, `Get started` (when standalone without context), `了解更多`, `立即探索`, `点击这里`, `提交`.
5. **Action Consistency & Economy:** Keep primary action wording identical across nav, hero, and footer. Limit hero actions to at most 2 (1 primary + 1 secondary).

### Factual Honesty & No-Invention Rules
- **No invented proof:** Never fabricate testimonials, star ratings, review counts, customer logos, awards, or statistics. If real proof is absent, state plain product facts or omit the section.
- **No placeholder residue:** Never ship `[TODO]`, `Lorem ipsum`, `Your name here`, `(sample)`, or dead `href="#"` links.
- **Mark assumptions explicitly:** When real data (prices, hours, metrics) is missing in a prototype/brief, mark it as `[Assumed]` in specs or `data-assumed` in code, and list it in the handoff report.
- **Banned AI filler words:** Avoid empty amplifiers such as *seamless, effortless, cutting-edge, unlock, elevate, supercharge, reimagine, next-generation, game-changing, robust, powerful* (and Chinese equivalents like *一站式赋能, 极致丝滑, 颠覆性重塑, 全方位打造*).

### Microcopy Quick Reference

| Context | ❌ Weak | ✅ Strong |
|---------|---------|----------|
| Primary button | Submit / OK | Save Changes / Create Account |
| Destructive modal | "Are you sure?" [Yes] [No] | "Delete 'Q4 Report'? This permanently removes 12 files." [Delete Report] [Keep Report] |
| Empty state | No items found | "No projects yet. Create your first project to track tasks." [Create Project] |
| Form error | Invalid input | "Password must be at least 8 characters." |
| Confirmation | Done! | "Invoice #1042 sent to billing@acme.com." |
