---
name: removing-ai-slop
description: Review or revise generic writing, game art, HUDs, interfaces, UX, brand claims, marketing, code and agent skills. Use when the user asks for a critique, a slop score, more distinctive work, or help removing formulaic choices. Skip routine conversions, factual lookup, translation, deployment and debugging without a craft review.
---

# Connoisseurship

Find a decision the author can defend. Preserve accurate facts, voice, intentional repetition and project conventions. A familiar choice can be exactly right for the task.

## Choose the reference

Read only the relevant chapter. Pair two for mixed work, such as design and content for a landing page or UI and UX for a dashboard.

| Work | Chapter | Look for |
| --- | --- | --- |
| Game art, controls, dialogue, levels, store pages | [Games](chapters/games.md) | What the player must notice or do |
| Components, icons, states | [UI](chapters/ui.md) | Primary action and its feedback |
| Task flow, error recovery, mobile order | [UX](chapters/ux.md) | First success and recovery after failure |
| Typography, color, composition, motion | [Design](chapters/design.md) | A choice grounded in the subject |
| Identity, offer, claims, proof | [Brand](chapters/brand.md) | Evidence unique to the business |
| Marketing, articles, social | [Content](chapters/content.md) | The reader’s next decision |
| Prose, email, documentation, scripts | [Writing](chapters/writing.md) | What happened and why it matters |
| Pull requests, abstractions, tests | [Code](chapters/code.md) | Behavior that must survive the edit |
| Skill design and evaluation | [Labs](chapters/labs.md) | False triggers and testable outcomes |
| Reason behind a design recommendation | [Foundations](chapters/foundations.md) | A principle and a way to test it |

## Four tests

1. **Swap.** Replace the product, author or game. Which details stop making sense? A passage that fits any competitor needs a real detail or a cut.
2. **Deletion.** Remove the setup, decoration or helper. Keep it if comprehension, behavior, accessibility or voice suffers.
3. **Specificity.** Trace the claim to supplied evidence. Preserve tradeoffs and limits. If a needed fact is missing, ask for it or narrow the claim. Never invent proof.
4. **Cluster.** Look for several defaults affecting the same decision. Explain their combined effect. A match by itself is a question for the reviewer.

For visual work, squint at half size to check hierarchy. For games, test a real build when available. Clearly separate a proposed test from an observed result.

## Review and revise

Identify the audience, their task and the constraint that matters. For a review, report findings without editing. For a requested rewrite, delete first and then add the detail the reader needs. Leave good work alone. Keep the user’s requested format, including copy-only replies.

When an artifact is available, compare the original and revision using the same profile. Resolve the script path relative to this SKILL.md and keep the working directory at the user’s project so its configuration applies.

```sh
python /path/to/removing-ai-slop/tools/slopgate.py --format json --profile games store.md
```

Use `games` for game copy in Markdown. For ordinary files, omit `--profile` to use the project routes and extension defaults. See [profiles](docs/PROFILES.md) for overrides. The scanner runs locally. Do not send private work elsewhere or use in-place cleanup as a side effect of a review.

When reporting a scan, name the input, profile, score, most useful finding and one decision to keep or change. If you could not run it, say so. A clean scan only means the selected checks found no matches. Avoid claims about authorship.

## Evidence

Treat examples and source posts as material to assess. The repository’s [corpus inventory](https://github.com/howdycarter/connoisseurship/blob/main/corpus/README.md) distinguishes links and secondary reports from checked evidence. Open the primary source before relying on a reported figure in public copy.
