// The underlying disclosures and all examples are readable without JavaScript.
const one = selector => document.querySelector(selector);
const all = selector => [...document.querySelectorAll(selector)];
const byId = id => document.getElementById(id);

function enableChoices() {
  const verdict = byId("verdict");
  const notes = verdict.querySelector("details");
  notes.querySelector("summary").hidden = true;
  byId("prompt").hidden = false;
  for (const row of all(".draft")) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "draft";
    button.setAttribute("aria-pressed", "false");
    button.append(...row.childNodes);
    row.replaceWith(button);
    button.addEventListener("click", () => {
      for (const draft of all(".draft")) {
        draft.setAttribute("aria-pressed", String(button === draft));
      }
      one(".ledger").classList.add("answered");
      byId("prompt").hidden = true;
      byId("decision").textContent = button.querySelector("b").textContent === "A"
        ? "A is shorter. I’d send B." : "I’d send B, too.";
      notes.open = true;
      if (verdict.getBoundingClientRect().bottom > innerHeight) {
        verdict.scrollIntoView({block: "nearest"});
      }
    });
  }
}

const edits = all(".edit");
const disciplines = all(".gallery nav a");
function showEdit(edit) {
  for (const article of edits) article.hidden = article !== edit;
  for (const link of disciplines) {
    if (link.hash === "#" + edit.id) link.setAttribute("aria-current", "true");
    else link.removeAttribute("aria-current");
  }
}

const form = byId("filters");
const {search, category, level} = form.elements;
const initialFilters = {search: "", category: "", level: "", expanded: false};
const more = byId("more");
const clear = form.querySelector("[type=reset]");
const rules = all(".rule");
const mobile = matchMedia("(max-width: 50rem)");
const tools = one(".search-tools");
const index = byId("rules");
const searchText = rules.map(rule =>
  (rule.dataset.category + " " + rule.textContent).replace(/\s+/g, " ").toLowerCase()
);

function showFilters(expanded) {
  const count = Number(!!category.value) + Number(!!level.value);
  byId("refine").hidden = mobile.matches && !expanded;
  more.setAttribute("aria-expanded", String(expanded));
  more.textContent = expanded ? "Done" : count ? "Filters (" + count + ")" : "Filters";
  clear.hidden = !search.value && !count;
}

function showMatches() {
  const words = search.value.toLowerCase().trim().split(/\s+/);
  let matches = 0;
  rules.forEach((rule, i) => {
    rule.hidden = Boolean(
      (category.value && rule.dataset.category !== category.value) ||
      (level.value && rule.dataset.level !== level.value) ||
      !words.every(word => searchText[i].includes(word))
    );
    if (!rule.hidden) matches += 1;
  });
  byId("matches").textContent = matches === 0 ? "No matches. Try a shorter phrase."
    : matches === rules.length ? matches + " rules"
    : matches + " of " + rules.length + " rules";
}

// Keep typed phrases local to this tab. Share only stable fragment IDs.
function snapshot() {
  return {
    edit: one(".edit:not([hidden])").id,
    search: search.value, category: category.value, level: level.value,
    expanded: more.getAttribute("aria-expanded") === "true",
    y: scrollY
  };
}

function remember() {
  history.replaceState(snapshot(), "");
}

function setFilterValues(state) {
  search.value = state.search;
  category.value = state.category;
  level.value = state.level;
  showFilters(Boolean(state.expanded));
  showMatches();
}

function focusAt(element) {
  if (!element.matches("summary, a, [tabindex]")) element.tabIndex = -1;
  element.focus({preventScroll: true});
}

function keepSelectorVisible(target) {
  // WebKit can scroll to the article fragment after popstate. Wait for
  // that scroll before restoring the selector above the chosen example.
  requestAnimationFrame(() => {
    if (location.hash !== "#" + target.id) return;
    const nav = one(".gallery nav");
    if (nav.getBoundingClientRect().top < 0) {
      nav.scrollIntoView({block: "start"});
      remember();
    }
  });
}

function openTarget(target, state, keepPosition = false) {
  const isEdit = target.matches(".edit");
  const isDetail = target.matches(".rule, .chapter");
  const edit = isEdit ? target : target.id === "gallery" ? edits[0] : byId(state.edit) || edits[0];
  showEdit(edit);
  setFilterValues(state);
  for (const item of all(".rule[open], .chapter[open]")) {
    if (item !== target) item.open = false;
  }
  if (isDetail) {
    if (target.hidden) setFilterValues(initialFilters);
    target.open = true;
  }

  if (keepPosition) return;
  if (isEdit || target.id === "gallery") keepSelectorVisible(target);
  if (Number.isFinite(state.y)) {
    window.scrollTo(0, state.y);
    if (isEdit || target.id === "gallery") {
      focusAt(one(".gallery a[aria-current]"));
    } else if (isDetail) {
      focusAt(target.querySelector("summary"));
    } else if (target === index) {
      focusAt(search);
    }
    return;
  }
  const destination = isEdit ? byId("gallery") : target;
  if (target.id !== "top") {
    const heading = destination.querySelector("h1, h2");
    focusAt(isDetail ? target.querySelector("summary") : heading || destination);
  }
  destination.scrollIntoView({block: "start"});
}

