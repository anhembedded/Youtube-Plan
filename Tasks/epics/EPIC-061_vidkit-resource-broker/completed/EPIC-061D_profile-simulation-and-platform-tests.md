# EPIC-061D — Profile Matrix & Real Host Verification Tests

**Status:** 🔵 Planned
**Task type:** Execution
**Reasoning demand:** Medium — fake probes covering OS/RAM/cgroup/GPU matrix
**Readiness:** Blocked — depends on `EPIC-061C`
**Source:** Owner request (2026-12-31): verify Windows/Linux, 8/16/32 GB RAM, CPU/GPU handling.
**Risk:** 🟡 — Linux cgroup/nvidia-smi paths tested via deterministic parsers & fakes when run on Windows.
**Size:** S — comprehensive unit tests + live snapshot check.
**Epic:** [README.md](../README.md)
**Depends on:** [EPIC-061C](EPIC-061C_wire-domain-consumers-to-broker.md)

---

## 1. Acceptance criteria
- [ ] 1. Matrix tests verify exact `Allocation` for: **8 GB low-free (0.7 GB)** → `workers=1`, **16 GB** → `2–4`, **32 GB+** → `4–8`.
- [ ] 2. Platform tests verify Windows `spawn` overhead vs Linux `fork` overhead, Windows pagefile constraint, and Linux cgroup v2 parser (`memory.max` integer & `"max"`).
- [ ] 3. GPU tests verify discrete GPU VRAM gating, NVENC session cap, and graceful CPU fallback when `nvidia-smi` is absent or errors.
- [ ] 4. Live smoke run on current host prints real `HostCapacity` and `Allocation.reason`.

## 2. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1–4 | `$env:OPENBLAS_NUM_THREADS="1"; $env:PYTHONPATH="tools\vidkit"; python -m unittest tests.unit.runtime.test_resource_broker` | All pass | Not done | Not done |

- **Independent review:** Pending `EPIC-061E`.
