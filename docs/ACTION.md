# Grade a pull request

Use the [composite Action](../action.yml) to review a checked-out file, directory or trusted URL. It runs the Python grader once. The job summary, outputs and report files all describe that scan.

## Start with feedback only

Copy this workflow to `.github/workflows/connoisseurship.yml`. For a stable release, replace `@main` with the commit SHA you reviewed. Choose a target that contains the work you intend to grade. A whole repository can include generated files, quotations and deliberately bad test cases.

```yaml
name: Review game store copy
on: pull_request
permissions:
  contents: read
jobs:
  copy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.13"
      - uses: howdycarter/connoisseurship@main
        id: review
        with:
          target: store/description.md
          profile: games
```

Replace `store/description.md` with a real file in your checkout. For a README, use `target: README.md` and omit the profile. Local inputs need no model or network during grading. A URL triggers an HTTP request. Keep its address under your control.

## Choose a policy

| Input | Default | Behavior |
| --- | --- | --- |
| `target` | `.` | Read this path from the workflow workspace, or fetch a supplied URL. |
| `profile` | `auto` | Use project routing and file types, or select a [named profile](PROFILES.md). |
| `min-score` | `"0"` | Give feedback only. Set an integer from 1 to 100 to fail below that score. |
| `comment` | `"false"` | Opt in to a short pull request comment with the score and a link to the run. |

For an enforced threshold, add `min-score: "80"` under `with`. A score of 80 passes. A score of 79 fails **after** the summary and any requested comment. Old workflows relying on the previous implicit minimum of 80 must now specify it. The Action uses the overall score only. A bad path, an unknown profile or a grader failure still fails the step in advisory mode.

For comments, grant `pull-requests: write` alongside `contents: read` in a trusted workflow and set `comment: "true"`. The Action skips comments for forks and Dependabot. It updates the first matching comment by `github-actions[bot]`, leaving human comments alone. The body contains aggregate numbers and the run link. Use one commenting step per pull request. A missing write permission can fail a requested comment. Leave comments off when a read-only summary is enough.

## Read the result

With the step ID above, use `steps.review.outputs.score`, `grade`, `passed` or `report-dir`. The values are strings. The report directory is unique to this invocation under `RUNNER_TEMP`, available to later steps in the same job.

| Bundle file | Contents |
| --- | --- |
| `connoisseurship-report.json` | Structured report for checks and scripts |
| `connoisseurship-report.md` | Markdown detail, including findings |
| `connoisseurship.sarif` | Locations and rules for compatible tools |
| `connoisseurship-badge.json` | Badge for this target |
| `score-chart.svg` | Category scores |

Large reports get a short summary. The bundle keeps the full details. The Action does not upload artifacts or publish the badge. Review excerpts before sharing a report.

## Reproduce locally

```sh
python tools/grade.py store/description.md --profile games --min-score 0 --bundle ../review-reports
```

Use a fresh directory outside the scan target. See [grading](GRADING.md) for single-file outputs and [scoring](SCORING.md) for the formula. GitHub documents [composite steps](https://docs.github.com/en/actions/reference/workflows-and-actions/metadata-syntax#runs-for-composite-actions) and [job summary files](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#adding-a-job-summary).
