#!/usr/bin/env python3
"""slopgate: deterministic anti-slop linter for writing, content, code, UI, and games.

One Python 3.10+ file. Scan locally with the standard library.
The rules flag patterns for review. They cannot determine authorship.

Exit codes: 0 = gate passed, 1 = gate failed, 2 = usage or IO error.
"""
from __future__ import annotations

import argparse
import ast
from collections import Counter
import fnmatch
import hashlib
import io
import json
import os
from pathlib import Path
import re
import stat
import statistics
import sys
import tempfile
import tokenize
import unicodedata
from dataclasses import dataclass, field

VERSION = "1.1.0"
MAX_BYTES = 4 * 1024 * 1024

# Rule registry. Each rule: id, category, severity, weight (score points per
# hit), cap (max hits that deduct, so one habit cannot blow the score),
# patterns (regexes, matched per line unless multiline=True), fix, source.
# Computed rules (cadence, cluster, specificity, second-wave) have no pattern
# and are produced by dedicated checks below.

@dataclass(frozen=True)
class Rule:
    id: str
    category: str
    severity: str  # error | warning | advisory
    weight: int
    cap: int
    title: str
    fix: str
    source: str
    patterns: tuple = ()
    multiline: bool = False

def R(id, cat, sev, w, cap, title, fix, source, patterns=(), multiline=False):
    return Rule(id, cat, sev, w, cap, title, fix, source, tuple(patterns), multiline)

BUZZ = (r"\b(delve|tapestry|testament|pivotal|crucial|multifaceted|intricate|"
        r"interplay|underscore[sd]?|foster(?:s|ing)?|seamless(?:ly)?|robust|"
        r"vibrant|showcas(?:e|es|ing)|enhanc(?:e|es|ing)|highlighting|"
        r"emphasizing|garner(?:s|ed)?|bolster(?:s|ed)?|enduring|meticulous|"
        r"game[- ]chang(?:er|ing)|cutting[- ]edge|transformative|holistic|"
        r"synergy|thought leader|deep dive|unpack|elevate|empower|unlock|"
        r"unleash|supercharge|revolutioniz\w+|effortless(?:ly)?|world[- ]class|"
        r"breathtaking|leverage[sd]?|harness(?:es|ing)?)\b")

# ZWJ and ZWNJ carry meaning in scripts and emoji. Preserve them even on request.
INVISIBLE = r"[\u200b\u200e\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff]"
REDUNDANT_SPACE = re.compile(r"(?<!\S)\u200b+|\u200b+(?!\S)")

