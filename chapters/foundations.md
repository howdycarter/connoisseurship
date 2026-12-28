# Foundations: the canon under the anti-slop rules

Connoisseurship is trained taste. It is not a mood, a palette, or a preference for whatever shipped this quarter. It is the ability to look at a screen, a page, a chart, or a flow and name which established principle it honors or breaks, and why.

The anti-slop rules in this library are not new. Almost every one of them is a restatement of work published between 1912 and 2020 by people who studied how humans perceive, decide, remember, and act. AI slop reads as slop largely because unguided generation averages the surface of good design while violating the principles underneath it: equal-weight cards break hierarchy, fake controls break signifiers, twelve KPI tiles break Miller and Tufte at once, and a gradient hero breaks Rams before it breaks taste.

This chapter is the reference shelf. Each source is paraphrased, never quoted at length. Each principle is mapped to the anti-slop rule it grounds and to the test that catches its violation: swap, deletion, specificity, cluster, or squint, as defined in [../SKILL.md](../SKILL.md). When a rule in another chapter feels arbitrary, the reason is probably here. When a new default appears and no chapter names it yet, check it against this canon first. If it breaks a principle that has held for fifty years, it is slop regardless of how current it looks.

How to use this chapter:

1. Before building, pick the two or three principles the work will be judged by. A dashboard answers to Tufte and Miller. A checkout answers to Norman, Krug, and Fitts. A landing page answers to Rams, Gestalt, and Refactoring UI.
2. During review, name the principle, not the vibe. "The primary action has no signifier and competes with four equals" is actionable. "It feels generic" is not.
3. After building, run the mapped test for each principle you claimed. A principle you cannot test is decoration.

## 1. Nielsen: the 10 usability heuristics

Jakob Nielsen published the heuristics in 1994, drawing on factor analysis of usability problems, and they remain the standard checklist of Nielsen Norman Group. They also appear in the tradition of his book *Usability Engineering* (1993). They were written for evaluating interfaces, which makes them a natural audit tool for generated ones: a model produces the happy path and skips exactly the states these heuristics demand.

| Heuristic (paraphrased) | Anti-slop rule | Test |
| --- | --- | --- |
| 1. Visibility of system status. The interface keeps the user informed about what is happening, promptly. | Every action shows its result: saved, sending, failed, queued. No silent submits, no spinner with no label, no badge that is always on. Status that never changes is decoration. | Specificity: name the state change and where the user reads it. |
| 2. Match between system and the real world. Speak the user's language, in a natural order, with familiar concepts. | Labels name the user's job and objects, not the schema, the stack, or the brief. "Send application" over "Submit." No server-state talk in strings. | Swap: if the label fits any product unchanged, it names a category, not this user's world. |
| 3. User control and freedom. People make mistakes; provide a clearly marked exit, undo, and redo. | Every destructive or AI-generated change is reversible: undo, cancel, back, edit after save. A flow with no exit is a funnel, and funnels read as generated. | Deletion: remove the happy path assumption and walk the mistake. If there is no way back, the design is unfinished. |
| 4. Consistency and standards. The same word, action, or element means the same thing everywhere; follow platform conventions. | One name per concept, one style per action rank, conventions kept where they reduce friction. Novelty is spent only where the product actually differs. | Cluster: count the ways the same action is styled or named on one screen. More than one is a finding. |
| 5. Error prevention. Design so the error cannot happen, or confirm before it costs. | Constrain inputs, set sane defaults, disable what cannot be used with a reason, confirm the irreversible. Prevention beats a beautiful error message. | Deletion: delete the error message. If the error is still easy to make, fix the design, not the copy. |
| 6. Recognition rather than recall. Make objects, actions, and options visible so memory is not load-bearing. | Show the choices, the recent items, the current filter, the price in the button. Do not make the user remember a code, a name, or a previous screen to proceed. | Squint: at 50 percent zoom, can a newcomer see what can be done here without remembering anything? |
| 7. Flexibility and efficiency of use. Shortcuts for experts, invisible to novices. | Keyboard paths, bulk actions, saved views, and defaults that learn. But a shortcut is added after the plain path works, never instead of it. | Specificity: name the expert task and the seconds saved. If you cannot, the shortcut is feature filler. |
| 8. Aesthetic and minimalist design. Every extra unit of information competes with the relevant ones and dilutes them. | This is the heuristic form of the whole library. Delete until each remaining element has a named job. Minimalism here means relevance, not emptiness. | Deletion: cut each element in turn. Whatever survives removal without loss was competing, not contributing. |
| 9. Help users recognize, diagnose, and recover from errors. Plain language, precise problem, constructive fix. | Errors sit inline, say what happened and how to fix it, and preserve typed input. A vanishing toast over a cleared form is the canonical generated tell. | Specificity: the message must name the field, the problem, and the fix. "Something went wrong" fails all three. |
| 10. Help and documentation. Best if none is needed; if provided, make it searchable, task-focused, and concrete. | Help answers the task in front of the user, in steps, with real values. A generic FAQ wall that restates the marketing page is content slop wearing a support costume. | Swap: paste the help text into a competitor's product. If it still reads true, it helps nobody here. |

