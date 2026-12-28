const assert = require("node:assert/strict");
const examples = require("../rule_examples.json");

// Stress the layout without requiring a device or changing system text settings.
module.exports = async function mobile(page) {
  const find = selector => page.locator(selector);
  const viewport = page.viewportSize();
  const font = await page.evaluate(() => document.documentElement.style.fontSize);
  const setText = size => page.evaluate(value => {
    document.documentElement.style.fontSize = value;
  }, size);
  try {
    for (const width of [320, 390]) {
      await page.setViewportSize({width, height: 844});
      for (const percent of [150, 200]) {
        await setText(percent + "%");
        // Mobile Chromium can expand innerWidth to hide document overflow.
        const actual = await page.evaluate(() => document.documentElement.scrollWidth);
        assert.ok(actual <= width + 1, `${width}px at ${percent}% text expanded to ${actual}px`);
      }
      if (width === 320) await find(".edit:visible .save-item").tap();
      await find("#saved").tap();
      const fits = await find(".book-close").evaluate(button => {
        const close = button.getBoundingClientRect();
        const dialog = button.closest("dialog").getBoundingClientRect();
        return close.left >= dialog.left && close.right <= dialog.right &&
          close.top >= dialog.top && close.bottom <= dialog.bottom;
      });
      assert.ok(fits, `Close button clipped at ${width}px with enlarged text`);
      await find(".book-close").tap();
    }

    // The selection can be correct even when the textarea still shows the other end.
    await setText("1.5em");
    await find('header a[href="#check"]').tap();
    await find("#check-draft").tap();
    await page.setViewportSize({width: 390, height: 390});
    await page.keyboard.insertText([examples.W008.positive, "It is June.\n".repeat(50),
      examples.W002.positive].join("\n"));
    await find('#check-findings a[href="#W002"]').waitFor();
    for (const i of [0, 1, 0]) {
      await find("#check-findings button").nth(i).tap();
      await page.waitForFunction(index => {
        const draft = document.querySelector("#check-draft");
        const mark = document.querySelectorAll("#check-highlights mark")[index];
        if (!mark || document.activeElement !== draft) return false;
        const field = draft.getBoundingClientRect();
        const match = mark.getBoundingClientRect();
        const {offsetTop, height} = visualViewport;
        return draft.value.slice(draft.selectionStart, draft.selectionEnd) === mark.textContent &&
          match.top >= Math.max(field.top, offsetTop) - 1 &&
          match.bottom <= Math.min(field.bottom, offsetTop + height) + 1;
      }, i);
    }

    // Shrink the available height after focus, as a keyboard can do.
    await setText(font);
    await page.setViewportSize({width: 320, height: 568});
    await find('header a[href="#rules"]').tap();
    await find("#filters input").tap();
    await page.setViewportSize({width: 320, height: 250});
    await page.keyboard.insertText("G00");
    const visibleResult = () => page.waitForFunction(() => {
      const input = document.querySelector("#filters input");
      const row = document.querySelector("#G001 > summary").getBoundingClientRect();
      const tools = document.querySelector(".search-tools").getBoundingClientRect();
      const {offsetTop, height} = visualViewport;
      return document.activeElement === input && input.getBoundingClientRect().top >= offsetTop - 1 &&
        row.height > 0 && row.top >= tools.bottom - 1 && row.bottom <= offsetTop + height + 1;
    });
    await visibleResult();

    // Some Android browsers enlarge only the text inside the row.
    await find("#G001 summary code").evaluate(code => { code.style.fontSize = "2em"; });
    const separated = await find("#G001 summary").evaluate(row => {
      const range = document.createRange();
      range.selectNodeContents(row.querySelector("code"));
      return range.getBoundingClientRect().right <= row.querySelector("samp").getBoundingClientRect().left;
    });
    assert.ok(separated, "The enlarged rule ID overlaps its title");
    await find("#G001 summary code").evaluate(code => { code.style.fontSize = ""; });

    // The toolbar grows back when the keyboard closes. Keep the match below it.
    await page.setViewportSize({width: 390, height: 350});
    await setText("2em");
    await page.keyboard.press("Backspace");
    await page.keyboard.insertText("0");
    await visibleResult();
    await page.keyboard.press("Enter");
    await page.setViewportSize({width: 390, height: 844});
    await page.waitForFunction(() => {
      const summary = document.querySelector("#G001 > summary");
      const tools = document.querySelector(".search-tools").getBoundingClientRect();
      const row = summary.getBoundingClientRect();
      return document.activeElement === summary && row.top >= tools.bottom && row.bottom <= innerHeight;
    });
  } finally {
    await setText(font);
    await page.setViewportSize(viewport);
  }
};
