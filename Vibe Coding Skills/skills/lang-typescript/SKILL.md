---
name: lang-typescript
description: TypeScript conventions for typed web, Node, and library code. Use when working with .ts/.tsx files, tsconfig.json, strict mode errors, generics, discriminated unions, framework typing (React/Next/Vue/Express/Nest), or running tsc, ESLint, and type-aware tests.
---

# TypeScript

Detect compiler and config first: `npx tsc --version`, `tsconfig.json` strictness, path aliases, and whether the project uses `tsc --noEmit`, `tsup`, Vite, or a framework bundler.

## Config baseline

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "Bundler",
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "noImplicitOverride": true,
    "exactOptionalPropertyTypes": false,
    "isolatedModules": true,
    "skipLibCheck": true
  }
}
```

Enable `noUncheckedIndexedAccess` in new projects. Do not weaken existing strict flags to silence errors.

## Typing rules

- Model state with discriminated unions instead of boolean soup: `{ status: "loading" } | { status: "success"; data: T } | { status: "error"; message: string }`.
- Use `unknown` for untrusted input and narrow with type guards or schema validators (zod, valibot, typebox). Never `any` as an escape hatch; use `unknown` plus narrowing.
- Prefer `type` for unions and mapped types, `interface` for object contracts that may be extended.
- Generic constraints over overloads when possible; keep generics to two or three parameters.
- `satisfies` for config objects that must keep literal inference.
- `as const` for literal token tables.
- Return types on exported functions; let TS infer locals.
- Use `readonly` and `ReadonlyArray` for parameters that must not be mutated.
- Avoid `enum`; use `as const` objects or union literals.
- Use `import type` for type-only imports with `isolatedModules`.
- Avoid non-null assertions `!`; narrow instead.

## Common error patterns

| Error | Cause | Fix |
|---|---|---|
| TS18048 `possibly undefined` | `noUncheckedIndexedAccess` or optional value | Narrow with `if` or default |
| TS2345 argument not assignable | Widened literal or missing field | Type the variable or align the contract |
| TS7053 implicit any index | Indexing object with string | `keyof` or `Record<string, T>` |
| TS2322 with union | Missing discriminant narrowing | Switch on discriminant |
| TS2307 cannot find module | Missing types or path alias | Install `@types/...` or fix tsconfig paths |
| "Property does not exist on type never" | Wrong narrowing or exhaustive check bug | Check discriminant values |

Do not silence with `// @ts-ignore` or `as any`; use `@ts-expect-error` with a reason only when testing type errors.

## Runtime validation

Types disappear at runtime. Validate JSON, API responses, env vars, and form data at the boundary with a schema library and derive types from the schema (`z.infer`) so runtime and compile-time stay aligned.

## Strictness migration

- Fix leaf types first, then callers.
- Temporary `unknown` + narrowing beats `any`.
- Keep `tsc --noEmit` in CI or a script; a typecheck script must pass before completion.

## Verify

- `npx tsc --noEmit` passes with the project config.
- No new `any`, `@ts-ignore`, or non-null assertions introduced.
- Boundary data validated at runtime.
- Tests reflect new union variants when present.
