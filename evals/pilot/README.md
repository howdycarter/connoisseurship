# Pilot review

One blinded agent preferred the skill-guided answer in three of six comparisons. It preferred the baseline twice and called one tie. This small run checks the evaluation procedure. It cannot establish that the skill improves writing in general.

| Brief | Preference | Deciding detail |
| --- | --- | --- |
| School lost and found | Baseline | Kept the recommendation focused on getting parents to the photos. |
| Key checkout | Guided | Made clear that the record cannot locate a missing key. |
| Night fishing | Baseline | Specified the order of the playtest and what to measure. |
| Python change | Guided | Explained which comments could go while preserving the space in the label. |
| Repair shop | Guided | Stuck to what the owner could document. |
| Bakery notice | Tie | Both kept the approved wording. |

## What was measured

Two fresh Codex agents each handled the [same six fictional requests](../briefs.json) in one batch. One received the requests alone. The other also used the skill and its relevant chapters. Each produced one draft per brief. Neither received the expected answers. A third agent reviewed anonymized pairs, with the side assignment generated using seed 31. It counted one unsupported addition in the baseline set and one unnecessary edit in the guided set.

A separate agent saw the skill name, description and 20 shuffled [routing questions](../evals.json). Its choices matched all 20 expected labels. That tests a routing decision from metadata. It does not test automatic discovery inside any CLI. We did not log per-case chapter choices.

All judgments came from agents of the same model family. There were no independent human ratings, repeated generations or held-out field data. Review the [drafts](run.json) and [blinded ratings](review.json) to decide whether you agree.

## Replay

```sh
python tools/benchmark.py score evals/pilot/run.json evals/pilot/review.json --seed 31
```

The command reproduces [the saved tally](results.json). Follow the [benchmark guide](../../docs/BENCHMARK.md) to compare new drafts with a fresh reviewer.
