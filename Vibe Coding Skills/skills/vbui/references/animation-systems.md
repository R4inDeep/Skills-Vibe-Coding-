# Animation systems (Stripe, Linear, Apple, Vercel style)

Adapted from the animation-systems skill (MengTo/Skills, MIT). Focused skill: `../../vbui-motion/SKILL.md`.

## Goals

Motion exists to explain hierarchy, confirm action, guide attention, maintain continuity, and add polish. If an animation does none of these, delete it.

Shared traits of the reference product sites:

1. **Restraint**: one strong hero moment; the rest is supporting motion.
2. **Choreography**: primary element moves first; secondary elements follow with small stagger; motion sets reading order.
3. **Physical, not cartoony**: soft acceleration and gentle settle; no bouncy default for serious product UI.
4. **Subtle texture and depth**: small parallax, soft shadow, blur fade, light beam. Heavy 3D only if it is the hero.

## Primitives (build these first)

| Primitive | Values | Use |
|---|---|---|
| Fade + rise | opacity 0 to 1, Y 12-24px to 0, 300-700ms ease-out | Text blocks, cards, modals (default entrance) |
| Scale + fade | scale 0.98 to 1, opacity 0 to 1, 160-260ms | Popovers, toasts, selected states |
| Slide | translateX/Y with transform; exit faster | Drawers, step changes |
| Morph / shared element | laid-out geometry measured and interpolated | Tab indicator, expanding card (high craft) |

## Defaults

Durations: micro hover/press 120-200ms; state change 180-260ms; popover/toast 220-320ms; section entrance 400-800ms; hero sequence 800-1600ms with internal beats.

Easing: choose a small set and reuse: UI ease-out with gentle settle `cubic-bezier(0.2, 0, 0, 1)`; entrance ease-out; exit ease-in and faster; emphasis slightly stronger ease-out `cubic-bezier(0.05, 0.7, 0.1, 1)`. Avoid elastic and bounce unless the brand is playful.

Stagger: 40-90ms per element; smaller on mobile.

## Choreography patterns

1. **Hero to supporting**: visual in first, headline next, CTA last. Total under 1.6s.
2. **Section reveal on scroll**: trigger at 20-30% visibility; animate once; never replay on small scroll.
3. **Hover lift + glow**: Y -2 to -6px, subtle shadow increase, optional border glow; 150-220ms; no layout shift.
4. **Focus ring + micro shift**: visible ring plus <=2px translate or scale 1.01; instant (under 100ms).

## Performance rules

- Prefer `transform` and `opacity`. Avoid `width`, `height`, `top`, `left` and large-area filters.
- Clamp canvas DPR to 1-2. Keep blur subtle and small. Avoid many simultaneous animated shadows.
- Never read layout every frame; batch reads and writes; use `ResizeObserver`, not `getBoundingClientRect` in pointer handlers.
- One `requestAnimationFrame` loop for all JS-driven motion when possible; stop it when settled or offscreen.

## Reduced motion

- Keep content visible. Replace motion with instant state or subtle opacity.
- Disable scroll scrub, pinning, and parallax.
- In CSS, put decorative transitions under `@media (prefers-reduced-motion: no-preference)`.

## Implementation guidance

- **Simple sites**: CSS transitions for hover/toggle; one CSS keyframe for entrance; IntersectionObserver adding a class for reveals.
- **Product sites**: define motion tokens: durations (fast/base/slow), easings (standard/emphasized/exit), offsets (8/16/24px), stagger default.
- **Hero moments**: timeline with labeled beats; lock camera/scene movement first, then layer text; keep the total readable.
- Use one motion library for complex sequences (GSAP, Motion/Framer Motion, WAAPI); do not mix libraries for the same job.

## Token and CSS recipe

```css
:root {
  --motion-fast: 150ms;
  --motion-base: 240ms;
  --motion-slow: 420ms;
  --ease-standard: cubic-bezier(0.2, 0, 0, 1);
  --ease-emphasized: cubic-bezier(0.05, 0.7, 0.1, 1);
  --ease-exit: cubic-bezier(0.3, 0, 1, 1);
  --rise: 16px;
}

@media (prefers-reduced-motion: no-preference) {
  .reveal {
    opacity: 0;
    transform: translateY(var(--rise));
    transition: opacity var(--motion-slow) var(--ease-standard),
                transform var(--motion-slow) var(--ease-standard);
    transition-delay: calc(var(--i, 0) * 70ms);
  }
  .reveal.is-visible {
    opacity: 1;
    transform: none;
  }
}

@media (prefers-reduced-motion: reduce) {
  .reveal { opacity: 1; transform: none; }
}
```

```js
const io = new IntersectionObserver((entries) => {
  for (const entry of entries) {
    if (!entry.isIntersecting) continue;
    entry.target.classList.add("is-visible");
    io.unobserve(entry.target);
  }
}, { threshold: 0.25 });
document.querySelectorAll(".reveal").forEach((el, i) => {
  el.style.setProperty("--i", String(i));
  io.observe(el);
});
```

## Output format when asked for "Stripe/Linear-style animation"

1. Motion goals (what it communicates).
2. Motion tokens (durations, easing, offsets, stagger).
3. Choreography plan (timeline beats).
4. Implementation notes (performance, reduced motion).
5. Code recipe for the project's stack.
