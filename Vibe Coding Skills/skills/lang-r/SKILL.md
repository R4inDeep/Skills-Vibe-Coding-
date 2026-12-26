---
name: lang-r
description: R engineering conventions for statistics, data analysis, and reporting. Use when working with .R/.Rmd/.qmd files, tidyverse and dplyr pipelines, data.table, ggplot2 charts, R packages with devtools/testthat, renv for dependency locking, or Shiny apps.
---

# R

Detect environment first: `R --version` or `Rscript --version`, whether `renv.lock` exists, project type (script, package, Quarto/R Markdown, Shiny).

## Commands

| Task | Command |
|---|---|
| Run script | `Rscript script.R` |
| Dependencies | `renv::restore()` / `renv::snapshot()` |
| Package check | `R CMD check` or `devtools::check()` |
| Tests | `testthat::test_local()` or `devtools::test()` |
| Style | `styler::style_dir()` |

## Conventions

- Tidyverse (`dplyr`, `tidyr`, `ggplot2`, `readr`, `stringr`, `purrr`) for tabular work unless data is very large, then `data.table`.
- `|>` base pipe (R 4.1+) or `%>%` consistent with project style.
- Explicit namespaces in packages (`dplyr::filter`, `stats::sd`), plain calls in analysis scripts.
- Column names: `snake_case`, no spaces; rename at import.
- Functional programming over copy-paste loops: `purrr::map*` or `lapply`/`vapply`, never grow vectors in loops (preallocate or use lists).
- Factors: explicit `levels`; never rely on alphabetical default ordering for categories.
- Missing data: handle `NA` explicitly (`na.rm = TRUE`, `tidyr::drop_na`, informative `n_missing`). Distinguish `NA` from `NaN`.
- Dates with `lubridate`; store time zones explicitly.
- Seeds for any random process: `set.seed(2026)`.
- Save intermediate artifacts intentionally; scripts run top to bottom from a clean session.
- Avoid `attach()`, `setwd()` inside scripts (use `here::here()`), and `T`/`F` variables.

## ggplot2 and reporting

- One chart, one message; label axes with units; avoid default gray background when a theme is configured; use color-blind safe palettes (`viridis`, Okabe-Ito).
- No 3D charts, no dual y-axes without a strong reason.
- Quarto (`.qmd`) over `.Rmd` for new reports; set `echo: false` only when hiding code is intended.
- Tables readable: `gt` or `knitr::kable` with few columns and clear column names.

## Shiny notes

- `reactive`/`reactiveVal` for derived state; `observeEvent` for side effects; `validate(need(...))` for input checks.
- `req()` guards on nullable inputs; modules (`moduleServer`) for reusable UI/server pairs.
- Use `bslib` theming; test with `shinytest2` when available.

## Pitfalls

| Pitfall | Fix |
|---|---|
| `1:length(x)` when x is empty | `seq_along(x)` |
| `sapply` returning unexpected types | `vapply` or `purrr::map_*` |
| Partial matching in `$` on lists | `[[` exact access |
| Comparing floating point with `==` | `all.equal`/`dplyr::near` |
| Implicit coercion in `if` on vector | `isTRUE()` / `any()` |
| Ragged recycling surprises | Check lengths explicitly |
| Re-running heavy steps on every knit | `targets` or cached chunks |

## Verify

- Scripts run clean in a fresh `Rscript` session; `renv.lock` updated if packages added.
- `testthat` tests pass for package code.
- Outputs reproducible with set seeds; missing-value handling documented.
