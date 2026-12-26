---
name: lang-javascript
description: Modern JavaScript (ES2022+ in browsers and Node.js) conventions for scripts, modules, browser UI, and Node services. Use when working with .js/.mjs/.cjs files, package.json scripts, fetch and DOM code, event handling, async logic, or tooling such as ESLint, Prettier, Vite, and Node built-ins.
---

# JavaScript

Detect runtime and module system first: `node --version`, whether `package.json` has `"type": "module"`, whether code runs in browser or Node. Read the project's `scripts` before running anything.

## Modern defaults

- `const` by default, `let` when reassigned, never `var`.
- ES modules (`import`/`export`) in new code; CommonJS only when the project or a tool requires it.
- `async`/`await` over `.then` chains; wrap awaited calls in `try/catch`.
- Strict equality `===`; explicit coercion with `Number()`, `String()`.
- Optional chaining `?.` and nullish coalescing `??` for nested optional data.
- Array methods `map`, `filter`, `find`, `some`, `every`, `flatMap`, `reduce` when clearer than loops.
- `structuredClone` for deep copies of plain data.
- Template literals, destructuring, default parameters, rest/spread.

## Browser essentials

- Query with `querySelector`/`querySelectorAll`; cache elements outside hot loops.
- Events: delegation for lists, `{ passive: true }` for scroll/touch listeners where possible, clean up with `AbortController` or `removeEventListener`.
- Use `requestAnimationFrame` for visual updates; batch DOM reads then writes to avoid layout thrash.
- Use `IntersectionObserver`, `ResizeObserver`, `MutationObserver` instead of polling.
- `fetch` does not reject on HTTP errors: check `res.ok` before parsing.
- Store user-facing strings as text, never `innerHTML` with untrusted input (`textContent` or explicit escaping).
- Check `matchMedia("(prefers-reduced-motion: reduce)")` before motion; provide still states.
- Feature-detect APIs (`if ("IntersectionObserver" in window)` or optional chaining) instead of assuming.

## Node essentials

- Node 18+ has global `fetch`, `AbortSignal.timeout`, `structuredClone`, and built-in test runner (`node --test`).
- Read files with `node:fs/promises`; resolve paths with `node:path` and `import.meta.url` or `import.meta.dirname`.
- Environment variables via `process.env`; validate required ones at startup and fail with a clear message.
- Handle `unhandledRejection` and `uncaughtException` to log and exit non-zero.
- Streams for large files or responses; avoid buffering everything in memory.

## Pitfalls

| Pitfall | Fix |
|---|---|
| `this` lost in callbacks | Arrow functions or `bind` |
| Floating point money math | Integer cents or a decimal library |
| `Array.sort()` without comparator on numbers | `(a, b) => a - b` |
| `for...in` over arrays | `for...of` or indexed loop |
| Timers keeping process alive | `clearTimeout`/`clearInterval`; `.unref()` when appropriate |
| JSON.parse on untrusted huge input | Size limit and try/catch |
| Mixing `require` and `import` in ESM package | Pick one module system per package |
| Secrets in frontend bundles | Server route + env vars |

## Tooling

- ESLint + Prettier when configured; otherwise match existing style exactly.
- Node built-in test runner: `node --test`; otherwise the project's runner (`vitest`, `jest`).
- `node --check file.js` for quick syntax validation of scripts.
- Do not run `git commit` automatically.

## Verify

- `node --check` passes for new or edited standalone files.
- No console errors in browser path; test the interaction, not just the function.
- Async errors are caught and surfaced.
- No secrets, `eval`, or unsafe `innerHTML`.
