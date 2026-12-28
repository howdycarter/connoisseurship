# Writing: removing AI slop

Sentence and paragraph level: vocabulary, cadence, structure, and formatting tells in prose. Claims, proof, and publishing gates live in [content](content.md). Interface labels live in [ux](ux.md). Dialogue lives in [games](games.md). PR and commit prose lives in [code](code.md).

See also: [content](content.md), [ux](ux.md), [code](code.md), [brand](brand.md) for voice. Index and the four tests: [../SKILL.md](../SKILL.md).

## Prose tells and removal rules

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

Source grading note: the strongest backbone is the Wikipedia Signs of AI writing field guide, reached here through secondary summaries and mirrors rather than the Wikipedia page itself. The rest is practitioner checklists, agent-skill catalogs, and vendor tool pages. They agree closely on the tell list, which is the useful signal. Individual statistics and platform-penalty claims are attributed to their source in the text and were not independently verified in this pass.


## Chapter checklist

- [ ] First sentence is the claim or answer, last sentence is substantive
- [ ] No stock-vocabulary cluster. Plain verbs. Is and are restored
- [ ] No negative parallelism unless the contrast is real and named
- [ ] Natural count used, no forced triads
- [ ] Transitions only where the logic needs one
- [ ] Zero em dash characters. No bold-label bullet machine
- [ ] Sentence and paragraph lengths vary. No three same-length sentences in a row
- [ ] Every attribution names a source. Every statistic links to an opened original
- [ ] One detail only the author could supply. Swap test fails to swap
- [ ] No chatbot residue, placeholders, fake citations, or tracking parameters
- [ ] Read aloud without flinching. Register matches the venue
