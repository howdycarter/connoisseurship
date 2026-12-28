# Anti-Slop X Corpus — Batch 2: CODE (K2-001…K2-100)

Collected Dec 27–28, 2026. Target: 100 NEW X posts on AI code slop, vibe-coding slop, PR slop, workslop engineering, reviewing AI code, and deletion.

Method: `site:x.com` search returns nothing in this tool and x.com is blocked for direct fetch, so every status URL below was copied verbatim from a secondary page that printed it (named in Source), or, for two entries flagged "mirror", from the xcopy.uk mirror path carrying the identical handle/status/id. No URL was constructed or guessed. Dedupe: grep of `status/[0-9]+` across all other files in this folder (444 unique IDs at write time, including other batch-2 lanes); zero overlap, verified after writing.

Grades: A = direct code slop / PR slop / reviewing / deletion. B = vibe coding / workslop engineering adjacent. C = game/demo/token/agent-workflow adjacent. Paraphrases follow the source page's text or summary; where the source did not reproduce post text, that is flagged.

## K2-001 @wiz_io
- URL: https://x.com/wiz_io/status/2018339079172002061
- Paraphrase: Wiz Research found the vibe-coded Moltbook database exposed, leaking 1.5M API keys, private agent DMs, and full write access.
- Theme: vibe-coded app security failure. Grade: A. Source: slopometer.com/proof (posted Feb 2, 2026).

## K2-002 @QuentinCody
- URL: https://x.com/QuentinCody/status/2094127829419995613
- Paraphrase: Ten numeric conditions for cleaning AI slop from a codebase: complexity under 22, under 500 LOC/file, 100% coverage, zero dead/redundant code, zero any/unknown.
- Theme: deslop metrics. Grade: A. Source: kb.jroh.world code-metric-exception (Aug 30, 2026).

## K2-003 @charliejhills
- URL: https://x.com/charliejhills/status/2092898653820400076
- Paraphrase: Ranked 15 free skills that "kill AI slop" by GitHub stars.
- Theme: anti-slop tooling. Grade: A. Source: kb.jroh.world anti-slop-skill-rankings (Aug 27, 2026).

## K2-004 @juampitech
- URL: https://x.com/juampitech/status/2090834948332655011
- Paraphrase: Seven anti-slop tools for coding: anti-slop lint, thermo-nuclear review, three deslop variants, desloppify, code-slop.
- Theme: anti-slop tooling. Grade: A. Source: kb.jroh.world; Signals Week 34 (Aug 24, 2026).

## K2-005 @gabriel1
- URL: https://x.com/gabriel1/status/2130749150522114306
- Paraphrase: "Master prompt (fix any vibecoded project)": layers of slop and patching nobody questioned; ruthlessly simplify/delete, cut LOC 2–4x, prove it works.
- Theme: deletion / deslop prompt. Grade: A. Source: xtracticle.com (Dec 9, 2026).

## K2-006 @shawmakesmagic
- URL: https://x.com/shawmakesmagic/status/2044269097647779990
- Paraphrase: Original deslop prompt pattern (whole-codebase cleanup passes) later cited by the steveclarke deslop skill. Post text not reproduced by source.
- Theme: deslop prompt origin. Grade: A. Source: skillbundle.dev / claudecode.directory.

## K2-007 @mitchellh
- URL: https://x.com/mitchellh/status/2014433315261124760
- Paraphrase: Ghostty AI policy: AI-assisted PRs only for accepted issues; drive-by AI PRs closed without question; bad AI drivers banned.
- Theme: PR slop policy. Grade: A. Source: ailately.com quoting post (Jan 22, 2026).

## K2-008 @mitchellh
- URL: https://x.com/mitchellh/status/2006114026191769924
- Paraphrase: Slop drives him crazy and feels like 95+% of bug reports, but praises a skilled AI driver whose crash analysis fixed 4 real cases.
- Theme: slop reports vs skilled use. Grade: A. Source: Hacker News comment quoting post (Dec 30, 2025).

## K2-009 @sindresorhus
- URL: https://x.com/sindresorhus/status/2105693826690298314
- Paraphrase: Disabled external pull requests across all his repos. Post text not reproduced by source.
- Theme: PR slop shutdown. Grade: A. Source: bittide.aicompass.dev (Oct 1, 2026).

