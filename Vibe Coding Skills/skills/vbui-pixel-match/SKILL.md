---
name: vbui-pixel-match
description: Pixel-perfect 1:1 recreation of a reference website or design screenshot. Use when the user asks to clone, match, or replicate a page exactly, match a reference URL or screenshot 1:1, or reach a measured visual diff target against a live site.
---

# VBUI Pixel Match

Recreate a reference page 1:1 with measured evidence, not guesswork. Read `../vbui/references/pixel-perfect.md` for extraction scripts, the diff workflow, and acceptance targets.

## Non-negotiables

- Ask for or capture the reference at defined viewports (typically 1440x900 desktop and 375x812 mobile). Record the exact URL, timestamp, and state (logged out, light theme, etc.).
- If the reference is a live site, use it only for visual reference. Do not copy logos, proprietary text, or copyrighted assets unless the user owns them or has rights. Rebuild with original assets or licensed equivalents when ownership is unclear.
- Match the real reference, not a memory of it. No approximations claimed as pixel-perfect.

## Workflow

1. Capture evidence: full-page screenshot at the target viewport, computed styles for each key element (font family, size, weight, line height, letter spacing, color, background, padding, margin, border radius, shadow), and box rectangles for the main blocks.
2. Extract tokens: palette, type scale, spacing rhythm, radii, shadows, breakpoints. Write them as CSS custom properties first.
3. Build the page structure with semantic HTML matching the reference layout. Use CSS Grid and Flexbox; avoid absolute positioning except where the reference truly overlays elements.
4. Match typography first: font family (or the closest available equivalent with explicit note), size, weight, line height, tracking. Typography differences dominate perceived mismatch.
5. Match spacing and box dimensions to the pixel using the extracted rectangles; verify at the target viewport before working on responsive behavior.
6. Run the screenshot diff (Playwright + pixelmatch + pngjs as documented in the reference). Heatmap the difference and fix the largest regions iteratively.
7. Repeat capture and diff until targets are met: mismatch roughly 1-2% on desktop and key boxes within 1-2px. Report the measured numbers.
8. Verify interactive states (hover, focus, active, menu open, modal) against the reference and check responsive breakpoints.

## Hard rules

- Evidence before editing. Do not "eye" colors or spacing when computed styles are available.
- Same fonts when available; when a font is proprietary, use the closest free equivalent and state the substitution in the final report.
- No AI watermark, no extra "built by" footer, no invented copy.
- Use self-made or licensed SVG icons; never emoji as icons.
- If a live site blocks automated capture, say so and work from the user's screenshot instead; never fake a diff result.
- No automatic git commit.

## Verify

- Report the viewport, reference source, fonts used or substituted, and measured diff percentage.
- Key block rectangles within 1-2px on the target viewport.
- Visual check of at least one hover/focus state and one responsive breakpoint.
- No console errors and no layout shift after fonts load.
