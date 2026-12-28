# UI: removing AI slop

Interface construction: components, icons, imagery, states, dashboards, and landing composition. Visual tokens and type and color rules live in [design](design.md) and are not repeated here. Whether the flow works lives in [ux](ux.md). What the page claims lives in [content](content.md) and [brand](brand.md).

See also: [design](design.md), [ux](ux.md), [content](content.md), [brand](brand.md). Index and the four tests: [../SKILL.md](../SKILL.md).

## Components, icons, imagery, states

Tells:
- Emoji as icons (bolt = speed, rocket = growth, lock = security, sparkle = AI) in gradient rounded squares, emoji before every heading/menu item/sidebar entry. Model-generated SVGs; mixed icon sizes/stroke weights (16px vs 24px); generic package/checklist glyphs.
- Abstract 3D blobs/orbs, painted AI hero (soft landscape, glowing figure), flat SaaS characters with round heads high-fiving/launching rockets, generated people with too-smooth skin as team/testimonials, stock photo that could be any company, floating dashboard mockup in space, CSS-drawn browser around a non-browser app, same screenshot reused three times, friendly robot mascot for any AI startup.
- Component-demo composition: variant sprawl (many button/card/input styles), each screen generated alone with no tokens, inconsistent components, happy-path only.
- Missing states: no empty/loading/error/permission states, "Nothing here yet" + 12-field form, "Something went wrong" red toast that vanishes in 3s, form clears all fields on error, no focus states, filters that reset to a blank panel.

Removal rules:
- One established icon set (Lucide, Heroicons, Phosphor, Tabler, Hugeicons), consistent size/stroke, used sparingly only where an icon clarifies. No emoji iconography, no generated icons.
- Show the real product in the first screen, where it lives, cropped to the view that proves the claim; different capture or crop per section. Real users/team photos or no illustration. Palette/type derived from the subject's world (e.g. nautical charts for a harbour tool) beats generic SaaS.
- Limit variants: one button, one card, one input style. Tokens and components reused everywhere so the next generated screen starts from decisions, not model defaults.
- Design unhappy paths with equal care: empty state = first win in one sentence + one button + sample-data path + 3 fields with sensible defaults; inline errors next to the field in plain language with the fix, typed input preserved, progress saved; loading skeletons; permission states. Progressive disclosure over showing table + form + export at once.
- One primary action per screen; secondary action demoted to quiet text link. Keep conventions that reduce friction (nav, pricing link, section order where familiar), craft focuses effort where you stand out.


## Dashboards

Tells:
- Wall of KPI tiles: 12 identical cards, each number + percentage + sparkline, none ranked; hero-metric template (big number + label + trend) as default; every number same size/weight; colored status dots on rows with no status; side-tab colored border on cards.
- Sparkline with no scale/axis/baseline (decoration implying volatility); gauge/speedometer spending huge pixels on one number vs one threshold; donut with number in middle (ring is decoration); percentage change with no base ("+340%" from 5 to 22); truncated y-axis on additive measures, dual axes implying causation, 3D/pie charts with >3 slices, color as only encoding, spurious precision (revenue to the cent), inconsistent number formatting/units/delta pills, wrong-color deltas (red when churn fell is good).
- Generic SaaS admin skeleton wearing domain vocabulary: 4-up icon-chip KPI row, two-column breakdown panel, bar widget, table + quick-links; swap the nouns and it fits any competitor. Everything visible at once; no date-range/saved views; search dead-ends; failed fetch rendering as all-zero stats.

Removal rules:
- Answer one question first: what needs attention today? Three lead metrics with context vs last week/target; rest in a table. Headline figure larger, supporting figures not. Only anomaly gets strong color; actions next to the data they act on.
- Show absolute alongside percentage, always. Give sparklines a reference point or drop them. Bullet chart instead of gauge; just the number instead of donut ring. Additive measures start at zero; indexed series or stacked panels instead of dual axes.
- Annotate data into narrative (event markers, causal footnotes, sorted honest bars) rather than decorating it. Consistent formatting: commas, units, arrows, delta direction semantics.
- Domain-drawn specifics (severity vocabulary, conditional escalation) over generic glyphs/chrome repeated 8-11 times. Filters that empty the view say what was filtered out and offer a way back. Error/loading/empty states must not masquerade as zero data.


## Landing pages

Tells (canonical stack):
- Pill badge "New: AI-powered insights" / sparkle "Introducing…", centered gradient headline, grey subline, two equal buttons, glowing screenshot frame or no product at all, "Trusted by" logo strip, three/six same-size feature cards, testimonial carousel, middle-tier pricing, centered slogan closing CTA band, four-column footer.
- No product in first screen (in one measured sample, 31 of 73 Mac/iOS app sites; painted AI hero on 13 of 154 X designs, none of those 13 showed a product; >4-card feature grid on 27 of 73, sample: 73 app sites + 154 X landing designs, author-measured, treat as directional).
- Two buttons fighting (nav Buy + hero Buy + secondary platform button). Dark page + one neon accent by default. Invented stats/social proof. Same screenshot repeated. Closing band repeating nav/hero CTA.

Removal rules:
- First screen: real product at work + one specific claim + one accent button (price in it if paid) + plain facts line. Proof next to the action, not in a distant logo strip.
- Show mechanism instead of feature grid: settings pane that proves "private," tabbed demo of real UI with features beside it, one feature explained deeply + one limit admitted.
- Vary feature-section structure; plain headings that say the thing instead of eyebrow + generic heading.
- End on FAQ or price, not a slogan band. Light and calm unless the app itself is dark.
- Five-minute test: (1) real app in first screen? (2) headline competitor-proof? (3) exactly one accent button per screen? (4) every number sourced? (5) anything a designer would remove, remove it. Failing two reads as slop.
- Note prevalence context from one cited scan: 1,590 Show HN landing pages scored against 16 AI patterns (April 2026, via Foundey): 22% triggered 4+, 32% triggered 2-3. Sameness, not ugliness, is the cost.


## Chapter checklist

- [ ] Real product visible in the first screen, cropped to prove the claim
- [ ] One icon set, one size and stroke system, no emoji iconography
- [ ] Variant count limited: one button, one card, one input style, tokens reused
- [ ] Empty, loading, error, and permission states designed, input preserved on error
- [ ] One primary action per screen, secondary demoted to a quiet link
- [ ] Dashboard answers what needs attention today. Three lead metrics, rest in a table
- [ ] Absolute numbers beside percentages. No decorative sparklines, gauges, or donut rings
- [ ] Landing five-minute test passed. Failing two reads as slop
- [ ] Every number sourced. No invented stats, quotes, logos, or headshots
- [ ] Mobile stack order designed, primary CTA reachable without scrolling
