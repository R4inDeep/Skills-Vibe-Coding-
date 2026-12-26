# slopponytail eval

Use this checklist to verify a slopponytail pass. It applies to code reviews, prose edits, and self-review before delivery.

## Code: ponytail side

- [ ] The change is the smallest complete solution to the stated request.
- [ ] Existing helpers, components, and types were reused where possible.
- [ ] No new dependency was added for something the stdlib, platform, or an installed package already does.
- [ ] No speculative abstraction, unused option, or dead code.
- [ ] Validation and auth checks exist at every trust boundary.
- [ ] Error handling covers paths that can actually fail.
- [ ] Accessibility requirements are intact (labels, focus, keyboard, contrast, reduced motion).
- [ ] Security checks: parameterized queries, escaped output, no secrets in code, safe paths and redirects.
- [ ] Deliberate limits are marked `shortcut: <limit>, <trigger>`.
- [ ] Tests cover the new behavior and its failure path.
- [ ] Formatter, linter, typecheck, and tests were actually run; results reported.

## Writing: no-slop side

- [ ] No banned word remains (delve, leverage, utilize, foster, robust, seamless, streamline, empower, facilitate, game changer, paradigm shift, tapestry, realm, elevate, embark, harness, unlock, ever-evolving, and the rest in `no-ai-slop.md`).
- [ ] No binary contrast ("not just X, it's Y").
- [ ] No throat-clearing opener or faux-insight setup.
- [ ] No "Here's why:" or "And the best part?" colon reveal.
- [ ] No weasel attribution without a named source.
- [ ] No negative listing, dramatic fragmentation, or fake-profound kicker.
- [ ] No summary-recap ending.
- [ ] No rhetorical question used only to set up the next sentence.
- [ ] Paragraph and sentence rhythm varies; no run of identical shapes.
- [ ] Formatting earns its place; no emoji anywhere.
- [ ] Em dashes used sparingly.
- [ ] Every generic claim passes the portability test or is replaced with a concrete detail.
- [ ] Author's voice, facts, caveats, and identifiers preserved.
- [ ] Minimum effective edit: clean sentences untouched.

## Combined delivery check

- [ ] Findings appear in What this is / Problem / Fix / If we skip it / Priority format.
- [ ] No invented findings; "no issues found" is acceptable with a list of what was checked.
- [ ] No unicode emoji in the report or the deliverable.
- [ ] No AI watermark or agent branding in any output.
- [ ] No git commit or push was run.
- [ ] Reply is plain, active voice, no filler, no closing recap.
