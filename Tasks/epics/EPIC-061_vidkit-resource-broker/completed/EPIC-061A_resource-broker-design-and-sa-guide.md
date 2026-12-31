# EPIC-061A — Design ResourceBroker and SA Learning Guide

**Status:** 🟡 In progress
**Task type:** Design
**Reasoning demand:** High — cross-platform OS/RAM/cgroup/GPU modeling and clean evolvable contracts
**Readiness:** Draft — awaiting owner review & approval of `OPT-B`
**Source:** Owner (2026-12-31): *"lập epic. có task design. file đó vừa design vừa dạy lại cho tui để tui học luôn. tui muốn lên SA."*
**Risk:** 🟢 — design & documentation only, no production code changed yet.
**Size:** M — full architecture doc + trade-offs + formulas + SA self-check questions.
**Epic:** [README.md](../README.md)
**Depends on:** None

---

## 1. Context and problem
Domain modules currently scatter magic resource limits (`96 MiB`, `30 s`, `min(4, cpu)`) instead of delegating hardware capacity checks and allocation decisions to a single cross-platform module covering Windows/Linux, 8/16/32 GB+ RAM, and CPU/GPU hosts.

## 2. Acceptance criteria
- [x] 1. Design doc covers Windows (`GlobalMemoryStatusEx` phys + pagefile, `spawn`), Linux (`/proc/meminfo` + cgroup v2, `fork`), 8/16/32 GB+ RAM profiles, and optional discrete GPU/VRAM caps.
- [x] 2. Clean contracts (`HostCapacity`, `WorkloadSpec`, `Allocation`, `HostResourceProbe`, `ResourceBroker`) and trade-off comparison (`OPT-A`, `OPT-B`, `OPT-C`) are written in SA-teaching style.
- [ ] 3. Owner reviews the design & SA guide and approves `OPT-B` to unlock `EPIC-061B`.

## 3. Output
| File | Change |
| :--- | :--- |
| [Resource-Broker-Design-and-SA-Guide.md](../../../../Docs/Evidence/EPIC-061/Resource-Broker-Design-and-SA-Guide.md) | Draft v0.1 architecture design + SA teaching guide |

## 4. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1–2 | Owner reads `Resource-Broker-Design-and-SA-Guide.md` | Design & SA explanations clear and complete | Draft written (2026-12-31) | Pending owner review |
| 3 | Owner approves `OPT-B` in chat | Approval unlocks `EPIC-061B` | Not done | Not done |

- **Independent review:** Optional after owner approves `OPT-B`.

## Resume
- **Last verified result:** Draft v0.1 written at `Docs/Evidence/EPIC-061/Resource-Broker-Design-and-SA-Guide.md`.
- **Unchecked criteria:** AC 3 (owner review & approval of `OPT-B`).
- **Blocker:** Awaiting owner approval.
- **Next action:** Once owner approves `OPT-B`, mark `061A` Done and promote `061B` to `Ready`.
