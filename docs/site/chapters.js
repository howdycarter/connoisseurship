// Save the last section, never user-entered text. A fresh link always wins.
(() => {
  const chapters = document.querySelector(".chapters");
  const key = "connoisseurship.reading";
  const position = key + ".tab";
  const resume = document.createElement("p");
  const link = document.createElement("a");
  const forget = document.createElement("button");
  resume.className = "chapter-resume";
  resume.hidden = true;
  forget.type = "button";
  forget.textContent = "Clear reading position";
  forget.setAttribute("aria-live", "polite");
  resume.append(link, forget);
  chapters.prepend(resume);

  function showResume(heading) {
    if (!heading?.matches(".chapter-body :is(h4, h5, h6)")) return;
    const name = heading.closest(".chapter").querySelector("summary b").textContent;
    link.href = "#" + heading.id;
    link.textContent = "Resume " + name + " · " + heading.textContent;
    resume.hidden = false;
  }
  let storage;
  try {
    storage = localStorage;
    showResume(document.getElementById(storage.getItem(key)));
  } catch {
    storage = null;
  }
  forget.addEventListener("click", () => {
    try {
      storage?.removeItem(key);
    } catch {
      forget.textContent = "Couldn’t clear this position. Try again";
      return;
    }
    resume.hidden = true;
    link.removeAttribute("href");
    chapters.querySelector("summary").focus();
  });

  let visibleOutline;
  function closeOutline() {
    if (!visibleOutline) return;
    visibleOutline.querySelector("button").setAttribute("aria-expanded", "false");
    visibleOutline.querySelector("ol").hidden = true;
    visibleOutline = null;
  }
  document.addEventListener("click", event => {
    if (!event.target.closest(".chapter-contents button")) closeOutline();
  }, true);
  document.addEventListener("focusin", event => {
    if (!visibleOutline?.contains(event.target)) closeOutline();
  });
  document.addEventListener("keydown", event => {
    if (visibleOutline && event.key === "Escape") {
      visibleOutline.querySelector("button").focus();
      closeOutline();
    }
  });

  for (const chapter of chapters.querySelectorAll(".chapter")) {
    const nav = chapter.querySelector(".chapter-contents");
    const button = nav.querySelector("button");
    const outline = nav.querySelector("ol");
    const links = [...outline.querySelectorAll("a")];
    const targets = links.map(a => document.getElementById(a.hash.slice(1)));
    const counter = nav.querySelector(".reading-count");
    let current = -1;
    outline.hidden = true;
    button.hidden = false;
    nav.classList.add("running");
    button.addEventListener("click", () => {
      const opening = outline.hidden;
      closeOutline();
      if (opening) {
        visibleOutline = nav;
        button.setAttribute("aria-expanded", "true");
        outline.hidden = false;
        const selected = links[Math.max(0, current)];
        outline.scrollTop = selected.offsetTop - outline.clientHeight / 2;
        if (outline.getBoundingClientRect().bottom > innerHeight) nav.scrollIntoView();
      }
    });

    function track() {
      const bounds = chapter.getBoundingClientRect();
      if (bounds.top >= innerHeight || bounds.bottom <= 0) return;
      const progress = Math.min(1, Math.max(0, -bounds.top / Math.max(1, bounds.height - innerHeight)));
      nav.style.setProperty("--progress", progress);
      const percent = Math.round(progress * 100) + "%";
      if (counter.textContent !== percent) counter.textContent = percent;
      const line = nav.getBoundingClientRect().bottom + 24;
      let index = targets.length - 1;
      while (index > 0 && targets[index].getBoundingClientRect().top > line) index--;
      if (index === current) return;
      links[current]?.removeAttribute("aria-current");
      links[index].setAttribute("aria-current", "location");
      current = index;
      nav.querySelector(".reading-title").textContent = links[index].textContent;
      if (!index) return;
      try {
        storage?.setItem(key, targets[index].id);
      } catch {
        // The in-page resume link remains usable until the tab closes.
        storage = null;
      }
      showResume(targets[index]);
    }
    function measure() {
      // Only horizontal scrollers need a tab stop. The phone layout stacks
      // cells into long, static rows that should be read in document order.
      for (const table of chapter.querySelectorAll(".chapter-table")) {
        if (table.scrollWidth > table.clientWidth) table.tabIndex = 0;
        else table.removeAttribute("tabindex");
      }
      track();
    }
    chapter.addEventListener("toggle", () => {
      if (chapter.open) {
        measure();
        window.addEventListener("scroll", track, {passive: true});
        window.addEventListener("resize", measure);
      } else {
        if (visibleOutline === nav) closeOutline();
        window.removeEventListener("scroll", track);
        window.removeEventListener("resize", measure);
      }
    });
  }

  // Keep an exact offset only for reloads in this tab. Its chapter can move
  // when an example above changes, so measure from the chapter itself.
  window.addEventListener("pagehide", () => {
    const chapter = document.getElementById(location.hash.slice(1))?.closest(".chapter[open]");
    if (!chapter) return;
    const bounds = chapter.getBoundingClientRect();
    if (bounds.top < 0 && bounds.bottom > 0) {
      try {
        sessionStorage.setItem(position, JSON.stringify([location.hash, bounds.top]));
      } catch {
        // Fall back to the linked heading in browsers without session storage.
        return;
      }
    }
  });
  window.addEventListener("pageshow", () => {
    let saved;
    try {
      saved = sessionStorage.getItem(position);
      sessionStorage.removeItem(position);
      saved = JSON.parse(saved);
    } catch {
      return;
    }
    if (!Array.isArray(saved) || performance.getEntriesByType("navigation")[0]?.type !== "reload") return;
    const [hash, top] = saved;
    requestAnimationFrame(() => {
      const chapter = document.getElementById(location.hash.slice(1))?.closest(".chapter[open]");
      if (!chapter || hash !== location.hash || !Number.isFinite(top) || -top >= chapter.offsetHeight) return;
      window.scrollBy(0, chapter.getBoundingClientRect().top - top);
    });
  });
})();
