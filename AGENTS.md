# Repository audience

The repository is machine-facing. The Markdown corpus, YAML frontmatter, citation keys, bibliography, build outputs and validation rules are designed to be retrieved, parsed, checked and reused by software agents and language models.

The exception is the static site under `docs/`, published with GitHub Pages at <https://avvohacker.github.io/telecom-scope3-transition/>. Its pages are written for human readers: prose, navigation, typography and readability take priority there.

When editing:

- Keep the corpus structured, cited and machine-parseable.
- Keep `docs/` readable and visually clear for people.
- Do not add human-oriented narrative to the corpus or machine-oriented boilerplate to the site.

## Test contract

The Python and Node suites are part of the change contract. A test is a guard, not a demonstration. Keep every default test:

- **Offline.** No network access, package installs, downloads, APIs or external services. Use committed fixtures.
- **Deterministic.** No randomness, wall-clock dependence, sleeps or ordering assumptions. Fix seeds and inject dates where they matter.
- **Fast.** Each test finishes well under one second; the full suites finish in seconds. Do not put browser startup, a server, a database or a full build in a unit test.
- **Pure by default.** Keep logic in functions that take their inputs and return a value. Inject file-system, process, clock and network access so a test can pass a fixture, a temporary directory or a stub.
- **Layered.** Unit and contract tests run on every push and pull request. Integration tests that need a server, browser, database or external binary live in a separate, explicitly named suite and are not part of `test-python` or `test-node`.
- **Readable on failure.** Assert behaviour, not an implementation detail, and make the failure message name the file, value or pattern that broke.

The recursive Node test discovery is itself covered by `tests/test_node_test_discovery.js`: it fails if the `test-node` workflow step stops using a quoted recursive glob or stops matching files in `tests/` subdirectories.