## 2. Norman: The Design of Everyday Things

Don Norman, *The Design of Everyday Things* (first published 1988 as *The Psychology of Everyday Things*; revised and expanded edition 2013). Norman's subject is why well-made things confuse people, and his answer is that the fault is in the design, not the user. Generated interfaces repeat the exact failures he catalogued in doors and stoves, at higher speed and with better typography.

- **Affordances.** An affordance is a possible action between a person and an object: a chair affords sitting, a button affords pressing. In interfaces most affordances are perceived, not physical, which is why the next concept matters more. Anti-slop rule: if it looks pressable, it must press; if it presses, it must look pressable. Decorative pills, fake toggles, and cards that look clickable but are not are affordance lies. Test: cluster. Count elements that promise an action they do not perform. One is a bug; three is a generated screen.
- **Signifiers.** A signifier is the perceivable signal that communicates where and how to act: a handle, a label, an underline, a chevron. Norman's later work stresses signifiers over affordances for screens, because the signal is what the user actually reads. Anti-slop rule: every action carries a visible signifier in the product's own language, and no signifier is spent on a non-action. A sparkle icon is not a signifier for "AI wrote this, review it." A pulsing dot on an always-true state signifies nothing. Test: squint. Blur the screen and point to where you would act first. If the eye lands on decoration, signifiers are misallocated.
- **Feedback.** Every action needs a prompt, informative response that confirms what happened and what state the system is now in. Anti-slop rule: no silent success, no silent failure, no feedback that arrives after the user has already repeated the action. Feedback also has a budget: a confetti burst for a settings save is feedback as decoration. Test: specificity. For each action, name the feedback, its timing, and the state it confirms. Vague answers mean missing feedback.
- **Mapping.** Mapping is the relationship between controls and their effects. Good mapping borrows spatial or cultural logic: the control sits near, above, or in the same order as the thing it affects. Anti-slop rule: actions sit next to the data they act on; controls are ordered like their outcomes; a slider's direction matches the quantity it changes. A toolbar detached from its table, or settings ordered alphabetically instead of by the task, is mapping debt. Test: deletion. Remove the labels. If position and order alone no longer explain the controls, mapping was never designed, only labeled over.
- **Constraints.** Constraints limit what can be done, and used well they make wrong actions impossible and right actions obvious. Norman distinguishes physical, cultural, semantic, and logical constraints. Anti-slop rule: prefer a constrained control over an open field plus validation. Date pickers over date text, segmented choices over free text, disabled states with reasons over error messages. Every validation error that a constraint could have prevented is a design debt. Test: specificity. List the errors the form can produce. Each one needs a reason it was not constrained away.
- **Conceptual models.** Users build a mental model of how a system works from its visible structure, and they act on that model whether or not it matches the implementation. Anti-slop rule: the interface must teach one coherent model and then honor it everywhere. If "workspace," "project," and "board" drift into synonyms across screens, or an AI feature behaves like search on one page and like an author on another, the model breaks and trust follows. Test: swap. Describe the product's model in two sentences without using its marketing words. If the description fits any competitor, the model was never designed, only inherited from the average.

Norman also names the two gulfs every interface must bridge: the gulf of execution (figuring out how to act) and the gulf of evaluation (figuring out what happened). Slop widens both at once: unclear signifiers on the way in, silent or decorative feedback on the way out. The five-minute test in [ux](ux.md) is a gulf check.

## 3. Krug: Don't Make Me Think

Steve Krug, *Don't Make Me Think* (2000; third edition 2014). Krug's argument is that people do not read pages, they scan them, satisfice, and muddle through, and that usability work is mostly removing the small question marks that accumulate in a user's head. It is the most practical book on this shelf and the one generated pages violate most cheerfully, because generated pages are written to be read by their author.

| Krug's point (paraphrased) | Anti-slop rule | Test |
| --- | --- | --- |
| The first law: a page should be self-evident, obvious at a glance. If it cannot be self-evident, it should at least be self-explanatory. | The first screen answers what this is, who it is for, and what to do next, without a scroll, a hover, or a paragraph of setup. Setup paragraphs are where generated copy hides the absence of a claim. | Squint: five seconds at 50 percent zoom, then state the offer and the next action. Hesitation is the finding. |
| People scan; they do not read. They pick the first reasonable option, not the best one. | Hierarchy, headings, and the primary action are designed for scanning: one accent action, descriptive headings, lists that carry real distinctions. Twelve equal cards assume a reader who does not exist. | Cluster: count elements competing at the same visual weight. Scanning fails when everything shouts at one volume. |
| Get rid of half the words, then get rid of half of what is left. Happy talk and instructions are the usual surplus. | Delete the welcome paragraph, the throat-clearing subhead, the instruction that repeats the button. Copy that explains the interface instead of being the interface is filler. | Deletion: cut half the words on the screen. If the task still completes, cut again. |
| Conventions are your friends. Where things are and how they work should match what users already know, unless you have a strong reason and can carry the cost. | Familiar nav, familiar checkout, familiar icon meanings. Novelty budget goes to the product's real difference. A reinvented scrollbar or menu is slop with ambition. | Swap: if the novel element could be pasted into an unrelated product as a style choice, it is not a product decision. |
| Navigation should answer where am I, where can I go, and where have I been; every page needs a name and a sense of place. | Page titles match the link that led there, current location is marked, breadcrumbs or their equivalent exist where depth does. Generated apps routinely ship screens with no name and no way back. | Specificity: from any screen, name where you are and the one action that returns you. If either needs memory, navigation failed. |
| Usability testing with a few users, early and often, beats debating opinions. | Show the work to a real person or at least a fresh reviewer before polishing. The generator saying "looks great" is not a test. Budget for the first output to contain the full suite of defaults. | Specificity: name the last human who tried the flow cold, and what they stumbled on. No name, no test. |

