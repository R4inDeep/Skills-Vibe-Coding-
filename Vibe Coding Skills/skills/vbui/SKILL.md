---
name: vbui
description: Maximum-quality UI/UX skill for any interface work. Covers restrained design systems, accessible layout and typography, custom icon systems, glassmorphism, depth snow, motion systems, hover reveal, orbit parallax, shader cursor trail, skeuomorphic and split-technical layouts, and pixel-perfect 1:1 matching. Use on /VBUI, "UI max", redesigns, landing pages, dashboards, components, or any visual frontend task.
argument-hint: "[--] <UI request, reference URL, screenshot path, or specialty: glass | snow | motion | pixel match>"
---

# VBUI — UI Maximum

Build interfaces that look designed by a careful human: calm, readable, accessible, and real. This skill is the umbrella; focused sub-skills are `vbui-glass`, `vbui-snow`, `vbui-motion`, `vbui-pixel-match`.

## Hard rules

1. **Restrained, never garish.** No neon floods, no full-saturation gradients across whole sections, no rainbow palettes, no glow everywhere. One accent color, neutral surfaces, generous spacing. Saturation stays moderate; contrast comes from typography and spacing, not color volume.
2. **No AI watermark.** Never add "Made with AI", model names, agent badges, generated-by footers, or fake brand marks. Output must read as human client work.
3. **No classic emoji as UI.** No unicode pictographs as icons, bullets, status, or decoration. Use the bundled custom SVG sprite, a consistent open icon set, or licensed images. Full rules: `references/icon-system.md`.
4. **Real, working, offline-capable UI.** No lorem ipsum in shipped screens, no dead buttons, no placeholder images from random URLs, no fake charts with random data presented as real. Demo data is labelled as demo.
5. **1:1 on request.** When the user names a reference site or supplies a screenshot and asks to match it, follow `references/pixel-perfect.md` and `vbui-pixel-match` and report measured differences.
6. **Accessible by default.** Semantic HTML, keyboard operation, visible focus, labels on inputs, 4.5:1 text contrast, 3:1 for controls and meaningful icons, reduced-motion support, touch targets 44pt / 48dp.
7. **Motion must earn its place.** Every animation explains hierarchy, confirms action, guides attention, or maintains continuity. Otherwise delete it.
8. **Light and dark both tested.** Never infer one theme's contrast from the other.

## Priority order (resolve conflicts top-down)

| Priority | Category | Rule |
|---|---|---|
| CRITICAL | Accessibility | Contrast, keyboard, labels, reduced motion, semantics. |
| CRITICAL | Touch and interaction | 44pt/48dp targets, 80-150ms press feedback, no layout-shifting press states. |
| HIGH | Performance | Animate transform and opacity; cap DPR; lazy-load heavy media; avoid layout thrash. |
| HIGH | Style selection | One coherent direction matched to the product; no mixed metaphors. |
| HIGH | Layout and responsive | Mobile-first, 4/8px spacing rhythm, test 375px, tablet, desktop, landscape. |
| HIGH | Navigation | Predictable, labeled, stateful, keyboard reachable. |
| MEDIUM | Typography and color | Clear scale, body 16px+, line length 45-75ch, semantic tokens. |
| MEDIUM | Animation | Tokens for duration and easing; entrance ease-out, exit ease-in. |
| MEDIUM | Forms and feedback | Visible labels, inline errors, disabled states clear, loading states real. |
| LOW | Charts and data | Readable axes, no decorative 3D, accessible table alternative. |

## Workflow

### 0. Detect the stack

Read manifests (`package.json`, `pubspec.yaml`, `*.csproj`, `requirements.txt`, etc.) and existing components/tokens before choosing an approach. Match the project's framework and styling system. Do not introduce a second design system. For framework specifics use `vb-frameworks` and the language skill.

### 1. Understand the product and the tone

- What is it (landing page, dashboard, docs, storefront, app shell, portfolio)?
- Who uses it and in what state (focused work, quick scan, mobile on the go)?
- Style direction: minimal, technical, editorial, glass-dark, skeuomorphic, split-technical. Pick one and commit.
- If the user gives a reference, extract its tokens and layout before writing code.

### 2. Generate or select a design system

Use the bundled search tool when Node or Python is available:

```bash
python skills/vbui/scripts/ui_search.py "dashboard analytics dark glass" --design-system
python skills/vbui/scripts/ui_search.py "fintech mobile onboarding" --domain style
python skills/vbui/scripts/ui_search.py "accessible focus modal" --domain ux
python skills/vbui/scripts/ui_search.py "spring hover card" --domain gsap --json
```

Options: `--domain style|color|typography|ux|icons|gsap|chart|landing|product|stack`, `--limit N`, `--json`, `--list-domains`, `--stats`, `--variance low|medium|high`, `--motion low|medium|high`, `--density compact|comfortable|airy`. Full guide: `references/ui-search.md`.

If no tool is available, use the rules in `references/design-rules.md`. A zero-result search is never a reason to invent data; pick the closest entry and adapt.

### 3. Define tokens first

