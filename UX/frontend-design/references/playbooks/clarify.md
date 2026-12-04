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