## 4. Tufte: data-ink and chartjunk

Edward R. Tufte, *The Visual Display of Quantitative Information* (1983), *Envisioning Information* (1990), *Visual Explanations* (1997), and *Beautiful Evidence* (2006). Tufte's work is about graphical integrity: a display should tell the truth about the data, at high resolution, with no ink wasted on anything else. Generated dashboards violate him in both directions at once, decorating thin data and flattening rich data into tiles.

| Tufte's principle (paraphrased) | Anti-slop rule | Test |
| --- | --- | --- |
| Data-ink ratio: maximize the share of ink that represents data; erase ink that does not, then erase again. | Every border, gridline, shadow, gradient, and icon on a chart must encode or clarify a value. Card chrome around a number is ink spent on furniture. | Deletion: strip decoration from the chart until removing one more thing removes information. Ship the version before that point. |
| Chartjunk: decoration that does not carry data, including moire vibration, heavy grids, and pictorial embellishment, actively harms reading. | No 3D bars, no gradient fills under lines for mood, no icon-per-datapoint, no background image behind a graph. If the chart still works in grayscale line art, the color was junk. | Deletion: render the chart without color and effects. If nothing is lost, the effects were the product being sold, not the data. |
| Lie factor: the size of an effect shown in the graphic should match the size of the effect in the data. Truncated axes and area-scaled icons break this. | Axes start where honesty requires, areas scale with values, and a doubled number never draws as a quadrupled shape. A chart that flatters the metric is fake proof with axes. | Specificity: state the data ratio and the drawn ratio for the largest comparison. They must match. |
| Data density and small multiples: show many numbers in little space, and repeat a small chart design across categories so comparison is effortless. | Prefer a dense, well-labeled table or small multiples over twelve sparse tiles each holding one number and an arrow. Density done well is respect for the reader. | Cluster: count tiles that hold one number each. Past three, the layout is padding, not ranking. |
| Sparklines and integrated annotation: small, word-sized graphics and labels placed at the data remove the need for legends and lookup. | Put the number, its trend, and its context (versus last week, versus target) in one glanceable unit. Annotate the event that caused the spike on the chart, not in a footnote. | Squint: at a glance, can you say which metric moved, which way, and why? If not, annotation is missing and decoration is present. |
| Show the data, and show variation, not just averages. Averages hide the distribution where the story usually lives. | A lead metric carries its spread, its comparison period, and its source. A single unsourced average with a green arrow is the dashboard form of an invented statistic. | Specificity: name the n, the period, and the comparison for every number on the screen, or label it unpublished. |

## 5. Rams: ten principles for good design

Dieter Rams, head of design at Braun from 1961 to 1995, formulated his ten principles in the late 1970s and refined them over the following decades; they are collected in *Less but Better* (1995, with later editions). Rams is the shelf's conscience. His principles are the ones slop violates at the level of intent, before any pixel is placed, because generation optimizes for looking finished rather than for being honest, durable, or quiet.

