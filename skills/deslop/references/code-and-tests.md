# Code and Tests

Inspect the actual diff (`git diff main...HEAD` or the target base) before editing. Judge every added line by whether it earns its maintenance cost.

## Logic and Error Handling

- Remove redundant `try/catch`, null checks, and defensive branches on trusted internal paths where callers or types already guarantee the invariant.
- Delete swallowed exceptions (empty `catch`, log-and-continue, silent fallback defaults) that hide real failures to keep the happy path moving.
- Replace "make the compiler quiet" escapes (`as any`, unchecked casts, broad lint suppressions) with proper types or real fixes.
- Remove workarounds and hidden fallbacks for third-party bugs or foreign app configs. Fix the owning repo or file a concise issue instead of carrying hacks.
- Search the diff for leftover stubs, hardcoded mock returns, `TODO` placeholders, and leaked test tokens or credentials.

## Structure and Scope

- Inline single-use wrappers, premature traits or factories, and helper layers that exist only to wrap one call site.
- Check the repo for an existing helper before keeping a newly duplicated utility. Avoid dumping code into `utils`, `helpers`, `common`, or `misc`.
- Revert collateral edits outside the task scope (unasked refactors, reformatting untouched files, cleaning pre-existing unrelated code). Clean up only dead code and orphans created by this change.
- Drop compatibility shims, feature flags for old paths, and backup code unless explicitly requested.

## Comments

- In xonecas's own repositories, delete all comments in code, scripts, Makefiles, and configs except required executable or compiler directives (such as shebangs or `//go:embed`). Put rationale in commit messages, PR descriptions, or `docs/`.
- In third-party repositories, follow their comment policy and strip obvious narration comments that restate the next line of code.

## Dependencies

- Verify every newly added package or CLI dependency against its real registry and confirm it is necessary rather than a hallucinated name ("slopsquatting") or something the standard library already handles.

## Tests

- Cut assertion-free theater (tests that only check "does not throw", `toBeDefined()`, or snapshot trivia without verifying behavior).
- Replace mock-heavy tests that only assert mock wiring with tests that exercise the real contract or bug.
- Confirm every bug-fix test fails when the fix is undone and passes with it applied.
- Include negative paths (invalid input, boundary cases, failure states) where the code handles them, not only the happy path.
