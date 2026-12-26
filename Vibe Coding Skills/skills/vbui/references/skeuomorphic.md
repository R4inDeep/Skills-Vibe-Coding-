# Skeuomorphic surfaces

Adapted from the skeuomorphic-ui skill (MengTo/Skills, MIT). Tactile, physical surfaces (pressed, carved, raised, soft plastic, enamel, metal) without becoming glossy or cartoonish.

## Use when

A card, button, switch, dial, input, toolbar, or control should feel tactile and physical. Flat surfaces that need depth. Premium hardware-like UI (audio gear, instruments, dashboards).

Do not mix skeuomorphism, glassmorphism, and neumorphism in the same component. Choose one material per component: soft plastic, enamel, ceramic, metal, or rubber.

## Surface recipe

1. Rounded shape with a soft vertical gradient: lighter top, darker bottom.
2. 1px gradient border (via padding-box/border-box layering) for a reflective edge.
3. Stack outer shadows for elevation and inset shadows for carved depth.
4. Fine top-edge highlight and darker lower edge.
5. Text and icon shadows sparingly for embossing.
6. Micro texture only at scale that supports it: dots, grain, seams, tiny specular marks.
7. Transitions 160-240ms, tactile and short.
8. Depth is directional: light from top, shadow below. No pure black shadows; use tinted grays.

## Tokens

```css
:root {
  --sk-bg-top: #f8fafc;
  --sk-bg-mid: #e9eef5;
  --sk-bg-bottom: #cfd7e4;
  --sk-edge-top: rgba(255, 255, 255, 0.82);
  --sk-edge-bottom: rgba(79, 93, 122, 0.34);
  --sk-shadow: rgba(31, 41, 55, 0.18);
  --sk-shadow-deep: rgba(31, 41, 55, 0.28);
  --sk-highlight: rgba(255, 255, 255, 0.72);
}
```

For dark materials, shift the gradient to `#1e293b` to `#0f172a` with edge highlight alpha 0.18-0.28 and shadow `rgba(2, 6, 23, 0.5)`. Text contrast must still reach 4.5:1.

## Raised surface

```css
.sk-surface {
  position: relative;
  border: 1px solid transparent;
  border-radius: 22px;
  background:
    linear-gradient(180deg, var(--sk-bg-top), var(--sk-bg-mid) 48%, var(--sk-bg-bottom)) padding-box,
    linear-gradient(180deg, var(--sk-edge-top), rgba(255, 255, 255, 0.22) 45%, var(--sk-edge-bottom)) border-box;
  box-shadow:
    0 18px 34px var(--sk-shadow),
    0 5px 12px rgba(31, 41, 55, 0.12),
    inset 0 1px 0 var(--sk-highlight),
    inset 0 -1px 0 rgba(79, 93, 122, 0.24);
  transition: box-shadow 200ms ease, transform 200ms ease, background 200ms ease;
}
.sk-surface::after {
  content: "";
  position: absolute;
  inset: 1px 1px auto;
  height: 35%;
  border-radius: inherit;
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.42), transparent);
  pointer-events: none;
}
```

## Pressed surface

For active buttons, toggled controls, selected tabs, inset wells.

```css
.sk-surface.is-pressed {
  transform: translateY(1px);
  background:
    linear-gradient(180deg, #d5dce8, #eef2f7 52%, #f8fafc) padding-box,
    linear-gradient(180deg, rgba(72, 84, 112, 0.38), rgba(255, 255, 255, 0.62)) border-box;
  box-shadow:
    inset 0 4px 10px rgba(31, 41, 55, 0.22),
    inset 0 -1px 0 rgba(255, 255, 255, 0.72),
    0 4px 10px rgba(31, 41, 55, 0.10);
}
```

## Embossed text and icons

```css
.sk-label {
  color: #334155;
  text-shadow: 0 1px 0 rgba(255, 255, 255, 0.78), 0 -1px 0 rgba(31, 41, 55, 0.12);
}
.sk-icon {
  filter: drop-shadow(0 1px 0 rgba(255, 255, 255, 0.78)) drop-shadow(0 -1px 0 rgba(31, 41, 55, 0.14));
}
```

Embossed text lowers contrast; verify 4.5:1 on the finished composite and drop the text-shadow on small sizes.

## Micro texture

```css
.sk-texture {
  background-image:
    radial-gradient(circle at 20% 30%, rgba(255, 255, 255, 0.34) 0 1px, transparent 1.5px),
    radial-gradient(circle at 70% 65%, rgba(31, 41, 55, 0.08) 0 1px, transparent 1.5px);
  background-size: 18px 18px, 22px 22px;
}
```

Texture should be felt, not noticed. Keep opacity low; skip on small controls.

## Interaction

- Convert a raised button to `.is-pressed` on `:active` and toggle state; on keyboard `Space`/`Enter` the same pressed class applies.
- Keep focus rings visible above shadows: 2px outline with 2px offset in the accent color.
- Disabled controls flatten: reduced shadow, 0.6 opacity, `cursor: not-allowed`, no transform.
- Do not shift layout bounds on press; 1px translate inside a fixed-size wrapper is fine.

## Taste rules

- One material per component.
- Keep depth directional.
- Heavy pressed effects only on interactive states, not every surface.
- Reduce texture on small controls.
- Rounded corners stay smooth at rendered size; use even radii.
- Physical detail must not compete with content; the content is still the interface.

## Quick checks

- Raised state has brighter top edge and darker lower edge.
- Pressed state reverses depth with inset shadows.
- Text and icons remain readable after shadows and texture.
- Gradient border is 1px and subtle.
- Contrast passes in light and dark materials; keyboard focus visible; 160-240ms transitions.
