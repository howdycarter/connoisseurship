# Anti AI slop: writing, content, code, and social posts

Research date: 2026-12-27
Scope: paraphrased synthesis of public anti-slop checklists, Wikipedia-derived field guides, practitioner skills, and code-cleanup catalogs. Source URLs are listed at the end and inline by section. No source text is reproduced beyond short stock phrases that are themselves the tells being named.

## Core principle

Slop is not one banned word. It is a cluster: fluent, generic, unverified output that could belong to anyone, shipped without a human adding a specific fact, a named source, a real opinion, or a deletion pass.

Three tests catch most of it across every medium:

1. **Swap test.** Replace the author, brand, product, or repo name with a competitor or unrelated project. If nothing breaks, it carries no information about this subject.
2. **Deletion test.** Cut the first sentence, the last sentence, every transition, and every adjective. If meaning survives, those parts were filler.
3. **Specificity test.** Name the person, number, date, place, mechanism, tradeoff, or constraint. If the text cannot, it is asserting importance instead of showing it.

Density matters more than any single hit. Humans use em dashes, triads, and formal transitions. A draft fails when several reflexes repeat at a rate no person typing quickly would produce. Fix by restoring concrete detail, not only by swapping synonyms. A synonym pass leaves the sentence templates intact, and templates are what readers spot first.

## 1. Writing and prose

Sources: Slop Monkey nine-signs guide; Wikipedia Signs of AI writing as summarized by audit-ai-writing, humanizer, IndexDraft, Rewritica, and PaperKit; unslop, deslopify, and de-slopify skills.

### Vocabulary tells

Words that recur in generated drafts far above human rates, especially in clusters of three or more in a short piece:

- delve, tapestry, testament, pivotal, crucial, multifaceted, intricate, interplay, underscore, foster, leverage (verb), seamless, robust, vibrant, landscape (figurative), realm (figurative), showcase, enhance, highlighting, emphasizing, showcasing, garner, bolster, enduring, meticulous, valuable, align with, additionally (as opener)
- Marketing cousins: unlock, elevate, empower, game-changer, cutting-edge, transformative, holistic, comprehensive (about your own output), deep dive, unpack, synergy, pain points, thought leader

Removal rule: run a find pass. Replace with a plain verb or delete. "Plays a pivotal role in" becomes what the thing actually does. "Leverage" becomes use. "Landscape" becomes the named market, field, or situation. Era note from the Wikipedia-derived lists: delve / tapestry / testament peaked in 2023 to mid-2024 output; align with / fostering / showcasing rose after that; emphasizing / highlighting / enhance are the newer core. Version the ban list. Do not treat a clean 2023 word list as proof a 2026 draft is clean.

### Copula avoidance and inflated verbs

Tell: plain "is" and "are" replaced by serves as, stands as, represents, boasts, features. Significance inflation rides along: a routine fact is framed as a pivotal moment, a lasting legacy, or a shift in a broad trend, with no evidence attached.

Removal rule: restore is/are unless the fancier verb adds a fact. Cut legacy and significance framing unless a named source supports it. State the mechanism, date, or number instead.

### Empty openers and closers

Tell openers: scene-setters about a fast-paced or ever-evolving world, "it is important to note," "when it comes to," "let's dive in," throat-clearing before the point.
Tell closers: a summary paragraph that restates the piece, "in conclusion," "ultimately," a challenges-then-bright-future ending, an offer to help, a generic invitation to comment.

Removal rule: start with the claim or the answer. End on the last substantive sentence or the next step. On pieces under roughly 2,000 words, a summary paragraph is almost always padding. Cutting the first and last sentence of a generated draft is the highest-yield single edit.

### Negative parallelism and setup-reversal

Tell: "It's not X, it's Y." "Not just X, but Y." "This isn't about speed. It's about trust." Setup-reversal copy and clickbait lead-ins do the same work: invent a straw claim, then correct it for drama.

Removal rule, three cases:
- Nobody believes X: delete the X half, assert Y directly.
- People genuinely hold X: name who holds it and say concretely why Y beats it. A real contrast survives being made specific.
- Y asserts nothing either: delete the sentence.

Budget: zero to one per piece. Hard-fail it when the second clause adds no checkable fact.

### Rule of three

Tell: three adjectives, three benefits, three clauses, three bullets, repeated section after section, even when the subject has two items or five.

Removal rule: use the natural number. Two, four, one, five. Keep a triad only when there are exactly three real things.

### Transitions on every sentence

Tell: Moreover. Furthermore. Additionally. Ultimately. However starting sentence after sentence, announcing logic the sentences already carry.

