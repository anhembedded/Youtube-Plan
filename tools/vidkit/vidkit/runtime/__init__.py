"""Cross-platform host resource probing and allocation broker (EPIC-061)."""
from __future__ import annotations

from .contracts.resource_broker import AllocationPolicy, GpuProbe, HostResourceProbe, ResourceBroker
from .impl.broker import HostResourceBroker, StandardAllocationPolicy
from .impl.probes import DefaultHostProbe, LinuxCgroupProbe, NvidiaSmiGpuProbe, WindowsMemoryProbe
from .models.resources import Allocation, GIB, HostCapacity, MIB, WorkloadSpec

__all__ = [
    "Allocation",
    "AllocationPolicy",
    "DefaultHostProbe",
    "GIB",
    "GpuProbe",
    "HostCapacity",
    "HostResourceBroker",
    "HostResourceProbe",
    "LinuxCgroupProbe",
    "MIB",
    "NvidiaSmiGpuProbe",
    "ResourceBroker",
    "StandardAllocationPolicy",
    "WindowsMemoryProbe",
    "WorkloadSpec",
]
