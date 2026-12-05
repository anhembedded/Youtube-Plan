# EPIC-041G — Gỡ đường `scenes.json` khỏi các lệnh dựng (không nhãn git: dùng commit `f1d9635`)

**Status:** ✅ Done (2026-12-05)
**Task type:** Execution
**Reasoning demand:** Medium — chi tiết sau thiết kế ở EPIC-041A
**Readiness:** Ready
**Source:** Owner, chat 2026-12-04 ([D-213](../../../../Docs/Decisions/D-213_accept-pro013-timeline-epic.md))
**Risk:** 🟡 — xác định ở EPIC-041A
**Size:** L — chia G1..G3 khi làm
**Epic:** [EPIC-041](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-041E, EPIC-041F

---

## 1. Context and problem

### 1.1 Context
Một bước của [PRO-013](../../../proposal/PRO-013.md) §4. Hợp đồng chi tiết viết ở EPIC-041A.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem PRO-013 §1 | Xem PRO-013 §1 | D-211, D-213 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-013](../../../proposal/PRO-013.md) | §2, §4 | Authoritative | Accepted 2026-12-04 |
| [timeline.md](../../../../tools/vidkit/docs/modules/timeline.md) | v0.3 §4, §8, §9 | Authoritative | 2026-12-04 |

### 1.4 Scope
- **In-scope:** (G1) chuyển `examples/sample-video` và các test nền sang timeline; (G2) gỡ các lệnh chỉ dành cho `scenes.json`, đường dựng cũ trong `compose_video`, `--scenes` và `--compare`; (G3) SPEC, USAGE, TUTORIAL, kỹ năng, Vocabulary, bảng công việc.
- **Out-of-scope:** việc của các task khác trong EPIC-041; dọn các mô-đun mồ côi và nhánh phụ của bộ kiểm tra (chuyển sang [TASK-026](../../../backlog/TASK-026_vidkit-orphan-sweep-after-scenes-json.md)).
- **Invariants to preserve:** như EPIC-041A §1.4.

## 2. Evaluation criteria
Dùng D-211, D-213 của [PRO-013](../../../proposal/PRO-013.md) §2.1.

## 3. Acceptance criteria
- [x] 1. Gỡ đường `scenes.json` khỏi các lệnh dựng của `main` (D-211, D-213, C3): một dự án không có `inputs.timeline` dừng với lỗi trỏ về commit `f1d9635`, bản cuối cùng còn dựng được đường cũ (nhãn git không đẩy lên được; commit nằm vĩnh viễn trên `main`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** OPT-B của PRO-013, làm theo ba bước G1 (mẫu), G2 (gỡ lệnh và đường dựng), G3 (tài liệu).
- **Rationale:** PRO-013 §4.
- **Decision / authority reference:** D-213.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `examples/sample-video`, test nền | chuyển sang `timeline.json` | mẫu dựng được, `test_sample_project` xanh |
| 2 | `vidkit/project` | gỡ 7 lệnh, `ProjectVideoBuilder`, `--scenes`, `--compare`, `FrameDiff` | `video-build` dự án cũ báo lỗi trỏ về `f1d9635` |
| 3 | `docs/`, `.agents/skills`, `Docs/VOCABULARY` | cập nhật theo lệnh còn lại | `check_docs.py` sạch |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** thiết kế EPIC-041A chưa duyệt.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/` | gỡ `video-new`, `-pacing`, `-scenes-units`, `-scenes-split`, `-subtitles`, `-join-voice`, `-retime`; `ProjectVideoBuilder` (còn `scene_build_helpers.py`); `--scenes`/`--compare`/`--estimate` |
| `tools/vidkit/tests/` | xóa hoặc chuyển test của đường cũ; `tests/fakes/scene_file_builder.py` giữ bộ dựng từ tệp cảnh cho test mô-đun |
| `docs/SPEC.md` | mục "Gỡ đường `scenes.json`"; `VK-53`, `VK-54`, `VK-102`, `VK-109` đánh `X` |
| `docs/USAGE.md`, `TUTORIAL.md`, `modules/`, `use-vidkit`, `develop-vidkit`, Vocabulary | theo lệnh còn lại |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 run_tests.py --full` in `tools/vidkit` | all four levels `OK` | run of 2026-12-05 | Pass (see Notes) |
| 1 | `video-build` on an old AMN-8 project | error naming `timeline.json` and `f1d9635`, exit 1 | run of 2026-12-05 | Pass |
| 1 | `python3 .github/scripts/check_docs.py` | `OK` | run of 2026-12-05 | Pass |

- **Independent review:** Pending fresh reviewer context (G gỡ mã, không thêm tính năng; rà soát độc lập của EPIC-041 B..F đã làm ngày 2026-12-04).

## Notes (written when done)
- **2026-12-05, G1 (commit 483e736):** `examples/sample-video` dựng từ `timeline.json` (sáu câu thoại, mỗi câu một tệp); thêm chế độ `dry` cho `--estimate-only` và `video-storyboard` (không ghi giọng, phụ đề).
- **G2:** gỡ 7 lệnh (`video-new`, `-pacing`, `-scenes-units`, `-scenes-split`, `-subtitles`, `-join-voice`, `-retime`), `ProjectVideoBuilder` (phần dùng chung chuyển sang `scene_build_helpers.py`), `--scenes`/`--compare` của `video-frame`, `--scenes` của `video-sound` và `video-storyboard`, `--estimate`/`--rate`, `FrameDiff`. `compose_video` ném lỗi nêu commit `f1d9635` khi dự án không có timeline. Test nền dùng bộ dựng từ tệp cảnh nay ở `tests/fakes/scene_file_builder.py`; 15 tệp test và nhiều test lẻ của đường cũ bị xóa, trong đó các test dựng 12 video AMN-13/AMN-8 thật (chúng không dựng được nữa theo thiết kế).
- **G3:** SPEC có mục "Gỡ đường `scenes.json`" liệt kê từng yêu cầu bị mất hay thu hẹp; `USAGE`, `TUTORIAL` (viết lại theo mẫu timeline), kỹ năng `use-vidkit` và `develop-vidkit`, Vocabulary đã sửa.
- **Mất khả năng, ghi ở SPEC:** con trỏ lỗi `scenes.json#/...` của lớp (VK-107) chưa có cho lớp của timeline; khóa `pack` riêng của từng video (bảng `looks`, `easings`, `particle_presets`); đường `shots` (mô-đun `intent` còn nhưng chưa nối vào timeline); chữ mới không kèm hình mới (VK-103).
- **Chưa làm (chuyển sang [TASK-026](../../../backlog/TASK-026_vidkit-orphan-sweep-after-scenes-json.md)):** nhánh `scenes.json` còn trong `file_project_checker`, `file_next_step_advisor`, `json_build_manifest`; các mô-đun mồ côi (bộ căn lời, đọc kịch bản, đo nhịp, ước lượng phụ đề) chỉ còn test và bộ dựng của test dùng.
- **Kết quả:** `python3 run_tests.py --full` (unit, module, integration, regression) và `check_docs.py` sạch ngày 2026-12-05.
