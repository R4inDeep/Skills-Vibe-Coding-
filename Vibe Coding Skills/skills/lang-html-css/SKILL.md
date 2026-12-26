---
name: lang-html-css
description: Semantic HTML and modern CSS conventions for accessible, responsive, restrained interfaces. Use when writing or reviewing HTML, CSS, layout with Grid and Flexbox, custom properties, clamp() typography, focus states, dark mode, reduced motion, forms, or responsive behavior without a framework.
---

# HTML and CSS

Identify the setup first: plain HTML/CSS, Tailwind, CSS modules, preprocessor (Sass/PostCSS), and target browsers. For design direction and visual quality load `../vbui/SKILL.md`.

## HTML

- Document shell: `<!doctype html>`, `<html lang="...">`, `<meta charset="utf-8">`, `<meta name="viewport" content="width=device-width, initial-scale=1">`, meaningful `<title>` and meta description.
- Landmarks: `<header>`, `<nav>`, `<main>`, `<footer>`; one `<main>`; heading order without skipped levels; one `<h1>`.
- Interactive elements: `<button type="button">` for actions, `<a href>` for navigation, never clickable `<div>`. Add `type="submit"` explicitly to submit buttons.
- Images: `alt` text (empty `alt=""` for decorative), `width`/`height` or `aspect-ratio` to prevent layout shift, `loading="lazy"` below the fold.
- Forms: `<label for>` on every control, `autocomplete` attributes, `inputmode` for numeric fields, `aria-describedby` for help and error text, `aria-invalid` on failed validation.
- Icons: `<svg aria-hidden="true">` beside text; icon-only buttons need `aria-label`. Never emoji as structural icons.
- Dialogs: native `<dialog>` with `showModal()` for focus trapping and Escape handling, or an equivalent accessible implementation.
- `<time datetime>`, `<figure>`/`<figcaption>`, `<table>` with `<thead>`, `<th scope>`, `<caption>` where appropriate.

## CSS architecture

- Custom properties for design tokens (`--color-*`, `--space-*`, `--radius-*`, `--font-*`, `--motion-*`) in `:root`; dark theme via `@media (prefers-color-scheme: dark)` and/or `[data-theme]`.
- Layout with Grid for two-dimensional and Flexbox for one-dimensional flow; avoid absolute positioning for page structure.
- Fluid type: `font-size: clamp(1rem, 0.9rem + 0.5vw, 1.25rem)`; body 16px minimum on mobile; line-height 1.5 body, 1.1-1.25 display; measure 45-75ch for prose.
- Spacing on a 4/8px rhythm; logical properties (`margin-inline`, `padding-block`, `inset-inline`) for writing-mode safety.
- Responsive: mobile-first `min-width` media queries; container queries for components; `min-width: 0` on grid children holding long strings; no horizontal overflow at 320px.
- `:focus-visible` visible ring (2px, offset 2px) on every interactive element; never `outline: none` without replacement.
- Transitions on `transform` and `opacity` only; duration tokens; `@media (prefers-reduced-motion: reduce)` disables animation and keeps content visible.
- Color: text contrast 4.5:1, large text and UI 3:1; state never conveyed by color alone.
- Modern selectors/features with fallbacks where needed: `:is()`, `:where()`, `:has()`, `color-mix()`, `@supports`.
- Z-index scale as custom properties; avoid arbitrary large values.

## Restraint and quality

- No neon glows, no rainbow gradients, no heavy shadows on every card, no watermark or agent branding in the footer.
- No classic emoji in UI copy or as icons; use SVG icons from a licensed set or self-made assets.
- Prefer CSS-only solutions (scroll-driven animations, `:has()` states, `<dialog>`) before adding JavaScript.

## Pitfalls to avoid

| Pitfall | Fix |
|---|---|
| `display: none` on focusable element while animating | Animate opacity/visibility, manage focus |
| Fixed heights clipping translated content | `min-height` |
| `100vh` jump on mobile browsers | `100dvh` with `100vh` fallback |
| `position: fixed` under `transform` ancestor | Move fixed element out or remove transform |
| `will-change` everywhere | Apply only during animation |
| Unreadable light text on glass without scrim | Raise background opacity |
| `overflow: hidden` hiding focus rings | Check clipping at edges, use offset rings inside |

## Verify

- Tab through the page: focus visible, order logical, skip link works.
- Keyboard and screen-reader semantics on forms and dialogs.
- No horizontal scroll at 320px, 375px, 768px, 1440px.
- Contrast measured; reduced motion and dark mode checked in the browser.
- HTML validates without unclosed interactive elements.
