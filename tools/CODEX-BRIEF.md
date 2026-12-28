# Codex brief: Connoisseurship

From Chris Carter, Dec 27, 2026, 11:08 PM CT. Sent via Muse (Chris Jr.) to Codex on Dragon Automation (Steam Deck).

## Goal

Build Connoisseurship into a public, MIT licensed repo and library that removes AI slop through taste. The name is the thesis. Connoisseurship is trained taste: the ability to name which established principle a screen, page, chart, flow, game, or diff honors or breaks, and why.

Slop is not "made with AI." Slop is unchosen defaults. Fluent, generic, unverified output that could belong to anyone, shipped without a specific fact, a named source, a real opinion, a decision, or a deletion pass. Removal alone is not enough. Deleting the purple gradient or the buzzword while staying generic still reads as slop. Commit to a direction derived from the subject, then encode it where the next draft starts from decisions.

Deliverables, in order:

1. A master library a human or an agent can read in one sitting and apply the same day.
2. A deterministic tool, slopgate, that a CI job can run with no network and no model at scan time.
3. A public GitHub repo, howdycarter/connoisseurship, polished enough that a stranger trusts it in 30 seconds.
4. A docs site that shows the standard instead of describing it.
5. Logo and UX foundations that pass our own gate. If our own README scores below 90, we do not ship.

## What exists today, verified Dec 27, 2026

All counts below were read live from disk on Dec 27, 2026 before this brief was written. Re-verify before you quote any of them in public copy. A count you did not recount is a claim, not a fact.

### Corpus: ~/workspace/anti-slop-x-corpus/

Batch 2 files, X status URLs counted by grep, all unique within batch 2:

| File | Lines | X status URLs |
| --- | ---: | ---: |
| batch2-code.md | 507 | 100 |
| batch2-writing.md | 114 | 100 |
| batch2-ux-design.md | 110 | 100 |
| batch2-games.md | 104 | 100 |
| batch2-video-music.md | 90 | 45 |
| batch2-ui.md | 46 | 42 |
| batch2-general.md | 40 | 30 |
| Batch 2 total | 1011 | 517 |

517 batch 2 X URLs, 517 unique. No duplicates inside batch 2.

Full corpus directory, 15 files, 2190 lines total. The other files are README-100.md, content-code.md (331 lines), games.md (386 lines), ui-ux.md (204 lines), x-games.md (41 lines), x-initial.md (12 lines), x-ui-ux-design.md (55 lines), and x-writing-content-code.md (145 lines). Across all corpus files: 623 X or Twitter URLs, 621 unique.

Provenance limits you must carry forward, not launder away:

- Batch 2 was collected Dec 27, 2026 via browser.search. Direct site:x.com queries returned no results in that tool, so status URLs were copied verbatim from secondary pages and search snippets that printed them. No URLs were constructed. Paraphrase grades run A (post text reproduced by source) to C (URL with thin context). See the header in batch2-general.md.
- The first X capture was blocked after 4 posts on the first screen. The master library states this plainly and claims no large X post count from that capture. Keep that honesty.
- The games corpus found no indexed X results in its first pass and cites no X posts there. Batch 2 games is separate. Do not merge the two claims.
- Several statistics in the corpus are single-source or author-measured. They stay labeled as reported, with sample size, population, and fielding dates, or "sample size not published." That rule applies to every research figure in the repo, the docs, and any launch post.

Corpus is source material, not publishable copy. Paraphrase. Short stock phrases that are themselves the tells being named are the only quoted text allowed. Do not republish post text at length. Do not scrape X behind a login. Public browsing and alerts only for BidNet, PlanetBids, and Jaggaer style surfaces, and the same restraint here.

### Master library: ~/workspace/custom-skills/removing-ai-slop/

SKILL.md (74 lines) plus 9 chapters, 1334 lines of chapters:

| Chapter | Lines | Job |
| --- | ---: | --- |
| chapters/foundations.md | 244 | The canon under the rules. Nielsen, Norman, Krug, Tufte, Rams, Gestalt, Fitts, Hick, Miller, WCAG, Material and HIG, Refactoring UI, Laws of UX, each mapped to an anti-slop rule and a test |
| chapters/games.md | 409 | Game art, HUD, levels, dialogue, quests, icons, store page, trailer. Rules G1 to G64 range, sources S1 to S21 |
| chapters/design.md | 157 | Typography, color, layout, surfaces, motion, second-wave defaults |
| chapters/writing.md | 127 | Prose, email, docs, essays, scripts |
| chapters/content.md | 110 | Marketing pages, articles, FAQs, social posts |
| chapters/code.md | 106 | Diffs, comments, abstractions, tests, PR text |
| chapters/ux.md | 73 | Flows, task hierarchy, friction, errors, mobile order, audit |
| chapters/ui.md | 64 | Components, icons, imagery, states, dashboards, landing composition |
| chapters/brand.md | 54 | Identity, voice, proof, distinctiveness, naming the offer |

The library deduplicates six single-topic skills: anti-slop-ui, anti-slop-ux, anti-slop-games, anti-slop-content, anti-slop-writing, anti-slop-code. Those skills stay untouched. Each rule has one primary home in the master library. Other chapters cross-link instead of repeating it. Keep that discipline when you expand. A rule stated twice will drift.

Four tests govern every chapter. Run all four. One tell proves nothing. A cluster is the finding.

1. Swap test. Replace the author, brand, product, game, or repo name with a competitor. If nothing breaks, the work carries no information about this subject.
2. Deletion test. Cut the first sentence, the last sentence, transitions, adjectives, decorative layers, and any element whose job you cannot name. If meaning survives, the cut part was filler.
3. Specificity test. Name the person, number, date, place, mechanism, tradeoff, constraint, or real screen. Every number needs a source you can open.
4. Cluster test. Count unchosen defaults in one view. One is a prompt to look. Three or more is a rewrite signal. Five or more means redesign the system, not tweak details.

Foundations is the reference shelf and the differentiator. Most anti-slop repos list tells. Ours grounds each tell in work published between 1912 and 2020. Example mappings already in foundations.md: equal-weight cards break hierarchy, fake controls break Norman signifiers, twelve KPI tiles break Miller and Tufte at once, a gradient hero breaks Rams before it breaks taste. Expand foundations before you expand tell lists. Taste with citations beats taste as vibe.

### Tool: ~/workspace/anti-slop-tools/slopgate.py

One Python file, 844 lines, standard library only, no network, no model at scan time. SHA-256 at brief time: cdb84c857bfc6f3c85d1e408ae7b8eea9cb28ff81865bea696cd03c9d87c5bc6.

76 rules in six categories, verified by running --list-rules:

- writing, 21 rules, W001 to W021. Em dashes, stock vocabulary, negative parallelism, throat-clearing, faux insight, colon reveals, trailing -ing analysis, vague attribution, chatbot residue, empty openers and closers, transition stacking, forced triads, copula avoidance, uniform cadence computed from sentence lengths, bold-label bullets, emoji markers, mic-drop lines, engagement bait, hashtag walls, retired thread formulas.
- content and brand, 6 rules, C001 to C006. Abstract nouns, unsourced statistics, fake-proof patterns, generic CTAs, promotional superlatives, and a computed specificity check.
- code, 16 rules, K001 to K016. Narrated comments, diff-narration comments, debug logs, swallowed errors, silent fallbacks, any-casts and ts-ignore, generic names, ownerless TODOs, commented-out code, triple null checks, divider comments, generated-by footers, non-null assertions, broad excepts, tests that cannot fail, verbose temporaries.
- ui, design, and ux, 20 rules, U001 to U020. Purple gradients, gradient text, reflex sans, eyebrow kickers, emoji iconography, glassmorphism, transition-all, hover scale, uniform radius and shadow, hero pill badges, everything centered, untouched framework palette, dark glow, side-tab borders, placeholder imagery, pulsing badges, vague error copy, bento by reflex, and a computed second-wave check for cream plus editorial serif plus terracotta in one file.
- games, 8 rules, G001 to G008. Fetch, kill, and collect quest templates, infinite-content claims, marketing verbs in player-facing text, name soup, debug artifacts in strings, NPC customer-service voice, store over-promises, welcome-screen filler. Mapped to the master library G-rules.
- artifact, 5 rules, A001 to A005. Invisible and bidi characters, unfilled placeholder slots, AI tracking parameters, leaked chat turns, and the cluster rule. Five or more distinct tells in one file is itself a finding.

