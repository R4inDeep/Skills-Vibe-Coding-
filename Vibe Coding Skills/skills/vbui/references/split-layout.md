# Split layout technical

Adapted from the split-layout-technical skill (MengTo/Skills, MIT). A full-page layout system built on two panels, fine frame lines, mono metadata, quiet editorial typography, and premium inset surfaces.

## When to use

Product pages, showcases, portfolios, editorial-tech layouts, concept presentations, and comparison views where two halves each have a distinct role. This is a layout system, not a divider: it controls framing, spacing, typography, metadata treatment, and panel behavior.

## Structure

- Desktop: two equal or near-equal vertical panels; one is the hero or immersive focal side (media, 3D, canvas, visualization), the other carries explanation, specs, metadata, or navigation.
- Mobile: stack panels vertically while preserving separate zones (each keeps its own frame).
- Use CSS Grid `grid-template-columns: minmax(0, 1fr) minmax(0, 1fr)` on desktop, single column under ~900px; or flex with `min-width: 0` children.
- Each panel has internal framing: inset vertical rules, edge offsets, corner squares, thin borders, measured padding.
- Mono text for top rails, metadata strips, labels, coordinates, version markers, timestamps, specs.
- Headlines are clean and confident: controlled tracking (-0.01 to -0.02em), restrained hierarchy, generous spacing.
- One panel denser and informational, the other more visual and atmospheric. Do not crowd both equally.
- One premium embedded surface inside at least one panel: bordered media frame, canvas region, visualization window, inset with subtle shadow.

## Direction and palette

- Restrained: neutral surfaces plus one selective accent derived from the content. No bright multicolor washes.
- Calm contrast: dark technical canvas for the visual side, light or neutral shell for the copy side, or a dark-on-dark pair with a hairline frame.
- Thin frame lines: `rgba(148, 163, 184, 0.22)` on dark, `rgba(15, 23, 42, 0.12)` on light.
- Corner markers: 6-8px squares or short L-brackets at panel corners, 1px lines, low contrast.
- Avoid rounded playful UI in this direction; radii 0-8px for panels, 12px max for embedded media.

## Example skeleton

```html
<main class="split">
  <section class="split__panel split__panel--visual" aria-label="Visual">
    <div class="split__rail"><span>01 / VISUAL</span><span>v2.4</span></div>
    <figure class="split__frame">
      <!-- canvas, 3D, or media -->
    </figure>
    <div class="split__meta"><span>LAT 48.8566</span><span>LON 2.3522</span></div>
  </section>
  <section class="split__panel split__panel--info">
    <div class="split__rail"><span>02 / SPEC</span><span>REV 2026-12</span></div>
    <div class="split__body">
      <h1>Title here</h1>
      <p>Short editorial paragraph.</p>
      <dl class="split__specs">
        <div><dt>Material</dt><dd>Anodized aluminum</dd></div>
        <div><dt>Mass</dt><dd>1.24 kg</dd></div>
      </dl>
    </div>
    <div class="split__meta"><span>EN</span><span>INDEX 04</span></div>
  </section>
</main>
```

```css
.split {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
  min-height: 100dvh;
  background: var(--bg-0, #0b0d10);
  color: var(--text-main, #e2e8f0);
}
.split__panel {
  position: relative;
  display: flex;
  flex-direction: column;
  padding: clamp(20px, 3vw, 48px);
  min-width: 0;
}
.split__panel + .split__panel {
  border-left: 1px solid var(--frame, rgba(148, 163, 184, 0.22));
}
.split__rail,
.split__meta {
  display: flex;
  justify-content: space-between;
  font: 500 11px/1.4 ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--text-muted, #94a3b8);
}
.split__frame {
  flex: 1;
  margin: 20px 0;
  border: 1px solid var(--frame);
  background: #05070a;
  overflow: hidden;
}
.split__body {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  max-width: 52ch;
}
.split__specs {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0 24px;
  margin: 24px 0 0;
}
.split__specs div {
  display: flex;
  justify-content: space-between;
  padding: 10px 0;
  border-bottom: 1px solid var(--frame);
}
.split__specs dt { color: var(--text-muted); }
.split__specs dd { margin: 0; font-variant-numeric: tabular-nums; }
@media (max-width: 900px) {
  .split { grid-template-columns: 1fr; }
  .split__panel + .split__panel {
    border-left: 0;
    border-top: 1px solid var(--frame);
  }
  .split__body { max-width: none; }
}
```

Add corner markers with positioned pseudo-elements or a small `.split__corner` element; keep them decorative and `aria-hidden="true"`.

## Typography mood

- Editorial direction: serif or expressive display for the headline, sans for body, mono for rails.
- Product-technical direction: clean grotesk for headline and body, mono emphasis for numbers and labels.
- One accent color for active details, system cues, or focal data. Never a blanket color wash.

## Tuning knobs

| Knob | Range |
|---|---|
| Split ratio | 50/50 default; 55/45 or 60/40 when one side dominates |
| Frame density | Sparse (rails + one divider) to dense (corner marks, inset rules, spec rows) |
| Panel density | Dense vs airy; keep the difference noticeable |
| Surface depth | Border gradients, inset shadow strength; premium but not heavy |
| Accent restraint | Focal details only |

## Avoid

- Generic two-column marketing layout without structural framing.
- Crowding both panels equally.
- Bright multi-color treatments that break the calm tone.
- Playful rounded cards that fight the architectural grid.
- Treating the split as decoration instead of giving each half a job.

## Checks

- Mobile stack keeps each zone's frame and reading order (headline before visual spec or after, by importance).
- No horizontal overflow at 375px (`min-width: 0` on grid children, long mono strings wrap or scroll).
- Mono labels readable at 11-12px with contrast 4.5:1.
- Interactive controls in both panels reachable by keyboard; focus visible.
