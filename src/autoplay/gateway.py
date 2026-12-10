"""Provider-neutral text generation gateway and experiment telemetry."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Protocol


@dataclass(frozen=True)
class ModelProfile:
    """A configured model endpoint; secrets are supplied separately at runtime."""

    provider: str
    model: str
    base_url: str
    api_key_env: str | None = None
    input_cost_per_million: float = 0.0
    output_cost_per_million: float = 0.0
    enabled: bool = True


@dataclass(frozen=True)
class GenerationRequest:
    role: str
    messages: list[dict[str, str]]
    temperature: float = 0.7
    max_output_tokens: int = 2000
    metadata: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class GenerationResult:
    provider: str
    model: str
    text: str
    input_tokens: int
    output_tokens: int
    latency_ms: int
    estimated_cost: float
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    raw_response_id: str | None = None


class TextProvider(Protocol):
    def generate(
        self, request: GenerationRequest, profile: ModelProfile
    ) -> GenerationResult:
        """Generate text using the supplied role-specific model profile."""


class ModelGateway:
    """Routes agent roles to configured providers without vendor coupling."""

    def __init__(
        self,
        profiles: dict[str, ModelProfile],
        providers: dict[str, TextProvider],
    ) -> None:
        self._profiles = profiles
        self._providers = providers

    def generate(self, request: GenerationRequest) -> GenerationResult:
        profile = self._profiles.get(request.role)
        if profile is None or not profile.enabled:
            raise ValueError(f"No enabled model profile configured for role: {request.role}")
        provider = self._providers.get(profile.provider)
        if provider is None:
            raise ValueError(f"Provider is not registered: {profile.provider}")
        result = provider.generate(request, profile)
        cost = (
            result.input_tokens * profile.input_cost_per_million
            + result.output_tokens * profile.output_cost_per_million
        ) / 1_000_000
        return GenerationResult(
            provider=result.provider,
            model=result.model,
            text=result.text,
            input_tokens=result.input_tokens,
            output_tokens=result.output_tokens,
            latency_ms=result.latency_ms,
            estimated_cost=cost,
            created_at=result.created_at,
            raw_response_id=result.raw_response_id,
        )
