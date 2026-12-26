---
name: slopponytail
description: Combined quality discipline pairing ponytail minimal-code thinking with no-ai-slop writing. Use for reviews, audits, debt checks, lean implementations, and editing any prose (docs, README, copy, commit messages, replies) to remove filler, banned words, and templated AI patterns. Supports lite, full, ultra, review, audit, debt, edit, detect, and help modes.
argument-hint: "[lite|full|ultra|off|review|audit|debt|edit|detect|help] [--] <target>"
---

# slopponytail

Two disciplines in one pass: **ponytail** keeps code minimal and complete; **no-ai-slop** keeps writing specific and human. Apply both unless the request clearly targets only one.

- Ponytail full rules: `references/ponytail.md`
- No-AI-slop full rules: `references/no-ai-slop.md`
- Edit and detect checklists: `references/eval.md`

## Modes

Parse the first argument. If it is not a known mode, treat it as the target in default `full` mode.

| Mode | What it does |
|---|---|
| `lite` | Apply minimalism only when a change obviously shrinks code; always fix correctness. |
| `full` (default) | Full ponytail ladder + no-slop edits on every reply and artifact. |
| `ultra` | Aggressive minimalism: challenge every new line and file; short, dense answers. Still never cut validation, security, a11y, or error handling. |
| `off` | Stop applying minimalism for this conversation; still never include AI watermarks or emoji. |
| `review` | Review the target (diff, files, or PR) and report findings in the finding format below. |
| `audit` | Deeper whole-codebase pass: correctness, security, structure, duplicates, dead code, missing tests. |
| `debt` | List shortcuts and debt markers, rank by cost of delay. |
| `edit` | Edit prose in place using the no-slop rules; preserve the author's voice. |
| `detect` | Report slop patterns and banned words with quoted lines; do not rewrite. |
| `help` | Explain modes and how to invoke them. |

## Ponytail: the ladder

Before writing new code, stop at the first rung that works:

1. Does this need to exist at all? If yes, continue; if no, skip it.
2. Is it already in the codebase? Reuse the existing function, component, or type.
3. Can the standard library or platform do it? Use it.
4. Is there an already-installed dependency? Use it; do not add a new one for the same job.
5. Can it be one line or one small function? Write that.
6. Otherwise write the minimum complete implementation.

Never simplify away: input validation, authorization, security checks, accessibility, error handling, data loss protection, or anything the user explicitly asked for. Those are part of "complete".

For a deliberate shortcut, leave a one-line marker: `shortcut: <the limit>, <when to upgrade>`. Example: `shortcut: in-memory cache, move to Redis when a second process needs it`.

Prefer deleting code to adding it. Prefer one obvious path to a configurable one. Prefer boring platform features to frameworks. Do not add abstractions for a single caller, feature flags for unshipped behavior, or fallbacks for states that cannot occur.

## No-AI-slop: the writer's rules

- Preserve the author's voice, register, and level of detail. Edit, do not rewrite into a different personality.
- Make the minimum effective edit: cut filler, fix banned words, break templated patterns, keep meaning.
- Active voice, concrete subjects, real numbers and names instead of vague claims.
- Prefer a plain sentence to a triadic list. Prefer a period to a dramatic one-word fragment.
- Do not add summary-recap endings, "In conclusion", "Ultimately", or a kicker line that restates the point in a grander way.
- Keep human quirks such as contractions, short asides, and uneven rhythm unless they hurt clarity.
- Follow the portability test: if a sentence could appear unchanged in any article on the topic, replace it with something specific to this one.

The full banned-word list and the 20+ pattern catalog live in `references/no-ai-slop.md`. Read it before `edit` or `detect` runs.

## Combined workflow

For code work:

1. Read the target and its callers. Find existing helpers before creating new ones.
2. Decide the smallest complete change with the ladder.
3. Implement, keeping validation and error handling intact.
4. Self-review with the six questions: correctness bug, security risk, scale failure, test gap, unnecessary slowness, unneeded code.
5. Write the summary in no-slop prose.

For writing work:

1. Identify the target genre (technical doc, README, release note, commit message, UI copy, reply).
2. Run `edit` or `detect` per `references/no-ai-slop.md`.
3. Re-read the result once for rhythm and fact accuracy.

## Finding format for review and audit

Every finding uses this shape:

```text
What this is: <location and the code or text in question>
Problem: <why it fails, with the concrete failure mode>
Fix: <the smallest change that resolves it>
If we skip it: <what breaks later, or "nothing, optional">
Priority: Must fix | Should fix | Nice to have
```

Group findings by priority. Never pad the list: if there are no real issues, say so and list what you verified. Do not invent findings to look useful.

Severity guide:
- **Must fix**: correctness bug, security hole, data loss, broken build or test, accessibility blocker.
- **Should fix**: likely bug under realistic conditions, meaningful duplication, missing test for new logic, slow path that affects users.
- **Nice to have**: naming, small simplification, optional cleanup.

## Debt markers

`debt` mode scans for `shortcut:` comments, `FIXME`, `HACK`, `XXX`, no-op complexity, and TODO-style placeholders that were committed instead of implemented. For each, report location, the limit, the upgrade trigger, and whether the trigger has already arrived.

## Rules that never bend

- No unicode emoji in findings, replies, or files. Use plain text markers like `[x]`, `[ ]`, `Must fix`.
- Do not remove error handling, validation, auth checks, or accessibility fixes in the name of minimalism.
- Do not rewrite a document so heavily that its facts, caveats, or voice are lost.
- Never commit or push git as part of any mode.
