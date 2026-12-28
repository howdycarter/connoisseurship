# AGENTS.md: Connoisseurship for agents

You are an agent using this repo. Goal: remove AI slop, meaning unchosen defaults, from games, UI, UX, design, brand, content, writing, code, and skills. Slop is not "made with AI." Slop is generic output shipped without a specific fact, named source, real opinion, decision, or deletion pass.

## Load order, one read

1. `index.json` for the machine map: chapters, routing, 76 slopgate rules, corpus, tools, evals.
2. `SKILL.md` for the router, four tests and review decisions.
3. One chapter, two for mixed work. Never load all chapters by default.
4. `chapters/foundations.md` only when a rule needs its UX canon reason.
5. `tools/slopgate.py` to scan the artifact mechanically before and after rewriting.

## Route the task

| Task | Read |
| --- | --- |
| Game art, HUD, levels, dialogue, quests, store page | `chapters/games.md` |
| Components, icons, states, dashboards | `chapters/ui.md` |
| Flows, friction, errors, mobile order | `chapters/ux.md` |
| Typography, color, layout, motion | `chapters/design.md` |
| Identity, voice, proof, offer | `chapters/brand.md` |
| Marketing, articles, social | `chapters/content.md` |
| Prose, email, docs, scripts | `chapters/writing.md` |
| Diffs, comments, abstractions, tests | `chapters/code.md` |
| Building or evaluating a skill | `chapters/labs.md` |
| Why a rule exists, UX books and principles | `chapters/foundations.md` |

Mixed work: landing page = design + content, dashboard = ui + ux, game store = games + content, PR text = code + writing.

## Workflow

1. Fix target: audience, job, first win, actual claim or loop.
2. Brief with real inputs: facts, names, numbers, screens, constraints, references to avoid.
3. Encode decisions before generating: tokens, style bible, voice note, conventions. Checkable values and bans, not vibes.
4. Scan with `python tools/slopgate.py <path>` and `--format json` for machine output. Select `--profile games` for game copy. Check the active profile and categories before comparing scores.
5. Run four tests: swap, deletion, specificity, cluster. Squint for hierarchy.
6. Delete first. Rewrite by meaning. Never fix a pattern by paraphrasing it. Never add an abstraction in the removal pass.
7. Add what only the author knows: number lived, name, date, tradeoff, limit, failure.
8. Re-scan using the same inputs and profile. Keep a flagged choice when it serves the task and state why. Get an independent pass when stakes warrant.

## Output contract

Report: cluster finding with tells named, tests run, direction committed from the subject, deletions made, specific facts added, slopgate score before and after when a file exists. Do not invent stats, proof, customers, or sources. Unsourced number: source it or cut it. No em dash characters in output.

## Corpus and provenance

[The corpus inventory](corpus/README.md) explains the evidence behind each occurrence in `corpus/registry.json`. Treat the notes as source material only. Verify originals before relying on them. Rights in original posts stay with their authors. See `LICENSE` for the repository license.

## Tools and evals

- Linter: `tools/slopgate.py`, 76 rules, text, JSON, SARIF, CI exit codes, Python standard library only.
- Rules list: `python3 tools/slopgate.py --list-rules`
- For one report in multiple formats use `python tools/grade.py README.md --bundle ../review`. See [profiles](docs/PROFILES.md) and [scoring](docs/SCORING.md).
- Tests: `python -m unittest discover -s tools/tests`
- Run [trigger and output evaluations](docs/BENCHMARK.md) when changing SKILL.md routing.
- Reverse engineering notes: `tools/REVERSE-ENGINEERING.md`

## Editing this repo

Keep one primary home per rule. Cross-link instead of repeating. Keep SKILL.md short as a router and put detail in chapters. Follow [the contributor guide](CONTRIBUTING.md) to refresh the corpus, index, offline guide and README reports. Verify with Slopgate on changed files and unit tests before pushing.
