// Optional browser checks. The guide and the Python test suite need no npm packages.
const assert = require("node:assert/strict");
const {readFileSync} = require("node:fs");
const {resolve} = require("node:path");
const {pathToFileURL} = require("node:url");
const {chromium} = require("playwright-core");
const axe = require("axe-core");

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
    page.setDefaultTimeout(8000);
    const click = async selector => {
      const item = typeof selector === "string" ? find(selector) : selector;
      if (phone) await item.tap();
      else await item.click();
    };
    const top = selector => find(selector).evaluate(e => e.getBoundingClientRect().top);
    const fits = async () => assert.ok(await page.evaluate(() =>
      document.documentElement.scrollWidth <= innerWidth + 1), "overflow at " + page.url());

    const response = await page.goto(url, {timeout: 30000});
    if (url === live) {
      assert.equal(response.status(), 200);
      assert.ok((await response.body()).equals(readFileSync(file)), "live file differs");
    }
    await fits();
    assert.equal(await find(".chapter").count(), 10);
    assert.equal(await find(".rule:visible").count(), 76);
    if (!javaScriptEnabled) {
      assert.equal(await find(".edit:visible").count(), 10);
      await click("#verdict summary");
      assert.ok(await find("#decision").isVisible());
      await click("#chapter-games summary");
      assert.ok(await find("#chapter-games h3").first().isVisible());
      await click("#W002 summary");
      assert.ok(await find("#W002 a").isVisible());
      await fits();
      console.log(width, "no-script guide passed");
      return;
    }

    await page.addScriptTag({content: axe.source});
    // Check the exact clipboard payload without changing the system clipboard.
    await page.evaluate(() => {
      Object.defineProperty(navigator, "clipboard", {
        value: {writeText: async text => { window.lastCopy = text; }}
      });
    });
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
        assert.ok(await find(target).isVisible());
        assert.ok((await top(".gallery nav")) >= -1);
      }
    }

    await click('header a[href="#rules"]');
    const input = find("input[type=search]");
    const y = await top("input[type=search]");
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

    await click('header a[href="#chapters"]');
    for (const chapter of await find(".chapter").all()) {
      await click(chapter.locator("summary").first());
      assert.ok(await chapter.locator("h3").first().isVisible());
      await fits();
    }
    await audit(page, "Chapter");
    for (const host of ["claude", "gemini", "copilot", "codex"]) {
      await find("#host").selectOption(host);
      assert.equal(await find("#client").innerText(), host);
    }
    for (const command of await find(".command").all()) {
      await click(command.locator("button"));
      assert.equal(await page.evaluate(() => window.lastCopy), await command.locator("code").textContent());
    }
    await page.reload({timeout: 30000});
    await find("#chapter-foundations[open]").waitFor();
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
  } finally {
    await browser.close();
  }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
