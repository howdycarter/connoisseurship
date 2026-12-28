// Optional browser checks. The guide and the Python test suite need no npm packages.
const assert = require("node:assert/strict");
const {readFileSync} = require("node:fs");
const {resolve} = require("node:path");
const {pathToFileURL} = require("node:url");
const {chromium} = require("playwright-core");
const axe = require("axe-core");
const catalog = require("./catalog.cjs");
const mobile = require("./mobile.cjs");
const examples = require("../rule_examples.json");

const file = resolve(__dirname, "../../../docs/index.html");
const live = "https://connoisseurship.newton-carter.workers.dev/";
const url = process.argv.includes("--live") ? live : pathToFileURL(file).href;

async function audit(page, where) {
  const violations = await page.evaluate(async () => {
    const result = await axe.run(document, {
      runOnly: {type: "tag", values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]}
    });
    return result.violations.map(v => [v.id, v.nodes[0].target, v.nodes[0].failureSummary]);
  });
  assert.deepEqual(violations, [], where + ": " + JSON.stringify(violations));
}

async function practice({page, find, click, fits}) {
  await click("#practice-toggle");
  assert.equal(await find("#practice-toggle").getAttribute("aria-pressed"), "true");
  for (const link of await find(".gallery nav a").all()) {
    await click(link);
    const edit = find(".edit:visible");
    const field = edit.locator(".practice textarea");
    const [original, reference] = await edit.locator("dl pre code").allTextContents();
    assert.ok(await edit.locator("dl").isHidden());
    assert.equal(await field.inputValue(), original);
    const revision = '<b id="my-words">Catch the last ferry.</b>';
    await field.fill(revision);
    await click(edit.locator(".compare-edit"));
    await edit.locator(".practice-score").filter({hasText: "/100"}).waitFor();
    assert.deepEqual(await edit.locator(".practice-diff pre").allTextContents(), [revision, reference]);
    assert.equal(await find("#my-words").count(), 0, "revision became markup");
    await fits();
    if (await link.getAttribute("href") === "#example-empty-dispatch") {
      await audit(page, "Compare edits");
    }
    await field.fill("One bell left.");
    assert.ok(await edit.locator(".practice-result").isHidden());
    await click(edit.locator(".reset-edit"));
    assert.equal(await field.inputValue(), original);
  }
  await click("#practice-toggle");
  assert.ok(await find(".edit:visible dl").isVisible());
}

async function playground({page, find, click, fits}) {
  const field = find("#check-draft");
  const score = number => page.waitForFunction(value =>
    document.getElementById("check-score").textContent.trim() === value, String(number));
  await click('header a[href="#check"]');
  await click("#check-sample");
  await find("#check-findings mark").first().waitFor();
  const sample = await field.inputValue();
  assert.match(await find("#check-status").innerText(), /5 text matches and 1 finding for the whole draft/);
  const offsets = (await find("#check-findings mark").allTextContents()).map(text => sample.indexOf(text));
  assert.deepEqual(offsets, [...offsets].sort((a, b) => a - b), "highlights should follow draft order");
  const matches = find("#check-findings > div:has(button)");
  assert.equal(await matches.count(), 5);
  assert.ok(await matches.evaluateAll(rows => rows.every(row =>
    row.querySelector("button").getBoundingClientRect().height >= 44)), "keep full-size match targets");
  if (page.viewportSize().width >= 1440) {
    const findings = await find("#check-findings").boundingBox();
    const result = await find("#check-result").boundingBox();
    assert.ok(result.y > (await field.boundingBox()).y && result.x < findings.x,
      "the score should sit under the draft beside long reports");
    assert.ok(findings.y + findings.height <= page.viewportSize().height,
      "the text matches and whole-draft finding should all fit beside the draft");
  }
  const layer = find("#check-highlights");
  assert.equal(await layer.textContent(), sample);
  assert.ok(await layer.locator("mark").first().isVisible());
  await field.fill(("<b>" + examples.W002.positive + "</b>\n").repeat(60));
  await layer.locator("mark").first().waitFor();
  assert.equal(await layer.locator("b").count(), 0);
  await field.evaluate(el => { el.scrollTop = 250; });
  await page.waitForFunction(() => document.querySelector("#check-highlights").scrollTop === 250);
  await click("#check-clear");
  assert.equal(await layer.textContent(), "");
  assert.equal(await field.inputValue(), "");
  await field.fill("a".repeat(8001));
  assert.equal(await field.getAttribute("aria-invalid"), "true");
  assert.equal(await find("#check-compare").isDisabled(), true);
  await find("#check-profile").selectOption("all");
  await field.fill(examples.W002.positive + "\n" + examples.U009.positive);
  await find('#check-findings a[href="#W002"]').waitFor();
  await find('#check-findings a[href="#U009"]').waitFor();
  for (const id of ["G006", "K005", "U009", "W002"]) {
    await find("#check-profile").selectOption(examples[id].profile);
    await field.fill(examples[id].positive);
    await find('#check-findings a[href="#' + id + '"]').first().waitFor();
    await fits();
  }
  await score(98);
  await click("#check-findings mark");
  assert.equal(await field.evaluate(el => el.value.slice(el.selectionStart, el.selectionEnd)),
    await find("#check-findings mark").textContent());
  await click("#check-compare");
  assert.equal(await find("#check-original").textContent(), examples.W002.positive);
  await field.fill(examples.W002.negative);
  await score(100);
  assert.equal(await find("#check-baseline").textContent(), "98");
  await fits();
  await audit(page, "Draft comparison");
  await click("#check-clear");
  assert.equal(await field.inputValue(), "");
  assert.equal(await find("#check-original").textContent(), "");
  assert.ok(await find("#check-history").isHidden());
}