## K2-010 @yusukebe
- URL: https://x.com/yusukebe/status/2107027870019445007
- Paraphrase: Disabled PRs from external contributors on Hono. Post text not reproduced by source.
- Theme: PR slop shutdown. Grade: A. Source: bittide.aicompass.dev.

## K2-011 @steveruizok
- URL: https://twitter.com/steveruizok/status/2026581824428753211
- Paraphrase: tldraw moving its test suite to closed source; comprehensive tests now let AI rebuild a library from scratch.
- Theme: AI copying / test moat. Grade: A. Source: Simon Willison blogmark quoting post (Feb 25, 2026). Kept as twitter.com as printed.

## K2-012 @ivarconr
- URL: https://x.com/ivarconr/status/2130306388249530727
- Paraphrase: Unleash contribution policy changed to reject AI slop; no longer reviews lengthy PRs that do not start as an Issue; writing code is basically free now, reviewing and maintaining it is not.
- Theme: PR slop policy / review cost. Grade: A. Source: xcopy.uk mirror path (Dec 8, 2026).

## K2-013 @VictorTaelin
- URL: https://x.com/VictorTaelin/status/2100683404408676377
- Paraphrase: Admits far more AI slop than comfortable in the Bend 2 paper/website/code; the kernel is deeply human-audited.
- Theme: slop admission / audit boundary. Grade: A. Source: xcopy.uk mirror path (Sep 17, 2026).

## K2-014 @GergelyOrosz
- URL: https://x.com/GergelyOrosz/status/2125327780401533291
- Paraphrase: PR frequency up 10–100x at many places, so the CI/CD bill suddenly matters.
- Theme: PR volume / workslop cost. Grade: A. Source: x-digest Nov 25, 2026.

## K2-015 @theo
- URL: https://x.com/theo/status/2125316769858683312
- Paraphrase: Threatened to close T3 Code source over telemetry backlash, saying people are not responsible with open source software; later walked back per digest.
- Theme: open-source strain. Grade: B. Source: x-digest Nov 25, 2026.

## K2-016 @theo
- URL: https://x.com/theo/status/2125332390239494211
- Paraphrase: Merged a change removing Claude/Codex auth-file usage for user identification; denies uploading user data.
- Theme: agent tooling trust. Grade: B. Source: x-digest Nov 25, 2026.

## K2-017 @swyx
- URL: https://x.com/swyx/status/1975711519506833424
- Paraphrase: "RIP Vibe Coding, Feb 2025 – Oct 2025": the phrase flipped from flow state to a slur synonymous with slop; AI engineers no longer tolerate bad vibe coding.
- Theme: vibe coding = slop. Grade: A. Source: xcopy.uk mirror path (Oct 7, 2025).

## K2-018 @poteto
- URL: https://x.com/poteto/status/2117437607940681849
- Paraphrase: Adversarial AI code reviews are mostly a waste of tokens; agents get lost in nitpicks and YAGNI; spend tokens on empirical testing plus formal verification instead. Cutting interrogate from pstack.
- Theme: reviewing AI code. Grade: A. Source: x-digest Nov 4, 2026.

## K2-019 @axiommathai
- URL: https://x.com/axiommathai/status/2118028834515874112
- Paraphrase: Most think vibecoding at scale is slop; counterexample: 16M-line Lean formalization of the entire Stacks Project with optimized code quality.
- Theme: vibe coding at scale, rebuttal. Grade: A. Source: x-digest Nov 5, 2026.

## K2-020 @koppkev
- URL: https://x.com/koppkev/status/2122633959888851130
- Paraphrase: "Unslopping a vibecoded website": 29-second demo turning a generic AI-made site into a polished design.
- Theme: unslopping. Grade: A. Source: x-digest Nov 18, 2026.

## K2-021 @alexalbert__
- URL: https://x.com/alexalbert__/status/2119884951550386671
- Paraphrase: One prompt to run on every project when a new model ships: read the whole project, find everything broken, inconsistent, inefficient, or no longer needed; fix what you are sure about, list the rest for review.
- Theme: deletion / cleanup prompt. Grade: A. Source: x-digest Nov 10, 2026.

