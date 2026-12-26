#!/usr/bin/env python3
"""Offline UI/UX search and design-system generator for the VBUI skill pack.

Standard library only. Dataset adapted from the ui-ux-pro-max skill
(nextlevelbuilder/ui-ux-pro-max-skill, MIT); entries are a compact curated subset.

Usage:
  python ui_search.py "dark glass dashboard" --design-system
  python ui_search.py "keyboard focus modal" --domain ux
  python ui_search.py "hover lift card" --domain gsap --json
  python ui_search.py --list-domains
  python ui_search.py --stats
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

# ---------------------------------------------------------------------------
# Dataset
# ---------------------------------------------------------------------------

STYLES: list[dict[str, Any]] = [
    {
        "id": "minimal-technical",
        "name": "Minimal Technical",
        "tags": ["minimal", "technical", "developer", "dashboard", "b2b", "clean", "boring", "saas"],
        "mood": "Calm, precise, low-noise",
        "palette_hint": "Neutral slate surfaces, one blue or teal accent, hairline borders",
        "type_mood": "Neo-grotesk or geometric sans with mono metadata",
        "motion": "Fast and restrained: 150-240ms ease-out, opacity and small translate",
        "use_for": "Developer tools, dashboards, admin panels, API products",
        "avoid": "Decorative gradients, oversized display type, playful bounce",
    },
    {
        "id": "editorial",
        "name": "Editorial",
        "tags": ["editorial", "content", "blog", "portfolio", "magazine", "serif", "publishing", "longform"],
        "mood": "Quiet, literary, confident",
        "palette_hint": "Warm paper neutrals, near-black ink, one muted accent",
        "type_mood": "Serif display with humanist sans body, mono for captions",
        "motion": "Gentle fades and short rises, 300-500ms",
        "use_for": "Articles, documentation hubs, portfolios, agency sites",
        "avoid": "Neon accents, dense chrome, heavy shadows",
    },
    {
        "id": "dark-glass",
        "name": "Dark Glass",
        "tags": ["glass", "glassmorphism", "frosted", "blur", "dark", "premium", "hero", "backdrop", "aurora"],
        "mood": "Premium, nocturnal, layered",
        "palette_hint": "Deep navy background, translucent navy panels, soft blue accent",
        "type_mood": "Clean grotesk with high-contrast text; mono for labels",
        "motion": "Slow ambient drift, 300-600ms, snow or particle depth optional",
        "use_for": "Product heroes, dashboards over imagery, modals, feature panels",
        "avoid": "Glass on every card, low-contrast muted text, glowing borders on all sides",
    },
    {
        "id": "light-glass",
        "name": "Light Glass",
        "tags": ["glass", "frosted", "light", "airy", "translucent", "soft", "ios"],
        "mood": "Light, airy, crisp",
        "palette_hint": "White translucent fill at 72-90% opacity, slate text, one cool accent",
        "type_mood": "Geometric sans, medium weights",
        "motion": "Quick 160-260ms ease-out",
        "use_for": "iOS-style apps, marketing cards over soft gradients, navbars",
        "avoid": "Thin glass over busy photos without a scrim",
    },
    {
        "id": "skeuomorphic",
        "name": "Skeuomorphic Tactile",
        "tags": ["skeuomorphic", "tactile", "physical", "soft-plastic", "metal", "hardware", "audio", "pressed", "carved"],
        "mood": "Tactile, crafted, hardware-like",
        "palette_hint": "Soft vertical gradient surfaces, tinted shadows, 1px reflective edge",
        "type_mood": "Rounded or neutral sans, medium weight labels",
        "motion": "160-240ms physical press and release",
        "use_for": "Audio controls, instruments, switches, premium hardware marketing",
        "avoid": "Mixing with glass in one component, glossy cartoon effects",
    },
    {
        "id": "split-technical",
        "name": "Split Technical",
        "tags": ["split", "two-panel", "technical", "architectural", "showcase", "mono", "frame", "spec"],
        "mood": "Architectural, measured, controlled",
        "palette_hint": "Neutral dark or paper shell with hairline frame lines and one accent",
        "type_mood": "Quiet editorial display plus mono rails and labels",
        "motion": "Minimal, precise; shared-clock reveals",
        "use_for": "Product showcases, portfolios, comparison pages, concept presentations",
        "avoid": "Rounded playful cards, bright multicolor treatments",
    },
    {
        "id": "bento",
        "name": "Bento Grid",
        "tags": ["bento", "grid", "cards", "feature", "modular", "landing", "layout"],
        "mood": "Modular, scannable, modern",
        "palette_hint": "Neutral tiles with one highlighted tile in accent tint",
        "type_mood": "Geometric sans, tight display tracking",
        "motion": "Staggered tile entrance, 40-70ms per tile, hover lift 2-4px",
        "use_for": "Feature sections, product overviews, dashboards",
        "avoid": "Tiles with unequal visual weight and no hierarchy",
    },
    {
        "id": "swiss",
        "name": "Swiss Typographic",
        "tags": ["swiss", "grid", "typographic", "poster", "high-contrast", "minimal", "structured"],
        "mood": "Objective, sharp, structured",
        "palette_hint": "White or off-white, black ink, one primary red or blue accent",
        "type_mood": "Strong grotesk with tight tracking, large scale contrast",
        "motion": "Very little; occasional mask reveals",
        "use_for": "Portfolios, cultural sites, editorial landing pages",
        "avoid": "Soft shadows, rounded corners everywhere, decorative texture",
    },
    {
        "id": "warm-humanist",
        "name": "Warm Humanist",
        "tags": ["warm", "soft", "human", "consumer", "health", "friendly", "rounded", "wellness"],
        "mood": "Approachable, calm, trustworthy",
        "palette_hint": "Warm off-white, stone text, muted terracotta or sage accent",
        "type_mood": "Humanist sans or soft serif, generous line height",
        "motion": "Soft ease-out, 180-300ms, no bounce",
        "use_for": "Health, education, consumer apps, community products",
        "avoid": "Clinical pure white, harsh black, neon status colors",
    },
    {
        "id": "data-dense",
        "name": "Data Dense",
        "tags": ["analytics", "dashboard", "table", "dense", "admin", "data", "charts", "ops", "monitoring"],
        "mood": "Efficient, legible under load",
        "palette_hint": "Low-chroma surfaces, semantic status colors only, strong tabular numerals",
        "type_mood": "Neutral sans 13-14px UI scale plus mono for IDs",
        "motion": "Near-instant 100-180ms state changes; no decorative loops",
        "use_for": "Analytics, ops consoles, financial terminals, admin tools",
        "avoid": "Oversized hero type, spacious cards that waste vertical room",
    },
    {
        "id": "luxury-serif",
        "name": "Luxury Serif",
        "tags": ["luxury", "premium", "fashion", "serif", "editorial", "elegant", "spa", "jewelry"],
        "mood": "Refined, spacious, restrained",
        "palette_hint": "Deep charcoal or ivory, muted gold or bronze accent, no gradients on text",
        "type_mood": "High-contrast serif display with light sans body",
        "motion": "Slow 400-700ms fades and reveals, no bounce",
        "use_for": "Fashion, hospitality, jewelry, premium services",
        "avoid": "Loud sale badges, stock-photo collages, multiple accent colors",
    },
    {
        "id": "playful-rounded",
        "name": "Playful Rounded",
        "tags": ["playful", "rounded", "friendly", "kids", "consumer", "colorful", "fun", "education"],
        "mood": "Friendly, energetic, soft",
        "palette_hint": "Cream base, two muted brights (not neon), dark ink",
        "type_mood": "Rounded geometric sans, bold headings",
        "motion": "150-300ms, small overshoot 8-12% allowed",
        "use_for": "Kids products, casual games, community apps",
        "avoid": "Full-saturation rainbow palettes and constant bouncing",
    },
    {
        "id": "terminal-mono",
        "name": "Terminal Mono",
        "tags": ["terminal", "cli", "developer", "mono", "dark", "hacker", "code", "devtools"],
        "mood": "Direct, technical, utilitarian",
        "palette_hint": "Near-black with slightly warm or cool cast, one syntax accent",
        "type_mood": "Monospace throughout or mono display with sans body for long text",
        "motion": "Cursor blink optional, 120-180ms state changes",
        "use_for": "CLI tools, devtools landing pages, status pages",
        "avoid": "Fake terminal typing that hides content; low-contrast green on black",
    },
    {
        "id": "aurora-ambient",
        "name": "Aurora Ambient",
        "tags": ["aurora", "gradient", "ambient", "dark", "glow", "hero", "mesh", "soft"],
        "mood": "Atmospheric, modern, calm",
        "palette_hint": "Deep navy base with two low-alpha radial glows, white text, one accent",
        "type_mood": "Clean sans, serif optional for hero",
        "motion": "Very slow drift 8-20s, pause offscreen, still frame under reduced motion",
        "use_for": "Hero sections, launch pages, AI and infrastructure products",
        "avoid": "High-saturation rainbow blobs, glow behind body text, animated gradients on buttons",
    },
    {
        "id": "clinical-clean",
        "name": "Clinical Clean",
        "tags": ["clinical", "medical", "health", "clean", "white", "trust", "enterprise", "government"],
        "mood": "Clear, trustworthy, restrained",
        "palette_hint": "White and pale blue-grey, navy text, one medical blue accent",
        "type_mood": "Neutral sans, high legibility, tabular numerals",
        "motion": "Minimal 150-220ms, focus on feedback",
        "use_for": "Healthcare portals, insurance, government services, enterprise tools",
        "avoid": "Decorative illustration noise, low-contrast grey on grey",
    },
    {
        "id": "material-expressive",
        "name": "Material Expressive",
        "tags": ["material", "android", "google", "expressive", "mobile", "app", "tonal"],
        "mood": "Friendly, tonal, structured",
        "palette_hint": "Tonal palettes derived from one seed color, surface containers, clear elevation",
        "type_mood": "Roboto Flex or platform default sans",
        "motion": "MD3 standard and emphasized easing, 150-400ms",
        "use_for": "Android apps, cross-platform tools following Material 3",
        "avoid": "Mixing Material elevation with glass or skeuomorphic shadows",
    },
]

PALETTES: list[dict[str, Any]] = [
    {"id": "slate-mist-dark", "name": "Slate Mist (dark)", "tags": ["slate", "blue", "dark", "calm", "tech", "glass", "saas"], "mode": "dark",
     "tokens": {"bg": "#020617", "bg_alt": "#0b1220", "surface": "#111c2e", "surface_strong": "#16233a", "text": "#e2e8f0", "muted": "#94a3b8", "accent": "#60a5fa", "accent_2": "#818cf8", "border": "#1e293b", "success": "#4ade80", "warning": "#fbbf24", "danger": "#f87171"},
     "note": "Default for dark glass and technical dashboards. Muted text meets 4.5:1 on bg_alt."},
    {"id": "graphite-dark", "name": "Graphite (dark)", "tags": ["graphite", "neutral", "dark", "developer", "terminal", "mono"], "mode": "dark",
     "tokens": {"bg": "#0b0d10", "bg_alt": "#12161b", "surface": "#161b22", "surface_strong": "#1c232c", "text": "#e6edf3", "muted": "#8b949e", "accent": "#58a6ff", "accent_2": "#3fb950", "border": "#2a323c", "success": "#3fb950", "warning": "#d29922", "danger": "#f85149"},
     "note": "GitHub-adjacent neutral dark. Good for developer tools and code-heavy UI."},
    {"id": "midnight-warm-dark", "name": "Midnight Warm (dark)", "tags": ["warm", "amber", "dark", "editorial", "premium", "evening"], "mode": "dark",
     "tokens": {"bg": "#0f1014", "bg_alt": "#14151c", "surface": "#181a22", "surface_strong": "#1f222c", "text": "#ece9e2", "muted": "#a1a1aa", "accent": "#d9a066", "accent_2": "#8a9bb8", "border": "#262833", "success": "#8fbf8f", "warning": "#e0b15e", "danger": "#e07a6a"},
     "note": "Warm dark palette for editorial and premium product sites."},
    {"id": "forest-calm-dark", "name": "Forest Calm (dark)", "tags": ["green", "forest", "dark", "calm", "wellness", "sustainability"], "mode": "dark",
     "tokens": {"bg": "#0a1210", "bg_alt": "#0e1a16", "surface": "#12241e", "surface_strong": "#182f27", "text": "#e3ece7", "muted": "#8fa69a", "accent": "#6fbf9a", "accent_2": "#c9a96e", "border": "#1d332b", "success": "#6fbf9a", "warning": "#d8b26a", "danger": "#e08a7a"},
     "note": "Muted green dark theme for sustainability, finance, and wellness."},
    {"id": "ocean-teal-dark", "name": "Ocean Teal (dark)", "tags": ["teal", "ocean", "cyan", "dark", "data", "dashboard"], "mode": "dark",
     "tokens": {"bg": "#041018", "bg_alt": "#071a26", "surface": "#0b2231", "surface_strong": "#102d40", "text": "#dceaf2", "muted": "#86a6b8", "accent": "#38bdf8", "accent_2": "#5eead4", "border": "#143244", "success": "#34d399", "warning": "#fbbf24", "danger": "#fb7185"},
     "note": "Cool data palette with cyan and teal accents."},
    {"id": "cyber-night-dark", "name": "Cyber Night (dark)", "tags": ["indigo", "night", "dark", "tech", "saas", "contrast"], "mode": "dark",
     "tokens": {"bg": "#06070d", "bg_alt": "#0b0e18", "surface": "#101526", "surface_strong": "#161d33", "text": "#e4e9f7", "muted": "#8a93ad", "accent": "#7c9cff", "accent_2": "#53d6c3", "border": "#1b2238", "success": "#4ade80", "warning": "#facc15", "danger": "#fb7185"},
     "note": "Deep indigo for AI and infrastructure products. Keep accent area small."},
    {"id": "cocoa-dark", "name": "Cocoa (dark)", "tags": ["brown", "cocoa", "warm", "dark", "coffee", "hospitality"], "mode": "dark",
     "tokens": {"bg": "#130f0d", "bg_alt": "#1a1411", "surface": "#221a16", "surface_strong": "#2b211c", "text": "#f0e7e0", "muted": "#b09e92", "accent": "#d49a6a", "accent_2": "#8fb3a8", "border": "#33261f", "success": "#8fbf8f", "warning": "#e0b15e", "danger": "#e07a6a"},
     "note": "Warm brown dark theme for cafes, hospitality, craft brands."},
    {"id": "paper-warm-light", "name": "Paper Warm (light)", "tags": ["paper", "warm", "light", "editorial", "neutral", "cream", "calm"], "mode": "light",
     "tokens": {"bg": "#faf8f4", "bg_alt": "#f3f0e9", "surface": "#ffffff", "surface_strong": "#ffffff", "text": "#1c1917", "muted": "#57534e", "accent": "#b45309", "accent_2": "#0f766e", "border": "#e7e2d8", "success": "#15803d", "warning": "#b45309", "danger": "#b91c1c"},
     "note": "Paper-like warm light palette for editorial and content sites."},
    {"id": "pure-slate-light", "name": "Pure Slate (light)", "tags": ["slate", "blue", "light", "clean", "saas", "enterprise"], "mode": "light",
     "tokens": {"bg": "#f8fafc", "bg_alt": "#f1f5f9", "surface": "#ffffff", "surface_strong": "#ffffff", "text": "#0f172a", "muted": "#475569", "accent": "#2563eb", "accent_2": "#7c3aed", "border": "#e2e8f0", "success": "#16a34a", "warning": "#d97706", "danger": "#dc2626"},
     "note": "Standard clean SaaS light palette with strong blue accent."},
    {"id": "sage-calm-light", "name": "Sage Calm (light)", "tags": ["sage", "green", "light", "calm", "wellness", "health", "natural"], "mode": "light",
     "tokens": {"bg": "#f4f7f4", "bg_alt": "#e9f0ea", "surface": "#ffffff", "surface_strong": "#ffffff", "text": "#14201a", "muted": "#4b5d53", "accent": "#3f7d5b", "accent_2": "#b08968", "border": "#d9e3dc", "success": "#3f7d5b", "warning": "#a16207", "danger": "#b91c1c"},
     "note": "Gentle green light palette for wellness, health, and education."},
    {"id": "sand-editorial-light", "name": "Sand Editorial (light)", "tags": ["sand", "warm", "editorial", "light", "terracotta", "portfolio", "craft"], "mode": "light",
     "tokens": {"bg": "#f7f3ec", "bg_alt": "#efe8dc", "surface": "#fffdf9", "surface_strong": "#ffffff", "text": "#211c16", "muted": "#6b6052", "accent": "#9a5b2e", "accent_2": "#3f5f6b", "border": "#e0d6c7", "success": "#4d7c5f", "warning": "#a16207", "danger": "#b91c1c"},
     "note": "Editorial sand with terracotta accent. Pairs with serif display type."},
    {"id": "nordic-frost-light", "name": "Nordic Frost (light)", "tags": ["nordic", "blue", "light", "cool", "minimal", "clean", "fintech"], "mode": "light",
     "tokens": {"bg": "#eef3f8", "bg_alt": "#e2eaf2", "surface": "#fbfdff", "surface_strong": "#ffffff", "text": "#0b1a2a", "muted": "#495c70", "accent": "#2f6fb0", "accent_2": "#5b8fa8", "border": "#d3deea", "success": "#2f855a", "warning": "#b7791f", "danger": "#c53030"},
     "note": "Cool pale blue palette for fintech and professional services."},
    {"id": "rose-quartz-light", "name": "Rose Quartz (light)", "tags": ["rose", "pink", "light", "soft", "beauty", "lifestyle", "friendly"], "mode": "light",
     "tokens": {"bg": "#fbf5f6", "bg_alt": "#f5e9ec", "surface": "#ffffff", "surface_strong": "#ffffff", "text": "#26161b", "muted": "#6e555d", "accent": "#b04a6a", "accent_2": "#4a6f8a", "border": "#ecd9de", "success": "#2f855a", "warning": "#b7791f", "danger": "#c53030"},
     "note": "Soft rose palette for beauty, lifestyle, and care products."},
    {"id": "desert-clay-light", "name": "Desert Clay (light)", "tags": ["clay", "terracotta", "warm", "light", "travel", "food", "craft"], "mode": "light",
     "tokens": {"bg": "#f6f1eb", "bg_alt": "#ece2d6", "surface": "#fffdfa", "surface_strong": "#ffffff", "text": "#2a211a", "muted": "#71604f", "accent": "#b5653c", "accent_2": "#52706b", "border": "#e2d5c5", "success": "#4d7c5f", "warning": "#a16207", "danger": "#b91c1c"},
     "note": "Earthy warm light palette for travel, food, and artisan brands."},
    {"id": "clinical-white-light", "name": "Clinical White (light)", "tags": ["clinical", "medical", "white", "blue", "trust", "enterprise"], "mode": "light",
     "tokens": {"bg": "#fbfcfd", "bg_alt": "#f2f5f8", "surface": "#ffffff", "surface_strong": "#ffffff", "text": "#0d141c", "muted": "#52606f", "accent": "#0b6bcb", "accent_2": "#0f8a7a", "border": "#dfe6ee", "success": "#15803d", "warning": "#b45309", "danger": "#b91c1c"},
     "note": "High-trust clinical palette for healthcare and government portals."},
    {"id": "moss-stone-dark", "name": "Moss Stone (dark)", "tags": ["moss", "stone", "green", "dark", "calm", "outdoor", "sustainable"], "mode": "dark",
     "tokens": {"bg": "#10130f", "bg_alt": "#161b14", "surface": "#1c231a", "surface_strong": "#242d21", "text": "#e6eadf", "muted": "#9ba592", "accent": "#9dbb86", "accent_2": "#d3b17a", "border": "#293226", "success": "#9dbb86", "warning": "#d3b17a", "danger": "#df8b78"},
     "note": "Earthy dark palette for outdoor, architecture, and sustainability."},
]

TYPOGRAPHY: list[dict[str, Any]] = [
    {"id": "inter-plex-mono", "name": "Inter + IBM Plex Mono", "display": "Inter (600/700)", "body": "Inter (400/500)", "mono": "IBM Plex Mono", "tags": ["sans", "neutral", "saas", "dashboard", "technical", "clean"], "note": "Safe default for product UI and dashboards.", "fallback": "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"},
    {"id": "geist-mono", "name": "Geist + Geist Mono", "display": "Geist (600)", "body": "Geist (400)", "mono": "Geist Mono", "tags": ["developer", "technical", "modern", "vercel", "clean", "saas"], "note": "Tight, modern developer aesthetic.", "fallback": "system-ui, -apple-system, 'Segoe UI', sans-serif"},
    {"id": "instrument-serif-inter", "name": "Instrument Serif + Inter", "display": "Instrument Serif (400)", "body": "Inter (400)", "mono": "JetBrains Mono", "tags": ["editorial", "serif", "portfolio", "hero", "premium", "content"], "note": "High-contrast serif display with neutral body; strong hero pairing.", "fallback": "Georgia, 'Times New Roman', serif"},
    {"id": "fraunces-inter", "name": "Fraunces + Inter", "display": "Fraunces (500/600)", "body": "Inter (400)", "mono": "IBM Plex Mono", "tags": ["editorial", "warm", "serif", "craft", "food", "story"], "note": "Soft, characterful serif for warm editorial brands.", "fallback": "Georgia, serif"},
    {"id": "newsreader-inter", "name": "Newsreader + Inter", "display": "Newsreader (500)", "body": "Inter (400)", "mono": "IBM Plex Mono", "tags": ["editorial", "news", "longform", "reading", "docs", "serif"], "note": "Reading-optimized serif for articles and documentation.", "fallback": "Georgia, serif"},
    {"id": "playfair-source-sans", "name": "Playfair Display + Source Sans 3", "display": "Playfair Display (600)", "body": "Source Sans 3 (400)", "mono": "Source Code Pro", "tags": ["luxury", "fashion", "editorial", "premium", "serif", "elegant"], "note": "Fashion and luxury editorial pairing.", "fallback": "Georgia, serif"},
    {"id": "dm-serif-dm-sans", "name": "DM Serif Display + DM Sans", "display": "DM Serif Display (400)", "body": "DM Sans (400)", "mono": "DM Mono", "tags": ["editorial", "modern", "serif", "landing", "friendly"], "note": "Friendly contrast serif for marketing pages.", "fallback": "Georgia, serif"},
    {"id": "source-serif-source-sans", "name": "Source Serif 4 + Source Sans 3", "display": "Source Serif 4 (600)", "body": "Source Sans 3 (400)", "mono": "Source Code Pro", "tags": ["docs", "editorial", "technical", "reading", "government", "serif"], "note": "Robust long-form pairing with technical credibility.", "fallback": "Georgia, serif"},
    {"id": "space-grotesk-plex", "name": "Space Grotesk + IBM Plex Sans", "display": "Space Grotesk (600)", "body": "IBM Plex Sans (400)", "mono": "IBM Plex Mono", "tags": ["tech", "startup", "geometric", "landing", "developer", "saas"], "note": "Distinct geometric display for tech landing pages.", "fallback": "system-ui, sans-serif"},
    {"id": "sora-inter", "name": "Sora + Inter", "display": "Sora (600)", "body": "Inter (400)", "mono": "JetBrains Mono", "tags": ["tech", "saas", "modern", "fintech", "geometric"], "note": "Clean futuristic display for fintech and SaaS.", "fallback": "system-ui, sans-serif"},
    {"id": "manrope-jetbrains", "name": "Manrope + JetBrains Mono", "display": "Manrope (700)", "body": "Manrope (400/500)", "mono": "JetBrains Mono", "tags": ["minimal", "dashboard", "saas", "developer", "clean"], "note": "Tall x-height sans that holds up at small UI sizes.", "fallback": "system-ui, sans-serif"},
    {"id": "plus-jakarta-inter", "name": "Plus Jakarta Sans + Inter", "display": "Plus Jakarta Sans (700)", "body": "Inter (400)", "mono": "IBM Plex Mono", "tags": ["saas", "fintech", "friendly", "landing", "startup"], "note": "Friendly modern sans for product landing pages.", "fallback": "system-ui, sans-serif"},
    {"id": "figtree-inter", "name": "Figtree + Inter", "display": "Figtree (700)", "body": "Inter (400)", "mono": "IBM Plex Mono", "tags": ["consumer", "friendly", "app", "mobile", "rounded", "health"], "note": "Approachable sans for consumer and health apps.", "fallback": "system-ui, sans-serif"},
    {"id": "bricolage-inter", "name": "Bricolage Grotesque + Inter", "display": "Bricolage Grotesque (600)", "body": "Inter (400)", "mono": "JetBrains Mono", "tags": ["creative", "portfolio", "agency", "expressive", "landing", "bold"], "note": "Expressive grotesque for agencies and portfolios.", "fallback": "system-ui, sans-serif"},
    {"id": "crimson-work-sans", "name": "Crimson Pro + Work Sans", "display": "Crimson Pro (600)", "body": "Work Sans (400)", "mono": "IBM Plex Mono", "tags": ["editorial", "academic", "reading", "longform", "serif", "nonprofit"], "note": "Bookish serif with neutral body for reading-heavy sites.", "fallback": "Georgia, serif"},
    {"id": "lora-inter", "name": "Lora + Inter", "display": "Lora (600)", "body": "Inter (400)", "mono": "JetBrains Mono", "tags": ["blog", "editorial", "warm", "serif", "content", "portfolio"], "note": "Warm serif for blogs and portfolios.", "fallback": "Georgia, serif"},
    {"id": "jetbrains-inter", "name": "JetBrains Mono + Inter", "display": "JetBrains Mono (700)", "body": "Inter (400)", "mono": "JetBrains Mono", "tags": ["developer", "terminal", "cli", "tools", "code", "technical"], "note": "Monospace display for developer tools.", "fallback": "ui-monospace, Menlo, Consolas, monospace"},
    {"id": "roboto-flex", "name": "Roboto Flex + Roboto Mono", "display": "Roboto Flex (600)", "body": "Roboto Flex (400)", "mono": "Roboto Mono", "tags": ["android", "material", "mobile", "google", "app", "neutral"], "note": "Material 3 default family with variable axes.", "fallback": "Roboto, system-ui, sans-serif"},
]

UX_RULES: list[dict[str, Any]] = [
    {"id": "ux-contrast-text", "category": "Accessibility", "priority": "CRITICAL", "tags": ["contrast", "text", "wcag", "color", "readability"], "summary": "Body text meets 4.5:1; large text and UI boundaries meet 3:1.", "rule": "Measure composed color (over glass or imagery), not the token in isolation. Both themes tested separately."},
    {"id": "ux-focus-visible", "category": "Accessibility", "priority": "CRITICAL", "tags": ["focus", "keyboard", "ring", "outline", "tab"], "summary": "Every interactive element shows a visible focus ring for keyboard users.", "rule": "2px ring, 2px offset, 3:1 against adjacent colors. Never remove outline without a replacement. Use :focus-visible."},
    {"id": "ux-keyboard-operable", "category": "Accessibility", "priority": "CRITICAL", "tags": ["keyboard", "tab", "enter", "space", "escape", "accessibility"], "summary": "All controls work with keyboard in visual order; overlays close on Escape.", "rule": "Native buttons and links first. Custom widgets implement ARIA keyboard patterns. Focus returns to trigger after dialog close."},
    {"id": "ux-focus-modal", "category": "Accessibility", "priority": "CRITICAL", "tags": ["modal", "dialog", "focus", "trap", "keyboard", "aria-modal"], "summary": "Modal dialogs trap focus, close on Escape, and label themselves.", "rule": "Use <dialog> or role=dialog aria-modal=true with aria-labelledby. Move focus inside on open, restore to trigger on close, make background inert."},
    {"id": "ux-semantics", "category": "Accessibility", "priority": "CRITICAL", "tags": ["semantic", "html", "landmarks", "headings", "aria"], "summary": "Use semantic HTML landmarks and a correct heading order.", "rule": "header, nav, main, footer, button, a, label. One h1 per page, no skipped heading levels. ARIA only when semantics fall short."},
    {"id": "ux-reduced-motion", "category": "Accessibility", "priority": "CRITICAL", "tags": ["reduced-motion", "motion", "animation", "prefers-reduced-motion", "accessibility"], "summary": "Motion respects prefers-reduced-motion; content stays visible.", "rule": "Replace movement with instant state or short opacity fade; disable parallax, scroll-scrub, and ambient loops; render a still frame for canvas effects."},
    {"id": "ux-icons-aria", "category": "Accessibility", "priority": "CRITICAL", "tags": ["icon", "aria-hidden", "aria-label", "screen-reader", "emoji"], "summary": "Decorative icons are hidden from assistive tech; icon-only controls have names.", "rule": "aria-hidden=true on icons beside text; aria-label on icon-only buttons; selected/pressed state exposed via ARIA. No emoji as structural icons."},
    {"id": "ux-form-labels", "category": "Forms", "priority": "HIGH", "tags": ["form", "label", "input", "placeholder", "accessibility"], "summary": "Every field has a visible persistent label; placeholders are not labels.", "rule": "Label above input, optional helper text, 16px minimum font size on mobile, autocomplete attributes for identity fields."},
    {"id": "ux-form-errors", "category": "Forms", "priority": "HIGH", "tags": ["error", "validation", "form", "inline", "summary"], "summary": "Errors appear inline, specific, and linked to their field.", "rule": "aria-describedby links message to input; after failed submit with multiple errors, move focus to an error summary; never clear user input."},
    {"id": "ux-touch-targets", "category": "Interaction", "priority": "CRITICAL", "tags": ["touch", "target", "mobile", "tab", "44", "48"], "summary": "Touch targets are at least 44pt iOS / 48dp Android / 44px web.", "rule": "Expand hit area with padding when the icon is smaller. Keep 8px minimum separation between adjacent targets."},
    {"id": "ux-press-feedback", "category": "Interaction", "priority": "HIGH", "tags": ["press", "active", "feedback", "tap", "state"], "summary": "Taps and clicks give visible feedback within 80-150ms.", "rule": "Use opacity, background, or 1px translate inside a fixed-size wrapper. Never shift surrounding layout."},
    {"id": "ux-disabled-state", "category": "Interaction", "priority": "MEDIUM", "tags": ["disabled", "state", "button", "aria-disabled"], "summary": "Disabled controls look disabled, use disabled semantics, and do nothing.", "rule": "Native disabled attribute, reduced emphasis, no click handler, explain why when not obvious."},
    {"id": "ux-hover-not-essential", "category": "Interaction", "priority": "HIGH", "tags": ["hover", "touch", "reveal", "accessibility"], "summary": "Hover never carries essential information alone.", "rule": "Touch users get the static state or an explicit toggle. Provide focus equivalents for hover-revealed controls."},
    {"id": "ux-loading-feedback", "category": "Feedback", "priority": "HIGH", "tags": ["loading", "spinner", "skeleton", "pending", "button"], "summary": "Actions show progress within 100ms and prevent double submission.", "rule": "Disable the trigger and show inline progress for slow actions. Skeletons for content regions, not buttons. Announce completion with a live region when it matters."},
    {"id": "ux-empty-state", "category": "Feedback", "priority": "MEDIUM", "tags": ["empty", "zero-state", "onboarding", "first-run"], "summary": "Empty states explain what will appear and the first action.", "rule": "One sentence of context plus a primary action. Distinguish empty, loading, error, and filtered-to-zero states."},
    {"id": "ux-toast", "category": "Feedback", "priority": "MEDIUM", "tags": ["toast", "notification", "snackbar", "live-region"], "summary": "Toasts are non-blocking, dismissible, and announced politely.", "rule": "role=status for info, role=alert for errors. Pause timer on hover/focus. Never put essential actions only in a toast."},
    {"id": "ux-color-not-only", "category": "Accessibility", "priority": "HIGH", "tags": ["color", "status", "error", "colorblind", "icon"], "summary": "Color is never the only indicator of state.", "rule": "Pair status color with text, icon, or pattern. Check charts for color-blind distinguishable palettes."},
    {"id": "ux-reduced-transparency", "category": "Accessibility", "priority": "MEDIUM", "tags": ["transparency", "glass", "backdrop-filter", "fallback", "contrast"], "summary": "Glass and blur effects provide an opaque fallback under reduced transparency.", "rule": "Use @supports for backdrop-filter and prefers-reduced-transparency media query to raise fill opacity and remove blur."},
    {"id": "ux-layout-rhythm", "category": "Layout", "priority": "HIGH", "tags": ["spacing", "rhythm", "8px", "padding", "grid"], "summary": "Spacing follows a 4/8px rhythm with defined section tiers.", "rule": "Use tokens 4, 8, 12, 16, 24, 32, 48, 64, 96. Section padding at least 48px on desktop, 32px mobile."},
    {"id": "ux-measure", "category": "Layout", "priority": "MEDIUM", "tags": ["measure", "line-length", "readability", "typography", "prose"], "summary": "Long-form text line length stays between 45 and 75 characters.", "rule": "max-width 60-70ch for prose. Do not center long paragraphs."},
    {"id": "ux-responsive-test", "category": "Layout", "priority": "HIGH", "tags": ["responsive", "mobile", "375", "breakpoint", "landscape"], "summary": "Verify at 375px, 768px, 1024px, 1440px and phone landscape.", "rule": "No horizontal scroll at 320-375px. Use min-width:0 on grid children holding long strings or code."},
    {"id": "ux-safe-area", "category": "Layout", "priority": "MEDIUM", "tags": ["safe-area", "notch", "mobile", "fixed", "sticky"], "summary": "Fixed headers, tab bars, and CTA bars respect safe-area insets.", "rule": "Use env(safe-area-inset-*). Scroll content gets bottom padding so sticky bars never cover it."},
    {"id": "ux-z-index-scale", "category": "Layout", "priority": "LOW", "tags": ["z-index", "stacking", "layer", "overlay"], "summary": "Use a small named z-index scale; avoid arbitrary values.", "rule": "Example: base 0, sticky 10, dropdown 20, overlay 30, modal 40, toast 50. Blur creates a stacking context."},
    {"id": "ux-typography-scale", "category": "Typography", "priority": "MEDIUM", "tags": ["typography", "scale", "headline", "hierarchy", "font-size"], "summary": "Use a 6-7 step type scale and limit to two families.", "rule": "Body 16px minimum, line-height 1.5 for body, 1.1-1.25 for display. Tabular numerals for tables and counters."},
    {"id": "ux-nav-current", "category": "Navigation", "priority": "HIGH", "tags": ["navigation", "aria-current", "active", "menu", "breadcrumb"], "summary": "Current location is marked semantically and visually.", "rule": "aria-current=page plus non-color indicator. Mobile menu button exposes aria-expanded and traps nothing it should not."},
    {"id": "ux-skip-link", "category": "Navigation", "priority": "MEDIUM", "tags": ["skip-link", "keyboard", "navigation", "bypass"], "summary": "Pages with repeated navigation provide a skip-to-content link.", "rule": "First focusable element, visible on focus, targets main with id=main."},
    {"id": "ux-sticky-header", "category": "Navigation", "priority": "MEDIUM", "tags": ["sticky", "header", "scroll", "anchor", "focus"], "summary": "Sticky headers do not cover anchors or focused elements.", "rule": "Set scroll-padding-top equal to header height plus margin. Keep header under roughly 15% of viewport height."},
    {"id": "ux-tabular-nums", "category": "Typography", "priority": "LOW", "tags": ["numbers", "table", "tabular", "alignment", "data"], "summary": "Numbers that change or align in columns use tabular figures.", "rule": "font-variant-numeric: tabular-nums on tables, timers, prices, and metric cards."},
    {"id": "ux-chart-accessible", "category": "Data", "priority": "LOW", "tags": ["chart", "data", "table", "axis", "screen-reader"], "summary": "Charts have labeled axes, units, and an accessible alternative.", "rule": "Provide a data table or text summary. Avoid 3D and bevel effects. Keep tick counts to 4-6 readable values."},
    {"id": "ux-destructive-confirm", "category": "Interaction", "priority": "HIGH", "tags": ["delete", "destructive", "confirm", "undo", "toast"], "summary": "Destructive actions require confirmation or offer undo.", "rule": "Name the object and consequence in the confirm button. Prefer undo toast for reversible deletes; modal confirm for irreversible ones."},
    {"id": "ux-autofocus-care", "category": "Interaction", "priority": "MEDIUM", "tags": ["autofocus", "focus", "mobile", "keyboard"], "summary": "Avoid autofocus on mobile where it forces the keyboard open.", "rule": "Move focus programmatically only after navigation, dialog open, or error summary; use preventScroll when appropriate."},
    {"id": "ux-pointer-coarse", "category": "Interaction", "priority": "MEDIUM", "tags": ["pointer", "hover", "touch", "media-query", "fine-pointer"], "summary": "Cursor-following effects are gated to fine pointers.", "rule": "(hover: hover) and (pointer: fine) in JS and CSS. Coarse pointers get the static state."},
    {"id": "ux-motion-tokens", "category": "Motion", "priority": "MEDIUM", "tags": ["motion", "tokens", "duration", "easing", "consistency"], "summary": "Durations and easings come from shared tokens.", "rule": "3 durations (fast 150ms, base 240ms, slow 420ms) and 2-3 curves. Entrance ease-out, exit ease-in and 65-75% as long."},
    {"id": "ux-animate-transform", "category": "Performance", "priority": "HIGH", "tags": ["performance", "transform", "opacity", "animation", "reflow"], "summary": "Animate transform and opacity; avoid layout properties.", "rule": "Never animate width, height, top, or left for motion. Batch DOM reads and writes; clamp canvas DPR to 2."},
    {"id": "ux-offscreen-pause", "category": "Performance", "priority": "MEDIUM", "tags": ["performance", "canvas", "visibility", "intersection", "pause", "dispose"], "summary": "Canvas and shader effects pause offscreen or in hidden tabs and dispose on unmount.", "rule": "IntersectionObserver + visibilitychange + focus/blur listeners, with full cleanup. One rAF loop per effect."},
    {"id": "ux-font-loading", "category": "Performance", "priority": "MEDIUM", "tags": ["font", "webfont", "swap", "preload", "performance"], "summary": "Web fonts use font-display: swap and preload only the primary file.", "rule": "Two families maximum, 3-4 weights max. Provide system fallback stacks with matched metrics where possible."},
    {"id": "ux-image-sizing", "category": "Performance", "priority": "MEDIUM", "tags": ["image", "width", "height", "lazy", "cls", "layout-shift"], "summary": "Images set width and height and lazy-load below the fold.", "rule": "width/height attributes or aspect-ratio prevent layout shift. Use srcset for responsive sizes; AVIF/WebP with fallbacks."},
    {"id": "ux-watermark", "category": "Content", "priority": "HIGH", "tags": ["watermark", "branding", "ai", "copy", "footer"], "summary": "Deliverables carry no AI watermark or agent branding.", "rule": "No 'generated by' badges, model names, or fake brand marks. Output reads as normal client work."},
]

ICONS: list[dict[str, Any]] = [
    {"id": "lucide", "name": "Lucide", "license": "ISC", "style": "Outline, 24 grid, 2px stroke", "tags": ["lucide", "outline", "general", "react", "vue"], "note": "Largest consistent outline set with framework packages."},
    {"id": "tabler", "name": "Tabler Icons", "license": "MIT", "style": "Outline + filled, 24 grid", "tags": ["tabler", "outline", "filled", "general", "dashboard"], "note": "Very broad coverage including filled variants."},
    {"id": "phosphor", "name": "Phosphor", "license": "MIT", "style": "Thin/light/regular/bold/fill/duotone", "tags": ["phosphor", "weights", "app", "mobile", "duotone"], "note": "Multiple weights from one family for hierarchy."},
    {"id": "heroicons", "name": "Heroicons", "license": "MIT", "style": "Outline + solid, 24 grid, 20 mini", "tags": ["heroicons", "tailwind", "outline", "solid", "web"], "note": "Pairs with Tailwind projects."},
    {"id": "radix-icons", "name": "Radix Icons", "license": "MIT", "style": "15px pixel grid", "tags": ["radix", "compact", "dense", "dashboard", "small"], "note": "Crisp at 15-16px for dense UIs."},
    {"id": "bootstrap-icons", "name": "Bootstrap Icons", "license": "MIT", "style": "Outline + fill, 16 grid", "tags": ["bootstrap", "general", "web", "outline"], "note": "Good general web set with fill variants."},
    {"id": "material-symbols", "name": "Material Symbols", "license": "Apache-2.0", "style": "Variable weight/fill/grade, 24dp", "tags": ["material", "android", "google", "variable", "app"], "note": "Variable font weights for Material 3 apps."},
    {"id": "remix-icon", "name": "Remix Icon", "license": "Apache-2.0", "style": "Line + fill, 24 grid", "tags": ["remix", "line", "fill", "general", "web"], "note": "Large paired line and fill set."},
    {"id": "feather", "name": "Feather", "license": "MIT", "style": "Outline, 24 grid, 2px stroke", "tags": ["feather", "outline", "minimal", "light"], "note": "Smaller older set; Lucide is the maintained successor."},
    {"id": "simple-icons", "name": "Simple Icons", "license": "CC0", "style": "Brand marks, 24 grid, solid", "tags": ["brand", "logo", "social", "company"], "note": "Brand logos only; follow each brand's usage guidelines."},
    {"id": "vbui-sprite", "name": "VBUI sprite (bundled)", "license": "Included in this pack", "style": "Outline, 24 grid, 1.75 stroke, currentColor", "tags": ["custom", "bundled", "offline", "outline", "demo"], "note": "30 original symbols in skills/vbui/assets/icons.svg, no external request."},
]

GSAP: list[dict[str, Any]] = [
    {"id": "fade-rise", "name": "Fade + Rise", "tags": ["entrance", "card", "text", "reveal", "hero", "fade"], "from": {"opacity": 0, "y": 16}, "to": {"opacity": 1, "y": 0}, "duration": 0.5, "ease": "power2.out", "stagger": 0.06, "note": "Default entrance for text blocks and cards."},
    {"id": "scale-fade", "name": "Scale + Fade", "tags": ["popover", "toast", "modal", "selected", "scale", "emphasis"], "from": {"opacity": 0, "scale": 0.97}, "to": {"opacity": 1, "scale": 1}, "duration": 0.22, "ease": "power2.out", "stagger": 0, "note": "Micro emphasis for popovers, toasts, selected states."},
    {"id": "hover-lift", "name": "Hover Lift", "tags": ["hover", "card", "lift", "shadow", "interactive"], "from": {"y": 0}, "to": {"y": -4}, "duration": 0.18, "ease": "power1.out", "stagger": 0, "note": "Card hover: translateY -4px with a subtle shadow increase; return on leave."},
    {"id": "stagger-list", "name": "Stagger List", "tags": ["list", "stagger", "grid", "cards", "entrance", "sequence"], "from": {"opacity": 0, "y": 12}, "to": {"opacity": 1, "y": 0}, "duration": 0.4, "ease": "power2.out", "stagger": 0.07, "note": "60-80ms per item, total stagger under 500ms."},
    {"id": "modal-open", "name": "Modal Open", "tags": ["modal", "dialog", "overlay", "scale", "open"], "from": {"opacity": 0, "scale": 0.96}, "to": {"opacity": 1, "scale": 1}, "duration": 0.3, "ease": "expo.out", "stagger": 0, "note": "Scrim fades 200ms; panel scales and fades 300ms."},
    {"id": "slide-in-right", "name": "Slide In Right", "tags": ["drawer", "panel", "navigation", "slide", "menu"], "from": {"xPercent": 100}, "to": {"xPercent": 0}, "duration": 0.32, "ease": "power3.out", "stagger": 0, "note": "Drawers and side panels; exit uses power2.in at 70% duration."},
    {"id": "page-reveal", "name": "Page Section Reveal", "tags": ["scroll", "section", "reveal", "intersection", "once"], "from": {"opacity": 0, "y": 24}, "to": {"opacity": 1, "y": 0}, "duration": 0.7, "ease": "power2.out", "stagger": 0.08, "note": "Trigger at 20-30% visibility once; never replay on small scrolls."},
    {"id": "hero-sequence", "name": "Hero Sequence", "tags": ["hero", "timeline", "sequence", "launch", "cinematic"], "from": {"opacity": 0, "y": 18}, "to": {"opacity": 1, "y": 0}, "duration": 0.8, "ease": "expo.out", "stagger": 0.12, "note": "Visual first, headline second, CTA last; total under 1.6s."},
    {"id": "toast-in", "name": "Toast In", "tags": ["toast", "notification", "snackbar", "slide", "feedback"], "from": {"opacity": 0, "y": 12, "scale": 0.98}, "to": {"opacity": 1, "y": 0, "scale": 1}, "duration": 0.24, "ease": "power2.out", "stagger": 0, "note": "Pause auto-dismiss on hover and focus."},
    {"id": "number-tick", "name": "Number Tick", "tags": ["counter", "metric", "stat", "data", "reveal"], "from": {"value": 0}, "to": {"value": "target"}, "duration": 0.9, "ease": "power1.out", "stagger": 0, "note": "Animate once on first reveal; respect reduced motion by showing the final value."},
]

CHART: list[dict[str, Any]] = [
    {"id": "line", "name": "Line chart", "tags": ["trend", "time-series", "time", "continuous", "metrics"], "best_for": "Change over time for one to four series", "avoid": "More than 4-5 series without toggles; noisy data at tiny sizes", "note": "Label the last point directly when series count is small."},
    {"id": "bar", "name": "Bar chart", "tags": ["comparison", "category", "ranking", "counts", "bar"], "best_for": "Comparing categories or periods", "avoid": "Truncated y-axis that exaggerates differences", "note": "Sort by value or time; start bars at zero."},
    {"id": "stacked-bar", "name": "Stacked bar", "tags": ["composition", "parts-of-whole", "category", "stacked"], "best_for": "Composition across categories or periods", "avoid": "Many thin segments that cannot be compared", "note": "Limit to 4-6 segments; provide totals."},
    {"id": "area", "name": "Area chart", "tags": ["trend", "volume", "cumulative", "time-series", "area"], "best_for": "Volume over time, cumulative totals", "avoid": "Overlapping multiple areas", "note": "Use low-opacity fill; grid lines lighter than data."},
    {"id": "scatter", "name": "Scatter plot", "tags": ["correlation", "distribution", "outlier", "two-variables", "scatter"], "best_for": "Correlation and outlier detection between two metrics", "avoid": "Large datasets without opacity or aggregation", "note": "Add hover details and density hints for dense clusters."},
    {"id": "heatmap", "name": "Heatmap", "tags": ["intensity", "matrix", "calendar", "schedule", "density"], "best_for": "Intensity across two dimensions (time x day, usage grids)", "avoid": "Subtle color scales that fail contrast", "note": "Use a sequential palette and show values on hover/focus."},
    {"id": "donut", "name": "Donut / pie", "tags": ["share", "percentage", "parts-of-whole", "donut", "pie"], "best_for": "Share of a whole with 2-4 categories", "avoid": "Many categories, comparing similar slices", "note": "Prefer a bar chart when exact comparison matters; show the total in the center."},
    {"id": "sparkline", "name": "Sparkline", "tags": ["compact", "inline", "metric", "card", "mini"], "best_for": "Tiny trend inside tables and metric cards", "avoid": "Interpreting exact values without a tooltip or label", "note": "No axes; pair with the current value and delta text."},
    {"id": "table", "name": "Data table", "tags": ["table", "detail", "exact", "list", "records"], "best_for": "Exact values, sorting, filtering, many columns", "avoid": "Unresponsive wide tables without horizontal scroll handling", "note": "Tabular numerals, sticky header, right-align numbers, accessible captions."},
]

LANDING: list[dict[str, Any]] = [
    {"id": "saas-launch", "name": "SaaS launch", "tags": ["saas", "launch", "product", "software", "startup"], "sections": ["Navbar", "Hero with product visual and primary CTA", "Social proof strip", "Feature bento", "How it works (3 steps)", "Pricing", "FAQ", "Final CTA", "Footer"], "note": "One primary CTA repeated; pricing visible without hunting."},
    {"id": "developer-tool", "name": "Developer tool", "tags": ["developer", "api", "cli", "sdk", "devtools", "open-source"], "sections": ["Navbar with docs link", "Hero with install command and code sample", "Use cases", "Feature grid", "Integration logos", "Docs quickstart", "Community and license", "Footer"], "note": "Show real code and a copyable command; no fake terminal output."},
    {"id": "agency-portfolio", "name": "Agency / portfolio", "tags": ["agency", "portfolio", "creative", "studio", "freelance", "designer"], "sections": ["Minimal nav", "Statement hero", "Selected work grid", "Capabilities", "Process", "About / team", "Contact CTA", "Footer"], "note": "Work imagery leads; text stays short and specific."},
    {"id": "ecommerce-product", "name": "Product / ecommerce", "tags": ["ecommerce", "product", "shop", "store", "retail", "physical"], "sections": ["Nav with cart", "Hero product gallery", "Benefits with proof", "Detail breakdown", "Reviews", "Specs table", "Related products", "Footer"], "note": "Gallery images share aspect ratio; price and availability always visible."},
    {"id": "mobile-app", "name": "Mobile app", "tags": ["app", "mobile", "ios", "android", "download", "consumer"], "sections": ["Nav", "Hero with device frame or live demo", "Key features (3-4)", "Screens showcase", "Privacy note", "Store badges", "FAQ", "Footer"], "note": "Store badges link to real listings; device frames use actual screenshots."},
    {"id": "event", "name": "Event / conference", "tags": ["event", "conference", "meetup", "schedule", "ticket"], "sections": ["Hero with date and location", "Speakers grid", "Schedule", "Venue", "Ticket tiers", "Sponsors", "FAQ", "Footer"], "note": "Date, location, and ticket CTA above the fold."},
    {"id": "docs-home", "name": "Documentation home", "tags": ["docs", "documentation", "knowledge", "guide", "reference"], "sections": ["Header with search", "Sidebar navigation", "Getting started cards", "Popular guides", "API reference links", "Feedback prompt", "Footer"], "note": "Search and navigation first; no marketing hero."},
    {"id": "waitlist", "name": "Waitlist / prelaunch", "tags": ["waitlist", "prelaunch", "coming-soon", "signup", "beta"], "sections": ["Minimal header", "Hero with single value proposition", "Waitlist form with real validation", "One product preview", "Short FAQ", "Footer"], "note": "One form, honest capacity claims, no fake countdown timers."},
]

PRODUCTS: list[dict[str, Any]] = [
    {"id": "saas-dashboard", "name": "SaaS dashboard", "tags": ["dashboard", "saas", "analytics", "admin", "b2b", "metrics", "data-dense"], "style": "data-dense", "palette": "slate-mist-dark", "typography": "inter-plex-mono", "landing": "saas-launch", "motion": 1, "variance": 0, "density": "compact", "pattern": "Left nav, top bar, metric cards with sparklines, one primary table", "note": "Information density matters more than decoration; keep charts real."},
    {"id": "developer-tool", "name": "Developer tool", "tags": ["developer", "cli", "api", "sdk", "devtools", "code", "open-source", "technical"], "style": "minimal-technical", "palette": "graphite-dark", "typography": "geist-mono", "landing": "developer-tool", "motion": 0, "variance": 0, "density": "comfortable", "pattern": "Hero with install command, live code sample, integration logos, docs quickstart", "note": "Ship real snippets and copyable commands; avoid fake terminal animations."},
    {"id": "fintech", "name": "Fintech app", "tags": ["fintech", "finance", "banking", "payments", "money", "wallet", "investing"], "style": "minimal-technical", "palette": "nordic-frost-light", "typography": "sora-inter", "landing": "mobile-app", "motion": 0, "variance": 0, "density": "comfortable", "pattern": "Trust strip, clear balances with tabular numerals, security notes, simple charts", "note": "Trust and legibility first; no gamified confetti on money actions."},
    {"id": "healthcare", "name": "Healthcare portal", "tags": ["health", "medical", "clinic", "hospital", "patient", "care", "wellness"], "style": "clinical-clean", "palette": "clinical-white-light", "typography": "figtree-inter", "landing": "saas-launch", "motion": 0, "variance": 0, "density": "comfortable", "pattern": "Clear appointment flow, accessible forms, calm status colors, plain language", "note": "WCAG AA minimum; avoid alarming reds except for real alerts."},
    {"id": "ecommerce", "name": "Ecommerce store", "tags": ["ecommerce", "shop", "store", "product", "retail", "cart", "checkout"], "style": "warm-humanist", "palette": "sand-editorial-light", "typography": "plus-jakarta-inter", "landing": "ecommerce-product", "motion": 1, "variance": 1, "density": "comfortable", "pattern": "Gallery with consistent aspect ratio, price and availability, reviews, sticky add-to-cart", "note": "Product photography does the color work; UI stays quiet."},
    {"id": "portfolio", "name": "Portfolio", "tags": ["portfolio", "designer", "developer", "freelance", "agency", "personal", "creative"], "style": "editorial", "palette": "sand-editorial-light", "typography": "instrument-serif-inter", "landing": "agency-portfolio", "motion": 1, "variance": 2, "density": "airy", "pattern": "Statement hero, selected work grid with large imagery, short case notes", "note": "Let work dominate; type carries personality."},
    {"id": "education", "name": "Education / LMS", "tags": ["education", "learning", "course", "lms", "school", "student", "teacher"], "style": "warm-humanist", "palette": "sage-calm-light", "typography": "figtree-inter", "landing": "saas-launch", "motion": 1, "variance": 1, "density": "comfortable", "pattern": "Course cards, progress indicators, readable lesson layout, clear next action", "note": "Readability and progress clarity over decoration."},
    {"id": "travel", "name": "Travel booking", "tags": ["travel", "booking", "hotel", "flight", "trip", "restaurant", "booking"], "style": "editorial", "palette": "desert-clay-light", "typography": "fraunces-inter", "landing": "ecommerce-product", "motion": 1, "variance": 1, "density": "comfortable", "pattern": "Search first, large destination imagery, dates and prices legible", "note": "Imagery leads; keep booking controls high contrast."},
    {"id": "music-audio", "name": "Music / audio tool", "tags": ["music", "audio", "player", "podcast", "daw", "synth", "studio"], "style": "skeuomorphic", "palette": "cocoa-dark", "typography": "roboto-flex", "landing": "mobile-app", "motion": 1, "variance": 1, "density": "compact", "pattern": "Tactile transport controls, knobs with keyboard equivalents, waveform display", "note": "One physical material; controls need keyboard and ARIA slider semantics."},
    {"id": "ai-assistant", "name": "AI assistant product", "tags": ["ai", "assistant", "chat", "llm", "agent", "chatbot", "copilot"], "style": "aurora-ambient", "palette": "cyber-night-dark", "typography": "geist-mono", "landing": "saas-launch", "motion": 1, "variance": 1, "density": "comfortable", "pattern": "Calm hero with one concrete example, streaming demo, honest limits, keyboard-first input", "note": "No AI watermark in output; no fake chat transcripts presented as real users."},
    {"id": "nonprofit", "name": "Nonprofit / civic", "tags": ["nonprofit", "charity", "ngo", "civic", "government", "community", "social"], "style": "editorial", "palette": "sage-calm-light", "typography": "source-serif-source-sans", "landing": "saas-launch", "motion": 0, "variance": 0, "density": "comfortable", "pattern": "Mission statement, transparent numbers, clear donate/volunteer actions, accessibility statement", "note": "Accessibility and low-bandwidth performance are part of the mission."},
    {"id": "fitness", "name": "Fitness / activity", "tags": ["fitness", "workout", "health", "tracking", "activity", "gym", "running"], "style": "aurora-ambient", "palette": "forest-calm-dark", "typography": "sora-inter", "landing": "mobile-app", "motion": 2, "variance": 1, "density": "comfortable", "pattern": "Today view with one primary metric, streak without guilt patterns, progress charts", "note": "Energetic motion but respect reduced motion; never shame the user."},
]

STACK: list[dict[str, Any]] = [
    {"id": "nextjs", "name": "Next.js", "tags": ["react", "next", "nextjs", "ssr", "app-router", "web"], "commands": {"dev": "npm run dev", "build": "npm run build", "start": "npm run start", "test": "npm test", "lint": "npm run lint"}, "note": "Server Components by default; put client state and browser APIs in 'use client' boundary components. Use next/image, next/font, metadata API."},
    {"id": "react-vite", "name": "React + Vite", "tags": ["react", "vite", "spa", "frontend"], "commands": {"dev": "npm run dev", "build": "npm run build", "preview": "npm run preview", "test": "npm test", "lint": "npm run lint"}, "note": "Keep components small; co-locate state; split routes with lazy imports. Do not wrap everything in memo."},
    {"id": "vue", "name": "Vue 3 / Nuxt", "tags": ["vue", "nuxt", "frontend", "composition-api"], "commands": {"dev": "npm run dev", "build": "npm run build", "test": "npm test", "lint": "npm run lint"}, "note": "<script setup> with Composition API; computed for derived state; pinia for shared state. Nuxt: useAsyncData/useFetch with explicit keys."},
    {"id": "svelte", "name": "SvelteKit", "tags": ["svelte", "sveltekit", "frontend"], "commands": {"dev": "npm run dev", "build": "npm run build", "check": "npm run check", "test": "npm test"}, "note": "Runes for reactivity in Svelte 5; +page.server.ts for server loads; validate form actions on the server."},
    {"id": "astro", "name": "Astro", "tags": ["astro", "static", "content", "islands", "blog"], "commands": {"dev": "npm run dev", "build": "npm run build", "preview": "npm run preview"}, "note": "Zero JS by default; hydrate only interactive islands; content collections with schemas."},
    {"id": "angular", "name": "Angular", "tags": ["angular", "spa", "enterprise", "rxjs"], "commands": {"dev": "ng serve", "build": "ng build", "test": "ng test", "lint": "ng lint"}, "note": "Standalone components with signals for local state; OnPush change detection; typed reactive forms."},
    {"id": "tailwind", "name": "Tailwind CSS v4", "tags": ["tailwind", "css", "utility", "v4", "design-system"], "commands": {"dev": "npm run dev", "build": "npm run build"}, "note": "v4 uses CSS-first config with @theme and @import 'tailwindcss'. Define semantic tokens in @theme; avoid arbitrary values for spacing and color."},
    {"id": "fastapi", "name": "FastAPI", "tags": ["python", "fastapi", "api", "async", "pydantic"], "commands": {"dev": "fastapi dev app/main.py", "test": "pytest -q", "lint": "ruff check .", "format": "ruff format .", "types": "mypy ."}, "note": "Pydantic models for request/response; Depends for DI; async only for actual async I/O; TestClient for endpoint tests."},
    {"id": "django", "name": "Django", "tags": ["python", "django", "orm", "admin", "web"], "commands": {"dev": "python manage.py runserver", "test": "python manage.py test", "migrate": "python manage.py makemigrations && python manage.py migrate", "check": "python manage.py check --deploy"}, "note": "Keep business logic in services or models, not views; use select_related/prefetch_related; templates auto-escape."},
    {"id": "flask", "name": "Flask", "tags": ["python", "flask", "api", "web", "jinja"], "commands": {"dev": "flask --app app run --debug", "test": "pytest -q", "lint": "ruff check ."}, "note": "Use app factory and blueprints; never run with debug in production; validate forms server-side."},
    {"id": "express", "name": "Express / Fastify / Hono", "tags": ["node", "express", "fastify", "hono", "api", "backend"], "commands": {"dev": "npm run dev", "test": "npm test", "lint": "npm run lint"}, "note": "Validate request bodies with zod/typebox; central error handler; set security headers; async errors must reach the handler."},
    {"id": "nestjs", "name": "NestJS", "tags": ["node", "nestjs", "typescript", "backend", "di"], "commands": {"dev": "npm run start:dev", "build": "npm run build", "test": "npm run test", "e2e": "npm run test:e2e", "lint": "npm run lint"}, "note": "DTO validation with class-validator or zod pipe; keep controllers thin; guards for auth."},
    {"id": "spring-boot", "name": "Spring Boot", "tags": ["java", "spring", "spring-boot", "kotlin", "backend", "jvm"], "commands": {"dev": "./gradlew bootRun", "test": "./gradlew test", "build": "./gradlew bootJar"}, "note": "Constructor injection; @Valid on request DTOs; virtual threads on Java 21+ for blocking I/O; actuator health checks."},
    {"id": "laravel", "name": "Laravel", "tags": ["php", "laravel", "blade", "eloquent", "backend"], "commands": {"dev": "php artisan serve", "test": "php artisan test", "migrate": "php artisan migrate", "lint": "./vendor/bin/pint"}, "note": "FormRequest validation; policies for authorization; avoid N+1 with with()/load(); Blade escapes by default."},
    {"id": "rails", "name": "Ruby on Rails", "tags": ["ruby", "rails", "activerecord", "backend"], "commands": {"dev": "bin/dev", "test": "bin/rails test", "migrate": "bin/rails db:migrate", "lint": "bundle exec rubocop"}, "note": "Strong parameters; before_action auth; bullet gem or strict_loading for N+1; credentials for secrets."},
    {"id": "aspnet-core", "name": "ASP.NET Core", "tags": ["csharp", "dotnet", "aspnet", "backend", "blazor"], "commands": {"dev": "dotnet watch run", "test": "dotnet test", "build": "dotnet build -c Release"}, "note": "Minimal APIs or controllers; FluentValidation or DataAnnotations; EF Core async queries; built-in auth and rate limiting."},
    {"id": "flutter", "name": "Flutter", "tags": ["dart", "flutter", "mobile", "ios", "android", "cross-platform"], "commands": {"dev": "flutter run", "test": "flutter test", "analyze": "flutter analyze", "build": "flutter build apk --release"}, "note": "const constructors; state in Riverpod/Bloc; Semantics for accessibility; check text scale at 200%."},
    {"id": "swiftui", "name": "SwiftUI", "tags": ["swift", "swiftui", "ios", "macos", "apple"], "commands": {"build": "xcodebuild -scheme App -destination 'platform=iOS Simulator,name=iPhone 16' build", "test": "xcodebuild test -scheme App -destination 'platform=iOS Simulator,name=iPhone 16'"}, "note": "@Observable models with @State; avoid heavy work in body; Dynamic Type and VoiceOver labels; Swift 6 concurrency checks."},
    {"id": "compose", "name": "Jetpack Compose", "tags": ["kotlin", "compose", "android", "jetpack"], "commands": {"build": "./gradlew assembleDebug", "test": "./gradlew testDebugUnitTest", "lint": "./gradlew lintDebug"}, "note": "Hoist state; remember keys for lists; Material 3 tokens; contentDescription for icons; previews for states."},
    {"id": "phoenix", "name": "Phoenix / LiveView", "tags": ["elixir", "phoenix", "liveview", "realtime", "backend"], "commands": {"dev": "mix phx.server", "test": "mix test", "format": "mix format", "credo": "mix credo --strict"}, "note": "Contexts for domain logic; Ecto changesets for validation; LiveView streams for large lists; PubSub for realtime."},
    {"id": "go-http", "name": "Go net/http + chi", "tags": ["go", "golang", "chi", "api", "backend"], "commands": {"dev": "go run ./cmd/server", "test": "go test ./... -race", "build": "go build ./...", "vet": "go vet ./..."}, "note": "1.22+ pattern routing; context for cancellation; errors wrapped with %w; limit request body size."},
    {"id": "axum", "name": "Rust axum + tokio", "tags": ["rust", "axum", "tokio", "api", "backend"], "commands": {"dev": "cargo run", "test": "cargo test", "lint": "cargo clippy --all-targets -- -D warnings", "format": "cargo fmt"}, "note": "AppState with shared pools; typed extractors with serde; tower layers for tracing/timeouts; avoid blocking in async."},
]

DATASETS: dict[str, list[dict[str, Any]]] = {
    "style": STYLES,
    "color": PALETTES,
    "typography": TYPOGRAPHY,
    "ux": UX_RULES,
    "icons": ICONS,
    "gsap": GSAP,
    "chart": CHART,
    "landing": LANDING,
    "product": PRODUCTS,
    "stack": STACK,
}

DOMAIN_HELP: dict[str, str] = {
    "style": "Named visual directions",
    "color": "Curated palettes (dark and light)",
    "typography": "Font pairings",
    "ux": "UX and accessibility guidelines",
    "icons": "Icon libraries and policy",
    "gsap": "Motion presets",
    "chart": "Chart type recommendations",
    "landing": "Landing page section patterns",
    "product": "Product type to design mapping",
    "stack": "Framework and stack notes",
}

# ---------------------------------------------------------------------------
# Search
# ---------------------------------------------------------------------------


def tokenize(text: str) -> list[str]:
    return [t for t in re.split(r"[^a-z0-9]+", text.lower()) if t]


def flatten(value: Any) -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        return " ".join(flatten(v) for v in value.values())
    if isinstance(value, (list, tuple)):
        return " ".join(flatten(v) for v in value)
    if value is None:
        return ""
    return str(value)


def score_item(item: dict[str, Any], tokens: list[str]) -> float:
    name_tokens = set(tokenize(str(item.get("id", "")) + " " + str(item.get("name", ""))))
    tag_tokens: set[str] = set()
    for tag in item.get("tags", []) or []:
        tag_tokens.update(tokenize(str(tag)))
    text_tokens = set(tokenize(flatten({k: v for k, v in item.items() if k != "tags"})))
    score = 0.0
    for token in tokens:
        if token in tag_tokens:
            score += 4.0
        elif len(token) >= 4 and any(token in tag for tag in tag_tokens):
            score += 2.0
        if token in name_tokens:
            score += 2.0
        if token in text_tokens:
            score += 1.0
        elif len(token) >= 5 and any(token in word for word in text_tokens):
            score += 0.5
    return score


def rank(items: list[dict[str, Any]], tokens: list[str]) -> list[tuple[float, dict[str, Any]]]:
    scored = [(score_item(item, tokens), item) for item in items]
    scored = [(s, item) for s, item in scored if s > 0]
    scored.sort(key=lambda pair: -pair[0])
    return scored


def find_by_id(domain: str, item_id: str) -> dict[str, Any] | None:
    for item in DATASETS[domain]:
        if item.get("id") == item_id:
            return item
    return None


def best_in(domain: str, tokens: list[str], fallback_id: str | None = None) -> tuple[dict[str, Any], float]:
    ranked = rank(DATASETS[domain], tokens)
    if ranked:
        return ranked[0][1], ranked[0][0]
    if fallback_id:
        item = find_by_id(domain, fallback_id)
        if item:
            return item, 0.0
    return DATASETS[domain][0], 0.0


# ---------------------------------------------------------------------------
# Design system
# ---------------------------------------------------------------------------

DIALS = {
    "variance": ["low", "medium", "high"],
    "motion": ["low", "medium", "high"],
    "density": ["compact", "comfortable", "airy"],
}

SPACING = {
    "compact": ["4px", "8px", "12px", "16px", "24px", "32px"],
    "comfortable": ["4px", "8px", "16px", "24px", "32px", "48px"],
    "airy": ["8px", "12px", "24px", "40px", "56px", "80px"],
}

MOTION_PERSONALITIES = {
    "low": {"name": "Premium / Corporate", "quick": "200ms", "standard": "300-420ms", "slow": "600ms", "ease": "cubic-bezier(0.2, 0, 0, 1)", "note": "No overshoot; calm fades and small rises."},
    "medium": {"name": "Balanced product", "quick": "150ms", "standard": "240ms", "slow": "420ms", "ease": "cubic-bezier(0.2, 0, 0, 1)", "note": "One entrance curve, occasional emphasized reveal."},
    "high": {"name": "Energetic / Playful", "quick": "120ms", "standard": "200ms", "slow": "320ms", "ease": "cubic-bezier(0.05, 0.7, 0.1, 1)", "note": "Small overshoot up to 10% allowed; keep total stagger under 500ms."},
}

ANTI_PATTERNS = [
    "Neon or full-saturation gradients across large surfaces",
    "Glass, blur, or glow on every component at once",
    "Emoji used as icons or status markers",
    "AI watermarks, model names, or generated-by badges",
    "Hardcoded hex colors inside components instead of semantic tokens",
    "Hover-only information that is unavailable on touch or keyboard",
    "Animating width, height, top, or left for motion",
    "Low-contrast muted text on glass over imagery",
    "More than two font families or arbitrary spacing values",
    "Placeholder-only form labels and fake loading bars",
]


def build_design_system(query: str, variance: str, motion: str, density: str) -> dict[str, Any]:
    tokens = tokenize(query)

    product_ranked = rank(PRODUCTS, tokens)
    product = product_ranked[0][1] if product_ranked else None
    product_score = product_ranked[0][0] if product_ranked else 0.0

    def choose(domain: str, fallback_id: str | None, threshold: float) -> tuple[dict[str, Any], float]:
        ranked = rank(DATASETS[domain], tokens)
        if fallback_id and (not ranked or ranked[0][0] < threshold):
            item = find_by_id(domain, fallback_id)
            if item:
                return item, (ranked[0][0] if ranked else 0.0)
        if ranked:
            return ranked[0][1], ranked[0][0]
        return DATASETS[domain][0], 0.0

    style, style_score = choose("style", product["style"] if product else None, 8.0)
    palette, palette_score = choose("color", product["palette"] if product else None, 8.0)
    typography, typography_score = choose("typography", product["typography"] if product else None, 8.0)
    landing, landing_score = choose("landing", product["landing"] if product else None, 8.0)

    # Qualitative palette: low variance prefers calmer palettes, high variance allows stronger accents.
    calm_palettes = {"slate-mist-dark", "graphite-dark", "midnight-warm-dark", "forest-calm-dark", "ocean-teal-dark",
                     "paper-warm-light", "pure-slate-light", "sage-calm-light", "sand-editorial-light",
                     "nordic-frost-light", "clinical-white-light", "moss-stone-dark", "cocoa-dark", "desert-clay-light"}
    if variance == "low" and palette["id"] not in calm_palettes:
        if product:
            candidate = find_by_id("color", product["palette"])
            if candidate:
                palette = candidate
    if product is None and style_score > 0:
        # Without a product match, derive palette/typography hints from selected style.
        hint = {
            "dark-glass": ("color", "slate-mist-dark"),
            "light-glass": ("color", "pure-slate-light"),
            "terminal-mono": ("color", "graphite-dark"),
            "editorial": ("typography", "instrument-serif-inter"),
            "warm-humanist": ("color", "sage-calm-light"),
            "luxury-serif": ("typography", "playfair-source-sans"),
        }.get(style["id"])
        if hint:
            if hint[0] == "color":
                palette = find_by_id("color", hint[1]) or palette
            else:
                typography = find_by_id("typography", hint[1]) or typography

    if motion == "low":
        personality = MOTION_PERSONALITIES["low"]
    elif motion == "high":
        personality = MOTION_PERSONALITIES["high"]
    else:
        base = product["motion"] if product else 1
        personality = MOTION_PERSONALITIES[{0: "low", 1: "medium", 2: "high"}.get(base, "medium")]

    spacing = SPACING[density]
    radius = {"compact": "12px", "comfortable": "16px", "airy": "24px"}[density]
    scale_ratio = {"low": 1.2, "medium": 1.25, "high": 1.333}[variance]
    base_px = 16
    scale = []
    step = 1.0
    for _ in range(7):
        scale.append(round(base_px * step))
        step *= scale_ratio
    scale = [int(round(v)) for v in sorted(set(scale))]

    t = palette["tokens"]
    css_tokens = "\n".join([
        ":root {",
        f"  --color-bg: {t['bg']};",
        f"  --color-bg-alt: {t['bg_alt']};",
        f"  --color-surface: {t['surface']};",
        f"  --color-surface-strong: {t['surface_strong']};",
        f"  --color-text: {t['text']};",
        f"  --color-text-muted: {t['muted']};",
        f"  --color-accent: {t['accent']};",
        f"  --color-accent-2: {t['accent_2']};",
        f"  --color-border: {t['border']};",
        f"  --color-success: {t['success']};",
        f"  --color-warning: {t['warning']};",
        f"  --color-danger: {t['danger']};",
        f"  --space-{1}: {spacing[0]}; --space-2: {spacing[1]}; --space-3: {spacing[2]};",
        f"  --space-4: {spacing[3]}; --space-5: {spacing[4]}; --space-6: {spacing[5]};",
        f"  --radius: {radius};",
        f"  --font-display: '{typography['display'].split(' (')[0]}', {typography['fallback']};",
        f"  --font-body: '{typography['body'].split(' (')[0]}', {typography['fallback']};",
        f"  --font-mono: '{typography['mono']}', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;",
        f"  --motion-fast: {personality['quick']}; --motion-base: {personality['standard']};",
        f"  --ease-standard: {personality['ease']};",
        "}",
    ])

    matched = [
        {"domain": "product", "id": product["id"], "name": product["name"], "score": product_score},
    ] if product else []
    matched += [
        {"domain": "style", "id": style["id"], "name": style["name"], "score": style_score},
        {"domain": "color", "id": palette["id"], "name": palette["name"], "score": palette_score},
        {"domain": "typography", "id": typography["id"], "name": typography["name"], "score": typography_score},
        {"domain": "landing", "id": landing["id"], "name": landing["name"], "score": landing_score},
    ]

    return {
        "query": query,
        "matched": matched,
        "dials": {"variance": variance, "motion": motion, "density": density},
        "product": product,
        "style": style,
        "palette": palette,
        "typography": typography,
        "landing": landing,
        "motion": personality,
        "spacing": spacing,
        "radius": radius,
        "type_scale": scale,
        "css_tokens": css_tokens,
        "patterns": (product or {}).get("pattern") if product else "Apply the selected style and landing structure consistently.",
        "anti_patterns": ANTI_PATTERNS,
        "verify": [
            "Text contrast at least 4.5:1 against the actual rendered background",
            "Keyboard focus visible on every interactive element",
            "Reduced motion shows content without ambient loops",
            "No emoji icons, no AI watermark, no placeholder copy",
            "Tested at 375px, 768px, and 1440px",
        ],
    }


def print_design_system(ds: dict[str, Any]) -> None:
    print(f"# Design system: {ds['query']}")
    print()
    print(f"Dials: variance={ds['dials']['variance']}, motion={ds['dials']['motion']}, density={ds['dials']['density']}")
    print()
    print("## Selection")
    print()
    print("| Slot | Choice | Why |")
    print("|---|---|---|")
    if ds["product"]:
        print(f"| Product type | {ds['product']['name']} | Matched from query tokens |")
    else:
        print("| Product type | (no direct match) | Derived from style and query tokens |")
    print(f"| Style | {ds['style']['name']} | {ds['style']['mood']} |")
    print(f"| Palette | {ds['palette']['name']} | {ds['palette']['note']} |")
    print(f"| Typography | {ds['typography']['name']} | {ds['typography']['note']} |")
    print(f"| Landing pattern | {ds['landing']['name']} | {ds['landing']['note']} |")
    print(f"| Motion | {ds['motion']['name']} | {ds['motion']['note']} |")
    print()
    print("## Tokens")
    print()
    print("```css")
    print(ds["css_tokens"])
    print("```")
    print()
    print(f"Type scale (px): {', '.join(str(v) for v in ds['type_scale'])}")
    print()
    print("## Direction notes")
    print()
    print(f"- Palette hint: {ds['style']['palette_hint']}")
    print(f"- Type mood: {ds['style']['type_mood']}")
    print(f"- Motion feel: {ds['style']['motion']}")
    print(f"- Spacing steps: {', '.join(ds['spacing'])}; panel radius {ds['radius']}")
    print(f"- Pattern: {ds['patterns']}")
    print()
    print(f"## Landing sections ({ds['landing']['name']})")
    print()
    print(" > ".join(ds["landing"]["sections"]))
    print()
    print("## Style cautions")
    print()
    print(f"- Use for: {ds['style']['use_for']}")
    print(f"- Avoid: {ds['style']['avoid']}")
    for item in ds["anti_patterns"]:
        print(f"- {item}")
    print()
    print("## Verify before delivery")
    print()
    for item in ds["verify"]:
        print(f"- [ ] {item}")


# ---------------------------------------------------------------------------
# Output formatting
# ---------------------------------------------------------------------------


def short_line(item: dict[str, Any], domain: str) -> str:
    if domain == "style":
        return f"{item['mood']}. Palette: {item['palette_hint']}. Motion: {item['motion']}"
    if domain == "color":
        t = item["tokens"]
        return (f"{item['mode']}, bg {t['bg']}, surface {t['surface']}, text {t['text']}, "
                f"muted {t['muted']}, accent {t['accent']} / {t['accent_2']}, border {t['border']}. {item['note']}")
    if domain == "typography":
        return f"Display: {item['display']} | Body: {item['body']} | Mono: {item['mono']}. {item['note']}"
    if domain == "ux":
        return f"[{item['priority']} / {item['category']}] {item['summary']} Rule: {item['rule']}"
    if domain == "icons":
        return f"{item['style']}. License: {item['license']}. {item['note']}"
    if domain == "gsap":
        return f"from {item['from']} to {item['to']}, {item['duration']}s, ease {item['ease']}, stagger {item['stagger']}s. {item['note']}"
    if domain == "chart":
        return f"Best for: {item['best_for']}. Avoid: {item['avoid']}. {item['note']}"
    if domain == "landing":
        return f"Sections: {' > '.join(item['sections'])}. {item['note']}"
    if domain == "product":
        return (f"Style {item['style']}, palette {item['palette']}, type {item['typography']}, "
                f"landing {item['landing']}. Pattern: {item['pattern']}. {item['note']}")
    if domain == "stack":
        cmds = ", ".join(f"{k}: {v}" for k, v in item["commands"].items())
        return f"Commands: {cmds}. {item['note']}"
    return flatten(item)


def print_results(domain: str, query: str, results: list[tuple[float, dict[str, Any]]], limit: int) -> None:
    if not results:
        print(f"No matches for '{query}' in domain '{domain}'.")
        print("Try broader tokens, another domain, or --list-domains. No results are invented.")
        return
    print(f"Domain: {domain} | Query: {query} | Results: {min(len(results), limit)} of {len(results)}")
    print()
    for i, (score, item) in enumerate(results[:limit], start=1):
        label = item.get("name", item["id"])
        print(f"{i}. {label}  ({item['id']}, score {score:g})")
        print(f"   {short_line(item, domain)}")
        print()


def print_search(domain: str, query: str, limit: int, as_json: bool) -> int:
    tokens = tokenize(query)
    if not tokens:
        print("Error: empty query. Provide search terms.", file=sys.stderr)
        return 2
    domains = list(DATASETS.keys()) if domain == "all" else [domain]
    payload: dict[str, Any] = {"query": query, "domain": domain, "results": []}
    for dom in domains:
        ranked = rank(DATASETS[dom], tokens)
        if as_json:
            for score, item in ranked[:limit]:
                payload["results"].append({"domain": dom, "score": score, "item": item})
        elif len(domains) == 1:
            print_results(dom, query, ranked, limit)
        elif ranked:
            print(f"=== {dom} ===")
            print_results(dom, query, ranked, limit)
    if as_json:
        payload["results"].sort(key=lambda r: -r["score"])
        payload["results"] = payload["results"][:limit] if domain == "all" else payload["results"]
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0
    if not any(rank(DATASETS[d], tokens) for d in domains):
        if len(domains) > 1:
            print(f"No matches for '{query}' in any domain.")
            print("Try broader tokens, or pick a domain with --domain. No results are invented.")
        return 0
    if len(domains) > 1 and not any(rank(DATASETS[d], tokens) for d in domains):
        return 0
    return 0


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ui_search.py",
        description="Offline UI/UX search and design-system generator for the VBUI pack.",
        epilog="Examples: ui_search.py \"dark glass dashboard\" --design-system | ui_search.py \"focus modal\" --domain ux",
    )
    parser.add_argument("query", nargs="*", help="Search terms or product brief")
    parser.add_argument("--domain", default="all", choices=["all", *DATASETS.keys()], help="Restrict search to one domain (default: all)")
    parser.add_argument("--limit", type=int, default=5, help="Maximum results per domain (default: 5)")
    parser.add_argument("--json", action="store_true", help="Emit JSON")
    parser.add_argument("--design-system", action="store_true", help="Generate a design system from the query")
    parser.add_argument("--variance", choices=DIALS["variance"], default="medium", help="Style variance dial")
    parser.add_argument("--motion", choices=DIALS["motion"], default="medium", help="Motion intensity dial")
    parser.add_argument("--density", choices=DIALS["density"], default="comfortable", help="Spacing density dial")
    parser.add_argument("--list-domains", action="store_true", help="List domains and item counts")
    parser.add_argument("--stats", action="store_true", help="Show dataset counts per domain")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.list_domains:
        print(f"{'domain':<12} {'items':>5}  description")
        for dom, items in DATASETS.items():
            print(f"{dom:<12} {len(items):>5}  {DOMAIN_HELP[dom]}")
        print(f"{'TOTAL':<12} {sum(len(v) for v in DATASETS.values()):>5}")
        return 0

    if args.stats:
        total = 0
        for dom, items in DATASETS.items():
            total += len(items)
            print(f"{dom}: {len(items)}")
        print(f"total: {total}")
        return 0

    if args.limit < 1:
        print("Error: --limit must be at least 1.", file=sys.stderr)
        return 2

    query = " ".join(args.query).strip()
    if not query:
        print("Error: provide a query, or use --list-domains / --stats.", file=sys.stderr)
        parser.print_usage(sys.stderr)
        return 2

    if args.design_system:
        ds = build_design_system(query, args.variance, args.motion, args.density)
        if args.json:
            print(json.dumps(ds, indent=2, ensure_ascii=False))
        else:
            print_design_system(ds)
        return 0

    return print_search(args.domain, query, args.limit, args.json)


if __name__ == "__main__":
    raise SystemExit(main())
