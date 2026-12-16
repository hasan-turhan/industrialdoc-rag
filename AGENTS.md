# Working together on IndustrialDoc-RAG

## Ownership and review

- Agree on the current task in `PROGRESS.md` before starting. One researcher
  owns the change and the other reviews it. Rotate roles between tasks.
- Start a short-lived branch from the latest `main`. Coordinate edits to
  shared files and preserve your teammate's local and committed work.
- After the initial import, use a pull request for each focused change.
  Describe its purpose, affected research assumptions, checks run and open
  questions. The other researcher reviews the diff and approves before merge.
- Never force-push shared history. Resolve conflicting edits together.

## Research integrity

- Treat `docs/experimental_protocol.md` as frozen. Propose any amendment
  separately, document its rationale and impact on comparability, and obtain
  both researchers' agreement before changing the protocol.
- Keep test questions, labels and results out of development and tuning.
  Preserve frozen routing rules for each evaluation.
- For future runs, record the commit, corpus and split identifiers, settings,
  random seeds where applicable, commands and measured results. Distinguish
  planned runs from completed ones. Never invent data or results.

## Data and credentials

- Record access and redistribution terms in `docs/data_sources.md` before
  collecting documents. Keep raw and rejected SDS files, PDFs, restricted
  content, logs, environments and credentials out of Git and pull requests.
- Review metadata for sensitive URLs and tokens. Use a credential manager
  for GitHub access. Never share credentials in chat or commit messages.

## Before review

Use Python 3.12 and uv from the repository root. Keep dependency changes
intentional and review `pyproject.toml` and `uv.lock` together.

```sh
uv sync --locked
uv run --locked pytest -q
uv run --locked ruff check .
uv run --locked ruff format --check .
```

Stage only the intended paths. Inspect `git diff --cached` and run
`git diff --cached --check`. Update `PROGRESS.md` with verified outcomes,
remaining blockers and the next task so the other researcher can reproduce
the work. Report any skipped or failing checks.