RULES = [
    # --- writing (chapters/writing.md) ---
    R("W001", "writing", "warning", 3, 4, "Em dash as default connector",
      "Replace with a period, comma, colon, or parentheses. House rule: zero.",
      "writing: formatting tells", [r"—|&mdash;|(?<=[A-Za-z])--(?=\s[A-Za-z])"]),
    R("W002", "writing", "warning", 2, 6, "Stock AI vocabulary",
      "Replace with a plain verb or delete. Leverage becomes use.",
      "writing: vocabulary tells", [BUZZ]),
    R("W003", "writing", "error", 6, 3, "Negative parallelism (not X, it's Y)",
      "Delete the X half and assert Y directly, unless the contrast is real and named.",
      "writing: negative parallelism",
      [r"(?i)\b(?:it['’]?s|this is|that['’]?s) not (?:just |only )?[^.!?]{2,60}[.!?]\s*(?:it['’]?s|this is|that['’]?s)\b",
       r"(?i)\bnot just [^.!?]{2,60},?\s+but\b",
       r"(?i)\bnot [^.!?]{2,40}\.\s+not [^.!?]{2,40}\.\s+"]),
    R("W004", "writing", "warning", 4, 3, "Throat-clearing opener",
      "Cut it. The next sentence already carries the point.",
      "writing: empty openers",
      [r"(?i)\b(here'?s the thing|let me be (?:clear|honest)|here'?s what|"
       r"the truth is|let'?s be honest|i'?ll be honest)\b"]),
    R("W005", "writing", "warning", 4, 3, "Faux-insight setup",
      "State the claim. Do not flatter the writer as the lone expert.",
      "writing: content tells",
      [r"(?i)\b(what nobody tells you|what most (?:people|teams) (?:get wrong|miss)|"
       r"the part (?:everyone|nobody) (?:misses|mentions)|nobody talks about|"
       r"what (?:they|no one) (?:don'?t|doesn'?t) (?:tell|want) you)\b"]),
    R("W006", "writing", "advisory", 2, 3, "Colon reveal for fake drama",
      "Use a colon before a list or example, not as a drama connector.",
      "writing: formatting tells",
      [r"(?i)\b(the (?:best|clever|wild|real|secret) part|the result|the catch|"
       r"the twist|bottom line)\s*:\s+[a-z]"]),
    R("W007", "writing", "warning", 3, 4, "Trailing -ing superficial analysis",
      "Delete the participle tail or expand it with real evidence.",
      "writing: content tells",
      [r",\s+(?:highlighting|underscoring|emphasizing|showcasing|reflecting|"
       r"demonstrating|illustrating|signaling|marking)\b[^.!?]*[.!?]"]),
    R("W008", "writing", "error", 5, 3, "Vague attribution with no named source",
      "Name the study, author, or number, or delete the attribution.",
      "writing: content tells",
      [r"(?i)\b(studies show|experts (?:agree|say)|research (?:shows|suggests)|"
       r"many (?:argue|believe)|it is (?:widely|generally) (?:known|believed)|"
       r"scientists say|data shows)\b"]),
    R("W009", "writing", "error", 6, 3, "Chatbot residue",
      "Delete it. This leaked from the chat window into the draft.",
      "writing: content tells",
      [r"(?i)\b(certainly!|great question|i hope this helps|would you like me to|"
       r"as an ai(?: language model)?|knowledge cutoff|let me know if you (?:need|want)|"
       r"happy to help|feel free to (?:ask|reach out))(?!\w)"]),
    R("W010", "writing", "warning", 4, 2, "Empty scene-setter opener",
      "Start with the claim or the answer.",
      "writing: empty openers",
      [r"(?i)\b(in today'?s (?:fast[- ]paced|ever[- ]evolving|digital|modern) (?:world|landscape|era)|"
       r"when it comes to|it is important to note|let'?s dive in|"
       r"in the (?:ever[- ])?(?:evolving|changing) (?:world|landscape) of)\b"]),
    R("W011", "writing", "warning", 3, 2, "Summary closer that restates the piece",
      "End on the last substantive sentence or the next step.",
      "writing: empty closers",
      [r"(?i)^\s*(?:in conclusion|ultimately|in summary|to summarize|"
       r"at the end of the day|key takeaways)\b"]),
    R("W012", "writing", "advisory", 2, 4, "Transition word opening the sentence",
      "Delete it and let the sentence follow. Keep one only where the turn would be missed.",
      "writing: transitions",
      [r"(?i)^\s*(?:moreover|furthermore|additionally|consequently|nevertheless|"
       r"nonetheless|subsequently)\b[,.]"]),
    R("W013", "writing", "advisory", 2, 3, "Forced rule-of-three adjectives",
      "Use the natural number. Two, four, one, five.",
      "writing: rule of three",
      [r"\b\w+(?:ing|ed|ful|ous|ive|al|ic),\s+\w+(?:ing|ed|ful|ous|ive|al|ic),\s+and\s+\w+(?:ing|ed|ful|ous|ive|al|ic)\b"]),
    R("W014", "writing", "advisory", 2, 4, "Copula avoidance (serves as, boasts, features)",
      "Restore is/are unless the fancier verb adds a fact.",
      "writing: copula avoidance",
      [r"\b(?:serves as|stands as|boasts|features|represents a|plays a (?:pivotal|crucial|vital|key) role)\b"]),
    R("W015", "writing", "warning", 4, 2, "Uniform sentence cadence",
      "Vary length on purpose. A short sentence after a long one.",
      "writing: uniform cadence"),
    R("W016", "writing", "advisory", 2, 4, "Bold-label bullet machine",
      "Cut the label or cut the sentence. Prose often beats the bullet list.",
      "writing: formatting tells", [r"^\s*[-*]\s+\*\*[^*]{2,40}\*\*\s*[:—-]"]),
    R("W017", "writing", "advisory", 2, 3, "Emoji heading or bullet marker",
      "One well-placed emoji reads human. Stacked markers read generated.",
      "writing: formatting tells",
      [r"^\s*(?:#{1,6}\s+|[-*]\s+)[\U0001F300-\U0001FAFF☀-➿]"]),
    R("W018", "writing", "warning", 4, 2, "Mic-drop line",
      "Delete it. If the point landed, it does not need a drumroll.",
      "content: social tells",
      [r"(?i)\b(let that sink in|read that again|full stop\.|period\.|"
       r"that'?s it\. that'?s the (?:post|tweet|thread))(?!\w)"]),
    R("W019", "writing", "advisory", 3, 2, "Engagement-bait ending",
      "Ask something specific only a real reader can answer, or end.",
      "content: social tells",
      [r"(?i)\b(what do you think\?|agree or disagree\?|thoughts\?\s*$|"
       r"save this (?:post|thread)|repost if|follow for more)(?!\w)"]),
    R("W020", "writing", "advisory", 3, 1, "Hashtag wall (6 or more)",
      "Hashtags at human density: zero to two, or none.",
      "content: social tells", [r"(?:#\w+\s+){5,}#\w+"]),
    R("W021", "writing", "advisory", 2, 3, "Retired thread formula",
      "One formula is recoverable. Three in a thread is the signature.",
      "content: X formulas",
      [r"(?i)(^\s*1/\d+\b|\b\d+ (?:lessons|mental models|things nobody tells you)\b|"
       r"\bmost people think\b[^.!?]*\bthe reality is\b)"]),

    # --- content + brand (chapters/content.md, brand.md) ---
    R("C001", "content", "warning", 2, 5, "Abstract noun doing the work",
      "Name the product feature, customer, city, or date instead.",
      "content: abstract nouns",
      [r"(?i)\b(our solutions|the journey|excellence|innovation|"
       r"drive (?:growth|value|results)|end[- ]to[- ]end platform|"
       r"best[- ]in[- ]class|next[- ]generation|state[- ]of[- ]the[- ]art)\b"]),
    R("C002", "content", "error", 5, 3, "Unsourced statistic or multiplier",
      "Link to the original measurement, explain the calculation, or cut the claim.",
      "brand: proof",
      [r"(?i)\b\d+(?:\.\d+)?\s*(?:%|percent\b|x\b|times (?:more|faster|better)\b)"]),
    R("C003", "content", "error", 5, 2, "Fake-proof pattern",
      "One real number beats a fake stats row. Name the source or cut it.",
      "brand: proof",
      [r"(?i)\b(join (?:over |more than )?[\d,]+\+?\s+(?:makers|users|customers|teams|founders|companies)|"
       r"trusted by (?:leading|top|the best)|loved by thousands|"
       r"\d[\d,]*\+?\s+happy customers|five[- ]star (?:rated|reviews))\b"]),
    R("C004", "content", "advisory", 2, 3, "Stacked or generic CTA copy",
      "One ask, verb plus object, price in the button if you charge.",
      "ux: labels and CTAs",
      [r"(?i)\b(get started|learn more|sign up free|start free|try it free|"
       r"book a demo|request a demo|join the waitlist)\b"]),
    R("C005", "content", "warning", 3, 3, "Promotional superlative on an ordinary subject",
      "Show the mechanism. Adjectives are not evidence.",
      "writing: promotional tone",
      [r"(?i)\b(innovative|revolutionary|groundbreaking|game[- ]changing|"
       r"disruptive|unparalleled|unmatched|best[- ]in[- ]class)\b"]),
    R("C006", "content", "warning", 4, 1, "No specificity in a long piece (swap test)",
      "Add a named person, number, date, place, or tradeoff only you can supply.",
      "master: specificity + swap tests"),

    # --- code (chapters/code.md) ---
    R("K001", "code", "warning", 3, 5, "Narrated comment restating the next line",
      "Keep a comment only if it states what the code cannot. Delete the rest.",
      "code: comment tells",
      [r"(?i)(?://|#)\s*(?:increment|decrement|loop through|iterate over|"
       r"return the|check if|set the|get the|initialize the|create a new|"
       r"define the|import the|handle the)\b"]),
    R("K002", "code", "warning", 3, 4, "Comment talking to the reviewer about the diff",
      "Diff narration belongs in the PR, not the codebase.",
      "code: comment tells",
      [r"(?i)(?://|#)\s*(?:NEW\b|FIXED\b|updated to|removed the old|now handles|"
       r"changed to use|previously this|this now|refactored to)\b"]),
    R("K003", "code", "warning", 3, 4, "Debug log left in",
      "Delete it, or route it through the project's logger with a level.",
      "code: structure tells",
      [r"\b(?:console\.(?:log|debug)|print\(|fmt\.Println\(|System\.out\.println|dbg!\()"]),
    R("K004", "code", "error", 6, 3, "Swallowed error (empty or log-only catch)",
      "Fail loudly. A throw beats a quiet wrong answer.",
      "code: defense tells",
      [r"except(?:\s+\w+(?:\s+as\s+\w+)?)?\s*:\s*(?:\n\s*)?(?:pass|return None|return \[\]|return \{\}|continue)\b",
       r"catch\s*(?:\([^)]*\))?\s*\{\s*(?:console\.(?:log|error)\([^)]*\);?\s*)?\}"],
      multiline=True),
    R("K005", "code", "warning", 4, 4, "Silent fallback turning bad input into a wrong answer",
      "Choose the loud failure on bad input.",
      "code: defense tells",
      [r"(?:\|\||\?\?)\s*(?:\[\]|\{\}|null|undefined|0|''|\"\")\s*(?:;|,|\)|$)"]),
    R("K006", "code", "warning", 4, 4, "Type escape hatch (any-cast, ts-ignore)",
      "Fix the type properly instead of bypassing the error.",
      "code: type tells",
      [r"(?:as any\b|as unknown as\b|@ts-ignore|@ts-nocheck|eslint-disable|"
       r"type:\s*ignore|#\s*noqa\b)"]),
    R("K007", "code", "advisory", 2, 5, "Generic name carrying no domain meaning",
      "Name it after the domain: invoice lines, not data. Rename before you abstract.",
      "code: naming tells",
      [r"\b(?:const|let|var|function|def|class)\s+(?:data|result|process|handle|"
       r"manager|helper|utils|enhanced\w*|\w+Manager|\w+Helper)\b"]),
    R("K008", "code", "advisory", 2, 4, "TODO with no owner or ticket",
      "Give it an owner and a ticket, or delete it.",
      "code: structure tells", [r"(?i)\b(?:TODO|FIXME|XXX|HACK)\b(?!\s*\([A-Za-z0-9_-]+\))"]),
    R("K009", "code", "warning", 3, 3, "Commented-out code",
      "Version control remembers. Delete it.",
      "code: structure tells",
      [r"^\s*(?://|#)\s*(?:const|let|var|return|if\s*\(|for\s*\(|function|def |import |from \w+ import)"]),
    R("K010", "code", "advisory", 2, 3, "Triple null/undefined check",
      "One check at the trust boundary. The rest is defensive bloat.",
      "code: defense tells",
      [r"\w+\s*!==?\s*(?:null|undefined)\s*&&\s*\w+\s*!==?\s*(?:null|undefined)"]),
    R("K011", "code", "advisory", 2, 3, "Section-divider comment",
      "If the file needs dividers, it needs splitting. Otherwise delete.",
      "code: comment tells", [r"(?://|#)\s*[-=/\*]{6,}"]),
    R("K012", "code", "warning", 4, 2, "Generated-by footer or tool attribution",
      "PR text states why, behavior change, and verification. No tool footers.",
      "code: PR prose tells",
      [r"(?i)(generated (?:by|with) (?:claude|chatgpt|gpt|copilot|ai)|"
       r"co-authored-by:\s*(?:claude|chatgpt|copilot)|🤖 generated)"]),
    R("K013", "code", "advisory", 2, 4, "Non-null assertion papering over a type error",
      "Prove it non-null or handle the null case.",
      "code: type tells", [r"\w+!\.|\w+!;|\w+!\)"]),
    R("K014", "code", "warning", 4, 3, "Broad except catching everything",
      "Catch the specific failure. Broad catches hide bugs.",
      "code: defense tells", [r"^\s*except\s*(?:Exception|BaseException)?\s*:"]),
    R("K015", "code", "error", 6, 2, "Test assertion that cannot fail",
      "A test that cannot fail is worse than no test. The suite is lying.",
      "code: test slop",
      [r"\b(?:assert True|assertTrue\(True\)|expect\(true\)\.toBe\(true\)|"
       r"assert 1 == 1|expect\(1\)\.toBe\(1\))(?!\w)"]),
    R("K016", "code", "advisory", 2, 3, "Verbose temporary variable",
      "Inline it or name it after what it holds in the domain.",
      "code: naming tells",
      [r"\b(?:const|let|var)\s+(?:temp\w*|tmp\w*|resultData|responseData|"
       r"finalResult|processedData)\b"]),

    # --- ui / design / ux (chapters/ui.md, design.md, ux.md) ---
    R("U001", "ui", "error", 6, 3, "Purple-to-blue/violet gradient",
      "Flat brand color by default. Earn a gradient that describes something real.",
      "design: color",
      [r"(?i)(?:from|via|to)-(?:indigo|violet|purple|fuchsia)-\d+|"
       r"linear-gradient\([^)]*(?:#6366f1|#8b5cf6|#7c3aed|#667eea|#764ba2|"
       r"indigo|violet|purple)[^)]*(?:#3b82f6|#06b6d4|blue|cyan)"]),
    R("U002", "ui", "warning", 4, 3, "Gradient-filled headline text",
      "Solid heading color. Decoration is doing hierarchy's job.",
      "design: typography",
      [r"(?i)(bg-clip-text|background-clip:\s*text|text-transparent[^\"']*bg-gradient)"]),
    R("U003", "ui", "advisory", 2, 2, "Inter (or reflex sans) as the only face",
      "Pair a characterful display face with a calm body face. Name why each.",
      "design: typography",
      [r"(?i)font-family:\s*['\"]?(?:Inter|Roboto|Open Sans|Arial)['\"]?\s*[,;]"]),
    R("U004", "ui", "advisory", 2, 4, "Eyebrow/kicker label over a heading",
      "Heading leads. Delete the eyebrow unless it aids wayfinding in long docs.",
      "design: typography",
      [r"(?i)(tracking-\[?0?\.?\d*em\]?[^\"']*uppercase|uppercase[^\"']*tracking-widest|"
       r">\s*0[123]\s*(?://|—|-)\s*[A-Z][A-Z ]{2,}<)"]),
    R("U005", "ui", "warning", 3, 4, "Emoji used as iconography",
      "One established icon set, consistent size and stroke, used sparingly.",
      "ui: components",
      [r"(?:<h[1-6][^>]*>|<button[^>]*>|<li[^>]*>)\s*[\U0001F300-\U0001FAFF⚡🚀🔒✨🎯📊💡]"]),
    R("U006", "ui", "warning", 3, 3, "Glassmorphism by default",
      "Glass only for what really floats over content: menu, toolbar, tab bar.",
      "design: cards and surfaces",
      [r"(?i)(backdrop-blur|backdrop-filter:\s*blur)"]),
    R("U007", "ui", "warning", 3, 4, "transition-all on everything",
      "Animate only transform and opacity, with named duration tokens.",
      "design: motion", [r"(?i)(transition-all|transition:\s*all\b)"]),
    R("U008", "ui", "advisory", 2, 3, "Hover scale/lift on cards",
      "Change color, background, or border instead. Scaling blurs text.",
      "design: motion", [r"(?i)hover:scale-|hover:-translate-y"]),
    R("U009", "ui", "advisory", 2, 4, "Uniform large radius everywhere",
      "One radius system by role: tight for controls, larger for containers.",
      "design: cards and surfaces", [r"\brounded-(?:2xl|3xl|full)\b"]),
    R("U010", "ui", "advisory", 2, 4, "Big soft shadow on every surface",
      "Elevation means height. Pick hairline borders or soft shadows, not both.",
      "design: cards and surfaces", [r"\bshadow-(?:lg|xl|2xl)\b"]),
    R("U011", "ui", "warning", 4, 2, "Hero pill badge (New / Introducing)",
      "First screen: real product, one specific claim, one accent button.",
      "ui: landing pages",
      [r"(?i)rounded-full[^>]*>\s*(?:✨\s*)?(?:new|introducing|now available|beta)\b"]),
    R("U012", "ui", "advisory", 2, 3, "Everything centered",
      "Strong left edge. Center only short headings and single sentences.",
      "design: layout", [r"\btext-center\b"]),
    R("U013", "ui", "warning", 3, 4, "Untouched framework palette tokens",
      "Name the palette: background, ink, muted, one accent, as tokens.",
      "design: color",
      [r"\b(?:bg|text|border)-(?:indigo|violet|slate|gray)-(?:400|500|600|900)\b"]),
    R("U014", "ui", "warning", 4, 2, "Dark glow (colored halo on near-black)",
      "On dark, separate surfaces with lighter greys and neutral shadows.",
      "design: color",
      [r"(?i)shadow-\[[^\]]*(?:rgba\(\s*(?:99|124|139|168|59)\s*,|#(?:6366f1|8b5cf6|22d3ee))"]),
    R("U015", "ui", "warning", 4, 1, "Second-wave default combo (cream + serif + terracotta)",
      "Swapping one default for another fixes nothing. Derive it from the subject.",
      "design: second-wave slop"),
    R("U016", "ui", "advisory", 2, 3, "Side-tab colored border on cards",
      "Cards only for separate objects. The colored tab is decoration.",
      "design: cards and surfaces", [r"\bborder-[lr]-(?:4|8)\b[^\"']*border-(?:indigo|violet|purple|blue|emerald)-\d+"]),
    R("U017", "ui", "warning", 3, 3, "Placeholder imagery or lorem ipsum",
      "Show the real product, real users, or no illustration at all.",
      "ui: imagery",
      [r"(?i)(lorem ipsum|placehold\.co|via\.placeholder|picsum\.photos|unsplash\.com/photo)"]),
    R("U018", "ui", "advisory", 2, 3, "Pulsing badge/dot decoration",
      "Badges only for unusual, changing state. Always-true is not information.",
      "ux: labels",
      [r"(?i)(animate-pulse|animate-ping)[^\"']*(?:rounded-full|badge|dot)"]),
    R("U019", "ui", "warning", 3, 2, "Vague error or empty state copy",
      "Inline errors in plain language with the fix. Empty state is a first win.",
      "ux: states",
      [r"(?i)>\s*(?:something went wrong|nothing here yet|no data(?: available)?|"
       r"oops!?(?: something)?)\s*[.!]?\s*<"]),
    R("U020", "ui", "advisory", 2, 2, "Bento grid by reflex",
      "Bento only when items genuinely differ in size and importance.",
      "design: layout", [r"(?i)\bbento\b"]),

    # --- games (chapters/games.md, G-rules) ---
    R("G001", "games", "warning", 4, 3, "Fetch/kill/collect quest template",
      "Every quest changes fiction, systems, knowledge, or future options, or is cut. (G45)",
      "games G45",
      [r"(?i)\b(?:collect|gather|fetch|kill|slay|defeat)\s+(?:\d+|five|ten|three)\s+\w+"]),
    R("G002", "games", "warning", 4, 2, "Infinite/endless content quantity claim",
      "Name the authored content. Volume is not design. (G46, G29)",
      "games G46",
      [r"(?i)\b(?:infinite|endless|limitless|procedurally generated)\s+"
       r"(?:quests|content|levels|worlds|hours|possibilities|adventures)\b"]),
    R("G003", "games", "warning", 3, 4, "Marketing verbs in player-facing text",
      "Say what the player does, in the game's own words. (G49)",
      "games G49",
      [r"(?i)\b(?:unleash|embark on|dive into|immerse yourself|"
       r"in a world where|your journey (?:begins|awaits)|epic (?:adventure|journey|quest))\b"]),
    R("G004", "games", "advisory", 3, 2, "Predictable name soup",
      "Names from the specific place and history beat word soup. (G48)",
      "games G48",
      [r"(?i)\b(?:realm|chronicles|legends|shadows|echoes|whispers)\s+of\s+"
       r"(?:the\s+)?(?:\w+\s+)?(?:light|darkness|eternity|destiny|the fallen|aether|eldoria)\b"]),
    R("G005", "games", "error", 6, 3, "Debug artifact in player-facing strings",
      "String sweep clean: no undefined, NaN, or internal jargon. (G23)",
      "games G23",
      [r">\s*(?:undefined|NaN|null|\[object Object\]|TODO|FIXME)\s*<|"
       r"[\"'](?:undefined|NaN|\{\{?\w+\}?\})[\"']\s*[,)]"]),
    R("G006", "games", "warning", 3, 3, "NPC hedging / customer-service voice",
      "Blind speaker test: pirate and librarian must not share a voice. (G36, G37)",
      "games G37",
      [r"(?i)\b(?:i am but a humble|as you wish,? (?:traveler|adventurer)|"
       r"greetings,? (?:brave )?(?:traveler|adventurer|hero)|"
       r"how may i (?:assist|help) you today)\b"]),
    R("G007", "games", "warning", 4, 2, "Store over-promise",
      "Screenshots and trailer are real gameplay from the shipping build. (G64)",
      "games G64",
      [r"(?i)\b(?:hundreds of hours|revolutionary gameplay|"
       r"never[- ]before[- ]seen|the ultimate .{0,30} experience|"
       r"AAA quality|stunning visuals)\b"]),
    R("G008", "games", "advisory", 2, 3, "Title + subtitle + explanatory paragraph on every screen",
      "One primary action per screen. Delete the paragraph. (G50)",
      "games G50", [r"(?i)\b(?:welcome to|get ready to|prepare to)\b[^<]{0,60}!"]),

    # --- artifacts (any medium) ---
    R("A001", "artifact", "error", 6, 3, "Invisible / bidi control characters",
      "Review the code point in context. --fix-invisible removes redundant zero-width spaces only.",
      "writing: chatbot residue",
      [INVISIBLE]),
    R("A002", "artifact", "error", 6, 3, "Unfilled placeholder slot",
      "Fill it from the record or delete the section. Never ship the slot.",
      "writing: chatbot residue",
      [r"\[(?:TODO|TBD|INSERT|YOUR [A-Z ]+|NAME|DATE|COMPANY|LINK)\b[^\]]*\]|"
       r"\{\{\s*\w+\s*\}\}|<insert [^>]+>"]),
    R("A003", "artifact", "warning", 4, 2, "AI tracking parameter or fake citation marker",
      "Remove the assistant tracking parameter and any invented citation markers.",
      "writing: chatbot residue",
      [r"utm_source=(?:chatgpt|openai|claude)|【\d+†|oaicite|contentReference"]),
    R("A004", "artifact", "error", 6, 2, "Chat-turn or tool-token leakage",
      "Delete the leaked turn. It is not part of the artifact.",
      "code: structure tells",
      [r"(?m)^\s*(?:Human|Assistant|System):\s|<\/?(?:tool_call|function_calls|invoke)\b"]),
    R("A005", "artifact", "warning", 5, 1, "Cluster: five or more distinct tells in one file",
      "Five or more on a page means redesign the hero or system, not tweak details.",
      "master: cluster test"),
]

