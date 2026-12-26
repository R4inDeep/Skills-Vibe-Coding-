---
description: Apply the combined no-AI-slop writing discipline and ponytail minimal-code discipline to code, reviews, audits, docs, and replies.
argument-hint: "[lite|full|ultra|off|review|audit|debt|edit|detect|help] [--] <target or request>"
---

# /slopponytail

Activate the combined quality skill and apply it to the user's request.

1. Resolve the pack root: the parent of the folder that contains `skills/slopponytail/SKILL.md`.
2. Read `<root>/skills/slopponytail/SKILL.md` and the reference it points to for the requested mode.
3. Default mode is `full`. Parse the first token after the command as the mode when it matches `lite`, `full`, `ultra`, `off`, `review`, `audit`, `debt`, `edit`, `detect`, or `help`; everything else is the target.
4. Treat everything after `--` as literal user intent.
5. Ponytail side: smallest complete change, reuse before writing, never cut validation, security, accessibility, or error handling. No-AI-slop side: preserve the author's voice, cut filler, banned words, and templated patterns.
6. Never commit or push git unless the user explicitly asks in the conversation. Report findings in the `What this is / Problem / Fix / If we skip it` format for review and audit modes.
