---
name: lang-bash
description: Bash scripting conventions for portable, safe shell scripts and pipelines. Use when writing or reviewing .sh scripts, shebangs, set -euo pipefail, quoting and word splitting, argument parsing, traps and cleanup, or debugging failing shell commands.
---

# Bash

Detect shell and platform first: `bash --version`, `uname -s`, whether scripts must run on macOS (Bash 3.2) or Linux (Bash 4+/5), and existing script style.

## Script skeleton

```bash
#!/usr/bin/env bash
set -euo pipefail
IFS=$'\n\t'

usage() {
  cat <<'EOF'
Usage: script.sh [-n] [-o output] <input>
  -n        dry run
  -o FILE   output path
EOF
}

main() {
  local dry_run=0 output=""
  while getopts ":no:h" opt; do
    case "$opt" in
      n) dry_run=1 ;;
      o) output="$OPTARG" ;;
      h) usage; exit 0 ;;
      :) echo "Missing argument for -$OPTARG" >&2; exit 2 ;;
      \?) echo "Unknown option: -$OPTARG" >&2; usage >&2; exit 2 ;;
    esac
  done
  shift $((OPTIND - 1))
  [ "$#" -ge 1 ] || { usage >&2; exit 2; }
  printf 'input=%s dry_run=%s output=%s\n' "$1" "$dry_run" "$output"
}

main "$@"
```

## Rules

- Always quote expansions: `"$var"`, `"$@"`, `"${arr[@]}"`. Never `$var` unquoted in paths or arguments.
- Use `[[ ... ]]` for tests in Bash; `[ ... ]` only for POSIX sh portability.
- `local` for function variables; `readonly` for constants.
- Capture command substitution safely: `out="$(cmd)"` and check exit status or rely on `set -e` behavior carefully (it does not trigger in `if` conditions).
- `set -e` caveats: pipelines fail on last command unless `pipefail`; functions called in `if`/`||` suppress errexit, so check errors explicitly inside them.
- Traps for cleanup: `tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT`.
- Prefer `printf` over `echo` for portable output with flags or backslashes.
- Use `command -v` to check tool availability with a clear error message.
- `--` before filenames that may start with `-` (`rm -- "$file"`).
- Avoid `eval`; avoid parsing `ls`; use globs and `find -print0` with `while IFS= read -r -d ''`.
- Arrays for argument lists: `args=(-f "$file" -o "$out"); cmd "${args[@]}"`.
- POSIX sh scripts (for example `#!/bin/sh` in Alpine containers) must not use Bash-only syntax such as `[[`, arrays, `local`, `pipefail`.

## Portability notes

- macOS ships Bash 3.2 and BSD tools: avoid associative arrays, `mapfile`/`readarray`, `${var,,}`, and GNU-only `sed -i`/`stat`/`date` flags.
- GNU vs BSD differences: use `sed -i.bak` pattern or check platform, `date -u +%Y-%m-%dT%H:%M:%SZ` works on both.
- CRLF line endings break shebangs: keep scripts LF (`git` autocrlf or `.gitattributes`).
- Windows Git Bash paths: pass POSIX paths to shell tools, quote paths with spaces.

## Debugging

- `bash -n script.sh` syntax check.
- `shellcheck script.sh` when installed; fix warnings rather than disable.
- `bash -x script.sh` traces; prefer `set -x` around the failing section only.

## Verify

- `bash -n` and `shellcheck` (if available) pass.
- Script exits non-zero on bad arguments with usage message on stderr.
- All expansions quoted; cleanup traps remove temp files.
- No `git commit` or destructive commands inside scripts.