RULE_BY_ID = {r.id: r for r in RULES}

# Extension -> categories scanned. Profile overrides this.
EXT_CATEGORIES = {
    ".md": ("writing", "content", "artifact"),
    ".markdown": ("writing", "content", "artifact"),
    ".txt": ("writing", "content", "artifact"),
    ".rst": ("writing", "content", "artifact"),
    ".py": ("code", "artifact"), ".js": ("code", "artifact"),
    ".mjs": ("code", "artifact"), ".ts": ("code", "artifact"),
    ".tsx": ("code", "ui", "artifact"), ".jsx": ("code", "ui", "artifact"),
    ".go": ("code", "artifact"), ".rs": ("code", "artifact"),
    ".java": ("code", "artifact"), ".rb": ("code", "artifact"),
    ".php": ("code", "artifact"), ".c": ("code", "artifact"),
    ".cpp": ("code", "artifact"), ".cs": ("code", "artifact"),
    ".swift": ("code", "artifact"), ".kt": ("code", "artifact"),
    ".html": ("ui", "writing", "content", "artifact"),
    ".htm": ("ui", "writing", "content", "artifact"),
    ".css": ("ui", "artifact"), ".scss": ("ui", "artifact"),
    ".vue": ("ui", "code", "artifact"), ".svelte": ("ui", "code", "artifact"),
    ".json": ("artifact",), ".yaml": ("artifact",), ".yml": ("artifact",),
}
PROFILES = {
    "writing": ("writing", "content", "artifact"),
    "content": ("writing", "content", "artifact"),
    "code": ("code", "artifact"),
    "ui": ("ui", "writing", "content", "artifact"),
    "games": ("games", "writing", "content", "artifact"),
    "all": ("writing", "content", "code", "ui", "games", "artifact"),
}
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist",
             "build", ".next", "target", ".tox", ".mypy_cache"}

