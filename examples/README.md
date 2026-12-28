# Ten edits worth arguing about

Read a brief and its first draft. Decide what you would cut and which detail you would defend. Then compare your edit with the second draft.

The [gallery data](gallery.json) pairs each change with the reason for it and one choice to keep. The invoice example uses the [billing fixture](../tools/tests/fixtures/clean.md). The other briefs are fictional exercises. Their details apply only within each exercise.

For the interactive view, open [docs/index.html](../docs/index.html#gallery) from a local copy of the repository in your browser. On GitHub, the HTML link opens the source.

| Chapter | Look for this decision |
| --- | --- |
| [Writing](../chapters/writing.md) | Why mention refunds when the subject is faster invoices? |
| [Games](../chapters/games.md) | What can a ferryman fit into one shout? |
| [UI](../chapters/ui.md) | Which search term should survive a filter reset? |
| [UX](../chapters/ux.md) | What must the kiosk verify before it offers to print again? |
| [Design](../chapters/design.md) | Which digits should stay put when a lap time updates? |
| [Brand](../chapters/brand.md) | Which buyer would walk away after seeing the stitching? |
| [Content](../chapters/content.md) | What could make a rider waste a trip to the workshop? |
| [Code](../chapters/code.md) | Which crate count should the importer reject? |
| [Foundations](../chapters/foundations.md) | Can the operator reach the right switch by position alone? |
| [Labs](../chapters/labs.md) | When should the caption skill stay out of the way? |

## Check the examples

Run this from the repository root.

```sh
python -m unittest discover -s tools/tests -p test_gallery.py -v
```

Each example names a stock Slopgate profile. Its `rules` list contains the distinct rule IDs triggered by either draft. An empty list means neither draft triggered a rule.

The invoice drafts tie at 100, even though only the second tells us that a 41-minute run now takes nine minutes. On the timing board, both versions retain U003 because the venue supplies the typeface with the numerals the board needs.

When adding an example, give it a stable lowercase ID. Put every fact the editor can use in the brief or link the source fixture. Show a real choice in `decision` and name a specific detail in `keep`. Rebuild the site with `python tools/build_docs.py`.
