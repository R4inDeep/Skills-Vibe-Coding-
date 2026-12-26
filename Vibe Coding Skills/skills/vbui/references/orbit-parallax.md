# Mouse-driven orbit and parallax

Adapted from the add-mouse-driven-orbit skill (MengTo/Skills, MIT). Passive cinematic depth for a Three.js hero: one damped pointer target is split across camera translation, look-at carry, and smaller object rotations.

Use `OrbitControls` when the user must inspect a product directly, and gameplay camera controls for drag, zoom, or collisions. This is ambient depth, not direct manipulation.

## Pointer input

```js
function recordPointer(event) {
  if (event.pointerType === "touch") return;
  target.x = (event.clientX / viewport.width) * 2 - 1;
  target.y = (event.clientY / viewport.height) * 2 - 1;
}
```

- Write normalized coordinates only. Cache the interactive rectangle from `ResizeObserver`; never call `getBoundingClientRect()` per layer inside `pointermove`.
- `pointerleave` returns the target to `0, 0`.
- Coarse pointers keep the authored center pose; nothing important is hidden behind pointer movement.

## Damping in the frame loop

Source feel: 0.055 per 60Hz frame, preserved across refresh rates:

```js
const alpha = 1 - Math.pow(1 - 0.055, dt * 60);
smooth.x += (target.x - smooth.x) * alpha;
smooth.y += (target.y - smooth.y) * alpha;
```

Clamp `dt` to 1/30s and reset the time base after resume. Stop writing uniforms/styles once rounded values settle:

```js
const x = Math.round(smooth.x * 1000) / 1000;
const y = Math.round(smooth.y * 1000) / 1000;
if (x !== lastX || y !== lastY) publish(x, y);
```

## Split the motion

Opposing, unequal layers so the scene pivots instead of translating as one slab:

```js
camera.position.x = -smooth.x * 26;
camera.position.y =  smooth.y * 16;
camera.lookAt(camera.position.x * 0.42, camera.position.y * 0.42, 0);

nearGroup.rotation.y = smooth.x * 0.055;
nearGroup.rotation.x = smooth.y * 0.026;
farGroup.rotation.y  = smooth.x * 0.030;
```

| Layer | Horizontal | Vertical | Reason |
|---|---:|---:|---|
| Camera translation | -26 | +16 | Shallow arc |
| Look-at carry | 42% | 42% | Keeps subject near pinned composition |
| Near group yaw | 0.055 rad | - | Surface depth without showing flank |
| Near group pitch | - | 0.026 rad | Keeps top surface from flattening |
| Far group yaw | 0.030 rad | - | Separates planes |

Values are landed values for a scene framed in stage-pixel world units; rescale to your scene proportions and verify extremes.

- Do not rotate everything by the same amount; equal movement reads as a flat poster.
- Do not aim the camera at the fixed origin while translating it; the subject slides out of the layout.
- Apply CSS parallax from the same `smooth` pair, with smaller coefficients for text and controls than for the 3D form. Keep `transform` free for parallax; use clip, opacity, or child wrappers for other reveals so animations do not overwrite each other.

## Framing across sizes

- Build the center pose at every breakpoint; recalc camera aspect and stage-to-world scale from `ResizeObserver`; guard zero-sized roots; then apply orbit offsets.
- Verify four pointer corners: no copy collision, card clipping, or exposed empty edge.
- Provide keyboard-operable X and Y range controls in demos or configurators, with visible focus and announced motion-mode changes.

## Reduced motion and lifecycle

- `prefers-reduced-motion: reduce`: render a designed three-quarter still at `x = 0.28, y = -0.12`; keep range controls live and redraw the selected still without interpolation.
- Pause while hidden or offscreen; resume with reset time base.
- Cap DPR at 2; clamp `dt` to 1/30s.
- Canvas is decorative unless the object carries information; keep labels and controls in semantic HTML.
- Teardown: cancel frame, disconnect observers, remove pointer/media listeners, dispose Three.js resources.

## Cost

The orbit math is negligible; the scene redraw dominates. Share one frame loop, round settled values, avoid layout reads in pointer handlers, and profile the draw before removing interaction. Moving the camera does not make a dense scene cheaper.

## Verify

- Compare center and four-corner poses at 1440x900.
- Camera and objects move by different, opposing amounts.
- Fast pointer sweeps ease through the path, no snap.
- Leaving the viewport returns smoothly to center.
- 390x844 and touch: center composition remains complete.
- Tab through X/Y controls, change with arrow keys, focus visible.
- Reduced motion: stable designed still, no easing, controls live.
- Hide/show and scroll away/back: no jump, one loop.
- Clean console at both sizes.
