const assert = require("node:assert/strict");

module.exports = async function catalog(page, phone) {
  const find = selector => page.locator(selector);
  const click = selector => find(selector)[phone ? "tap" : "click"]();
  const input = find("#filters input");
  async function visibleFocus(id) {
    await page.waitForFunction(id => {
      const row = document.activeElement;
      const rect = row.getBoundingClientRect();
      const tools = document.querySelector(".search-tools").getBoundingClientRect();
      return row.matches("#" + id + " > summary") &&
        rect.top >= tools.bottom && rect.bottom <= innerHeight;
    }, id, {timeout: 2500});
  }

  // Start on a deep-linked rule. Reverse tab used to disappear under the filters.
  await click("#G007 summary");
  await click("#G007 summary");
  await page.keyboard.press("Shift+Tab");
  await visibleFocus("G006");
  await page.keyboard.press("Shift+Tab");
  await visibleFocus("G005");
  await page.keyboard.press("Tab");
  await visibleFocus("G006");

  for (const [query, expected] of [
    ["copy", ["C004", "U019"]],
    ["LINK", ["C002", "C003", "U007", "U008"]],
    ["copy link", []],
    ["Save rule", []],
    ["G007 games", ["G007"]],
  ]) {
    await input.fill(query);
    assert.deepEqual(await find(".rule:visible summary code").allTextContents(), expected, query);
  }

  await click("#filters [type=reset]");
  if (phone) await click("#more");
  await find("[name=category]").selectOption("games");
  await input.fill("G00");
  await input.press("Enter");
  await visibleFocus("G001");
  const clearance = await find("#G001 > summary").evaluate(row => {
    const id = row.querySelector("code").getBoundingClientRect();
    return id.left - row.getBoundingClientRect().left + parseFloat(getComputedStyle(row).outlineOffset);
  });
  assert.ok(clearance >= 6, "leave room between the focus outline and rule ID");
  assert.equal(await find("#more").getAttribute("aria-expanded"), "false");
  assert.equal(await find(".rule-group:visible").count(), 1);
  await click("#filters [type=reset]");
  assert.equal(await find(".rule-group:visible").count(), 6);

  await click("#fold-groups");
  assert.equal(await find(".rule:visible").count(), 0);
  await click("#jump summary");
  await click('#jump [href="#rules-games"]');
  assert.equal(await find(".rule:visible").count(), 8);
  await click("#G007 summary");
  await visibleFocus("G007");
  await page.goBack();
  await find("#rules-games[open]").waitFor();
  await input.fill("copy");
  assert.equal(await find(".rule:visible").count(), 2);
  await click("#filters [type=reset]");
  assert.equal(await find(".rule:visible").count(), 8);
  await click("#fold-groups");
  assert.equal(await find(".rule:visible").count(), 76);
};