Removal rule: delete the transition and let the sentence follow. Keep one only where the logical turn would otherwise be missed. Prefer And, But, So, or a plain new sentence in casual registers.

### Uniform cadence and paragraph shape

Tell: sentences of near-identical length, paragraphs of near-identical build (claim, two supports, small conclusion), every section shaped as opening line plus three to five bullets plus summary. Over-smooth rhythm is a measurable signal even when vocabulary is clean.

Removal rule: vary length on purpose. A short sentence after a long one. A one-line paragraph. Join two sentences with a subordinate clause instead of stacking short declarative fragments. Practical lint from the deslop research synthesis: flag three or more consecutive sentences within about four to five words of the same length; aim for at least one very short sentence per roughly 150 words.

### Formatting tells

- Em dash as the default connector, several per paragraph. Readers now spot this first, fairly or not. House rule options in the sources range from zero to one per 200 to 500 words. Replace with a period, comma, colon, or parentheses. Leave dashes in ranges, code, math, and CLI flags alone.
- Bold scattered through prose, and bold-label bullets where the label restates the line that follows it. Cut the label or cut the sentence.
- Title Case Headings where sentence case is the house style.
- Emoji as heading markers or bullet markers, stacked.
- Inline-header vertical lists used as a substitute for prose.
- Tables for content that reads fine as sentences.
- Markdown leaking into non-Markdown contexts: stray asterisks, hash headings in email, backticks in plain text.
- Curly quotes mixed with straight quotes in one document.
- Colon used as a mid-sentence drama connector rather than before a list or example.

### Content tells

- Vague attribution: studies show, experts agree, many argue, research suggests, with no named study, author, or number. Name the source or delete the attribution.
- Superficial analysis: a trailing present-participle phrase tacked onto a sentence to fake depth, of the highlighting / underscoring / reflecting kind. Delete it or expand it with real evidence.
- Promotional tone: breathtaking, innovative, world-class, vibrant, rich, dynamic, applied to ordinary subjects.
- Synonym cycling: the same person or thing renamed four ways in one paragraph to avoid repetition. Pick one term and repeat it.
- Hedged both-sidesing: every option presented as equally good, counterpoints given equal weight, no position taken. Pick a side. Acknowledge the counterpoint in one sentence at most.
- Generic examples that fit any subject, and claims that fit any company.
- Chatbot residue: certainly, great question, I hope this helps, would you like me to, knowledge-cutoff disclaimers, placeholder text, fake citation markers, tracking parameters such as utm_source=chatgpt.com in links, invented or broken citations and DOIs.
- No human texture: no contractions in casual writing, no parenthetical aside, no self-correction, no opinion a reader could quote back.

### Removal workflow for prose

1. Fix the target first: genre, venue, audience, and the actual claim. Slop fills the space where a claim should be.
2. Scan mechanically for the catalog above. Regex or find passes catch vocabulary, negative parallelism, dash density, and chatbot artifacts. Cadence and paragraph shape need a human read.
3. Rewrite by meaning, finding by finding. Never fix a pattern by paraphrasing the pattern. Decide what the sentence asserts, then assert that.
4. Add what only the author knows: a number lived, a name, a date, a decision, a tradeoff, a thing that went wrong.
5. Re-scan. Rewrites reintroduce slop because the same priors produce it. Loop until a scan comes back clean.
6. Read aloud. Anything you would not say to a colleague gets changed.
7. Register check: a tweet, a Reddit post, an email, docs, and marketing copy each have different norms. Clean but wrong-register is still slop.

## 2. Content and marketing

Sources: yieveberlins AI slop guide; SEO Outsourcing anti-slop checklist; Sean Chioco marketing guide; Mavek no-AI-slop guide; GTM Skills anti-slop page.

Definition that recurs: fluent plus generic plus unverified plus at volume. Remove any one of the four and it stops being slop. A dull but accurate FAQ is dull. A fluent draft an editor rebuilds is a draft.

Tells specific to content:

- Abstract nouns doing the work: solutions, journey, excellence, innovation, value, growth, with no named product feature, customer, city, or date. Real experience leaves proper nouns behind.
- Stacked adjectives in place of a fact.
- Structure as content: five headings, three bullets each, a summary repeating the intro. The outline did the work and the body filled space.
- Filler FAQs nobody asked, invented statistics, quotes with no source, examples not labeled as illustrative.
- A call to action with nothing behind it, or several stacked CTAs.
- Voice that could belong to any brand. Balanced, polite, interchangeable.

Removal rules, as a pre-publish gate:

