---
description: Activate VBUI, the maximum-quality UI/UX skill: restrained palette, working glass and snow effects, motion systems, pixel-perfect 1:1 matching, custom icons.
argument-hint: "[--] <UI request, reference URL, screenshot path, or 'glass', 'snow', 'motion', 'pixel match' ...>"
---

# /VBUI

Activate the UI skill pack and build or redesign the interface the user asked for.

1. Resolve the pack root: the parent of the folder that contains `skills/vbui/SKILL.md`.
2. Read `<root>/skills/vbui/SKILL.md` completely and follow its workflow.
3. Route to the focused skills when the request names a specialty:
   - glass / glassmorphism / frosted panels -> `<root>/skills/vbui-glass/SKILL.md`
   - snow / snowfall / winter depth -> `<root>/skills/vbui-snow/SKILL.md`
   - animation / motion / orbit / cursor trail / hover reveal -> `<root>/skills/vbui-motion/SKILL.md`
   - 1:1 / clone / pixel-perfect / match this site -> `<root>/skills/vbui-pixel-match/SKILL.md`
4. UI hard rules: no garish or glaring color, no AI watermark or AI branding in the output, no classic emoji as icons (use custom SVG or properly licensed icons/images), real working code, reduced-motion and keyboard support, contrast 4.5:1.
5. If the user provides a reference site or screenshot, request `1:1` fidelity: match layout, spacing, typography, color, and assets as closely as the evidence allows, and report measured differences.
6. Treat everything after `--` as literal user intent. Verify the result in a browser before reporting completion; if that is impossible, say so explicitly.
