"""Immutable value objects for cross-platform resource allocation (EPIC-061)."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["Allocation", "GIB", "HostCapacity", "MIB", "WorkloadSpec"]

MIB = 1024 * 1024
GIB = 1024 * MIB


@dataclass(frozen=True)
class HostCapacity:
    """Snapshot of usable host hardware capacity at allocation time.

    >>> HostCapacity("windows", 8, 8 * 2**30, 2 * 2**30).cpu_cores
    8
    """

    os_name: str
    cpu_cores: int
    total_ram_bytes: int
    available_ram_bytes: int
    gpu_name: str | None = None
    gpu_vram_free_bytes: int = 0
    gpu_sessions_max: int = 0


@dataclass(frozen=True)
class WorkloadSpec:
    """Domain workload declaration (no OS or magic-limit logic).

    >>> WorkloadSpec("audio_mix", 120 * 2**20, 12 * 2**20).name
    'audio_mix'
    """

    name: str
    per_worker_base_bytes: int
    unit_peak_bytes: int
    wants_gpu: bool = False
    min_workers: int = 1
    max_workers_cap: int | None = None


@dataclass(frozen=True)
class Allocation:
    """Concrete limits granted by a ``ResourceBroker`` with audit reason.

    >>> Allocation(1, 32 * 2**20, 15.0, False, "low ram", 300.0).workers
    1
    """

    workers: int
    cache_bytes: int
    chunk_seconds: float
    use_gpu: bool
    reason: str
    segment_seconds: float | None = None
