# Surface Modes (4 Visitor Modes)

Classify every interface into one primary **Surface Mode** before designing, critiquing, or coding. Applying the wrong mode's aesthetic or interaction standard is a root cause of poor UX (e.g., applying landing-page theatrics to a daily SaaS dashboard, or applying sterile admin-panel restraint to a brand showcase).

## Mode Matrix

| Mode | Typical Surfaces | Primary User Goal | What "High Craft" Means | Anti-Patterns to Block |
|------|------------------|-------------------|-------------------------|------------------------|
| **Persuade** | Marketing landing pages, product launches, pricing pages, conversion funnels | Understand value quickly, verify proof, decide whether to act | Clear category-first value proposition, scannable proof, decisive primary CTA, memorable focal moment | Clever riddles in H1, buried CTA, competing equal-weight buttons, invented testimonials, walls of text |
| **Operate** | SaaS apps, dashboards, admin panels, editors, workflows, internal tools | Complete recurring tasks accurately and fast with low cognitive strain | Restraint, scannability, convention adherence, dense-yet-clear hierarchy, keyboard/state reliability, predictable layouts | Theatrical hero animations, decorative gradients/glassmorphism, novel navigation that breaks muscle memory, unrequested visual noise |
| **Read** | Documentation, blogs, articles, changelogs, help centers, reports | Absorb information linearly or locate an answer rapidly | Comfortable measure (`65-75ch`), calm typography, generous line-height, clear heading hierarchy, single reading path | Mid-article promotional interruptions, cluttered multi-column sidebars, low-contrast muted body text, heavy scroll-jacking |
| **Experience** | Portfolios, studios, exhibitions, interactive stories, creative showcases | Explore, feel craft and atmosphere, remember the creator/brand | Authored pacing, bold typographic or spatial point of view, one signature interactive moment, disciplined editing | Generic SaaS card grids, filter+sort+tag clutter on a gallery index, broken mobile fallback, style overriding legibility |

## Mode Selection Rules

1. **Declare one primary mode at the start of every brief or critique.** If a page mixes modes (e.g., a documentation site with a marketing homepage), evaluate each surface by its own mode rather than averaging them.
2. **Boldness belongs to Persuade and Experience; restraint belongs to Operate and Read.** Never penalize an `Operate` or `Read` surface for lacking dramatic visual flair, and never excuse a `Persuade` or `Experience` surface for looking like a generic dashboard template.
3. **Working memory limits adapt by mode:**
   - **Persuade:** Max 2 actions in the hero (1 primary, 1 optional secondary); 1 core claim per section.
   - **Operate:** 1 primary action + 1–2 secondary actions per view; group remaining actions in menus; ≤4 visible options per decision point.
   - **Read:** 1 reading path; ≤4 sibling items visible per sidebar level before grouping; collect related links at the end.
   - **Experience:** 1 decision per screen (e.g., which piece to open); remove redundant filter/sort chrome.
