# Grade a draft

For rendered pages, see [visual grading](VISUAL.md). Run `tools/grade.py` with `--visual` and local screenshots to compare layouts. The default source grade reads files or markup and does not evaluate the rendered design.

Choose the smallest useful target. A scan of a store listing should include game copy checks. A directory of implementation notes usually needs a different profile. Start from the root of a checkout with Python 3.10 or newer. There are no packages to install.

```sh
python tools/grade.py README.md
python tools/grade.py tools/tests/fixtures/slop-game.md --profile games --min-score 0
python tools/grade.py chapters --format json --out ../chapters.json
python tools/grade.py README.md --bundle ../review
```

The deliberately generic game listing earns 49/100 with the games profile. The second command reports the grade without failing on a low score. The last command writes five formats from one scan.

## Read the report

The first table names the input, selected profiles and checked and skipped categories. The coverage table shows how many files each check applies to. Look at an excerpt in context before acting. An intentional choice can survive a flag.

The first review suggestions show how the score would change if that rule stopped firing across the same files. Each one includes an example and a possible edit. Read the [calculation](SCORING.md) before comparing runs.

| Argument | Behavior |
| --- | --- |
| `target` | File, directory, `-` for standard input or an explicit HTTP(S) URL |
| `--format` | `markdown` by default, or `json` or `sarif` |
| `--out FILE` | Write the selected format instead of printing |
| `--badge FILE`, `--chart FILE` | Also write badge JSON or an SVG chart |
| `--bundle DIR` | Write Markdown, JSON, SARIF, badge and chart together. Use instead of individual file options. |
| `--profile NAME` | Select rules explicitly, including `games`. Default `auto` uses project routes and file types. |
| `--config PATH` | Load [project profiles and rules](PROFILES.md). Otherwise the tools look in the current directory for `.slopgate.json`. |
| `--min-score N` | Pass at or above N, from 0 through 100. The grader defaults to 80. |

Exit 0 means the score met the threshold, 1 means it fell short, and 2 signals a usage, input or output error. `grade.py` evaluates the score only. `slopgate.py` can also fail on individual errors and supports baselines. To match the default grader gate, use `--min-score 80 --fail-on never` with Slopgate. The [GitHub Action](https://github.com/howdycarter/connoisseurship/blob/main/docs/ACTION.md) starts in advisory mode.

## Keep the inputs stable

Put reports outside the directory being reviewed. The grader skips its own requested output files on a repeated run. Unrelated reports, generated code, reference material and deliberately bad examples can still affect a broad directory scan. Use `ignore` in the project settings to define the intended scope.

Local grading reads local files only. For a public URL, the grader fetches the response once, accepts up to 2,000,000 bytes of UTF-8 text, and retains static HTML and its source line numbers. A URL scan cannot see JavaScript-rendered content or judge a screenshot. Choose a trusted address with no tokens or private query parameters. Reports can carry the target, excerpts and filenames.

## Rebuild the example

`python tools/build_reports.py` grades only `README.md` from the repository root. It regenerates the demo Markdown, JSON, README badge and category chart in `reports/`. Add `--check` to compare the committed files without writing them.
