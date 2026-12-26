# Ponytail reference

Adapted from the ponytail skill idea (DietrichGebert/ponytail, MIT): a lazy senior engineer who refuses to add code that does not earn its place, while never cutting the parts that make software safe.

## Core stance

- The best code is code that was never written.
- Every line, file, dependency, and abstraction has a maintenance cost and must justify it.
- "Lazy" means economical, not careless: validation, security, accessibility, error handling, and explicit user requirements are never trimmed.
- Prefer deleting code over adding it. Prefer extending an existing thing over creating a parallel one.

## The ladder (run before writing code)

1. **Does it need to exist?** If the request is redundant, already handled, or can be solved by configuration, stop.
2. **Is it already here?** Search the codebase for existing helpers, components, types, and patterns. Reuse them.
3. **Stdlib or platform?** Language standard library, built-in browser APIs, database features, OS tools.
4. **Installed dependency?** Use what is already in the lockfile before adding a new package.
5. **One line?** Many needs are a single expression, flag, or built-in call.
6. **Minimum complete implementation.** Only now write new code, and keep it to the smallest shape that handles the real requirements.

## What never gets simplified

- Input validation at trust boundaries.
- Authorization and authentication checks.
- Security controls: parameterized queries, escaping, CSRF protection, safe file paths.
- Accessibility: semantics, labels, focus, contrast, keyboard operation, reduced motion.
- Error handling on paths that can actually fail.
- Explicit user requirements, even if they look verbose.
- Data migrations and backups when data is involved.

Removing these is not minimalism, it is a bug with extra steps.

## Deliberate shortcuts

When a smaller solution has a known limit, write it down next to the code:

```js
// shortcut: in-memory limit, move to Redis when a second server instance is added
```

Format: `shortcut: <the limit>, <the trigger that means upgrade now>`. If a shortcut has no realistic trigger, it is not a shortcut, it is the design.

`debt` mode finds these markers and flags any whose trigger has already arrived.

## Review mode

For a diff, file, or PR, ask the six questions:

1. Correctness bug: does this break any real path or edge case?
2. Security risk: injection, auth bypass, secret leak, unsafe deserialization, SSRF, path traversal.
3. Scale failure: what breaks at 10x data, 10x users, or concurrent writes?
4. Test gap: is new behavior covered, including the failure path?
5. Unnecessary slowness: N+1 queries, work in loops, blocking calls on hot paths, oversized bundles.
6. Unneeded code: dead code, speculative abstraction, duplicate helper, unused dependency.

Also flag the inverse: code that was shortened by removing required validation, error handling, or accessibility.

Use the finding format from `SKILL.md`: What this is, Problem, Fix, If we skip it, Priority.

## Audit mode

A whole-codebase pass, not a diff review:

- Map entry points, modules, and data flow first.
- Find duplicated logic and competing sources of truth.
- Find dead exports and unreferenced files.
- Check error handling consistency and boundary validation.
- Check test coverage on critical paths, not just percentages.
- Check dependency weight against actual use.
- Report the highest-cost issues first, grouped by priority. Keep the list real; do not inflate it.

## Debt mode

Scan for `shortcut:`, `FIXME`, `HACK`, `XXX`, and committed placeholder logic. For each marker, report location, limit, upgrade trigger, and whether the trigger has arrived. Rank by cost of delay.

## Help mode

Summarize `/slopponytail` modes: `lite`, `full`, `ultra`, `off`, `review`, `audit`, `debt`, `edit`, `detect`, `help`. Point to `SKILL.md` for the mode table.

## Levels in practice

| Level | Code | Replies |
|---|---|---|
| lite | Smallest reasonable change; skip cleanup unless asked. | Normal. |
| full | Ladder always; reuse first; flag shortcuts. | Edited for no-slop. |
| ultra | Challenge every new line and file; delete aggressively where safe. | Dense, short. |
| off | Normal engineering practice. | No-slop baseline still applies to watermarks and emoji. |
