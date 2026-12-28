# UX: removing AI slop

Experience decisions: task hierarchy, flow, friction, states as the user meets them, labels, and the audit. This chapter synthesizes the UX half of the shared UI and UX corpus. It does not repeat the visual rules in [design](design.md) or the component rules in [ui](ui.md). Read those for construction. Read this for whether a person can finish the job.

See also: [design](design.md), [ui](ui.md), [content](content.md) for claims, [games](games.md) for tutorials and HUD flow. Index and the four tests: [../SKILL.md](../SKILL.md).

## Diagnosis in UX terms

The four root causes from [design](design.md) show up in flow as: no hierarchy, so every action competes; no specificity, so labels name categories instead of outcomes; no restraint, so every system is explained and shown at once; no opinion, so the flow could belong to any product. A beautiful screen that buries the primary action, clears the form on error, or dead-ends on an empty filter is still slop. It was generated happy-path only, and nobody walked the unhappy paths.

## Hierarchy of tasks

- One primary action per screen. Size, weight, and placement encode priority. Secondary actions are visibly quieter, often a plain text link. Two equal buttons means nobody decided.
- First screen carries the first win: the real product or task, one specific claim, one accent action. Proof sits next to the action it supports, not in a distant strip.
- Keep conventions that reduce friction: familiar nav, pricing where people expect it, section order where familiarity helps. Spend novelty where the product actually differs.
- Progressive disclosure over showing table, form, and export at once. Introduce a system when it is first used. Never explain unlock conditions, tabs, currencies, or badges before the user needs them. The game version of this rule is tutorial design in [games](games.md) G19 and G20.
- Density is a decision. Pick a target, generous or controlled, and hold it. Everything visible at once is not thoroughness. It is the absence of ranking.

## Labels, CTAs, and copy as interface

Copy rules for claims live in [content](content.md). Sentence-level tells live in [writing](writing.md). The interface layer is narrower:

- CTA labels are verbs with objects naming what happens next: "Send application," "Browse templates." "Get Started" and "Submit" as every CTA is the tell. Put price in the button if you charge, with one plain facts line under it.
- Headline equals buyer plus job plus specific outcome in one plain sentence, category in the line under it. If it fits a competitor unchanged, rewrite. That is the swap test from [../SKILL.md](../SKILL.md) applied to a heading.
- Delete subheads whose removal changes nothing. Feature bullets must be falsifiable in the UI or docs.
- Read every string as the user. Delete stack talk, brief talk, and server-state talk: tech-stack footers, "100 percent client-side processing," database fields as button labels, hints that repeat the button, disabled buttons labeled with instructions instead of the action.
- Badges only for unusual, changing state. A pulsing LIVE or SYNCED dot on something always true is decoration pretending to be information.
- AI actions are labeled by outcome, with preview, sources, accept, edit, and undo, and labeling that persists after save. A sparkle icon is not a label.

## States and unhappy paths

Component construction is in [ui](ui.md). The flow consequences:

- Empty state is a first win in one sentence, plus one button, a sample-data path, and few fields with sensible defaults. "Nothing here yet" above a 12-field form is a dead end.
- Errors sit inline next to the field, in plain language, with the fix. Typed input is preserved. Progress is saved. A red toast that vanishes in 3 seconds while the form clears itself is the canonical tell.
- Loading uses skeletons that match the coming layout. Permission states say what is missing and how to get it.
- Filters that empty the view say what was filtered out and offer a way back. A failed fetch must never render as all-zero stats. Zero is data. Failure is not.
- Design the fail state before generating content around it. The game form is win, fail, and checkpoint cost defined up front, [games](games.md) G26.

## Dashboards as decisions

Chart construction rules are in [ui](ui.md). The UX question comes first: what needs attention today? Three lead metrics with context against last week or target, the rest in a table. Only the anomaly gets strong color. Actions sit next to the data they act on. Annotate events and causes instead of decorating. A wall of twelve equal KPI tiles ranks nothing, so the user does the ranking work the design refused to do.

## Mobile and order

Mobile is not desktop stacked. Design the stack order: primary action visible without scrolling on a phone, filler below the fold or cut, menu present and working. Check the flow at phone width with real content lengths, long names, and empty states, not lorem-length placeholders.

## Removal workflow and audit

1. Brief first: who, what job, first win, three adjectives, sites to avoid. Name a reference world/aesthetic and commit; do not blend directions.
2. Design plan before code: 4-6 named hex colors with roles, display + body typefaces with weights/roles, layout concept (ASCII wireframe) with alignment rules, spacing/radius/elevation/motion tokens, explicit ban list. Review the plan against the brief and revise anything generic before coding.
3. Encode in DESIGN.md / AGENTS.md / tokens where the agent reads it every request, with checkable values and bans (numbers, counts, yes/no), not vibes ("subtle animations" changes nothing; the model thinks its default is subtle).
4. Build from existing design system / finished pages where possible; models are more convincing inside a system than inventing one per screen.
5. Review screenshots, not code, at multiple widths including mobile. Remove one accessory before shipping.
6. Audit order: squint (hierarchy at 50%), swap (competitor logo), font (name faces + why), color (accent ≤3 above fold), motion (disabled still good), copy (actual job named, numbers sourced), mobile (CTA without scroll), states (empty/error/loading/permission), cluster count (≥5 tells = redesign hero/system, not tweak).
7. Iterate: expect first output to contain the full suite; budget for revision rather than accepting "looks great" from the generator. Automated checkers that count same-size cards, gradient text, colored blurred shadows, hype words, and unsourced numbers on the rendered page beat prompt pleas.


Audit order in short: squint, swap, font, color count, motion disabled, copy, mobile, states, cluster count. Five or more tells means redesign the hero or system. Budget for revision. Expect the first generated output to contain the full suite of defaults, and do not accept "looks great" from the generator as evidence. Review screenshots at multiple widths, not code. Remove one accessory before shipping.


## Chapter checklist

- [ ] One primary action per screen, secondary actions visibly demoted
- [ ] First win reachable in the first screen, proof next to the action
- [ ] Systems introduced when first used, nothing explained before it is needed
- [ ] CTA labels name the outcome. No stack, brief, or server-state talk in strings
- [ ] Empty, loading, error, and permission paths walked end to end, input preserved
- [ ] Filtered-empty and failed-fetch states never masquerade as zero data
- [ ] Dashboard ranks attention: three lead metrics, anomaly colored, actions adjacent
- [ ] Mobile stack order designed, primary action visible without scrolling
- [ ] Screenshot review at multiple widths done, one accessory removed
- [ ] Cluster count under three, swap test fails to swap
