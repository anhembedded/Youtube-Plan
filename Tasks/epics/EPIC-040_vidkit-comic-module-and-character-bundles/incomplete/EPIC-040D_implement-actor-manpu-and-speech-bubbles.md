# EPIC-040D — Cài đặt `vidkit.comic` phần `actor/` (ghép pose, biểu cảm, neo `Manpu` theo đầu `U`) và `speech/` (bong bóng thoại biến thiên & chữ `SFX`) (`VK-158`, `VK-159`)

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** High — Định vị chính xác lớp biểu cảm và ký hiệu `Manpu` theo đơn vị giải phẫu đầu `U` của từng nhân vật, đồng thời dựng đa giác bong bóng thoại co giãn đuôi và chữ tượng thanh
**Readiness:** Draft — chờ hoàn tất [EPIC-040C](EPIC-040C_implement-panels-and-ground-line-scaler.md)
**Source:** [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) ([SRC-550](../../../../Docs/README.md#7-source-register))
**Risk:** 🔴 — Bong bóng thoại tính sai hộp bao sẽ làm hỏng kiểm tra chồng chữ của `qa` hoặc tràn ra ngoài vùng an toàn
**Size:** M — Cài đặt `impl/actor/` và `impl/speech/` cùng bài kiểm `unit`/`module` cho `VK-158`, `VK-159`
**Epic:** [EPIC-040](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-040C](EPIC-040C_implement-panels-and-ground-line-scaler.md)

---

## 1. Context and problem

### 1.1 Context
Tiếp nối `EPIC-040C`, nhiệm vụ này cài đặt diễn viên cắt lớp (`ComicActor`) có khả năng tự gắn ký hiệu cảm xúc (*manpu*: giọt mồ hôi, dấu hỏi, gân giận, tia lóe) theo đơn vị đầu `U` và hệ thống bong bóng thoại động (`normal`, `spiky_shout`, `dashed_whisper`, `cloud_thought`, `hesitation`) cùng chữ tượng thanh `ComicSfxText` (`SPLASH!`).

### 1.2 Core problems (PRB-1, PRB-2)
Xem [EPIC-040A §1.2](EPIC-040A_design-comic-module-and-character-bundles.md#12-core-problems-prb-1prb-4) (`PRB-1`, `PRB-2`).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/modules/comic.md` | Đặc tả `impl/actor/` và `impl/speech/` (điền bởi `EPIC-040A`) | Authoritative | Sau `EPIC-040B` |
| [SPEC.md](../../../../tools/vidkit/docs/SPEC.md) | `VK-158`, `VK-159` | Authoritative | Sau `EPIC-040C` |

### 1.4 Scope
- **In-scope:** Cài đặt `impl/actor/` và `impl/speech/` trong `tools/vidkit/vidkit/comic/`, viết đầy đủ bài kiểm cho `VK-158`, `VK-159`, nâng hai mã này lên `B` trong `SPEC.md`, bảo đảm `bounds(t)` và `text` báo chính xác cho `TextOverlapRule` và `video-frame --info`, nâng `EPIC-040E` lên `Ready`.
- **Out-of-scope:** Kho hiệu ứng chữ ký, nối dây `intent`/`project` và tạo thư mục `characters/gemma/`, `cap/` (`EPIC-040E`).
- **Invariants to preserve:** Tuân thủ giới hạn `400` dòng/tệp, `40` dòng/hàm, `ABC` tại `contracts/`, không hằng số riêng của kênh (`D-076`), giữ nguyên kênh alpha khi ghép lớp trong suốt (`VK-05`).

## 2. Evaluation criteria (CR-1, CR-2)
Xem [EPIC-040A §2](EPIC-040A_design-comic-module-and-character-bundles.md#2-evaluation-criteria-cr-1cr-3) (`CR-1`, `CR-2`).

## 3. Acceptance criteria
- [ ] 1. `ComicActor` ghép đúng tư thế + biểu cảm + điểm neo `Manpu` theo đơn vị `U`; `SpeechBubble` (`5` kiểu) và `ComicSfxText` trả `bounds(t)` khớp vùng mực thực tế (`VK-158`, `VK-159`, `O2`, `AC3`, `A38`, `R-44`, `R-47`, `D-207`).
- [ ] 2. Nâng `VK-158`, `VK-159` lên `B` trong `SPEC.md` (`O2`) và toàn bộ `python tools/vidkit/run_tests.py` chạy xanh.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Điền cụ thể tên lớp/tệp từ `modules/comic.md` ở cuối `EPIC-040A` trước khi chuyển sang `Ready`.
- **Rationale:** Bảo đảm thực thi chính xác theo hợp đồng đã duyệt.
- **Decision / authority reference:** [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tests/unit/comic/` & `tests/module/comic/` | Viết bài kiểm thất bại trước cho `VK-158`, `VK-159` | Test báo đỏ trước khi viết mã |
| 2 | `vidkit/comic/impl/actor/` & `impl/speech/` | Cài đặt `ComicActor`, neo `Manpu`, `SpeechBubble` và `ComicSfxText` | Test chuyển xanh |
| 3 | `SPEC.md` & `EPIC-040E` | Nâng `VK-158`, `VK-159` lên `B` và mở `Ready` cho `EPIC-040E` | Bốn tầng test xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Tự xuống dòng văn bản trong bong bóng thoại qua bộ vẽ chữ sẵn có của `core`.
- **Stop conditions:** Chưa hoàn tất `EPIC-040C` → giữ `Draft`, không thực thi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/comic/impl/actor/`, `impl/speech/` | Cài đặt diễn viên truyện tranh và bong bóng thoại/SFX |
| `tools/vidkit/tests/unit/comic/`, `tests/module/comic/` | Bài kiểm cho `VK-158`, `VK-159` |
| `tools/vidkit/docs/SPEC.md` | Nâng `VK-158`, `VK-159` lên `B` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python tools/vidkit/run_tests.py --only unit,module` | Toàn bộ bài kiểm `VK-158`, `VK-159` và hợp đồng `Layer` đạt | Not done | Not done |
| 2 | `python tools/vidkit/run_tests.py` | Cả `4` tầng test xanh | Not done | Not done |

- **Independent review:** Thực hiện tại [EPIC-040F](EPIC-040F_independent-review-wave1-and-handoff-s2.md) (`D-070`).
