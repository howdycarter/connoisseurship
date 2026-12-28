// All examples and rule disclosures remain readable with scripting disabled.
const articles = [...document.querySelectorAll(".edit")];
const disciplines = document.querySelectorAll(".gallery nav a");
const forms = document.querySelector("#filters");
const results = document.querySelector("#matches");
const rules = [...document.querySelectorAll(".rule")];
const host = document.querySelector("#host");

host.hidden = false;
document.querySelector('label[for="host"]').hidden = false;
host.addEventListener("change", () => {
  document.querySelector("#client").textContent = host.value;
});

const searchText = rules.map(rule => {
  const display = rule.textContent.replace(/\s+/g, " ");
  return (rule.dataset.category + " " + display).toLowerCase();
});

function showMatches() {
  const {search, category, level} = forms.elements;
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
  results.textContent = matches
    ? matches + " of " + rules.length + " rules"
    : "No matches. Clear the filters or try a shorter phrase.";
}

forms.hidden = false;
forms.addEventListener("submit", event => event.preventDefault());
forms.addEventListener("input", showMatches);
forms.addEventListener("reset", event => {
  event.preventDefault();
  for (const field of forms.querySelectorAll("input, select")) field.value = "";
  showMatches();
});
showMatches();

function showEdit(active) {
  articles.forEach(article => { article.hidden = article !== active; });
  for (const link of disciplines) {
    if (link.hash === "#" + active.id) link.setAttribute("aria-current", "true");
    else link.removeAttribute("aria-current");
  }
}

function followLocation() {
  const target = document.getElementById(location.hash.slice(1));
  if (!target) return;
  if (target.classList.contains("rule")) {
    if (target.hidden) forms.reset();
    target.open = true;
    target.querySelector("summary").focus({preventScroll: true});
  } else if (target.classList.contains("edit")) {
    showEdit(target);
    target.focus({preventScroll: true});
  } else return;
  target.scrollIntoView({block: "start"});
}

// Keep the example selector in view when switching disciplines on a phone.
for (const link of disciplines) {
  link.addEventListener("click", event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    if (link.hash !== location.hash) history.pushState(null, "", link.hash);
    showEdit(document.getElementById(link.hash.slice(1)));
  });
}
document.querySelector(".edits").setAttribute("aria-live", "polite");
showEdit(articles[0]);
window.addEventListener("hashchange", followLocation);
followLocation();
