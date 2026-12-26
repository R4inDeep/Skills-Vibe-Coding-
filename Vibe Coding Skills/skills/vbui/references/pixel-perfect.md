# Pixel-perfect 1:1 matching

Use when the user asks to match a reference website, screenshot, design mockup, or says "1:1", "pixel perfect", "clone", "giống hệt". Goal: reproduce the reference as faithfully as the evidence allows, and report differences honestly.

Also read the focused skill `../../vbui-pixel-match/SKILL.md`.

## 1. Gather evidence first

Ask for or obtain:

- Reference URL (live site), full-page screenshots at 1440x900, 1024x768, 768x1024, 390x844, or the user's screenshot files.
- The exact section in scope (hero, full page, specific modal). Do not clone more than requested.
- Fonts: inspect network requests and `document.fonts` to identify actual families and weights.
- Assets: images, SVGs, videos, favicons. Prefer downloading the original public asset; if licensing or hotlink protection blocks it, substitute a licensed lookalike with the same crop, color balance, and dimensions, and note the substitution.
- Interaction states: hover, focus, active, open menus, scroll states, dark/light themes.

## 2. Measure, do not guess

Use browser DevTools or a headless browser. Extract computed values for key elements:

```js
// paste in DevTools console or run via Playwright page.evaluate
(() => {
  const pick = ["html", "body", "header", "main", "h1", "p", "a", "button", ".card"];
  const out = {};
  for (const sel of pick) {
    const el = document.querySelector(sel);
    if (!el) continue;
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    out[sel] = {
      rect: { x: r.x, y: r.y, w: r.width, h: r.height },
      font: `${cs.fontWeight} ${cs.fontSize}/${cs.lineHeight} ${cs.fontFamily}`,
      color: cs.color, bg: cs.backgroundColor, radius: cs.borderRadius,
      padding: cs.padding, margin: cs.margin, gap: cs.gap,
      display: cs.display, grid: cs.gridTemplateColumns,
      letterSpacing: cs.letterSpacing, textTransform: cs.textTransform,
      border: cs.border, shadow: cs.boxShadow, opacity: cs.opacity
    };
  }
  return JSON.stringify(out, null, 2);
})();
```

Record for each breakpoint:

| What | Where to read |
|---|---|
| Container width, gutters | `max-width`, padding, bounding boxes |
| Vertical rhythm | Section heights, margins between blocks |
| Type | Family, size, weight, line-height, letter-spacing, transform |
| Color | Text, background, gradient stops, borders, overlays |
| Radius and shadow | Exact values, including inset shadows |
| Images | Intrinsic aspect ratio, object-fit, crop, filters |
| Motion | Transition duration/easing, entrance sequence, scroll triggers |
| Breakpoints | Resize step by step, note where layout changes |

Playwright script to capture screenshots at multiple sizes (real, runnable):

```js
// node capture.mjs <url> <outDir>
import { chromium } from "playwright";
const [url, outDir = "./shots"] = process.argv.slice(2);
const sizes = [[1440, 900], [1024, 768], [768, 1024], [390, 844]];
const browser = await chromium.launch();
for (const [width, height] of sizes) {
  const page = await browser.newPage({ viewport: { width, height } });
  await page.goto(url, { waitUntil: "networkidle" });
  await page.screenshot({ path: `${outDir}/ref-${width}x${height}.png`, fullPage: true });
  await page.close();
}
await browser.close();
```

## 3. Build with tokens from measurements

- Create a tokens file with the measured values; components consume tokens.
- Match font metrics: load the same family/weights if licensed; set `font-feature-settings`, `letter-spacing`, and line-height to measured values.
- Match layout with the same structure (grid/flex, fixed heights, absolute overlays) when that is what the reference does.
- Use the reference's own image dimensions and `object-position` so crops match.
- Recreate icons from the reference as SVG paths only when the reference asset is unavailable and simple; otherwise use the original public asset.
- Do not include the reference's tracking scripts, analytics, or copied text the user does not own; keep copy only as requested for a clone.

## 4. Diff loop

Compare your render against reference screenshots at the same viewport and scroll position.

```bash
# pixelmatch + pngjs (install in a scratch dir, not the project, unless tests need it)
node diff.mjs ref-1440x900.png own-1440x900.png diff-1440x900.png
```

```js
// diff.mjs using pixelmatch and pngjs
import fs from "node:fs";
import { PNG } from "pngjs";
import pixelmatch from "pixelmatch";
const [, , a, b, out] = process.argv;
const imgA = PNG.sync.read(fs.readFileSync(a));
const imgB = PNG.sync.read(fs.readFileSync(b));
if (imgA.width !== imgB.width || imgA.height !== imgB.height) {
  console.error(`size mismatch: ${imgA.width}x${imgA.height} vs ${imgB.width}x${imgB.height}`);
  process.exit(1);
}
const diff = new PNG({ width: imgA.width, height: imgA.height });
const bad = pixelmatch(imgA.data, imgB.data, diff.data, imgA.width, imgA.height, { threshold: 0.1 });
fs.writeFileSync(out, PNG.sync.write(diff));
console.log(`mismatched pixels: ${bad} (${((bad / (imgA.width * imgA.height)) * 100).toFixed(2)}%)`);
```

Iterate: fix the largest visible region of difference first (layout offsets, then type metrics, then color, then images). Re-capture at identical scroll positions; full-page height differences shift everything below the first mismatch.

Acceptance for a 1:1 request:

- Layout boxes within 1-2px at the primary desktop viewport.
- Text sizes, weights, line heights, and letter spacing equal to computed values.
- Colors within 1-2 RGB steps; gradients and overlays matched.
- Images same aspect ratio and crop.
- Target: mismatched pixels under ~1-2% at desktop, with remaining differences being dynamic content (video, animation frames, fonts rendering differences across OS).
- Report the diff percentage and list known differences (fonts unavailable, assets substituted, animations not captured).

## 5. Responsive and state parity

- Capture each breakpoint from the reference and match the layout at each.
- Verify hover, focus, active, menu open, modal open, and scroll-pinned states if the reference has them.
- Verify reduced motion if the reference animates.
- Test in both Chromium and one other engine when possible; font rasterization differs by OS, so compare on the same OS when possible.

## 6. Ethics and constraints

- Reclone only what the user asked for; do not copy proprietary code, tracking, or private data.
- Respect licenses for fonts, images, and icons. If a font is commercial and unlicensed, declare the substitution.
- Never add watermarks, "clone of..." badges, or AI labels to the result.
- Do not use emoji; reuse the reference's icon shapes via licensed assets or custom SVG.

## Anti-patterns

- Eyeballing instead of measuring.
- Using a different font and tweaking `letter-spacing` to compensate for width; layout drifts on other lines.
- Ignoring line-height and margins because "it looks close".
- Claiming 1:1 without comparing screenshots at the same viewport.
