---
name: vb-frameworks
description: Framework selection and working conventions across web, backend, mobile, and desktop ecosystems. Use when a request names a framework (Next.js, React, Vue, SvelteKit, Astro, Angular, Tailwind, FastAPI, Django, Flask, Express, NestJS, Spring Boot, Laravel, Rails, ASP.NET Core, Flutter, SwiftUI, Jetpack Compose, Phoenix, chi, axum) or when you need to detect the stack before coding.
---

# VB Frameworks

Map the user's stack to the right conventions and real commands. For any UI work, also load `../vbui/SKILL.md`; for language details load the matching `../lang-*/SKILL.md`.

## Detect before coding

Do not assume the stack. Check in this order:

1. Manifest files: `package.json`, `pyproject.toml`, `requirements.txt`, `go.mod`, `Cargo.toml`, `*.csproj`, `pom.xml`, `build.gradle*`, `composer.json`, `Gemfile`, `mix.exs`, `pubspec.yaml`, `Package.swift`.
2. Framework signals: `next.config.*`, `nuxt.config.*`, `svelte.config.*`, `astro.config.*`, `angular.json`, `vite.config.*`, `manage.py`, `app/main.py` with FastAPI, `artisan`, `config/application.rb`, `Program.cs`, `AndroidManifest.xml`, `Info.plist`.
3. Scripts and tasks: read the `scripts` block or Makefile/Taskfile, not guessed commands.
4. Existing conventions: lint config, formatter config, test runner, folder layout. Follow them over generic advice.

If multiple candidates exist (monorepo), identify the package that owns the requested feature before editing.

## Framework matrix

| Area | Framework | Dev command | Test command | Key pitfalls |
|---|---|---|---|---|
| Web | Next.js (App Router) | `npm run dev` | `npm test` | Server Components by default; `"use client"` only where needed; async `params`/`cookies`; no secrets in client bundles |
| Web | React + Vite | `npm run dev` | `npm test` | Effect cleanup and dependency arrays; do not memo everything; keys stable |
| Web | Vue 3 / Nuxt | `npm run dev` | `npm test` | `computed` for derived state; Nuxt data fetching with explicit keys; SSR-safe browser globals |
| Web | SvelteKit | `npm run dev` | `npm test` | `+page.server` for secrets; validate form actions server-side; runes in Svelte 5 |
| Web | Astro | `npm run dev` | `npm run build` | Zero JS by default; hydrate only interactive islands |
| Web | Angular | `ng serve` | `ng test` | Standalone components; signals; OnPush; typed forms |
| CSS | Tailwind CSS v4 | project dev script | project build | CSS-first config `@theme`; no hardcoded colors in arbitrary values |
| Python | FastAPI | `fastapi dev app/main.py` | `pytest -q` | Pydantic models for IO; `async def` only for async I/O; dependency injection |
| Python | Django | `python manage.py runserver` | `python manage.py test` | Business logic out of views; `select_related`/`prefetch_related`; migrations committed |
| Python | Flask | `flask --app app run --debug` | `pytest -q` | App factory; blueprints; never debug in production |
| Node | Express / Fastify / Hono | `npm run dev` | `npm test` | Schema-validate bodies (zod/typebox); central error handler; async errors handled |
| Node | NestJS | `npm run start:dev` | `npm run test` | DTO validation pipe; thin controllers; guards for auth |
| JVM | Spring Boot | `./gradlew bootRun` | `./gradlew test` | Constructor injection; `@Valid` on DTOs; avoid field injection |
| PHP | Laravel | `php artisan serve` | `php artisan test` | FormRequest validation; policies; eager loading to avoid N+1; `@vite` assets |
| Ruby | Rails | `bin/dev` | `bin/rails test` | Strong params; `strict_loading` or `includes`; credentials for secrets |
| .NET | ASP.NET Core | `dotnet watch run` | `dotnet test` | Async EF Core queries; validation; built-in auth and rate limiting |
| Mobile | Flutter | `flutter run` | `flutter test` | `const` widgets; state management (Riverpod/Bloc); text scale and semantics |
| Mobile | SwiftUI | Xcode run | `xcodebuild test` | `@Observable` models; light `body`; Dynamic Type; Swift 6 concurrency |
| Mobile | Jetpack Compose | `./gradlew assembleDebug` | `./gradlew testDebugUnitTest` | Hoisted state; `key` in lists; Material 3 tokens; contentDescription |
| Backend | Phoenix / LiveView | `mix phx.server` | `mix test` | Contexts; changesets; streams for large lists; PubSub |
| Go | net/http + chi | `go run ./cmd/server` | `go test ./... -race` | Context cancellation; wrapped errors; limit body size |
| Rust | axum + tokio | `cargo run` | `cargo test` | Typed extractors; tower layers for timeouts/tracing; no blocking in async |

## Cross-cutting conventions

- Follow the framework's native data flow; do not bolt on a second state library without a concrete need.
- Validate at boundaries: request bodies, query params, form submissions, third-party responses. Trust internal calls.
- Server-only secrets stay on the server; never prefix secrets with public env prefixes (`NEXT_PUBLIC_`, `VITE_`, `PUBLIC_`).
- Accessibility and responsive behavior are part of done, not polish. See `../vbui/SKILL.md`.
- For animation, glass, snow, or 1:1 matching use the `vbui-motion`, `vbui-glass`, `vbui-snow`, `vbui-pixel-match` skills.
- Run the project's own lint, typecheck, test, and build before claiming completion. If a command cannot run in this environment, say so explicitly.

## Common failure modes

| Symptom | Likely cause | Check |
|---|---|---|
| Hydration mismatch in Next/Nuxt/SvelteKit | Time, random, or browser-only value rendered on server | Move to effect/onMounted or gate on client |
| 404 after deploy on SPA | Server not rewriting routes to index.html | Hosting rewrite/fallback config |
| Slow Django/Rails/Laravel pages | N+1 queries | Query logs, `select_related`, `includes`, `with()` |
| CORS errors | Origin mismatch or missing preflight handling | Server-side CORS config, credentials mode |
| Env var undefined in browser | Wrong public prefix or build-time inlining | Check framework's env rules, restart dev server |
| Tailwind classes ignored | Content paths or v4 `@source` missing | Check CSS entry and config |