@dataclass
class Finding:
    rule_id: str
    category: str
    severity: str
    path: str
    line: int
    column: int
    excerpt: str
    title: str
    fix: str
    source: str

    def fingerprint(self) -> str:
        raw = f"{self.rule_id}|{self.path}|{self.excerpt.strip()}"
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]

    def as_dict(self) -> dict:
        d = {k: getattr(self, k) for k in
             ("rule_id", "category", "severity", "path", "line", "column",
              "excerpt", "title", "fix", "source")}
        d["fingerprint"] = self.fingerprint()
        return d

@dataclass
class FileResult:
    path: str
    categories: tuple
    findings: list = field(default_factory=list)
    score: int = 100
    metrics: dict = field(default_factory=dict)
    suppressed: int = 0
    profile: str = "auto"

    @property
    def grade(self) -> str:
        return grade_letter(self.score)


def grade_letter(score):
    return "A" if score >= 90 else "B" if score >= 80 else "C" if score >= 65 else "D" if score >= 50 else "F"


def score_findings(findings, omit_rule=None):
    """Score one file or category. An omission can also dissolve a cluster."""
    counts = Counter(f.rule_id for f in findings if f.rule_id != omit_rule)
    if "A005" in counts and len(counts) - 1 < 5:
        del counts["A005"]
    deduction = sum(RULE_BY_ID[rid].weight * min(n, RULE_BY_ID[rid].cap)
                    for rid, n in counts.items())
    return max(0, 100 - deduction)


