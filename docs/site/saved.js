// The rulebook stores only IDs. Titles and links always come from this guide.
(() => {
  const opener = document.getElementById("saved");
  const book = document.createElement("dialog");
  if (!opener || !book.showModal) return;
  book.id = "rulebook";
  book.setAttribute("aria-labelledby", "book-title");
  book.innerHTML = `
    <div class="book-heading">
      <h2 id="book-title">Your rulebook</h2>
      <button class="quiet book-close" type="button" autofocus>Close</button>
    </div>
    <p class="book-note"></p>
    <div class="book-list"></div>
    <div class="book-empty">
      <p>Choose <strong>Save</strong> beside a rule or example to keep it here.</p>
      <a href="#rules">Find a rule</a>
      <a href="#gallery">Browse examples</a>
    </div>`;
  document.body.append(book);
  const list = book.querySelector(".book-list");
  const close = book.querySelector(".book-close");
  const key = "connoisseurship:saved:v1";
  const items = new Map();
  let tabOnly = false;

  function read() {
    let raw;
    try {
      raw = localStorage.getItem(key);
    } catch {
      tabOnly = true;
    }
    try {
      const ids = JSON.parse(raw || "[]");
      if (Array.isArray(ids)) return new Set(ids.filter(id => items.has(id)));
    } catch {
      // An unreadable list should never block access to the guide.
    }
    return new Set();
  }

  function setSaved(id, keep) {
    if (keep) saved.add(id);
    else saved.delete(id);
    if (!tabOnly) {
      try {
        localStorage.setItem(key, JSON.stringify([...saved]));
      } catch {
        tabOnly = true;
      }
    }
    refresh();
  }

  const mark = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  mark.setAttribute("aria-hidden", "true");
  mark.setAttribute("viewBox", "0 0 16 20");
  mark.innerHTML = '<path d="M2 2h12v16l-6-4-6 4Z"/>';
  const total = document.createElement("span");
  opener.prepend(mark);
  opener.append(total);
  opener.setAttribute("aria-haspopup", "dialog");
  opener.setAttribute("aria-controls", book.id);
  opener.hidden = false;
  for (const article of document.querySelectorAll(".rule, .edit")) {
    const id = article.id;
    const rule = article.matches(".rule");
    const title = article.querySelector(rule ? "summary samp" : "h3").textContent;
    const button = document.createElement("button");
    button.type = "button";
    button.className = "save-item";
    button.append(mark.cloneNode(true), document.createTextNode(""));
    button.addEventListener("click", () => setSaved(id, !saved.has(id)));
    article.querySelector(".references").prepend(button);
    items.set(id, {rule, title, button});
  }

  function refresh() {
    opener.dataset.count = saved.size;
    total.textContent = saved.size;
    total.hidden = !saved.size;
    for (const [id, {rule, button}] of items) {
      const active = saved.has(id);
      let label = rule ? "Save rule" : "Save example";
      if (active) label = tabOnly ? "Saved in this tab" : "Saved";
      button.setAttribute("aria-pressed", String(active));
      button.title = active ? "Remove from your rulebook" : "Add to your rulebook";
      if (button.lastChild.data !== label) button.lastChild.data = label;
    }
    book.querySelector(".book-note").textContent = tabOnly
      ? "Storage unavailable. Your list lasts until you reload or close this tab."
      : "Saved in this browser on this device.";
    book.querySelector(".book-empty").hidden = Boolean(saved.size);
    list.hidden = !saved.size;
    if (book.open) renderList();
  }

  function renderList() {
    const focus = [...list.querySelectorAll("button")].indexOf(document.activeElement);
    list.replaceChildren();
    for (const rules of [true, false]) {
      const ids = [...saved].reverse().filter(id => items.get(id).rule === rules);
      if (!ids.length) continue;
      const heading = document.createElement("h3");
      heading.textContent = rules ? "Rules" : "Examples";
      const group = document.createElement("ul");
      list.append(heading, group);
      for (const id of ids) {
        const row = document.createElement("li");
        const link = document.createElement("a");
        link.href = "#" + id;
        link.textContent = (rules ? id + " · " : "") + items.get(id).title;
        const remove = document.createElement("button");
        remove.type = "button";
        remove.dataset.remove = id;
        remove.textContent = "Remove";
        remove.setAttribute("aria-label", "Remove " + link.textContent);
        remove.addEventListener("click", () => setSaved(id, false));
        row.append(link, remove);
        group.append(row);
      }
    }
    if (focus !== -1) {
      const remaining = list.querySelectorAll("button");
      (remaining[Math.min(focus, remaining.length - 1)] || close).focus();
    }
  }

  let saved = read();
  refresh();
  window.addEventListener("storage", event => {
    if (tabOnly || (event.key !== key && event.key !== null)) return;
    saved = read();
    refresh();
  });
  opener.addEventListener("click", () => {
    renderList();
    book.showModal();
    list.scrollTop = 0;
  });
  close.addEventListener("click", () => book.close());
  book.addEventListener("click", event => {
    // Close before the guide's link handler moves focus to the chosen item.
    if (event.target.closest("a") && !event.ctrlKey && !event.metaKey && !event.shiftKey && !event.altKey) {
      book.close();
    } else if (event.target === book) {
      const rect = book.getBoundingClientRect();
      if (event.clientX < rect.left || event.clientX > rect.right ||
          event.clientY < rect.top || event.clientY > rect.bottom) book.close();
    }
  });
})();
