# Architecture — Phase 1 Foundation

## Principles

1. **Canon is data, not just conversation history.** Approved facts are stored as structured records.
2. **Agents are roles, not necessarily separate models.** A role can be implemented by any configured provider/model.
3. **Independent evaluation.** The writer must not be the sole judge of its own work.
4. **Bounded autonomy.** Every workflow has retry, revision, time, and cost limits.
5. **Provider neutrality.** Application code depends on an internal model interface, not a vendor SDK.
6. **Reproducibility.** Persist prompt/template version, model identifier, parameters, input artifact IDs, output, and evaluation.
7. **Human-readable artifacts.** Markdown/JSON exports remain usable without the application.

## Logical components

- **Orchestrator:** runs the workflow state machine, retries transient failures, and resumes interrupted jobs.
- **Model Gateway:** provider-neutral interface for text generation; later supports image/video/audio capabilities.
- **Creative department:** concept generation, world/story bible, character dossiers, and arc planning.
- **Writing department:** chapter planning and manuscript drafting.
- **Editorial department:** independent critique, revision planning, proofreading, and continuity checks.
- **Canon store:** approved characters, facts, events, timeline, relationships, locations, and open threads.
- **Evaluation/benchmark:** rubric scores, blind tests, human review, and experiment comparisons.
- **Artifact store:** manuscript versions, prompts, reports, and future visual assets.

## Initial implementation boundary

The first code increment establishes schemas, configuration, and tests. It deliberately does not lock the project into Temporal, LangGraph, CrewAI, or a specific model vendor. We should select orchestration after measuring the first end-to-end prototype and its recovery requirements.

## Suggested technology direction

- Python 3.11+
- Pydantic v2 for contracts and validation
- PostgreSQL for durable structured state when persistence is introduced
- Object storage for larger assets
- An OpenAI-compatible HTTP adapter or vendor-specific adapters behind the Model Gateway
- Pytest for automated tests
- Git for code, prompt templates, and human-readable story artifacts

The local prototype may initially use JSON/Markdown files and a lightweight runner. PostgreSQL and a durable workflow engine should be introduced when the workflow needs concurrent jobs, recovery, or multiple projects.

## Core workflow state

`proposed -> planned -> drafting -> critique -> revision -> continuity_check -> approved`

Failure states:
- `needs_human_review`: retry/budget limit reached or unresolved critical issue.
- `rejected`: artifact fails a hard quality gate.
- `failed`: technical failure after retry policy.

Only an `approved` artifact can update canonical story state.

## Data flow

1. A project brief creates a project.
2. The creative director creates candidate concepts.
3. A selected concept produces a versioned story bible and character dossiers.
4. Chapter briefs reference canon IDs and required beats.
5. Drafts reference exact input artifact versions.
6. Critiques refer to passages or issues, not vague global judgments.
7. A revision plan addresses accepted issues.
8. Continuity validation compares the candidate against canon and timeline.
9. Approval writes a new immutable artifact version and explicit canon updates.

## Future multimedia compatibility

Character and location records should eventually support stable IDs and versioned visual references (model sheets, expression sheets, wardrobe, props, and environment references). Phase 1 stores descriptive visual briefs only; image generation is not part of the first benchmark.