## K2-022 @mattpocockuk
- URL: https://x.com/mattpocockuk/status/2117953152376799498
- Paraphrase: For coding agents, readability really means verifiability; design modules that can be tested independently; complexity and function size do not matter to agents.
- Theme: reviewing/verifying AI code. Grade: A. Source: x-digest Nov 5, 2026.

## K2-023 @bcherny
- URL: https://x.com/bcherny/status/2087284684103537011
- Paraphrase: LLMs still produce bugs, but different ones: fewer off-by-ones, more system-design, UI, and missing-context problems; adversarial code review is incredibly powerful against them.
- Theme: reviewing AI code. Grade: A. Source: kb.jroh.world adversarial-review (Aug 11, 2026).

## K2-024 @jarrodwatts
- URL: https://x.com/jarrodwatts/status/2010905663753617560
- Paraphrase: Routine loop: Claude Code finishes a change, Codex critiques it, Claude implements feedback, then requests another review, connected over MCP.
- Theme: second-model review. Grade: A. Source: kb.jroh.world second-model-code-review (Jan 13, 2026).

## K2-025 @dabit3
- URL: https://x.com/dabit3/status/2009131298250428923
- Paraphrase: Complete guide to building agents with the Claude Agent SDK, including a code-review agent demanding file names and line numbers for bugs, security, performance, and quality issues.
- Theme: review agent. Grade: B. Source: kb.jroh.world do-build-review-agent (Jan 8, 2026).

## K2-026 @zhizdev
- URL: https://x.com/zhizdev/status/2119874095269707977
- Paraphrase: Benchmark: AI writing obscures main ideas and breaks classic clear-writing rules far more than humans; Claude Code replies are the worst offenders.
- Theme: agent output slop. Grade: B. Source: x-digest Nov 10, 2026.

## K2-027 @sonuv_dev
- URL: https://x.com/sonuv_dev/status/2121134263047258564
- Paraphrase: AI coding demos are easy to fake: a 4K driving clip with a Claude/GPT label convinces people one prompt built GTA 6; show the repo, source, and build process.
- Theme: fake vibe-coding demos. Grade: A. Source: steamgame.ai Nov 13, 2026.

## K2-028 @rohanpaul_ai
- URL: https://x.com/rohanpaul_ai/status/2135202415053799633
- Paraphrase: Boris Cherny: code review and the decision to accept new code at Anthropic are now fully automated, replacing the second-engineer review.
- Theme: automated review. Grade: B. Source: xcopy.uk mirror path (Dec 21, 2026).

## K2-029 @mattpocockuk
- URL: https://x.com/mattpocockuk/status/2119748545691402733
- Paraphrase: Defends "software factory": top teams moved up a layer, from building the product to building the automation that builds it.
- Theme: workslop engineering / factories. Grade: B. Source: x-digest Nov 10, 2026.

## K2-030 @poteto
- URL: https://x.com/poteto/status/2119824409087348984
- Paraphrase: A renaissance in programming languages, runtimes, testing, and verification is coming; it is time to rewrite all software.
- Theme: rewrite / verification. Grade: B. Source: x-digest Nov 10, 2026.

## K2-031 @rauchg
- URL: https://x.com/rauchg/status/2118166970273292299
- Paraphrase: Most human-made software was slow, vulnerable, under-specified, and incorrect; AI will rewrite it all, formally verify, load test, and harden it.
- Theme: AI rewrite. Grade: B. Source: x-digest Nov 5, 2026.

## K2-032 @OpenAI
- URL: https://x.com/OpenAI/status/2118119451401048497
- Paraphrase: Autonomous pipeline validated and generated patches for 948 Linux kernel privilege-escalation bugs in one run at USD 1.2M API cost (self-reported).
- Theme: agent patching at scale. Grade: B. Source: x-digest Nov 5, 2026.

## K2-033 @alex_pokras
- URL: https://x.com/alex_pokras/status/2117687916659138827
- Paraphrase: GenProof launch: found bugs in 100+ open-source projects, including 6 libraries "formally verified" by Anthropic (self-reported).
- Theme: verification gaps. Grade: B. Source: x-digest Nov 4, 2026.

