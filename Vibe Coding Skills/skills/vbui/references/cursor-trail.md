# Shader cursor trail

Adapted from the add-shader-cursor-trail skill (MengTo/Skills, MIT). A WebGPU dot-matrix trail that reveals through the pointer, rendered with the `shaders` library.

This reference preserves the exact component graph contract. The visual depends on two invisible data-source components linked by IDs; removing either breaks the effect. If the project cannot use the `shaders` package or WebGPU, use a static background or the Canvas2D snow/cursor layer instead and do not claim it is this graph.

## Installation

- Install `shaders` with the project's package manager. Use the framework entry point from <https://shaders.com/docs/guide>.
- Vite: do not add `shaders` to `optimizeDeps.exclude`; its dependencies need normal pre-bundling.
- Render client-side only. The semantic section and static background must stay server-renderable.
- Disable library telemetry when the API supports it.
- Keep graph props static literals, not component state.

## Exact shader graph

One `Shader` root with children in this order:

1. `DotGrid`: `id="trailDots"`, `density={40}`, `twinkle={0.9}`, `visible={false}`. Drive `dotSize` with an inline map from `source: "trailFlow"`, channel `alpha`, input `0..1`, output `0..1`.
2. `ChromaFlow`: `id="trailFlow"`, `intensity={1.4}`, `radius={2.9}`, `visible={false}`.
3. `LinearGradient`: `#1e1e1f` to `#070708`, HSL, start `{x:0, y:1}`, end `{x:1, y:0}`.
4. `LinearGradient`: `#000000` to `#ffffff`, HSL, same endpoints, `maskSource="trailDots"`.
5. `CursorRipples` with defaults.
6. `FilmGrain` with `strength={0.1}`.

Why it is shaped like this:

- `trailFlow` (invisible) generates a chroma field whose alpha drives dot size through the inline map.
- `trailDots` (invisible) receives the enlarged dots and masks the white gradient via `maskSource`.
- The dark gradient is the visible base; the white gradient is revealed only where the mask is opaque; ripples and grain finish the surface.

React/Next example shape (client component; adapt imports to the installed `shaders` entry point; verify names against the installed package version):

```tsx
"use client";
import { Shader, DotGrid, ChromaFlow, LinearGradient, CursorRipples, FilmGrain } from "shaders/react";

export function CursorTrailShader() {
  return (
    <Shader style={{ position: "absolute", inset: 0, width: "100%", height: "100%" }}>
      <DotGrid
        id="trailDots"
        density={40}
        twinkle={0.9}
        visible={false}
        dotSize={{ map: { source: "trailFlow", channel: "alpha", input: [0, 1], output: [0, 1] } }}
      />
      <ChromaFlow id="trailFlow" intensity={1.4} radius={2.9} visible={false} />
      <LinearGradient colors={["#1e1e1f", "#070708"]} space="hsl" start={{ x: 0, y: 1 }} end={{ x: 1, y: 0 }} />
      <LinearGradient colors={["#000000", "#ffffff"]} space="hsl" start={{ x: 0, y: 1 }} end={{ x: 1, y: 0 }} maskSource="trailDots" />
      <CursorRipples />
      <FilmGrain strength={0.1} />
    </Shader>
  );
}
```

The prop names above follow the source contract; confirm exact prop spellings against the installed `shaders` package types before shipping. If a prop differs, fix the code to the installed API while preserving the graph order and ID links.

## Layering

```text
section.cursor-trail-region (position: relative; isolation: isolate; overflow: hidden)
  static image or dark background (always present)
  div.cursor-trail-layer[aria-hidden=true] (absolute, full bleed)
    capability gate -> one Shader canvas
  semantic content and controls (relative, higher z-index)
```

- On a photographic hero, start with `mix-blend-mode: screen` and opacity 0.72-0.82.
- On a near-black standalone section, use normal blending so the dark gradient is the section background.
- Never sacrifice text contrast. Do not place a pointer-capturing wrapper above links; content stays at a higher stacking level.
- Test whether the canvas should ignore pointer events based on whether ripples need pointer position over interactive areas.

## Capability and lifecycle gates

Mount the shader only when all pass:

- `navigator.gpu` exists.
- `(hover: hover) and (pointer: fine)` matches.
- `prefers-reduced-motion: reduce` does not match.
- `prefers-reduced-transparency: reduce` does not match.
- Document visible and window focused.
- `IntersectionObserver` reports the section near the viewport.

Listen for preference, visibility, blur, and focus changes; disconnect the observer and remove listeners on cleanup. Unmounting is the pause mechanism; no hidden GPU loop offscreen.

CSS fallback in addition to JS gates:

```css
@media (prefers-reduced-motion: reduce), (prefers-reduced-transparency: reduce), (hover: none), (pointer: coarse) {
  .cursor-trail-layer { display: none; }
}
```

## Framework adaptation

- **React/Next**: two modules. `CursorTrailGate.tsx` is lightweight and lazy-loads `CursorTrailShader.tsx` (`next/dynamic` with `ssr: false` or equivalent) only after eligibility checks pass. Both client components in App Router.
- **Vue/Svelte/Solid**: same split: host component + dynamically imported shader component; preserve graph order and IDs.
- **Plain JS**: follow the official plain-JS guide if available; preserve gates and static fallback. Do not reimplement a different effect and call it this graph.

## Validation checklist

- [ ] One canvas and one shader engine.
- [ ] Graph order and both ID links exact.
- [ ] Static content exists in server-rendered HTML.
- [ ] Keyboard focus and activation work above the canvas.
- [ ] No shader chunk requested on unsupported WebGPU, touch-only, or reduced-motion paths.
- [ ] Shader unmounts offscreen, on blur, and in hidden tabs.
- [ ] Reduced motion, reduced transparency, forced colors, coarse pointers hide the layer.
- [ ] Production build, lint, focused tests pass.
- [ ] No hotlinks to Shaders preview/data domains.

## Common failures

| Symptom | Cause | Fix |
|---|---|---|
| Gradient visible, no dots | Broken links | Restore `source: "trailFlow"`, `id="trailFlow"`, `maskSource="trailDots"`, `id="trailDots"` |
| Static dots everywhere | `dotSize` not driven | Keep inline map driver and both driver components `visible={false}` |
| Links not clickable | Stacking | Fix z-index; no pointer-capturing wrapper above content |
| SSR or hydration error | Shader imported on server | Isolate import in client-only dynamic module |
| Large initial bundle | Eager import | Capability checks in lightweight gate first |
| GPU runs offscreen | No unmount | IntersectionObserver unmount + visibility/focus cleanup |
