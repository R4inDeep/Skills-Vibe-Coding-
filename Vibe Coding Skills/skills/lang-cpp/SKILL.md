---
name: lang-cpp
description: Modern C++ (C++17/20/23) engineering conventions for applications and libraries. Use when working with .cpp/.hpp files, CMake, RAII and smart pointers, templates and concepts, move semantics, STL algorithms, sanitizers, clang-format/clang-tidy, or debugging C++ build and runtime errors.
---

# C++

Detect compiler and standard first: `g++ --version` or `clang++ --version`, `CMakeLists.txt` minimum version and `CMAKE_CXX_STANDARD`, and whether modules or header-only libraries are used.

## Build baseline

```cmake
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
```

Compile with `-Wall -Wextra -Wpedantic` (MSVC `/W4`), plus `-fsanitize=address,undefined` for debug and test builds.

## Conventions

- RAII for all resources: `std::unique_ptr`, `std::shared_ptr` only for genuinely shared ownership, `std::vector`, `std::string`, file and lock wrappers.
- Rule of zero: prefer types that manage resources through members; write special members only when needed (rule of five).
- Pass by `const T&` for read-only non-trivial types, by value with `std::move` for sinks, by pointer/reference for non-owning mutable access.
- Use `std::span` for non-owning contiguous views, `std::string_view` for non-owning strings (careful with lifetimes).
- `constexpr`, `const` on everything that does not change.
- `enum class` instead of plain enums; `nullptr` instead of `NULL`.
- Algorithms from `<algorithm>`/`<ranges>` over hand-written loops when clearer.
- Exceptions for error propagation in application code with RAII safety; `std::expected` or error codes in no-exception contexts; never throw from destructors.
- Concurrency: `std::jthread`/`std::thread`, `std::mutex` with `std::scoped_lock`, avoid detached threads, share state only through protected structures.
- Avoid raw `new`/`delete`, C casts, `#define` constants; use `static_cast`, `constexpr`.
- Headers: include what you use, forward declare where possible, keep templates in headers.

## Pitfalls

| Pitfall | Fix |
|---|---|
| Dangling reference to temporary | Store by value or extend lifetime |
| Iterator invalidation after container modification | Reacquire or restructure loop |
| Slicing derived objects by value | Pass by reference or pointer |
| Implicit `bool` conversions from pointers | Explicit comparisons |
| Copying large objects implicitly | `explicit` constructors, pass by reference |
| `shared_ptr` cycles | `weak_ptr` for back references |
| `std::move` on const objects (no-op) | Remove const from moved source |
| Undefined behavior in signed overflow / OOB | Sanitizers, bounds checks |

## Testing

- Catch2, GoogleTest, or doctest matching the project; one behavior per test; use sanitizer builds.
- Keep deterministic tests; no timing-dependent assertions.

## Verify

- Configure, build, and test with the project's CMake presets or commands.
- Clean compile under `-Wall -Wextra -Wpedantic`; sanitizer tests pass.
- No raw owning pointers or new/delete in added code.
