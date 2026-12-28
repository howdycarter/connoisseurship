(() => {
  // This function runs unchanged in the worker and in the CLI parity tests.
  // Use snippet semantics (no extension), as in the gallery. Offsets are UTF-16
  // positions for setSelectionRange; a finding without a span applies globally.
  function scan({text, profile, registry}) {
    const {rules, profiles} = registry;
    const groups = profiles[profile];
    const blank = span => span.replace(/[^\n]/g, " ");
    const prose = groups.includes("writing");
    const masked = prose ? text.replace(/```[^]*?```/g, blank)
      .replace(/`[^`\n]+`/g, blank).replace(/^>.*$/gm, blank) : text;
    const lines = masked.split(/[\n\r\v\f\x1c-\x1e\u0085\u2028\u2029]/);
    const ignore = new Map();
    text.split("\n").forEach((raw, index) => {
      const directive = raw.match(/slopgate:\s*ignore\b([A-Z0-9, ]*)/);
      if (!directive) return;
      const ids = directive[1].split(",").map(id => id.trim()).filter(Boolean);
      for (const line of [index + 1, index + 2]) {
        if (!ignore.has(line)) ignore.set(line, []);
        ignore.get(line).push(...(ids.length ? ids : ["*"]));
      }
    });
    const findings = [];
    const seen = new Set();
    const counts = new Map();
    function add(id, line = 1, start = 0, end = 0) {
      const skipped = ignore.get(line);
      if (skipped && (skipped.includes("*") || skipped.includes(id))) return;
      const key = id + "-" + start;
      if (seen.has(key)) return;
      seen.add(key);
      counts.set(id, counts.has(id) ? counts.get(id) + 1 : 1);
      findings.push({id, line, start, end});
    }

    function sourced(line, end) {
      return /^\s*(?:complete|loaded|downloaded|uploaded|remaining)\b/i.test(line.slice(end))
        || /https?:\/\/\S+|\]\([^)]+\)|\bsource\s*:\s*\S+|<a\b[^>]*\bhref\s*=\s*["']?[^'"\s>]+/i.test(line);
    }
    for (const [id, rule] of Object.entries(rules)) {
      if (!groups.includes(rule.category)) continue;
      for (const [pattern, flags] of rule.patterns) {
        const regex = new RegExp(pattern, flags);
        let offset = 0, number = 0;
        for (const line of rule.multiline ? [masked] : lines) {
          number++;
          for (const hit of line.matchAll(regex)) {
            const start = offset + hit.index;
            const end = start + hit[0].length;
            if (id === "C002" && sourced(line, end - offset)) continue;
            const row = rule.multiline ? masked.slice(0, start).split("\n").length : number;
            add(id, row, start, end);
          }
          offset += line.length + 1;
        }
      }
    }

    // Computed checks mirror slopgate.computed_checks. Compare population
    // dispersion as squared values to avoid rounding near the threshold.
    if (prose) {
      const words = part => Array.from(part.matchAll(/\S+/g)).length;
      const lengths = masked.replace(/^\s*[#>*-].*$/gm, " ").split(/[.!?]+\s+/)
        .map(words).filter(n => n >= 3);
      let total = 0, squares = 0, run = 1, best = 1;
      lengths.forEach((n, i) => {
        total += n;
        squares += n * n;
        run = Math.abs(n - lengths[i - 1]) <= 4 ? run + 1 : 1;
        best = Math.max(best, run);
      });
      const size = lengths.length;
      if (size >= 6 && best >= 4 && squares * size - total ** 2 < 9 * size ** 2) add("W015");
      const count = words(masked);
      if (count >= 150) {
        const specifics = masked.match(/\b(?:19|20)\d{2}\b|\b\d[\d,]*\b|\b[A-Z][a-z]+ [A-Z][a-z]+\b/g);
        if (!specifics || specifics.length / count < .004) add("C006");
      }
    }
    if (groups.includes("ui") && /#(?:f4f1ea|fbf9f5|faf8f4|f7f3ec|faf6f0)\b/i.test(masked)
      && /fraunces|playfair|instrument serif|newsreader/i.test(masked)
      && /#(?:d97757|c96f4a|b5651d)\b|terracotta/i.test(masked)) add("U015");

    findings.sort((a, b) => a.line - b.line || a.id.localeCompare(b.id) || a.start - b.start);
    if (counts.size >= 5) {
      counts.set("A005", 1);
      findings.push({id: "A005", line: 1, start: 0, end: 0});
    }
    let score = 100;
    for (const [id, count] of counts) {
      score -= rules[id].weight * Math.min(count, rules[id].cap);
    }
    return {score: Math.max(0, score), findings};
  }

  if (typeof document === "undefined") {
    module.exports = scan;
    return;
  }
  const get = id => document.getElementById("check-" + id);
  const registry = JSON.parse(get("patterns").content.textContent);
  const limit = 8000;
  // Only the static scanner is executable. Send pasted material as structured
  // data, and give each check a time budget even on pathological input.
  const source = "self.onmessage = e => self.postMessage((" + scan.toString() + ")(e.data))";
  window.checkDraft = async (text, profile = "writing") => {
    if (text.length > limit) throw new RangeError("Shorten the excerpt to 8,000 characters.");
    const url = URL.createObjectURL(new Blob([source], {type: "text/javascript"}));
    let worker, timer;
    try {
      worker = new Worker(url);
      return await new Promise((resolve, reject) => {
        worker.onmessage = event => resolve(event.data);
        worker.onerror = () => reject(new Error("Scanner unavailable"));
        timer = setTimeout(() => reject(new Error("Scan took too long")), 2000);
        worker.postMessage({text, profile, registry});
      });
    } finally {
      clearTimeout(timer);
      if (worker) worker.terminate();
      URL.revokeObjectURL(url);
    }
  };

  const draft = get("draft"), profile = get("profile"), compare = get("compare");
  const findings = get("findings"), clear = get("clear");
  const original = get("original"), baseline = get("baseline");
  const score = get("score"), status = get("status");
  let pending, sequence = 0;

  // Leave native text editing, selection and scrolling to the textarea.
  // Paint only the backgrounds in an inert layer with the same line wrapping.
  const highlights = get("highlights");
  function syncScroll() {
    highlights.scrollTop = draft.scrollTop;
    highlights.scrollLeft = draft.scrollLeft;
  }
  function syncSize() {
    const scrollbar = draft.offsetWidth - draft.clientWidth - 2 * draft.clientLeft;
    highlights.style.right = Math.max(0, scrollbar) + "px";
    // If the browser wraps differently, rely on the linked findings alone.
    const aligned = Math.abs(highlights.scrollHeight - draft.scrollHeight) <= 1;
    highlights.style.visibility = aligned ? "visible" : "hidden";
    syncScroll();
  }
  draft.addEventListener("scroll", syncScroll);
  new ResizeObserver(syncSize).observe(draft);

  function highlight(text, ordered) {
    const layer = document.createDocumentFragment();
    let cursor = 0;
    for (const hit of ordered) {
      const {start, end} = hit;
      if (!end) continue;
      if (end > cursor) {
        if (start > cursor) layer.append(text.slice(cursor, start));
        const mark = document.createElement("mark");
        mark.textContent = text.slice(Math.max(start, cursor), end);
        layer.append(mark);
        cursor = end;
      }
      // A match wholly inside another one shares the existing highlight.
      hit.mark = layer.lastChild;
    }
    if (!cursor) return;
    layer.append(text.slice(cursor));
    if (text.endsWith("\n")) layer.append("\n");
    highlights.replaceChildren(layer);
    syncSize();
  }

  // Selecting a range doesn't reliably scroll a textarea to it. Keep the
  // selected line in view even if the keyboard opens after the tap.
  let selected;
  function revealSelection() {
    if (!selected || document.activeElement !== draft ||
        draft.selectionStart !== selected.start || draft.selectionEnd !== selected.end) return;
    const field = draft.getBoundingClientRect();
    syncScroll();
    const mark = selected.mark;
    const rect = mark.getBoundingClientRect();
    // Android can wrap the textarea and its mirror differently at large
    // system text sizes. Map the match to the editable field's scroll range.
    const ratio = draft.scrollHeight / highlights.scrollHeight;
    const center = (highlights.scrollTop + rect.top - field.top + rect.height / 2) * ratio;
    if (rect.height && (ratio !== 1 || rect.top < field.top || rect.bottom > field.bottom)) {
      draft.scrollTop = center - field.height / 2;
      syncScroll();
    }
    const viewport = window.visualViewport;
    const top = viewport ? viewport.pageTop - scrollY : 0;
    const height = viewport?.height ?? innerHeight;
    const target = field.height <= height ? field : mark.getClientRects()[0] || field;
    if (target.top < top || target.bottom > top + height) {
      window.scrollBy(0, target.top - top - Math.max(0, (height - target.height) / 2));
    }
  }
  draft.addEventListener("blur", () => { selected = null; });
  window.visualViewport?.addEventListener("resize", revealSelection);

  function describe(hit, count) {
    const rule = document.getElementById(hit.id);
    const row = document.createElement("div");
    const link = document.createElement("a");
    link.href = "#" + hit.id;
    link.textContent = hit.id + " · " + rule.querySelector("summary samp").textContent;
    const fix = document.createElement("p");
    fix.textContent = rule.querySelector(".rule-body p samp").textContent;
    if (hit.end > hit.start) {
      const jump = document.createElement("button");
      jump.type = "button";
      const mark = document.createElement("mark");
      const excerpt = draft.value.slice(hit.start, hit.end);
      mark.textContent = hit.id === "A001" ? "U+" + excerpt.codePointAt(0).toString(16).toUpperCase()
        : excerpt.length > 64 ? excerpt.slice(0, 63) + "…" : excerpt;
      jump.append("Line " + hit.line + " · ", mark);
      if (count > 1) jump.append(" and " + (count - 1) + " more");
      jump.title = "Select the match in your draft";
      jump.addEventListener("click", () => {
        draft.focus();
        draft.setSelectionRange(hit.start, hit.end);
        selected = hit;
        requestAnimationFrame(revealSelection);
      });
      row.append(jump);
    }
    row.append(link, fix);
    return row;
  }

  function report({score: points, findings: hits}) {
    score.textContent = points;
    get("result").hidden = false;
    compare.disabled = false;
    const passages = hits.filter(hit => hit.end > hit.start).length;
    const whole = hits.length - passages;
    const counts = [];
    if (passages) counts.push(passages + (passages === 1 ? " text match" : " text matches"));
    if (whole) counts.push(whole + (whole === 1 ? " finding for the whole draft" : " findings for the whole draft"));
    const hint = passages ? " Select a highlight to edit it." : "";
    const first = new Set(hits.map(hit => hit.id)).size < hits.length ? " First match per rule." : "";
    status.textContent = hits.length
      ? counts.join(" and ") + "." + first + hint
      : "No matches. Which detail will your reader act on?";
    // The engine returns line and rule order. Review the draft in reading
    // order, with whole-document findings after the individual passages.
    const ordered = hits.slice().sort((a, b) =>
      Number(!a.end) - Number(!b.end) || a.start - b.start);
    highlight(draft.value, ordered);
    const grouped = new Map();
    for (const hit of ordered) {
      if (!grouped.has(hit.id)) grouped.set(hit.id, []);
      grouped.get(hit.id).push(hit);
    }
    for (const matches of grouped.values()) {
      findings.append(describe(matches[0], matches.length));
    }
  }

  function update(delay = 180) {
    selected = null;
    const text = draft.value;
    const version = ++sequence;
    clearTimeout(pending);
    get("count").textContent = text.length.toLocaleString("en-US");
    get("example").hidden = !!text || !!original.textContent;
    get("result").hidden = true;
    score.textContent = "";
    clear.hidden = !text && !original.textContent;
    compare.disabled = !original.textContent;
    findings.replaceChildren();
    highlights.replaceChildren();
    status.textContent = "";
    const tooLong = text.length > limit;
    draft.setAttribute("aria-invalid", String(tooLong));
    get("error").textContent = tooLong ? "Shorten the excerpt to 8,000 characters." : "";
    get("pending").hidden = true;
    if (tooLong) return;
    if (!text.trim()) {
      if (original.textContent) status.textContent = "Type a revision to compare it with the original.";
      else if (text) status.textContent = "Add a few words to check your draft.";
      return;
    }
    get("pending").hidden = false;
    pending = setTimeout(async () => {
      try {
        const review = await window.checkDraft(text, profile.value);
        if (version === sequence) report(review);
      } catch {
        if (version === sequence) {
          get("error").textContent = "Couldn’t check this draft. Try a shorter excerpt or run Slopgate locally.";
        }
      } finally {
        if (version === sequence) get("pending").hidden = true;
      }
    }, delay);
  }

  function revision(active) {
    original.textContent = active ? draft.value : "";
    baseline.textContent = active ? score.textContent : "";
    get("history").hidden = get("before").hidden = !active;
    get("history").open = false;
    get("score-label").textContent = active ? "Revision" : "Score";
    get("label").textContent = active ? "Your revision" : "Your draft";
    profile.disabled = active;
    compare.textContent = active ? "Finish comparison" : "Start a revision";
    clear.textContent = active ? "Clear both" : "Clear";
    compare.disabled = !active && !score.textContent;
    draft.focus();
  }
  compare.addEventListener("click", () => revision(!original.textContent));
  clear.addEventListener("click", () => {
    revision(false);
    draft.value = "";
    update();
  });
  get("sample").addEventListener("click", () => {
    profile.value = "writing";
    draft.value = get("example").querySelector("samp").textContent;
    update(0);
    draft.focus();
  });
  draft.addEventListener("input", () => update());
  profile.addEventListener("change", () => update(0));
  get("bench").hidden = false;
  update();
})();
