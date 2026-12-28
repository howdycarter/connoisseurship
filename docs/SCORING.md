# Connoisseurship scoring methodology

Scientific, deterministic, same input same score. No model at scan time.

## Categories and weights

| Category | Weight |
|---|---:|
| Writing | 20% |
| UI | 15% |
| UX | 15% |
| Games | 15% |
| Code | 15% |
| Content | 10% |
| Brand | 10% |

A category with no applicable input is `not graded`, never zero.
UX shares UI evidence. Brand shares artifact evidence.

## Severity multipliers

Base point 1. Error 8 points, warning 3, advisory 1.
Per rule, first 3 hits count full, later hits half. One habit
cannot dominate the score.

## Cluster penalty

One tell proves nothing. A cluster is the finding.
Per category: 2 points per distinct rule beyond 2.
Three distinct rules: minus 2. Six: minus 8.

## Category score

`max(0, 100 - severity deduction - cluster penalty)`, rounded.

Overall score is the engine score across graded files.
Category ratings explain where it came from.

## Grade bands

| Score | Grade | Meaning |
|---:|---|---|
| 90-100 | A | Serve it |
| 80-89 | B | Good bottle, minor notes |
| 65-79 | C | Drinkable, fix the notes |
| 50-64 | D | Corked risk |
| 0-49 | F | Pour it out, rebuild |

## Confidence

High: 5+ files. Medium: 2-4 files. Low: single input.
Category confidence follows the same logic. A single README
can earn an A and still be low confidence. Both facts print.

## Actionable output

Every report carries Top 5 moves, ranked by score gain per effort:

- exact locations, file and line
- before: the flagged excerpt
- after: the fix to apply
- effort: S under 30 minutes, M half day, L 1+ day
- score gain estimate if fixed

Fix the top move, re-run, watch the number move. That is the loop.

## Chart

Markdown reports include an ASCII score chart per category.
`--chart chart.svg` writes the wine-label SVG chart.