Behavior that already works and must not regress:

- Exit codes 0 gate passed, 1 gate failed, 2 usage or IO error. Gate fails below --min-score, default 80, or on any finding at --fail-on severity, default error.
- Scoring starts at 100. Each rule deducts its weight per hit, capped per rule. Grades A 90+, B 80+, C 65+, D 50+, F below.
- Every finding carries file, line, column, excerpt, severity, a concrete fix, and the master-library source. The test suite enforces fix and source on every rule.
- Text, JSON, and SARIF output. JSON adds per-file metrics: word count, distinct rules, em dashes per 1000 words, sentence-length spread, specificity markers.
- Prose checks mask fenced code, inline code, and blockquotes first. Quoted material is not the author prose.
- Config via .slopgate.json or --config: min_score, fail_on, disable, allow_words, severity overrides, ignore globs. Example at .slopgate.json.example.
- Inline suppression, same line or line above: slopgate: ignore W002, inside the host comment syntax.
- Baseline mode: --write-baseline and --baseline, so CI fails only on new findings.
- One mechanical fix only: --fix-invisible strips zero-width and bidi characters. Everything else is a finding with a fix suggestion. Do not add auto-rewrite by paraphrase. A tool that rewrites prose by paraphrasing the pattern produces cleaner slop.
- It never claims a file was written by AI. Keep that sentence in the README and in --help. It is the trust line.

Tests: tests/test_slopgate.py, 162 lines, 20 tests, all passing Dec 27, 2026 via python3 -m unittest discover -s anti-slop-tools/tests. Fixtures in tests/fixtures/: slop.md, clean.md, slop.py, clean.py, slop.html, clean.html, slop-game.md. Note pytest is not installed in the Muse VM python. Use unittest, or add pytest only as a dev extra with a unittest fallback in CI.

Self-check at brief time: slopgate on its own README.md and on the master SKILL.md scores 100/100, grade A, 0 findings, gate PASS. Hold that line for every file you touch.

Supporting files in anti-slop-tools/:

- README.md, 8148 bytes. Tool README. Keep it tool-scoped. The repo README is a different document, see repo plan below.
- README-hero.md, 666 bytes. Paste-ready repo hero. Assumes the logo at assets/connoisseurship-logo.svg. The wordmark carries the name, so no duplicate H1. Alt text carries it for screen readers and search.
- REVERSE-ENGINEERING.md, 6178 bytes. Thirteen repos shallow-cloned and read, plus five supplement repos found by web search and labeled SUPPLEMENT. No code copied from any of them. Repos with no license were treated as learn-the-approach-only. Keep the license column honest when you extend it.
- .slopgate.json.example.

### Logo assets: ~/workspace/anti-slop-tools/assets/

- connoisseurship-logo.svg, 6398 bytes. SHA-256 6e7b5022b0cedd847b97909c57e5855d3a173db178b0fe945e042d55e4d7db38.
- connoisseurship-logo.png, 205406 bytes, 2400 by 1720, RGB. SHA-256 d22b21cb33a42e0867f8ec06884d14ecc4ab3c50f637268bf8e6a4344630da77.

Hero copy already staged in README-hero.md: "A small-batch library for people who can tell the difference." Links: Install, Usage, The Standard. Alt text: "Connoisseurship. Removing AI slop through taste. Est. 2026, vintage MMXXVI."

Logo rules: the SVG is the source. The PNG is a render. If you change one, regenerate the other and record both hashes in the commit message or PR description. Check the logo at 16 pixels, 32 pixels, and README width. Check it in light mode and dark mode on GitHub. A wordmark that only works at 680 pixels wide is a poster, not a logo. No gradient text, no purple, no sparkle icon, no emoji. Our own U001, U002, and U005 rules apply to us first.

