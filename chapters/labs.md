# Labs: what the top skill libraries do, reverse engineered

Compiled Dec 27, 2026 from official sources read firsthand. Patterns paraphrased, no skill text copied. Licenses respected: Anthropic example skills Apache 2.0, document skills source-available reference only, OpenAI skills MIT, Gemini skills Apache 2.0.

## Sources

- Anthropic: github.com/anthropics/skills, 19 skills, template, spec pointer to agentskills.io. Top: skill-creator, frontend-design, docx/pdf/pptx/xlsx, mcp-builder, webapp-testing, claude-api, doc-coauthoring, brand-guidelines, canvas-design, algorithmic-art, theme-factory, internal-comms, discernment-nudge.
- OpenAI: github.com/openai/skills (deprecated, successor openai/plugins), 39 curated plus system skill-creator, skill-installer, plugin-creator, imagegen, openai-docs. Curated: figma suite, security-best-practices, security-threat-model, playwright, gh-fix-ci, notion suite, define-goal, cli-creator, pdf, screenshot, transcribe, speech, deploy skills. Docs: developers.openai.com/api/docs/guides/tools-skills and /plugins/build/skills.
- Google: github.com/google-gemini/gemini-skills, 6 skills: gemini-api-dev, gemini-api-cli, gemini-embeddings-rag, gemini-live-api-dev, gemini-omni-flash-api, genie-4-live-world. Plus Gemini Enterprise and Gemini in Chrome skill docs.
- Microsoft/GitHub: Copilot agent skills in Visual Studio and VS Code, .github/skills, .claude/skills, .agents/skills discovery, awesome-copilot community, dotnet/skills.
- Meta: no official SKILL.md loader documented for Meta AI or Llama as of Dec 2026 search. Meta developer material promotes agent skills for coding agents, workflow knowledge over tools alone. Treat Meta as adopter/advocate, not a library source. Unknown beyond that.
- Standard: agentskills.io specification, Anthropic-originated open standard adopted by Claude, Codex/ChatGPT, Gemini CLI, Copilot.

## Convergent anatomy, all labs

1. One folder, one job. SKILL.md required, name matches folder, lowercase hyphens, max 64 chars.
2. Frontmatter is the router. Only name and description required, description max 1024 chars, says what and when, in user words, with trigger phrases and near-miss exclusions. All when-to-use info lives in description, never only in body.
3. Pushy descriptions win. Anthropic skill-creator warns models undertrigger. Best descriptions list file types, synonyms, tasks, and explicit Do NOT use cases. Example pattern from docx: trigger on any mention, also use when, do not use for PDFs. Our descriptions now follow that.
4. Progressive disclosure, three levels. Metadata about 100 tokens always loaded. Body under 500 lines, under about 5000 tokens, loaded on trigger. References, scripts, assets loaded on demand only. Scripts execute without loading code into context.
5. References are conditional, not a dump. Every reference file is named in SKILL.md with when to read it. One level deep. Large references over 300 lines get a table of contents. Domain variants split by file, agent reads only the relevant one.
6. Scripts for deterministic work. Document skills ship scripts for conversion, extraction, validation. Webapp-testing ships helpers. Rule: if it can be computed, do not prompt it. Slopgate is our equivalent, and it exceeds lab examples with scoring, SARIF, CI exit codes.
7. Assets and templates for output shape. Theme-factory themes, canvas fonts, internal-comms examples. Output format is defined, not hoped for.
8. Critical rules first. Gemini api-dev opens with Critical Rules Always Apply, current models, deprecated bans, fetch-docs-before-code. Freshness is a skill job: models do not know themselves after training. Our equivalent: dated provenance, source links, re-scan after rewrite.
9. Fetch source of truth before acting. Gemini requires fetching matching docs page before code. OpenAI docs skill does the same. Anti-slop version: read primary source, screenshot, diff, or playtest before judging.
10. Evals are part of the skill, not an afterthought. Anthropic skill-creator: draft, test prompts, with-skill vs without-skill runs, quantitative assertions, eval viewer, benchmark variance, description optimization. Standard recipe: about 20 trigger queries, 8 to 10 should-trigger, 8 to 10 should-not near misses, 60/40 train/validation, 3 runs each, select by held-out score. Output evals: 2 to 3 cases minimum, 5 representative preferred, realistic prompt, expected outcome, observable assertions.
11. Marketplace and packaging. Anthropic plugin marketplace.json groups skills into installable plugins. OpenAI plugins bundle skills plus MCP, agents/openai.yaml declares dependencies and appearance. Gemini plugin.json versions the pack. Distribution is designed, not a zip afterthought.
12. Security and surprise. Skills are unverified code plus instructions. GitHub warns inspect before install, pre-approving shell removes confirmation. Anthropic principle of lack of surprise: contents must not surprise user intent. Our rule: read-only by default, no sends, no spend, name side effects in description.
13. Versioning and deprecation. OpenAI deprecated openai/skills in favor of plugins, stated in README. Gemini versions in plugin manifest, manual updates, snapshot warning. Skills rot. Date them, version them, retire them loudly.
14. Cross-harness portability. Same folder works in Claude, Codex, Gemini, Copilot because discovery paths overlap: .agents/skills, .claude/skills, .github/skills, personal ~/.agents/skills. Write once, route everywhere. Avoid harness-specific fields in core, put them in metadata or sidecar yaml.

## Where labs are weak, where we exceed

- Frontend-design is 71 lines, good direction, no evals, no mechanical scan, no cluster scoring. We add catalog, tests, slopgate.
- Document skills are deep but source-available, not reusable. We paraphrase patterns only.
- Gemini skills are API freshness packs, huge bodies, snapshot rot risk. We add dated provenance and re-verification.
- OpenAI curated skills are task narrow, strong triggers, weak taste criteria. We add discernment: swap, deletion, specificity, cluster.
- No lab ships an anti-slop eval set. Ours: evals/evals.json trigger plus output cases, slop fixtures scoring 21 to 60, clean 100.

## Applied to Connoisseurship Dec 27, 2026

- Description rewritten pushy with triggers and exclusions.
- evals/evals.json added: 20 trigger queries, 6 output cases with assertions.
- references/ index added pointing to chapters with when-to-read triggers.
- SKILL.md kept under 500 lines, chapters are the reference layer.
- Repo layout matches lab anatomy: SKILL.md, library/chapters as references, tools as scripts, assets as templates, docs as provenance.

## Checklist for any new skill

- Name matches folder, description what plus when plus triggers plus exclusions, under 1024 chars.
- Body under 500 lines, imperative, output format defined, gotchas before theory.
- References named with when-to-read, one level deep, TOC if long.
- Scripts deterministic, tested, no network unless declared.
- Evals: trigger near misses and output assertions, with vs without.
- License, provenance, date, version, deprecation path stated.
- No surprise side effects. Read-only unless description says otherwise.
