# Design: removing AI slop

Visual system decisions: typography, color, layout, surfaces, and motion. This chapter is the primary home for rules that the UI and UX skills both carried. Component construction lives in [ui](ui.md). Task flow lives in [ux](ux.md). Identity and proof live in [brand](brand.md).

See also: [ui](ui.md), [ux](ux.md), [brand](brand.md), [games](games.md) for game art direction. Index and the four tests: [../SKILL.md](../SKILL.md).

## Core diagnosis

When comparing rendered sites, use the [screenshot grader](../docs/VISUAL.md). Review opening screens and complete pages at both widths. Check the closest pairs with logos covered and record which design decision would make the two businesses easier to tell apart.

- Slop is not "made with AI." It is design where no one made a decision, so each choice falls to the statistical average of training data. Anthropic calls this distributional convergence: unguided models sample safe, inoffensive choices that dominate the web. The canonical result is Inter, a purple gradient on white, and little or generic motion.
- One tell proves nothing. Clusters prove it: five defaults on one page (indigo button + eyebrow labels + identical cards + emoji headings + pulsing badge + hype copy) means nobody chose.
- Four root causes recur across sources: no hierarchy (everything same weight), no specificity (generic copy/visuals, no numbers/names), no restraint (gradient + glass + neon + emoji + 3D + animation at once), no opinion (could belong to any company).
- Removal alone is not enough. Deleting purple while staying generic still reads as slop. Commit to a specific direction derived from the subject, audience, and real content, then encode it in tokens / a DESIGN.md spec before generating code.
- Swap test: cover the logo, insert a competitor's. If nothing breaks, nothing was designed for this company. Squint test: at 50% zoom, hierarchy should still be obvious.


## Typography

Tells:
- One sans for every job: Inter / Roboto / Arial / Open Sans / system-ui / Geist as headline, body, buttons, labels, footer, chosen by reflex. Hierarchy then relies only on getting bigger and bolder.
- Extra-bold (700/800), tightly tracked, viewport-sized headlines that shout in screenshots.
- Gradient-filled word(s) in the headline, or one word dressed up in italic serif / different color / gradient. Decoration doing hierarchy's job.
- Eyebrow/kicker over every heading: tiny tracked ALL-CAPS (often monospace, brand-colored) like FEATURES / HOW IT WORKS, or `01 // OVERVIEW` over a heading that already says Overview. Numbered 01/02/03 on things that are not a sequence.
- Monospace labels on non-code products as lazy "technical" signaling; template punctuation: middle-dot meta lines, spaced em-dash labels, arrow on every link/button.
- No scale: ad-hoc sizes (15/17/19/23/26px), random text-xl vs text-2xl, identical sizes across levels. Weight soup (300-800 on one screen) or everything font-medium/semibold with no real contrast.
- Title Case On Every Button And Heading. Centered multi-line paragraphs and cards. Lines 100-120 characters wide. Straight quotes, unconsidered numerals, no hanging punctuation, forced line breaks / orphan-word headlines, text-balance on everything.
- Small pill-shaped photo crops inserted between headline words.

Removal rules:
- Choose type on purpose and be able to say why. Pair a characterful display face with a calm body face with real contrast (sources suggest e.g. Fraunces, Instrument Serif, Newsreader, Bricolage Grotesque, Playfair Display for display; DM Sans, Source Serif 4, IBM Plex, Satoshi, Geist for body, pick for voice, not from a new default list; banning Inter often just yields Space Grotesk).
- Note the nuance: Inter kept deliberately for body text in a product UI is a choice, not slop. Inter as the unexamined hero/headline face on marketing surfaces is the tell.
- Define a ramp (e.g. 14/16/20/28/40, or 6-7 sizes each with a job) and use nothing in between. Body ~16px/1.6, measure 45-75ch (60-75 for marketing), max-width on the text not the section.
- Two weights for text (regular + semibold) in most marketing sections; keep <400 away from small text. Or use deliberate extreme contrast (100/200 vs 800/900, 3x size jumps) if that is the committed direction, not timid 400/600 everywhere.
- Solid heading color. Sentence case for headings/buttons. Left-align anything over two lines; center only short headings/single sentences. Heading leads, delete the eyebrow unless it genuinely aids wayfinding in long docs. Monospace only for actual code/data.
- Headlines tight (~5-9 words), wrap naturally, no manual breaks creating orphans.


