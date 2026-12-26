---
description: Start the full Vibe Coding skill pack and execute any coding task end to end.
argument-hint: "[--] <any request, command, error log, spec, URL, or free-form instruction>"
---

# /VBCoding

Activate the full skill pack in this folder and execute the user's request.

1. Resolve the pack root: the directory that contains `skills/vbcoding/SKILL.md`. If this command file lives in `<root>/commands/VBCoding.md`, the root is its parent. If the pack was installed into `~/.qoder/skills`, the root is the parent of the installed `vbcoding` skill folder.
2. Read `<root>/skills/vbcoding/SKILL.md` completely and follow it as the master protocol.
3. Load only the skills and references that match the task; every skill in `<root>/skills/` stays available for routing.
4. Treat everything after `--` in the user's message as literal user intent. Accept any input: natural language, shell command, error log, URL, pasted code, spec, image path, or an instruction in any language. Never reject free-form input.
5. On the first activation in a conversation, print a compact table of the active pack (skill count, categories, commands) using `node <root>/scripts/stats.mjs --summary` when Node is available, otherwise read `<root>/README.md`.
6. Finish with: what changed, exact verification commands and their results, remaining risks. Never commit or push git unless the user explicitly asks in the conversation.
