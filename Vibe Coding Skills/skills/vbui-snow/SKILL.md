---
name: vbui-snow
description: Snow and particle depth effects for UI, including Three.js shader snow, a zero-dependency Canvas2D snowfall, bokeh, wind and density controls, pause and reduced-motion still frames. Use when a request mentions snow, snowfall, falling particles, winter or alpine atmosphere, or a snowy animation for a web page.
---

# VBUI Snow

Add falling snow with real depth and clean lifecycle behavior. Read `../vbui/references/snow-depth.md` for wiring details and `../vbui/assets/demo.html` for a complete offline example.

## Choose the implementation

| Need | Use | File |
|---|---|---|
| Realistic depth, bokeh, shutter trails, wind, focus shift, 1450 instanced flakes | Three.js snow system | `../vbui/assets/snow.mjs` |
| Zero dependencies, small pages, offline demo, low GPU cost | Canvas2D snowfall | `../vbui/assets/snow-canvas.js` |

Both expose pause, resize, reduced-motion handling, and `dispose()`.

## Three.js snow (`snow.mjs`)

```js
import * as THREE from "three";
import { addSnow } from "./snow.mjs";

const world = addSnow(THREE, { camera: camera }, 57);
world.snow.frustumCulled = false;
scene.add(world.snow);

// per frame: dt in seconds
world.step(dt, width, height, { wind: 0.65, focus: 6.5, amount: 1, zoom: 0 });

// cleanup
scene.remove(world.snow);
world.dispose();
```

API contract:
- `addSnow(THREE, world, seed = 57)` returns `{ snow, uniforms, step, dispose }`.
- `step(dt, width, height, options)` clamps `dt` to 0..0.06, updates the shutter uniform (0.036s when moving), and sets `snow.instanceCount` from resolution and wind. Options: `wind` (default 0.65), `focus` (default 6.5), `amount` (default 1), `zoom` (default 0).
- `step(0, width, height, options)` renders a still frame (used for reduced motion).
- The orthographic camera passed in `world` must span the depth range 4-13. Dispose frees geometry, material, and instance buffers.

## Canvas2D snow (`snow-canvas.js`)

```js
import { mountSnow } from "./snow-canvas.js";

const snow = mountSnow(canvas, {
  count: 180,      // base flake count, scaled by viewport area
  wind: 0.35,      // -1.5 .. 1.5
  amount: 1,       // 0 .. 1 density multiplier
  speed: 1,        // fall speed multiplier
  maxDpr: 2,
  color: "232, 240, 255"
});

snow.setOptions({ wind: 0.6, amount: 0.8 });
snow.setPaused(true);   // draws current frame and stops the loop
snow.setPaused(false);  // resumes
snow.resize();
snow.dispose();
```

Behavior:
- Deterministic LCG from `seed`; pool is `ceil(count * 1.7)` so density can increase at runtime.
- Three depth cues: size, opacity, and bokeh sprite for `z > 0.74`; short trails for closer flakes.
- Caps DPR, observes resize with ResizeObserver, pauses offscreen with IntersectionObserver and in hidden tabs, and handles `prefers-reduced-motion` by drawing a still frame.
- Canvas must be `position: fixed; inset: 0; width: 100%; height: 100%; pointer-events: none;` above the background and below content (`z-index: 0` vs content `z-index: 1`).

## Hard rules

- Snow is atmosphere, not decoration everywhere. One layer per page; keep content panels above it.
- Under reduced motion, show the still frame or nothing; never animate.
- Never let flakes sit above text unreadable: keep flake opacity modest over content areas or mask the layer.
- Controls (wind, density, pause) need labels, keyboard access, and `aria-pressed` on toggles.
- No emoji snowflake icons; use the `i-snow` symbol from `../vbui/assets/icons.svg` if an icon is needed.

## Verify

- No seam at the horizontal wrap boundary at 30 and 60 fps.
- Focus slider changes bokeh size smoothly; crystal silhouettes never clip into squares.
- Loop stops when the canvas leaves the viewport or the tab is hidden, and `dispose()` removes listeners.
- Reduced motion shows a static frame with no animation.