def overall_score(results, omit_rule=None):
    if not results:
        raise ValueError("no scannable files")
    total = sum(score_findings(r.findings, omit_rule) for r in results)
    return round(total / len(results))

def mask_prose(text: str) -> str:
    """Blank fenced code, inline code, and blockquotes, preserving offsets.
    Quoted or code material is not the author's prose; several source repos
    flag it anyway, which is a false-positive class this avoids."""
    def blank(m):
        return re.sub(r"[^\n]", " ", m.group(0))
    text = re.sub(r"```.*?```", blank, text, flags=re.S)
    text = re.sub(r"`[^`\n]+`", blank, text)
    text = re.sub(r"(?m)^>.*$", blank, text)
    return text

def suppressed_lines(lines):
    """Inline suppression: `slopgate: ignore` (all rules) or
    `slopgate: ignore W001,K003` on the same or preceding line."""
    out = {}
    for i, line in enumerate(lines, 1):
        m = re.search(r"slopgate:\s*ignore\b([A-Z0-9, ]*)", line)
        if m:
            ids = {x.strip() for x in m.group(1).split(",") if x.strip()}
            for ln in (i, i + 1):
                out.setdefault(ln, set()).update(ids or {"*"})
    return out

def sentence_lengths(text: str):
    prose = re.sub(r"(?m)^\s*[#>\-*].*$", " ", text)
    parts = re.split(r"[.!?]+\s+", prose)
    return [len(p.split()) for p in parts if len(p.split()) >= 3]

def computed_checks(path, text, masked, categories, lines):
    """Checks a regex cannot do: cadence, specificity, second-wave combo."""
    out = []
    def add(rid, line, excerpt):
        r = RULE_BY_ID[rid]
        out.append(Finding(rid, r.category, r.severity, path, line, 1,
                           excerpt[:120], r.title, r.fix, r.source))
    if "writing" in categories:
        lens = sentence_lengths(masked)
        if len(lens) >= 6:
            sd = statistics.pstdev(lens)
            run = best = 1
            for a, b in zip(lens, lens[1:]):
                run = run + 1 if abs(a - b) <= 4 else 1
                best = max(best, run)
            if sd < 3.0 and best >= 4:
                add("W015", 1, f"{len(lens)} sentences, length stdev {sd:.1f} words, "
                               f"longest near-identical run {best}")
        words = len(masked.split())
        if words >= 150:
            specific = len(re.findall(
                r"\b(?:19|20)\d{2}\b|\b\d[\d,]*\b|\b[A-Z][a-z]+ [A-Z][a-z]+\b", masked))
            if specific / max(words, 1) < 0.004:
                add("C006", 1, f"{words} words, {specific} specific markers "
                               f"(dates, numbers, named people/places)")
    if "ui" in categories:
        low = text.lower()
        cream = bool(re.search(r"#(?:f4f1ea|fbf9f5|faf8f4|f7f3ec|faf6f0)\b", low))
        serif = bool(re.search(r"(fraunces|playfair|instrument serif|newsreader)", low))
        clay = bool(re.search(r"#(?:d97757|c96f4a|b5651d)\b|terracotta", low))
        if cream and serif and clay:
            add("U015", 1, "cream background + editorial serif + terracotta/clay accent")
    return out

def _blank(match):
    return re.sub(r"[^\n]", " ", match.group())


