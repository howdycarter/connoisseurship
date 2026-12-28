# Reverse-engineering notes: anti-slop repos

Compiled 2026-12-27/28. Sources: GitHub repos named in
`~/workspace/anti-slop-x-corpus/` (x-*.md, ui-ux.md, content-code.md,
games.md, batch2-*.md rechecked before finishing; batch2 added no repo URLs,
one snippet-grade mention of Hallmark, Impeccable, Taste Skill, and
jakubkrehel/skills with no URLs), plus five supplement repos found by web
search, labeled SUPPLEMENT below. Thirteen repos were shallow-cloned to /tmp
and read (README, license, file structure, scanner entry points). No code was
copied from any of them. Repos with no license were treated as
learn-the-approach-only.

## Corpus repos

| Repo | What it is | License | Approach |
| --- | --- | --- | --- |
| petergyang/no-ai-slop | Writing skill, 20+ prose patterns, edit or detect mode | MIT | Pure SKILL.md prompt. No executable checker, no score, explicitly refuses to score. Voice preservation is its strength. |
| ivorpad/deslopper | Code slop detector for git diffs | MIT (credits Nader Dabit original) | Hybrid: ~20 regex patterns in lib/patterns.js, then parallel Claude calls per file to judge and fix. Needs an LLM and API access for the deep pass. |
| walidboulanouar/anti-ai-slop | Writing skill plus small Python checkers | MIT | patterns.json word/phrase list with severities and replacements; separate dash checker and word checker CLIs. Narrow: vocabulary and dashes only. |
| krirox/anti-ai-slop-skills | UI skill | none found (2 files, no LICENSE) | Prompt-only pre-flight checklist and a 10-dimension, 30-point rubric the model scores by eye. Nothing executable. |
| claudiusararu/unslop-ui-skill | UI skill plus TELLS.md catalog | MIT | Markdown ruleset only. Good tell catalog, no detector. |
| ryanthedev/design-for-ai | Design-foundations plugin, 9 reference chapters | none found at root; its detect.mjs carries Apache-2.0 attribution to pbakaus/impeccable for ported rules | detect.mjs: 16-rule static HTML/CSS detector, JSON out, exit codes distinguish "ran" from "no artifact". UI only. |
| thereuben/friend-slop-dev | Friendslop game factory framework | none found | Agent playbooks and a slop-check skill for co-op games. Process, not a linter. Note: "friendslop" is a genre name, not anti-slop tooling. |
| chemark/audit-ai-writing | Writing audit skill from Wikipedia Signs of AI writing | none found | Prompt-only, explicitly not a detector. References folder holds the field guide summary. |
| zakirkun/blossom-terminal | Terminal app; anti-slop-design skill inside | not cloned (skill inside an unrelated app repo) | Corpus cites the skill file only. |
| tjvjk/humanizer, solanabr/writer-style-skill, cedi/dotfiles | Humanizer skill, writer-style research, dotfiles rule file | not cloned (reference material, not tools) | Corpus cites their sign lists and deslop research. |
| byteflare-co/anthropic-engineering-ja, AkashiSensei/ai-builders-digest | Mirror and digest | not cloned | Secondary sources, not tools. |

## Supplement repos (web search, labeled)

| Repo | What it is | License | Approach |
| --- | --- | --- | --- |
| misbahsy/anti-ai-slop | Writing skill with 4 gates | MIT | Closest to a real linter: sanitize.py strips invisible characters, slopcheck.py (531 lines) scores prose out of 100 from rules.json, masks code and quotes, density and rhythm checks, gate at 90. Then a second-agent review gate. Prose only. |
| faudzanulhakim/slopbane | Anti-template skill, UI plus code plus copy | MIT | Largest system: direction-before-building workflow, 157-rule line detector in Rust, Go, and Python builds with parity tests, deep scanner for tokens and page skeleton, baseline file so CI fails only on new findings. Heavy: 288 files, prebuilt binaries. |
| WhiteBite/stop-ai-slop | Comment-slop gate | MIT | Zero-dependency Node scanner (21 comment rules) enforced at write time via agent hooks, pre-commit, CI, MCP. Stable core is comments only; other layers self-described experimental. 982 files. |
| mgiovani/stopslop | Rust linter for code, prose, CSS, images | MIT | 74 rules, tree-sitter AST plus regex, tier A fails CI, SARIF output, config file, custom phrase rules. Needs a Rust toolchain or cargo install. No games, thin UI copy rules. |
| gretchenfitze/anti-slop | Evil Martians TS/React hardening skills | MIT | Does not detect slop itself; measures which existing checks (tsc, oxlint, knip, jscpd, mutation testing) a repo needs and rolls them out as small PRs. |

## What the field gets right, and where it stops

1. Prompt-only skills (petergyang, krirox, claudiusararu, chemark) carry good
   catalogs but nothing a CI job or a tired human can run. The model grading
   its own homework is the failure mode the master library warns about.
2. Executable checkers each cover one medium: prose (misbahsy, walid), code
   comments (WhiteBite), code plus prose (stopslop), UI HTML (ryanthedev).
   None covers games copy. None encodes cluster scoring across media.
3. The strong ideas worth keeping: masking code fences and quotes before
   prose checks (misbahsy), per-rule caps so one habit cannot blow a score
   (master library, from the LinkedIn rubric summary), baseline files so CI
   fails only on new findings (slopbane), SARIF for code scanning
   (stopslop), severity tiers with a gate (stopslop, misbahsy), invisible
   character stripping as the one safe mechanical fix (misbahsy), and
   refusing to claim AI authorship (petergyang, chemark, stopslop).
4. Weaknesses: LLM-in-the-loop judging (deslopper) is slow, costly, and
   non-deterministic; giant multi-binary systems (slopbane, WhiteBite) are
   hard to audit or vendor; vocabulary-only checkers (walid) miss structure;
   score-only tools hide which rule fired and how to fix it.

## What slopgate does differently

See README.md. Short version: one stdlib-only Python file, 76 rules across
writing, content/brand, code, UI/design/UX, games, and artifacts, each rule
traced to a master-library chapter, computed checks regex cannot do (cadence,
specificity, second-wave combo, cluster), per-rule fix text, text/JSON/SARIF
output, config, inline suppression, baseline, CI exit codes, and tests with
slop and clean fixtures per medium.
