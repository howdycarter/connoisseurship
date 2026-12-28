# Changes

## 1.1.0

- Grading reads one snapshot for all five formats. It uses capped rule deductions to estimate score changes and lists the categories checked. See [scoring changes](docs/SCORING.md#changes-in-11) for JSON fields that changed.
- The [Action](docs/ACTION.md) now starts with `min-score: "0"` and `comment: "false"`. Set `min-score: "80"` to keep the old threshold. Set `comment: "true"` only in a workflow with permission to write the comment. Reports are under the step’s `report-dir` output.
- The grader and Action accept [project profiles](docs/PROFILES.md). Static HTML from a URL retains markup and source lines. Python examples in strings no longer count as statements. Evidence checks distinguish completion labels from statistical claims.
- `--fix-invisible` accepts a single regular file. It preserves meaningful joiners and removes only redundant zero-width spaces.
- The [offline guide](docs/index.html) includes annotated edits for all ten chapters and paired examples for each rule. The [installer](docs/INSTALL.md) supports four agent hosts.
- The [corpus registry](corpus/README.md) records evidence by occurrence. The [benchmark](docs/BENCHMARK.md) supports blinded comparisons and replay of the first six cases.
