"""Standard allocation policy and thread-safe RAII resource broker (EPIC-061)."""
from __future__ import annotations

import threading
from collections.abc import Iterator
from contextlib import contextmanager

from ..contracts.resource_broker import AllocationPolicy, HostResourceProbe, ResourceBroker
from ..models.resources import Allocation, HostCapacity, WorkloadSpec
from .probes import DefaultHostProbe

__all__ = ["HostResourceBroker", "StandardAllocationPolicy"]

MIB = 1024 * 1024
GIB = 1024 * MIB


def _segment_seconds_for(total_ram: int, available_ram: int, emergency: bool) -> float | None:
    if emergency or total_ram < 12 * GIB or available_ram < 3 * GIB:
        return 300.0
    if total_ram < 24 * GIB or available_ram < 8 * GIB:
        return 600.0
    return None


def _chunk_seconds_for(available_ram: int, emergency: bool) -> float:
    if emergency or available_ram < 2 * GIB:
        return 15.0
    if available_ram < 6 * GIB:
        return 30.0
    if available_ram < 14 * GIB:
        return 60.0
    return 120.0


def _cache_bytes_for(available_ram: int, emergency: bool) -> int:
    if emergency or available_ram < 2 * GIB:
        return 32 * MIB
    if available_ram < 6 * GIB:
        return 64 * MIB
    if available_ram < 14 * GIB:
        return 96 * MIB
    return 192 * MIB


class StandardAllocationPolicy(AllocationPolicy):
    """Cross-platform safe-headroom policy for 8/16/32 GB+ RAM and optional GPU.

    Treats worker baseline as ``spawn`` on both Windows and Linux because
    ``parallel_scene_renderer`` uses ``spawn`` everywhere (TASK-024).

    >>> StandardAllocationPolicy().decide(HostCapacity("windows", 8, 8*GIB, 700*MIB), WorkloadSpec("video_render", 120*MIB, 35*MIB)).workers
    1
    """

    def __init__(self, headroom_ratio: float = 0.65, emergency_floor_bytes: int = int(1.2 * GIB),
                 gpu_vram_per_session: int = int(1.5 * GIB)) -> None:
        self._headroom = headroom_ratio
        self._floor = emergency_floor_bytes
        self._vram_per_session = gpu_vram_per_session

    def decide(self, capacity: HostCapacity, spec: WorkloadSpec, reserved_bytes: int = 0) -> Allocation:
        usable = max(0, capacity.available_ram_bytes - reserved_bytes)
        emergency = usable < self._floor
        safe_budget = int(usable * self._headroom)
        cache_bytes = _cache_bytes_for(usable, emergency)
        chunk_s = _chunk_seconds_for(usable, emergency)
        seg_s = _segment_seconds_for(capacity.total_ram_bytes, usable, emergency) if spec.name == "video_render" else None
        cpu_cap = max(1, capacity.cpu_cores - 1)
        worker_cost = max(1, spec.per_worker_base_bytes + spec.unit_peak_bytes + (cache_bytes if spec.name == "video_render" else 0))
        ram_cap = max(1, safe_budget // worker_cost) if not emergency else 1
        workers = max(spec.min_workers, min(ram_cap, cpu_cap))
        if spec.max_workers_cap is not None:
            workers = min(workers, max(spec.min_workers, spec.max_workers_cap))
        use_gpu = bool(spec.wants_gpu and capacity.gpu_name and capacity.gpu_vram_free_bytes >= self._vram_per_session)
        if use_gpu:
            gpu_cap = max(1, capacity.gpu_vram_free_bytes // self._vram_per_session)
            if capacity.gpu_sessions_max > 0:
                gpu_cap = min(gpu_cap, capacity.gpu_sessions_max)
            workers = min(workers, gpu_cap)
        why = (
            f"{capacity.os_name} avail={usable // MIB}MiB safe={safe_budget // MIB}MiB "
            f"cpu={capacity.cpu_cores} gpu={'on' if use_gpu else 'off'}"
            + (" (emergency floor)" if emergency else "")
        )
        return Allocation(workers, cache_bytes, chunk_s, use_gpu, why, seg_s)


class HostResourceBroker(ResourceBroker):
    """Coordinates probe snapshots, allocation policy, and thread-safe RAII reservations.

    >>> HostResourceBroker.__name__
    'HostResourceBroker'
    """

    def __init__(self, probe: HostResourceProbe | None = None, policy: AllocationPolicy | None = None) -> None:
        self._probe = probe or DefaultHostProbe()
        self._policy = policy or StandardAllocationPolicy()
        self._lock = threading.Lock()
        self._reserved = 0

    @property
    def reserved_bytes(self) -> int:
        """Current bytes reserved by active ``admit()`` leases."""
        with self._lock:
            return self._reserved

    def allocate(self, spec: WorkloadSpec) -> Allocation:
        with self._lock:
            reserved = self._reserved
        return self._policy.decide(self._probe.snapshot(), spec, reserved)

    @contextmanager
    def admit(self, spec: WorkloadSpec) -> Iterator[Allocation]:
        with self._lock:
            alloc = self._policy.decide(self._probe.snapshot(), spec, self._reserved)
            cache = alloc.cache_bytes if spec.name == "video_render" else 0
            cost = alloc.workers * (spec.per_worker_base_bytes + spec.unit_peak_bytes + cache)
            self._reserved += cost
        try:
            yield alloc
        finally:
            with self._lock:
                self._reserved = max(0, self._reserved - cost)
