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
