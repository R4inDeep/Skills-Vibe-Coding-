---
name: vbui-glass
description: Glassmorphism and glass-dark UI implementation and review. Use when a request mentions glass, frosted, backdrop blur, translucent panels, glass navbar or sidebar, apple-style glass, or wants a premium dark glass interface that stays readable and restrained.
---

# VBUI Glass

Build glass surfaces that stay legible, quiet, and accessible. Read `../vbui/references/glassmorphism.md` for the full token set, fallbacks, and pitfalls before writing component CSS.

## Workflow

1. Confirm the surface count. Glass belongs on at most 2-3 elevated layers (navbar, hero panel, modal, floating bar). The page background must be darker or softer than the panels, never busier.
2. Copy tokens from `../vbui/assets/glass.css` into the project's global stylesheet and rename the `--vb-*` prefix to the project's token convention if one exists.
3. Apply `.vb-glass` to panels. Use `.vb-glass--strong` for modal and popover surfaces, `.vb-glass--light` for light themes, `.vb-border-gradient` for a single hairline gradient edge.
4. Keep the page background restrained: deep navy gradient or a single low-saturation image with a dark scrim. No high-saturation rainbow blobs or animated gradients.
5. Verify contrast on the composed background. Muted text over glass over imagery often drops below 4.5:1: raise the scrim opacity or switch to `.vb-glass--strong`.
6. Keep fallbacks: `@supports not (backdrop-filter: blur(1px))` opaque fill, `prefers-reduced-transparency` solid fill, `forced-colors` borders. These rules are already in `glass.css`.

## Hard rules

- No glass on every card. Cards inside a glass panel use flat translucent fills or simple borders.
- Blur 12-24px with `saturate(120-150%)`; larger blur values cost GPU time without visual gain.
- One inner highlight (`inset 0 1px 0 rgba(255,255,255,0.12)`), one soft outer shadow. No neon outer glows.
- Text on glass uses `--vb-text-main` for body and `--vb-text-muted` only for secondary labels that still pass 4.5:1.
- Do not put `backdrop-filter` on elements that also animate transform heavily; move the blur to a wrapper.
- Never use emoji or AI branding in glass panels or footers.

## Asset

- `../vbui/assets/glass.css`: tokens, `.vb-glass`, `.vb-glass--strong`, `.vb-glass--light`, `.vb-border-gradient`, focus ring, and fallbacks.
- `../vbui/assets/demo.html`: working offline example combining glass, snow, and reveal hover.
- `../vbui/references/glassmorphism.md`: full spec and verification checklist.

## Verify

- Panel readability with page behind it in both idle and scrolled states.
- Keyboard focus ring visible on controls inside glass.
- Works with `backdrop-filter` disabled (opaque fallback) and reduced transparency.
- Tested at 375px, 768px, and 1440px.
