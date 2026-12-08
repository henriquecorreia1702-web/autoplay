# Autoplay

Autoplay is a model-agnostic autonomous creative production studio.

The first milestone focuses on an ordinary contemporary psychological drama: the system must create distinct, believable characters and an emotionally engaging story without relying on fantasy or extraordinary premises.

## Phase 1 — Literary studio

- Autonomous creative development, writing, critique, revision, and continuity checks.
- Structured character dossiers and versioned story canon.
- Independent narrative evaluation and reproducible benchmarks.
- Bounded retries, revision cycles, and API spending.
- Exportable manuscripts and structured data for future manga/anime adaptations.

## Repository map

```text
docs/                 Product requirements, architecture, benchmark
src/autoplay/         Python package and shared contracts
tests/                Automated tests
```

## Getting started

Requires Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
python -m pip install -e ".[dev]"
pytest
```

Copy `.env.example` to `.env` when local configuration is needed. Never commit API keys or other secrets.

## Current status

The `phase1/foundation` branch contains the initial product requirements, architecture, benchmark specification, Python package metadata, and Pydantic contracts for character dossiers, scene briefs, and evaluation reports.

No model provider or paid API is called by the foundation increment. Provider adapters and the first end-to-end agent workflow are subsequent milestones.

## Project documents

- [Product requirements](docs/PRD.md)
- [Architecture](docs/architecture.md)
- [Narrative and character benchmark](docs/benchmark.md)
