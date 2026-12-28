# Games: removing AI slop

Games end to end: art, HUD, levels, dialogue, quests, icons, store page, and trailer. Rules G01 to G84, each a tell plus a removal rule, with source grades. General visual rules live in [design](design.md). Player-facing copy tells live in [writing](writing.md). Store claims follow [content](content.md) and [brand](brand.md).

See also: [design](design.md), [ui](ui.md), [ux](ux.md), [writing](writing.md), [brand](brand.md). Index and the four tests: [../SKILL.md](../SKILL.md).

Compiled 2026-12-27 (America/Chicago) from public web sources. Paraphrased throughout, no long quotes. A `site:x.com` search for AI-slop game art returned no indexed results in that run, so no X posts are cited and no post counts are claimed. A tell alone does not prove AI use. Clusters of unedited defaults are the signal.

Source grades: [platform] store or platform rule or disclosure page, [dev] developer or studio blog or checklist, [research] peer-reviewed or preprint, [guide] secondary guide, treat specific claims as reported, not verified. Verify current store disclosure form text before filing, G66.

The four tests from [../SKILL.md](../SKILL.md) in game form: swap the title and capsule with a genre neighbor, delete any system, screen, or quest whose job you cannot name, name the specific mechanic, place, and consequence, and count defaults per screen. Game-only checks: greybox loop test G33, downscale test G10 and G83, blind speaker test G36, glance test G57, fresh-eyes 30-minute play G82.
## Sources

- S1 [dev] Jest, Generic AI-Coded Design (2026-12-23), https://about.jest.com/blog/generic-ai-coded-design/
- S2 [dev] friend-slop-dev slop-check skill, GitHub, https://github.com/thereuben/friend-slop-dev/blob/HEAD/.claude/skills/slop-check/SKILL.md
- S3 [guide] 3DAI, How to spot vibe coded games, https://3dai.in/guides/ai-game-player-backlash
- S4 [guide] AI Game Bootcamp, AI Art Without the Slop, https://www.aigamebootcamp.com/guides/ai-art-without-the-slop
- S5 [dev] StraySpark, AI Slop in Game Development, https://www.strayspark.studio/blog/ai-slop-game-development-using-ai-responsibly
- S6 [guide] Promptima, AI prompts for game dialogue/NPC writing, https://promptima.com/blog/game-npc-dialogue-ai-prompts-guide
- S7 [guide] PlayForge, Consistent AI Game Icons at Scale, https://chuangyouweilai.games/news/consistent-ai-game-icons-at-scale-hsxxq
- S8 [guide] PlayForge, A Style Contract for AI Game Icons, https://chuangyouweilai.games/news/style-contract-ai-game-icons-locking-sxh3q
- S9 [guide] VibeStack Weekly, AI tools for game marketing/trailers/Steam pages, https://www.vibestackweekly.com/ai-tools-for-game-marketing-and-trailers/
- S10 [dev] Karios, AI Slop in Game Development: shovelware, https://www.karios.gr/archives/4307
- S11 [guide] PCGame, How to filter AI games on Steam, https://www.pcgame.com/steam-ai-filter
- S12 [guide] The Solo Toolbox, Steam AI filter / spot AI games, https://thesolotoolbox.com/spot-ai-generated-games-steam/
- S13 [guide] Blazium, How to disclose generative AI in a store page, http://blazium.games/blog/how-to-label-ai-use-in-your-game-listing
- S14 [platform] itch.io, Generative AI Disclosure tagging, https://itch.io/t/4309690/generative-ai-disclosure-tagging?before=43
- S15 [dev] Wayline, Procedural Generation: infinite content, zero fun, https://www.wayline.io/blog/procedural-generation-infinite-content-zero-fun
- S16 [guide] EZToolset, Why open-world games feel repetitive, https://eztoolset.com/why-open-world-games-start-feeling-repetitive-and-the-design-choices-that-fix-them/
- S17 [guide] SentenceToGame, Why your AI-made game feels broken, https://sentencetogame.com/why-ai-generated-game-feels-broken
- S18 [dev] AssetMonkey, Why AI-made games sound like AI slop, https://assetmonkey.ai/blog/ai-game-sound-effects
- S19 [research] Bazzaz & Cooper, Player Perceptions of Generative AI in Games (Steam reviews), https://arxiv.org/pdf/2608.11539.pdf
- S20 [dev] Manuel Sanchez, AI disclosures in indie games, https://www.manuelsanchezdev.com/blog/ai-disclosure-indie-games-slop
- S21 [guide] Game In Public, What Steam's AI label tells you, https://gameinpublic.com/blog/steam-ai-label-what-it-tells-you


