---
name: lang-ruby
description: Ruby and Rails engineering conventions for web apps, scripts, and gems. Use when working with .rb files, Gemfile, Bundler, Rails MVC, ActiveRecord queries, blocks and enumerables, RSpec or Minitest tests, or RuboCop style issues.
---

# Ruby

Detect runtime and framework first: `ruby -v`, `bundle -v`, `Gemfile` and `Gemfile.lock`, Rails version if present, and test framework (RSpec or Minitest).

## Commands

| Task | Command |
|---|---|
| Install deps | `bundle install` |
| Run Rails | `bin/dev` or `bin/rails server` |
| Console | `bin/rails console` |
| Tests | `bundle exec rspec` or `bin/rails test` |
| Lint | `bundle exec rubocop` |
| Migrate | `bin/rails db:migrate` |

## Conventions

- Idiomatic Ruby: blocks and enumerables (`map`, `select`, `reject`, `find`, `each_with_object`) over manual index loops.
- Prefer keyword arguments for methods with more than two parameters; use `**opts`.
- Use `attr_reader` instead of public instance variables; `private` helpers below public methods.
- Avoid `method_missing` and monkey patching core classes; use refinement or explicit methods.
- Exceptions: custom exception classes inheriting `StandardError`; never rescue `Exception`; rescue specific errors with context.
- Frozen string literal comment `# frozen_string_literal: true` in new files.
- Seed data, migrations, and schema changes always go through migration files.
- ActiveRecord: `includes`/`preload`/`eager_load` to avoid N+1; `find_each` for large batches; `strong_parameters` in controllers; scopes for reusable queries; avoid raw SQL with interpolation.
- Jobs and mailers receive IDs, not whole records.
- Side-effect-free models where possible; use service objects or form objects for complex flows.

## Pitfalls

| Pitfall | Fix |
|---|---|
| `nil` method errors on optional chains | `&.` or explicit checks |
| `==` vs `eql?`/`hash` mismatch in custom objects | Implement both together |
| Mutating shared arrays/hashes | Duplicate or use non-mutating methods |
| N+1 queries in views | `includes`, bullet gem detection |
| `rescue nil` swallowing errors | Explicit error handling |
| Time zone bugs | Store UTC, use `Time.zone`/`Time.current` |
| String vs symbol keys in hashes | Normalize keys at boundary |
| Callbacks with side effects hard to test | Service objects / transactions |

## Rails security

Strong parameters, CSRF protection enabled, escape output by default (avoid `raw`/`html_safe` on user data), `credentials:edit` for secrets, force SSL in production, `brakeman` scan when available.

## Verify

- `bundle exec rspec` or `bin/rails test` passes.
- `bundle exec rubocop` shows no new offenses (or project's equivalent).
- No N+1 in new query paths; new params are permitted explicitly.
- No secrets in code; no `raw` on user input.
