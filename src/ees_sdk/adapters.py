"""Company-neutral adapter interfaces only."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterable, Mapping
from typing import Any


class SourceAdapter(ABC):
    """Read source records without embedding Company business meaning."""

    @abstractmethod
    def discover_schema(self) -> Mapping[str, Any]:
        raise NotImplementedError

    @abstractmethod
    def read(self, cursor: str | None = None) -> Iterable[Mapping[str, Any]]:
        raise NotImplementedError


class MappingAdapter(ABC):
    """Apply an approved project-owned source mapping."""

    @abstractmethod
    def transform(self, source_record: Mapping[str, Any]) -> Mapping[str, Any]:
        raise NotImplementedError
