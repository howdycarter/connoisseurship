// Keep the drafts in their own textareas, even when readers change disciplines.
(() => {
  const heading = document.getElementById("examples-heading");
  const bar = document.createElement("div");
  bar.className = "practice-heading";
  const toggle = document.createElement("button");
  toggle.id = "practice-toggle";
  toggle.type = "button";
  toggle.innerHTML = `<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.4"
    stroke-linejoin="round" aria-hidden="true"><path d="M2 17 3 12 14 1 18 5 7 16Z M3 12 7 16 M11 4 15 8 M10 18H19"/></svg>Try editing first`;
  toggle.setAttribute("aria-pressed", "false");
  heading.before(bar);
  bar.append(heading, toggle);

  // The reference is a short, fixed example. Align words and punctuation
  // in order, keeping significant spaces and line breaks from code samples.
  function difference(left, right, yours, theirs) {
    // Attach leading whitespace to its word. Otherwise, two unrelated
    // sentences line up on every space and split one change into many.
    const tokens = text => text.match(/\s*(?:[\p{L}\p{N}_]+|\S)|\s+$/gu);
    const a = tokens(left);
    const b = tokens(right);
    const lengths = Array.from({length: a.length + 1}, () => new Uint16Array(b.length + 1));
    for (let i = a.length - 1; i >= 0; i--) {
      for (let j = b.length - 1; j >= 0; j--) {
        lengths[i][j] = a[i] === b[j] ? 1 + lengths[i + 1][j + 1]
          : Math.max(lengths[i + 1][j], lengths[i][j + 1]);
      }
    }

    // Use plain text even when a reader writes HTML for the dispatch board.
    const mark = (container, words) => {
      if (!words.length) return;
      const change = document.createElement("mark");
      const phrase = words.join("");
      // Don't paint a strip of ink on the previous line when a word wraps.
      const gap = /^ \S/.test(phrase) ? 1 : 0;
      if (gap) container.append(" ");
      change.textContent = phrase.slice(gap);
      container.append(change);
    };
    yours.replaceChildren();
    theirs.replaceChildren();
    let i = 0, j = 0;
    while (i < a.length || j < b.length) {
      const start = i, other = j;
      while (a[i] !== b[j]) {
        if (j === b.length || (i < a.length && lengths[i + 1][j] >= lengths[i][j + 1])) i++;
        else j++;
      }
      mark(yours, a.slice(start, i));
      mark(theirs, b.slice(other, j));
      if (i < a.length) {
        yours.append(a[i++]);
        theirs.append(b[j++]);
      }
    }
  }

  function exercise(article) {
    const example = article.querySelector("dl");
    const [before, after] = [...example.querySelectorAll("dd code")].map(el => el.textContent);
    const notes = [...article.querySelectorAll(":scope > p:not(.brief)")];
    const panel = document.createElement("div");
    panel.hidden = true;
    panel.className = "practice";
    panel.innerHTML = `
      <div class="practice-tools">
        <label>Your edit</label>
        <button type="button" class="reset-edit quiet" disabled>Restore original</button>
      </div>
      <textarea autocomplete="off" spellcheck="false" rows="4"></textarea>
      <div class="practice-tools">
        <button type="button" class="compare-edit">Compare edits</button>
        <span role="status">This draft stays in this tab.</span>
      </div>
      <div class="practice-result" tabindex="-1" hidden>
        <h4>Compare the choices</h4>
        <p class="practice-legend"></p>
        <div class="practice-diff">
          <div><b>Your edit</b><pre></pre></div>
          <div><b>Editor’s version</b><pre></pre></div>
        </div>
        <p class="practice-score" role="status"></p>
        <div class="practice-note"></div>
        <button type="button" class="revise-edit quiet">Keep editing</button>
      </div>`;
    example.before(panel);
    const draft = panel.querySelector("textarea");
    draft.id = article.id + "-draft";
    panel.querySelector("label").htmlFor = draft.id;
    draft.value = before;
    draft.rows = Math.max(4, before.split("\n").length);
    const reset = panel.querySelector(".reset-edit");
    const compare = panel.querySelector(".compare-edit");
    const hint = panel.querySelector(".practice-tools span");
    const privacy = hint.textContent;
    hint.id = draft.id + "-hint";
    draft.setAttribute("aria-describedby", hint.id);
    const comparison = panel.querySelector(".practice-result");
    const legend = panel.querySelector(".practice-legend");
    const score = panel.querySelector(".practice-score");
    const [yours, theirs] = panel.querySelectorAll(".practice-diff pre");
    for (const note of notes) panel.querySelector(".practice-note").append(note.cloneNode(true));

    let undo;
    function update() {
      comparison.hidden = true;
      const tooLong = draft.value.length > 8000;
      compare.disabled = tooLong || !draft.value.trim();
      const message = tooLong ? "Shorten the draft to 8,000 characters." : privacy;
      if (hint.textContent !== message) hint.textContent = message;
      reset.disabled = draft.value === before && undo === undefined;
      reset.textContent = undo === undefined ? "Restore original" : "Undo restore";
    }
    draft.addEventListener("input", () => {
      undo = undefined;
      update();
    });
    reset.addEventListener("click", () => {
      if (undo === undefined) {
        undo = draft.value;
        draft.value = before;
      } else {
        draft.value = undo;
        undo = undefined;
      }
      update();
      draft.focus();
    });
    panel.querySelector(".revise-edit").addEventListener("click", () => {
      draft.focus();
      panel.scrollIntoView({block: "start"});
    });
    compare.addEventListener("click", async () => {
      const value = draft.value;
      if (!value.trim() || value.length > 8000) return;
      difference(value, after, yours, theirs);
      yours.parentElement.hidden = value === after;
      legend.textContent = value === after ? "Your wording matches the editor’s."
        : value === before ? "You kept the original. Highlights show the editor’s changes."
        : "Highlights show where the versions differ.";
      comparison.hidden = false;
      score.textContent = "Checking your edit…";
      comparison.focus({preventScroll: true});
      if (panel.offsetHeight + 48 <= innerHeight) panel.scrollIntoView({block: "nearest"});
      else comparison.scrollIntoView({block: "start"});
      const profile = article.dataset.profile;
      try {
        const scan = await window.checkDraft(value, profile);
        if (draft.value !== value) return;
        score.textContent = "Your Slopgate score · " + profile + " · " + scan.score + "/100";
        for (const id of new Set(scan.findings.map(item => item.id))) {
          const link = document.createElement("a");
          link.href = "#" + id;
          link.textContent = id;
          score.append(" ", link);
        }
      } catch {
        if (draft.value === value) score.textContent = "Slopgate couldn’t score this draft.";
      }
    });
    return active => {
      panel.hidden = !active;
      example.hidden = active;
      for (const note of notes) note.hidden = active;
    };
  }

  const exercises = [...document.querySelectorAll(".edit")].map(exercise);
  toggle.addEventListener("click", () => {
    const active = toggle.getAttribute("aria-pressed") !== "true";
    toggle.setAttribute("aria-pressed", String(active));
    for (const show of exercises) show(active);
  });
})();
