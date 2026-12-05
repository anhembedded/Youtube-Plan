# EPIC-042D — Cài đặt `PRO-014` (`DiagonalSplit` động, `PanelExpansion`, `4` manga FX) trong `vidkit.comic` & `timeline.json`

**Status:** ✅ Done (2026-12-05)
**Task type:** Execution
**Reasoning demand:** High — Mở rộng `vidkit.comic` thuần Python, giữ nguyên `SAD §4`, `DATA_ALLOWLIST` và `4` tầng test
**Readiness:** Ready — Đã có SPEC `VK-170..171` (`EPIC-042B`) và Owner đã duyệt `SplitKeyframe` trong `DATA_ALLOWLIST` (`2026-12-05`)
**Source:** Owner (`2026-12-05`, [PRO-014](../../../proposal/PRO-014.md), [D-214](../../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md))
**Risk:** 🟡 — Cần giữ tương thích ngược với cảnh `Spike S-2` và `100%` test `vidkit` hiện có
**Size:** M — Mở rộng `diagonal_split.py`, `signature_fx.py`, `intent/` và `timeline/` + test `4` tầng
**Epic:** [EPIC-042](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-042B](../completed/EPIC-042B_design-episode-learning-contract-and-pro014-motion-spec.md)

---

## 1. Context and problem
### 1.1 Context
Thực thi `Workstream A` ([PRO-014](../../../proposal/PRO-014.md)): nâng cấp `DiagonalSplitLayer` hỗ trợ keyframe trượt/mở rộng toàn màn hình (`PanelExpansion`), nâng cấp `SpeedLinesLayer` thành `radial_focus_lines` có fade/taper tập trung vật thể, và bổ sung `vertical_gloom_lines`, `directional_speed_lines`, `impact_burst` vào `comic-fx` + trình biên dịch `timeline.json`.

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-014](../../../proposal/PRO-014.md) | §2–§3 (`OPT-B`: `DiagonalSplit` động + `4` manga FX) | Authoritative | `Accepted` (`D-214`) |
| [comic.md](../../../../tools/vidkit/docs/modules/comic.md) | §2.1 (`SplitKeyframe`), §4.5 (`VK-170..171`) | Authoritative | `v0.5` (`EPIC-042B`) |
| [KEYS.md](../../../../tools/vidkit/docs/fx/KEYS.md) | `comic-fx`, `comic-panel.split_keys` | Authoritative | `EPIC-042B` |
| [diagonal_split.py](../../../../tools/vidkit/vidkit/comic/impl/diagonal_split.py) | `DiagonalSplitLayer` | Authoritative | `EPIC-040C` |
| [signature_fx.py](../../../../tools/vidkit/vidkit/comic/impl/signature_fx.py) | `SpeedLinesLayer`, `ImpactFrameLayer`, `ColorShiftLayer`, `DeadpanHoldLayer` | Authoritative | `EPIC-040E` |

### 1.4 Scope
- **In-scope:** (1) Thêm `SplitKeyframe` (`comic_types.py`, `DATA_ALLOWLIST`); (2) Mở rộng `DiagonalSplitLayer` hỗ trợ `split_keys` nội suy theo `t - span.start` (`VK-170`); (3) Nâng cấp `signature_fx.py` thêm `RadialFocusLinesLayer`, `VerticalGloomLinesLayer`, `DirectionalSpeedLinesLayer`, `ImpactBurstLayer` (`VK-171`); (4) Nối dây `fx_keys_comic.py`, `comic_factories.py`, regenerate `KEYS.md`/`schema`, nâng `VK-170..171` lên `B` trong `SPEC.md`; (5) Viết unit + module + integration tests (`run_tests.py`).
- **Out-of-scope:** Chưa đồng bộ file `Pilot 01` thật (`EPIC-042F`), chưa sửa `TPL-01..08` (`EPIC-042E`).
- **Invariants to preserve:** `comic` giữ nguyên `PURE` (`core`, `scene` only); tọa độ `0..1`, thời gian giây tường minh; tương thích ngược `100%` với `Spike S-2` và toàn bộ test hiện có.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | `DiagonalSplitLayer.split_keys` tất định & tương thích ngược | Nội suy đúng `linear`/`ease_in`/`ease_out`/`ease_in_out`; tắt gutter ở `0.0`/`1.0`; giữ nguyên chữ ký tĩnh cũ | `VK-170` |
| CR-2 | Đủ `4` biến thể manga FX & bảo vệ thoại | Đủ `radial_focus_lines`, `gloom_lines`, `directional_lines`, `impact_burst` với fade/taper/`disruptive` trong `SplitAttentionRule` | `VK-171`, `R-44` |

