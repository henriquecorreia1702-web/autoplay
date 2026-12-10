from datetime import datetime, timezone

import pytest

from autoplay.gateway import (
    GenerationRequest,
    GenerationResult,
    ModelGateway,
    ModelProfile,
)


class FakeProvider:
    def generate(self, request, profile):
        return GenerationResult(
            provider=profile.provider,
            model=profile.model,
            text="A believable character.",
            input_tokens=1000,
            output_tokens=500,
            latency_ms=42,
            estimated_cost=0.0,
            created_at=datetime.now(timezone.utc),
        )


def test_gateway_routes_role_and_calculates_cost():
    profile = ModelProfile(
        provider="fake",
        model="fake-model",
        base_url="https://example.invalid/v1",
        input_cost_per_million=1.0,
        output_cost_per_million=2.0,
    )
    gateway = ModelGateway({"character_creator": profile}, {"fake": FakeProvider()})

    result = gateway.generate(
        GenerationRequest(role="character_creator", messages=[{"role": "user", "content": "Create"}])
    )

    assert result.text == "A believable character."
    assert result.estimated_cost == pytest.approx(0.002)


def test_gateway_can_use_different_models_from_same_provider():
    profiles = {
        "writer": ModelProfile(provider="fake", model="writer-model", base_url="https://example.invalid/v1"),
        "critic": ModelProfile(provider="fake", model="critic-model", base_url="https://example.invalid/v1"),
    }
    gateway = ModelGateway(profiles, {"fake": FakeProvider()})

    writer = gateway.generate(GenerationRequest(role="writer", messages=[]))
    critic = gateway.generate(GenerationRequest(role="critic", messages=[]))

    assert writer.model == "writer-model"
    assert critic.model == "critic-model"


def test_gateway_rejects_unconfigured_role():
    gateway = ModelGateway({}, {})
    with pytest.raises(ValueError, match="No enabled model profile"):
        gateway.generate(GenerationRequest(role="writer", messages=[]))


def test_gateway_rejects_missing_provider():
    profile = ModelProfile(provider="missing", model="x", base_url="https://example.invalid/v1")
    gateway = ModelGateway({"writer": profile}, {})
    with pytest.raises(ValueError, match="Provider is not registered"):
        gateway.generate(GenerationRequest(role="writer", messages=[]))
