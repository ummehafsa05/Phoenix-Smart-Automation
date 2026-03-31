# Phoenix Smart Automation

Phoenix Smart Automation is a production-grade Python monorepo for core orchestration,
intelligence services, shared utilities, and infrastructure tooling.

## Workspace Layout

- `phoenix-core/` Core orchestration services
- `phoenix-intelligence/` Intelligence and decisioning services
- `shared/` Shared utilities and common types
- `infra/` Infrastructure tooling and deployment helpers

## Tooling

- Workspace management via Hatch
- Linting with Ruff
- Type checking with mypy
- Tests with pytest

## Requirements

- Python 3.10+

## Quick Start

Install packages in editable mode (shared first):

```bash
pip install -e shared
pip install -e phoenix-core
pip install -e phoenix-intelligence
```

## CLI Usage

```bash
phoenix --help
phoenix init my-project
phoenix generate "Login flow"
phoenix run default
```

## API Usage

Start the FastAPI server:

```bash
uvicorn phoenix_intelligence.app.main:app --reload
```

Health endpoint:

```bash
curl http://localhost:8000/health
```

## Tests

```bash
pytest
```

## Lint and Type Check

```bash
ruff check .
ruff format .
mypy .
```

## Architecture Rules

- `phoenix-core` must never import `phoenix-intelligence`
- `phoenix-intelligence` must never import `phoenix-core`
- `shared` is allowed in both
