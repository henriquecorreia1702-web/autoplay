"""Initial story and evaluation contracts.

These schemas are intentionally provider- and database-independent. They define
the data exchanged by the first creative and editorial agents.
"""

from __future__ import annotations

from enum import StrEnum
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class RelationshipState(StrictModel):
    other_character_id: str = Field(min_length=1)
    relationship_label: str = Field(min_length=1)
    trust: int = Field(ge=0, le=100)
    intimacy: int = Field(ge=0, le=100)
    tension: int = Field(ge=0, le=100)
    current_dynamic: str = Field(min_length=1)
    evidence_event_ids: list[str] = Field(default_factory=list)


class CharacterState(StrictModel):
    chapter_id: str = Field(min_length=1)
    emotional_state: str = Field(min_length=1)
    immediate_goal: str = Field(min_length=1)
    current_concerns: list[str] = Field(default_factory=list)
    known_facts: list[str] = Field(default_factory=list)


class CharacterDossier(StrictModel):
    character_id: str = Field(pattern=r"^CHAR-[A-Z0-9-]+$")
    name: str = Field(min_length=1)
    age: int = Field(ge=18, le=120)
    background: str = Field(min_length=1)
    observable_traits: list[str] = Field(min_length=2)
    voice_markers: list[str] = Field(min_length=1)
    conscious_goal: str = Field(min_length=1)
    emotional_need: str = Field(min_length=1)
    central_fear: str = Field(min_length=1)
    internal_contradiction: str = Field(min_length=1)
    coping_strategies: list[str] = Field(default_factory=list)
    values_and_boundaries: list[str] = Field(min_length=1)
    relationships: list[RelationshipState] = Field(default_factory=list)
    current_state: CharacterState | None = None
    visual_brief: str | None = None
    supporting_evidence: list[str] = Field(default_factory=list)


class SceneBrief(StrictModel):
    scene_id: str = Field(pattern=r"^SCENE-[A-Z0-9-]+$")
    chapter_id: str = Field(min_length=1)
    pov_character_id: str = Field(min_length=1)
    location_id: str = Field(min_length=1)
    participating_character_ids: list[str] = Field(min_length=1)
    scene_goal: str = Field(min_length=1)
    emotional_tension: str = Field(min_length=1)
    required_beats: list[str] = Field(default_factory=list)
    canon_facts: list[str] = Field(default_factory=list)
    desired_outcome: str = Field(min_length=1)
    forbidden_shortcuts: list[str] = Field(default_factory=list)


class EvaluationDimension(StrEnum):
    NARRATIVE_COHERENCE = "narrative_coherence"
    CHARACTER_DEPTH = "character_depth"
    EMOTIONAL_CREDIBILITY = "emotional_credibility"
    RELATIONSHIP_DEVELOPMENT = "relationship_development"
    DIALOGUE = "dialogue"
    PACING = "pacing"
    PROSE = "prose"
    ORIGINALITY = "originality"


Score = Annotated[int, Field(ge=0, le=100)]


class EvaluationFinding(StrictModel):
    dimension: EvaluationDimension
    severity: str = Field(pattern=r"^(info|minor|major|critical)$")
    observation: str = Field(min_length=1)
    evidence_quote: str | None = None
    suggested_action: str = Field(min_length=1)


class EvaluationReport(StrictModel):
    artifact_id: str = Field(min_length=1)
    evaluator_id: str = Field(min_length=1)
    rubric_version: str = Field(min_length=1)
    scores: dict[EvaluationDimension, Score]
    findings: list[EvaluationFinding] = Field(default_factory=list)
    hard_gate_passed: bool
    summary: str = Field(min_length=1)

    @property
    def weighted_score(self) -> float:
        """Return the benchmark's weighted score when all dimensions are present."""
        weights = {
            EvaluationDimension.NARRATIVE_COHERENCE: 15,
            EvaluationDimension.CHARACTER_DEPTH: 20,
            EvaluationDimension.EMOTIONAL_CREDIBILITY: 15,
            EvaluationDimension.RELATIONSHIP_DEVELOPMENT: 15,
            EvaluationDimension.DIALOGUE: 10,
            EvaluationDimension.PACING: 10,
            EvaluationDimension.PROSE: 10,
            EvaluationDimension.ORIGINALITY: 5,
        }
        if set(self.scores) != set(weights):
            raise ValueError("All rubric dimensions must be scored exactly once.")
        return sum(self.scores[key] * weight for key, weight in weights.items()) / 100
