<p align="center"><img src="assets/connoisseurship-logo.svg" width="680" alt="Connoisseurship, removing AI slop through discernment"></p>

Removing AI slop through discernment. A knowledge library, a corpus, and a linter.

Generated work fails in a specific way. It samples the median. Purple gradient, Inter, three identical cards. Delve, tapestry, it is not X, it is Y. A game menu that looks like a SaaS dashboard. The fix is not a ban list. A ban list only moves the default. The fix is discernment: a positive direction, named before generation, checked after.


## For agents

Start with [`AGENTS.md`](AGENTS.md), then [`index.json`](index.json), then [`SKILL.md`](SKILL.md). [`llms.txt`](llms.txt) is the one-read map. Route to one chapter, two for mixed work, run the tests, scan with slopgate before and after, delete first.

## What is here

- `chapters/` The library. Foundations first (Nielsen, Norman, Krug, Tufte, Rams, Gestalt, Fitts, Hick, WCAG, Material, HIG, Refactoring UI, Laws of UX), then games, design, UI, UX, writing, content, code, brand. Each principle maps to a rule and a test.
- `SKILL.md` The agent skill that routes to a chapter.
- `corpus/` Source posts from X, paraphrased with verbatim status URLs. Batch 1 and batch 2 by topic. Counts and provenance limits are stated in each file. Snippet-grade entries are labeled reported and unchecked.
- `tools/slopgate.py` A deterministic linter. 76 rules across writing, content, code, UI, games, and artifacts. Scoring out of 100, per-rule caps, cluster detection, fix suggestion on every finding, text, JSON, and SARIF output, exit codes for CI. Python standard library only, no network, no model.
- `tools/REVERSE-ENGINEERING.md` What existing anti-slop repos do, their licenses, and what this builds on top.
- `assets/` The whiskey label in SVG and PNG.

## The five tests

1. Swap. Swap the logo, the product name, the genre. If it still works, it is generic.
2. Deletion. Delete the element. If nothing breaks, it was decoration.
3. Specificity. Name the number, the person, the place, the price. Vague is slop.
4. Cluster. One tell is a choice. Five tells together are a default.
5. Squint. Blur it. Hierarchy should survive. Equal weight everywhere is no hierarchy.

## Run the linter

```bash
python3 tools/slopgate.py path/to/file.md
python3 tools/slopgate.py --format json src/
python3 tools/slopgate.py --list-rules
cd tools && python3 -m unittest discover -s tests
```

## Status

Corpus: 1,250 unique X status IDs verified Dec 27, 2026, past the 1,007 target. Honest counts only. No invented URLs.

## License

MIT. Corpus entries paraphrase source posts and link to them. Rights in the original posts stay with their authors.
