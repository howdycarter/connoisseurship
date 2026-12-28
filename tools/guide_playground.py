"""Embed the scanner's own rules and examples in the offline editing desk."""
from html import escape
import json
from pathlib import Path
import re

import slopgate


def browser_pattern(pattern, category):
    """Translate the Python regexp features used in the registry to ECMAScript."""
    # Python includes international letters and numbers in word boundaries.
    word = r"[\p{L}\p{N}_]"
    boundary = rf"(?:(?<!{word})(?={word})|(?<={word})(?!{word}))"
    flags = "gu"
    if category in ("ui", "games") or pattern.startswith("(?i)"):
        flags += "i"
    if pattern.startswith("(?m)"):
        flags += "m"
    source = pattern.removeprefix("(?i)").removeprefix("(?m)")
    source = source.replace(r'\"', '"')  # Invalid identity escape in Unicode mode.
    source = re.sub(r"\\U([0-9A-Fa-f]{8})", lambda m: chr(int(m[1], 16)), source)
    source = source.replace(r"\b", boundary).replace(r"\w", word).replace(r"\d", r"\p{Nd}")
    return source, flags


def registry():
    rules = {rule.id: {
        "category": rule.category, "cap": rule.cap, "weight": rule.weight,
        "multiline": rule.multiline,
        "patterns": [browser_pattern(p, rule.category) for p in rule.patterns],
    } for rule in slopgate.RULES}
    return {"profiles": slopgate.PROFILES, "rules": rules}


def playground_html():
    pairs = Path(__file__).with_name("tests") / "rule_examples.json"
    sample = json.loads(pairs.read_text(encoding="utf-8"))["A005"]["positive"]
    patterns = json.dumps(registry(), separators=(",", ":"))
    return f"""
    <section class="wrap block" id="check" aria-labelledby="check-heading">
      <h2 id="check-heading">Check your own draft</h2>
      <noscript>Turn on JavaScript to check a draft here or <a href="#install">run Slopgate locally</a>.</noscript>
      <div id="check-bench" hidden>
        <p class="lead" id="check-help">Slopgate checks up to 8,000 characters as you type.
          The guide never uploads or saves your drafts.</p>
        <div class="check-desk">
          <div class="check-work">
            <div class="check-editor">
              <div class="check-bar">
                <label for="check-draft" id="check-label">Your draft</label>
                <label for="check-profile"><span>Profile</span>
                  <select id="check-profile">
                    <option value="writing">Writing &amp; content</option>
                    <option value="games">Games</option>
                    <option value="ui">UI</option>
                    <option value="code">Code</option>
                    <option value="all">All rules</option>
                  </select>
                </label>
              </div>
              <div class="check-paper">
                <div id="check-highlights" aria-hidden="true"></div>
                <textarea id="check-draft" rows="6" autocomplete="off" spellcheck="false"
                  aria-describedby="check-help check-error" placeholder="Paste or type here"></textarea>
              </div>
              <div class="check-bar">
                <button type="button" id="check-compare" disabled>Start a revision</button>
                <span id="check-count" title="Characters in this draft">0</span>
                <button type="button" class="quiet" id="check-clear" hidden>Clear</button>
              </div>
              <p id="check-error" role="alert"></p>
              <details id="check-history" hidden>
                <summary>View original</summary>
                <pre id="check-original"></pre>
              </details>
            </div>
            <div class="check-report">
              <p id="check-pending" aria-hidden="true" hidden>Checking your draft…</p>
              <div id="check-example">
                <h3>Try a ferry notice</h3>
                <p><samp>{escape(sample)}</samp></p>
                <button type="button" class="quiet" id="check-sample">Check this sample</button>
              </div>
              <div role="status" aria-atomic="true">
                <div class="check-bar" id="check-result" hidden>
                  <span id="check-before" hidden>Original <b id="check-baseline"></b><small>/100</small></span>
                  <span><span id="check-score-label">Score</span> <b id="check-score"></b><small>/100</small></span>
                </div>
                <p id="check-status"></p>
              </div>
            </div>
          </div>
          <div id="check-findings"></div>
        </div>
        <p class="check-note">This checks plain snippets with the default rules.
          For file types and project settings, <a href="#install">run the command line tool</a>.</p>
      </div>
      <template id="check-patterns"><code>{escape(patterns, quote=False)}</code></template>
    </section>
    """