| Rams principle (paraphrased) | Anti-slop rule | Test |
| --- | --- | --- |
| 1. Innovative. Good design develops with technology and never copies for its own sake. | Innovation means a capability the user could not have before, not a new arrangement of the same cards. If the novelty is only visual, it is fashion, and fashion dates fastest. | Swap: remove the visual novelty. If no capability remains, there was no innovation. |
| 2. Useful. A product is bought to be used; it must satisfy functional and psychological criteria and be understandable. | The first screen does the job or starts it. A hero that describes usefulness instead of demonstrating it has the order backwards. | Specificity: name the task completed in the first screen, by whom, in how long. |
| 3. Aesthetic. Beauty is part of usefulness because products are used daily and affect wellbeing. | Aesthetic here means resolved: consistent spacing, type, and color decisions held across the whole surface. One polished hero above an unresolved product is a rendering, not design. | Cluster: count unresolved details (orphan spacing, off-ramp type sizes, stray colors) in one view. Three or more means the system, not the screen, needs work. |
| 4. Understandable. Good design clarifies structure and can make a product talk. | Structure is visible: what groups with what, what is primary, what state things are in. If understanding requires the tour, the structure failed. | Squint: at 50 percent zoom the grouping and the primary action should still read. |
| 5. Unobtrusive. Products are tools; design should be neutral and restrained, leaving room for the user. | The interface does not perform. No gradient text, no glow, no motion that exists to be noticed. Restraint is what lets the user's content be the loudest thing on the page. | Deletion: remove the most noticeable decorative element. If the page improves, it was obtruding. Repeat. |
| 6. Honest. Good design does not manipulate with promises it cannot keep. | No fake proof, no invented numbers, no countdown that resets, no "AI-powered" where a form field would do. Honesty is a design property, not a legal review step. | Specificity: every claim traces to a source that was opened. Untraceable claims are dishonest by construction. |
| 7. Long-lasting. Good design avoids fashion and therefore never looks antiquated. | Choose type, color, and layout from the subject, not the season. The purple gradient and the glass card will date the work to the year the model learned them. | Swap: could this screen be dated to a trend year by a stranger? If yes, it borrowed fashion instead of deriving form. |
| 8. Thorough down to the last detail. Nothing arbitrary; care and accuracy are respect for the user. | States, edges, empty views, long names, error paths, and focus order are designed, not defaulted. Thoroughness is where generated work is thinnest, because the average has no edges. | Cluster: walk the unhappy paths and count defaulted states. Each one is a detail nobody chose. |
| 9. Environmentally friendly. Design conserves resources and minimizes pollution, physical and visual. | In software: performance budgets, small payloads, no autoplaying media, no dark patterns burning attention. Visual pollution is a real cost charged to the user. | Specificity: name the page weight, the heaviest asset, and what it earns. Unnamed costs are unexamined. |
| 10. As little design as possible. Less, but better: concentrate on the essential and do not burden with non-essentials. | This is the deletion test stated as a philosophy. The goal is not emptiness; it is that everything present is essential and everything essential is present. | Deletion: the full pass. Cut until cutting hurts, then restore the last thing. |

## 6. Gestalt: how perception groups

Gestalt psychology begins with Max Wertheimer's work on apparent motion (1912) and his laws of perceptual organization (1923), developed by Kurt Koffka in *Principles of Gestalt Psychology* (1935) and Wolfgang Köhler. The core claim: perception organizes parts into wholes by predictable rules, and the whole is read before the details. Interfaces are perceived, not decoded, so these laws are load-bearing whether the designer knows them or not. Generated layouts break them constantly because the model places elements; it does not perceive the grouping it created.

| Gestalt law (paraphrased) | Anti-slop rule | Test |
| --- | --- | --- |
| Proximity: elements near each other are perceived as a group. | Spacing is the grouping system. Related items sit closer than unrelated ones, and the gap between groups is visibly larger than the gap within. Uniform padding everywhere groups nothing, which is why generated forms read as one undifferentiated stack. | Squint: blurred, the groups should still be countable. If the screen reads as one mass or as confetti, proximity failed. |
| Similarity: elements that look alike are perceived as related or equivalent. | Same style means same rank and same kind of action. Two equal buttons claim equal importance; a link styled as a button claims button weight. Style is a promise about category. | Cluster: count distinct styles used for the same kind of element, and identical styles used for different kinds. Both directions are findings. |
| Continuity: the eye follows smooth lines and aligned edges. | Align to a grid and let alignment carry structure instead of borders and boxes. A card around everything is continuity surrendered to chrome. | Deletion: remove borders and backgrounds. If the structure survives on alignment and spacing alone, the boxes were junk. |
| Closure: perception completes incomplete shapes into wholes. | You may imply structure with partial cues: a cut-off row signals scroll, a partial card signals a carousel. But closure spent on decoration (abstract blobs, broken circles) signals nothing. | Specificity: name what each implied shape tells the user. No answer, no shape. |
| Figure-ground: perception separates foreground objects from background, and ambiguity flips the reading. | One clear figure per view: the primary action, the lead metric, the headline. Low-contrast text over imagery and glass panels over busy gradients create figure-ground fights the user must referee. | Squint: the figure should win instantly at 50 percent zoom. If background competes, darken, simplify, or remove it. |
| Common fate: elements that move together are perceived as a group. | Motion groups or it decorates. Animate things that belong together, together; stagger nothing that is not a sequence. Scroll-triggered fade-ups on every block group the whole page into one meaningless unit. | Deletion: disable motion. If grouping and hierarchy survive, motion was decoration. If they collapse, motion was carrying structure it should not carry alone. |
| Prägnanz: perception prefers the simplest, most regular organization available. | The simplest reading wins, so design the simplest reading to be the correct one. If a screen can be misread as simpler than it is (four equal options, one big number), it will be. | Swap: describe the screen's simplest reading in one sentence. If that sentence is wrong about the product, redesign until it is right. |

## 7. Fitts, Hick, Miller: three laws of capacity

