# Progressive blur

Adapted from the progressive-blur skill (MengTo/Skills, MIT). A stepped edge blur built from stacked `backdrop-filter` layers with linear-gradient masks. Use it behind fixed headers, over scrollable content edges, or under floating bars so content fades into softness instead of a hard cut.

## How it works

Eight layers, each blurred twice as much as the previous (0.5px to 64px), each masked to a band that crossfades into the next. Together they approximate a smooth blur gradient. `pointer-events: none` keeps clicks passing through.

## Top blur (blur starts at the top edge)

```html
<div class="gradient-blur" aria-hidden="true">
  <div></div><div></div><div></div><div></div><div></div><div></div>
</div>
```

```css
.gradient-blur {
  position: fixed;
  z-index: 5;
  inset: 0 0 auto 0;
  height: 12%;
  pointer-events: none;
}
.gradient-blur > div,
.gradient-blur::before,
.gradient-blur::after {
  position: absolute;
  inset: 0;
}
.gradient-blur::before {
  content: "";
  z-index: 1;
  backdrop-filter: blur(0.5px);
  -webkit-backdrop-filter: blur(0.5px);
  mask: linear-gradient(to top, rgba(0,0,0,0) 0%, rgba(0,0,0,1) 12.5%, rgba(0,0,0,1) 25%, rgba(0,0,0,0) 37.5%);
  -webkit-mask: linear-gradient(to top, rgba(0,0,0,0) 0%, rgba(0,0,0,1) 12.5%, rgba(0,0,0,1) 25%, rgba(0,0,0,0) 37.5%);
}
.gradient-blur > div:nth-of-type(1) {
  z-index: 2;
  backdrop-filter: blur(1px); -webkit-backdrop-filter: blur(1px);
  mask: linear-gradient(to top, rgba(0,0,0,0) 12.5%, rgba(0,0,0,1) 25%, rgba(0,0,0,1) 37.5%, rgba(0,0,0,0) 50%);
  -webkit-mask: linear-gradient(to top, rgba(0,0,0,0) 12.5%, rgba(0,0,0,1) 25%, rgba(0,0,0,1) 37.5%, rgba(0,0,0,0) 50%);
}
.gradient-blur > div:nth-of-type(2) {
  z-index: 3;
  backdrop-filter: blur(2px); -webkit-backdrop-filter: blur(2px);
  mask: linear-gradient(to top, rgba(0,0,0,0) 25%, rgba(0,0,0,1) 37.5%, rgba(0,0,0,1) 50%, rgba(0,0,0,0) 62.5%);
  -webkit-mask: linear-gradient(to top, rgba(0,0,0,0) 25%, rgba(0,0,0,1) 37.5%, rgba(0,0,0,1) 50%, rgba(0,0,0,0) 62.5%);
}
.gradient-blur > div:nth-of-type(3) {
  z-index: 4;
  backdrop-filter: blur(4px); -webkit-backdrop-filter: blur(4px);
  mask: linear-gradient(to top, rgba(0,0,0,0) 37.5%, rgba(0,0,0,1) 50%, rgba(0,0,0,1) 62.5%, rgba(0,0,0,0) 75%);
  -webkit-mask: linear-gradient(to top, rgba(0,0,0,0) 37.5%, rgba(0,0,0,1) 50%, rgba(0,0,0,1) 62.5%, rgba(0,0,0,0) 75%);
}
.gradient-blur > div:nth-of-type(4) {
  z-index: 5;
  backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px);
  mask: linear-gradient(to top, rgba(0,0,0,0) 50%, rgba(0,0,0,1) 62.5%, rgba(0,0,0,1) 75%, rgba(0,0,0,0) 87.5%);
  -webkit-mask: linear-gradient(to top, rgba(0,0,0,0) 50%, rgba(0,0,0,1) 62.5%, rgba(0,0,0,1) 75%, rgba(0,0,0,0) 87.5%);
}
.gradient-blur > div:nth-of-type(5) {
  z-index: 6;
  backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px);
  mask: linear-gradient(to top, rgba(0,0,0,0) 62.5%, rgba(0,0,0,1) 75%, rgba(0,0,0,1) 87.5%, rgba(0,0,0,0) 100%);
  -webkit-mask: linear-gradient(to top, rgba(0,0,0,0) 62.5%, rgba(0,0,0,1) 75%, rgba(0,0,0,1) 87.5%, rgba(0,0,0,0) 100%);
}
.gradient-blur > div:nth-of-type(6) {
  z-index: 7;
  backdrop-filter: blur(32px); -webkit-backdrop-filter: blur(32px);
  mask: linear-gradient(to top, rgba(0,0,0,0) 75%, rgba(0,0,0,1) 87.5%, rgba(0,0,0,1) 100%);
  -webkit-mask: linear-gradient(to top, rgba(0,0,0,0) 75%, rgba(0,0,0,1) 87.5%, rgba(0,0,0,1) 100%);
}
.gradient-blur::after {
  content: "";
  z-index: 8;
  backdrop-filter: blur(64px); -webkit-backdrop-filter: blur(64px);
  mask: linear-gradient(to top, rgba(0,0,0,0) 87.5%, rgba(0,0,0,1) 100%);
  -webkit-mask: linear-gradient(to top, rgba(0,0,0,0) 87.5%, rgba(0,0,0,1) 100%);
}
```

## Bottom blur

Same rules with `.gradient-blur { inset: auto 0 0 0; height: 65%; }` and `to bottom` in every mask. The stop percentages are identical.

## Tuning

| Knob | Change |
|---|---|
| Direction | Swap `to top` and `to bottom`; flip `inset` |
| Height | Top bar usually 8-15%; bottom fade over content 30-65% |
| Strength | Scale the blur values (0.5 to 64px); keep each step roughly double |
| Steps | Fewer steps on low-end targets (0.5, 2, 8, 32px); more steps only if banding is visible |
| Position | `fixed` for viewport edges; `absolute` inside a scroll container with `position: relative` |

## When to use it

- Fixed top navigation over a scrolling page.
- Bottom fade under a floating action bar or over a scrolling list.
- Modal backdrop softening only the edge of a large image.
- Inside a glass layout to fade content into a blurred edge instead of a border.

## Pitfalls

- `backdrop-filter` needs actual content behind the element; over a flat color it is invisible.
- Each layer is a separate compositing pass; 8 layers over the whole viewport is expensive on low-end mobile. Reduce steps or height.
- Without `pointer-events: none` the overlay blocks every click beneath it.
- If a parent has `overflow: hidden` or `transform`, `position: fixed` inside it stops being viewport-fixed.
- Do not put an opaque background on the blur wrapper; it defeats the blur.
- Under `prefers-reduced-transparency: reduce`, replace the layers with a solid or semi-opaque gradient scrim.

## Verify

- Scroll content under the blur; the transition has no visible banding.
- Clicks pass through the blur to content beneath.
- Above content modals: the blur sits below modals, above page content.
- Frame rate stays smooth on a mid-range mobile profile; reduce steps if not.
