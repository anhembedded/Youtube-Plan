#!/usr/bin/env python3
"""Unit tests for Executable Task Contract validation in .github/scripts/check_docs.py.

Covers:
1. Valid sample tasks across all four task types: Research, Design, Execution, Review.
2. Backward compatibility for legacy tasks without contract classification headers, and Draft Execution tasks.
3. Invalid cases: missing classification headers, invalid enum values, hardcoded model names,
   Draft Execution task marked In progress, missing DoR-1..DoR-7 sections/fields, unresolved TODO/Q-nnn
   in Selected solution, self-certified independent review, and unreplaced template placeholders.
4. Two-layer guard compatibility (no AI_WORDS triggered by sample task prose).
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_docs  # noqa: E402


SAMPLE_RESEARCH_TASK = """# EPIC-099A — Measure single-pass ffmpeg filter decoding overhead on 10-minute cut

**Status:** 🔵 Backlog
**Task type:** Research
**Reasoning demand:** High — requires isolating decode vs filter CPU time across multi-stream inputs
**Readiness:** Ready — all benchmark inputs and measurement steps defined
**Source:** Owner, 2026-11-24
**Risk:** 🟢 — read-only benchmark spike
**Size:** S — one benchmark script run and table update
**Epic:** [EPIC-099](../README.md)
**Gate:** De-risk
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
We need empirical numbers on whether combining video and audio QA filters into one ffmpeg pass reduces wall-clock time on an 8-minute video (SRC-143).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Five separate ffmpeg passes decode the full video five times | Separate meter methods per check | C3, O2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/benchmarks/2026-11_baseline.md` | Section 1–2 | Authoritative | v1.0 (16.1 s for 23.4 s cut) |
| `tools/vidkit/vidkit/media/impl/ffmpeg_meter.py` | Full file | Reference | HEAD |

### 1.4 Scope
- **In-scope:** Measure 5-pass vs 2-pass vs 1-pass ffmpeg filter graphs on the benchmark clip and record wall-clock and peak RAM.
- **Out-of-scope:** Modifying production `FfmpegMeter` code (handled in downstream Execution task EPIC-099C).
- **Invariants to preserve:** Benchmark clip and machine environment remain identical across runs.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Decode wall-clock reduction | >= 40% reduction vs 16.1 s baseline | PRB-1 |
| CR-2 | Exact metric parity | 0 diff across all 5 QA metric rows | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Benchmark table records wall-clock time and output parity for SL-01 (5 passes), SL-02 (2 passes) and SL-03 (1 pass) (CR-1, CR-2; C3, O2).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Survey SL-01 (current 5 passes), SL-02 (1 video pass + 1 audio pass), and SL-03 (combined filter_complex pass) against CR-1 and CR-2.
- **Rationale:** Empirical measurement eliminates guesswork before locking the module interface in EPIC-099B.
- **Decision / authority reference:** [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/docs/benchmarks/2026-11_baseline.md` | Run 3 filter configurations 3 times each and record median | Median seconds and metric diff logged |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** If 1-pass `filter_complex` interleaves stderr lines non-deterministically, capture stream-prefixed tags.
- **Stop conditions:** Halt and report if ffmpeg 6.1 and local ffmpeg produce divergent ebur128 numbers on the baseline 5-pass run.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/benchmarks/2026-11_baseline.md` | Add single-pass vs two-pass measurement table |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Inspect benchmark table and run `check_docs.py` | 3 candidates measured with 3 runs each and metric parity column filled | Not done | Not done |

- **Independent review:** Not required for read-only benchmark spike; findings feed EPIC-099B design review.

## Notes (written when done)
Not done.
"""


SAMPLE_DESIGN_TASK = """# EPIC-099B — Design unified QA meter port and lock two-pass filter contract

**Status:** 🔵 Backlog
**Task type:** Design
**Reasoning demand:** High — interface design across qa and media modules with backward-compatible fake adapters
**Readiness:** Ready — inputs from EPIC-099A and SAD contracts available
**Source:** Owner, 2026-11-24
**Risk:** 🟡 — leaky abstraction if ffmpeg log parsing leaks into qa port
**Size:** S — contract signature and module doc update
**Epic:** [EPIC-099](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-099A](EPIC-099A_measure-ffmpeg-passes.md)

---

## 1. Context and problem

### 1.1 Context
EPIC-099A showed SL-02 (two passes: video chain + audio chain) cuts decode time by 58% with zero log-interleaving risk. We now design the port signature and lock the contract for Execution task EPIC-099C.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | `VideoMeter` port exposes 5 separate methods, forcing 5 process spawns | Port was designed around individual CLI calls | C3, O2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/CONTRACTS.md` | Section 5 (Ports and adapters) | Authoritative | v0.3 |
| `tools/vidkit/docs/modules/qa.md` | Meter contract section | Authoritative | v0.3 |

