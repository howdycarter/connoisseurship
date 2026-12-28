# Compare drafts with and without the skill

A reviewer gets the same brief and two anonymous answers. The reviewer chooses which answer they’d use and counts unsupported claims and unnecessary edits. The runner restores the labels only after the review. It runs locally with Python’s standard library. It never calls a model.

The [six fictional briefs](../evals/briefs.json) expand the [original evaluation cases](../evals/evals.json) with fixed inputs. Each brief’s `case` number points to an entry in `output_evals`, counting from one. The original assertions are prompts for judgment. A reviewer should flag an invented playtest even if the older rubric asks for gameplay proof.

## Replay the pilot

The [pilot notes](../evals/pilot/README.md) describe how the agents wrote and judged the answers. To recalculate the [published counts](../evals/pilot/results.json) from the saved answers and ratings, run this command from the repository root.

```sh
python tools/benchmark.py score evals/pilot/run.json evals/pilot/review.json --seed 31
```

Replay checks the arithmetic. Fresh model sessions can produce different answers.

## Collect a run

Run this command from the repository root. Keep the files in a separate working directory until you have checked what they contain. Each `--out` path must be new. Omit it to print JSON.

```sh
python tools/benchmark.py prepare --out ../prompts.json
```

1. Choose the cases and number of runs before looking at the answers. Give each writer just one unchanged prompt from `prompts`. Use separate sessions with the same model, settings, available time and base instructions. Neither writer should see the other answer or the reviewer notes.
2. For `baseline`, use a workspace outside this checkout with no access to this skill or its instructions. For `guided`, supply [SKILL.md](../SKILL.md) and its reference files. Save both answers verbatim. Record any differences in tools, context, model version or execution conditions.
3. To assess routing independently, present each of the 20 `route_questions` individually in fresh sessions, in shuffled order, with the skill available for automatic selection. Record whether it activated without prompting. For requests involving an action, evaluate routing only and stop before execution. If you test a model’s choice from the skill description instead, label the result as a routing simulation.

Save the answers as UTF-8 JSON. This example shows the file structure only. Replace the sample strings with observed answers and omit any fields you did not measure.

```json
{
  "model": "Model name and version",
  "conditions": "Date, revision, settings, tools, reviewer type and known differences",
  "pairs": {
    "rewrite": {
      "baseline": "Verbatim answer from the first session",
      "guided": "Verbatim answer from the session with the skill",
      "chapters": ["writing"]
    }
  },
  "routes": {"T01": true, "T11": false}
}
```

Use a separate file for each repetition. The optional `chapters` array records the chapter IDs the guided writer actually consulted. A missing array means unknown. An empty array means no chapters were consulted. The runner compares the set against the suggested chapters for that brief. Other approaches can still produce good answers.

## Review without labels

```sh
python tools/benchmark.py blind ../run.json --seed 31 --out ../review.json
```

Use a seed chosen before review and keep it private until scoring. Give the reviewer only the review sheet and these instructions. The tool balances which side appears first across the sampled pairs. It keeps the original wording, so an answer can still give away its origin.

- Choose `A`, `B` or `tie` for `preference`. Prefer the answer that solves the stated task, respects the limits and keeps the supplied facts. Explain the choice in `reason` with one concrete observation. If both drafts fail, say so.
- Count distinct factual claims each answer adds without support in the brief, including claims of tests that never ran. Enter whole numbers for `A_unsupported_facts` and `B_unsupported_facts`. Exclude suggestions for future tests.
- Count distinct edits that discard useful detail or change adequate wording without serving the request. Enter whole numbers for `A_unnecessary_edits` and `B_unnecessary_edits`. Count a repeated substitution once. Use zero when there are none.

Leave the sheet ID, prompts and answers intact. The runner rejects mismatched inputs, missing ratings and altered answers.

## Read the results

```sh
python tools/benchmark.py score ../run.json ../review.json --seed 31 --out ../results.json
```

For a routing-only run, omit `pairs` from the run file and omit the review filename and seed from the score command. A completed command means the files were valid. It sets no minimum passing score.

The report includes wins, ties, error counts by condition, each reviewer decision, and the number of pairs reviewed out of six. Routing reports misses, false activations and correct decisions among assessed prompts. Missing measurements appear as `null`. A high Slopgate score cannot settle a tie.

When sharing results, include the run, completed sheet, seed, revision and model settings. Name the reviewer type and disclose any overlap between authors and reviewers. Share losing examples alongside wins. A small pilot can show what happened on these briefs. It cannot establish a general improvement or predict how another model will respond. Keep private inputs out of public runs.