## 1. Art / key art / characters (12 rules)

- G01. Tell: glossy, smooth, dramatically lit, centered subject with no style
  brief; every asset converges on the same polished default. Removal: lock a
  style bible first (palette, shape language, rendering recipe, lighting side)
  and attach one approved reference image to every generation; never use
  earlier AI output as the reference or the look drifts. [S4][S2]
- G02. Tell: clashing styles in one game (painterly cover, pixel sprites,
  photographic background; mixed flat/toon/PBR). Removal: one rendering recipe
  throughout; audit adjacent assets for mismatched texel density and style;
  rework or cut the outlier, do not ship the mix. [S3][S2]
- G03. Tell: same character changes face/outfit between portrait, sprite, and
  upgrade screen. Removal: character sheet with locked proportions, palette,
  and costume details; check every appearance side by side at real size. [S4][S1]
- G04. Tell: anatomy errors (extra/merged fingers, wrong joints, mismatched
  eyes), melted hands. Removal: zoom-check hands, eyes, joints on every hero
  asset; paint over or regenerate; never ship at a size that hides it in a
  thumbnail but shows it in game. [S1][S4][S19]
- G05. Tell: gibberish signage, book covers, labels that read as lettering only
  from far away. Removal: no generated text in final art; set real type with a
  licensed font over a clean plate. [S1][S5]
- G06. Tell: orange-teal grade, golden-hour rim light, floating embers/sparkles/
  god rays with no light source on every image. Removal: name the light source
  and direction in the bible; delete particles that motivate nothing; vary
  time of day deliberately. [S1]
- G07. Tell: airbrushed plastic finish, dense filigree/ornament that connects
  to nothing on zoom; detail everywhere so nothing is important. Removal:
  reserve detail for focal points; simplify background texture; test that the
  player/object separates from the background at gameplay size. [S1][S4]
- G08. Tell: borrowed famous-studio look players recognize instantly. Removal:
  do not prompt in a living artist's or studio's style; build references from
  your own approved art. [S4][S5]
- G09. Tell: cutout halos, rectangular backgrounds, no contact shadow, enemy
  facing the wrong way. Removal: clean alpha, add contact shadow, check facing
  against movement direction in engine, not on a contact sheet. [S1][S4]
- G10. Tell: fine detail on small sprites turns to noise on a phone; screenshot
  has no accent-color focal point. Removal: design at final display size;
  downscale test (e.g. 640x360) must still identify goal and player; give
  interactables the saturated accent family and nothing else. [S1][S2]
- G11. Tell: default engine look left in: default skybox/fog or no fog, flat
  ambient lighting, greybox/default-gray material, terrain tiling, default
  grass billboards, untouched photoscan/PBR in a stylized scene. Removal:
  authored lighting + post volume, gradient sky with matched fog, process
  third-party assets into the palette before they enter a scene. [S2]
- G12. Tell: key art got all the attention, screens after it are defaults;
  ornate portrait with decoration but no subject or story. Removal: carry key
  art palette, lighting, and setting through map/camp/inventory/combat; key
  art needs a figure, a destination, and light connecting them, not just a
  pretty character. [S1]


## 2. UI / HUD / menus / tutorial (12 rules)

- G13. Tell: game looks like a web app/dashboard: nested rounded cards, thin
  borders, stat tiles, tab bars; game itself gets a minority of the screen.
  Removal: layout from game conventions and the setting, not SaaS conventions;
  the playfield/combat is the largest element. [S1]
- G14. Tell: small uppercase widely letter-spaced labels in Inter/system font;
  default font anywhere including debug UI. Removal: custom font pairing chosen
  for the genre and setting; purge LiberationSans/Arial/Inter defaults from
  every screen including debug. [S1][S2]
- G15. Tell: predictable genre font combo with no decision behind it (e.g.
  Cinzel logo + Inter body; Orbitron for sci-fi; Press Start 2P for retro).
  Removal: a font is fine alone; justify the pairing against the game's own
  identity or change one half. [S1]
- G16. Tell: purple-to-blue/violet-cyan gradient on dark, frosted-glass cards,
  big radius and drop shadow on everything, hover glow/scale, filled button
  paired with outlined purple button. Removal: UI palette from the art bible;
  one radius/shadow system with a reason; accent color is the game's, not the
  model default. [S1]