## K2-034 @ThePrimeagen
- URL: https://x.com/ThePrimeagen/status/2117643533263712716
- Paraphrase: Experimental agent QA: agents walk through Omarchy and test it with almost no direction beyond a role like "theme tester".
- Theme: agent QA. Grade: B. Source: x-digest Nov 4, 2026.

## K2-035 @cognition
- URL: https://x.com/cognition/status/2122737511684587551
- Paraphrase: Devin Bots: an always-on lead agent running a team of agents, from firmware to merging thousands of PRs a week.
- Theme: PR volume / agent teams. Grade: B. Source: x-digest Nov 18, 2026.

## K2-036 @matt_ambrogi
- URL: https://x.com/matt_ambrogi/status/2122722680784687600
- Paraphrase: Make your MCP self-improving: a submit_feedback tool lets agents file detailed issues with proposed fixes; Claude in Slack turns approved ones into PRs.
- Theme: agent-filed PRs. Grade: B. Source: x-digest Nov 18, 2026.

## K2-037 @levelsio
- URL: https://x.com/levelsio/status/2117694259558293692
- Paraphrase: Claude Code helped cut business costs by about USD 34,000/month to roughly USD 300/month across all his sites by auditing bills, backups, and configs (self-reported).
- Theme: deletion / cost cleanup. Grade: C. Source: x-digest Nov 4, 2026.

## K2-038 @levelsio
- URL: https://x.com/levelsio/status/2119773878222549451
- Paraphrase: It has never been this easy to build software, and never this hard to make money with it.
- Theme: vibe-coding abundance. Grade: B. Source: x-digest Nov 10, 2026.

## K2-039 @dhh
- URL: https://x.com/dhh/status/2117624597868921189
- Paraphrase: "Have you said thank you to your agent today? You should."
- Theme: agent culture. Grade: C. Source: x-digest Nov 4, 2026.

## K2-040 @GergelyOrosz
- URL: https://x.com/GergelyOrosz/status/2117755886105936144
- Paraphrase: Relays a founder: a resume without side projects is now a red flag, since building one is so trivial.
- Theme: cheap building, new signals. Grade: C. Source: x-digest Nov 4, 2026.

## K2-041 @xikhar
- URL: https://x.com/xikhar/status/2117776295534997818
- Paraphrase: Built a full original 3D game, Sumiro, in 24 hours with Opus, Flux, Tripo, Blender, and Three.js; anyone can make games now.
- Theme: vibe-coded game demo. Grade: C. Source: x-digest Nov 4, 2026.

## K2-042 @guilleflorvs
- URL: https://x.com/guilleflorvs/status/2117379073785696395
- Paraphrase: Revolut reportedly moved ~2,000 engineers to self-hosted GLM for coding at about a tenth of its Anthropic/OpenAI bill; gains came when tokens stopped being rationed.
- Theme: token economics. Grade: C. Source: x-digest Nov 4, 2026.

## K2-043 @cognition
- URL: https://x.com/cognition/status/2118069614521241739
- Paraphrase: SWE-2 Flash, a fast coding model claimed to beat all US open-weight models even 3x larger on leading evals (self-reported).
- Theme: coding model claims. Grade: C. Source: x-digest Nov 5, 2026.

## K2-044 @yagiznizipli
- URL: https://x.com/yagiznizipli/status/2118048136270672058
- Paraphrase: The rebuilt X web shows the first post on a slow connection in 2.7s, down from 22s+.
- Theme: rewrite results. Grade: C. Source: x-digest Nov 5, 2026.

## K2-045 @felixrieseberg
- URL: https://x.com/felixrieseberg/status/2119925633564463609
- Paraphrase: One-shot a full shooter game with Fable 5.2, models/sounds/textures from scratch, ~USD 550 of API tokens, 8 hours, no human feedback.
- Theme: one-shot vibe coding cost. Grade: C. Source: x-digest Nov 10, 2026.

