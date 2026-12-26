---
name: lang-php
description: Modern PHP (8.2+) engineering conventions for web applications and APIs, including Laravel and Symfony. Use when working with .php files, composer.json, strict types, enums, readonly properties, PDO/ORM queries, security (SQL injection, XSS, CSRF), or PHPUnit/Pest tests.
---

# PHP

Detect runtime and framework first: `php -v`, `composer --version`, `composer.json` platform requirements, and whether the project uses Laravel, Symfony, or plain PHP.

## Commands

| Task | Command |
|---|---|
| Install deps | `composer install` |
| Dev server | `php -S localhost:8000 -t public` or `php artisan serve` |
| Tests | `php artisan test` or `vendor/bin/phpunit` or `vendor/bin/pest` |
| Lint/format | `vendor/bin/pint` (Laravel) or `vendor/bin/php-cs-fixer fix` |
| Static analysis | `vendor/bin/phpstan analyse` if configured |

## Conventions

- Every PHP file starts with `<?php declare(strict_types=1);` in new code.
- Type everything: parameters, returns, properties. Use `?T` for nullable, union types, and `readonly` properties for value objects.
- Enums (`enum Status: string`) instead of string constants; match expressions over long switch chains.
- Constructor property promotion for services and DTOs.
- PSR-12/PER coding style; PSR-4 autoloading; one class per file matching file name.
- Avoid superglobals in business logic; pass request data through validated structures.
- Database: PDO or framework query builder/ORM with prepared statements and bound parameters. Never interpolate user input into SQL.
- Output escaping: `htmlspecialchars($v, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8')` or template engine auto-escaping; do not echo raw input.
- Sessions/CSRF: framework CSRF middleware or explicit token verification on state-changing forms; `password_hash`/`password_verify` for passwords.
- Null handling: `??`, `?->`, early returns; avoid deep nested `if`.
- Strict comparisons `===`/`!==`.

## Security essentials

| Risk | Defense |
|---|---|
| SQL injection | Prepared statements, bound params |
| XSS | Context-aware escaping, CSP |
| CSRF | Token middleware on POST/PUT/DELETE |
| File upload | Validate MIME and extension, store outside webroot, random names |
| Path traversal | Resolve and verify realpath stays within base dir |
| Session fixation | Regenerate session ID on login |
| Insecure deserialization | Never `unserialize` user input |
| Debug leakage | `APP_DEBUG=false` in production, hide stack traces |

## Framework routing

Laravel, Symfony, and WordPress conventions: follow the project. Laravel: FormRequest validation, policies for authorization, `with()` eager loading, queues for slow work. See `../vb-frameworks/SKILL.md`.

## Verify

- `php -l file.php` passes on edited files; test suite passes (`php artisan test` / `vendor/bin/phpunit` / `vendor/bin/pest`).
- No new SQL string interpolation or unescaped output.
- Tests cover validation and failure paths, not only the happy path.
