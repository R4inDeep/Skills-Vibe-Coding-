---
name: vbui-motion
description: Web motion and interaction animation design and implementation: timing, easing, choreography, scroll reveals, hover reveal effects, scan UI, pointer parallax orbit, cursor trails, and shader cursor effects. Use for animation systems, transitions, micro-interactions, landing page motion, or when motion should feel premium and restrained rather than flashy.
---

# VBUI Motion

Motion must clarify state, guide attention, and stay quiet. Load references on demand instead of dumping all of them into context.

## Reference routing

| Task | Read |
|---|---|
| Choose durations, easing, personality, reduced-motion policy | `../vbui/references/motion-design.md` |
| Build an animation system with tokens and IntersectionObserver reveals | `../vbui/references/animation-systems.md` |
| Hover image spotlight reveal over a linework base | `../vbui/references/hover-reveal-scan.md` (Part A), `../vbui/assets/reveal-hover.js` |
| Scanning / picker UI timing | `../vbui/references/hover-reveal-scan.md` (Part B), `../vbui/assets/scan.mjs` |
| Mouse-driven camera orbit or parallax | `../vbui/references/orbit-parallax.md` |
| Shader cursor trail (WebGPU) | `../vbui/references/cursor-trail.md` |
| Glass surfaces behind motion | `../vbui/references/glassmorphism.md` |

## Defaults to start from

- Durations: tooltip 80-120ms, button 120-180ms, icon 150-250ms, card 200-350ms, modal 300-400ms, page 400-600ms, dramatic 600-1200ms.
- Easing: standard `cubic-bezier(0.2, 0, 0, 1)`, emphasized `cubic-bezier(0.05, 0.7, 0.1, 1)`, accelerate `cubic-bezier(0.3, 0, 1, 1)` for exit. No bounce unless the personality is playful, then at most 8-12% overshoot.
- Exit is 65-75% of enter duration.
- Stagger 20-90ms per item with total stagger under 500ms.
- Animate `transform` and `opacity` only. Never animate `width`, `height`, `top`, or `left`.
- Entrance `ease-out`, exit `ease-in`.

## Workflow

1. Identify the emotional intent and pick one personality (Playful, Premium, Corporate, Energetic). Do not mix personalities in one page.
2. Map each motion to a purpose: feedback, transition, attention, or ambient. Remove motion with no purpose.
3. Define tokens (`--motion-fast`, `--motion-base`, `--motion-slow`, `--ease-standard`, `--ease-emphasized`) in `:root` and use only tokens in components.
4. Implement with CSS transitions for hover and press state, and a small IntersectionObserver utility for entrance reveals. Add JS animation only when state cannot be expressed in CSS.
5. Add `prefers-reduced-motion: reduce` handling: instant state or short opacity fade, no parallax, no ambient loops, still frame for canvas and shader effects.
6. Verify in the browser at 30 and 60 fps throttling, with keyboard navigation, and with reduced motion enabled.

## Hard rules

- No continuous looping animation competing with content, except one slow ambient background layer.
- No layout shift from entrance animations; reserve space with transforms, not margins.
- Cursor-following effects gate on `(hover: hover) and (pointer: fine)` and have a static fallback.
- Canvas, WebGL, and WebGPU effects pause offscreen and in hidden tabs, clamp DPR to 2, and clean up listeners on unmount.
- No emoji in motion demos; icons come from `../vbui/assets/icons.svg` or a licensed icon library.
- Motion never blocks input; reduced motion always usable.

## Assets

- `../vbui/assets/reveal-hover.js`: exported `initRevealHover(element)` and `initAllRevealHover(root)`.
- `../vbui/assets/scan.mjs`: `scanPose`, `pickerPose`, `scanCycle`, `scanBounds`, `scanExposure`.
- `../vbui/assets/icons.svg`: bundled icon sprite; `../vbui/assets/demo.html` shows snow, reveal hover, and controls together.

## Verify

- Each animation has a stated purpose and a documented duration token.
- Reduced motion produces a fully usable page.
- No dropped frames during scroll reveals or canvas effects on a mid-range device.
- Hover-only affordances have keyboard and touch equivalents.