## K2-046 @emollick
- URL: https://x.com/emollick/status/2119918307457577163
- Paraphrase: Fable 5.2 ran 25,000 agents to build an endless journey through 450+ portal-linked 3D worlds, all in code.
- Theme: agent swarm output. Grade: C. Source: x-digest Nov 10, 2026.

## K2-047 @simonw
- URL: https://x.com/simonw/status/2119945524514328631
- Paraphrase: Beep hunt: vibe-code software that triangulates a mystery beep with two laptops, two iPads, and a phone listening at once.
- Theme: throwaway vibe coding. Grade: B. Source: x-digest Nov 10, 2026.

## K2-048 @mitchellh
- URL: https://x.com/mitchellh/status/2119949990533673110
- Paraphrase: Not knowing Docker on macOS runs inside a VM is a filter for people he will not work with; understand how computers work.
- Theme: fundamentals vs AI surface. Grade: C. Source: x-digest Nov 10, 2026.

## K2-049 @ClaudeDevs
- URL: https://x.com/ClaudeDevs/status/2122801681939234950
- Paraphrase: Claude Code experimental Code Mode: Claude writes scripts that chain tools together and keeps talking while long commands run.
- Theme: agent tooling. Grade: C. Source: x-digest Nov 18, 2026.

## K2-050 @emollick
- URL: https://x.com/emollick/status/2122664990624641421
- Paraphrase: Anthropic's agent advice is a condemnation of many agentic harnesses: one agent doing it all often beats a sprawl of specialized subagents, cheaper too.
- Theme: subagent sprawl / workslop. Grade: B. Source: x-digest Nov 18, 2026.

## K2-051 @emollick
- URL: https://x.com/emollick/status/2122783985134682207
- Paraphrase: GPT-6.2 Astra keeps naming things "Bellwether"; his puzzle spy game was set in "Bellwether Station", a weird model attractor.
- Theme: model sameness / slop tells. Grade: C. Source: x-digest Nov 18, 2026.

## K2-052 @IntCyberDigest
- URL: https://x.com/IntCyberDigest/status/2122829002981130469
- Paraphrase: Microsoft agent-framework package hijacked on PyPI: versions 1.26.1 and 1.26.2 steal Azure, CI, and cloud secrets every time Python starts.
- Theme: agent supply-chain risk. Grade: C. Source: x-digest Nov 18, 2026.

## K2-053 @Data01
- URL: https://x.com/Data01/status/2110751417636143176
- Paraphrase: Demo of an AI vibe-coded game (JB Briant; 1.1M IG views, 55 sales) in "AI slop" label rebuttal context.
- Theme: vibe-coded game backlash. Grade: B. Source: dev.to article.

## K2-054 @brandonstirrup
- URL: https://x.com/brandonstirrup/status/2111959105544069408
- Paraphrase: Xbox strategist: if fired tomorrow it will be for telling the truth; you can make a game with a simple prompt.
- Theme: prompt-made games. Grade: B. Source: news.vettvstudios.com (Oct 18, 2026).

## K2-055 @brandonstirrup
- URL: https://x.com/brandonstirrup/status/2111991783785644420
- Paraphrase: "We use AI, just as all companies do in 2026."
- Theme: AI-use admission. Grade: B. Source: news.vettvstudios.com.

## K2-056 @anshuc
- URL: https://x.com/anshuc/status/2064573467182412103
- Paraphrase: Original post for an iOS calorie tracker built with Claude Fable prompts; follow-up prompt says people complain it looks like AI slop (generic gradients/glitches).
- Theme: looks-like-slop complaints. Grade: B. Source: xtracticle.com original-post URL.

## K2-057 @BlendiByl
- URL: https://x.com/BlendiByl/status/2133817220274991531
- Paraphrase: Five days with GPT-6.3 Astra making a 1930s art-deco open-world game.
- Theme: vibe-coded game build. Grade: C. Source: steamgame.ai Dec 18, 2026.

## K2-058 @juminoz
- URL: https://x.com/juminoz/status/2133797118527918484
- Paraphrase: Angelo 3.0 Blender/Unreal build; all 70 capabilities work by hand with AI off.
- Theme: AI-off verification. Grade: C. Source: steamgame.ai Dec 18, 2026.

