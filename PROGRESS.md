# Milestone tracker

| Milestone | Current state |
|---|---|
| Phase | Phase 1 — Data Engineering |
| Week | Week 1 |
| Task | Repository initialization |
| Checkpoint | Day 1 complete |

## Completed and verified

- [x] Initialized Git and checked the repository layout and tracked file list.
- [x] Verified the four docstring-only modules, empty router and header-only metadata file.
- [x] Added the setup guide, proposed roadmap, experimental protocol and source register.
- [x] Synchronized the Python 3.12.10 environment from the lock and checked package compatibility.
- [x] Imported all six runtime dependencies and both development tools.
- [x] Checked the metadata header and YAML structure with pytest (2 passed).
- [x] Ran Ruff lint and formatting checks.
- [x] Confirmed Git exclusions for source documents, secrets, logs and the virtual environment.
- [x] Verified private GitHub repository access and confirmed the remote was empty before the initial import.

## GitHub integration

The shared repository is [hasan-turhan/industrialdoc-rag](https://github.com/hasan-turhan/industrialdoc-rag)
on GitHub. The local remote name is `origin` and the shared branch is `main`.
The initial import preserves the experimental protocol and includes only
the header of the corpus inventory. See [AGENTS.md](AGENTS.md) for the
two-person review process and reproducibility checks.

## Pending

- [ ] Review candidate SDS sources and record access and redistribution terms.
- [ ] Define metadata field types and validation criteria before implementing collection.
- [ ] Resolve the open design choices in the [experimental protocol](docs/experimental_protocol.md) before experiments.

## Technical decisions

- Limit the project to Python 3.12 and use uv with a local virtual environment.
- Keep PyMuPDF below 2 to avoid the additional layout and inference dependencies observed with 2.2.
- Track corpus metadata and exclude PDFs, including mixed-case extensions.
- Keep the router empty until development. Freeze it before test evaluation.

## Known issues and blockers

No environment blocker remains. Source approval is pending. The source register
contains a blank template, so no automated retrieval is authorized by this record.