def _mask_python(text):
    """Ignore literal examples. Treat CLI output in main as part of its interface."""
    lines = text.split("\n")
    # Python 3.12 split f-strings into tokens. Mask the same span on older runtimes.
    fstart = getattr(tokenize, "FSTRING_START", None)
    fend = getattr(tokenize, "FSTRING_END", None)
    depth = 0
    try:
        for token in tokenize.generate_tokens(io.StringIO(text).readline):
            if token.type == fstart:
                if depth == 0:
                    start, first = token.start
                depth += 1
                continue
            if token.type == fend:
                depth -= 1
                if depth:
                    continue
            elif token.type == tokenize.STRING and not depth:
                start, first = token.start
            else:
                continue
            end, last = token.end
            for i in range(start - 1, end):
                left = first if i == start - 1 else 0
                right = last if i == end - 1 else len(lines[i])
                lines[i] = lines[i][:left] + " " * (right - left) + lines[i][right:]
        tree = ast.parse(text)
    except (tokenize.TokenError, SyntaxError, RecursionError):
        return "\n".join(lines)
    for node in ast.walk(tree):
        main = isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == "main"
        stream = (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                  and node.func.id == "print" and any(k.arg == "file" for k in node.keywords))
        if main or stream:
            for i in range(node.lineno - 1, node.end_lineno):
                lines[i] = re.sub(r"\bprint\(", "      ", lines[i])
    return "\n".join(lines)


def _evidence_or_status(line, match, markup):
    # An operational status refers to the item in view. "Resource" is not a citation.
    if re.match(r"\s*(?:complete|loaded|downloaded|uploaded|remaining)\b",
                line[match.end():], re.I):
        return True
    return bool(re.search(r"https?://\S+|\]\([^)]+\)|\bsource\s*:\s*\S+", line, re.I)
                or re.search(r"""<a\b[^>]*\bhref\s*=\s*["']?[^'"\s>]+""", markup, re.I))


def scan_text(path, text, categories, config, *, extension=None):
    lines = text.splitlines()
    extension = (extension or os.path.splitext(path)[1]).lower()
    if extension in (".html", ".htm", ".svg"):
        markup = re.sub(r"(?is)<!--.*?-->|<(pre|code|samp|script)\b[^>]*>.*?</\1\s*>", _blank, text)
        prose = re.sub(r"(?is)<style\b[^>]*>.*?</style\s*>|<[^>]+>", _blank, markup)
    elif extension == ".py" and "code" in categories:
        markup = prose = _mask_python(text)
    else:
        markup = prose = mask_prose(text) if "writing" in categories else text
    markup_lines, prose_lines = markup.splitlines(), prose.splitlines()
    suppress = suppressed_lines(lines)
    disabled = set(config.get("disable", []))
    allow_words = {w.casefold() for w in config.get("allow_words", [])}
    findings, suppressed = [], 0
    for rule in RULES:
        if rule.category not in categories or rule.id in disabled or not rule.patterns:
            continue
        masked_lines = prose_lines if rule.category in ("writing", "content") else markup_lines
        if rule.id == "A001" and extension == ".py":
            masked_lines = lines
        for pat in rule.patterns:
            rx = re.compile(pat, re.I if rule.category in ("ui", "games") else 0)
            if rule.multiline:
                for m in rx.finditer(markup):
                    i = markup.count("\n", 0, m.start()) + 1
                    line = lines[i - 1] if i <= len(lines) else ""
                    col = m.start() - markup.rfind("\n", 0, m.start())
                    sup = suppress.get(i, set())
                    if "*" in sup or rule.id in sup:
                        suppressed += 1
                        continue
                    findings.append(Finding(
                        rule.id, rule.category, rule.severity, path, i, col,
                        line.strip()[:120], rule.title, rule.fix, rule.source))
                continue
            for i, line in enumerate(masked_lines, 1):
                for m in rx.finditer(line):
                    if rule.id == "C002" and _evidence_or_status(line, m, markup_lines[i - 1]):
                        continue
                    if allow_words and m.group(0).casefold() in allow_words:
                        continue
                    sup = suppress.get(i, set())
                    if "*" in sup or rule.id in sup:
                        suppressed += 1
                        continue
                    fix = rule.fix
                    if rule.id == "A001":
                        control = m.group()
                        fix = f"U+{ord(control):04X} {unicodedata.name(control)}. {fix}"
                    findings.append(Finding(
                        rule.id, rule.category, rule.severity, path, i,
                        m.start() + 1, lines[i - 1].strip()[:120], rule.title,
                        fix, rule.source))
    for finding in computed_checks(path, markup, prose, categories, lines):
        if finding.rule_id in disabled:
            continue
        sup = suppress.get(finding.line, set())
        if "*" in sup or finding.rule_id in sup:
            suppressed += 1
        else:
            findings.append(finding)
    # Dedupe identical rule+line hits (overlapping patterns).
    seen, uniq = set(), []
    for f in sorted(findings, key=lambda x: (x.line, x.rule_id, x.column)):
        key = (f.rule_id, f.line, f.column)
        if key not in seen:
            seen.add(key)
            uniq.append(f)
    findings = uniq
    if "A005" not in disabled:
        _add_cluster(path, findings)
    # Scoring: per-rule cap, severity overrides from config.
    sev_override = config.get("severity", {})
    for f in findings:
        f.severity = sev_override.get(f.rule_id, f.severity)
    score = score_findings(findings)
    words = max(len(text.split()), 1)
    lens = sentence_lengths(prose) if "writing" in categories else []
    metrics = {
        "words": words,
        "lines": len(lines),
        "findings": len(findings),
        "distinct_rules": len({f.rule_id for f in findings}),
        "em_dashes_per_1000_words": round(text.count("—") / words * 1000, 2),
        "sentence_length_stdev": round(statistics.pstdev(lens), 2) if len(lens) >= 2 else None,
        "specific_markers": len(re.findall(
            r"\b(?:19|20)\d{2}\b|\b\d[\d,]*\b|\b[A-Z][a-z]+ [A-Z][a-z]+\b", prose)),
    }
    return FileResult(path, categories, findings, score, metrics, suppressed)


def _add_cluster(path, findings, severity=None):
    distinct = {f.rule_id for f in findings}
    if len(distinct) >= 5:
        rule = RULE_BY_ID["A005"]
        excerpt = f"{len(distinct)} distinct tells: " + ", ".join(sorted(distinct))
        findings.append(Finding(rule.id, rule.category, severity or rule.severity,
                                path, 1, 1, excerpt, rule.title, rule.fix, rule.source))


def _apply_baseline(result, baseline):
    kept = [f for f in result.findings if f.fingerprint() not in baseline]
    cluster = next((f for f in kept if f.rule_id == "A005"), None)
    if cluster:
        kept.remove(cluster)
        _add_cluster(result.path, kept, cluster.severity)
    result.suppressed += len(result.findings) - len(kept)
    result.findings = kept
    result.metrics.update(findings=len(kept), distinct_rules=len({f.rule_id for f in kept}))
    result.score = score_findings(kept)