Write CSS custom properties (or theme tokens in the framework) before components:

- Color: `--bg-0`, `--bg-1`, `--surface`, `--surface-strong`, `--text-main`, `--text-muted`, `--border`, `--accent`, `--accent-soft`, semantic status colors.
- Typography: families, 6-7 step scale, weights, line heights.
- Space: 4/8px base, section rhythm 16/24/32/48/64/96.
- Radius: 4/8/12/16/24/full. Shadow: 2-3 elevation levels.
- Motion: 3 durations, 2 easings, offsets.

### 4. Implement

Follow the references that match the visual direction:

| Request | Read |
|---|---|
| General layout, type, color, interaction rules | `references/design-rules.md` |
| Icons, SVG, images, no-emoji policy | `references/icon-system.md`, `assets/icons.svg` |
| Dark glass panels, gradient borders, frosted surfaces | `references/glassmorphism.md`, `assets/glass.css`, skill `vbui-glass` |
| Snow, depth particles, bokeh, wind | `references/snow-depth.md`, `assets/snow.mjs`, `assets/snow-canvas.js`, skill `vbui-snow` |
| Animation timing, easing, choreography, reduced motion | `references/motion-design.md`, skill `vbui-motion` |
| Stripe/Linear/Apple/Vercel style product motion | `references/animation-systems.md`, skill `vbui-motion` |
| Layered edge blur overlay | `references/progressive-blur.md` |
| Cursor spotlight reveal, laser scan UI | `references/hover-reveal-scan.md`, `assets/reveal-hover.js`, `assets/scan.mjs`, skill `vbui-motion` |
| Tactile pressed/carved/raised surfaces | `references/skeuomorphic.md` |
| Two-panel technical split layout | `references/split-layout.md` |
| Pointer-driven 3D orbit and parallax | `references/orbit-parallax.md`, skill `vbui-motion` |
| WebGPU shader cursor trail | `references/cursor-trail.md`, skill `vbui-motion` |
| Match a site or screenshot 1:1 | `references/pixel-perfect.md`, skill `vbui-pixel-match` |

### 5. Motion and effects defaults

- Micro feedback 80-180ms, cards 200-350ms, modal 300-400ms, page 400-600ms, dramatic 600-1200ms.
- Entrance ease-out, exit ease-in, on-screen ease-in-out. Default curve `cubic-bezier(0.2, 0, 0, 1)`.
- Stagger 40-90ms per item, total under 500ms.
- Animate `transform` and `opacity`. Never animate `top/left/width/height` for motion.
- Every effect ships a `prefers-reduced-motion` path and a static fallback.
- Glass, snow, blur, and shader effects must degrade cleanly when `backdrop-filter`, WebGPU, or motion is unavailable.

### 6. Verify in a browser

Start the dev server (or open the bundled demo) and check:

- [ ] Golden path and key edge cases work; console is clean.
- [ ] 375px, 768px, 1440px widths and landscape phone.
- [ ] Keyboard tab order, focus rings visible, skip link if navigation.
- [ ] Reduced motion: content visible, no ambient loops, no scroll-scrub.
- [ ] Contrast: body text 4.5:1, controls and icons 3:1, both themes if both exist.
- [ ] No emoji glyphs in rendered UI; icons align and size consistently.
- [ ] No AI watermark, placeholder copy, broken images, or dead links.
- [ ] Effects settle: snow and blur dispose on unmount; no runaway rAF loops; hidden tab pauses.
- [ ] `prefers-reduced-transparency` and no-`backdrop-filter` fallback keep text legible.

If browser testing is impossible in the environment, state exactly which checks were not run.

## Bundled assets

| File | Purpose |
|---|---|
| `assets/glass.css` | Dark glass tokens, panels, gradient borders, light glass, fallbacks, reduced-motion helpers. |
| `assets/snow.mjs` | Three.js instanced depth snow with focus, bokeh, wind, shutter trails. |
| `assets/snow-canvas.js` | Dependency-free Canvas2D snow with depth, bokeh, trails, DPR cap, reduced motion, dispose. |
| `assets/reveal-hover.js` | Auto-init cursor reveal spotlight for `[data-reveal-hover]` elements. |
| `assets/scan.mjs` | Shared-clock scan and picker pose functions for laser reveal UI. |
| `assets/icons.svg` | Custom stroke icon sprite (no emoji, original geometry). |
| `assets/demo.html` | Working offline demo of glass, snow, reveal hover, icons, reduced motion. |
| `assets/demo-line.svg`, `assets/demo-color.svg` | Matching pair for the reveal hover demo. |
| `scripts/ui_search.py` | Offline search and design-system generator, Python stdlib only. |

Serving the demo: `python -m http.server 8080` from `skills/vbui/assets`, then open `http://localhost:8080/demo.html`. External SVG sprite references need HTTP, not `file://`.

## Output expectations

- Deliver complete, runnable files or precise diffs in the existing structure.
- Explain design choices in 2-4 lines: direction, tokens, effects used, verification performed.
- Never claim browser verification you did not perform.
- No filler prose, no emoji, no watermark.
