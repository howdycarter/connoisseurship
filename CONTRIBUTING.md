# Contribute an example that could change a review

Start with a real mistake or a legitimate exception. A useful report names the rule ID, profile, smallest input that reproduces the decision, and what a reviewer should keep or change. Remove personal data and private text. Use fictional inputs when they can show the same issue.

## Change the scanner

1. Choose an existing ID in `tools/slopgate.py` or allocate the next unused ID in its category. Keep retired IDs retired. Name the cost to a reader, player or developer and point the fix at the relevant chapter.
2. Add a match and a realistic exception to `tools/tests/rule_examples.json`. Include the reason to keep the exception. Add a focused regression for behavior beyond those examples. Keep the scanner in one standard-library file and the scan offline.
3. Use a [project profile](docs/PROFILES.md) for a local convention. A team’s preferred font alone is weak evidence for a new rule.

## Change the library

Give a decision one primary chapter and link to it everywhere else. Edit `examples/gallery.json` for an annotated change. Use the [benchmark](docs/BENCHMARK.md) when changing how the skill routes a brief. Keep earlier pilot runs intact. Describe how you collected each new source in the corpus and distinguish a link from an observed result.

## Verify from the repository root

```sh
python tools/build_corpus.py
python tools/build_index.py
python tools/build_docs.py
python tools/build_reports.py
python -m unittest discover -s tools/tests -v
python tools/slopgate.py README.md --min-score 90
```

Each builder supports `--check` for a read-only comparison. Include the generated files with the change. Inspect the guide at narrow and wide widths, check the filters with a keyboard and open it with JavaScript disabled. Report what you tested and what you could not verify. Some test fixtures deliberately fail the linter. Keep those failures meaningful.

## Test the field guide in Chrome

With Node.js 20 or newer and Chrome installed, run these optional checks from the repository root.

```sh
npm ci --prefix tools/tests/browser
npm test --prefix tools/tests/browser
```

The tests open the standalone file at desktop and phone sizes. They cover rule search, keyboard focus, saved items, all ten exercises, draft comparisons and chapter navigation. They also run accessibility checks and repeat key tasks with JavaScript disabled. After deployment, run `npm test --prefix tools/tests/browser -- --live` to check the public site against the local build.

The guide embeds the rule registry and runs its snippet checker in a browser worker. When changing Slopgate, run the Python suite with Node available. `tools/tests/test_playground.py` compares browser scores, rule IDs and match positions with the Python scanner on the gallery and rule examples. Add a case for any new exception or computed check.

The guide includes chapters that quote the patterns Slopgate detects. A scan of the entire HTML file reports those passages. The UI test in `tools/tests/test_docs_site.py` verifies that each chapter matches its source, then excludes the reproduced text from the score while retaining its HTML controls.

## Publish the field guide

Commit the rebuilt `docs/index.html` with its sources. On each push to `main`, [GitHub Actions](.github/workflows/checks.yml) waits for the Linux and Windows checks, publishes only that file to [Cloudflare](https://connoisseurship.newton-carter.workers.dev/), then compares the live HTML with the checked commit. Pull requests run the checks without deploying.

The `cloudflare-production` environment allows only `main`. If you rotate its `CLOUDFLARE_API_TOKEN`, grant Individual Workers Editor for the `connoisseurship` Worker only. Keep `CLOUDFLARE_ACCOUNT_ID` in the same environment.
