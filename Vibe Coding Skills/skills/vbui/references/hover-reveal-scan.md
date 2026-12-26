# Hover reveal and project scan UI

Two interaction systems adapted from MengTo/Skills (MIT). Working code for both is bundled.

## A. Cursor reveal spotlight (`assets/reveal-hover.js`)

A base image stays visible; a second aligned treatment is revealed through a feathered radial mask following an eased pointer.

### Contract

1. Two images with identical dimensions, composition, crop, and focal point.
2. Base image visible; overlay stacked above with a radial `mask-image`.
3. Pointer tracked in local coordinates via `getBoundingClientRect()`.
4. Position eased toward the pointer in `requestAnimationFrame`; loop stops when settled.
5. Mask collapses on pointer exit, cancel, and window blur.
6. Coarse pointers (touch) get the static base image.

Defaults: desktop radius 260px, compact 140-220px (`min(260, max(140, width * 0.22))` when no radius is set), position ease 0.1, radius ease 0.14. Mask stops: 1 at 0%, 1 at 40%, 0.75 at 60%, 0.4 at 75%, 0.12 at 88%, 0 at 100%.

### Markup

```html
<figure class="reveal-hover" data-reveal-hover data-reveal-radius="260">
  <img class="reveal-hover__image reveal-hover__image--base"
       src="demo-line.svg" alt="Geometric composition in line treatment" width="1200" height="750" decoding="async">
  <img class="reveal-hover__image reveal-hover__image--overlay"
       src="demo-color.svg" alt="" width="1200" height="750" decoding="async" aria-hidden="true">
</figure>
```

The overlay is decorative when both images show the same subject. If the second treatment carries unique information, add visible labels or a separate description.

### CSS

```css
.reveal-hover {
  --reveal-x: 50%;
  --reveal-y: 50%;
  --reveal-radius: 0px;
  position: relative;
  overflow: clip;
  isolation: isolate;
  margin: 0;
  background: #f3f1ec;
  contain: paint;
}
.reveal-hover__image {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
}
.reveal-hover__image--base { position: relative; z-index: 0; }
.reveal-hover__image--overlay {
  position: absolute;
  z-index: 1;
  inset: 0;
  pointer-events: none;
  -webkit-mask-image: radial-gradient(circle var(--reveal-radius) at var(--reveal-x) var(--reveal-y),
    rgb(0 0 0 / 1) 0%, rgb(0 0 0 / 1) 40%, rgb(0 0 0 / 0.75) 60%,
    rgb(0 0 0 / 0.4) 75%, rgb(0 0 0 / 0.12) 88%, transparent 100%);
  mask-image: radial-gradient(circle var(--reveal-radius) at var(--reveal-x) var(--reveal-y),
    rgb(0 0 0 / 1) 0%, rgb(0 0 0 / 1) 40%, rgb(0 0 0 / 0.75) 60%,
    rgb(0 0 0 / 0.4) 75%, rgb(0 0 0 / 0.12) 88%, transparent 100%);
  -webkit-mask-repeat: no-repeat;
  mask-repeat: no-repeat;
  will-change: -webkit-mask-image, mask-image;
}
@media (hover: none), (pointer: coarse) {
  .reveal-hover__image--overlay { display: none; }
}
```

Keep `object-fit` and `object-position` identical on both layers; a 1px mismatch shows inside the spotlight.

### JavaScript

`assets/reveal-hover.js` exports `initRevealHover(element)` and `initAllRevealHover(root = document)`, and auto-initializes `[data-reveal-hover]` on import. It implements the full contract: eased pointer and radius, first `pointermove` without `pointerenter`, scroll/resize tracking, window blur collapse, ResizeObserver, reduced-motion instant updates, and cleanup.

```js
import { initAllRevealHover } from "./reveal-hover.js";
const cleanups = initAllRevealHover();
// framework unmount: cleanups.forEach((fn) => fn());
```

For React/Vue/Svelte, call `initRevealHover` on mount and the returned cleanup on unmount; do not create a new loop on every render.