## Color

Tells:
- Purple-to-blue / indigo-to-violet gradient everywhere: hero, buttons, icons, text, backgrounds, often all at once. Canonical values: Tailwind indigo-500 #6366f1, violet-500 #8b5cf6, violet ~#7C3AED, #667eea to #764ba2. Traceable to Tailwind UI's old bg-indigo-500 default, which Tailwind's creator publicly apologized for.
- Blurred aurora/glow blobs (violet one corner, blue the other), glowing orbs, neon cyan/violet/lime shadows on near-black, cyan-on-dark "AI dashboard" look.
- Dark mode by default for products with no reason to be dark: near-black slate-900 #0f172a with faint purple tint, low-contrast grey text (slate-400/gray-500) on dark that fails accessibility.
- Untouched framework palette: indigo-500 buttons, slate-900 pages, gray-500 text, emerald-400 accents, raw Tailwind status colors, default blue focus ring. Pure #000/#fff throughout. Grey text on colored backgrounds (dirty, low contrast).
- Accent used everywhere (every button/icon/border/highlight) so nothing is highlighted; or timid evenly-distributed palette (five pastels, equal weight, no anchor); or a different rainbow color per feature-card icon tile.
- No relationship to brand: ask why this color, no answer.

Removal rules:
- Name the palette in one sentence (background, ink, muted secondary, one accent). 4-6 named colors with roles as CSS variables/tokens before building.
- One deliberate accent, used sparingly: CTAs, links, one highlight per section; audit target accent ≤3 times above the fold. Meaningful colors only for state (error/warning/success). Dominant color + sharp accent beats even distribution.
- Flat brand color by default. Earn a gradient only when it describes something real (light on a surface); if used, keep within-hue/analogous, low spread, not indigo-to-violet on a white hero.
- Tint neutrals toward the brand hue instead of dead neutral grey; build a ramp for the accent. Secondary text on color: same hue at different lightness, or black/white at lower opacity.
- High-contrast body text (near-black on light, slate-200+ on dark), verify WCAG AA. Dark is a decision matched to audience (dev tools yes; most B2B/health/finance/consumer often no), not a default. On dark, separate surfaces with lighter greys, neutral shadows, no colored halo.
- Color gets roles: one for action, one for danger, one for success, neutrals for the rest.


## Layout

Tells:
- The predictable template, structure first and content poured in: announcement pill, centered hero, two buttons (filled + ghost, equal weight), greyed logo row, three feature cards, testimonial carousel, pricing with middle tier highlighted, gradient CTA band, four-column footer with newsletter.
- Everything centered and symmetric on one axis; min-h-screen flex-center on every section; perfectly balanced grids implying placeholder content; no strong edge, no reading direction.
- Sections all alike: centered heading + subline + card grid, repeated. Same gap everywhere (16px between heading and text and between sections) so grouping disappears. Perfect 8px spacing everywhere with no rhythm.
- Bento grid for everything, tile sizes driven by grid shape not importance. Edge-to-edge navbar, sign-in/settings/table stretched full width to fill space.
- Mobile as desktop stacked: CTA buried below screens of filler, stack order undesigned, missing mobile menu.

Removal rules:
- Content decides structure. Write the real headline/claim/number first; specific words force specific layouts. Break canonical section order; vary section form by job (one big sentence, a table, a live example, a dense list, side-by-side with screenshot).
- Asymmetry with intent: strong left edge, off-center focal point, split hero, overlap/diagonal/grid-breaking where it serves hierarchy, generous negative space or controlled density, pick a density target and hold it.
- Spacing scale with more space between groups than within them. Whitespace as structure, earned not uniform.
- Bento only when items genuinely differ in size/importance; otherwise honest list/table. Give each element the width it needs; the screen does not have to be filled.
- Design mobile stack order; primary CTA visible without scrolling on a phone.


## Cards, surfaces, shape