Three mid-century results that bound what a person can point at, choose between, and hold in mind. They are quantitative, which makes them unusually good slop detectors: violations can be measured, not argued.

- **Fitts's law** (Paul Fitts, 1954). The time to move to a target grows with distance and shrinks with target size. Anti-slop rule: primary actions are large and near the point of decision; destructive actions are small, distant, or both; touch targets meet platform minimums (see WCAG and platform guidance below). A tiny text link carrying the main conversion, marooned in a corner, fails physics before it fails taste. Test: specificity. Measure the primary target's size and its distance from where the decision is made. Numbers, not impressions.
- **Hick's law** (William Edmund Hick, 1952; Ray Hyman, 1953). Decision time grows with the number and complexity of choices, roughly logarithmically. Anti-slop rule: rank choices instead of multiplying them. One primary action, a few visible secondaries, the rest behind progressive disclosure. A nav with eleven equal items, a pricing page with five plans, and a settings screen with forty toggles all tax the same budget. Note the honest limit: Hick's law is about choice among comparable options, not a license to hide everything. Test: cluster. Count equal-weight choices in one view. Past about five, ranking has been refused and the user is doing it instead.
- **Miller's law** (George A. Miller, 1956, "The Magical Number Seven, Plus or Minus Two"). Working memory holds roughly seven chunks, and chunking, not raw count, is the operative idea. The common misuse is capping menus at seven items; the real lesson is to group information into meaningful chunks with labels. Anti-slop rule: group fields, metrics, and steps into named chunks a person can hold; a twelve-field form is four chunks of three with headings, or it is a memory test. Dashboards obey the same bound: three lead metrics with context beat twelve tiles. Test: squint, then count chunks. If a blurred view shows more than about seven groups competing, chunk or cut.

Together: Fitts sizes the action, Hick counts the choices, Miller chunks the information. A screen that violates all three (small primary button, nine equal options, twelve ungrouped fields) is not a style problem. It is unchosen.

## 8. WCAG: accessibility as a floor, not a feature

The Web Content Accessibility Guidelines are maintained by the W3C: WCAG 2.0 (2008), 2.1 (2018), and 2.2 (2023). They organize requirements under four principles: perceivable, operable, understandable, and robust. Accessibility failures are a reliable slop signal because generation optimizes for the screenshot, and the screenshot has no keyboard, no screen reader, no low vision, and no tremor.

| WCAG area (paraphrased) | Anti-slop rule | Test |
| --- | --- | --- |
| Perceivable: text contrast at least 4.5 to 1 for body text (3 to 1 for large text and essential graphics), information not carried by color alone, text alternatives for images that carry meaning. | Light gray body text, gradient text, and status shown by color only are tells. If it cannot be read in bright light by older eyes, it was styled, not designed. | Specificity: report the measured contrast ratio of body text and the primary action. "Looks fine" is not a ratio. |
| Operable: everything works by keyboard, focus is visible, targets are large enough (WCAG 2.2 sets a 24 by 24 CSS pixel minimum at AA, with platform guidance higher), no keyboard traps, motion can be reduced. | A hover-only menu, an invisible focus ring removed for aesthetics, and a 16-pixel icon button are generated defaults. Focus styling is design, not browser residue. | Deletion: put the mouse away and complete the primary task by keyboard. Every dead end is a finding with a name. |
| Understandable: language is identified, navigation and identification are consistent, errors are identified in text with suggestions where known, and input is not changed unexpectedly on focus or entry. | Consistent labels (Nielsen 4 again), error text that names the fix, and no form that submits or reformats while the user is still typing. | Swap: the same component in two places must carry the same label and behavior. If it drifted, consistency was never encoded. |
| Robust: markup uses native semantics so assistive technology can parse name, role, and value; status messages are programmatically announced. | A div with a click handler is not a button, whatever it looks like. Semantic HTML is the signifier layer for non-visual users, and skipping it is the code form of a fake affordance. | Specificity: name the role and accessible name of the primary action as a screen reader announces it. If you cannot, neither can it. |

The anti-slop point is not compliance theater. A page that passes contrast, keyboard, focus, and semantics has had decisions made about real humans in real conditions. A page that fails them was made for a screenshot. That difference is most of what this library means by slop.

## 9. Platform conventions: Material Design and Apple HIG

Google's Material Design (introduced 2014; Material 3 in 2021) and Apple's Human Interface Guidelines (first published 1987 for the Macintosh; now covering iOS, macOS, and the rest) are the two dominant convention systems. Their value to this library is not their visual style, which changes, but their role as shared expectations: millions of users arrive pre-trained on where back lives, what a toggle means, how sheets dismiss, and how large a touch target is.