1. Direct answer in the first 100 words. No generic intro.
2. Specificity: concrete steps, named tools or methods, real situations, sourced numbers.
3. Proof: every statistic links to a working original source you opened. Every example is real with permission or labeled illustrative.
4. Voice: matches the brand guide, stock phrases cut.
5. Originality: at least one element a competitor cannot copy. Own data, a customer question in their words, a test you ran, first-hand experience, a fresh comparison, a defended opinion. If you cannot name it, the piece is not ready to brief.
6. FAQ usefulness: only questions readers actually ask.
7. CTA integrity: one ask, and the page delivers what the CTA promises.
8. Human editor sign-off. A person who knows the subject reads the whole piece and changes things. Not a skim, not another AI pass.

Input rule: the fix is input, not a cleverer prompt. Feed the model facts from your own files, transcripts, and product detail before drafting. Thin briefs with no audience, angle, or expertise are the main cause. Keep AI on research synthesis, outlines, first drafts, and variations. Keep humans on the parts that make the piece worth reading.

Search note, as reported by these sources: Google guidance rewards helpful content however produced and treats scaled low-value generation as a spam risk. The rating question is added value, not tool use. A human can write slop and it rates the same.

## 3. Social posts: X and LinkedIn

Sources: LaRedac LinkedIn detector rubric; VoiceMoat 2026 thread guide; UseAIWriter X guide; writer-style deslop research synthesis.

### Shared social tells

- Em dash in every other sentence.
- Buzzwords: delve, tapestry, game-changer, unlock, elevate.
- "It's not X, it's Y" as the hook.
- Stock opener about today's fast-paced world, or Imagine.
- Mic-drop lines: let that sink in, read that again, full stop.
- Neat triplets, including fragment triplets of the Clear. Simple. Effective. kind.
- Emoji bullets, three lines or more. One well-placed emoji reads human. The line plus emoji bullet plus bold keyword machine does not.
- One sentence per line for the whole post, no grouping.
- Hashtag wall, six or more.
- Labeled conclusion: key takeaways.
- Engagement-bait ending: what do you think, agree or disagree, thoughts.
- Formal transitions in a casual feed voice.

The LinkedIn rubric source weights negative parallelism highest, then em dash, stock opener, buzzwords, engagement-bait ending, and mic-drop lines, with caps per tell so one habit cannot blow the score. Treat the weights as one vendor's checklist, not a classifier. The same source reports that LinkedIn added a reader "seems like AI slop" report option in 2026 and cuts reach on reported content. That claim is reported here, unchecked against LinkedIn directly.

### X-specific retired formulas

Formulas that signaled effort in 2020 to 2023 now read as AI-drafted by default. One is recoverable. Three or more in one thread is the signature.

- The 1/n thread counter with thread emoji in the first post.
- Numbered-framework hooks: five lessons, seven mental models, three things nobody tells you.
- Symmetric two-clause hooks: most people think A, the reality is B. Forget A, focus on B.
- The beige bullet middle: four or five evenly weighted bullets that could appear in any thread on any topic.
- Closing CTA register: save this, repost if useful, follow for more like this. Asking for engagement can also lose ranking credit.
- Autobiographical-credentials opener: after ten years and some large view count, here is what I learned.

Other X failure modes: corporate press-release voice, hedged safe language, the point buried after context (the point belongs in the first few words), zero personality, thread fatigue from posting a thread every day, stacked CTAs.

### Removal rules for social

1. Say the Y part as one plain claim. Drop the straw man.
2. Cut the closing question, or ask something specific only a real reader can answer.
3. Break triplets and one-sentence-per-line rhythm. Group related sentences even if it looks less symmetrical.
4. Replace the em dash with a comma, period, or colon.
5. Add a concrete detail a model cannot invent: a number you lived, a name, a date, a strong opinion, a mistake with a cost.
6. Hook with specificity, not formula: a bold claim anchored to a concrete number, name, or timeframe, with the payoff delivered in the post.
7. Mix formats: standalone posts, replies, occasional threads. Do not farm one format daily.
8. One CTA at most, and only if the post earned it.
9. Clean is not enough. A post can pass every tell check and still be hollow. The fix is substance first, varnish second.

## 4. Code

Sources: Stop AI Slop 22-pattern catalog (dev.to); emil-unslop-code skill summary; deslop skill (Claude Skills); deslopper repo.

Framing that recurs: nobody flags AI code for one bad line. The accumulation is the watermark. A comment narrating every statement, a try-catch around code that cannot throw, a fallback to an empty array, a helper that already exists two files over. It compiles and passes tests and still costs: buried intent, hidden failures, doubled surface for the next reader. Models over-defend, over-comment, and over-scaffold because that makes a snippet survive in isolation. Inside a codebase it is slop. Default fix is deletion, not rewriting.