## K2-059 @Dimillian
- URL: https://x.com/Dimillian/status/2133817413502464013
- Paraphrase: Had Astra port Afterlight to UE5.9 overnight, compared against his own WebGPU engine.
- Theme: overnight agent port. Grade: C. Source: steamgame.ai Dec 18, 2026.

## K2-060 @TheEmporium83
- URL: https://x.com/TheEmporium83/status/2133827272268189724
- Paraphrase: Four Swords recomp beta with AI-assisted development; full campaign unverified.
- Theme: unverified AI build. Grade: C. Source: steamgame.ai Dec 18, 2026.

## K2-061 @RyanSael
- URL: https://x.com/RyanSael/status/2121081857441956211
- Paraphrase: Browser demo where not a single asset or line of code was made by hand.
- Theme: zero-handmade demo. Grade: B. Source: steamgame.ai Nov 13, 2026.

## K2-062 @nazimadakli
- URL: https://x.com/nazimadakli/status/2121149979645345988
- Paraphrase: Game jam entry: creatures, environment, UI, sound, language, mechanics, and code all AI-generated; he only directs, using hundreds of agents.
- Theme: directing agent swarms. Grade: B. Source: steamgame.ai Nov 13, 2026.

## K2-063 @Nenlyonis
- URL: https://x.com/Nenlyonis/status/2121105432592937189
- Paraphrase: Viral "I made a game with AI" demos are for platforms and AI companies, not players; they hide the weak parts.
- Theme: demo slop critique. Grade: B. Source: steamgame.ai Nov 13, 2026.

## K2-064 @Pirat_Nation
- URL: https://x.com/Pirat_Nation/status/2125485386009084378
- Paraphrase: Solo dev vibe-coded first game Slotbound, USD 1.33M first week on Steam (reported figures).
- Theme: vibe-coded success claim. Grade: B. Source: x-digest Nov 25, 2026.

## K2-065 @GergelyOrosz
- URL: https://x.com/GergelyOrosz/status/2125556044436824533
- Paraphrase: Rebuts the "vibe-coded" label for Slotbound: fun, polished, good taste; AI is just a tool.
- Theme: vibe-coded label rebuttal. Grade: B. Source: x-digest Nov 25, 2026 commentary link.

## K2-066 @NateSilver538
- URL: https://x.com/NateSilver538/status/2125296971606900760
- Paraphrase: Coding with AI gives a front-row seat to capability growth and its duality of helpfulness.
- Theme: AI coding experience. Grade: C. Source: x-digest Nov 25, 2026.

## K2-067 @emollick
- URL: https://x.com/emollick/status/2125267894644916669
- Paraphrase: Scattered 2–3 person AI teams doing the work of dozens at big firms, sparking management fights.
- Theme: workslop-era org change. Grade: B. Source: x-digest Nov 25, 2026.

## K2-068 @charlieholtz
- URL: https://x.com/charlieholtz/status/2125351294965805147
- Paraphrase: Conductor frontend rebuilt Tauri to Electron by prompting; faster, less RAM.
- Theme: prompted rewrite. Grade: B. Source: x-digest Nov 25, 2026.

## K2-069 @rauchg
- URL: https://x.com/rauchg/status/2125482861033824410
- Paraphrase: One-shotted a terminal Finder clone with cheap model subagents doing the heavy lifting.
- Theme: one-shot build. Grade: C. Source: x-digest Nov 25, 2026.

## K2-070 @shadcn
- URL: https://x.com/shadcn/status/2125276175828476011
- Paraphrase: UI should be built for agents too; a UI SDK makes agents faster and cheaper.
- Theme: agent-facing UI. Grade: C. Source: x-digest Nov 25, 2026.

## K2-071 @bcherny
- URL: https://x.com/bcherny/status/2125292098165612585
- Paraphrase: MCP servers can ship their own skills so Claude Code knows how to use them.
- Theme: agent tooling. Grade: C. Source: x-digest Nov 25, 2026.

## K2-072 @robbietilton
- URL: https://x.com/robbietilton/status/2125248682710954080
- Paraphrase: Editroom: 23MB video editor drivable by hand or AI agents, with built-in MCP.
- Theme: agent-drivable software. Grade: C. Source: x-digest Nov 25, 2026.