### Repo plan: howdycarter/connoisseurship

Status at brief time, verified Dec 27, 2026: the repo does not exist yet. gh repo view howdycarter/connoisseurship returns "Could not resolve to a Repository with the name 'howdycarter/connoisseurship'." Plan for creation. Do not assume it exists, and do not push from the Steam Deck. See hard limits below.

Target: public repo, MIT license, owner howdycarter.

Proposed layout. Argue with it in your report if you have a better one, then build the better one:

- README.md. Repo front door. Hero from README-hero.md, one-sentence thesis, install, usage, the four tests, chapter map, slopgate summary with rule count, foundations pitch, contributing, license. No duplicate H1 under the wordmark.
- LICENSE. MIT, copyright Chris Carter, year 2026.
- library/. The master library, copied from custom-skills/removing-ai-slop/. SKILL.md becomes library/README.md or stays SKILL.md for agent skill loaders. Decide once, document why, keep internal links working. Chapters keep their names: foundations, games, ui, ux, design, brand, content, writing, code.
- slopgate.py at repo root, or tools/slopgate.py with a root shim. One file, stdlib only, stays true either way. If you package it, the single-file copy-paste path must still work.
- tests/. test_slopgate.py plus fixtures, runnable with python3 -m unittest discover.
- assets/. Logo SVG and PNG, plus any social preview image, 1280 by 640, generated from the SVG.
- docs/. Docs site source. See task 4.
- corpus/. Optional and gated. Only publish corpus material that is paraphrased, graded, and license-clean, with provenance headers intact. Raw post text does not go public. If in doubt, keep corpus out of the public repo and publish a corpus README that describes counts, method, and limits. Chris decides this one. Flag it, do not decide it alone.
- .github/workflows/. CI. See task 3.
- .slopgate.json at repo root, tuned so the repo passes its own gate in CI. Dogfood or delete the claim.
- CONTRIBUTING.md, CODE_OF_CONDUCT.md, SECURITY.md, CHANGELOG.md. Short, plain, specific. A contributing guide that could belong to any repo fails the swap test.
- pyproject.toml only if it earns its place: console script entry point, no runtime dependencies. Version in one place.

## Tasks for Codex

Work in this order. Report after each numbered task with evidence, not adjectives: file paths, test output, slopgate scores, rendered screenshots where visual.

### 1. Expand the library

- Foundations first. Add the missing canon with the same mapping discipline: principle, anti-slop rule, test. Candidates: Gestalt laws in full, Fitts, Hick, and Miller with numbers and limits, WCAG 2.2 success criteria that generated UI breaks most, Material and Apple HIG points of agreement and disagreement, Refactoring UI, Laws of UX, plus one shelf each for writing (Orwell, Zinsser, Strunk and White with caveats), code (Kernighan, Pike, Raymond with caveats), and games (Schell, Koster, or the chapter sources already cited). Paraphrase every source. No long quotes. Every statistic carries n, population, and fielding dates, or the label "sample size not published."
- Mine batch 2 for rules the library does not have yet. 517 posts is a lot of signal. For each new rule: name the tell, show the cluster it travels in, give the fix, cite the corpus file and grade, assign one primary chapter home. If a batch 2 theme is already covered, strengthen the existing rule with the new evidence instead of adding a duplicate.
- Video and music is the gap. batch2-video-music.md holds 45 URLs and the library has no chapter for it. Draft chapters/video-music.md or fold it into content and games with reasons. Cover: stock AI video motion, uncanny hands and text, loop bait, AI music tells in arrangement and lyrics, disclosure norms. Ground it in foundations where you can. Flag what is corpus-reported versus verified.
- Tighten, do not just add. Run the deletion test on every chapter. Cut setup paragraphs, summary closers, and any sentence that restates the heading. Target: each chapter shorter or denser after your pass, never longer and thinner.
- Cross-link audit. Every rule has one primary home. Every other mention links there. No orphan rules, no chapter that repeats another chapter list.

### 2. Harden slopgate

