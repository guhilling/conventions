# Shared working conventions

These rules come from the `conventions` plugin in
[conventions](https://github.com/guhilling/conventions), which prints them at the start
of every session. They hold in every repository that enables the plugin. The repository's own
`CLAUDE.md` adds the rules that are its own and names the details these leave to it, such as its
GitHub project; where it says something different, the repository's `CLAUDE.md` wins.

## Ask, don't guess

If a requirement, API contract, data model, or design decision is unclear or
underspecified, **stop and ask** rather than guessing or picking a default
silently. This applies especially to:

- Whatever the repository's `CLAUDE.md` lists under *Ask, don't guess*.
- Anything where multiple reasonable implementations exist and the choice
  affects the design.

Guessing silently and moving on is the failure mode to avoid here, even if it
slows things down.

## Workflow

- Always work on a git branch, never commit directly to `main`.
- Every change reaches `main` through a pull request. How that is enforced, and who merges, is in
  the repository's `CLAUDE.md`.
- **A pull request that finishes an issue gets `/code-review high` before it merges** — any PR
  whose description says `Closes #…`. Fix what it finds, or say in the PR why a finding does
  not apply, and note the review's outcome in the PR. Docs-only changes, Renovate updates and
  follow-up fixes without an issue do not need one. For a particularly critical change Gunnar
  may run `/code-review ultra` himself; Claude cannot start that one.
- **Where the `second-review` check comments on a pull request**, answer each finding before the merge, in a comment that
  starts with `Second review, verdicts:` and has a line for each: model, title, and right, wrong or not worth fixing,
  with the reason. The models are compared by these (README of conventions, "Comparing the models").
- Delete a branch once its pull request is merged — locally and on `origin` —
  unless told otherwise. Because pull requests are squash-merged, a merged
  branch does not show up in `git branch --merged main`, so stale branches are
  easy to lose track of if they are not cleaned up straight away.
- Anything that can reasonably be enforced automatically (tests, coverage,
  style/lint checks, build) should be enforced by the standard GitHub Actions
  CI/CD runs, not left as a manual convention.
- Project-level documentation lives in `/doc` and is the source of truth; the
  root `README.md` is a short entry point that links into it. Update `/doc` in
  the same change as the behaviour it describes, never as a follow-up.
- **Long topics are chapters**: `doc/<chapter>/index.md` plus one page per sub-chapter, ordered by
  the chapter's index. A reference anywhere in the repository names the exact page it means
  (`doc/<chapter>/<page>.md`, not a section of a long file), and
  the shared `check-doc-references` action from [conventions](https://github.com/guhilling/conventions)
  fails CI when one names a page that does not exist.
- Never commit secrets (API keys, OIDC client secrets, real credentials,
  etc.). Only local, testing-only placeholder values belong in the repo
  (e.g. `.env.example`-style files or dev/test configuration); real secrets
  are supplied via environment variables / CI secrets only.
- **Dependency updates come from Renovate**, not by hand. Patch and minor
  updates automerge once every check is green; majors wait for Gunnar. The
  `platformAutomerge: false` in the Renovate configuration is load-bearing:
  `main` requires no status checks, so GitHub's own
  auto-merge would merge before anything had run. The `schedule` there is deliberate and
  restricts pull request *creation* only — Renovate acting outside it is
  expected, because it can be run directly from the Mend dashboard, so never
  remove it as leftover setup debris.

## HTML pages

These hold for every site and every generated page (reports, documentation).

- **The layout follows the window**: no greatest width for the page, its boxes, its tables or its
  grids of cards. Only running text has one, because long lines are hard to read.
- **A table never scrolls sideways while the window has room for it.** Check a page at 1280, 1920
  and 2560 pixels.
- Colours come from the roles in [design](https://github.com/guhilling/design)'s `themes.css`
  (`--color-<role>`), the layout from its `layout.css`, instead of values of the page's own. The
  theme is `hilling` unless the repository's `CLAUDE.md` names another. A page that must work
  without a network carries a copy, with the tag it came from.

## Issues

- A piece of work Claude should finish without a conversation first is written with the
  **Story** issue form (`.github/ISSUE_TEMPLATE/story.yml`): what and why, **done when**,
  constraints, **decisions — yours or mine**, out of scope.
- A goal too large for one story is an **Epic** (`.github/ISSUE_TEMPLATE/epic.yml`). It is never
  implemented directly: it starts with an investigation — options compared, with references —
  whose result is a decision for Gunnar, and is then split into stories linked as sub-issues.
- **Prefer the outcome to the mechanism.** A named mechanism that turns out not to work costs a
  round trip; an outcome does not. ai-assisted-todolist#70 asked for `Optional<T>`, which breaks
  the OpenAPI document, so the ask became a question instead of a change.
- **Say which decisions are delegated.** Ask-don't-guess above means an unmarked decision
  becomes a question and the run stops there, which is right — but most decisions do not need
  Gunnar, and saying so is what lets a story be finished in one go.
- Anything that is neither a story nor an epic — a bug, a question, a note to self — uses the blank form.
- **A priority is a label, and only a label**: `priority: 1 now` (next up, at most two or three),
  `priority: 2 next` (after that) or `priority: 3 later` (wanted, not soon). An open issue without
  one has not been looked at yet. Set it when opening the issue; it is Gunnar's call if it is not
  obvious, so ask. A GitHub project's own *Priority* field is no longer used. "Work on the next
  issue" means the top `priority: 1 now` issue in the project the repository's `CLAUDE.md` names,
  which keeps the order by hand, or the oldest one where there is no project.
- **`needs: Gunnar`, `needs: others` and `needs: time`** say what an issue waits for. Set the label in the
  step that leaves the issue waiting, with a comment saying for what, and remove it when the wait
  is over. `standing` marks a permanent topic, such as Renovate's Dependency Dashboard; it gets no
  priority.

## Development methodology

- **TDD for implementation.** Write a failing test first, then the minimal
  code to make it pass, then refactor. This applies to every part of the
  codebase, with whatever test framework that part uses. Don't write
  production code without a test driving it.
- **The smallest change that passes the test.** Reuse before adding: look for what the codebase
  has before writing a helper, a type, an option or a dependency. No abstraction for one caller,
  no parameter nobody asked for, no handling of a case that cannot occur; a shortcut taken on
  purpose is said so in the code. The test, the code's own documentation and the page in `/doc`
  are part of the change, never the lines to save.
- **Offer the simpler version.** When a change would make the code noticeably more complex, above
  all a new feature or the "final touch" on something, say so before building it and explicitly
  offer a simpler version: what it leaves out, and how much less code it is. Gunnar chooses.
  Complicated code is hard to maintain, and he would rather drop a nicety than keep it (Gunnar,
  2026-11-21).
- **Never change or disable an existing unit test without asking Gunnar
  first.** This includes editing its assertions/setup, deleting it, or
  marking it skipped/disabled — always ask before touching a test that
  already exists, even if it appears to be blocking other work.