- G17. Tell: every button/tile equal weight, so Settings/Discord/shop compete
  with Play/main dungeon; centered even spacing, no overlap or scale hierarchy.
  Removal: size and weight encode priority; one primary action per screen;
  secondary actions visibly smaller/quieter. [S1]
- G18. Tell: title screen default: lantern/embers, purple gradient, gold serif
  title, button text like a journey slogan instead of Play. Removal: specific
  game name, a subject that belongs to that name, plain verb button. [S1]
- G19. Tell: tutorial as documentation: multi-step popup explaining all tabs,
  currencies, badges before play; only action is Next. Removal: teach by doing:
  one fight/action and one button first; introduce systems when first used;
  never explain unlock conditions for systems not yet seen. [S1]
- G20. Tell: hub is a menu above a menu: many same-size feature tiles, locked
  tiles repeating one reason, unexplained red badges, multiple currencies at
  zero. Removal: one primary destination, hide or stage locked features, badges
  only for actionable change, do not show currencies the player cannot use. [S1]
- G21. Tell: reward/victory screen lists every value in text, repeats it in
  tiles, same type size throughout, nothing celebrates the win; event popup is
  rules text with rewards as words and no pictures. Removal: win is the biggest
  thing; show rewards as art; one Continue; cut duplicated values. [S1]
- G22. Tell: dense small-print rows (skills/combat log), pagination through
  dozens of items four at a time, duplicate-cost labels, buttons running off
  screen, popups covering the board being planned around. Removal: readable
  type at target device size, filter/sort instead of Next-next-next, state each
  cost once, keep the decision surface visible. [S1]
- G23. Tell: debug/dev artifacts shipped: undefined values, impossible resource
  counts, seed/state lines, placeholder copy, controls mentioned that the game
  does not have, internal terms (meta progression, core gameplay) in player
  text. Removal: pre-ship string sweep for undefined/NaN/placeholder/internal
  jargon; verify every instruction against the actual build. [S1][S3]
- G24. Tell: landing page before gameplay: tagline, three feature cards,
  gradient headline, pill button, round-number stats/testimonials. Removal:
  start in the game or on a title screen that is the game; no marketing page
  inside the product; no invented stats. [S1]


## 3. Level / world / gameplay feel (10 rules)

- G25. Tell: one shallow loop; minute five feels like second thirty; no
  difficulty curve because nobody tuned one. Removal: specify escalation as
  numbers (spawn interval, speed, new enemy type at a set time) with a session
  length and ceiling; playtest the curve, do not adjective it. [S3][S17]
- G26. Tell: endless game with no arc, no reachable fail state, or instant
  respawn with no cost. Removal: define win, fail, lives/checkpoint cost, and
  results screen before generating content. [S17]
- G27. Tell: no feedback layer; hits/kills/pickups feel like nothing happened.
  Removal: juice pass per action: squash, particles at contact, small shake,
  sound on the same frame as the state change; do not retune movement in the
  same pass. [S17]
- G28. Tell: works only on the happy path; breaks on resize, two keys at once,
  phone, frame-rate change. Removal: delta-time movement, edge-case test list
  (resize, simultaneous input, pause, disconnect, low-end device) before ship.
  [S3][S17][S5]
- G29. Tell: procedural volume as a substitute for design: huge map, same
  activity under every icon (travel to marker, fight/collect, reward, repeat).
  Removal: vary verbs and stakes; each repetition must add information,
  mastery, meaning, or a new situation, or cut it. [S15][S16]
- G30. Tell: empty scale: landmarks repeat the same loot/XP, fast travel
  replaces knowing the terrain, map clutter trains checklist play. Removal:
  density of meaningful interaction over square kilometers; smaller denser
  world beats massive empty one; reward curiosity, not map clearance. [S16]
- G31. Tell: generated levels with no authored pacing: hard levels stacked,
  no breather, no teaching order. Removal: difficulty curve across levels
  (teach, ramp, breather, spike), generator solves/rejects in bulk against
  human-set rules, human plays and corrects. [S17]
- G32. Tell: random set pieces with no narrative coherence; clutter placed by
  algorithm where intentional storytelling props belong. Removal: procedural
  for rocks/trees/connective tissue; hand-place story-bearing detail; keep
  generation subordinate to theme, pacing, difficulty. [S15][S16]
- G33. Tell: grey-cube test fails: game is not interesting untextured, fidelity
  was built before systems. Removal: prove the loop in greybox first, lock the
  look second, hero art third; do not make lots of art before the game is fun.
  [S4]
