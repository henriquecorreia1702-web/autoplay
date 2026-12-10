"""Minimal adapter for OpenAI-compatible chat-completions endpoints.

Works with hosted APIs and local servers such as Ollama when they expose the
OpenAI-compatible /v1/chat/completions route.
"""

from __future__ import annotations

import json
import os
import time
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from autoplay.gateway import GenerationRequest, GenerationResult, ModelProfile


class OpenAICompatibleProvider:
    def __init__(self, profile: ModelProfile, timeout_seconds: int = 90) -> None:
        self.profile = profile
        self.timeout_seconds = timeout_seconds

    def generate(self, request: GenerationRequest) -> GenerationResult:
        api_key = (
            os.environ.get(self.profile.api_key_env, "")
            if self.profile.api_key_env
            else ""
        )
        endpoint = self.profile.base_url.rstrip("/") + "/chat/completions"
        payload = {
            "model": self.profile.model,
            "messages": request.messages,
            "temperature": request.temperature,
            "max_tokens": request.max_output_tokens,
        }
        headers = {"Content-Type": "application/json"}
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"
        http_request = Request(
            endpoint,
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        started = time.perf_counter()
        try:
            with urlopen(http_request, timeout=self.timeout_seconds) as response:
                data = json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")[:1000]
            raise RuntimeError(f"Model endpoint returned HTTP {exc.code}: {detail}") from exc
        except (URLError, TimeoutError) as exc:
            raise RuntimeError(f"Could not reach model endpoint: {exc}") from exc

        latency_ms = round((time.perf_counter() - started) * 1000)
        try:
            text = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise RuntimeError("Provider response did not contain a chat message.") from exc
        usage = data.get("usage") or {}
        return GenerationResult(
            provider=self.profile.provider,
            model=data.get("model", self.profile.model),
            text=text or "",
            input_tokens=int(usage.get("prompt_tokens", 0)),
            output_tokens=int(usage.get("completion_tokens", 0)),
            latency_ms=latency_ms,
            estimated_cost=0.0,
            created_at=datetime.now(timezone.utc),
            raw_response_id=data.get("id"),
        )