def _validate_settings(settings, project=False):
    """Invalid profiles must not silently select the wrong checks."""
    if not isinstance(settings, dict):
        raise ValueError("expected an object for settings")
    known = {"disable", "allow_words", "severity"}
    known.update({"profile", "profiles", "routes", "min_score", "fail_on", "ignore"}
                 if project else {"extends"})
    unknown = set(settings) - known
    if unknown:
        raise ValueError(f"unknown config fields: {', '.join(sorted(unknown))}")
    for key in ("disable", "allow_words", "ignore"):
        items = settings.get(key, [])
        if not isinstance(items, list) or any(not isinstance(v, str) or not v for v in items):
            raise ValueError(f"{key} must be a list of nonempty strings")
    severity = settings.get("severity", {})
    if not isinstance(severity, dict) or any(s not in ("advisory", "warning", "error")
                                            for s in severity.values()):
        raise ValueError("severity must map rule IDs to advisory, warning or error")
    invalid = (set(settings.get("disable", [])) | set(severity)) - RULE_BY_ID.keys()
    if invalid:
        raise ValueError(f"unknown rule IDs: {', '.join(sorted(invalid))}")


def validate_config(config):
    _validate_settings(config, project=True)
    value = config.get("min_score", 80)
    if type(value) is not int or not 0 <= value <= 100:
        raise ValueError("min_score must be an integer from 0 to 100")
    if config.get("fail_on", "error") not in ("advisory", "warning", "error", "never"):
        raise ValueError("fail_on must be advisory, warning, error or never")
    profiles, routes = config.get("profiles", {}), config.get("routes", {})
    if not isinstance(profiles, dict) or not isinstance(routes, dict):
        raise ValueError("profiles and routes must be objects")
    builtins = {"auto", *PROFILES}
    for name, settings in profiles.items():
        if not re.fullmatch(r"[a-z][a-z0-9_-]*", name) or name in builtins:
            raise ValueError(f"invalid or reserved profile name: {name}")
        _validate_settings(settings)
        base = settings.get("extends", "auto")
        if not isinstance(base, str) or base not in builtins:
            raise ValueError(f"{name} must extend a built-in profile or auto")
    if any(not glob for glob in routes):
        raise ValueError("routes require nonempty patterns")
    for name in [config.get("profile", "auto"), *routes.values()]:
        if not isinstance(name, str) or name not in builtins | profiles.keys():
            raise ValueError(f"unknown profile: {name}")
    return config


def load_config(explicit=None):
    path = explicit or ".slopgate.json"
    if not explicit and not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8-sig") as fh:
        return validate_config(json.load(fh))


def _matches(path, pattern):
    # Path patterns refer to the invocation directory. A bare glob matches a basename.
    candidate = os.path.normpath(path) if "://" not in path else path
    if os.path.isabs(path):
        try:
            candidate = os.path.relpath(path)
        except ValueError:  # Another Windows volume
            pass
    pattern = pattern.replace("\\", "/").removeprefix("./")
    target = candidate.replace(os.sep, "/") if "/" in pattern else os.path.basename(candidate)
    return fnmatch.fnmatchcase(target, pattern)


def _profile(path, requested, config, extension):
    selected = requested
    if requested == "auto":
        selected = next((name for glob, name in config.get("routes", {}).items()
                         if _matches(path, glob)), config.get("profile", "auto"))
    custom = config.get("profiles", {}).get(selected)
    if custom is not None:
        base = custom.get("extends", "auto")
        config = {
            "disable": config.get("disable", []) + custom.get("disable", []),
            "allow_words": config.get("allow_words", []) + custom.get("allow_words", []),
            "severity": {**config.get("severity", {}), **custom.get("severity", {})},
        }
    else:
        base = selected
    if base == "auto":
        categories = EXT_CATEGORIES.get(extension, PROFILES["writing"])
    elif base in PROFILES:
        categories = PROFILES[base]
    else:
        raise ValueError(f"unknown profile: {base}")
    return selected, categories, config


def scan_document(path, text, profile="auto", config=None, extension=None):
    """Scan decoded text while retaining the original display path, including URLs."""
    path = os.fspath(path)
    config = validate_config({} if config is None else config)
    if "\0" in text or not text.removeprefix("\ufeff").strip():
        raise ValueError(f"binary or empty input: {path}")
    extension = (extension or os.path.splitext(path.removesuffix(".example"))[1]).lower()
    name, categories, settings = _profile(path, profile, config, extension)
    text = text.removeprefix("\ufeff").replace("\r\n", "\n").replace("\r", "\n")
    result = scan_text(path, text, categories, settings, extension=extension)
    result.profile = name
    return result


def _linked(path):
    return os.path.islink(path) or (hasattr(os.path, "isjunction") and os.path.isjunction(path))


def _walk_error(exc):
    raise exc


def collect_paths(inputs, config, exclude_paths=()):
    """Collect files once, with stable slash-separated paths on every platform."""
    excluded = {os.path.normcase(os.path.abspath(p)) for p in exclude_paths}
    ignore = config.get("ignore", [])
    paths = {}

    def add(path, discovered=False):
        key = os.path.normcase(os.path.abspath(path))
        if key in excluded or any(_matches(path, glob) for glob in ignore):
            return
        if discovered and os.stat(path).st_size == 0:
            print(f"slopgate: skipped empty file {path}", file=sys.stderr)
            return
        paths.setdefault(key, Path(path).as_posix())

    for item in inputs:
        path = os.fspath(item)
        if path == "-":
            paths[path] = path
        elif _linked(path):
            raise ValueError(f"refusing linked input: {path}")
        elif os.path.isfile(path):
            add(path)
        elif os.path.isdir(path):
            for root, dirs, files in os.walk(path, onerror=_walk_error):
                dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS
                                 and not _linked(os.path.join(root, d)))
                for name in sorted(files):
                    if name == ".slopgate.json" or os.path.splitext(name)[1].lower() not in EXT_CATEGORIES:
                        continue
                    entry = os.path.join(root, name)
                    if not _linked(entry) and os.path.isfile(entry):
                        add(entry, discovered=True)
        else:
            raise ValueError(f"not a regular file or directory: {path}")
    return sorted(paths.values())


def _read_text(path):
    with open(path, "rb") as fh:
        raw = fh.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError(f"file exceeds {MAX_BYTES} bytes: {path}")
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"invalid UTF-8 in {path}: {exc}") from exc


def _write_clean(path, original, cleaned):
    """Replace one explicitly selected file only if the original is still intact."""
    target = Path(path)
    info = target.lstat()
    if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1
            or any(_linked(p) for p in target.absolute().parents)):
        raise ValueError(f"refusing to edit a linked file: {path}")
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as temp:
            temporary = Path(temp.name)
            temp.write(cleaned.encode("utf-8"))
        temporary.chmod(stat.S_IMODE(info.st_mode))
        if _linked(target) or target.read_bytes() != original.encode("utf-8"):
            raise ValueError(f"file changed during scan: {path}")
        os.replace(temporary, target)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def scan_paths(paths, profile="auto", config=None, *, exclude_paths=(), fix_invisible=False):
    config = validate_config({} if config is None else config)
    inputs = list(map(os.fspath, paths))
    if fix_invisible and (len(inputs) != 1 or not os.path.isfile(inputs[0])):
        raise ValueError("--fix-invisible requires one explicitly named regular file")
    results = []
    for path in collect_paths(inputs, config, exclude_paths):
        original = sys.stdin.read() if path == "-" else _read_text(path)
        text = REDUNDANT_SPACE.sub("", original) if fix_invisible else original
        display = "<stdin>" if path == "-" else path
        result = scan_document(display, text, profile, config)
        if text != original:
            _write_clean(path, original, text)
            print(f"slopgate: removed {len(original) - len(text)} zero-width spaces from {path}",
                  file=sys.stderr)
        results.append(result)
    if not results:
        raise ValueError("no scannable files")
    return results


