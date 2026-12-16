# IndustrialDoc-RAG

IndustrialDoc-RAG studies retrieval and grounded question answering over
industrial Safety Data Sheets (SDS). Does keeping sections intact improve
retrieval over fixed-size chunks? Does directing a question to a specific
section improve the answer?

The [experimental protocol](docs/experimental_protocol.md) defines four
controlled comparisons using the same hybrid retrieval approach.

**Week 1, Day 1 · Phase 1 — Data Engineering**

The repository contains the development environment, research protocol and
empty corpus templates. The collection modules contain docstrings only.
No SDS files have been collected and no experiments have run.
See [PROGRESS.md](PROGRESS.md) for verification and pending work.

## Set up a local checkout

With Git and uv installed, run these commands from the repository root.
The project requires Python 3.12. The first sync creates a local `.venv`
and installs the locked runtime and development packages.

```sh
uv sync --locked --python 3.12
uv run --locked python --version
uv run --locked python -c "from pathlib import Path; [Path(p).mkdir(parents=True, exist_ok=True) for p in ('data/raw', 'data/rejected', 'logs')]"
uv run --locked ruff check .
uv run --locked pytest -q
```

Git omits the three local directories created above. The commands are safe
to repeat. Keep `pyproject.toml` and `uv.lock` together when changing dependencies.

The runtime stack includes Requests for HTTP access, PyMuPDF for PDF access,
pandas for tabular metadata, Pydantic for schemas, PyYAML for configuration
and tqdm for progress reporting. pytest and Ruff provide tests and linting.

## Repository layout

| Path | Purpose |
|---|---|
| `configs/section_router_rules.yaml` | Empty list reserved for deterministic routing rules |
| `data/metadata.csv` | Versioned corpus inventory, initially header only |
| `data/raw/`, `data/rejected/` | Local source documents and rejected files |
| `docs/experimental_protocol.md` | Study design and scoring criteria |
| `docs/data_sources.md` | Source review and permissions template |
| `src/collect/` | Collection, validation and schema module placeholders |
| `logs/` | Local run logs |
| `tests/` | Checks for the metadata header and YAML structure |
| `pyproject.toml`, `uv.lock` | Python requirements and locked dependencies |
| `.gitignore` | Local data, environment and cache exclusions |
| `PROGRESS.md` | Milestones, decisions and blockers |

## Data governance

Public access to an SDS does not establish permission to automate retrieval
or redistribute the file. Document both permissions separately in the
[source register](docs/data_sources.md) before collection. Keep raw and
rejected PDFs out of Git. Use the metadata CSV for provenance, checksums
and validation outcomes. Exclude credentials and private access tokens
from recorded URLs.

## Proposed 12-week roadmap

| Weeks | Planned work |
|---|---|
| 1–2 | Set up the environment, review permissions and plan corpus collection. |
| 3–4 | Collect approved SDS documents, validate files and review metadata. |
| 5–6 | Prepare section boundaries, chunk variants and development/test questions. |
| 7–8 | Build hybrid retrieval and compare B0 and S0 on development data. |
| 9–10 | Develop the router, prepare the oracle comparison and freeze the protocol. |
| 11–12 | Evaluate on held-out questions, analyze errors and report reproducible results. |
