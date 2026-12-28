# Choose the checks for a project

A store listing and a catalog entry can both end in `.md`. The games profile checks the listing for stock quest language. For a weaving catalog, a project profile can keep the word `tapestry` in its literal sense.

## Try the sample

Run from the repository root. The first command uses writing checks on Markdown. The second adds game rules. The last uses the custom profile in [the sample settings](../.slopgate.json.example). The game example deliberately fails its gate.

```sh
python tools/slopgate.py tools/tests/fixtures/slop-game.md
python tools/slopgate.py --profile games tools/tests/fixtures/slop-game.md
python tools/grade.py --config .slopgate.json.example --profile weaving README.md
```

Use `--config path/to/settings.json` or put a file named `.slopgate.json` in the directory where you run the tools. Both commands accept `--profile`. Inspect the profile name and active categories for each file in JSON output.

| Profile | What it checks |
| --- | --- |
| `auto` | Match the first project route, then the project default, then the file extension. |
| `writing`, `content` | Writing and content, including evidence for claims. |
| `games` | Writing and content plus game copy, quests and dialogue. |
| `ui` | Static UI patterns plus writing and content. |
| `code` | Code patterns, comments and tests. |
| `all` | All categories. Use sparingly on mixed sources. |

Every profile includes artifact checks. Automatic routing recognizes HTML, CSS, Python, Markdown, JS, TS, JSX, TSX and other source extensions. Pass an unknown text extension explicitly to scan it as prose. A directory walk only selects recognized extensions.

## Apply a house style

```json
{
  "profiles": {
    "weaving": {
      "extends": "writing",
      "allow_words": ["tapestry"],
      "severity": {"W003": "warning"}
    },
    "cli": {
      "extends": "code",
      "disable": ["K003"]
    }
  },
  "routes": {
    "store/*.md": "games",
    "catalog/*.md": "weaving",
    "commands/*.py": "cli"
  }
}
```

The CLI example disables debug-print warnings only for commands where console output is part of the interface. Keep the rule active elsewhere. For a single exception, put `slopgate: ignore K003` in a host-language comment on the same or preceding line.

- A named `--profile` takes precedence over `routes`. With `auto`, the first matching pattern wins. The optional top-level `profile` sets the fallback. Profile names follow `[a-z][a-z0-9_-]*`. Each can extend one built-in profile. Omitting `extends` selects by extension.
- `routes` and `ignore` use case-sensitive shell patterns relative to the working directory. Use forward slashes. A bare pattern matches the basename. A star can span directories, so `store/*.md` includes nested Markdown. Use `ignore` for generated reports, vendored sources and installed copies of this skill.
- At either scope, `allow_words` exempts an exact pattern match, ignoring case. `disable` removes all findings for a rule. Global and profile lists combine. `severity` maps rule IDs to `error`, `warning` or `advisory`. Profile values win for the same rule. Severity changes the threshold for a finding to stop Slopgate. Its deduction stays fixed.
- Slopgate defaults to `min_score` of 80 and `fail_on` of `error`. Command flags override the config. Use `--fail-on never` to gate on score alone. See [grading](GRADING.md) for the report command.
- Run `python tools/slopgate.py --list-rules --format json` for IDs and weights. Invalid settings exit with code 2.

## Review invisible text before editing

Scan first. Rule A001 reports invisible controls. Check the surrounding language, especially for math and right-to-left text. To remove redundant zero-width spaces next to whitespace or a file boundary, apply `--fix-invisible` to **one named UTF-8 file** and inspect the diff.

The command preserves joiners, direction marks, a leading byte-order mark and original line endings. It leaves interior zero-width spaces for review. It refuses directories, linked files, binary input and invalid UTF-8. Each local file is limited to 4 MiB. Directory scans skip symbolic links and zero-byte files. An explicit empty input returns exit code 2.