| Convention principle (paraphrased) | Anti-slop rule | Test |
| --- | --- | --- |
| Follow the platform's navigation model: back behavior, tab placement, modal dismissal, and gestures match what the OS taught. | Do not invent navigation to look branded. A custom back gesture or a tab bar that behaves like a menu spends the user's training for nothing. | Swap: hand the flow to a user of the platform with no instructions. Every place they guess wrong is a convention you broke. |
| Use standard components before custom ones; customize within the system, not against it. | A hand-rolled dropdown, date picker, or toggle must beat the native one on a named axis or be deleted. Custom controls are where states, keyboard support, and accessibility go to die. | Specificity: name what the custom component does that the platform component cannot. No named gain, no custom component. |
| Touch targets and spacing follow platform minimums: about 48 density-independent pixels on Material, 44 points on Apple platforms. | Small targets are a Fitts and WCAG failure wearing a dense aesthetic. Density is a decision (see [ux](ux.md)); sub-minimum targets are not density, they are error. | Specificity: measure the smallest interactive target on the screen. Below the platform minimum fails without discussion. |
| Typography and color use the platform's semantic roles: headline, body, label; primary, surface, error. Roles, not raw values, carry meaning across modes including dark mode. | Hardcoded hex values and one-off font sizes break in dark mode, large text, and every future screen. Tokens with roles are how decisions survive generation. | Cluster: count raw values that bypass the token system in one view. Each bypass is a decision that will not propagate. |
| Motion explains spatial relationships: where a view came from, where it went. It is brief and interruptible. | Motion that does not explain origin or destination is decoration with a duration. Respect reduced-motion settings; the setting is a user instruction, not a suggestion. | Deletion: disable animation. If nothing about orientation is lost, the motion was performing, not informing. |

Conventions are the opposite of slop in one specific way: they are chosen, tested, and shared. Borrowing a convention is a decision. Averaging ten products into a layout that matches no convention is the default this library exists to remove.

## 10. Refactoring UI: hierarchy by construction

Adam Wathan and Steve Schoger, *Refactoring UI* (2018). A practitioner book about making interfaces look designed by applying concrete, checkable moves rather than talent. It is the most directly usable source on this shelf for generated work, because its rules are stated as operations a reviewer can verify in a screenshot.

| Refactoring UI move (paraphrased) | Anti-slop rule | Test |
| --- | --- | --- |
| Start with too much white space, then remove. Spacing comes from a constrained scale, not eyeballed per element. | Uniform tight padding is a generated tell. Generous, scaled spacing is what makes grouping (Gestalt proximity) readable. | Squint: groups and hierarchy should read from spacing alone before any border is noticed. |
| Hierarchy is built from size, weight, and color together; de-emphasize secondary content instead of only emphasizing primary. Gray text on colored backgrounds should be a tint of the background hue, not pure gray. | When everything is bold, nothing is. Demote metadata, timestamps, and secondary actions in weight and color so the primary wins without shouting. | Squint: at 50 percent zoom, rank the top three elements by eye. If the ranking surprises you, hierarchy was not built. |
| Limit choices with systems: a type scale, a spacing scale, a color palette with defined shades. Fewer, pre-decided options beat infinite freedom. | Encode the scales as tokens before generating. A screen using nine font sizes and fourteen grays was not designed; it was sampled. | Cluster: count distinct font sizes, spacing values, and grays in one view. Past the scale, each extra is unchosen. |
| Shadows and elevation convey layering; use them sparingly and consistently, with light-source logic. Borders are often better replaced by spacing, background contrast, or a shadow. | A shadow on every card, plus a border, plus a radius, is three systems saying the same thing. Pick the one that carries the layering and delete the others. | Deletion: remove shadows, then borders. Keep whichever removal actually loses structure; delete the rest permanently. |
| Design in grayscale first; add color for meaning and accent, not to rescue hierarchy. Color palettes need more shades than expected, defined in advance. | If the layout needs the gradient to read, the layout does not read. One accent, spent on the primary action and the anomaly, beats a rainbow of equal emphasis. | Deletion: view in grayscale. Hierarchy, grouping, and the primary action must survive. |
| Icons and imagery must match the text they sit with in size and weight; avoid scaling icons up until they look crude, and do not use icons as decoration where text is clearer. | An icon beside every bullet, at mismatched weights, is filler with a stroke. Icons earn their place by aiding scanning, not by filling the card. | Deletion: remove the icons. If scanning is unchanged, they were decoration. |
| Empty states are a feature: design them as a first win with a clear action, not an afterthought. | "Nothing here yet" over a void is the generated default. The empty state is where a new user decides whether the product works. | Specificity: the empty state names the first action and what success looks like, in one sentence and one button. |

## 11. Laws of UX: the named effects

Jon Yablonski, *Laws of UX* (2020), expanding the lawsofux.com collection (2018). The book gathers psychological principles with design implications. Several entries restate sources already covered here (Fitts, Hick, Miller, Gestalt proximity, Prägnanz), which is itself the lesson: the canon converges. The entries below add what the earlier sections do not already carry.