async function bookmarks({page, find, click, fits}) {
  await click('.gallery a[href="#example-ferry-bell"]');
  await click("#example-ferry-bell .save-item");
  await page.goto(url + "#W002", {timeout: 30000});
  await click("#W002 .save-item");
  assert.equal(await find("#saved").getAttribute("data-count"), "2");
  await click("#saved");
  await fits();
  await audit(page, "Saved rulebook");
  await page.keyboard.press("Escape");
  assert.ok(await find("#rulebook").isHidden());
  await page.reload({timeout: 30000});
  assert.equal(await find("#W002 .save-item").getAttribute("aria-pressed"), "true");
  await click("#saved");
  await click('#rulebook a[href="#example-ferry-bell"]');
  assert.ok(await find("#rulebook").isHidden());
  assert.equal(await find("#example-ferry-bell .save-item").getAttribute("aria-pressed"), "true");
  await click("#example-ferry-bell .save-item");
  await click("#saved");
  await click('#rulebook button[data-remove="W002"]');
  assert.ok(await find("#rulebook .book-empty").isVisible());
  await click("#rulebook .book-close");
}

async function chapterLinks({page, find, click, fits}) {
  const contents = ".chapter[open] .chapter-contents";
  const section = "#chapter-foundations-gestalt-how-perception-groups";
  await click(contents + " button");
  await fits();
  await audit(page, "Chapter contents");
  await click(contents + ' a[href="' + section + '"]');
  assert.equal(new URL(page.url()).hash, section);
  await find(section + ":focus").waitFor();
  const heading = await find(section).boundingBox();
  const bar = await find(contents).boundingBox();
  assert.ok(heading.y >= bar.y + bar.height && heading.y < page.viewportSize().height);

  const resume = '.chapter-resume a[href="' + section + '"]';
  await find(resume).waitFor({state: "attached"});
  await click(contents + ' > a[href="#chapters"]');
  assert.ok(await find(section).isHidden());
  await page.reload({timeout: 30000});
  await click(resume);
  await find(section + ":focus").waitFor();
  const offset = await find(section).evaluate(heading => {
    window.scrollBy(0, 275);
    return heading.getBoundingClientRect().top;
  });
  await page.reload({timeout: 30000});
  await page.waitForFunction(([selector, y]) =>
    Math.abs(document.querySelector(selector).getBoundingClientRect().top - y) < 2, [section, offset]);
  await click(contents + ' > a[href="#chapters"]');
  await click(".chapter-resume button");
  assert.ok(await find(".chapter-resume").isHidden());
}

