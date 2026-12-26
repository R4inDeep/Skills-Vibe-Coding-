# UI search tool

`scripts/ui_search.py` is an offline search and design-system generator. Python 3 standard library only; no network, no install. It is a compact, self-contained knowledge base adapted from the ui-ux-pro-max skill (nextlevelbuilder/ui-ux-pro-max-skill, MIT), not a copy of its full dataset.

## Commands

```bash
python skills/vbui/scripts/ui_search.py "<query>" [options]
```

| Option | Effect |
|---|---|
| `--domain <name>` | Restrict to one domain (default `all`). |
| `--limit <n>` | Number of results (default 5). |
| `--json` | Machine-readable output for scripts and agents. |
| `--design-system` | Generate a complete design system from the query. |
| `--variance low\|medium\|high` | Style variance dial for design-system mode. |
| `--motion low\|medium\|high` | Motion intensity dial. |
| `--density compact\|comfortable\|airy` | Spacing density dial. |
| `--list-domains` | List domains and counts. |
| `--stats` | Dataset counts per domain. |

## Domains

| Domain | Contents |
|---|---|
| `style` | Named visual directions with palette hints, typography mood, motion feel, use cases. |
| `color` | Curated palettes (dark/light) with bg, surface, text, muted, accent, border, mood tags. |
| `typography` | Font pairings (display + body + optional mono) with fallbacks and use cases. |
| `ux` | UX and accessibility guidelines with category and priority. |
| `icons` | Icon library choices and usage rules. |
| `gsap` | Motion presets: from/to values, duration, ease, stagger, use case. |
| `chart` | Chart type recommendations by data shape. |
| `landing` | Landing page section patterns and order. |
| `product` | Product type to style/palette/pattern mapping. |
| `stack` | Framework and stack notes with commands and pitfalls. |

## Examples

```bash
# Design system from a product brief
python skills/vbui/scripts/ui_search.py "fintech dashboard dark data-dense" --design-system

# Force a calmer or bolder result
python skills/vbui/scripts/ui_search.py "portfolio editorial" --design-system --variance high --motion low --density airy

# Domain searches
python skills/vbui/scripts/ui_search.py "glass frosted dark" --domain style
python skills/vbui/scripts/ui_search.py "warm neutral" --domain color --limit 3
python skills/vbui/scripts/ui_search.py "serif editorial" --domain typography
python skills/vbui/scripts/ui_search.py "keyboard focus modal" --domain ux
python skills/vbui/scripts/ui_search.py "hover lift card" --domain gsap --json
python skills/vbui/scripts/ui_search.py "time series" --domain chart
python skills/vbui/scripts/ui_search.py "saas launch" --domain landing
python skills/vbui/scripts/ui_search.py "ecommerce product" --domain product
```

## Search behavior

- Query is lowercased and split into tokens; tokens are matched against name, tags, and body text, with higher weight on name and tags.
- Results are ranked by score, then stable order. Ties keep dataset order.
- Empty result prints a clear message and exits 0; it does not invent entries. Try broader tokens or another domain, or fall back to `references/design-rules.md`.
- `--design-system` output includes: chosen product type, style, palette tokens (CSS custom properties), typography pairing, motion personality, key patterns, and anti-patterns to avoid. With `--json`, the same object is emitted for tooling.

## Using results in code

The design-system CSS block is ready to paste into `:root`. Treat palette values as starting points: verify text contrast (4.5:1) against actual backgrounds, and adapt neutrals to the brand. Restraint rules in `../SKILL.md` still override dataset suggestions: never adopt a garish or neon-heavy palette just because a style entry lists one.

## When the tool cannot run

If Python is unavailable, read the tables in `references/design-rules.md` and choose a style direction manually. Do not fabricate search output.
