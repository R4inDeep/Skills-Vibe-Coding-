---
name: lang-sql
description: SQL engineering conventions for schema design, queries, migrations, and performance across PostgreSQL, MySQL, and SQLite. Use when writing or reviewing SQL, creating tables and indexes, optimizing slow queries with EXPLAIN, fixing N+1 patterns, or writing safe parameterized queries and migrations.
---

# SQL

Identify engine and version first: `psql --version`, `mysql --version`, `sqlite3 --version`, migration tool (Flyway, Prisma, Alembic, Rails migrations, raw SQL). Dialect features differ; verify before using engine-specific syntax.

## Schema conventions

- Singular or plural table names per project convention; stay consistent.
- Primary key: `bigint` identity or `uuid`; always define a primary key.
- `NOT NULL` by default; nullable only where absence has meaning.
- Foreign keys with explicit `ON DELETE` behavior; index every FK column used in queries.
- Timestamps `created_at`, `updated_at` in UTC (`timestamptz` in PostgreSQL).
- Money: `numeric(14,2)` (or integer minor units with an explicit currency column), never floating point.
- Enums: native enum type (PostgreSQL) or lookup table / check constraint; avoid magic numbers without comment.
- Text: `text`/`varchar` appropriate to engine; add unique constraints at the database, not only in app code.
- Migrations must be reversible or have an explicit rollback plan; avoid long locks on large tables (add columns nullable first, backfill, then set constraints).

## Query conventions

- Explicit column lists in application queries; avoid `SELECT *`.
- Parameterize all values (`$1`, `?`, `:name`). Never concatenate user input into SQL strings.
- `JOIN` with explicit `ON`; avoid comma joins.
- Filter early with `WHERE`; `LEFT JOIN` only when unmatched rows are wanted.
- `GROUP BY` with aggregate functions; `HAVING` for filtered aggregates.
- Use CTEs (`WITH`) for readability; recursive CTEs for hierarchies.
- Window functions (`ROW_NUMBER`, `SUM() OVER`, `LAG`) instead of self-joins for ranking and running totals.
- Pagination: keyset (`WHERE (created_at, id) < ($1, $2)`) for large tables; `LIMIT` always present in list queries.
- `NULL` semantics: use `IS NULL`; remember `NULL != NULL` is unknown; `NOT IN` with nullable subquery returns nothing (use `NOT EXISTS`).
- Concurrent writes: transactions with appropriate isolation; retry serialization failures; keep transactions short.

## Indexing and performance

- Index columns in `WHERE`, `JOIN`, and `ORDER BY` paths; composite index column order matches equality-first, range-last.
- Use `EXPLAIN ANALYZE` (PostgreSQL) or `EXPLAIN` (MySQL) to verify plan and row estimates before and after indexing.
- Partial indexes (`WHERE deleted_at IS NULL`) for sparse queries.
- Avoid functions on indexed columns in `WHERE` (use expression indexes or rewrite).
- Batch large inserts/updates; avoid per-row round trips.
- Watch `N+1` query patterns from ORMs.

## Safety

- Wrap destructive statements in a transaction when possible and confirm before running against shared databases.
- Test schema changes on a copy; measure lock time for large tables.

## Verify

- Query runs on the target engine version and returns expected rows on sample data.
- `EXPLAIN` plan shows index usage for new lookups.
- Constraints enforce invariants; migrations apply and roll back cleanly.
- No string-built SQL from user input.