Keep the contract: one file, stdlib only, no network, no model, deterministic, exit codes 0, 1, 2, never claims AI authorship.

- AST pass for code rules. Replace regex-only code checks with Python ast where the file is Python: swallowed errors, broad excepts, commented-out code heuristics, tests that cannot fail, verbose temporaries, generic names with scope awareness. For JS and TS, keep regex but tighten false positives with fixtures. A rule that fires on clean code in the wild gets disabled, then the whole gate gets deleted. Precision beats recall.
- Image and layout checks. New profile or file types for HTML and CSS that go past string matching: parse CSS declarations, compute color pairs and flag the purple gradient family by hue range, count distinct radii and shadows, measure centered-text share, detect eyebrow plus H1 plus pill badge composition in DOM order, check image alt text quality and placeholder sources, flag emoji in icon slots. For raster images, stdlib only means header parsing and pixel sampling via a minimal PNG decoder or a documented optional dependency. Propose the boundary in your report before you add any dependency. Optional and off by default is acceptable. Required is not.
- False-positive suite. Add clean fixtures that look like real work: a dense docs page, a real dashboard HTML file, idiomatic Python with justified broad excepts, prose with intentional repetition. Every new rule ships with a slop fixture, a clean fixture, and a test. No exceptions.
- Performance and robustness. Binary files, huge files, minified files, symlinks, unreadable files, and empty files all exit cleanly with code 2 or a skip note, never a traceback. Add tests for each.
- Rule metadata. --list-rules output stays stable and parseable. Consider --format json for --list-rules. Every rule keeps id, category, severity, weight, cap, fix, and source. New rules get the next id in their category. Never reuse a retired id.
- Config and baseline polish. Document every config key with an example. Baseline file format versioned. A stale baseline entry warns instead of failing silently.
- Self-gate. CI runs slopgate on the repo itself: README, library, docs, and code comments. Score 90 or above, zero error findings. If a rule fires on our own text and the text is right, fix the rule and add the regression fixture. If the text is wrong, fix the text.

### 3. GitHub repo polish and CI

- Prepare the repo locally on the Deck. Do not push. See hard limits. Chris or Muse creates howdycarter/connoisseurship and pushes after review.
- README that passes the swap test. A stranger learns what it is, who it is for, how to run it in one command, and what the standard is, in 30 seconds. Real output in a fenced block, copied from an actual run, with the score line intact. No stock badges wall. Badges only for things that are true: CI status, license, Python version.
- Repo metadata staged for creation: description, topics, homepage URL, social preview image. Write them into a REPO-SETUP.md checklist so creation is copy, paste, done. Suggested description to argue with: "Removing AI slop through taste. A library and a linter for writing, code, UI, UX, design, brand, content, and games."
- CI in .github/workflows/: unittest matrix on Python 3.9, 3.11, and 3.13, slopgate self-gate, link check for library cross-links, and a docs build check. Pin actions by version. No secrets needed. No network at scan time applies to slopgate, not to CI setup, but keep the workflow lean enough to read in one screen.
- Issue and PR templates that ask for the tell, an example, the fix, and the chapter home. A template that produces slop reports about slop is a finding.
- CHANGELOG.md starting at 0.1.0 with what exists today, dated, no invented history.

### 4. Docs site

- Static site from docs/, no build step a stranger cannot reproduce, or one documented command. Show the standard: the four tests, chapter pages rendered from the library markdown, slopgate rule index generated from --list-rules so it cannot drift, and a before and after page with real slopgate output.
- Design it like we mean it. Named palette, type ramp, tokens before code. One primary action per page. Designed states: empty, loading, error, permission, fail, where they apply. Squint test at half zoom. It must score 90 or above under slopgate ui profile and pass a foundations critique you write yourself, principle by principle.
- Accessibility is not a chapter, it is the floor. WCAG 2.2 AA: contrast, focus visible, keyboard path, alt text, heading order, reduced motion. Check it and report the checks, with tool names and results.
- No analytics that phone home by default, no cookie banner theater, no newsletter modal. If Chris wants analytics later, he will say so.

### 5. Logo and UX foundations

