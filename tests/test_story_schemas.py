import pytest
from pydantic import ValidationError

from autoplay.schemas.story import (
    CharacterDossier,
    EvaluationDimension,
    EvaluationReport,
)


def test_character_dossier_requires_psychological_dimensions():
    character = CharacterDossier(
        character_id="CHAR-ANA-01",
        name="Ana",
        age=27,
        background="Works at a neighborhood bookstore.",
        observable_traits=["Observant", "Avoids confrontation"],
        voice_markers=["Uses precise language", "Changes subject when embarrassed"],
        conscious_goal="Keep her life predictable.",
        emotional_need="Learn to trust other people.",
        central_fear="Being emotionally dependent.",
        internal_contradiction="Values honesty but hides her own disappointment.",
        values_and_boundaries=["Will not tolerate humiliation"],
    )

    assert character.name == "Ana"
    assert character.relationships == []


def test_character_id_must_be_stable_and_machine_readable():
    with pytest.raises(ValidationError):
        CharacterDossier(
            character_id="Ana",
            name="Ana",
            age=27,
            background="Background",
            observable_traits=["A", "B"],
            voice_markers=["Marker"],
            conscious_goal="Goal",
            emotional_need="Need",
            central_fear="Fear",
            internal_contradiction="Contradiction",
            values_and_boundaries=["Boundary"],
        )


def test_weighted_score_uses_all_rubric_dimensions():
    scores = {dimension: 80 for dimension in EvaluationDimension}
    report = EvaluationReport(
        artifact_id="CH-001-V1",
        evaluator_id="critic-independent",
        rubric_version="pilot-001",
        scores=scores,
        hard_gate_passed=True,
        summary="Consistent sample report.",
    )

    assert report.weighted_score == pytest.approx(80.0)


def test_weighted_score_rejects_incomplete_rubric():
    report = EvaluationReport(
        artifact_id="CH-001-V1",
        evaluator_id="critic-independent",
        rubric_version="pilot-001",
        scores={EvaluationDimension.CHARACTER_DEPTH: 80},
        hard_gate_passed=True,
        summary="Incomplete report.",
    )

    with pytest.raises(ValueError):
        _ = report.weighted_score


def test_evaluation_scores_must_be_between_zero_and_one_hundred():
    scores = {dimension: 80 for dimension in EvaluationDimension}
    scores[EvaluationDimension.CHARACTER_DEPTH] = 101

    with pytest.raises(ValidationError):
        EvaluationReport(
            artifact_id="CH-001-V1",
            evaluator_id="critic-independent",
            rubric_version="pilot-001",
            scores=scores,
            hard_gate_passed=True,
            summary="Invalid score.",
        )
