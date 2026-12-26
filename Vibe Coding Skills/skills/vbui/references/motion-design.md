# Motion design

Adapted from the LottieFiles motion-design-skill. Focused skill: `../../vbui-motion/SKILL.md`.

## 8-step motion design checklist

1. **Purpose**: what should the viewer feel or understand? If no answer, do not animate.
2. **Archetype**: pick one personality (Playful, Premium, Corporate, Energetic) and stay in it.
3. **Hierarchy**: identify the primary element in the scene; everything else supports it.
4. **Timing**: choose duration from the element table and scale for distance.
5. **Easing**: entrance ease-out, exit ease-in, on-screen ease-in-out; pick one curve family.
6. **Choreography**: sequence beats with stagger; respect the total stagger budget.
7. **Physics and material**: match weight, mass, and overshoot to the subject.
8. **Reduced motion and delivery**: still works with motion off; export/implement in the target format.

## Three pillars

| Pillar | Question | Failure |
|---|---|---|
| Emotional Intent | What should the user feel? | Motion feels random or mismatched to brand |
| Visual Narrative | What is the story of the scene? | Everything moves at once, no focus |
| Motion Craft | Are timing, easing, weight correct? | Robotic linear moves or floaty, overlong transitions |

## Personality archetypes

| Archetype | Quick | Standard | Slow | Easing character |
|---|---|---|---|---|
| Playful | 150ms | 250ms | 400ms | Bounce/overshoot 10-25% allowed |
| Premium | 350ms | 500ms | 800ms | No overshoot, gentle long ease |
| Corporate | 200ms | 300ms | 450ms | Clean ease-out, minimal bounce |
| Energetic | 100ms | 180ms | 300ms | Fast, decisive, tight staccato |

## Timing tables

### Duration by element

| Element | Duration |
|---|---|
| Tooltip / micro-feedback | 80-120ms |
| Button / toggle | 120-180ms |
| Icon transition | 150-250ms |
| Card enter/exit | 200-350ms |
| Modal / dialog | 300-400ms |
| Page transition | 400-600ms |
| Dramatic reveal | 600-1200ms |
| Ambient | 2000-20000ms |

### Distance scaling

| Travel | Multiplier |
|---|---|
| 50px | 0.8x |
| 100px | 1.0x |
| 200px | 1.3x |
| 300px | 1.5x |
| 400px | 1.6x |
| Full screen | 1.8-2.0x |

Enter = base duration (100%). Exit = 65-75% of entrance.

### Interactive latency ceilings

| Interaction | Max |
|---|---|
| Hover | 100ms |
| Press / tap | 150ms |
| Release / settle | 200-300ms |
| Error shake | 300-400ms |
| Long press threshold | 500-800ms |
| Drag start | 50ms |

### Easing standards

| Name | Cubic bezier | Use |
|---|---|---|
| MD3 Standard | `(0.2, 0, 0, 1)` | Default on-screen, snappy UI |
| MD3 Emphasized | `(0.05, 0.7, 0.1, 1)` | Entrances, hero moments |
| MD3 Accelerate | `(0.3, 0, 1, 1)` | Exits |
| MD3 Decelerate | `(0, 0, 0, 1)` | Entering |
| Apple HIG | `(0.25, 0.1, 0.25, 1)` | iOS-like default |
| Gentle float | `(0.4, 0, 0.2, 1)` | Ambient loops |
| Bounce settle | `(0.175, 0.885, 0.32, 1.275)` | Playful settle |
| Elastic snap | `(0.68, -0.55, 0.265, 1.55)` | Dramatic, rare |

Directional rule: entrance = ease-out, exit = ease-in, on-screen movement = ease-in-out, looping = sine, progress/rotation = linear.

### Material and spring

| Material | Duration scale | Overshoot |
|---|---|---|
| Rigid (metal) | 1.2x | 0% |
| Elastic (rubber) | 0.8x | 15-25% |
| Fluid (water) | 1.5x | 5% |
| Paper (cards) | 1.0x | 3-5% |
| Gas (smoke) | 2.0x | 0% |
| Glass | 0.9x | 0% |

Springs: very stiff 400+ / damping 25-30; standard 250-350 / 18-24; bouncy 150-250 / 10-15; very bouncy 100-200 / 5-10; gentle 100-150 / 20-25. Damping ratio < 1 oscillates, 1 is fastest without oscillation, > 1 settles slowly.

### Stagger

| Pattern | Delay per item | Budget |
|---|---|---|
| Micro cascade | 20-40ms | under 200ms |
| Standard | 50-100ms | under 400ms |
| Dramatic | 100-200ms | under 600ms |
| Wave | 30-60ms | under 500ms |

Direction: top-to-bottom for lists, left-to-right for rows, center-out for hero, reverse for exits. Total stagger under 500ms.

### Overshoot budget

Success 5-10%, feedback 2-5%, celebration 15-25%, error 0%, premium 0%.

## The 1/3 rules

- One third of the timeline is anticipation/preparation, two thirds action and settle for character-driven animation; for UI, anticipation is usually zero and the move itself dominates.
- When a scene has multiple elements, only about a third should be moving at any moment; the rest hold still so the eye has anchors.
- Secondary motion (follow-through) should be about one third the amplitude of the primary move.

## Property selection

| Animate | Avoid |
|---|---|
| `transform: translate/scale/rotate` | `top`, `left`, `width`, `height` |
| `opacity` | Animating `box-shadow` on large areas |
| `clip-path` for reveals (sparingly) | `filter: blur()` on full-screen layers |
| CSS custom properties driving transform | Layout-affecting margins in keyframes |

## Choreography patterns

- Enter: fade + rise (opacity 0 to 1, translateY 12-24px to 0), 300-700ms ease-out.
- Micro emphasis: scale 0.98 to 1 + fade, 150-250ms.
- Exit: fade + slight scale down or slide, 65-75% of enter duration, ease-in.
- Hover lift: translateY -2 to -6px, shadow grows slightly, 120-200ms.
- Modal: scrim fade 200ms; panel scale 0.96 to 1 + fade 250-350ms; exit 180-250ms.
- Page transition: shared header stays; content crossfades 200ms + rise 12px, total 400-500ms.

## Reduced motion policy

- Keep content visible; never hide content until an animation plays.
- Replace movement with instant state change or a short opacity fade (<=150ms).
- Disable parallax, scroll-scrub, auto-rotating carousels, ambient loops, and decorative canvas animation; render a still frame.
- Use `@media (prefers-reduced-motion: reduce)` in CSS and `matchMedia` in JS. Wrap non-essential animation in `@media (prefers-reduced-motion: no-preference)`.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Feels sluggish | Too long or linear easing | Shorten 20-30%, add ease-out |
| Feels mechanical | Linear or uniform timing everywhere | Use ease-in-out and vary durations |
| Feels cheap | Bounce on serious UI, too much overshoot | Remove overshoot, use premium timings |
| Jerky | Animating layout properties or heavy filters | Animate transform/opacity only |
| Confusing | Too many things moving; no hierarchy | One focal move, stagger the rest, hold still elements |
| Repetitive | Same entrance on every section | Reserve motion for first view and key actions |