Optional grid parallax: 48px grid, opacity ~0.1, normalized eased pointer, drift capped at +-16px, ease 0.06, disabled under reduced motion. It is atmosphere, not the focal interaction.

Nested glass card: stack the same two assets inside the card, subtract the card's bounding rect from the same eased pointer, update card and hero in the same frame.

### Checks

- Base and overlay stay pixel-aligned at every breakpoint.
- Reveal starts under the pointer, not sweeping from center.
- First pointer movement after loading under a stationary cursor reveals correctly.
- Core holds to 40% radius; feather reaches zero with no visible ring.
- Exit and window blur collapse the mask; scroll does not detach the spotlight.
- Touch gets a static image; reduced motion has no trailing easing or drift.
- Loop stops when idle; cleanup runs on route changes.

## B. Project scan UI (`assets/scan.mjs`)

A laser-like optical scan from a 3D subject into a glass panel, driven by one shared clock so the beam, panel mask, and lettering never drift apart.

### One clock

```js
import { scanPose, pickerPose, scanCycle, scanBounds, scanExposure } from "./scan.mjs";

const cycle = scanCycle();
// each frame:
const pose = cycle.tick(dt, blocked, reducedMotion, held); // null means hidden
// pose: { turn, beam, width, reveal, alpha, angle, detail, sweep }
```

- `scanPose(t, still)` returns the pose for an explicit time; `still=true` renders the settled frame (phase 5.05).
- `pickerPose(t, still)` is the quick menu-open path: glance left, light leads, then glass unfolds; `still=true` gives the settled frame.
- `scanCycle()` returns `{ request(), tick(dt, blocked, reduced, held) }`. The automatic pass repeats every 10s with a 7.86s active window and starts 4.3s before the first run. `request()` replays; `held` keeps the panel open on hover/focus/drag and reverses the closing stroke; `blocked` hides and resets; `reduced` toggles a settled panel on request with no sweep.
- `scanBounds(view, button, target)` computes panel center and full size from view `{x, y}`, button `{x, y, z, w}` (bottom-left origin), writing into `target` (e.g. a THREE.Vector3). Keeps the panel clear of the button hit area.
- `scanExposure(dt, widthDelta, revealDelta)` returns `[x, y, duration]` for directional motion blur: 38ms shutter capped at 9.6% of the span; returns zeros when `dt <= 0`. Reset after a cut, pause, or hidden frame.

### Choreography beats (automatic pass)

| Beat | Time | Event |
|---|---|---|
| Glance | 0-0.92s | Turn toward panel begins |
| Beam on | 0.54-0.94s | Light brightens |
| Width opens | 0.92-1.43s | Panel width grows |
| Reveal travels | 1.26-2.54s | Wipe moves; beam reaches zero exactly as reveal reaches 1 |
| Detail | 1.59-2.84s | Lettering and engraving |
| Hold | to ~6.7s | Panel readable |
| Close | 6.96-7.86s | Reveal, width, alpha settle to zero |

The beam intensity and static blur must both be zero on the final two frames. Reveal words at 70-105ms intervals on measured baselines; grow a rule beneath the first phrase, then draw tick marks from the middle outward. Keep real controls accessible; decorative scan art is `aria-hidden="true"`.

### Integration notes

- Project the moving emitter after updating world matrices; convert NDC to bottom-left CSS pixels; reject offscreen or behind-camera positions.
- Measure the target whenever layout changes (ResizeObserver), not per frame.
- Shader pass: bind two projected XY eye points, shape `(beam, width, reveal, alpha)`, box `(center, full size)`, and detail progress. CSS-pixel coordinates align with the projection helper in the source skill repository.
- Without WebGL, skip the 3D part and animate the panel with CSS using the same timing constants (reveal 1.26-2.54s, close 6.96-7.58s).

### Checks

- Step across the final two frames at 30, 60, 120 fps: beam and static blur settle at zero.
- Resize during a sweep; the panel stays anchored to the measured button.
- Hold during exit, drag outside, release, cancel into a menu: only one panel owns pointer input.
- Reduced motion: settled panel appears on request with no sweep.