- G34. Tell: asset-flip level: recognizable template/demo scene and stock
  models rearranged, uncredited, mismatched. Removal: credit every third-party
  source, process assets into the bible, no scene references raw third-party
  folders; provenance list with no orphan assets. [S2][S10]


## 4. Dialogue / NPCs / voice (10 rules)

- G35. Tell: NPC restates their role (blacksmith talks about the forge because
  the prompt said blacksmith); competent, generic, interchangeable. Removal:
  give each character a want and an obstacle in the exchange, not just a trait
  adjective; the line must pursue/deflect that want. [S6]
- G36. Tell: homogeneous voice: pirate and librarian share sentence structure
  and vocabulary. Removal: 1-2 concrete repeatable speech habits per character
  (contractions, question-answering, pet terms), restated in every batch;
  blind test: speaker identifiable without the name tag. [S5][S6]
- G37. Tell: excessive hedging/politeness; NPCs sound like customer service.
  Removal: characters have opinions: blunt, evasive, rude, enthusiastic as
  written; cut hedging phrases. [S5]
- G38. Tell: no subtext; characters say exactly what they mean; no lying,
  sarcasm, deflection. Removal: write what is meant under what is said for
  major beats; literal-only dialogue is a rewrite flag. [S5]
- G39. Tell: summary dialogue: characters recap plot and restate what just
  happened. Removal: assume shared context; talk around the obvious; delete
  recap lines that exist for the writer, not the character. [S5]
- G40. Tell: anachronistic modern/corporate idiom in fantasy or historical
  settings. Removal: period/place lexicon with banned modern phrases; search
  the script for them before ship. [S5]
- G41. Tell: verbose lines that ignore text-box limits and reading time.
  Removal: cut dialogue substantially (one source suggests 30-50%, then again),
  read aloud, enforce per-line character limits for the UI. [S5][S6]
- G42. Tell: branching branches written as if each is the only path; state,
  knowledge, and flags do not carry. Removal: specify per-branch state: what
  the NPC knows, what changed since last talk, what flag each choice sets. [S6]
- G43. Tell: continuity/lore contradictions across batches (voice, facts,
  history). Removal: lore bible as constraint, contradiction check against
  established facts before integration; closer to sustained player attention =
  heavier human rewrite, main-character dialogue most of all. [S5]
- G44. Tell: flat text-to-speech delivery regardless of scene; robotic voice
  breaks immersion; one AI song/voice makes players assume everything is AI.
  Removal: direct voices like actors (emotion, pace, breath) or ship no voice;
  consider licensed/human audio for hero moments; disclose exactly what is AI
  so the rest is not assumed. [S18][S19][S20]


## 5. Quests / content / naming (8 rules)

- G45. Tell: fetch/kill/collect template with a new skin; quest giver vanishes
  after one interaction; side content disconnected from plot and systems.
  Removal: side content must change fiction, systems, character knowledge, or
  future options, or be cut; B-content feel is the failure. [S16]
- G46. Tell: quantity claims (infinite quests, endless content) where every
  unit feels the same. Removal: cap content at what stays distinct; market the
  authored set, not the generator's ceiling. [S15]
- G47. Tell: choices with no ripple beyond the scene. Removal: at least one
  downstream consequence the player can see (state, access, relationship,
  price, route) for choices presented as meaningful. [S16]
- G48. Tell: predictable name soup: light/fire + mystery + magic + nature
  compounds, noun-of-the-noun titles, the same hero/heroine/place names across
  many games. Removal: names from the game's specific subject, place, and
  history; if several main names come from the default word lists, rename.
  [S1]
- G49. Tell: marketing verbs and filler in player-facing text (unleash,
  elevate, delve, tapestry, realm, seamless, vibrant), lists always in threes,
  not-just-X-but-Y construction. Removal: plain verbs naming the actual action;
  vary list length; delete sentences that praise a mechanic before the player
  tries it. [S1]
- G50. Tell: every screen has title + subtitle + explanatory paragraph, buttons
  with descriptions repeating the label, tooltips like developer docs.
  Removal: label once, explain only what cannot be shown, tooltip = decision
  information, not documentation. [S1]
- G51. Tell: duplicate actions presented as features (two copy buttons, two
  shops, Upgrade vs Learn with no clear difference). Removal: one action per
  job; if two controls exist, their difference must be legible in one glance.
  [S1]