| Law (paraphrased) | Anti-slop rule | Test |
| --- | --- | --- |
| Jakob's Law: users spend most of their time on other sites, so they expect yours to work like the ones they know. (Named for Jakob Nielsen.) | Convention is a feature. Spend novelty only where the product differs; everywhere else, match the mental model users bring. See platform conventions above. | Swap: if a familiar pattern was reinvented without a named gain, restore the familiar pattern. |
| Tesler's Law: every system has irreducible complexity; the question is who bears it, the system or the user. | Absorb complexity in defaults, inference, and sensible presets. A form that asks for what the system already knows has billed the user for the system's laziness. | Deletion: for each field, ask whether the system could know or default it. Each yes is a field to remove. |
| Postel's Law: be liberal in what you accept, conservative in what you send. (From Jon Postel's robustness principle for network protocols, 1980.) | Accept the phone number in any format, the date typed three ways, the pasted value with spaces. Validate the meaning, not the formatting, and never punish the user for the system's rigidity. | Specificity: list the input formats rejected by each field. Each rejection needs a reason a human would accept. |
| Peak-End Rule: people judge an experience by its most intense moment and its end, not by its average. (From Daniel Kahneman's research program.) | Design the peak (the first win, the result) and the end (confirmation, receipt, what happens next) deliberately. A flow that fades into a generic success toast wastes the two moments that will be remembered. | Specificity: name the peak moment and the final screen's message. If either is a default, it was not designed. |
| Aesthetic-Usability Effect: attractive interfaces are perceived as easier to use, and users tolerate minor problems in them. | Polish buys patience, which is a reason to finish the design and a warning not to mistake tolerance for usability. Beauty over broken states is the slop pattern this effect enables. | Deletion: strip the visual polish mentally and walk the unhappy paths. If the flow only works while pretty, it does not work. |
| Doherty Threshold: productivity rises when system response stays under about 400 milliseconds, keeping user and system in pace. (Walter Doherty and Ahrvind Thadani, IBM, 1982.) | Respond instantly even when completion takes longer: optimistic state, skeletons that match layout, progress with meaning. A frozen button after a click reads as broken, however good the backend is. | Specificity: measure time from action to first visible response on the primary flow. Over the threshold needs a designed interim state. |
| Serial Position Effect: people remember the first and last items in a series best. | Put the most important options first and last in menus, lists, and pricing tiers; bury nothing critical in the middle. Generated lists are usually ordered by creation, not importance. | Cluster: check the middle items of every list for anything the user cannot afford to miss. |
| Von Restorff Effect: the item that differs from its peers is the one remembered. | One element per view may be the different one: the primary action, the anomaly, the recommended plan. When five things are highlighted, the effect cancels and nothing is remembered. | Squint: exactly one element should win the first glance. Count the winners; more than one is the finding. |
| Zeigarnik Effect: unfinished tasks are remembered better than finished ones; visible progress invites completion. | Show progress honestly: steps completed, profile strength, what remains and why it matters. Fake progress (a bar that starts at 80 percent) is manipulation and reads as such. | Specificity: the progress shown must be computable from real state. If the number cannot be derived, delete it. |
| Goal-Gradient Effect: effort increases as people approach a goal; visible nearness motivates. | Break long flows into steps with a visible end, and make the final steps feel shorter. An endless form with no horizon is where generated onboarding goes to die. | Specificity: from any step, the user can state how many steps remain. If not, the horizon is missing. |
| Occam's Razor: among competing explanations or designs, prefer the one with fewest assumptions. | The simpler flow, the fewer concepts, the smaller model. Every added concept (a currency, a badge, a tier) must pay rent in user value. | Deletion: remove one concept from the product surface. If the job still completes, the concept was rent-free. |

## Synthesis: one table for review

When reviewing generated work, run down this table. Each row is a principle, the tell that betrays it, and the test that settles it.

| Principle | Slop tell | Test |
| --- | --- | --- |
| Nielsen 8, minimalist design | Elements with no named job | Deletion |
| Norman, signifiers | Clickable-looking non-actions; icon-only AI actions | Squint, cluster |
| Norman, feedback | Silent submit; vanishing toast; cleared form | Specificity |
| Norman, conceptual model | Synonym drift; model fits any competitor | Swap |
| Krug, self-evident page | Setup paragraph; unclear next action | Squint |
| Krug, half the words | Happy talk; instructions repeating buttons | Deletion |
| Tufte, data-ink | Card chrome and gradients around one number | Deletion |
| Tufte, graphical integrity | Truncated axis; unsourced average with green arrow | Specificity |
| Rams 5 and 10, unobtrusive, as little as possible | Gradient text, glow, motion to be noticed | Deletion |
| Rams 6, honest | Fake proof; invented numbers; reset countdown | Specificity |
| Gestalt proximity and similarity | Uniform padding; equal buttons; style drift | Squint, cluster |
| Fitts | Small, distant primary action | Specificity (measure) |
| Hick | Nine equal choices; eleven-item nav | Cluster |
| Miller | Twelve ungrouped fields or tiles | Squint, then count chunks |
| WCAG perceivable and operable | Gray text; color-only status; no focus ring | Specificity (ratio), keyboard walk |
| Platform conventions | Invented navigation; custom controls with no gain | Swap, specificity |
| Refactoring UI systems | Nine font sizes; fourteen grays; shadow plus border plus radius | Cluster, deletion |
| Jakob's Law | Reinvented familiar pattern | Swap |
| Tesler's Law | Asking for what the system knows | Deletion |
| Von Restorff | Five highlighted elements, none remembered | Squint |
| Doherty Threshold | Frozen button; spinner with no state | Specificity (measure) |

## Practicing connoisseurship

Taste is a training outcome. The canon above is the curriculum; these habits are the practice.

1. **Name the principle in critique.** Every review comment cites a source from this chapter or admits it is a preference. "Breaks proximity, groups read as one stack (Gestalt)" travels. "Feels off" does not. Preferences are allowed; they just may not wear the uniform of principles.
2. **Study resolved work, not feeds.** Feeds reward novelty and screenshot polish, which is the aesthetic-usability trap at industry scale. Study products that have survived contact with users for years, and study them at the level of states and edges, not heroes. Longevity is Rams 7 applied to your reference shelf.
3. **Keep a reference file of decisions, not images.** For each admired screen, record the principle it demonstrates and the tradeoff it accepted. An image folder teaches surfaces. A decision log teaches judgment, and judgment is what transfers to the next problem.
4. **Re-derive before you borrow.** When a pattern looks right, state which principle makes it right in this context. If the principle does not apply here, the pattern is borrowed fashion. This is the swap test turned inward.
5. **Measure what the canon makes measurable.** Contrast ratios, target sizes, response times, choice counts, chunk counts, data-ink. Connoisseurship includes numbers. A reviewer who only opines will be out-argued by a generator that only flatters.
6. **Delete in public.** Show the before and after of a deletion pass with the principle named for each cut. Teams learn taste faster from witnessed removals than from style guides, because the cost of each element becomes visible.

## Chapter checklist

- [ ] The two or three governing principles for this work are named before building, from this chapter
- [ ] Nielsen: status visible, language is the user's, exits exist, errors prevented or recoverable with input preserved
- [ ] Norman: signifiers honest, feedback prompt and specific, mapping spatial, constraints preferred over validation, one conceptual model held everywhere
- [ ] Krug: first screen self-evident, words halved twice, conventions kept unless a named gain pays for novelty
- [ ] Tufte: data-ink high, no chartjunk, drawn ratios match data ratios, numbers carry n, period, and comparison
- [ ] Rams: honest claims, unobtrusive surface, thorough states and edges, as little design as possible
- [ ] Gestalt: proximity groups, similarity ranks, one figure wins, motion groups or is removed
- [ ] Fitts, Hick, Miller: primary target large and near, choices ranked, information chunked and labeled
- [ ] WCAG: contrast measured, keyboard path walked, focus visible, semantics native, status announced
- [ ] Platform: navigation and components follow Material or HIG unless a named gain justifies custom
- [ ] Refactoring UI: spacing, type, and color from constrained scales; hierarchy survives grayscale; empty states designed
- [ ] Laws of UX: complexity borne by the system, peak and end designed, one Von Restorff winner, response under the Doherty threshold or interim state designed
- [ ] Every principle claimed was checked with its mapped test: swap, deletion, specificity, cluster, or squint

## Sources

Paraphrased throughout; consult the originals for the full arguments.

- Wertheimer, Max. Laws of perceptual organization, 1923 (apparent motion work, 1912).
- Koffka, Kurt. *Principles of Gestalt Psychology*, 1935.
- Hick, William Edmund. "On the rate of gain of information," 1952. Hyman, Ray, 1953.
- Fitts, Paul. "The information capacity of the human motor system," 1954.
- Miller, George A. "The Magical Number Seven, Plus or Minus Two," *Psychological Review*, 1956.
- Postel, Jon. Robustness principle, RFC 761, 1980.
- Doherty, Walter J., and Thadani, Ahrvind J. Response time and productivity research, IBM, 1982.
- Tufte, Edward R. *The Visual Display of Quantitative Information*, 1983. *Envisioning Information*, 1990. *Visual Explanations*, 1997. *Beautiful Evidence*, 2006.
- Apple. *Human Interface Guidelines*, first published 1987, continuously revised.
- Norman, Don. *The Design of Everyday Things*, 1988; revised and expanded edition, 2013.
- Nielsen, Jakob. *Usability Engineering*, 1993. "10 Usability Heuristics for User Interface Design," Nielsen Norman Group, 1994.
- Rams, Dieter. Ten principles for good design, formulated late 1970s; *Less but Better*, 1995.
- Krug, Steve. *Don't Make Me Think*, 2000; third edition, 2014.
- W3C. *Web Content Accessibility Guidelines* 2.0, 2008; 2.1, 2018; 2.2, 2023.
- Google. Material Design, 2014; Material 3, 2021.
- Wathan, Adam, and Schoger, Steve. *Refactoring UI*, 2018.
- Yablonski, Jon. lawsofux.com, 2018; *Laws of UX*, O'Reilly, 2020.
