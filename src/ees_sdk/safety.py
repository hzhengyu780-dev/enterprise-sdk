"""Reusable interaction limits without orchestration policy."""

from __future__ import annotations

import time
from dataclasses import dataclass, field


class SafetyLimitExceeded(RuntimeError):
    """Raised when governed interaction limits require a stop."""


@dataclass(frozen=True)
class SafetyLimits:
    max_steps: int
    max_retries: int
    max_duration_seconds: float
    max_cost_units: float
    max_no_progress_steps: int = 2

    def __post_init__(self) -> None:
        if self.max_steps < 1 or self.max_retries < 0:
            raise ValueError("Invalid step or retry limits")
        if self.max_duration_seconds <= 0 or self.max_cost_units < 0:
            raise ValueError("Invalid duration or cost limits")
        if self.max_no_progress_steps < 1:
            raise ValueError("Invalid progress window")


@dataclass
class InteractionGuard:
    limits: SafetyLimits
    started_at: float = field(default_factory=time.monotonic)
    steps: int = 0
    retries: int = 0
    cost_units: float = 0.0
    no_progress_steps: int = 0
    seen_without_progress: set[str] = field(default_factory=set)

    def record_step(self, duplicate_key: str, *, progress: bool, cost_units: float = 0.0) -> None:
        self.steps += 1
        self.cost_units += cost_units
        if self.steps > self.limits.max_steps:
            raise SafetyLimitExceeded("Maximum step count reached")
        if time.monotonic() - self.started_at > self.limits.max_duration_seconds:
            raise SafetyLimitExceeded("Maximum duration reached")
        if self.cost_units > self.limits.max_cost_units:
            raise SafetyLimitExceeded("Maximum cost reached")

        if progress:
            self.no_progress_steps = 0
            self.seen_without_progress.clear()
            return

        self.no_progress_steps += 1
        if duplicate_key in self.seen_without_progress:
            raise SafetyLimitExceeded("Repeated interaction without progress")
        self.seen_without_progress.add(duplicate_key)
        if self.no_progress_steps >= self.limits.max_no_progress_steps:
            raise SafetyLimitExceeded("No progress within configured window")

    def record_retry(self) -> None:
        self.retries += 1
        if self.retries > self.limits.max_retries:
            raise SafetyLimitExceeded("Maximum retry count reached")
