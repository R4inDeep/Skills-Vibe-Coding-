# Design rules

Core rules of the VBUI pack. Priority order is defined in `../SKILL.md`. Apply the category top-down when rules conflict.

## 1. Accessibility (CRITICAL)

- Use semantic elements first: `button`, `a`, `nav`, `main`, `header`, `footer`, `dialog`, `label`, lists. Add ARIA only when semantics cannot express the state.
- Every control is reachable and operable by keyboard in visual order. Focus is always visible: 2px ring, offset 2px, contrast 3:1 against adjacent colors.
- Icon-only buttons need an accessible name (`aria-label`) and a visible tooltip on hover/focus when the meaning is not universal.
- Toggle buttons expose `aria-pressed` (or `role="switch"` with `aria-checked`); expandable controls expose `aria-expanded`; dialogs use `<dialog>` or `role="dialog" aria-modal="true"` with focus trap and Escape close.
- Decorative icons and images are hidden from the accessibility tree (`aria-hidden="true"`, empty `alt`); meaningful icons have text alternatives.
- Text contrast: 4.5:1 for normal text, 3:1 for large text (24px or 18.66px bold) and UI component boundaries.
- Color is never the only signal: pair error/success with text or icon plus color.
- Respect `prefers-reduced-motion`, `prefers-reduced-transparency`, and `prefers-contrast`.
- Forms: visible label for every field, `autocomplete` attributes, inline error text linked with `aria-describedby`, focus moves to error summary on failed submit if multiple errors.
- Skip link for pages with repeated navigation. Heading hierarchy never skips levels.

## 2. Touch and interaction (CRITICAL)

- Minimum hit area 44x44pt on iOS, 48x48dp on Android, 44x44px on the web; expand hit area with padding when the glyph is smaller.
- Press feedback within 80-150ms. Use opacity, background, or elevation changes that do not shift layout.
- Disabled controls use real `disabled`/`aria-disabled`, reduced emphasis, and no click handler.
- Hover states never carry essential information that disappears on touch.
- Drag and swipe-only interactions have button or keyboard alternatives.
- One primary gesture per region; avoid nested tap/drag conflicts.

## 3. Performance (HIGH)

- Animate only `transform` and `opacity`. Use CSS transitions for simple states, one rAF loop for JS animation.
- Cap device pixel ratio at 2 for canvas and WebGL.
- Avoid layout reads inside pointer or scroll handlers; cache rects and update via `ResizeObserver`.
- Lazy-load images below the fold (`loading="lazy"`, `decoding="async"`), set intrinsic `width`/`height` to prevent layout shift.
- Use `font-display: swap`; preload only the primary font file.
- Bundle discipline: no icon font for three icons, no animation library for one fade.
- Backdrop blur and large shadows are GPU-expensive: limit blurred area, avoid stacking blur on blur.

## 4. Style selection (HIGH)

- Choose one direction per project: minimal technical, editorial, dark glass, skeuomorphic physical, split technical, warm humanist. Do not mix metaphors in one view.
- Palette: 1 neutral family, 1 accent, semantic status colors. Avoid more than two saturated hues in one section.
- "Not too garish": keep large surfaces low-saturation; reserve the accent for actions and focal data; never use pure `#ff0000`/`#00ff00`/`#0000ff`; avoid full-page high-saturation gradients.
- Light mode: surfaces `#ffffff`/`#f8fafc`, text `#0f172a`, muted `#475569`. Dark mode: bg `#020617`/`#0b1220`, text `#e2e8f0`, muted `#94a3b8`.
- No AI watermark, no "made with" badges, no fake brand marks.

## 5. Layout and responsive (HIGH)

- Mobile-first. Verify 375px, 390px, 768px, 1024px, 1440px, plus phone landscape.
- 4/8px spacing rhythm; section rhythm tiers 16/24/32/48/64/96.
- Content max-width 1200-1280px; long-form text measure 45-75ch.
- Use CSS Grid and Flexbox; use container queries for components that appear in multiple layouts.
- Respect safe-area insets on notched devices (`env(safe-area-inset-*)`).
- Fixed headers/footers never cover focused elements or scrolled content: add scroll padding and bottom insets.
- Predictable breakpoints, defined once as tokens or custom media.