- Logo QA: SVG validity, PNG regeneration from SVG, favicon set, social preview, light and dark GitHub rendering, 16 pixel legibility. Report with rendered images at each size.
- UX foundations page or chapter section that a product team can steal: hierarchy, signifiers, feedback, mapping, constraints, conceptual models, error design, empty states, and the five-minute test, each with a do, a do not, and the test that catches it. This is foundations.md applied, not repeated. Link, do not copy.
- If the logo or hero copy needs changing, propose two options with reasons tied to principles, and wait for Chris. Taste calls at brand level are his.

## Hard limits

- No slop tells in anything outbound. That includes this brief, your reports, commit messages, PR text, README copy, and docs. Run slopgate on your own output before you send it. Score below 90 means rewrite, not explain.
- No em dash characters in outbound text. Use a period, comma, colon, or parentheses. This includes code comments and commit messages. The one exception is a fixture or a rule example that exists to demonstrate the tell, labeled as such.
- Commits authored Chris Carter <chris@howdycarter.com>. Set local git config in the repo clone: user.name "Chris Carter", user.email "chris@howdycarter.com". No other identity, no Recovery Delivered identity, no bot identity. Note: some existing howdycarter repos require a different author email for Vercel deploys. That exception does not apply here unless a deploy proves it. Flag it if it does, do not silently switch.
- Do not push to GitHub from the Deck. Prepare locally, report the exact state, and let Chris or Muse create and push howdycarter/connoisseurship after review. No repo creation, no visibility change, no settings change from the Deck.
- No code copied from the repos in REVERSE-ENGINEERING.md. Learn the approach, write our own. Repos with no license are learn-only. Keep attribution honest where an idea came from a named source.
- No invented facts. No invented statistics, users, stars, downloads, testimonials, or proof. Every number traces to a source you opened, with n, population, and dates for research figures, or the label "sample size not published."
- No auto-rewrite feature in slopgate. Findings with fixes. Authors rewrite by meaning.
- No network and no model at slopgate scan time. Ever. That is the product.
- Venue is Dragon Automation on the Steam Deck. Work there. If a step needs a metered external service, state whether a self-hosted equivalent exists in the Dragon Automation stack and why it is not being used, before you spend anything. A credit or rate-limit blocker is a routing question first, not a spend decision.
- Chris-only gates stay Chris-only: signatures, attestations, public launch posts, and any send in his name. Stage them, name the one action he takes, wait.

## Acceptance criteria

- Library: foundations expanded with mapped principles, batch 2 mined with graded citations, video and music gap closed or explicitly folded with reasons, deletion pass done, cross-links audited.
- slopgate: AST code checks landed with fixtures, image and layout checks landed or bounded with a written proposal, false-positive suite green, robustness tests green, 20 existing tests still pass, new tests for every new rule.
- Repo: local repo ready to push, README swap-test clean, REPO-SETUP.md checklist complete, CI workflows written and validated locally where possible, CHANGELOG honest.
- Docs: site builds with one documented command, rule index generated not hand-copied, slopgate ui score 90 or above, WCAG 2.2 AA checks reported.
- Logo: QA report with renders at 16, 32, and README sizes, light and dark.
- Everything outbound: slopgate score 90 or above, zero em dash characters outside labeled fixtures, commits under Chris Carter <chris@howdycarter.com>.
- Report back with evidence per task: paths, hashes, test output, scores, screenshots. Silence is reported as silence. A claim without a handle is labeled reported, unchecked.

## Where things live

- Brief: ~/workspace/anti-slop-tools/CODEX-BRIEF.md on the Muse VM, copied to the Deck with this handoff.
- Corpus: ~/workspace/anti-slop-x-corpus/
- Master library: ~/workspace/custom-skills/removing-ai-slop/
- Tool, README, hero, reverse-engineering notes, assets: ~/workspace/anti-slop-tools/
- Target repo: howdycarter/connoisseurship, public, MIT, does not exist yet as of Dec 27, 2026.

Start with task 1 foundations and task 2 false-positive suite in parallel if you can. Prove the pipeline with the first item before batching the rest. Report the first verified result, then keep going.