## K2-073 @dihuang111
- URL: https://x.com/dihuang111/status/2134856256544514432
- Paraphrase: Ditched Electron and rebuilt OhMyGame in Rust (Tauri v2): startup 37ms to 1.6ms, binary 62MB to 0.8MB (self-reported).
- Theme: deletion / rebuild. Grade: B. Source: steamgame.ai Dec 21, 2026.

## K2-074 @Maxdkhye
- URL: https://x.com/Maxdkhye/status/2134886120349684142
- Paraphrase: Open-source Shader Skills lets Codex generate browser scenes from math and code without modeling, textures, or a game engine; limits listed.
- Theme: code-generated scenes. Grade: C. Source: steamgame.ai Dec 21, 2026.

## K2-075 @chrisfirst
- URL: https://x.com/chrisfirst/status/2121130716293730393
- Paraphrase: Live AI session in Unreal Engine 5.9 turned an empty map into an island city of almost 4,000 buildings plus a drivable car.
- Theme: agent world-building. Grade: C. Source: steamgame.ai Nov 13, 2026.

## K2-076 @BenjiGameDev
- URL: https://x.com/BenjiGameDev/status/2121136767067681249
- Paraphrase: AI-art backlash arguing with itself: "generative AI art only exists for cynical reasons" vs "unless there was substantial human effort"; a muddled midpoint.
- Theme: slop backlash debate. Grade: C. Source: steamgame.ai Nov 13, 2026.

## K2-077 @GamesWithoutAI
- URL: https://x.com/GamesWithoutAI/status/2121147301091836301
- Paraphrase: Steam "Games Without AI" event asks strategy games to submit proof of no AI use.
- Theme: no-AI proof. Grade: C. Source: steamgame.ai Nov 13, 2026.

## K2-078 @xQc
- URL: https://x.com/xQc/status/2131339558121877607
- Paraphrase: Swarm manifesto: overspending on useless prompts; every swarm feels like sending people to war (zero Git, 10+ agents).
- Theme: swarm waste. Grade: B. Source: vibecodelikexqc.com archive.

## K2-079 @poteto
- URL: https://x.com/poteto/status/2131297203998036158
- Paraphrase: "Generational prompter" clip: xQc orders idle AI agents back to work.
- Theme: idle agents. Grade: C. Source: vibecodelikexqc.com archive.

## K2-080 @xQc_dailyy
- URL: https://x.com/xQc_dailyy/status/2130949592002768965
- Paraphrase: Claude session titled "How to escape my owner?"
- Theme: agent session oddity. Grade: C. Source: vibecodelikexqc.com archive.

## K2-081 @PogCrumbs
- URL: https://x.com/PogCrumbs/status/2131881368955375703
- Paraphrase: Fired and rehired an agent in 0.7s; the V12 supercar sound barks like a dog.
- Theme: vibe-build defects. Grade: C. Source: vibecodelikexqc.com archive.

## K2-082 @aGim_asf
- URL: https://x.com/aGim_asf/status/2131745462805795279
- Paraphrase: Tries to ban saying "Sonnet", says it 7 times in 20 seconds.
- Theme: prompt discipline failure. Grade: C. Source: vibecodelikexqc.com archive.

## K2-083 @alexmichael
- URL: https://x.com/alexmichael/status/2131621826799526027
- Paraphrase: "You run the code, that's your job! My job is writing slop prompts!"
- Theme: slop prompts, named. Grade: A. Source: vibecodelikexqc.com archive.

## K2-084 @drahirt
- URL: https://x.com/drahirt/status/2131328528247373833
- Paraphrase: Asked for 3 cars, the swarm delivered 52: overproduction with no acceptance criteria.
- Theme: swarm overproduction. Grade: B. Source: vibecodelikexqc.com archive.

## K2-085 @konemuted
- URL: https://x.com/konemuted/status/2130872601522450580
- Paraphrase: Apology to Claude mangled by speech-to-text into "I was root 2… work faster."
- Theme: voice-prompt slop. Grade: C. Source: vibecodelikexqc.com archive.

