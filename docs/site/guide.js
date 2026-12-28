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
const searchHint = search.placeholder;
const initialFilters = {search: "", category: "", level: "", expanded: false};
const more = byId("more");
const clear = form.querySelector("[type=reset]");
const rules = all(".rule");
const mobile = matchMedia("(max-width: 50rem)");
const tools = one(".search-tools");
const index = byId("rules");
// Index the material a rule teaches. Control labels like "Copy link" repeat
// on every row and would drown out searches for those words.
const searchText = rules.map(rule => {
  const fields = rule.querySelectorAll("summary, .rule-body > p, dd, .references > span");
  return [rule.dataset.category, ...Array.from(fields, field => field.textContent)]
    .join(" ").replace(/\s+/g, " ").toLowerCase();
});

function measureTools() {
  // Keep the full label for assistive technology even when the hint is short.
  const fontSize = parseFloat(getComputedStyle(search).fontSize);
  const compact = search.clientWidth < 12 * fontSize;
  search.placeholder = compact ? "Search" : searchHint;
  // A software keyboard may resize the visual viewport only. Let a tall
  // toolbar scroll away instead of covering the result the reader chose.
  const available = window.visualViewport?.height || innerHeight;
  index.classList.toggle("short-view", available < 12 * fontSize);
  tools.classList.toggle("tall", tools.offsetHeight > available / 2);
  const height = getComputedStyle(tools).position === "sticky" ? tools.offsetHeight : 0;
  index.style.setProperty("--toolbar", height + "px");
}

function makeRoomForResults() {
  if (!mobile.matches || document.activeElement !== search) return;
  const viewport = window.visualViewport;
  // Compare positions in the same space as getBoundingClientRect. Safari
  // can include the keyboard's pan in scrollY as well as offsetTop.
  const top = viewport ? viewport.pageTop - scrollY : 0;
  const bottom = top + (viewport?.height ?? innerHeight);
  const bounds = tools.getBoundingClientRect();
  const first = rules.find(rule => !rule.hidden && rule.parentElement.open);
  const end = first ? first.querySelector("summary").getBoundingClientRect().bottom : bounds.bottom;
  if (bounds.top < top || end > bottom) tools.scrollIntoView({block: "start"});
}

const groups = all(".rule-group");
const startState = {...initialFilters, closed: groups.map(group => group.id)};
const closedGroups = () => groups.filter(group => !group.open).map(group => group.id);
let beforeSearch = startState.closed;
const jump = byId("jump");
const groupLinks = all("#jump a");
const fold = byId("fold-groups");

function updateGroupLabel() {
  // Release the toolbar after the index so it cannot sit over the last
  // controls when a reader tabs back into the section.
  const bounds = index.getBoundingClientRect();
  tools.classList.toggle("released", bounds.bottom <= 0);
  if (bounds.bottom <= 0 || bounds.top > innerHeight) return;
  const edge = tools.getBoundingClientRect().bottom;
  const current = groups.find(group => !group.hidden && group.getBoundingClientRect().bottom > edge + 1);
  const name = current && current.getBoundingClientRect().top < edge - 1
    ? current.querySelector("b").textContent : "Jump to";
  if (jump.firstElementChild.textContent !== name) jump.firstElementChild.textContent = name;
}

function updateFoldLabel() {
  fold.textContent = groups.every(group => group.open) ? "Collapse all" : "Expand all";
  updateGroupLabel();
}

window.addEventListener("scroll", updateGroupLabel, {passive: true});
for (const group of groups) group.addEventListener("toggle", updateFoldLabel);
fold.addEventListener("click", () => {
  const open = groups.some(group => !group.open);
  for (const group of groups) group.open = open;
  jump.open = false;
  navigate(index);
});
jump.addEventListener("keydown", event => {
  if (event.key === "Escape") {
    jump.open = false;
    jump.firstElementChild.focus();
  }
});
document.addEventListener("click", event => {
  if (!jump.contains(event.target) || event.target.closest("#jump a")) jump.open = false;
});
document.addEventListener("focusin", event => {
  if (!jump.contains(event.target)) jump.open = false;
});

// Reverse tabbing or dismissing the keyboard can leave the focused
// summary underneath sticky controls. Wait for the browser to scroll.
function revealFocus(target) {
  if (!index.contains(target) || tools.contains(target)) return;
  requestAnimationFrame(() => {
    if (target !== document.activeElement || getComputedStyle(tools).position !== "sticky") return;
    const gap = target.getBoundingClientRect().top - tools.getBoundingClientRect().bottom;
    if (gap < 7 && tools.getBoundingClientRect().top <= 0) window.scrollBy(0, gap - 7);
  });
}
index.addEventListener("focusin", event => revealFocus(event.target));