### 1.4 Scope
- **In-scope:** Specify `VideoMeter.measure_all()` value object, update `modules/qa.md` and `modules/media.md` target contracts, and author the Ready contract for EPIC-099C.
- **Out-of-scope:** Production code implementation in `ffmpeg_meter.py` (delegated to EPIC-099C).
- **Invariants to preserve:** `qa` module imports zero classes from `media.impl`; value objects remain immutable dataclasses.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Dependency direction | 0 imports from `media` in `qa` | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Target contract `VideoMeter.measure_all(path) -> MediaMeasurements` is specified in `modules/qa.md` and `modules/media.md` with pre/post-conditions (CR-1; AC3).
- [ ] 2. Child task `EPIC-099C` is upgraded to `Readiness: Ready` with all 7 DoR gates locked (O2).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** OPT-A — single batch port method `measure_all` returning immutable `MediaMeasurements`, backed by a 2-pass adapter in `media.impl`.
- **Rationale:** Satisfies CR-1 and keeps ffmpeg filter syntax inside `media.impl`.
- **Decision / authority reference:** [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/docs/modules/qa.md` | Define `MediaMeasurements` and `VideoMeter.measure_all` contract | Target contract documented |
| 2 | `Tasks/epics/EPIC-099/incomplete/EPIC-099C.md` | Fill all 7 DoR sections and set `Readiness: Ready` | EPIC-099C passes `check_docs.py` DoR check |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** Halt if `MediaMeasurements` requires third-party types outside Python stdlib.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/modules/qa.md`, `modules/media.md` | Target contract specification |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Read `modules/qa.md` and run `check_docs.py` | Pre/post-conditions and Mermaid diagram render cleanly | Not done | Not done |
| 2 | Run `python3 .github/scripts/check_docs.py` on `EPIC-099C.md` | 0 DoR findings on EPIC-099C | Not done | Not done |

- **Independent review:** Pending fresh reviewer context on `modules/qa.md` before EPIC-099C starts (D-070).

## Notes (written when done)
Not done.
"""


SAMPLE_EXECUTION_TASK = """# EPIC-099C — Implement two-pass FfmpegMeter.measure_all and update FakeVideoMeter

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Low — deterministic implementation of the contract locked in EPIC-099B
**Readiness:** Ready — all 7 DoR gates verified after EPIC-099B design approval
**Source:** Owner, 2026-11-24
**Risk:** 🟡 — regex parser must not mix blackdetect and freezedetect lines on shared stderr
**Size:** M — 4 files in qa, media and tests
**Epic:** [EPIC-099](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-099B](EPIC-099B_design-meter-contract.md)

---

## 1. Context and problem

### 1.1 Context
Implements the locked `VideoMeter.measure_all` contract from EPIC-099B so `video-review` decodes each file at most twice (D-134).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Upstream `PRB-17` from EPIC-016 review: 5 separate ffmpeg decode passes per review | 5 separate CLI calls in `FfmpegMeter` | C3, O2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/modules/qa.md` | Section 2 (`VideoMeter.measure_all` contract) | Authoritative | v0.4 locked in EPIC-099B |
| `tools/vidkit/vidkit/media/impl/ffmpeg_meter.py` | Full file | Authoritative | HEAD (5-method implementation) |
| `tools/vidkit/docs/benchmarks/2026-11_baseline.md` | Section 2 (16.1 s baseline) | Reference | v1.1 |

### 1.4 Scope
- **In-scope:** `tools/vidkit/vidkit/qa/contracts/review.py`, `tools/vidkit/vidkit/qa/models/measurements.py`, `tools/vidkit/vidkit/media/impl/ffmpeg_meter.py`, `tools/vidkit/tests/fakes/fake_meter.py`, and module tests in `tools/vidkit/tests/module/media/test_ffmpeg_meter.py`.
- **Out-of-scope:** Thumbnail contact-sheet extraction (`extract_sheet`), CLI flag changes, or changing QA pass/fail thresholds.
- **Invariants to preserve:** QA table output for `VP-901` and `VP-001_en` must remain identical row-for-row; 0 third-party dependencies added; all 4 test levels pass.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Process spawn count | <= 2 ffmpeg invocations per `measure_all` call | PRB-1 |
| CR-2 | Output parity | 0 diff in QA review rows on `VP-901` and `VP-001_en` | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `FfmpegMeter.measure_all` invokes the process runner at most twice (1 video chain, 1 audio chain) as proven by a fake runner count test (CR-1; C3).
- [ ] 2. `MeterVideoChecks` calls `measure_all` once and produces identical QA rows on `VP-901` and `VP-001_en` (CR-2; O2, AC3).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Two-pass `FfmpegMeter.measure_all` (Pass 1: `-an -vf blackdetect,freezedetect,signalstats`; Pass 2: `-vn -af ebur128,silencedetect`) returning `MediaMeasurements`.
- **Rationale:** Locked in EPIC-099B after EPIC-099A proved 58% wall-clock reduction with zero stream-interleaving ambiguity.
- **Decision / authority reference:** [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md) and EPIC-099B approved design.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/tests/module/media/test_ffmpeg_meter.py` | Write failing module test asserting runner call count == 2 and parsed `MediaMeasurements` fields | Test fails on old 5-method class |
| 2 | `tools/vidkit/vidkit/qa/models/measurements.py` & `qa/contracts/review.py` | Add immutable `MediaMeasurements` dataclass and `VideoMeter.measure_all` abstract method | Contract compiles |
| 3 | `tools/vidkit/vidkit/media/impl/ffmpeg_meter.py` & `tests/fakes/fake_meter.py` | Implement 2-pass `measure_all` and update `FakeVideoMeter` and `MeterVideoChecks` | All 4 test levels pass |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** If ffmpeg 6.1 prefixes filter lines with `[Parsed_blackdetect_0 @ 0x...]`, match by filter tag prefix `black_start:` / `lavfi.freezedetect.freeze_start:` rather than memory address.
- **Stop conditions:** Halt immediately and report if the 2-pass filter graph alters any `signalstats` YAVG value by more than 0.0 on the recorded fixture, or if any file outside `In-scope` requires modification.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/qa/contracts/review.py`, `qa/models/measurements.py` | Batch measurement contract and value object |
| `tools/vidkit/vidkit/media/impl/ffmpeg_meter.py`, `tests/fakes/fake_meter.py` | 2-pass adapter and fake implementation |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 -m unittest tools/vidkit/tests/module/media/test_ffmpeg_meter.py` | `runner.calls == 2` and all assertions pass | Not done | Not done |
| 2 | `python3 tools/vidkit/run_tests.py` and `python3 .github/scripts/check_docs.py` | All 4 test levels and document guard exit 0 | Not done | Not done |

- **Independent review:** Pending fresh reviewer context (D-070) after technical checks pass.

## Notes (written when done)
Not done.
"""


SAMPLE_REVIEW_TASK = """# EPIC-099D — Independent D-070 review of two-pass QA meter implementation

**Status:** 🔵 Backlog
**Task type:** Review
**Reasoning demand:** Medium — independent verification of contract compliance, test coverage and parser edge cases
**Readiness:** Ready — review rubric and target files defined
**Source:** Owner, 2026-11-24 (D-070)
**Risk:** 🟢 — read-only independent audit
**Size:** S — 1 review log file
**Epic:** [EPIC-099](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-099C](EPIC-099C_implement-two-pass-meter.md)

---

## 1. Context and problem

### 1.1 Context
Every `vidkit` module change requires an independent review in a fresh context (D-070) separating execution defects from design defects.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Self-checks by the author miss contract drift and edge-case bugs | Shared conversation bias (CS-003..CS-005) | O2, AC3 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/rules/vidkit-code-rules.md` | Section 1–7 | Authoritative | HEAD |
| `tools/vidkit/docs/modules/qa.md` | Section 2 | Authoritative | v0.4 |
| `tools/vidkit/vidkit/media/impl/ffmpeg_meter.py` | Full file | Authoritative | Post-EPIC-099C |

### 1.4 Scope
- **In-scope:** Audit `qa` and `media` changes from EPIC-099C against `vidkit-code-rules.md` and `EPIC-099C` acceptance criteria; classify any finding as Execution defect (return to Executor) or Design defect (return to Planner).
- **Out-of-scope:** Editing production code directly during the review pass.
- **Invariants to preserve:** Reviewer runs in an independent context and never self-certifies unrun tests.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Defect classification precision | Every finding has file:line, severity, and Executor vs Planner routing | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Review report logs verdict, file:line findings classified as Execution defect vs Design defect, and four-level test output (CR-1; O2, AC3).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Fresh-context checklist audit against `.agents/rules/vidkit-code-rules.md` §7 and EPIC-099C contract.
- **Rationale:** Enforces D-070 and Framework §8 rule 1.
- **Decision / authority reference:** [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/docs/reviews/design_epic099c.md` | Inspect code, contracts and tests; write review report with defect routing | Verdict and findings recorded |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** If Execution defects are found, route back to EPIC-099C Executor; if Design defects are found, downgrade EPIC-099C to Draft/Blocked and route to Planner.
- **Stop conditions:** Halt if EPIC-099C technical verification matrix has any `Not done` or `Fail` row.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/reviews/design_epic099c.md` | Independent review record |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Inspect `design_epic099c.md` and run `check_docs.py` | All findings classified and guard exits 0 | Not done | Not done |

- **Independent review:** Pending fresh reviewer context (this task is the independent review itself).

## Notes (written when done)
Not done.
"""


SAMPLE_LEGACY_TASK = """# TASK-009 — Legacy task without contract headers

**Status:** ✅ Done (2026-11-22)
**Priority:** P2
**Source:** Owner, 2026-11-22
**Risk:** 🟢 — Low
**Size:** S — One file

## 1. Context and problem
Legacy format.

## 3. Acceptance criteria
- [x] 1. Done (O2, AC3).
"""


class TestTaskContractValidation(unittest.TestCase):
    """Test suite verifying valid and invalid Executable Task Contracts in check_docs.py."""

    def test_valid_four_task_types_pass(self):
        for name, sample in (
            ("Research", SAMPLE_RESEARCH_TASK),
            ("Design", SAMPLE_DESIGN_TASK),
            ("Execution", SAMPLE_EXECUTION_TASK),
            ("Review", SAMPLE_REVIEW_TASK),
        ):
            with self.subTest(task_type=name):
                res = check_docs.validate_task_contract_text(f"Tasks/epics/EPIC-099/incomplete/{name}.md", sample)
                self.assertEqual(res, [], f"Expected 0 findings for valid {name} task, got: {res}")
                # Also verify two-layer compatibility (no AI_WORDS in project/task text)
                stripped = check_docs.INLINE_CODE.sub("", check_docs.FENCE.sub("", sample))
                self.assertIsNone(
                    check_docs.AI_WORDS.search(stripped),
                    f"Sample {name} task triggered AI_WORDS two-layer check",
                )

    def test_backward_compatibility_legacy_and_draft_tasks(self):
        # Legacy task without Task type / Reasoning demand / Readiness headers passes untouched
        self.assertEqual(
            check_docs.validate_task_contract_text("Tasks/backlog/TASK-009.md", SAMPLE_LEGACY_TASK),
            [],
        )
        # Draft Execution task in Backlog is allowed to omit full DoR sections while still being planned
        draft_exec = (
            "# EPIC-099E — Draft execution task\n\n"
            "**Status:** 🔵 Backlog\n"
            "**Task type:** Execution\n"
            "**Reasoning demand:** Low — deterministic\n"
            "**Readiness:** Draft — waiting for EPIC-099B design\n"
        )
        self.assertEqual(
            check_docs.validate_task_contract_text("Tasks/epics/EPIC-099/incomplete/EPIC-099E.md", draft_exec),
            [],
        )

    def test_missing_or_invalid_classification_headers(self):
        partial = "# TASK-100\n\n**Status:** 🔵 Backlog\n**Task type:** Execution\n"
        res = check_docs.validate_task_contract_text("Tasks/backlog/TASK-100.md", partial)
        self.assertTrue(any("Reasoning demand" in r for r in res))
        self.assertTrue(any("Readiness" in r for r in res))

        bad_enums = (
            "# TASK-101\n\n**Status:** 🔵 Backlog\n"
            "**Task type:** Coding\n"
            "**Reasoning demand:** Extreme\n"
            "**Readiness:** MostlyReady\n"
        )
        res_enum = check_docs.validate_task_contract_text("Tasks/backlog/TASK-101.md", bad_enums)
        self.assertEqual(len(res_enum), 3)

    def test_hardcoded_model_name_rejected(self):
        hardcoded = SAMPLE_EXECUTION_TASK.replace(
            "**Reasoning demand:** Low — deterministic implementation",
            "**Reasoning demand:** Low (use Claude Haiku or GPT-4o)",
        )
        res = check_docs.validate_task_contract_text("Tasks/epics/EPIC-099/incomplete/EPIC-099C.md", hardcoded)
        self.assertTrue(any("hardcoded model name" in r for r in res), res)

    def test_draft_execution_task_cannot_be_in_progress(self):
        in_prog_draft = (
            "# EPIC-099E — Premature execution\n\n"
            "**Status:** 🟡 In progress\n"
            "**Task type:** Execution\n"
            "**Reasoning demand:** Low — simple\n"
            "**Readiness:** Draft — not ready\n"
        )
        res = check_docs.validate_task_contract_text("Tasks/epics/EPIC-099/incomplete/EPIC-099E.md", in_prog_draft)
        self.assertTrue(any("In progress while Readiness is Draft" in r for r in res), res)

    def test_execution_ready_missing_required_inputs_or_authoritative_role(self):
        no_inputs = SAMPLE_EXECUTION_TASK.replace("### 1.3 Required inputs", "### 1.3 Other notes")
        res = check_docs.validate_task_contract_text("Tasks/epics/EPIC-099/incomplete/EPIC-099C.md", no_inputs)
        self.assertTrue(any("DoR-1" in r for r in res), res)

        only_ref = SAMPLE_EXECUTION_TASK.replace("| Authoritative |", "| Reference |")
        res_ref = check_docs.validate_task_contract_text("Tasks/epics/EPIC-099/incomplete/EPIC-099C.md", only_ref)
        self.assertTrue(any("at least one Authoritative input" in r for r in res_ref), res_ref)

    def test_execution_ready_missing_scope_or_invariants(self):
        no_inv = SAMPLE_EXECUTION_TASK.replace("- **Invariants to preserve:**", "- **Notes:**")
        res = check_docs.validate_task_contract_text("Tasks/epics/EPIC-099/incomplete/EPIC-099C.md", no_inv)
        self.assertTrue(any("Invariants to preserve" in r and "DoR-2" in r for r in res), res)

    def test_execution_ready_unresolved_decision_or_missing_authority(self):
        open_q = SAMPLE_EXECUTION_TASK.replace(
            "Locked in EPIC-099B",
            "TODO: waiting for the owner on Q-024 before choosing option",
        )
        res = check_docs.validate_task_contract_text("Tasks/epics/EPIC-099/incomplete/EPIC-099C.md", open_q)
        self.assertTrue(any("DoR-4" in r for r in res), res)

        no_auth = SAMPLE_EXECUTION_TASK.replace(
            "- **Decision / authority reference:** [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md) and EPIC-099B approved design.",
            "- **Decision / authority reference:** TBD",
        )
        res_auth = check_docs.validate_task_contract_text("Tasks/epics/EPIC-099/incomplete/EPIC-099C.md", no_auth)
        self.assertTrue(any("DoR-3" in r for r in res_auth), res_auth)

    def test_execution_ready_missing_execution_plan_or_stop_conditions(self):
        no_plan = SAMPLE_EXECUTION_TASK.replace("### 4.2 Execution plan", "### 4.2 Ideas")
        res = check_docs.validate_task_contract_text("Tasks/epics/EPIC-099/incomplete/EPIC-099C.md", no_plan)
        self.assertTrue(any("DoR-5" in r for r in res), res)

        no_stop = SAMPLE_EXECUTION_TASK.replace("- **Stop conditions:**", "- **Remarks:**")
        res_stop = check_docs.validate_task_contract_text("Tasks/epics/EPIC-099/incomplete/EPIC-099C.md", no_stop)
        self.assertTrue(any("DoR-6" in r for r in res_stop), res_stop)

    def test_execution_ready_verification_matrix_and_independent_review_guards(self):
        # Fewer verification rows than acceptance criteria
        one_row = SAMPLE_EXECUTION_TASK.replace(
            "| 2 | `python3 tools/vidkit/run_tests.py` and `python3 .github/scripts/check_docs.py` | All 4 test levels and document guard exit 0 | Not done | Not done |\n",
            "",
        )
        res = check_docs.validate_task_contract_text("Tasks/epics/EPIC-099/incomplete/EPIC-099C.md", one_row)
        self.assertTrue(any("1 row(s) for 2 acceptance criteria" in r for r in res), res)

        # Executor self-certifying independent review is forbidden
        self_cert = SAMPLE_EXECUTION_TASK.replace(
            "- **Independent review:** Pending fresh reviewer context (D-070) after technical checks pass.",
            "- **Independent review:** Self-certified by executor during implementation.",
        )
        res_self = check_docs.validate_task_contract_text("Tasks/epics/EPIC-099/incomplete/EPIC-099C.md", self_cert)
        self.assertTrue(any("must not self-certify" in r for r in res_self), res_self)

        # Unreplaced template braces in a Ready task are caught
        unfilled = SAMPLE_EXECUTION_TASK.replace("two-pass FfmpegMeter.measure_all", "{the outcome}")
        res_brace = check_docs.validate_task_contract_text("Tasks/epics/EPIC-099/incomplete/EPIC-099C.md", unfilled)
        self.assertTrue(any("template placeholder" in r for r in res_brace), res_brace)

        # Vague prose Check method without backticked command in Ready Execution task is rejected
        vague_check = SAMPLE_EXECUTION_TASK.replace(
            "`python3 -m unittest tools/vidkit/tests/module/media/test_ffmpeg_meter.py`",
            "Read the file and make sure it looks right",
        )
        res_vague = check_docs.validate_task_contract_text("Tasks/epics/EPIC-099/incomplete/EPIC-099C.md", vague_check)
        self.assertTrue(any("runnable command or deterministic check in backticks" in r for r in res_vague), res_vague)


class TestCountTables(unittest.TestCase):
    def test_counts_tables_outside_code_fences_only(self):
        doc = "# T\n\n| a | b |\n| :--- | :--- |\n| 1 | 2 |\n\n```text\n| x | y |\n| :-- | :-- |\n```\n\n| c |\n|---|\n| 3 |\n"
        self.assertEqual(check_docs.count_tables(doc), 2)

    def test_sections_and_bullets_have_no_table(self):
        self.assertEqual(check_docs.count_tables("### S01\n- **A:** 1 | 2\n- **B:** x\n"), 0)


if __name__ == "__main__":
    unittest.main()
