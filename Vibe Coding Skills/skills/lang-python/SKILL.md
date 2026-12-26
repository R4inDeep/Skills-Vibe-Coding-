---
name: lang-python
description: Python 3 engineering conventions for applications, scripts, data work, and CLIs. Use when writing or reviewing Python (.py, pyproject.toml), setting up projects with uv/pip, FastAPI/Django/Flask backends, pytest suites, typing, or fixing Python performance and packaging issues.
---

# Python

Target Python 3.11+ unless the project specifies otherwise. Detect the interpreter and tooling before editing: `python --version`, `uv --version`, `pip --version`, presence of `pyproject.toml`, `uv.lock`, `requirements.txt`.

## Tooling

| Task | Preferred | Fallback |
|---|---|---|
| Project and deps | `uv sync`, `uv add <pkg>`, `uv run <cmd>` | `python -m venv .venv` + `pip install -r requirements.txt` |
| Format and lint | `ruff format .`, `ruff check . --fix` | `black .`, `flake8` |
| Types | `mypy .` or `pyright` | none |
| Tests | `pytest -q` | `python -m unittest` |
| Entry scripts | `if __name__ == "__main__":` | console_scripts entry point |

Never install into global Python on a user machine without saying so; prefer a virtual environment.

## Layout

```
project/
  pyproject.toml
  src/package_name/__init__.py
  src/package_name/module.py
  tests/test_module.py
```

Use `src/` layout for libraries. Keep `__init__.py` free of heavy imports so importing a submodule stays fast.

## Conventions

- Type annotate public functions and dataclasses. Use `X | None` (3.10+), `list[str]`, `dict[str, int]` built-in generics.
- Paths use `pathlib.Path`, never string concatenation.
- Use `dataclasses` for plain data, Pydantic models at API boundaries.
- Structured logging via `logging.getLogger(__name__)`; no `print` debugging left in libraries.
- Context managers for files, locks, and connections.
- Raise specific exceptions; never bare `except:`; chain with `raise NewError(...) from exc`.
- Comprehensions for simple transforms; explicit loops when they aid readability.
- f-strings for formatting; pass `encoding="utf-8"` when opening text files.

## Common pitfalls

| Pitfall | Fix |
|---|---|
| Mutable default arguments (`def f(x=[])`) | Use `None` and create inside |
| Late-binding closures in loops | Bind with default arg or `functools.partial` |
| `requests`/`httpx` call without timeout | Always pass `timeout=` |
| Blocking calls inside `async def` | Use async client or `asyncio.to_thread` |
| `sys.setrecursionlimit` instead of fixing recursion | Iterative version or explicit stack |
| Reading entire large file into memory | Stream line by line or chunked |
| `import *` | Explicit imports |
| Editing `sys.path` hacks | Proper package install |

## Framework routing

FastAPI, Django, Flask conventions live in `../vb-frameworks/SKILL.md`. UI work loads `../vbui/SKILL.md`.

## Verify

- `python --version` and the project's test/lint commands run from the project root.
- No unused imports or variables flagged by `ruff check`.
- Public functions type-check under `mypy` if configured.
- New behavior covered by at least one test that fails before the change.
