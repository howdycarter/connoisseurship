---
name: removing-ai-slop
description: Remove AI slop and templated defaults from games, UI, UX, design, brand, content, writing, code, and skills themselves. Use whenever building, auditing, scoring, or rewriting a page, screen, dashboard, landing page, game HUD, store page, dialogue, post, email, proposal, README, or diff that reads generic, AI-written, templated, or unchosen, even if user does not say slop. Do NOT use for file conversion, deployment, translation, or factual lookup with no craft judgment.
---

# Removing AI slop: master library

Slop is not "made with AI." Slop is unchosen defaults: fluent, generic, unverified output that could belong to anyone, shipped without a specific fact, a named source, a real opinion, a decision, or a deletion pass. Unguided models sample the statistical average, so the same fonts, gradients, sentence shapes, abstractions, and quest templates recur. Removal alone is not enough. Deleting the purple, the buzzword, or the helper while staying generic still reads as slop. Commit to a direction derived from the subject, then encode it where the next draft starts from decisions.

This library deduplicates the six single-topic skills (`anti-slop-ui`, `anti-slop-ux`, `anti-slop-games`, `anti-slop-content`, `anti-slop-writing`, `anti-slop-code`) and the corpus in `~/workspace/anti-slop-x-corpus/`. Each rule has one primary home below. Other chapters cross-link instead of repeating it. The individual skills stay untouched and remain valid entry points.

## Route to a chapter

| Work | Chapter | Start with |
| --- | --- | --- |
| Any of the below, when a rule needs its reason: the UX and design canon (Nielsen, Norman, Krug, Tufte, Rams, Gestalt, Fitts/Hick/Miller, WCAG, Material/HIG, Refactoring UI, Laws of UX) mapped to anti-slop rules and tests | [chapters/foundations.md](chapters/foundations.md) | Name the governing principles before building; critique by principle, not vibe |
| Game art, HUD, levels, dialogue, quests, icons, store page, trailer | [chapters/games.md](chapters/games.md) | Style bible, greybox loop, real gameplay proof |
| Components, icons, imagery, states, dashboards, landing composition | [chapters/ui.md](chapters/ui.md) | One primary action, real product, designed states |
| Flows, hierarchy of tasks, friction, errors, mobile order, audit | [chapters/ux.md](chapters/ux.md) | First win, unhappy paths, five-minute test |
| Typography, color, layout, surfaces, motion, second-wave defaults | [chapters/design.md](chapters/design.md) | Named palette, type ramp, tokens before code |
| Identity, voice, proof, distinctiveness, naming of the offer | [chapters/brand.md](chapters/brand.md) | Swap test, opinion, sourced proof |
| Marketing pages, articles, FAQs, social posts | [chapters/content.md](chapters/content.md) | Direct answer, original element, one CTA |
| Prose, email, docs, essays, scripts | [chapters/writing.md](chapters/writing.md) | Claim first, plain verbs, read aloud |
| Diffs, comments, abstractions, tests, PR text | [chapters/code.md](chapters/code.md) | Does it need to exist, delete first |
| Building or evaluating a skill, comparing Anthropic/OpenAI/Gemini/Microsoft skill libraries | [chapters/labs.md](chapters/labs.md) | Frontmatter router, progressive disclosure, evals |

Mixed work reads two chapters, no more. A landing page is [design](chapters/design.md) plus [content](chapters/content.md), with [brand](chapters/brand.md) for proof. A game store page is [games](chapters/games.md) plus [content](chapters/content.md). A dashboard is [ui](chapters/ui.md) plus [ux](chapters/ux.md). A PR description is [code](chapters/code.md) plus [writing](chapters/writing.md).

## The four tests

Run all four. One tell proves nothing. A cluster is the finding.

1. **Swap test.** Replace the author, brand, product, game, or repo name with a competitor or unrelated project. If nothing breaks, the work carries no information about this subject. Variants: cover the logo on a page, move a function or comment into an unrelated repo, rename the game in its store copy.
2. **Deletion test.** Cut the first sentence, the last sentence, transitions, adjectives, decorative layers, and any element whose job you cannot name. If meaning, hierarchy, or play survives, the cut part was filler. In code and UI, deletion is the default fix, not rewriting.
3. **Specificity test.** Name the person, number, date, place, mechanism, tradeoff, constraint, or real screen. If the work cannot, it asserts importance instead of showing it. Every number needs a source you can open.
4. **Cluster test.** Count unchosen defaults in one view, page, post, diff, or screen. One is a prompt to look. Three or more is a rewrite signal. Five or more on a page means redesign the hero or system, not tweak details. Density matters more than any single hit.