Tells:
- Cards in threes (or six): identical size, same icon tile, same title length, two-line description, centered icon + centered text. Icon + heading + short text repeated 3-6 times.
- Everything wrapped in a card; cards inside cards inside cards; shadcn-default card (rounded-xl border shadow-sm) reused for every purpose; one-side thick colored border (side-tab accent) on every card.
- One radius for everything (all 12/16px, rounded-2xl, or uniform 8px) across buttons/cards/inputs/images/modals with no nesting logic. Pill CTAs (rounded-full) by reflex.
- Glassmorphism by default: translucent cards, 1px white border, backdrop blur over blobs/nothing. Big soft shadow (shadow-lg/2xl) on every surface, identical shadows, borders around every box plus shadows (muddy), over-boxed border-heavy layouts.
- Dotted-grid / mesh-blob / aurora / spotlight backgrounds; cream #faf8f4 default background (see second wave below).

Removal rules:
- Cards only for genuinely separate objects; plain sections, spacing, type size, and subtle background shifts group the rest. Integrated over boxed: let elements live on the canvas.
- Vary card count, size, and weight by importance; make the most important feature bigger, cut weak ones, show the feature working (real screen, example, number) instead of icon + generality.
- One deliberate radius + elevation system by role (e.g. 6px controls / 12px cards; tight for dense controls, larger for containers; or committed sharp 0px, or pill buttons + square cards as a documented signature). Slop is the unchosen default, not the documented decision.
- Elevation means height: define page/card/menu/dialog levels, shadow only what genuinely floats. Pick a lane: hairline borders or soft shadows, not both everywhere. Glass only for what really floats over content (menu, toolbar, tab bar).
- Left-align card text. No rainbow icon tiles.


## Motion

