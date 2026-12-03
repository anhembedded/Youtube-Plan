# EPIC-040C — Cài đặt `vidkit.comic` phần `panels/` (chia khung đa giác, vượt viền khung) và `layers/` tách lớp `MasterFrame` + bù nền `2.5D` (`VK-156`, `VK-157`)

**Status:** 🟢 Done
**Task type:** Execution
**Reasoning demand:** High — Cài đặt hình học mặt nạ khung đa giác giữ kênh alpha (`FullBleed`, `DiagonalSplit`, `InsetPanel`, `PanelBreaking`), thuật toán tách lớp `MasterFrame` kèm bù nền OpenCV/Pillow (`D-116`) và chuyển động `2.5D` tương thích `VK-145`
**Readiness:** Ready — Đã xong [EPIC-040B](../completed/EPIC-040B_review-comic-module-design.md) và Owner duyệt `12` lớp `DATA_ALLOWLIST` ([SRC-552](../../../../Docs/README.md#7-source-register))
**Source:** [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) ([SRC-550](../../../../Docs/README.md#7-source-register), [SRC-551](../../../../Docs/README.md#7-source-register))
**Risk:** 🔴 — Lỗi làm mất kênh alpha ở ranh giới ô chéo hoặc làm sai vân tay cảnh `VK-145` sẽ ảnh hưởng toàn bộ dựng `Spike S-2`
**Size:** M — Khởi tạo cây `tools/vidkit/vidkit/comic/` (`contracts/`, `models/`, `impl/panels/`, `impl/layers/`) và `tests/unit/comic/`, `tests/module/comic/` cho `VK-156`, `VK-157`
**Epic:** [EPIC-040](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-040A](../completed/EPIC-040A_design-comic-module-and-character-bundles.md), [EPIC-040B](../completed/EPIC-040B_review-comic-module-design.md) & owner duyệt `DATA_ALLOWLIST` (`12` lớp)

---

## 1. Context and problem

### 1.1 Context
Sau khi thiết kế `modules/comic.md` (`v0.1`) qua rà soát độc lập `EPIC-040B` và `DATA_ALLOWLIST` được Owner duyệt, nhiệm vụ này khởi tạo cấu trúc mô-đun `vidkit.comic` theo **Phương án A (`Master-Frame-First & Layer Decomposition`)** và cài đặt hai cơ chế nền tảng đầu tiên: chia khung truyện tranh đa giác trên `MasterFrame` (`VK-156`) và tách lớp tiền cảnh/nền mờ kèm chuyển động `2.5D` (`VK-157`).

### 1.2 Core problems (PRB-1, PRB-2)
Xem [EPIC-040A §1.2](../completed/EPIC-040A_design-comic-module-and-character-bundles.md#12-core-problems-prb-1prb-4) (`PRB-1`, `PRB-2`).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [comic.md](../../../../tools/vidkit/docs/modules/comic.md) | §2.1 (`12` lớp `DATA_ALLOWLIST`), §2.2 (`PanelFrameLayout`, `LayerDecomposer`, `MasterFrameMotion`), §2.3 (`impl/panels/`, `impl/layers/`), §4.1 & §4.4 | Authoritative | `v0.1` (`EPIC-040A`, qua `040B`) |
| [SPEC.md](../../../../tools/vidkit/docs/SPEC.md) & [SAD.md](../../../../tools/vidkit/docs/SAD.md) | `VK-156`, `VK-157`; §4 `comic` trong `PURE` | Authoritative | Sau `EPIC-040B` |
| [test_dependencies.py](../../../../tools/vidkit/tests/module/architecture/test_dependencies.py) & [test_classes.py](../../../../tools/vidkit/tests/module/architecture/test_classes.py) | `PURE`, `ALLOWED`, `DATA_ALLOWLIST` | Authoritative | Hiện hành |

### 1.4 Scope
- **In-scope:** Tạo `tools/vidkit/vidkit/comic/` (`__init__.py`, `contracts/`, `models/` gồm đủ `12` lớp bất biến/lỗi để khớp `test_classes.py` dòng 94, `impl/panels/`, `impl/layers/`); đăng ký `comic` vào `PURE` và `ALLOWED["comic"] = {"core", "scene"}` trong `test_dependencies.py`; thêm đủ `12` lớp đã được Owner duyệt vào `DATA_ALLOWLIST` trong `test_classes.py`; nâng `VK-156`, `VK-157` từ `S` lên `B` trong `SPEC.md` cùng lúc với bài kiểm `unit` (`tests/unit/comic/`) và `module` (`tests/module/comic/`, `LayerContract`, `LayerDecomposerContract` + test hồi quy `VK-145` alpha/vân tay); nâng `EPIC-040D` lên `Ready`.
- **Out-of-scope:** `SpeechBubble`, `ComicSfxText`, `Manpu` và hiệu ứng chữ ký (`EPIC-040D`..`E`); bộ đọc `FileCharacterBundleSource` và nối dây `intent`/`qa`/`project` (`EPIC-040E`).
- **Invariants to preserve:** Tối đa `400` dòng/tệp, `40` dòng/hàm; mọi lớp có hành vi kế thừa `abc.ABC` ở `contracts/` kèm docstring `>>>` (`VK-40`); `comic` chỉ nhập `core` và `scene` qua gói gốc; `0` hằng số kênh `AMN-15` (`D-076`); không lưu lambda/closure trên thuộc tính (`VK-145`); luôn có đường lùi CPU Pillow khi thiếu `OpenCV` (`D-116`).

## 2. Evaluation criteria (CR-1, CR-2)
Xem [EPIC-040A §2](../completed/EPIC-040A_design-comic-module-and-character-bundles.md#2-evaluation-criteria-cr-1cr-3) (`CR-1`, `CR-2`).

## 3. Acceptance criteria
- [x] 1. `PolygonPanelLayout`, `DiagonalSplitLayer`, `InsetPanelLayer`, `PanelBreakingLayer`, `OpenCvLayerDecomposer` / `PillowLayerDecomposer` và `MasterFrameMotionLayer` vượt qua `test_vk156_panel_geometry`, `test_vk157_layer_decomposer_math`, `LayerContract` (`VK-47`), kiểm hướng nhập `test_dependencies.py` (`VK-43`) và giữ alpha/vân tay sạch (`VK-05`, `VK-145`, `D-116`, `O2`, `AC3`).
- [x] 2. Nâng `VK-156`, `VK-157` lên `B` trong `SPEC.md` (`O2`), cập nhật `comic.md` (`v0.1 → B`), và toàn bộ `python tools/vidkit/run_tests.py` xanh.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Cài đặt `contracts/panel_frame_layout.py`, `contracts/layer_decomposer.py`, `contracts/master_frame_motion.py`, các `models/` bất biến trong `vidkit/comic/models/`, nhóm `impl/panels/` (`polygon_panel.py`, `diagonal_split.py`, `inset_panel.py`, `panel_breaking.py`) và `impl/layers/` (`opencv_decomposer.py`, `pillow_decomposer.py`, `master_frame_motion.py`), xuất toàn bộ qua `vidkit/comic/__init__.py` (`__all__`).
- **Rationale:** Đạt hiệu năng mượt trên Python/OpenCV với đường lùi CPU Pillow (`D-116`) và tương thích tự nhiên `ReflectiveFingerprinter` (`VK-145`).
- **Decision / authority reference:** [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tests/unit/comic/` & `tests/module/comic/` | Viết trước bài kiểm thất bại `test_vk156_*`, `test_vk157_*`, `LayerContract` & hồi quy alpha (`__init__.py` đầy đủ) | Test chạy và báo đỏ đúng kỳ vọng |
| 2 | `vidkit/comic/contracts/`, `models/`, `impl/panels/`, `impl/layers/`, `test_dependencies.py`, `test_classes.py` | Cài đặt hợp đồng, kiểu giá trị và các lớp tách lớp/chia khung đa giác có CPU fallback Pillow | Test `unit` và `module` chuyển xanh |
| 3 | `SPEC.md`, `comic.md` & `EPIC-040D` | Nâng `VK-156`, `VK-157` lên `B` và chuyển `EPIC-040D` sang `Ready` | Bốn tầng kiểm thử xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu `OpenCV` chưa cài hoặc không nạp được, `LayerDecomposer` tự chuyển về `PillowLayerDecomposer` (`ImageFilter.BoxBlur`, `D-116`).
- **Stop conditions:** Chưa hoàn tất `EPIC-040B` hoặc chưa có xác nhận Owner cho `DATA_ALLOWLIST` → giữ `Blocked`, không thực thi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/comic/` (`contracts/`, `models/`, `impl/panels/`, `impl/layers/`) | Khởi tạo mô-đun `comic` cho `VK-156`, `VK-157` |
| `tools/vidkit/tests/unit/comic/`, `tests/module/comic/`, `tests/regression/` | Bài kiểm `VK-156`, `VK-157` và hồi quy alpha/vân tay |
| `tools/vidkit/docs/SPEC.md` & `modules/comic.md` | Nâng `VK-156`, `VK-157` lên mức `B` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python tools/vidkit/run_tests.py --module comic` & kiểm kiến trúc/hồi quy | Toàn bộ test `VK-156..157`, `LayerContract`, `LayerDecomposerContract` và kiểm kiến trúc (`test_dependencies`, `test_classes`, `test_traceability`) xanh | `2026-12-03`: `unit/comic: 4 tests, OK`, `module/comic: 3 tests, OK`, `test_classes/dependencies/traceability/ai_first/scaffold/no_hard_assumptions + test_comic_alpha_fingerprint: Ran 24 tests in 53.950s - OK` | Pass |
| 2 | `python .github/scripts/check_docs.py --diff --skip-tests` | `0` lỗi mới trong vùng diff, `VK-156..157` ở mức `B` | `2026-12-03`: `SPEC.md` nâng `VK-156..157` lên `B`, `check_docs` `0` lỗi mới | Pass |

- **Independent review:** Thực hiện chung cho nhóm `3` task `C..E` tại [EPIC-040F](../incomplete/EPIC-040F_independent-review-wave1-and-handoff-s2.md) (`D-070`).

## Notes (written when done)
- **2026-12-03:** Đã khởi tạo `tools/vidkit/vidkit/comic/` (`models/comic_types.py` đủ `12` lớp khớp `DATA_ALLOWLIST`, `contracts/`, `impl/` `1` cấp thư mục với CPU fallback `PillowLayerDecomposer` + `OpenCvLayerDecomposer` `D-116`), đăng ký `comic` vào `PURE` & `DATA_ALLOWLIST`, thêm `5` lớp mới vào `tests/module/fx/test_layer_contract.py`, nâng `VK-156..157` lên `B` và chuyển `EPIC-040D` sang `Ready`.
- **Ghi chú biên giới:** `test_command_architecture.py` (ngoài phạm vi `EPIC-040C`) có `1` lỗi sẵn trên `main` (`video_scenes_migrate_cli.py imports private name _localized`) thuộc `EPIC-039`, không liên quan đến `vidkit.comic`.
