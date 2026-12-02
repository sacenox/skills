# Language habits

These habits come from the user's own repos. Follow the repo where it differs.

## Rust

- Use a Cargo workspace with `crates/<name>`, the latest edition, and shared `[workspace.dependencies]`.
- Pin the toolchain in `rust-toolchain.toml` with `profile = "minimal"` and the `rustfmt` and `clippy` components.
- Return `Result<T, String>`, or a small hand-written error type. Don't use `anyhow` or `thiserror`.
- Prefer plain structs and free functions. Use traits and generics only where two implementations exist today.
- For HTTP, use `reqwest` with `default-features = false` and `rustls`. In small blocking tools, use `ureq` and skip `tokio`.
- For SQLite, use `rusqlite` with the `bundled` feature.
- Code tools run in `rquickjs`. TUIs use `ratatui` and `crossterm`. GUIs use Rune, GPUI, or Tauri, and the project decides which.
- Put unit tests inline, in `#[cfg(test)] mod tests` at the bottom of the file.
- The gate is `cargo fmt --all --check`, `cargo clippy --workspace --all-targets -- -D warnings`, and `cargo test --workspace`.
- For the release profile, use `lto = "thin"` and `codegen-units = 1`, or `opt-level = "z"` plus `strip` for size.

## Zig

- Set the minimum version in `build.zig.zon`. Release builds use `-Doptimize=small`.
- Keep dependencies at zero where possible, and vendor the rare one, such as QuickJS-ng.
- Use an arena for each request or turn over a backing allocator. Parsers take the allocator `a` and a `scratch` arena.
- Name functions in camelCase, types in PascalCase, and files in snake_case.
- Make callbacks `{ ctx: *anyopaque, fn }` structs, not vtables.
- Generate tables such as Unicode widths and model catalogs with a Python script in `tools/`.
- Format with `zig fmt`. Some repos also lint with `zlint`.

## Go

- Use the standard library `net/http` with method patterns: `mux.HandleFunc("GET /world", ...)`.
- Use `modernc.org/sqlite` through `database/sql`. Keep the schema in one constant, write SQL by hand, and use no ORM.
- Name domain packages for the domain (`sim`, `match`, `world`), and put private code under `internal/`.
- Return early on every error. Map the HTTP status code to the cause.
- Gate dev-only code behind a build tag. `make check` proves that the production binary doesn't contain it.
- Write tests in sibling `_test.go` files, one for each feature file.
- Keep a `Makefile` with `build`, `serve`, `dev`, `check`, and `test` targets.

## TypeScript

- Use a strict `tsconfig`: `strict`, `verbatimModuleSyntax`, `erasableSyntaxOnly`, and `.ts` extensions in imports.
- For frontends, use Vite and Tailwind. React is optional. Plain TypeScript is fine for a small UI.
- No state library and no router until the app proves it needs one.
- TUIs have no framework: raw terminal handling, a hand-written editor, and incremental repaint.
- Use `oxlint` and `oxfmt` where the repo has a lint step, and `tsc --noEmit` as the type gate.
- Always prefer typescript over javascript.

## C

- Use `-std=gnu11` and `-Wall -Wextra -Wshadow -Wstrict-prototypes -Wmissing-prototypes`.
- Pull libraries in through `pkg-config`. Vendor only what has no distro package.
- Generate source files, such as catalogs and queries, from Python scripts in `tools/`.

## Scripts and tooling

- Use Python for verification and generators, and bash for glue. Put them in `scripts/` or `tools/`.
- Run Python tools with `uv` where a project uses it.
- Make a verification script print each check it runs, and exit 1 on a failed check.

## Godot

- Use typed GDScript, with an explicit type where inference fails, for example on `load(...)`.
- Keep cross-scene state in one autoload.
- `--headless` uses the dummy renderer, so screenshots need a real display.