- G52. Tell: content built to be listed, not played: store page before game,
  title engineered to sit beside a hit in search, catalogue grows a release
  every few weeks, near-identical reskins. Removal: ship cadence and title from
  the game itself; one finished game over a flood of variants; slop is intent
  (maker does not care if anyone finishes it), not just tool choice. [S10][S3]


## 6. Icons / inventory / HUD symbols (8 rules)

- G53. Tell: icon batches drift: rim-light direction, saturation, camera angle,
  outline thickness differ batch to batch; grid looks assembled from several
  games. Removal: style contract before generation: angle, light direction,
  palette, outline, background, detail level, canvas size; lock model/version,
  seed bank, and reference set for the whole set. [S7][S8]
- G54. Tell: each prompt written independently with no shared visual anchor;
  longer prompts dilute style. Removal: 8-20 image reference set or trained
  style model; style token/reference on every prompt; prompts are the weakest
  lever, pipeline locks are the strong ones. [S7][S8]
- G55. Tell: per-asset post-processing: different downscale algorithms,
  background-removal thresholds, crop decisions; edge crispness varies.
  Removal: one batch pipeline for resize/crop/background; normalize after
  generation, same settings for every icon. [S7]
- G56. Tell: default line-icon kit (Lucide/Heroicons subset) in identical
  gradient tiles; sparkles icon for anything AI/magic, plain diamond filler.
  Removal: icons drawn for this game's items and setting; sparkles only if the
  fiction earns it. [S1]
- G57. Tell: generic sword/shield/potion/chest/scroll/gem/skull set unrelated
  to the game, or same portrait reused across cards/items so the hand cannot
  be told apart. Removal: silhouette-first distinct shapes per item; glance
  test at inventory size; reuse only where sameness is information. [S1]
- G58. Tell: icons do not read at small/phone size, or rarity/state variants
  (locked/selected/element) break the set's light/outline rules. Removal:
  approve at final size in the grid; variants change one variable (color,
  badge, frame), not the rendering. [S1][S7]
- G59. Tell: palette/value drift across a set; health/mana and other learned
  color conventions violated without reason. Removal: constrained palette
  (named swatches) applied in post; keep player-learned color meanings or
  reteach them explicitly in game. [S8][S1]
- G60. Tell: emoji used as UI iconography (tutorial tabs, currencies, features).
  Removal: designed icon set in the game's style; emoji only as deliberate
  in-fiction content. [S1]


## 7. Store page / capsule / screenshots (10 rules)

- G61. Tell: capsule art promises a game the build does not contain; painterly
  capsule over dashboard/default gameplay. Removal: capsule from the game's
  real characters/setting; screenshot-to-capsule consistency check before
  submission. [S10][S1]
- G62. Tell: generated logo lettering that fails at small capsule size.
  Removal: hand-set logo type with a licensed font; test legibility at the
  smallest store size; generator explores composition, not lettering. [S9]
- G63. Tell: screenshots that are concept art, cinematic stills, or AI scenes
  not in the game; marketing copy/awards baked into screenshots. Removal:
  screenshots are real gameplay captures only; AI may help pick moments or
  grade captures, never fake scenes. [S9]
- G64. Tell: store description over-promises: feature list the game does not
  deliver, generic copy interchangeable with any game in the genre. Removal:
  write the page from the shipped build in plain words; every claimed feature
  traceable to a screen/system in the game. [S3][S5]
- G65. Tell: capsule clutter: review scores, award logos, discount text,
  wishlist calls to action on base capsule. Removal: base capsule = artwork,
  game name, official subtitle only, per Steam graphical asset rules as
  reported. [S9]
- G66. Tell: no AI disclosure, or vague disclosure discovered later by players
  (ship, get caught, then disclose). Removal: disclose pre-generated and
  live-generated player-facing AI content (art, sound, text, marketing) in the
  store form before release; behind-the-scenes efficiency tools are the
  reported Steam exception since Jan 2026, verify current form text. [S11][S12][S13][S21]
- G67. Tell: disclosure so broad it reads as everything-AI, or so narrow it
  hides hero content; one AI asset poisons hand-made work by association.
  Removal: itemize what is AI, what is human, what was edited/curated; name
  live-generation guardrails where content generates during play. [S20][S13]
- G68. Tell: itch.io page untagged or mistagged for generative graphics/sound/
  text/code; mass-produced pages. Removal: fill the generative AI disclosure
  field accurately (graphics/sound/text-dialog/code); untagged AI assets risk
  loss of browse indexing; classic game AI/procedural algorithms are a
  different category. [S14]