## 6. Typography and color (MEDIUM)

- Body text at least 16px; line-height 1.5 for body, 1.1-1.25 for display.
- Type scale: 6-7 steps, ratio 1.2-1.333, e.g. 12, 14, 16, 20, 25, 31, 39 (or 14, 16, 18, 24, 32, 48, 64 for marketing).
- Limit to two font families: one display or UI family, one mono for code/metadata. Use system stack when brand does not require a webfont.
- Align numbers in tables with `font-variant-numeric: tabular-nums`.
- Use semantic color tokens mapped per theme; no hardcoded hex inside components.
- Muted text still meets 4.5:1 on its actual background, including glass panels over images.

## 7. Animation (MEDIUM)

- Durations: tooltip 80-120ms, button 120-180ms, icon 150-250ms, card 200-350ms, modal 300-400ms, page 400-600ms, dramatic 600-1200ms, ambient 2-20s.
- Easing: entrance ease-out, exit ease-in, on-screen ease-in-out, loops sine, progress linear. Default `cubic-bezier(0.2, 0, 0, 1)`.
- Exit at 65-75% of entrance duration. Distance scales duration (100px = 1.0x, full screen = 1.8-2.0x).
- Stagger 40-90ms per item; total under 500ms.
- Hover responses under 100ms, press under 150ms, release settle 200-300ms.
- Reduced motion: keep content visible, replace movement with instant state or opacity fade, disable scroll pinning and parallax.

## 8. Forms and feedback (MEDIUM)

- Labels above inputs, not placeholder-only. Helper text before errors; error text specific and adjacent.
- Inputs at least 44px tall on touch; `font-size: 16px` minimum on mobile to prevent zoom.
- Loading: disable trigger and show progress within 100ms for actions that take longer; skeleton only for content areas, not buttons.
- Success: confirm what happened, no confetti required. Error: what failed, what to try.
- Empty states: explain what will appear and the first action. No decorative clip art.
- Toasts: non-blocking, dismissible, pause on hover/focus, live region announcements.

## 9. Navigation (HIGH)

- Top-level items visible on desktop; mobile uses a labeled menu button with `aria-expanded`.
- Current page marked with `aria-current="page"` and a visual indicator not based on color alone.
- Sticky header height under ~15% of viewport; hide on scroll down is optional and must not break focus.
- Breadcrumbs for deep hierarchies; back behavior predictable.
- Keyboard: Escape closes overlays, focus returns to trigger after dialog close.

## 10. Charts and data (LOW)

- Real axes with units, readable tick counts (4-6), no 3D or bevel effects.
- Color-blind safe categorical palettes; direct labels when series count is small.
- Provide a data table or text summary alternative for screen readers.
- Loading and empty states distinct from zero data.
- Do not animate data into view on every scroll; animate once on first reveal.

## Style directions quick guide

| Direction | Surfaces | Type | Motion | Use for |
|---|---|---|---|---|
| Minimal technical | Flat, 1px borders, subtle shadow | Sans + mono metadata | Fast, restrained | Developer tools, dashboards |
| Editorial | Paper neutrals, hairline rules | Serif display + sans body | Gentle fades, reveals | Content, portfolios, docs |
| Dark glass | Frosted panels over imagery | Clean sans, high contrast | Slow, ambient | Premium product heroes |
| Skeuomorphic | Layered gradients, inset shadows | Rounded sans | 160-240ms tactile | Audio/hardware controls |
| Split technical | Two panels, frame lines, inset windows | Confident sans + mono rails | Minimal, precise | Product showcases |
| Warm humanist | Soft neutrals, rounded 8-12px | Humanist sans/serif | Soft ease-out | Consumer apps, health |

## Avoid list

- Emoji icons, rainbow gradients, neon glow on every element, pure black text on pure white in dark UI, body text below 14px, centered long-form text, placeholder-only forms, invisible focus, layout-shifting hovers, autoplaying sound, scroll-jacking, fake loading bars, unlabelled icon buttons, more than two font families, AI watermarks.
