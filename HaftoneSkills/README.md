# /designerhaftone

A single reusable skill for premium monochrome logo, halftone, generative art, motion design, interactive 3D, and web UI engineering.

## Install / use
1. Copy the `designerhaftone` folder into your agent's skills directory.
2. Make sure the agent indexes `SKILL.md` and `style.json`.
3. Invoke `/designerhaftone` and describe the requested build or scoped upgrade.
4. Open `demo/index.html` in a browser to explore the included interactive halftone playground.

## Structure
- `SKILL.md` — complete skill instructions and A–Z workflow.
- `style.json` — skill metadata and design tokens.
- `agents/` — implementation-agent operating contract.
- `demo/` — working browser demo and supplied reference images.
- `examples/` — copy-ready prompt recipes.
- `references/` — visual direction and asset guide.
- `scripts/` — package sanity validator.

The skill is designed to be selective: for existing-project upgrades, add only the requested capabilities and preserve unrelated code and behavior.
