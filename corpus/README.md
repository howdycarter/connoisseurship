# Corpus source registry

The [registry](registry.json) lists **1,264 status links** from X or Twitter
pointing to **1,250 distinct IDs**. The 21 research notes also cite
68 other distinct web URLs. This offline inventory cannot confirm that a post is
still available or that a paraphrase is accurate.

## Read the evidence

The table counts occurrences. A repeated ID can have different evidence in each note.

| Recorded evidence | Status links | What the note supports |
| --- | ---: | --- |
| `screen_capture` | 115 | The collector marked a screen capture or recorded it in the [initial sweep](README-100.md). A feed view can omit context. |
| `secondary` | 585 | A digest, article or other intermediary supplied a link and context. The collector may have seen only an excerpt. |
| `snippet_reported` | 508 | Search results, snippets or a mix of snippets and pages with no stronger per-entry attribution. |
| `url_only` | 56 | A link with thin or unspecified evidence. New files start here until their method is mapped. |

No entry carries a claim of independent review of the original post. Open the
original and check the claim in context before quoting it or relying on a number.
Rights in the original posts remain with their authors.

Look up an ID as a string in `statuses`. Each occurrence points to a repository file
and a one-based line. The recorded URL stops at the ID, omitting sharing parameters.
The links without a scheme stay that way. Bare IDs, templates and the generated
README do not count. `other_urls` groups full HTTP(S) links by literal URL.

`raw_grade` preserves a source label when present. Read it alongside the note’s key.
Grade A in [brand](batch2-brand.md#L4) describes URL format, in
[writing](batch2-writing.md#L5) a reproduction by a secondary source, and in
[code](batch2-code.md#L7) relevance to the topic. None certifies a claim.

## Source notes

Earlier counts describe individual collection runs. Use the current totals above
when citing the full inventory.

| File | Status links | Other links |
| --- | ---: | ---: |
| [README-100.md](README-100.md) | 0 | 0 |
| [batch2-brand.md](batch2-brand.md) | 47 | 0 |
| [batch2-code.md](batch2-code.md) | 100 | 0 |
| [batch2-content.md](batch2-content.md) | 100 | 0 |
| [batch2-games.md](batch2-games.md) | 100 | 0 |
| [batch2-general.md](batch2-general.md) | 30 | 0 |
| [batch2-ui.md](batch2-ui.md) | 42 | 0 |
| [batch2-ux-design.md](batch2-ux-design.md) | 100 | 0 |
| [batch2-video-music.md](batch2-video-music.md) | 45 | 0 |
| [batch2-writing.md](batch2-writing.md) | 100 | 0 |
| [batch3-brand-general.md](batch3-brand-general.md) | 123 | 0 |
| [batch3-computeruse.md](batch3-computeruse.md) | 121 | 0 |
| [batch3-newtopics.md](batch3-newtopics.md) | 121 | 0 |
| [batch3-ui-video.md](batch3-ui-video.md) | 125 | 0 |
| [content-code.md](content-code.md) | 0 | 25 |
| [games.md](games.md) | 0 | 21 |
| [ui-ux.md](ui-ux.md) | 0 | 22 |
| [x-games.md](x-games.md) | 35 | 0 |
| [x-initial.md](x-initial.md) | 3 | 0 |
| [x-ui-ux-design.md](x-ui-ux-design.md) | 37 | 0 |
| [x-writing-content-code.md](x-writing-content-code.md) | 35 | 0 |

## Maintenance

Run these commands from the repository root after editing source notes.

```sh
python tools/build_corpus.py
python tools/build_corpus.py --check
```

The first command rebuilds this page and the registry. The second reads both
without writing and exits with code 1 if either is stale.
