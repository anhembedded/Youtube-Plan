"""Stdlib-only cross-platform host memory and optional GPU probes (EPIC-061)."""
from __future__ import annotations

import ctypes
import os
import subprocess
import sys
from pathlib import Path

from ..contracts.resource_broker import GpuProbe, HostResourceProbe
from ..models.resources import HostCapacity

__all__ = ["DefaultHostProbe", "LinuxCgroupProbe", "NvidiaSmiGpuProbe", "WindowsMemoryProbe"]

MIB = 1024 * 1024
DEFAULT_GPU_SESSIONS = 2


def parse_meminfo(text: str) -> tuple[int, int]:
    """Return ``(total_bytes, available_bytes)`` from Linux ``/proc/meminfo`` text."""
    values: dict[str, int] = {}
    for line in text.splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[0].endswith(":") and parts[1].isdigit():
            values[parts[0][:-1]] = int(parts[1]) * 1024
    total = values.get("MemTotal", 0)
    avail = values.get("MemAvailable", values.get("MemFree", 0))
    return total, avail


def parse_cgroup_v2_remaining(max_text: str, current_text: str) -> int | None:
    """Return remaining cgroup v2 memory bytes, or ``None`` when uncapped (``max``)."""
    raw_max = max_text.strip()
    if not raw_max or raw_max == "max":
        return None
    try:
        limit = int(raw_max)
        used = int(current_text.strip())
    except ValueError:
        return None
    return max(0, limit - used)


def _read_cgroup_dir(proc_cgroup: Path = Path("/proc/self/cgroup")) -> Path:
    default = Path("/sys/fs/cgroup")
    if proc_cgroup.is_file():
        try:
            for line in proc_cgroup.read_text(encoding="utf-8").splitlines():
                if line.startswith("0::"):
                    rel = line[3:].strip().lstrip("/")
                    candidate = default / rel if rel else default
                    if (candidate / "memory.max").is_file():
                        return candidate
        except OSError:
            pass
    return default


class _MemoryStatusEx(ctypes.Structure):
    _fields_ = [
        ("dwLength", ctypes.c_ulong),
        ("dwMemoryLoad", ctypes.c_ulong),
        ("ullTotalPhys", ctypes.c_ulonglong),
        ("ullAvailPhys", ctypes.c_ulonglong),
        ("ullTotalPageFile", ctypes.c_ulonglong),
        ("ullAvailPageFile", ctypes.c_ulonglong),
        ("ullTotalVirtual", ctypes.c_ulonglong),
        ("ullAvailVirtual", ctypes.c_ulonglong),
        ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
    ]


class WindowsMemoryProbe(HostResourceProbe):
    """Reads Win32 physical RAM and commit/pagefile headroom via ``GlobalMemoryStatusEx``."""

    def snapshot(self) -> HostCapacity:
        cores = max(1, os.cpu_count() or 1)
        status = _MemoryStatusEx()
        status.dwLength = ctypes.sizeof(status)
        ok = ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status))
        if not ok:
            return HostCapacity("windows", cores, 0, 0)
        avail = min(int(status.ullAvailPhys), int(status.ullAvailPageFile))
        return HostCapacity("windows", cores, int(status.ullTotalPhys), max(0, avail))


class LinuxCgroupProbe(HostResourceProbe):
    """Reads ``/proc/meminfo`` clamped by cgroup v2 ``memory.max - memory.current``."""

    def __init__(self, meminfo: Path = Path("/proc/meminfo"), cgroup_dir: Path | None = None) -> None:
        self._meminfo = meminfo
        self._cgroup_dir = cgroup_dir

    def snapshot(self) -> HostCapacity:
        cores = max(1, os.cpu_count() or 1)
        try:
            total, avail = parse_meminfo(self._meminfo.read_text(encoding="utf-8"))
        except OSError:
            return HostCapacity("linux", cores, 0, 0)
        cg = self._cgroup_dir if self._cgroup_dir is not None else _read_cgroup_dir()
        max_f, cur_f = cg / "memory.max", cg / "memory.current"
        if max_f.is_file() and cur_f.is_file():
            try:
                rem = parse_cgroup_v2_remaining(max_f.read_text(encoding="utf-8"), cur_f.read_text(encoding="utf-8"))
            except OSError:
                rem = None
            if rem is not None:
                avail = min(avail, rem)
                total = min(total, rem) if total else rem
        return HostCapacity("linux", cores, max(0, total), max(0, avail))


class NvidiaSmiGpuProbe(GpuProbe):
    """Optional NVIDIA VRAM probe via ``nvidia-smi``; fails safe to CPU on any error."""

    def __init__(self, timeout_s: float = 2.0) -> None:
        self._timeout_s = timeout_s

    def probe_free_vram(self) -> tuple[str | None, int, int]:
        cmd = ["nvidia-smi", "--query-gpu=name,memory.free", "--format=csv,noheader,nounits"]
        try:
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=self._timeout_s)
        except (OSError, subprocess.SubprocessError):
            return None, 0, 0
        if res.returncode != 0 or not res.stdout.strip():
            return None, 0, 0
        line = res.stdout.strip().splitlines()[0]
        parts = [p.strip() for p in line.split(",")]
        if len(parts) < 2:
            return None, 0, 0
        try:
            free_mib = int(float(parts[1]))
        except ValueError:
            return None, 0, 0
        return parts[0], max(0, free_mib) * MIB, DEFAULT_GPU_SESSIONS


class DefaultHostProbe(HostResourceProbe):
    """Composes the platform memory probe with the optional NVIDIA GPU probe."""

    def __init__(self, memory: HostResourceProbe | None = None, gpu: GpuProbe | None = None) -> None:
        if memory is None:
            memory = WindowsMemoryProbe() if sys.platform == "win32" else LinuxCgroupProbe()
        self._memory = memory
        self._gpu = gpu or NvidiaSmiGpuProbe()

    def snapshot(self) -> HostCapacity:
        base = self._memory.snapshot()
        gpu_name, vram_free, sessions = self._gpu.probe_free_vram()
        return HostCapacity(
            base.os_name, base.cpu_cores, base.total_ram_bytes, base.available_ram_bytes,
            gpu_name, vram_free, sessions,
        )
