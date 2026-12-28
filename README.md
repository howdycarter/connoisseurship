<p align="center"><img src="assets/connoisseurship-logo.svg" width="540" alt="Connoisseurship, removing AI slop through discernment"></p>

<p align="center"><a href="https://connoisseurship.newton-carter.workers.dev/"><strong>Open the interactive field guide</strong></a></p>

Connoisseurship helps you decide what to cut, what to change and what to keep. **Slopgate** scans local files for recurring patterns. The [review skill](SKILL.md) asks whether those patterns get in the reader’s way.

## Two drafts, the same score

| Update for the billing team | Slopgate |
| --- | ---: |
| Our team improved invoice processing. | 100/100 |
| The March invoice run took nine minutes, down from 41 in February. Refunds still post a day late. | 100/100 |

Send the second draft. It gives the team a time to compare and a delay to explain to customers. Both drafts use the [same sample notes](tools/tests/fixtures/clean.md). A clean scan can’t make that call.

[Explore ten annotated edits](examples/README.md) · [Install the skill](docs/INSTALL.md) · [Grade a pull request](docs/ACTION.md) · [Read the pilot results](evals/pilot/README.md)

## Try it in a minute

Use Python 3.10 or newer. Local source scans need no packages, network or model.

```sh
git clone https://github.com/howdycarter/connoisseurship.git
cd connoisseurship
python tools/slopgate.py tools/tests/fixtures/clean.md
python tools/grade.py tools/tests/fixtures/slop-game.md --profile games --min-score 0
```

The first file scores 100. The game listing scores 49. Look for G007 on the promise of “hundreds of hours.” Replace the promise with a moment a player can actually see in the build. Zero as the minimum lets you read the full report without failing the command.

In the [live field guide](https://connoisseurship.newton-carter.workers.dev/), [try an edit](https://connoisseurship.newton-carter.workers.dev/#gallery) before you read the editor’s version. [Check a draft](https://connoisseurship.newton-carter.workers.dev/#check) in your browser and compare the score with your revision. The checker uses the default rules on plain text up to 8,000 characters. Use the CLI for project settings and file formats.

[Search 76 rules](https://connoisseurship.newton-carter.workers.dev/#rules) for a match and a legitimate exception. Save rules and examples or [resume a chapter](https://connoisseurship.newton-carter.workers.dev/#chapters) in the same browser. Draft text stays in the tab. To use the guide offline, open `docs/index.html` from your checkout. Rebuild it with `python tools/build_docs.py`.

## Compare website screenshots

Give each site a folder with `desktop.jpg` and `mobile.jpg`. Capture the full page at the same device widths for every site.

```sh
python -m pip install -r tools/requirements-visual.txt
python tools/grade.py captures --visual --bundle review --min-score 0
```

Open `review/index.html` to compare the closest layouts at both widths. The [visual grading guide](docs/VISUAL.md) explains how to record a separate design critique for each screen and why a related design can appear far down the similarity list.

## Bring it to your project

| Task | Start here |
| --- | --- |
| Use the skill in Codex, Claude Code, Gemini CLI or Copilot CLI | [Install or update a local copy](docs/INSTALL.md) |
| Review a file, directory or public page | [Grader, reports and exit codes](docs/GRADING.md) |
| Route store copy to game rules or keep a house term | [Project profiles](docs/PROFILES.md) |
| Check a change in CI | [GitHub Action](docs/ACTION.md), advisory by default |
| Understand a score | [Formula and worked example](docs/SCORING.md) · [This README’s grade](reports/demo-grade.md) |
| Build an agent workflow | [Agent instructions](AGENTS.md) · [Short map](llms.txt) · [Machine index](index.json) |

## Review the work

Try four tests. **Swap** the product name. **Delete** an element and see what breaks. Check **specificity** against the brief. Look for a **cluster** of defaults affecting the same decision. For visual work, squint at half size to check hierarchy.

- [Writing](chapters/writing.md), [content](chapters/content.md) and [brand](chapters/brand.md) cover voice, evidence and claims.
- [Design](chapters/design.md), [UI](chapters/ui.md), [UX](chapters/ux.md) and [foundations](chapters/foundations.md) cover the screen and the task behind it.
- [Games](chapters/games.md) follows the player from first glance to play. [Code](chapters/code.md) covers diffs and tests. [Labs](chapters/labs.md) covers skill design.

## Evidence and limits

The [corpus registry](corpus/README.md) groups 1,264 status links into 1,250 distinct IDs across 21 source notes. It records what each collector saw. A URL alone cannot verify a claim.

The [benchmark](docs/BENCHMARK.md) compares drafts from the same brief with and without the skill. In the [six-case pilot](evals/pilot/README.md), a blinded agent chose three guided drafts, two baseline drafts and one tie. You can inspect each judgment and replay the tally. This was a small agent review with no human ratings.

[Contribute a rule or counterexample](CONTRIBUTING.md) · [Release notes](CHANGELOG.md) · [MIT license](LICENSE). Rights in the original posts stay with their authors.