## 3. Acceptance criteria
- [x] 1. `DiagonalSplitLayer` hỗ trợ chuyển động `(split_top_x, split_bottom_x)` theo `t` từ `timeline.json` (dựng được chuỗi *Diagonal Panel Reveal → Panel Expansion*; `VK-156`, `VK-170`, `D-211`, `D-214`).
- [x] 2. `comic-fx` hỗ trợ đủ `4` biến thể nét cảm xúc manga (`radial_focus_lines`, `gloom_lines`, `directional_lines`, `impact_burst`) với `opacity`/fade/taper và tuân thủ `LINT-COMIC-SPLIT-ATTENTION` (`VK-159`, `VK-161`, `VK-171`, `R-44`).
- [x] 3. Chạy `python tools/vidkit/run_tests.py` (`4` tầng + kiến trúc) và `check_docs.py` đạt `100%` xanh (`A40`, `D-214`).

## 4. Approach
### 4.1 Selected solution
- **Locked option / approach:** `PRO-014 OPT-B` — mở rộng trực tiếp `DiagonalSplitLayer` (`split_keys`) và `comic-fx` (`signature_fx.py`, `comic_factories.py`, `fx_keys_comic.py`).
- **Rationale:** Tái sử dụng `100%` `vidkit.comic` & `timeline/1`, không sinh class trùng.
- **Decision / authority reference:** [D-214](../../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md), [EPIC-042B](../completed/EPIC-042B_design-episode-learning-contract-and-pro014-motion-spec.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `comic_types.py`, `diagonal_split.py`, `signature_fx.py`, `comic/__init__.py` | Thêm `SplitKeyframe`, `split_keys` & `4` lớp manga FX | Lớp thuần `PURE` + doctest `>>>` |
| 2 | `fx_keys_comic.py`, `comic_factories.py`, `test_classes.py`, `SPEC.md` | Nối dây `timeline.json`/`scenes.json`, cập nhật `DATA_ALLOWLIST` & `VK-170..171` mức `B` | Khóa & kiến trúc đồng bộ |
| 3 | `tests/unit/comic/`, `tests/integration/project/`, `run_tests.py`, `check_docs.py` | Viết test `VK-170..171` & chạy full `run_tests.py` + `check_docs.py` | `100%` xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu `test_ai_first_capabilities.py` yêu cầu regen `KEYS.md`/`schema`, chạy lại generator của `vidkit` để khớp `100%`.
- **Stop conditions:** Bất kỳ test kiến trúc (`test_dependencies.py`, `test_classes.py`, `test_traceability.py`) đỏ mà không phải do thiếu đăng ký hợp lệ → dừng báo cáo.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/comic/` | `SplitKeyframe`, `DiagonalSplitLayer.split_keys`, `4` lớp manga FX |
| `tools/vidkit/vidkit/project/` & `tests/` | `fx_keys_comic.py`, `comic_factories.py`, `test_classes.py`, unit & integration tests |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python tools/vidkit/run_tests.py --module comic` + `test_vk170_animated_diagonal_split` | Pass | `unit/comic`: `17` OK, `module/comic`: `3` OK (`2026-12-05`) | Pass |
| 2 | `test_vk171_manga_fx_variants` + `test_layer_contract.py` + `SplitAttentionRule` | Pass | `test_vk171`: OK; `test_layer_contract`: `3/3` OK (`2026-12-05`) | Pass |
| 3 | `module/architecture`, `test_scene_schema`, `test_scene_key_catalogue`, `check_docs.py` | Pass | `architecture`: `26/26` OK; `scene_schema`/`catalogue`: `7/7` OK; `check_docs.py`: `0` lỗi (`2026-12-05`) | Pass |

- **Independent review:** **CONDITIONAL PASS → Fixed** (`0 Blocking`, `2 Needs fixing`, `3 Minor` — đã sửa trọn vẹn cả `5` điểm trong `comic_types.py`, `diagonal_split.py`, `comic/__init__.py`, `comic_factories.py` và bổ sung test kiểm tra `easing`/`from_mapping`; rà soát bởi subagent `research` `192338fd`, `2026-12-05`).

## Notes
- **2026-12-05** — Hoàn tất `EPIC-042D` (`PRO-014 OPT-B`, `VK-170..171`): `DiagonalSplitLayer.split_keys` + `4` biến thể manga FX trong `manga_fx.py` + nối dây `comic_factories.py` / `fx_keys_comic.py` + regen `KEYS.md`/`scene.schema.json`/`scenes.schema.json`. Sẵn sàng ghép lên `Pilot 01` tại `EPIC-042F`.
