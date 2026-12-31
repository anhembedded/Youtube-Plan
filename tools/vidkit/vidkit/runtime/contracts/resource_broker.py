"""Ports separating OS probing, allocation policy, and domain callers (EPIC-061)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterator
from contextlib import contextmanager

from ..models.resources import Allocation, HostCapacity, WorkloadSpec

__all__ = ["AllocationPolicy", "GpuProbe", "HostResourceProbe", "ResourceBroker"]


class GpuProbe(ABC):
    """Optional GPU VRAM sensor; implementations must fail safe to CPU."""

    @abstractmethod
    def probe_free_vram(self) -> tuple[str | None, int, int]:
        """Return ``(gpu_name, free_vram_bytes, max_sessions)`` or ``(None, 0, 0)``."""


class HostResourceProbe(ABC):
    """Reads live host RAM, CPU, and optional GPU capacity."""

    @abstractmethod
    def snapshot(self) -> HostCapacity:
        """Return a fresh ``HostCapacity`` snapshot for the current host."""


class AllocationPolicy(ABC):
    """Translates ``HostCapacity`` + ``WorkloadSpec`` into a safe ``Allocation``."""

    @abstractmethod
    def decide(self, capacity: HostCapacity, spec: WorkloadSpec, reserved_bytes: int = 0) -> Allocation:
        """Compute safe execution limits given already-reserved budget bytes."""


class ResourceBroker(ABC):
    """Single boundary domain modules depend on for resource limits."""

    @abstractmethod
    def allocate(self, spec: WorkloadSpec) -> Allocation:
        """Return a safe ``Allocation`` without reserving budget."""

    @contextmanager
    @abstractmethod
    def admit(self, spec: WorkloadSpec) -> Iterator[Allocation]:
        """Reserve budget on entry and guarantee release on exit (RAII lease)."""
