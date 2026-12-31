# EPIC-061B — Implement `vidkit/runtime/` ResourceBroker Module

**Status:** 🔵 Planned
**Task type:** Execution
**Reasoning demand:** High — stdlib-only Windows/Linux/cgroup/GPU probing and safe allocation formulas
**Readiness:** Blocked — awaiting owner approval of `EPIC-061A` (`OPT-B`)
**Source:** [Resource-Broker-Design-and-SA-Guide.md](../../../../Docs/Evidence/EPIC-061/Resource-Broker-Design-and-SA-Guide.md)
**Risk:** 🟡 — OS API edge cases (64-bit ctypes structs, cgroup v2 `max`, missing `nvidia-smi`).
**Size:** M — new cohesive module `tools/vidkit/vidkit/runtime/` (`__init__.py`, `contracts/`, `models/`, `impl/`).
**Epic:** [README.md](../README.md)
**Depends on:** [EPIC-061A](EPIC-061A_resource-broker-design-and-sa-guide.md)

---

## 1. Context and problem
Implement the approved `ResourceBroker` contracts, value types, cross-platform `HostResourceProbe` (Windows `GlobalMemoryStatusEx` phys + pagefile, Linux `/proc/meminfo` + cgroup v2, optional `nvidia-smi` GPU VRAM probe), and `HostResourceBroker` (with `admit()` context manager and structured `Allocation.reason` logging).

## 2. Acceptance criteria
- [ ] 1. `vidkit/runtime/` exposes `HostCapacity`, `WorkloadSpec`, `Allocation`, `HostResourceProbe`, `ResourceBroker`, `DefaultHostProbe`, `HostResourceBroker`.
- [ ] 2. Windows probe reads both `ullAvailPhys` and `ullAvailPageFile` (`min()`); Linux probe reads `MemAvailable` and cgroup v2 `memory.max - memory.current` (`min()`).
- [ ] 3. GPU probe calls `nvidia-smi` with short timeout and fails safe to CPU (`gpu_name=None`, `gpu_vram_free_bytes=0`).
- [ ] 4. All files `<= 400` lines, all functions `<= 40` lines, zero new pip dependencies.

## 3. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1–4 | Unit tests + real host snapshot + line-limit check | All pass | Not done | Not done |

- **Independent review:** Required after implementation.
