# Glassmorphism (dark and light)

Working stylesheet: `../assets/glass.css`. Focused skill: `../../vbui-glass/SKILL.md`.

## When to use

Frosted panels over rich backgrounds: hero cards, navbars, modals, dashboards with imagery. Glass needs something behind it to blur; over a flat solid background it is just a slightly transparent panel.

Use glass for 1-3 focal surfaces per view. Not every card on the page. Glass on glass reduces legibility and multiplies GPU cost.

## Dark glass tokens

```css
:root {
  --bg-0: #020617;
  --bg-1: #0b1220;
  --glass-fill: rgba(15, 23, 42, 0.45);
  --glass-fill-strong: rgba(15, 23, 42, 0.62);
  --text-main: #e2e8f0;
  --text-muted: #94a3b8;
  --accent: #60a5fa; /* single restrained accent */
}
```

## Panel pattern

```css
.glass-panel {
  position: relative;
  background-color: var(--glass-fill);
  background-image: linear-gradient(180deg, rgba(255, 255, 255, 0.08), rgba(255, 255, 255, 0.02));
  border-radius: 24px;
  box-shadow:
    0 20px 48px rgba(2, 6, 23, 0.45),
    inset 0 1px 0 rgba(255, 255, 255, 0.12);
  backdrop-filter: blur(18px) saturate(140%);
  -webkit-backdrop-filter: blur(18px) saturate(140%);
}
```

## Masked gradient border

The pseudo-element paints a 1px border with a gradient using mask compositing, so the border can glow without a wrapper element:

```css
.border-gradient { position: relative; }
.border-gradient::before {
  content: "";
  position: absolute;
  inset: 0;
  border-radius: inherit;
  padding: 1px;
  -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
  -webkit-mask-composite: xor;
  mask-composite: exclude;
  background: linear-gradient(
    145deg,
    rgba(148, 163, 184, 0.28) 0%,
    rgba(96, 165, 250, 0.36) 45%,
    rgba(168, 85, 247, 0.3) 70%,
    rgba(148, 163, 184, 0.18) 100%
  );
  pointer-events: none;
}
```

Keep the gradient low-alpha. A border that competes with the headline is too loud.

## Light glass

For light themes use a high-opacity white fill so text remains readable over busy backgrounds:

```css
.glass-panel--light {
  --glass-fill: rgba(255, 255, 255, 0.72);
  --glass-fill-strong: rgba(255, 255, 255, 0.9);
  --text-main: #0f172a;
  --text-muted: #475569;
  background-color: var(--glass-fill);
  border: 1px solid rgba(15, 23, 42, 0.08);
  box-shadow: 0 18px 40px rgba(15, 23, 42, 0.12), inset 0 1px 0 rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(16px) saturate(130%);
}
```

## Fallbacks and preferences

1. No `backdrop-filter` support (`@supports not (backdrop-filter: blur(1px))`): use `--glass-fill-strong` and an opaque gradient so text never sits on raw imagery.
2. `prefers-reduced-transparency: reduce`: same, raise fill opacity to ~0.9 and remove blur.
3. High-contrast mode: give panels an explicit 1px border that meets 3:1 contrast.
4. Always set `-webkit-backdrop-filter` for Safari.

## Dark mode checklist

- Body text at least `#cbd5e1`; muted text `#94a3b8` only on fills dark enough to reach 4.5:1. Measure the composed color (fill over image), not the token in isolation.
- Avoid pure black overlays over blur; use deep navy alpha instead.
- Limit glow radius and intensity; inner top highlight stays subtle (0.08-0.14 alpha).
- Focus ring must remain visible on glass: use a 2px accent ring with 2px offset.
- Text directly over imagery gets a scrim (linear gradient or solid overlay) strong enough to hold contrast.

## Tailwind equivalent

```html
<section class="relative rounded-3xl border-gradient bg-slate-950/45 backdrop-blur-xl p-8
  shadow-[0_20px_48px_rgba(2,6,23,0.45),inset_0_1px_0_rgba(255,255,255,0.12)]">
  <h2 class="text-2xl font-semibold text-slate-100">Title</h2>
  <p class="mt-2 text-slate-300">Short supporting line.</p>
</section>
```

Add the `.border-gradient` rules in a global stylesheet; the utility alone does not create the masked border.

## Performance and pitfalls

- A blurred full-viewport layer costs GPU fill rate on mobile. Limit blurred elements and area; avoid animating `backdrop-filter` values.
- `backdrop-filter` creates a containing block and stacking context; fixed children inside glass behave relative to the panel.
- Do not nest blur inside blur.
- Text inside glass must be verified against the worst-case background (brightest image region), not the average.
- Never use glass to disguise missing hierarchy or contrast.

## Verification

- Screenshot over the brightest and darkest imagery; check text contrast with a contrast picker.
- Test with backdrop-filter disabled; verify the solid fallback.
- Keyboard focus visible on every interactive element inside glass.
- Check scrolling performance on a mid-range mobile profile; reduce blur radius from 18px to 12px if frames drop.