function navigate(target, keepPosition = false) {
  const hash = "#" + target.id;
  remember();
  if (hash !== location.hash) history.pushState(null, "", hash);
  const state = {...snapshot(), y: undefined};
  if (target.matches(".rule")) state.expanded = false;
  openTarget(target, state, keepPosition);
  remember();
}

function updateSearch() {
  // Editing while reading a specific rule starts a new search. Back reopens it.
  if (location.hash !== "#rules") {
    history.pushState(null, "", "#rules");
  }
  for (const rule of all(".rule[open]")) rule.open = false;
  showFilters(more.getAttribute("aria-expanded") === "true");
  const pinned = tools.getBoundingClientRect().top <= 0;
  showMatches();
  if (pinned) {
    // A reader who typed halfway down the list should see the first match.
    const lead = index.querySelector(".lead").getBoundingClientRect();
    window.scrollTo(0, scrollY + lead.bottom);
  }
  remember();
}

form.hidden = false;
more.addEventListener("click", () => {
  showFilters(more.getAttribute("aria-expanded") !== "true");
});
mobile.addEventListener("change", () => showFilters(false));
form.addEventListener("input", updateSearch);
form.addEventListener("submit", event => {
  event.preventDefault();
  const found = rules.filter(rule => !rule.hidden);
  if (found.length === 1) navigate(found[0]);
  else if (found.length) {
    focusAt(found[0].querySelector("summary"));
    found[0].scrollIntoView({block: "start"});
  }
});
form.addEventListener("reset", event => {
  event.preventDefault();
  setFilterValues(initialFilters);
  updateSearch();
  search.focus({preventScroll: true});
});

// Update the URL on selection, including keyboard activation of a summary.
// Leave modified clicks and links out of the guide to the browser.
document.addEventListener("click", event => {
  if (event.defaultPrevented || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  const link = event.target.closest('a[href^="#"]');
  if (link) {
    const target = byId(link.hash.slice(1));
    if (!target) return;
    event.preventDefault();
    navigate(target, link.matches(".gallery nav a"));
    return;
  }
  const summary = event.target.closest(".rule > summary, .chapter > summary");
  if (!summary) return;
  event.preventDefault();
  const item = summary.parentElement;
  if (item.open) {
    item.open = false;
    history.replaceState(snapshot(), "", item.matches(".rule") ? "#rules" : "#chapters");
  } else {
    navigate(item);
  }
});

function restore() {
  const target = byId(location.hash.slice(1)) || byId("top");
  openTarget(target, history.state || initialFilters);
  remember();
}

function copyControl(button, getText) {
  const label = button.textContent;
  let timer;
  button.hidden = false;
  button.setAttribute("aria-live", "polite");
  button.addEventListener("click", async () => {
    const text = getText();
    try {
      await navigator.clipboard.writeText(text);
      button.textContent = "Copied";
      clearTimeout(timer);
      timer = setTimeout(() => { button.textContent = label; }, 1800);
    } catch {
      // Offline files and browsers with clipboard access disabled.
      window.prompt("Select and copy", text);
    }
  });
}

for (const rule of rules) {
  const button = rule.querySelector(".copy-rule");
  button.previousElementSibling.hidden = true;
  copyControl(button, () => "https://connoisseurship.newton-carter.workers.dev/#" + rule.id);
}

const host = byId("host");
host.hidden = false;
one('label[for="host"]').hidden = false;
host.addEventListener("change", () => {
  byId("client").textContent = host.value;
});
for (const command of all(".command")) {
  const button = command.querySelector("button");
  button.setAttribute("aria-label", "Copy " + button.parentElement.firstChild.textContent.split(" · ")[0]);
  copyControl(button, () => command.querySelector("code").textContent);
}

const dispatch = one(".dispatch");
if (dispatch) {
  const message = dispatch.parentElement.querySelector("samp");
  const initial = {message: message.textContent, label: dispatch.textContent};
  dispatch.hidden = false;
  dispatch.addEventListener("click", () => {
    const expanded = dispatch.getAttribute("aria-expanded") === "true";
    dispatch.setAttribute("aria-expanded", String(!expanded));
    message.textContent = expanded ? initial.message : "Elm Street · Sample delivery on time";
    dispatch.textContent = expanded ? initial.label : "Show delayed deliveries";
  });
}

enableChoices();
one(".edits").setAttribute("aria-live", "polite");
history.scrollRestoration = "manual";
window.addEventListener("popstate", restore);
window.addEventListener("hashchange", () => {
  if (!history.state) restore();
});
restore();