async function withoutStorage({page, click, find}) {
  await page.addInitScript(() => {
    Object.defineProperty(window, "localStorage", {
      get() { throw new DOMException("Blocked", "SecurityError"); }
    });
  });
  await page.reload({timeout: 30000});
  await click('.gallery a[href="#example-ferry-bell"]');
  await click("#example-ferry-bell .save-item");
  await click("#saved");
  assert.match(await find("#rulebook .book-note").innerText(), /this tab/);
  await click('#rulebook a[href="#example-ferry-bell"]');
  assert.ok(await find("#example-ferry-bell").isVisible());
}

async function journey(browser, width, height, javaScriptEnabled) {
  const phone = width < 600;
  const context = await browser.newContext({
    viewport: {width, height}, isMobile: phone, hasTouch: phone, javaScriptEnabled,
  });
  try {
    const page = await context.newPage();
    const find = selector => page.locator(selector);
    const errors = [];
    page.on("pageerror", e => errors.push(e.message));
    page.on("requestfailed", r => errors.push(r.url()));
    page.on("request", r => {
      if (!r.isNavigationRequest() && /^https?:/.test(r.url())) errors.push("Unexpected request " + r.url());
    });
    page.setDefaultTimeout(8000);
    const click = async selector => {
      const item = typeof selector === "string" ? find(selector) : selector;
      if (phone) await item.tap();
      else await item.click();
    };
    const top = selector => find(selector).evaluate(e => e.getBoundingClientRect().top);
    const fits = async () => assert.ok(await page.evaluate(() =>
      document.documentElement.scrollWidth <= innerWidth + 1), "overflow at " + page.url());

    const ui = {page, find, click, fits};
    if (javaScriptEnabled) {
      await page.addInitScript({content: axe.source});
      // Keep copy checks off the system clipboard, including after reloads.
      await page.addInitScript(() => {
        Object.defineProperty(navigator, "clipboard", {
          value: {writeText: async text => { window.lastCopy = text; }}
        });
      });
    }
    const response = await page.goto(url, {timeout: 30000});
    if (url === live) {
      assert.equal(response.status(), 200);
      assert.ok((await response.body()).equals(readFileSync(file)), "live file differs");
    }
    await fits();
    assert.equal(await find(".chapter").count(), 10);
    assert.equal(await find(".rule:visible").count(), javaScriptEnabled ? 0 : 76);
    if (!javaScriptEnabled) {
      assert.equal(await find(".edit:visible").count(), 10);
      await click("#verdict summary");
      assert.ok(await find("#decision").isVisible());
      await click("#chapter-games > summary");
      assert.ok(await find("#chapter-games h3").first().isVisible());
      await click("#W002 summary");
      assert.ok(await find("#W002 a").isVisible());
      await fits();
      assert.deepEqual(errors, []);
      console.log(width, "no-script guide passed");
      return;
    }

    await audit(page, "Opening");
    const choices = find("button.draft");
    assert.equal(await choices.count(), 2);
    assert.ok((await choices.last().boundingBox()).y < height);
    await click(choices.first());
    assert.equal(await choices.first().getAttribute("aria-pressed"), "true");
    const verdict = await find("#decision").innerText();
    await choices.last().press("Space");
    assert.notEqual(await find("#decision").innerText(), verdict);
    await click('#verdict a[href="#example-ferry-bell"]');

    const links = await find(".gallery nav a").all();
    assert.equal(links.length, 10);
    if (phone) {
      const rows = await find(".gallery nav a").evaluateAll(items => items.map(a => a.offsetTop));
      assert.equal(new Set(rows).size, 2);
      assert.equal(rows.filter(y => y === rows[0]).length, 5);
    }
    for (const link of links) {
      const target = await link.getAttribute("href");
      await click(link);
      assert.equal(new URL(page.url()).hash, target);
      assert.equal(await find(".edit:visible").count(), 1);
      assert.ok(await find(target).isVisible());
      await fits();
      if (target === "#example-empty-dispatch") {
        await click(".dispatch");
        assert.equal(await find(".dispatch").getAttribute("aria-expanded"), "true");
        await click(".dispatch");
        await click(find(".edit:visible .source summary").last());
        assert.ok(await find(".edit:visible .source[open] pre").isVisible());
      }
      if (target === "#example-split-times") {
        await click('.edit:visible a[href="#U003"]');
        await page.goBack();
        assert.equal(new URL(page.url()).hash, target);
        await find(target).waitFor();
        // The guide restores the selector on the frame after the browser's fragment scroll.
        await page.evaluate(() => new Promise(requestAnimationFrame));
        const nav = await find(".gallery nav").boundingBox();
        assert.ok(nav && nav.y >= -1 && nav.y + nav.height <= height,
          "Back should keep the full example selector in view");
      }
    }

    await practice(ui);
    await playground(ui);
    await click('header a[href="#rules"]');
    const input = find("input[type=search]");
    const y = await top("input[type=search]");
    assert.equal(await find(".rule-group:visible").count(), 6);
    await click("#fold-groups");
    assert.equal(await find(".rule:visible").count(), 76);
    const first = await top("#W001");
    if (phone) assert.ok(first < 260, "mobile search obscures results");
    await input.fill("W002");
    const shift = Math.abs((await top("input[type=search]")) - y);
    assert.ok(shift < 2, "search moved " + shift + "px");
    await input.press("Enter");
    assert.equal(new URL(page.url()).hash, "#W002");
    await click("#W002 .copy-rule");
    assert.equal(await page.evaluate(() => window.lastCopy), live + "#W002");
    await audit(page, "Rule");
    await page.goBack();
    assert.equal(await input.inputValue(), "W002");
    assert.equal(await find(".rule:visible").count(), 1);
    await click("#filters [type=reset]");
    if (phone) await click("#more");
    await find("[name=category]").selectOption("games");
    assert.equal(await find(".rule:visible").count(), 8);
    await input.fill("W002");
    assert.match(await find("#matches").innerText(), /No matches/);
    await click("#filters [type=reset]");
    await click("#G007 summary");
    await input.fill("W002");
    await click("#W002 summary");
    assert.equal(new URL(page.url()).hash, "#W002");
    await page.goBack();
    assert.equal(await input.inputValue(), "W002");
    await page.goBack();
    await find("#G007[open]").waitFor();
    assert.equal(await find(".rule:visible").count(), 76);
    await catalog(page, phone);

    await click('header a[href="#chapters"]');
    for (const chapter of await find(".chapter").all()) {
      await click(chapter.locator(":scope > summary"));
      assert.ok(await chapter.locator("h3").first().isVisible());
      await fits();
    }
    await audit(page, "Chapter");
    for (const host of ["claude", "gemini", "copilot", "codex"]) {
      await find("#host").selectOption(host);
      assert.equal(await find("#client").innerText(), host);
      const preview = find(".command pre[aria-live] code");
      assert.equal(await preview.textContent(),
        "python tools/install_skill.py " + host + " --project ../my-project --dry-run");
      assert.ok(await preview.locator("span").evaluateAll(parts => parts.length === 3 && parts.every(part =>
        part.getBoundingClientRect().height <= Math.ceil(parseFloat(getComputedStyle(part).lineHeight)))),
        "keep install options together");
    }
    for (const command of await find(".command").all()) {
      await click(command.locator("button"));
      assert.equal(await page.evaluate(() => window.lastCopy), await command.locator("code").textContent());
    }
    await page.reload({timeout: 30000});
    await find("#chapter-foundations[open]").waitFor();
    await bookmarks(ui);
    await click("#chapter-foundations > summary");
    await chapterLinks(ui);
    await withoutStorage(ui);
    assert.deepEqual(errors, []);
    console.log(width, "passed. First rule at", Math.round(first), "px. Search shift", shift, "px.");
  } finally {
    await context.close();
  }
}

async function main() {
  const browser = await chromium.launch({channel: "chrome"});
  try {
    for (const [width, height] of [[1440, 960], [390, 844]]) {
      await journey(browser, width, height, true);
      await journey(browser, width, height, false);
    }
    const page = await browser.newPage({viewport: {width: 390, height: 844}, isMobile: true, hasTouch: true});
    page.setDefaultTimeout(8000);
    await page.goto(url, {timeout: 30000});
    await mobile(page);
    console.log("Large text and reduced phone viewport passed");
  } finally {
    await browser.close();
  }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
