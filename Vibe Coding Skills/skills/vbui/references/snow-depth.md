# Depth snow

Two working implementations:

- `../assets/snow.mjs` — Three.js instanced shader snow with optical depth, bokeh, and shutter trails. Adapted from the render-depth-snow skill (MengTo/Skills, MIT).
- `../assets/snow-canvas.js` — zero-dependency Canvas2D version with depth layers, soft bokeh, short trails, DPR cap, reduced-motion support, visibility pause, and dispose.

Focused skill: `../../vbui-snow/SKILL.md`.

## Choosing an implementation

| Situation | Use |
|---|---|
| Project already renders a Three.js scene | `snow.mjs` inside the same scene |
| Plain HTML/CSS/React/Vue/Svelte, no 3D | `snow-canvas.js` as a fixed decorative layer |
| Very low power target or prefers-reduced-motion | Static CSS gradient/haze only, or canvas paused on one still frame |

## Three.js: `snow.mjs`

```js
import * as THREE from "three";
import { addSnow } from "./snow.mjs";

const storm = addSnow(THREE, scene); // pass your Three.js namespace and scene
const pixels = new THREE.Vector2();
renderer.getDrawingBufferSize(pixels);
// each frame before render:
storm.step(dtSeconds, pixels.x, pixels.y, { focus: 6.5, wind: 0.6, amount: 1, zoom: 0, night: 0 });
// teardown:
storm.dispose();
```

Requirements and behavior:

- Use an orthographic camera whose near and far planes enclose depths 4-13 (flakes live at depth 12.4 down to ~4.05). For a different world scale, rescale the depth interval and both focus falloffs together.
- `step` must run before rendering. Pass actual render target dimensions when rendering offscreen.
- `focus` is positive view-space distance to the subject. Flakes nearer than focus grow a wide bokeh aperture and fade in alpha; flakes farther than focus stay fine and narrow.
- `amount` 0 hides the snow and sets visible false. `wind` can be negative or gust with time from your side.
- `night` shifts crystal tint cooler/dimmer for dark scenes. `zoom` slightly reduces flake scale.
- Returns `{ snow, uniforms, step, dispose }`; `snow` is a `THREE.Mesh` (frustumCulled false, renderOrder 8).
- Scene depth: the shader writes depth via the orthographic projection matrix, so with the depth buffer enabled distant flakes disappear behind the subject.

Shader design notes (if you tune it):

- 1450 instanced quads, seeded with a deterministic LCG. Radius, spin, depth, and opacity vary independently; radius skews toward small grains (0.06-0.17% of frame height).
- Depth = `12.4 - 8.35 * seed.z + 0.16 * sin(0.48 * lift)`; near flakes are larger, faster, more transparent, and blurred.
- Wind and fall integrate in seconds. The velocity is the analytic derivative of the wrapped position, so particle centers wrap without line artifacts.
- Shutter trails: 9 weighted samples over 36 ms, capped at 6.3 radii, with the quad expanded to include blur and travel. If you reduce sample count on weak devices, do it before increasing flake size.
- Reduced motion: pass `dt = 0` (shutter becomes 0 and the field freezes) or skip rendering the snow. Keep `step(0, ...)` once to position the still field if you want a static frame.

## Canvas2D: `snow-canvas.js`

```js
import { mountSnow } from "./snow-canvas.js";

const snow = mountSnow(document.getElementById("snow-layer"), {
  count: 180,     // base particle count scaled by viewport area
  wind: 0.35,     // -1..1 horizontal drift
  amount: 1,      // 0..1 density/opacity multiplier
  speed: 1,       // global speed multiplier
  maxDpr: 2,
  seed: 1337
});
snow.setOptions({ wind: 0.6, amount: 0.8 });
snow.resize();    // call only if the canvas is not fixed/auto-resized; ResizeObserver is built in
snow.dispose();   // stops rAF, disconnects observers, removes listeners
```

Behavior:

- Fixed-position canvas styled by the caller (`position: fixed; inset: 0; width: 100%; height: 100%; pointer-events: none;`). The canvas must sit behind content and stay `aria-hidden="true"`.
- Depth field: each flake has `z` in 0..1. Near flakes are larger, faster, more opaque, softer (radial gradient bokeh); far flakes are small dots, slower, dimmer.
- Trails: a short streak from previous position to current, scaled by speed and depth; on wrap the streak is skipped for that frame so no line crosses the screen.
- Deterministic PRNG from `seed`, so the composition is stable across reloads.
- DPR capped at `maxDpr` (default 2). Sizes read from a `ResizeObserver`; layout reads happen there, not per frame.
- Pauses when `document.hidden`; pauses and draws a single still frame when `prefers-reduced-motion: reduce` matches, and listens for changes. Moving the mouse or changing options while reduced motion stays still.
- Zero dependencies; no allocations in the frame loop beyond preallocated flake objects.

## Wiring into a page

```html
<canvas id="snow-layer" class="snow-layer" aria-hidden="true"></canvas>
```

```css
.snow-layer {
  position: fixed;
  inset: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 0;
}
```

Content sits in a wrapper with `position: relative; z-index: 1`. For a snowy hero on glass, put the canvas inside the hero section (absolute instead of fixed) and give the hero `isolation: isolate`.

## Check before delivery

- [ ] Wrap-boundary: watch one flake cross the screen edge at 30 and 60 fps; no streak spans the screen.
- [ ] Focus and bokeh: near flakes soften when `focus` moves; no hard square clipping at the fastest gust.
- [ ] Reduced motion: static frame or no snow, content visible.
- [ ] Hidden tab and offscreen: loop pauses (canvas) or caller stops stepping (Three).
- [ ] Teardown: dispose removes listeners, observers, and rAF.
- [ ] Performance: mid-range mobile profile holds ~60 fps; reduce `count`/`amount` if not.
- [ ] Contrast: snow does not wash out body text; keep content in panels or add a scrim.

## Pitfalls

- Rendering snow on top of text hurts readability; keep the layer behind content.
- A full-screen canvas with `devicePixelRatio` 3 costs 9x pixels; cap at 2.
- Calling `getBoundingClientRect` every frame causes layout thrash; read in ResizeObserver.
- In Three.js, using a perspective camera without rescaling depth breaks the near/far focus math; stick to the orthographic setup or rescale all constants.
- Do not use emoji snowflake glyphs as decoration.
