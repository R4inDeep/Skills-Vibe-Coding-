# Icon and image system

Rule: no classic emoji as icons, bullets, status markers, or decoration in UI, docs, or deliverables. Use the options below in order of preference.

## 1. Bundled custom SVG sprite (`../assets/icons.svg`)

Original stroke icons drawn for this pack, 24x24 viewBox, 1.75 stroke, round caps and joins, `currentColor`. Use via `<use>`:

```html
<svg class="icon" width="20" height="20" aria-hidden="true"><use href="icons.svg#i-snow"></use></svg>
```

The sprite must be served over HTTP (external `<use>` does not work from `file://`). For a single-file app, inline the used `<symbol>` elements once at the top of `<body>` and reference with `href="#i-snow"`.

Available ids: `i-snow`, `i-glass`, `i-sun`, `i-moon`, `i-layers`, `i-spark`, `i-wind`, `i-eye`, `i-check`, `i-alert`, `i-info`, `i-arrow-right`, `i-chevron-down`, `i-search`, `i-menu`, `i-close`, `i-settings`, `i-gauge`, `i-code`, `i-image`, `i-copy`, `i-play`, `i-pause`, `i-minus`, `i-plus`, `i-download`, `i-external`, `i-lock`, `i-user`, `i-refresh`.

To add an icon: draw on the 24 grid with 2px padding, 1.75 stroke, no fills, one or two geometric concepts, test at 16px and 48px, then add a `<symbol id="i-name" viewBox="0 0 24 24">`.

## 2. Open icon libraries (licensed, vector)

Pick one family per project and stick to it. Do not mix outline and filled styles in the same hierarchy level.

| Library | Style | License | Notes |
|---|---|---|---|
| Lucide | Outline, 24 grid, 2px stroke | ISC | Largest set, framework packages available |
| Tabler Icons | Outline, 24 grid | MIT | Very broad, includes filled variants |
| Phosphor | Outline/fill/duotone/light weights | MIT | Multiple weights, good for apps |
| Heroicons | Outline + solid, 24 grid | MIT | Pairs with Tailwind |
| Radix Icons | 15px pixel grid | MIT | Dense compact UIs |
| Simple Icons | Brand marks | CC0 | Brand logos only, follow brand rules |

Install the package or copy the SVGs from the library; never hotlink a third-party icon CDN in production.

## 3. Web images (photos, illustrations, textures)

- Sources with clear licenses: Unsplash, Pexels, Pixabay (check per-image terms), or the user's own assets. Record the source and license in a project `CREDITS` file when the project has one.
- Do not hotlink random URLs in production. Download, optimize, and commit to the project's asset folder (AVIF/WebP with fallback, correct dimensions, `srcset` for responsive images).
- Every content image needs a meaningful `alt`; decorative images use `alt=""` plus `aria-hidden="true"` when inside a figure with no caption.
- Always set `width` and `height` (or `aspect-ratio`) to prevent layout shift. Use `loading="lazy"` and `decoding="async"` below the fold.
- Do not scrape or use images with unclear copyright. If a reference site uses an asset you cannot license, substitute a similar licensed asset and note the difference.

## Sizing and alignment

- Define tokens: `--icon-sm: 16px`, `--icon-md: 20px`, `--icon-lg: 24px`, `--icon-xl: 32px`. Do not mix arbitrary sizes in the same list.
- Body/UI default 20px; inline with text 16px (1em) and aligned `vertical-align: -0.15em`.
- Icon-only button visual size 20-24px inside a hit area of at least 44x44px.
- One stroke width per visual layer. Icon color inherits text color or muted text on secondary items.
- Meaningful icons: 3:1 contrast against adjacent color. Decorative icons: hidden from assistive tech.

## Semantics

| Use | Accessibility |
|---|---|
| Icon beside visible text label | `aria-hidden="true"` |
| Icon-only control | `aria-label="<action>"` on the button, icon `aria-hidden="true"` |
| Status icon | `aria-hidden="true"` on icon; state is in text or `role="status"` |
| Toggle | `aria-pressed` / `role="switch"` + `aria-checked`, icon `aria-hidden` |
| Decorative illustration | `alt=""` and `aria-hidden="true"` |

## CSS pattern

```css
.icon {
  width: var(--icon-md, 20px);
  height: var(--icon-md, 20px);
  flex: none;
  stroke: currentColor;
  fill: none;
  stroke-width: 1.75;
  stroke-linecap: round;
  stroke-linejoin: round;
}
```

## Anti-patterns

- Unicode emoji in labels, nav, alerts, buttons, README headings, or commit badges.
- Emoji rendered through a font fallback because an icon is missing; add the SVG instead.
- Mixing filled and outline icons at the same level.
- Inline `<img>` for a monochrome icon that needs `currentColor` theming; use `<svg>`.
- Decorative 3D renders with no purpose, generated badge art, or AI-avatar placeholders.