- G69. Tell: borrowed-style or artifact-riddled key art as first impression.
  Removal: hero/key art gets the heaviest human pass or a commissioned artist;
  it is judged in a split second by buyers. [S5]
- G70. Tell: title/tags engineered for search adjacency to a hit, genre tags
  the game does not satisfy. Removal: title and tags describe this game;
  discovery from accurate categorization, not impersonation. [S10]


## 8. Trailer / audio in marketing (8 rules)

- G71. Tell: trailer mostly AI cinematics hiding the real game. Removal: first
  trailer mostly gameplay from the player's perspective, HUD visible; AI shots
  are extras, not the product. [S9]
- G72. Tell: microtrailer/auto-clips inherit fake footage, so store previews
  show a game that does not exist. Removal: assume the first trailer is sliced
  into short store clips; every second must be representative gameplay. [S9]
- G73. Tell: trailer audio is generic pleasant AI music with audible loop joins
  or synthesis artifacts; emotional register mismatches the scene. Removal:
  headphone check, clean loop points, tension/triumph/melancholy matched to
  the cut; licensed/human track for the hero trailer if AI reads flat. [S5][S20]
- G74. Tell: sound effects written as code (noise/sine/filter) that read as
  beeps, not crates/storms/fire; one perfect generated smash repeated until it
  is a stamp. Removal: layered, space-appropriate SFX with variation per
  trigger (round-robin/pitch/velocity), weight via layering and EQ. [S18][S5]
- G75. Tell: no sound at all, or default alert/beep for game over and UI.
  Removal: minimum authored audio set: UI confirm/cancel, hit, pickup, win,
  lose, ambience; silence is a default tell. [S3]
- G76. Tell: trailer shows features/modes not in the build, or prototype assets
  presented as final. Removal: capture from the shipping build; label
  prototype/temporary assets in the disclosure/description until replaced. [S9][S3]
- G77. Tell: trailer stills/capsule/screenshots contain AI-touched pixels while
  disclosure says none. Removal: provenance firewall at marketing gate:
  cross-check every marketing asset against credits/disclosure, including
  upscaling/inpainting. [S2]
- G78. Tell: voiceover/narration in one flat TTS tone over exciting footage.
  Removal: directed performance (human or directed synthetic with emotion
  tags), or no narration and let gameplay audio carry it. [S18][S19]


## 9. Cross-cutting audit (6 rules)

- G79. Audit with evidence, not vibe: at least 3 gameplay angles, every UI
  screen, gameplay capture, capsule/store/trailer stills; per-item pass/fail
  with the named rule and cheapest fix; missing evidence blocks the gate. [S2]
- G80. Human review loop for every player-facing AI asset: generate, evaluate
  against comparable shipped games, edit, integrate, re-evaluate in context.
  Output that skips the loop is the slop mechanism. [S5]
- G81. Allocate editing by sustained attention: background textures can be
  light-touch; hero art, character models, main dialogue, key art, combat SFX
  need heavy rewrite or human creation. [S5]
- G82. Fresh-eyes test: someone who has not seen the game plays 30 minutes and
  reports what looks/feels generated; players spend hours noticing what the
  maker missed in seconds. [S5]
- G83. Readability tests: downscale, random mid-action frame composition,
  grayscale/colorblind separation of interactables by luminance, not hue
  alone. [S2]
- G84. Disclosure honesty as quality signal: players read the AI label as
  low-investment evidence, and undisclosed AI found later is worse than
  disclosed AI; specific, itemized disclosure plus visibly directed work is
  the counter. [S19][S5][S21]

Total rules: 84 (G01-G84).


## Chapter checklist

- [ ] Style bible locked before generation, approved reference on every asset
- [ ] Character, icon, and palette consistency checked side by side at real size
- [ ] No generated text in final art. Logo type hand-set, legible at smallest size
- [ ] Playfield is the largest element. One primary action per screen
- [ ] Tutorial teaches by doing. Systems introduced when first used
- [ ] Greybox loop is fun before hero art. Difficulty curve specified in numbers
- [ ] Dialogue blind test passed. Recap and hedging lines cut
- [ ] Every quest changes fiction, systems, knowledge, or future options, or is cut
- [ ] Screenshots and trailer are real gameplay from the shipping build
- [ ] AI disclosure itemized and filed before release, marketing assets cross-checked
- [ ] String sweep clean: no undefined, NaN, placeholder, or internal jargon
- [ ] Fresh-eyes playtest done, downscale and grayscale checks passed