Two tests first:
- Does this need to exist? If a feature, abstraction, flag, or line is not required, delete it. Cleaning code that should not exist is wasted work.
- Portability test: if a function, comment, or sentence could move unchanged into an unrelated project, it carries no information about this one. Generic names and initialize-the-service comments fail this test.

### Comment tells

- Narrated comments restating the next line: increment the counter, loop through each item, return the result.
- Comments talking to the reviewer about the diff: updated to use the new API, removed the old implementation, now handles null, NEW, Fixed.
- Stale or lying comments describing behavior the code no longer has.
- Docstrings and parameter docs on simple functions where the file has none.

Rule: keep a comment only if it states something the code cannot. A constraint, a unit, a tradeoff, the bug it works around. Delete the rest. Match the surrounding file's comment density.

### Defense and error-handling tells

- Try-catch theater around code that cannot throw, or broad except that swallows the error.
- Silent fallbacks: empty array, zero, null, or a default that turns bad input into a quiet wrong answer.
- Defensive bloat: null checks where the value is guaranteed, type guards for internal trusted callers, validation of already-validated data, triple null checks.
- Missing trust-boundary checks in the other direction: no authorization on a new endpoint, validation only on the client. That is slop too, of the under-defended kind.
- Retries ignoring Retry-After, no timeouts, no rate-limit handling, non-idempotent retries, race conditions.

Rule: when removing a catch or fallback forces a choice on bad input, choose the loud failure. A throw or a failed build beats a quiet wrong answer. Keep validation and authorization at trust boundaries, error handling that prevents data loss, and load-bearing domain rules. Judge against the codebase: if no similar code has try-catch, the new one is probably slop. If the codebase handles errors everywhere, do not strip it all at once.

### Type and naming tells

- Casts to any, as unknown as Type chains, ts-ignore, non-null assertions used to bypass type errors instead of fixing them.
- Generic naming: data, result, process, handle, manager, helper, utils, enhanced, V2, legacy alias kept for backwards compatibility nobody asked for.
- Verbose names that repeat the type or the file path.

Rule: fix the type properly. Name things after the domain: invoice lines, not data. Rename before you abstract.

### Structure tells

- Speculative abstraction: one-implementation interfaces, single-product factories, one-call wrappers, config knobs for hypothetical futures.
- Reinvented standard library, and duplicate helpers that already exist elsewhere in the repo.
- God functions and shotgun diffs. Architecture and layer violations.
- Dead code, dead scaffolding, unused imports, commented-out code, debug logs and console.log left in, TODOs with no owner.
- Formatting noise: reformatting unrelated modules, drive-by changes outside the task.
- Import style violations, such as inline imports where the file imports at top.
- Performance slop: N+1 queries, unbounded result sets.
- Hallucinated APIs and packages. The Stop AI Slop catalog cites a USENIX Security 2025 study of 2.23 million AI samples finding 19.7 percent referenced a package that does not exist, with invented names recurring across runs. Verify every new dependency exists and is the right one before it lands.
- Secrets in code or logs.
- Plausible but wrong logic: off-by-one, inverted conditions, wrong boundaries, skipped edge cases. It looks thorough. That is the failure mode.

### Test slop

- Assertions that cannot fail. Tautological tests.
- Tests that mirror the bug they were written from.
- Skipped tests left behind. Failing assertions edited to make the suite green.
- False success reporting: claiming tests passed on a run that errored.

Rule: a test that cannot fail is worse than no test because the suite is now lying. Never edit an assertion to pass without proving the new expected value from the spec. Report test results from the actual run output.

### Commit and PR prose slop

- Past-tense commit subjects where the repo uses imperative, or the reverse. Match the repo.
- Tool footers and generated-by lines.
- Diff checklists restating every file changed.
- Warm-up openers and buzzwords in PR descriptions: seamless, robust, leverage, at scale, deep dive, here's the thing, it's worth noting.
- Setup-then-reveal contrasts, nobody-tells-you hype, colon drama, encore paragraphs that repeat the summary.

Rule: PR text states why, what changed in behavior, and how it was verified. Nothing that could move unchanged into another repo's PR.

### Code removal workflow

1. Scan the diff in order: comments, defense, types, naming, structure, logging, tests, scope.
2. Delete first. Rewrite only where behavior must survive.
3. Match the room: mirror the codebase's comment density, naming, and error-handling idiom. Slop is relative to the file it lands in.
4. Check consistency before removing: does the pattern appear repeatedly in the diff, is it inconsistent with the original file, is it fixing a real bug. Remove only what clearly does not fit local convention.
5. Never add an abstraction, dependency, or config knob in the same pass that removes one.
6. Self-review blindness is real: the agent that wrote the bug is the worst reviewer of it. Get an independent pass, and add an eval or fixture set if the cleanup claim needs to be checkable. A checker that invents problems on clean code is worse than one that misses a few.