Tells:
- Two extremes: nothing moves (menus/accordions/tabs/dialogs snap, buttons don't react, no hover/focus/pressed/disabled states) or everything moves the same way.
- Fade-up-everything: every heading/card/image/section opacity 0 + translateY(16-20px), 500-600ms ease-out, triggered at ~30% viewport, sometimes re-running on every scroll. Hover lift/scale on every card (hover:scale-105 blurs text, overlaps neighbors).
- transition-all / transition: all on everything (animates width/border/shadow, trails, performance cost). Same 150-300ms default curve on button and hero alike.
- Endless loops: pulsing glow dots/badges, floating blobs, animated gradients, marquee without pause, parallax plus fade-up plus hover lift plus blobs together.
- Bounce/overshoot springs on buttons, menus, notices, forms. Reduced-motion ignored. Page-load cinematic where below-fold content already animated before it is seen.

Removal rules:
- Every animation has exactly one job: feedback, orientation, focus, or progress. If you cannot name it, delete it. One motion concept per page; one or two prominent moving places (hero, result of an action), calm sections between.
- Values: feedback 100-200ms, small state changes 200-300ms, entrances 300-500ms (NN/g range 100-500ms); >600ms without narrative purpose feels sluggish. Ease-out entering (e.g. cubic-bezier(0.22,1,0.36,1)), ease-in leaving, ease-in-out traveling, linear only for progress/marquee. Define duration/easing tokens once.
- Animate only transform and opacity. Never transition-all.
- Scroll reveal per group, once only, 8-24px travel, stagger members 40-80ms, heading first or already present. Not every section reveals; a standing text block is a resting point. Direction should mean something, not everything from below.
- No hover scaling on cards/buttons; change color/background/border instead. No endless loops unless the brief's signature is ambient motion. Menus/accordions/tabs/dialogs always get a transition explaining origin/destination.
- Respect prefers-reduced-motion: distance becomes crossfade, loops stop, content visible immediately; don't kill all state feedback.
- Audit: click every state, slow-play in DevTools Animations panel, count moving places on one scroll, check paint flashing, emulate reduced motion. Disable animations: page must still work and look good.


## Second-wave / tasteful slop (the over-correction)

Banning wave one produced wave two, now itself a statistical average:
- Warm cream/paper background (~#F4F1EA / #FBF9F5 / #faf8f4) + high-contrast editorial serif (Fraunces/Playfair) + terracotta/clay/sage accent (~#D97757) + JetBrains Mono labels + double-slash headings.
- Near-black page + one acid-green/vermilion accent.
- Broadsheet layout: hairline rules, square corners, dense newspaper columns.
- Identical rounded cards with same soft rgba(0,0,0,.1) shadow (the SaaS card kit persisting under new colors).

Rule: swapping one default for another fixes nothing. Any of these is fine if derived from the brief/subject and documented; it is slop when it is the next reflex. Check output for the next default after banning the first.

## Sources

- Michael Damoah, How to Spot AI Slop in Design, https://mikol.design/blog/how-to-spot-ai-slop-in-design/
- PromptPlay, AI Slop Website: How to Spot an AI-Designed Site (citing Anthropic guidance and birep's LLM UI Smells gist), https://promptplay.io/guides/ai-slop-website
- Bina, Slop guide, https://binauniverse.com/design/library
- Agent Design, The Anti-Slop Design Checklist for Vibe Coders, http://agent-design.com/blog/anti-slop-design-checklist
- Gold Master Kit, How to unslop your landing page, https://goldmasterkit.com/unslop-landing-page/
- 21st, How to make a website not look AI generated, https://21st.dev/blog/website-not-look-ai-generated
- Foundey, AI Slop vs Craft: 6 Side by Side SaaS Redesigns, https://foundey.com/blog/ai-slop-vs-craft-redesigns
- Systra Tools, Motion Without the AI Look, https://systra.tools/guides/motion-without-the-ai-look
- Sailop, Motion Slop: How Fade-In-Up Became the text-gray-600 of Animation, https://sailop.com/blog/motion-slop-fade-in-up-scroll-animation-2026
- Thanor, Animated website AI, specified not prompted, https://thanor.ai/blog/animated-website-ai
- Tech Arion, Why AI Websites Look the Same and How to Fix It, https://techarion.com/blog/why-ai-websites-look-the-same-how-to-make-claude-design-better
- 925Studios, AI Slop Fonts and Gradients, https://www.925studios.co/blog/ai-slop-design-tells
- UI Antipatterns skill (dashboard clichés, chart misleads), https://skillmd.com/skills/lukehle/ui-antipatterns
- deslop-ui skill, https://skills.lc/KyaniteLabs/tastecheck/kyanitelabs-tastecheck-skills-deslop-ui-skill-md
- anti-slop-design skill, https://github.com/zakirkun/blossom-terminal/blob/HEAD/.agent/skills/anti-slop-design/SKILL.md
- no-ai-slop skill, https://raw.githubusercontent.com/claudiusararu/unslop-ui-skill/main/.claude/skills/no-ai-slop/SKILL.md
- Anti-AI Slop Guide (consolidated skills), https://jc-aiwiki.pages.dev/claude-ai/anti-ai-slop-guide
- anti-ai-slop skill, https://github.com/krirox/anti-ai-slop-skills/blob/HEAD/SKILL.md
- design-for-ai, AI Design Tells, https://github.com/ryanthedev/design-for-ai/blob/HEAD/references/visual/ai-tells.md
- Landing page designer skill (copy/design slop lists), https://mcpfield.com/en/skills/landing-page-designer-jmsktm
- Medium, Beyond "Make it Beautiful": Anti-Slop Framework, https://moelkholy1995.medium.com/beyond-make-it-beautiful-the-anti-slop-framework-for-ai-frontend-craftsmanship-c99bbee6c994
- Anthropic frontend-design guidance as mirrored/summarized, https://github.com/byteflare-co/anthropic-engineering-ja/blob/HEAD/articles/claude_en/22_improving-frontend-design-through-skills.md


## Chapter checklist

- [ ] Typefaces named, with a reason each. Display and body contrast on purpose
- [ ] Type ramp defined, 6 to 7 sizes with jobs, nothing in between
- [ ] Palette named in one sentence: background, ink, muted secondary, one accent
- [ ] Accent at most 3 times above the fold. Flat color unless a gradient is earned
- [ ] Layout follows content. Section forms vary by job. Strong reading edge
- [ ] Cards only for separate objects. One radius and elevation system, by role
- [ ] Every animation names its one job, or it is deleted. No transition-all
- [ ] Reduced motion respected. Page works and looks good with animation disabled
- [ ] Squint test: hierarchy obvious at 50 percent zoom
- [ ] Second-wave check: the fix is not the next default in new colors
- [ ] Cluster count under three unchosen defaults per view