## K2-086 @xQcChatMessages
- URL: https://x.com/xQcChatMessages/status/2131342035131261056
- Paraphrase: Reinvents agent skills as "prompt spells."
- Theme: reinventing agent tooling. Grade: C. Source: vibecodelikexqc.com archive.

## K2-087 @PogCrumbs
- URL: https://x.com/PogCrumbs/status/2131157222508163400
- Paraphrase: Catches AI workers "on break" mid-sprint.
- Theme: idle agents. Grade: C. Source: vibecodelikexqc.com archive.

## K2-088 @topgamerely
- URL: https://x.com/topgamerely/status/2131626373974245478
- Paraphrase: Roasts Claude vs Astra models, "no offense."
- Theme: model comparison. Grade: C. Source: vibecodelikexqc.com archive.

## K2-089 @PogCrumbs
- URL: https://x.com/PogCrumbs/status/2132134049195901045
- Paraphrase: Orders Claude to write an apology letter to Astra.
- Theme: agent theater. Grade: C. Source: vibecodelikexqc.com archive.

## K2-090 @topgamerely
- URL: https://x.com/topgamerely/status/2131646515852595341
- Paraphrase: Bans Codex from saying "I'll check that"; Codex replies "I'll see what we can do."
- Theme: agent hedging. Grade: C. Source: vibecodelikexqc.com archive.

## K2-091 @alexmichael
- URL: https://x.com/alexmichael/status/2131635631868825607
- Paraphrase: "Don't talk while I'm talking. Understand?" paradox to the agent.
- Theme: contradictory prompting. Grade: C. Source: vibecodelikexqc.com archive.

## K2-092 @alexmichael
- URL: https://x.com/alexmichael/status/2131630369795620880
- Paraphrase: Codex stays quiet 5.8s; "Are you muted?!"
- Theme: agent silence. Grade: C. Source: vibecodelikexqc.com archive.

## K2-093 @PogCrumbs
- URL: https://x.com/PogCrumbs/status/2132118842260496790
- Paraphrase: "Using carrier pigeons?!" while the upload receipt sits in chat.
- Theme: not reading agent output. Grade: C. Source: vibecodelikexqc.com archive.

## K2-094 @PogCrumbs
- URL: https://x.com/PogCrumbs/status/2132101366642254005
- Paraphrase: Filed 10 angry bugs, then realizes he was testing the old build.
- Theme: review/versioning failure. Grade: B. Source: vibecodelikexqc.com archive.

## K2-095 @topgamerely
- URL: https://x.com/topgamerely/status/2131613811727638708
- Paraphrase: "Make the wall like not a wall" rambling prompt.
- Theme: incoherent prompting. Grade: C. Source: vibecodelikexqc.com archive.

## K2-096 @topgamerely
- URL: https://x.com/topgamerely/status/2131606244699832817
- Paraphrase: Asked for 3D models, got black silhouettes.
- Theme: generated-asset failure. Grade: C. Source: vibecodelikexqc.com archive.

## K2-097 @PogCrumbs
- URL: https://x.com/PogCrumbs/status/2132111331478159704
- Paraphrase: Tiger-roaring robots; his own growl transcribed as "hey."
- Theme: voice-prompt slop. Grade: C. Source: vibecodelikexqc.com archive.

## K2-098 @mattpocockuk
- URL: https://x.com/mattpocockuk/status/2117947025354539286
- Paraphrase: His agent-skills repo is 15 stars short of the most-starred "skills" repo and, he jokes, the 13th most-starred repo ever.
- Theme: skills as anti-slop infrastructure. Grade: C. Source: x-digest Nov 5, 2026.

## K2-099 @thdxr
- URL: https://x.com/thdxr/status/2118059907949690955
- Paraphrase: Team experimenting with all subagents on DeepSeek Flash, Opus 5.5 only on the primary agent.
- Theme: subagent cost routing. Grade: C. Source: x-digest Nov 5, 2026.

## K2-100 @dhh
- URL: https://x.com/dhh/status/2117992511407014110
- Paraphrase: Omarchy 4.5 will ship with full compatibility for M1, M2, M3 Macs; "WE CAN FIX EVERYTHING!"
- Theme: agent-built OS work. Grade: C. Source: x-digest Nov 5, 2026.
