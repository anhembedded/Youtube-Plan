# EPIC-057C3 — Continuous visual shot xuyên beat thoại & pha liên tục `comic`

**Status:** 🔵 Planned
**Task type:** Execution
**Reasoning demand:** High — thiết kế và cài đặt `span_offset`/`total_seconds` cho chuỗi clip video cùng shot và `MasterFrameMotionLayer`, kèm contact sheet `>= 3 fps`.
**Readiness:** Ready — `D-251` đã được owner duyệt (`OPT-B`, 2026-12-30).
**Source:** [D-251](../../../../Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md) §3 (`EPIC-057C3`).
**Risk:** 🔴 — thay đổi cách biên dịch chuỗi clip cùng master trong `SceneEditCompiler`.
**Size:** L — chạm `timeline`, `fx`, `comic`, tests và contact sheet kiểm chứng.
**Epic:** [README.md](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-057C2](EPIC-057C2_origin-parallax-and-default-cut.md)

---

## 1. Context and problem
### 1.1 Context
Giải quyết triệt để `RF-01`, `RF-02`, `RF-10`, và `RF-23`: một ảnh master (`+ depth_stack + camera`) sống xuyên suốt nhiều beat thoại dùng chung một đồng hồ (`span_offset` + `total_seconds`, giống cách `overlay` đang hoạt động), và `MasterFrameMotionLayer` giữ liên tục pha `sin()` qua biên cắt.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Dẫn chiếu `RF-01`, `RF-02`, `RF-10`, `RF-23` tại [Editor-Intuition-Audit.md](../../../../Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md) | Xem `D-251` §1 & §3 | `scene_edit_compiler.py`, `cinematic_fullbleed.py`, `master_frame_motion.py` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md` | §3 `EPIC-057C3` | Authoritative | Accepted 2026-12-30 |
| `tools/vidkit/vidkit/timeline/impl/scene_edit_compiler.py` | `_overlay`, `_scene` | Authoritative | Sau `EPIC-057C2` |
| `tools/vidkit/vidkit/fx/impl/cinematic_fullbleed.py` | `camera_progress`, `CinematicTypography` | Authoritative | Sau `EPIC-057C1` |
| `tools/vidkit/vidkit/comic/impl/master_frame_motion.py` | `MasterFrameMotionLayer.draw` | Authoritative | Working tree 2026-12-30 |

### 1.4 Scope
- **In-scope:** Hỗ trợ `span_offset` + `total_seconds` cho `CinematicFullbleed` và `MasterFrameMotionLayer`; `SceneEditCompiler` tính và truyền `span_offset`/`total_seconds` cho chuỗi clip cùng shot; cập nhật `USAGE.md`; render contact sheet `>= 3 fps` trên tài sản thật.
- **Out-of-scope:** Hợp nhất cú pháp `FX-02` vs `cinematic-fullbleed` (`RF-06`, deferred).
- **Invariants to preserve:** `core`/`scene`/`fx` thuần; không thêm node container mới phá vỡ `SAD.md`.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đổi độ dài 1 beat giữa shot không reset camera/parallax | Giá trị `camera_progress` và `depth_offsets` liên tục tại biên giữa 2 beat | `RF-01`, `RF-10`, `PRB-1` |
| CR-2 | `MasterFrameMotionLayer` giữ pha `sin()` xuyên clip | Pha cuối clip 1 khớp pha đầu clip 2 cùng `plate` | `RF-23`, `PRB-1` |

## 3. Acceptance criteria
- [ ] 1. `CinematicFullbleed` nhận `span_offset` và `total_seconds`; `camera_progress()` chạy trên đồng hồ của cả shot thay vì reset mỗi clip (`RF-01`, `RF-02`, `RF-10`, `CR-1`).
- [ ] 2. `SceneEditCompiler` tự tính và gắn `span_offset`/`total_seconds` cho chuỗi clip video cùng shot (`RF-01`, `CR-1`).
- [ ] 3. `MasterFrameMotionLayer` nhận `span_offset` để giữ liên tục pha `breath`/`bob`/`parallax` qua biên (`RF-23`, `CR-2`).
- [ ] 4. Xuất và kiểm mắt contact sheet `>= 3 fps` trên tài sản thật xác nhận không giật/snap ở biên (`CR-1`, `CR-2`).

## 4. Approach
### 4.1 Selected solution
- **Locked option / approach:** `D-251` (`OPT-B`, slice `EPIC-057C3`) — tái dùng đúng pattern `span_offset` + `total_seconds` đã chạy tốt ở `overlay` / `CinematicTypography`.
- **Rationale:** Giữ nguyên kiến trúc thuần `scene`/`fx`, ít rủi ro nhất mà vẫn đạt đúng trực giác continuous shot của editor.
- **Decision / authority reference:** [D-251](../../../../Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `cinematic_fullbleed.py`, `cinematic_factory.py` | Thêm `span_offset`/`total_seconds` cho `camera_progress` | 1 đồng hồ liên tục xuyên shot |
| 2 | `scene_edit_compiler.py` | Gắn `span_offset`/`total_seconds` khi nhóm clip kề nhau cùng shot | Không còn reset ở biên beat |
| 3 | `master_frame_motion.py` + `comic_factories.py` | Thêm `span_offset` cho `dt` | Không reset pha `sin()` |
| 4 | Contact sheet `>= 3 fps` + `USAGE.md` | Render và kiểm chứng hình ảnh thật | Sẵn sàng cho `EPIC-057D` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** Phát hiện `cinematic_fullbleed.py` vượt giới hạn `400` dòng/`40` dòng hàm mà cần tách file ngoài kế hoạch.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `scene_edit_compiler.py`, `cinematic_fullbleed.py`, `master_frame_motion.py`, `USAGE.md`, tests, contact sheet | Cài đặt continuous shot & pha comic |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `$env:OPENBLAS_NUM_THREADS="1"; python -m unittest tests.module.project.test_cinematic_camera` | Pass đồng hồ liên tục xuyên beat | Not done | Not done |
| 2 | `$env:OPENBLAS_NUM_THREADS="1"; python -m unittest tests.unit.timeline` | Pass `span_offset`/`total_seconds` | Not done | Not done |
| 3 | `$env:OPENBLAS_NUM_THREADS="1"; python -m unittest tests.unit.comic` | Pass giữ pha `sin()` | Not done | Not done |
| 4 | Kiểm tra trực quan contact sheet `>= 3 fps` trên tài sản thật | Không giật/snap ở biên | Not done | Not done |

- **Independent review:** Chuyển sang [EPIC-057D](EPIC-057D_redesign-pattern-review.md).

## Notes (written when done)
Chưa thực hiện.