function showFilters(expanded) {
  const count = Number(!!category.value) + Number(!!level.value);
  byId("refine").hidden = mobile.matches && !expanded;
  more.setAttribute("aria-expanded", String(expanded));
  more.textContent = expanded ? "Done" : count ? "Filters (" + count + ")" : "Filters";
  clear.hidden = !search.value && !count;
  fold.hidden = !clear.hidden;
  measureTools();
}

function showMatches(closed = []) {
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
  groups.forEach((group, i) => {
    const count = group.querySelectorAll(".rule:not([hidden])").length;
    groupLinks[i].hidden = group.hidden = count === 0;
    group.open = !closed.includes(group.id);
    group.querySelector("summary span").textContent = count + (count === 1 ? " rule" : " rules");
    group.querySelector("summary code").hidden = !clear.hidden;
  });
  jump.hidden = groups.filter(group => !group.hidden).length < 2;
  updateFoldLabel();
  byId("matches").textContent = matches === 0 ? "No matches. Try a shorter phrase."
    : matches === rules.length ? matches + " rules"
    : matches + " of " + rules.length + " rules";
  measureTools();
}

// Keep typed phrases local to this tab. Share only stable fragment IDs.
function snapshot() {
  return {
    edit: one(".edit:not([hidden])").id,
    closed: closedGroups(), beforeSearch,
    search: search.value, category: category.value, level: level.value,
    expanded: more.getAttribute("aria-expanded") === "true",
    y: scrollY
  };
}

function remember() {
  history.replaceState(snapshot(), "");
}

function setFilterValues(state) {
  beforeSearch = state.beforeSearch || startState.closed;
  search.value = state.search;
  category.value = state.category;
  level.value = state.level;
  showFilters(Boolean(state.expanded));
  showMatches(state.closed);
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
  const isDetail = target.matches(".rule, .rule-group, .chapter");
  const chapter = target.closest(".chapter");
  const edit = isEdit ? target : target.id === "gallery" ? edits[0] : byId(state.edit) || edits[0];
  showEdit(edit);
  setFilterValues(state);
  for (const item of all(".rule[open], .chapter[open]")) {
    if (item !== target && item !== chapter) item.open = false;
  }
  if (chapter) chapter.open = true;
  if (isDetail) {
    if (target.hidden) setFilterValues(initialFilters);
    if (target.matches(".rule")) target.closest(".rule-group").open = true;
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
    } else if (chapter) {
      focusAt(target);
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
  if (target.matches(".rule, .rule-group")) state.expanded = false;
  openTarget(target, state, keepPosition);
  remember();
}

function updateSearch() {
  // Return to the reader's chosen groups when the last filter is removed.
  if (clear.hidden) beforeSearch = closedGroups();
  // Editing while reading a specific rule starts a new search. Back reopens it.
  if (location.hash !== "#rules") {
    history.pushState(null, "", "#rules");
  }
  for (const rule of all(".rule[open]")) rule.open = false;
  showFilters(more.getAttribute("aria-expanded") === "true");
  const pinned = tools.getBoundingClientRect().top <= 0;
  showMatches(clear.hidden ? beforeSearch : []);
  if (pinned) {
    // A reader who typed halfway down the list should see the first match.
    const lead = index.querySelector(".lead").getBoundingClientRect();
    window.scrollTo(0, scrollY + lead.bottom);
  }
  makeRoomForResults();
  remember();
}

form.hidden = false;
new ResizeObserver(measureTools).observe(tools);
window.visualViewport?.addEventListener("resize", () => {
  const wasShort = index.classList.contains("short-view") || tools.classList.contains("tall");
  measureTools();
  makeRoomForResults();
  if (wasShort) revealFocus(document.activeElement);
});
search.addEventListener("focus", () => requestAnimationFrame(makeRoomForResults));
more.addEventListener("click", () => {
  showFilters(more.getAttribute("aria-expanded") !== "true");
});
mobile.addEventListener("change", () => showFilters(false));
form.addEventListener("input", updateSearch);
form.addEventListener("submit", event => {
  event.preventDefault();
  showFilters(false);
  remember();
  const found = rules.filter(rule => !rule.hidden);
  if (found.length === 1) navigate(found[0]);
  else if (found.length) {
    found[0].closest(".rule-group").open = true;
    focusAt(found[0].querySelector("summary"));
    found[0].scrollIntoView({block: "start"});
  }
});
form.addEventListener("reset", event => {
  event.preventDefault();
  search.value = category.value = level.value = "";
  more.setAttribute("aria-expanded", "false");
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
  openTarget(target, history.state || startState);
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
