# EPIC-040D — Cài đặt `vidkit.comic` phần `speech/` (bong bóng thoại bật đồng bộ & chữ `SFX`) và `fx/` (neo `Manpu` theo đầu `U` & hiệu ứng chữ ký cốt lõi) (`VK-158`, `VK-159`)

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** High — Dựng/bật bong bóng thoại trả đúng hộp bao `bounds(t)` cho `TextOverlapRule`, đồng bộ track thoại tách rời (`CH-6`), và neo ký hiệu `Manpu` theo đơn vị đầu `U` trên `MasterFrame`
**Readiness:** Ready — Đã hoàn tất [EPIC-040C](../completed/EPIC-040C_implement-panels-and-ground-line-scaler.md) (`VK-156`, `VK-157` mức `B`)
**Source:** [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) ([SRC-550](../../../../Docs/README.md#7-source-register), [SRC-551](../../../../Docs/README.md#7-source-register))
**Risk:** 🔴 — Bong bóng thoại tính sai hộp bao hoặc gán nhãn sai `ComicMotionTag` sẽ làm hỏng kiểm tra chồng chữ/split-attention của `qa`
**Size:** M — Cài đặt `impl/speech/` và `impl/fx/` cùng bài kiểm `unit`/`module` cho `VK-158`, `VK-159`
**Epic:** [EPIC-040](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-040C](../completed/EPIC-040C_implement-panels-and-ground-line-scaler.md)

---

## 1. Context and problem

### 1.1 Context
Tiếp nối `EPIC-040C`, nhiệm vụ này cài đặt hai nhánh lõi còn lại trong `vidkit.comic`:
- `impl/speech/`: `VectorSpeechBubbleLayer` (`6` kiểu `normal`, `spiky_shout`, `dashed_whisper`, `cloud_thought`, `hesitation`, `deadpan_minimal`), `ExtractedBubbleOverlayLayer` (bật/nảy bong bóng tách sẵn từ `MasterFrame`) và chữ tượng thanh `ComicSfxTextLayer` (`SPLASH!`, `TAP!`).
- `impl/fx/`: `ManpuOverlayLayer` (neo theo tọa độ đầu `U` trên `MasterFrame`) cùng `4` hiệu ứng chữ ký cốt lõi cho `S-2` (`SpeedLinesLayer`, `ImpactFrameLayer`, `ColorShiftLayer`, `DeadpanHoldLayer`).

### 1.2 Core problems (PRB-2, PRB-3)
Xem [EPIC-040A §1.2](../completed/EPIC-040A_design-comic-module-and-character-bundles.md#12-core-problems-prb-1prb-4) (`PRB-2`, `PRB-3`).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [comic.md](../../../../tools/vidkit/docs/modules/comic.md) | §2.2 (`ComicSpeechRenderer`, `ComicFxEffect`), §2.3 (`impl/speech/`, `impl/fx/`) và §4.2 (công thức `Manpu` theo `U`) | Authoritative | Sau `EPIC-040C` |
| [SPEC.md](../../../../tools/vidkit/docs/SPEC.md) | `VK-158`, `VK-159` | Authoritative | Sau `EPIC-040C` |

### 1.4 Scope
- **In-scope:** Cài đặt `contracts/comic_speech_renderer.py`, `contracts/comic_fx_effect.py`, toàn bộ lớp trong `impl/speech/` và `impl/fx/`, xuất qua `vidkit/comic/__init__.py`, viết đầy đủ bài kiểm cho `VK-158`, `VK-159` (`LayerContract`, `bounds(t)`, `text_content()`, `comic_tag()`), nâng hai mã này lên `B` trong `SPEC.md`, và nâng `EPIC-040E` lên `Ready`.
- **Out-of-scope:** Bộ nạp đĩa `FileCharacterBundleSource`, luật lint `LINT-COMIC-SPLIT-ATTENTION`, nối dây `intent`/`project` và tạo thư mục `characters/gemma/`, `cap/` (`EPIC-040E`).
- **Invariants to preserve:** Tuân thủ giới hạn `400` dòng/tệp, `40` dòng/hàm, `ABC` tại `contracts/`, không hằng số riêng của kênh (`D-076`), giữ nguyên kênh alpha khi ghép lớp trong suốt (`VK-05`), không lambda/closure trên thuộc tính (`VK-145`).

## 2. Evaluation criteria (CR-1, CR-2)
Xem [EPIC-040A §2](../completed/EPIC-040A_design-comic-module-and-character-bundles.md#2-evaluation-criteria-cr-1cr-3) (`CR-1`, `CR-2`).

## 3. Acceptance criteria
- [ ] 1. `VectorSpeechBubbleLayer`, `ExtractedBubbleOverlayLayer` và `ComicSfxTextLayer` trả đúng `bounds(t)`, `text_content()`, `comic_tag()`; `ManpuOverlayLayer` đặt tâm chính xác theo công thức `U` (§4.2 `comic.md`) và các lớp `fx` (`SpeedLines`, `ImpactFrame`, `ColorShift`, `DeadpanHold`) vượt qua `LayerContract` (`VK-158`, `VK-159`, `O2`, `AC3`, `A38`, `R-44`, `D-207`).
- [ ] 2. Nâng `VK-158`, `VK-159` lên `B` trong `SPEC.md` (`O2`) và toàn bộ `python tools/vidkit/run_tests.py` chạy xanh.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Cài đặt `impl/speech/` (`vector_speech_bubble.py`, `extracted_bubble_overlay.py`, `comic_sfx_text.py`) và `impl/fx/` (`manpu_overlay.py`, `speed_lines.py`, `impact_frame.py`, `color_shift.py`, `deadpan_hold.py`) theo hợp đồng tại `tools/vidkit/docs/modules/comic.md`.
- **Rationale:** Bảo đảm tách lớp bong bóng/FX giữ nguyên chất lượng đồ họa của `MasterFrame` và cung cấp siêu dữ liệu chính xác cho `qa`.
- **Decision / authority reference:** [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tests/unit/comic/` & `tests/module/comic/` | Viết trước bài kiểm thất bại `test_vk158_speech_bubble_bounds`, `test_vk159_manpu_head_u_anchor` & `LayerContract` | Test báo đỏ trước khi viết mã |
| 2 | `vidkit/comic/impl/speech/` & `impl/fx/` | Cài đặt `SpeechBubble`, `ExtractedBubbleOverlay`, `ComicSfxText`, `ManpuOverlay` và `4` FX chữ ký | Test chuyển xanh |
| 3 | `SPEC.md` & `EPIC-040E` | Nâng `VK-158`, `VK-159` lên `B` và mở `Ready` cho `EPIC-040E` | Bốn tầng test xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Tự xuống dòng văn bản trong `VectorSpeechBubbleLayer` qua bộ vẽ chữ sẵn có của `core`.
- **Stop conditions:** Chưa hoàn tất `EPIC-040C` → giữ `Blocked`, không thực thi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/comic/impl/speech/`, `impl/fx/` | Cài đặt bong bóng thoại, chữ `SFX`, `Manpu` và hiệu ứng chữ ký |
| `tools/vidkit/tests/unit/comic/`, `tests/module/comic/` | Bài kiểm cho `VK-158`, `VK-159` |
| `tools/vidkit/docs/SPEC.md` | Nâng `VK-158`, `VK-159` lên `B` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python tools/vidkit/run_tests.py --module comic` & `python -m unittest discover -s tools/vidkit/tests/module/architecture -t tools/vidkit` | Toàn bộ bài kiểm `VK-158`, `VK-159`, `LayerContract` và kiểm kiến trúc đạt | Not done | Not done |
| 2 | `python tools/vidkit/run_tests.py --full` | Cả `4` tầng test xanh | Not done | Not done |

- **Independent review:** Thực hiện tại [EPIC-040F](EPIC-040F_independent-review-wave1-and-handoff-s2.md) (`D-070`).