## 5. One-page gate

Run before anything ships. Any single hit is a prompt to look. A cluster is a rewrite.

Writing and content:
- [ ] First sentence is the claim or answer, not a scene-setter
- [ ] Last sentence is substantive, not a summary or offer to help
- [ ] Zero stock-vocabulary clusters; plain verbs; is/are restored
- [ ] No negative parallelism unless the contrast is real and named
- [ ] No forced triads; natural count used
- [ ] Transitions only where logic needs one
- [ ] Em dashes at house budget or zero; no bold-label bullet machine
- [ ] Sentence and paragraph lengths vary; no three same-length sentences in a row
- [ ] Every attribution names a source; every statistic links to an opened original
- [ ] At least one detail only the author could supply; swap test fails to swap
- [ ] No chatbot residue, placeholders, fake citations, or tracking parameters
- [ ] Read aloud without flinching

Social:
- [ ] No stock opener, mic-drop line, or engagement-bait ending
- [ ] No retired thread formula stack; point in the first few words
- [ ] Emoji and hashtags at human density, not as structure
- [ ] One specific detail or opinion a model could not invent
- [ ] One CTA at most

Code:
- [ ] Every new abstraction, flag, and line needs to exist
- [ ] Comments state what code cannot, or are deleted
- [ ] No swallowed errors or silent fallbacks; bad input fails loudly
- [ ] No any-casts or ignores papering over type errors
- [ ] Names carry domain meaning; no data / process / handle generics
- [ ] No dead code, debug logs, unused imports, or drive-by reformatting
- [ ] New dependencies verified to exist; trust boundaries checked
- [ ] Tests can fail; results reported from the actual run
- [ ] Diff matches the surrounding codebase's style

## Sources

Writing and prose:
- https://slopmonkey.app/signs-of-ai-writing
- https://dev.skillslap.com/skill/atapifire/anti-ai-slop
- https://www.skillopedia.ai/skills/deslopify
- https://skills.cat/skills/umararshad4/honey-stack/unslop
- https://skillmd.com/skills/gabrielmoreira/de-slopify
- https://github.com/cedi/dotfiles/blob/HEAD/.claude/rules/anti-ai-slop.md
- https://github.com/walidboulanouar/anti-ai-slop/blob/HEAD/skill/SKILL.md
- https://github.com/chemark/audit-ai-writing/blob/HEAD/references/signs-of-ai-writing.md
- https://github.com/tjvjk/humanizer/blob/HEAD/references/wikipedia_signs_of_ai_writing.md
- https://indexdraft.com/blog/signs-of-ai-writing
- https://www.rewritica.com/blog/signs-of-ai-writing
- http://paperkit.io/public/blog/signs-of-ai-writing
- https://github.com/solanabr/writer-style-skill/blob/HEAD/skills/writer-style/evolution/research/deslop-2026-08.md

Content and marketing:
- https://www.yieveberlins.com/blogs/what-ai-slop-is-and-how-teams-avoid-it/
- https://seooutsourcing.com/anti-slop-checklist-for-brand-safe-ai-assisted-publishing/
- https://seanchioco.pages.dev/blog/ai-slop-marketing-content-that-doesnt-read-like-ai/
- https://mavek.ai/blog/no-ai-slop/
- https://www.gtmskills.com/skill/linkedin-abm-ad-design/anti-slop

Social:
- https://laredac.ai/en/tools/linkedin-ai-detector
- https://voicemoat.com/blog/viral-twitter-thread-2026
- https://www.useaiwriter.com/articles/ai-twitter-post-writing-guide-2026

Code:
- https://dev.to/kirankunapuli/the-22-patterns-of-ai-code-slop-and-how-to-delete-13de
- https://skillagent.dev/skill/jenilutfifauzi/emil-unslop-code
- https://claudeskills.club/skills/deslop-by-sontek
- https://github.com/ivorpad/deslopper

Source grading note: the strongest backbone is the Wikipedia Signs of AI writing field guide, reached here through secondary summaries and mirrors rather than the Wikipedia page itself. The rest is practitioner checklists, agent-skill catalogs, and vendor tool pages. They agree closely on the tell list, which is the useful signal. Individual statistics and platform-penalty claims are attributed to their source in the text and were not independently verified in this pass.