Supporting checks, by medium: squint test for hierarchy at 50 percent zoom ([design](chapters/design.md), [ux](chapters/ux.md)), portability test for code ([code](chapters/code.md)), downscale and glance tests for games ([games](chapters/games.md)), read-aloud for prose and dialogue ([writing](chapters/writing.md), [games](chapters/games.md)).


## Removal workflow, every medium

1. Fix the target first: audience, job, first win, and the actual claim or loop. Slop fills the space where a decision should be.
2. Brief with real inputs: facts, names, numbers, screens, constraints, references to avoid. Thin briefs are the main cause. A cleverer prompt is not the fix.
3. Encode decisions before generating: tokens and a design spec, a style bible, a voice note, a lore bible, codebase conventions. Use checkable values and bans, not vibes. "Subtle" changes nothing, because the model thinks its default is subtle.
4. Scan mechanically for the chapter catalog, then judge clusters by eye, ear, screenshot, or playtest. Automated counts of cards, gradients, hype words, and unsourced numbers beat prompt pleas.
5. Delete first. Rewrite by meaning, finding by finding. Never fix a pattern by paraphrasing the pattern, and never add an abstraction, layer, or section in the pass that removes one.
6. Add what only the author knows: a number lived, a name, a date, a tradeoff, a limit admitted, a thing that went wrong.
7. Re-scan after the rewrite. The same priors reintroduce slop. Loop until a scan comes back clean, then get an independent pass where the stakes warrant it. The author of the bug, page, or draft is the worst reviewer of it.

## Deduplication map

- Typography, color, layout, cards, motion, and second-wave defaults lived in both the UI and UX skills. Primary home: [design](chapters/design.md). UI keeps components and data display. UX keeps task flow and states as experience, synthesized rather than copied.
- Hype vocabulary lived in UI copy, content, writing, and games. Primary homes by use: sentence-level tells in [writing](chapters/writing.md), claims and proof in [content](chapters/content.md), labels and CTAs in [ux](chapters/ux.md), player-facing text in [games](chapters/games.md) rule G49.
- Fake proof and invented numbers: [brand](chapters/brand.md) owns the principle, [content](chapters/content.md) owns the publish gate, [games](chapters/games.md) owns store and trailer proof.
- States (empty, loading, error, permission): component rules in [ui](chapters/ui.md), flow consequences in [ux](chapters/ux.md).
- Sources are kept with their primary chapter: design sources in [design](chapters/design.md), prose, content, and code sources in their chapters, game sources S1 to S21 in [games](chapters/games.md).

## Provenance and limits

Compiled 2026-12-27 from the corpus in `~/workspace/anti-slop-x-corpus/` (`ui-ux.md`, `content-code.md`, `games.md`, `x-initial.md`), which paraphrases the public sources listed in each chapter. No source text is reproduced beyond short stock phrases that are themselves the tells being named.

Honest limits, carried from the corpus: the X capture was blocked after 4 posts on the first screen, so no large X post count is claimed anywhere in this library. The games corpus found no indexed X results and cites no X posts. Several statistics are single-source or author-measured and are labeled as reported in place, including landing-page prevalence counts and platform-penalty claims. Treat those as directional. The strongest backbone for prose is the Wikipedia "Signs of AI writing" field guide, reached through secondary summaries rather than the page itself. Practitioner checklists agree closely on the tell lists, which is the useful signal. Re-run an X sweep and open primary sources before citing any figure externally.

## Pre-ship gate

- [ ] Cluster test run: fewer than three unchosen defaults in any one view, page, post, or diff
- [ ] Swap test fails to swap: a competitor, author, or repo name breaks it
- [ ] Deletion test run: setup, summary, adjectives, and jobless elements cut
- [ ] Specificity test passed: a named person, number, date, mechanism, or real screen a model could not invent
- [ ] Every number and claim traces to a source that was opened
- [ ] Real product, real gameplay, or real evidence shown, not a rendering of the idea
- [ ] States designed where the medium has them: empty, loading, error, permission, fail
- [ ] Re-scan after rewrite, plus read aloud, screenshot critique, or playtest as the medium demands
- [ ] No em dash characters in the output. Use a period, comma, colon, or parentheses
