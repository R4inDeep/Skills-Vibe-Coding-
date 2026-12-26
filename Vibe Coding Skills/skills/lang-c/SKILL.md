---
name: lang-c
description: C11/C17 engineering conventions for systems code, embedded targets, and native libraries. Use when working with .c/.h files, Makefile or CMake builds, pointers and manual memory management, undefined behavior, sanitizers, gcc/clang warnings, or debugging crashes and memory errors in C.
---

# C

Detect compiler and standard first: `gcc --version` or `clang --version`, build system (`Makefile`, `CMakeLists.txt`, `meson.build`), C standard flag (`-std=c11`/`c17`), and target platform.

## Build baseline

```sh
cc -std=c17 -Wall -Wextra -Wpedantic -Wconversion -Wshadow -O2 -g \
  -fsanitize=address,undefined src/*.c -o build/app -lm
```

Use the project's existing flags when present; do not lower warning levels to make errors disappear.

## Conventions

- Headers: include guards (`#ifndef`...) or `#pragma once`, minimal includes, declarations only, no definitions of non-static objects.
- Name prefixes per module; keep symbols `static` unless exported.
- Fixed-width types (`uint32_t`, `int64_t`) for binary and protocol data; `size_t` for sizes and indices.
- Check every allocation and I/O return. On failure, free partially allocated resources with a single cleanup path (`goto cleanup;`).
- Initialize variables; zero structs with `= {0}`.
- Bounds: pass lengths alongside buffers; use `memcpy`-family only with proven sizes; prefer `snprintf` over `sprintf`, `strnlen`-style bounded operations.
- Avoid signed/unsigned mix: cast explicitly when intentional.
- Strict aliasing and alignment: copy via `memcpy` for type punning.
- `const` correctness on read-only pointers and parameters.
- No undefined behavior: no signed overflow, no out-of-bounds, no use-after-free, no uninitialized reads, no shifting by width.
- Cleanup: always close files (`fclose`), free memory, join threads; test with ASan/UBSan.

## Pitfalls

| Pitfall | Fix |
|---|---|
| Buffer overflow from `strcpy`/`gets` | Bounded alternatives, explicit length checks |
| Memory leak on early return | Single cleanup label |
| Dangling pointer after `realloc` | Use returned pointer, update aliases |
| Signed overflow | Use unsigned or wider type; check `-fsanitize=undefined` |
| Assuming `sizeof(int) == 4` | Use `stdint.h` types |
| Double free | Set pointer to `NULL` after free |
| Format string mismatch in `printf` | Enable `-Wformat`, fix specifiers |
| Data race | Mutex or atomics; run ThreadSanitizer on threaded code |

## Testing

- Unit tests with a lightweight framework (Unity, cmocka) or a small assert-based harness matching the project.
- Fuzz parsers with libFuzzer when available; run sanitizer builds in CI.
- Valgrind on Linux when ASan is unavailable.

## Verify

- Clean build with `-Wall -Wextra -Wpedantic` and sanitizers enabled for tests.
- No new warnings; fixes reduce warnings only.
- Memory and resources freed on both success and error paths.
- No undefined behavior under ASan/UBSan runs.