def render_text(results, overall, gate):
    lines = []
    for res in results:
        lines.append(f"{res.path}: score {res.score}/100 ({res.grade})  "
                     f"profile {res.profile} [{', '.join(res.categories)}]  "
                     f"{len(res.findings)} finding(s), "
                     f"{res.metrics['distinct_rules']} distinct rule(s)"
                     + (f", {res.suppressed} suppressed" if res.suppressed else ""))
        for f in res.findings:
            lines.append(f"  {f.path}:{f.line}:{f.column} [{f.severity}] "
                         f"{f.rule_id} {f.title}")
            lines.append(f"      {f.excerpt}")
            lines.append(f"      fix: {f.fix}  ({f.source})")
    lines.append(f"OVERALL: {overall}/100  gate: {gate}")
    return "\n".join(lines)

def render_json(results, overall, gate):
    return json.dumps({
        "tool": "slopgate", "version": VERSION,
        "overall_score": overall, "gate": gate,
        "files": [{"path": r.path, "profile": r.profile, "score": r.score, "grade": r.grade,
                   "categories": list(r.categories), "metrics": r.metrics,
                   "suppressed": r.suppressed,
                   "findings": [f.as_dict() for f in r.findings]}
                  for r in results],
    }, indent=2)

def render_sarif(results):
    rules, seen = [], set()
    sarif_results = []
    for res in results:
        for f in res.findings:
            if f.rule_id not in seen:
                seen.add(f.rule_id)
                r = RULE_BY_ID[f.rule_id]
                rules.append({"id": r.id, "name": r.id,
                              "shortDescription": {"text": r.title},
                              "help": {"text": f"{r.fix} ({r.source})"}})
            sarif_results.append({
                "ruleId": f.rule_id,
                "level": {"error": "error", "warning": "warning",
                          "advisory": "note"}[f.severity],
                "message": {"text": f"{f.title}. Fix: {f.fix}"},
                "locations": [{"physicalLocation": {
                    "artifactLocation": {"uri": f.path},
                    "region": {"startLine": f.line, "startColumn": f.column,
                               "snippet": {"text": f.excerpt}}}}],
                "partialFingerprints": {"slopgate/v1": f.fingerprint()},
            })
    return json.dumps({
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "version": "2.1.0",
        "runs": [{"tool": {"driver": {"name": "slopgate", "version": VERSION,
                                      "rules": rules}},
                  "results": sarif_results}],
    }, indent=2)

def main(argv=None):
    ap = argparse.ArgumentParser(
        prog="slopgate",
        description="Offline checks for writing, content, code, UI and games. "
                    "Slopgate cannot determine authorship.")
    ap.add_argument("paths", nargs="*", help="files, directories, or - for stdin")
    ap.add_argument("--format", choices=("text", "json", "sarif"), default="text")
    ap.add_argument("--profile", default="auto",
                    help="auto, writing, content, code, ui, games, all or a project profile")
    ap.add_argument("--min-score", type=int, default=None,
                    help="gate fails below this overall score (default 80, or config)")
    ap.add_argument("--fail-on", choices=("error", "warning", "advisory", "never"),
                    default=None, help="lowest severity that fails the gate")
    ap.add_argument("--config", help="path to .slopgate.json")
    ap.add_argument("--baseline", help="JSON baseline file; listed findings are suppressed")
    ap.add_argument("--write-baseline", metavar="FILE",
                    help="write current findings as a baseline and exit 0")
    ap.add_argument("--fix-invisible", action="store_true",
                    help="remove redundant zero-width spaces from one named UTF-8 file")
    ap.add_argument("--list-rules", action="store_true")
    ap.add_argument("--version", action="version", version=f"slopgate {VERSION}")
    args = ap.parse_args(argv)

    if args.list_rules:
        if args.format == "json":
            print(json.dumps([{"id": r.id, "category": r.category,
                               "severity": r.severity, "weight": r.weight,
                               "cap": r.cap, "title": r.title, "fix": r.fix,
                               "source": r.source} for r in RULES], indent=2))
        else:
            for r in RULES:
                print(f"{r.id} [{r.category}/{r.severity}] {r.title} "
                      f"(weight {r.weight}, cap {r.cap}; {r.source})")
            print(f"{len(RULES)} rules")
        return 0
    if not args.paths:
        ap.error("give at least one file, directory, or - for stdin")

    try:
        config = load_config(args.config)
        if args.min_score is not None and not 0 <= args.min_score <= 100:
            raise ValueError("--min-score must be between 0 and 100")
        baseline = set()
        if args.baseline:
            with open(args.baseline, encoding="utf-8") as fh:
                entries = json.load(fh)
            if not isinstance(entries, list) or any(
                not isinstance(e, dict) or not isinstance(e.get("fingerprint"), str)
                for e in entries
            ):
                raise ValueError("bad baseline: expected a list of fingerprint objects")
            baseline = {e["fingerprint"] for e in entries}
        results = scan_paths(args.paths, args.profile, config, fix_invisible=args.fix_invisible)
        if baseline:
            for result in results:
                _apply_baseline(result, baseline)

        if args.write_baseline:
            entries = [{"fingerprint": f.fingerprint(), "rule_id": f.rule_id,
                        "path": f.path, "excerpt": f.excerpt}
                       for r in results for f in r.findings]
            with open(args.write_baseline, "w", encoding="utf-8") as fh:
                json.dump(entries, fh, indent=2)
            print(f"slopgate: wrote {len(entries)} baseline entries to "
                  f"{args.write_baseline}", file=sys.stderr)
            return 0
    except (OSError, ValueError) as exc:
        print(f"slopgate: {exc}", file=sys.stderr)
        return 2

    overall = overall_score(results)
    min_score = args.min_score if args.min_score is not None \
        else int(config.get("min_score", 80))
    fail_on = args.fail_on or config.get("fail_on", "error")
    rank = {"advisory": 1, "warning": 2, "error": 3}
    worst = max((rank[f.severity] for r in results for f in r.findings), default=0)
    failed = overall < min_score or (
        fail_on != "never" and worst >= rank[fail_on])
    gate = "FAIL" if failed else "PASS"
    print({"text": render_text, "json": render_json,
           "sarif": lambda r, o, g: render_sarif(r)}[args.format](
               results, overall, gate))
    return 1 if failed else 0

if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    sys.exit(main())
