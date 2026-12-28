# How the score works

This page covers source grading. [Visual grading](VISUAL.md) reports screenshot checks, design reviews and pairwise similarity separately.

Slopgate starts each file at 100. Each matched rule deducts its weight times the smaller of its hit count and cap. The file score cannot fall below zero. The overall score is the arithmetic mean of the file scores, rounded to the nearest integer with exact halves going to the even integer.

```text
deduction(rule) = weight × min(hits, cap)
file score      = max(0, 100 - sum(deductions))
overall score   = round(mean(file scores))
```

## A worked example

W002 costs two points per match and caps at six matches. Ten matches cost 12 points, so a file with only that rule scores 88. A second file with no matches scores 100. The pair scores 94. Removing all ten matches would raise the pair by six points.

A005 adds a single five-point deduction when a file contains at least five distinct other rules. Four rules in one file and a fifth in another do not form a cluster. Project overrides to severity affect enforcement, while weights and caps stay fixed. Run `python tools/slopgate.py --list-rules --format json` for the actual registry.

## Read the numbers separately

- **Overall grade.** Each file contributes equally. A short clean file can lift the result for a longer one. Compare the same input set and profile across revisions.
- **Category scores.** Each category uses the same capped deductions on matching rules for each applicable file. A005 belongs to the file as a whole. Skipped categories have no score. A static UI scan cannot establish usability or brand quality.
- **Estimated gain.** The grader omits one rule at a time and repeats the calculation, including loss of the cluster penalty. It ranks suggestions by simulated gain, then severity and rule ID. Changes can overlap, so adding estimates is misleading. A real edit may introduce new matches.
- **Coverage.** Files graded is a count. It cannot establish statistical confidence. A score of 100 means the selected rules found no deductions. It says nothing about who wrote the work, whether the facts are true or which draft readers will prefer.

| Letter | Score |
| --- | --- |
| A | 90 to 100 |
| B | 80 to 89 |
| C | 65 to 79 |
| D | 50 to 64 |
| F | 0 to 49 |

## Changes in 1.1

Reports use one scoring engine throughout. The prior display of unused category weights, separate severity multipliers, file-count confidence and time estimates has been retired. The JSON report exposes `profiles`, per-file coverage and `methodology`. Use the `artifact` category for residue and placeholders. UX and brand judgment belong in the chapter review. Read [grading](GRADING.md) for exit codes and supported formats.
