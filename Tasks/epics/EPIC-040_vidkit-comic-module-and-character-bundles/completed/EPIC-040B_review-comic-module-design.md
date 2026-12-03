# EPIC-040B — Rà soát độc lập thiết kế mô-đun `vidkit.comic` và hợp đồng `EPIC-040C..E` (`D-070`)

**Status:** 🟢 Done
**Task type:** Review
**Reasoning demand:** Medium — Kiểm toán độc lập thiết kế mô-đun `comic.md` đối chiếu `SAD`, `SPEC`, quy tắc mã `vidkit` và đặc tả `Spike S-2` trước khi viết mã
**Readiness:** Ready — Đã hoàn tất [EPIC-040A](../completed/EPIC-040A_design-comic-module-and-character-bundles.md) (`modules/comic.md` `v0.1`, `SAD.md`, `SPEC.md` `VK-156..161`, `CONTRACTS.md` và DoR `EPIC-040C..E`)
**Source:** Quy định rà soát độc lập thiết kế mô-đun mới ([D-070](../../../../Docs/README.md#4-decision-log), [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md))
**Risk:** 🔴 — Bỏ sót lỗi chiều phụ thuộc, `DATA_ALLOWLIST` hoặc thiếu trường trong `Character Bundle` sẽ gây sửa lại nhiều tệp ở `C..E`
**Size:** S — Rà soát trong ngữ cảnh độc lập, ghi nhật ký §10 của `modules/comic.md`, sửa hết lỗi chặn và nâng `EPIC-040C` lên `Ready`
**Epic:** [EPIC-040](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-040A](../completed/EPIC-040A_design-comic-module-and-character-bundles.md)

---

## 1. Context and problem

### 1.1 Context
Theo `D-070`, mọi thiết kế mô-đun mới trong `tools/vidkit/` phải được rà soát bởi một ngữ cảnh độc lập ngay sau khi viết xong trước khi bắt đầu cài đặt mã nguồn.

### 1.2 Core problems (PRB-1)
Xem [EPIC-040A §1.2](../completed/EPIC-040A_design-comic-module-and-character-bundles.md#12-core-problems-prb-1prb-4) (`PRB-1..PRB-4`).

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [comic.md](../../../../tools/vidkit/docs/modules/comic.md) | Toàn bộ thiết kế mô-đun `vidkit.comic` (§1–§9, danh sách `12` lớp `DATA_ALLOWLIST`) | Authoritative | `v0.1` (tạo bởi `EPIC-040A`) |
| [SAD.md](../../../../tools/vidkit/docs/SAD.md), [CONTRACTS.md](../../../../tools/vidkit/docs/CONTRACTS.md) & [SPEC.md](../../../../tools/vidkit/docs/SPEC.md) | §4 `SAD`, §4–§5.2 `CONTRACTS`, các dòng `VK-156..161` trong `SPEC` | Authoritative | Cập nhật bởi `EPIC-040A` |
| [test_dependencies.py](../../../../tools/vidkit/tests/module/architecture/test_dependencies.py), [test_classes.py](../../../../tools/vidkit/tests/module/architecture/test_classes.py), [test_ai_first_capabilities.py](../../../../tools/vidkit/tests/module/architecture/test_ai_first_capabilities.py) | `ALLOWED`/`PURE`, `DATA_ALLOWLIST` (`VK-49`), kiểm `AI-first` (`D-196`) | Authoritative | Hiện hành |
| [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) | §3 (Phương án A *Master-Frame-First & Layer Decomposition*) | Authoritative | Accepted (`2026-12-03`) |
| `EPIC-040C..E` | DoR và kế hoạch thực thi `VK-156..161` | Authoritative | Cập nhật bởi `EPIC-040A` |

### 1.4 Scope
- **In-scope:** Chạy lượt đọc độc lập kiểm tra hợp đồng tiền/hậu điều kiện, đơn vị `0..1`, chiều phụ thuộc, không trạng thái toàn cục, độ phủ test `4` tầng cho `VK-156..161`, và DoR của `EPIC-040C..E`; ghi biên bản vào mục Review của `modules/comic.md`; sửa mọi lỗi `blocking` / `needs fixing` và mở `Readiness: Ready` cho `EPIC-040C`.
- **Out-of-scope:** Viết mã cài đặt mô-đun (`EPIC-040C..E`).
- **Invariants to preserve:** Người viết `EPIC-040A` không tự chứng nhận bản thiết kế của mình; phải dùng ngữ cảnh rà soát độc lập và nêu rõ giới hạn trong biên bản.

## 2. Evaluation criteria (CR-1)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không còn lỗi thiết kế chặn | `0` lỗi `blocking` và `0` lỗi `needs fixing` còn mở sau tối đa `2` vòng rà | `PRB-1..PRB-4` |

## 3. Acceptance criteria
- [x] 1. Biên bản rà soát độc lập được ghi đầy đủ vào mục Review của `tools/vidkit/docs/modules/comic.md` (phân loại `blocking`, `needs fixing`, `minor`) và mọi điểm `blocking` / `needs fixing` đã được sửa sạch (`O2`, `AC3`, `R-42`, `R-44`, `D-070`, `D-207`).
- [x] 2. `EPIC-040C` đạt trọn `7` cổng DoR (`Readiness: Blocked` chỉ chờ đúng phê duyệt `12` lớp `DATA_ALLOWLIST` từ Owner) (`C3`, `A43`); `python tools/vidkit/run_tests.py --changed` và kiểm kiến trúc chạy xanh.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Khởi tạo một ngữ cảnh kiểm tra độc lập chỉ nhận `SPEC.md`, `SAD.md`, quy tắc mã `vidkit`, `D-207` và `modules/comic.md` + `EPIC-040C..E` để kiểm toán độc lập.
- **Rationale:** Đảm bảo phát hiện sớm lỗ hổng hợp đồng trước khi viết mã Python.
- **Decision / authority reference:** `D-070`, [D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Ngữ cảnh rà soát độc lập | Kiểm `modules/comic.md`, `SPEC.md`, `SAD.md` và `EPIC-040C..E` | Danh sách phát hiện phân loại rõ |
| 2 | `modules/comic.md` & `EPIC-040C..E` | Sửa các lỗi phát hiện, ghi nhật ký rà và nâng `EPIC-040C` lên `Ready` | `0` lỗi chặn, sẵn sàng cài đặt |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Tối đa `2` vòng rà; nếu còn điểm phụ chưa xác nhận thì ghi rõ vào biên bản.
- **Stop conditions:** Phát hiện mâu thuẫn đòi hỏi thay đổi quyết định `D-207` của owner → dừng, đánh dấu `Blocked` và báo cáo.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/modules/comic.md` | Bổ sung biên bản rà soát độc lập và các bản sửa thiết kế |
| `Tasks/epics/EPIC-040_vidkit-comic-module-and-character-bundles/incomplete/EPIC-040C_implement-panels-and-ground-line-scaler.md` | Nâng `Readiness: Ready` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm mục Review trong `tools/vidkit/docs/modules/comic.md` | Có biên bản độc lập, `0` mục `blocking` chưa đóng | `2026-12-03`: Ngữ cảnh độc lập `34a99e30` phát hiện `2` Blocking, `6` Needs fixing, `3` Minor → đã sửa sạch `11/11` trong `comic.md`, `CONTRACTS.md`, `SAD.md`, `EPIC-040B..E` | Pass |
| 2 | `python tools/vidkit/run_tests.py --changed` | Toàn bộ test `test_traceability` xanh; `EPIC-040C` đủ DoR (chỉ chờ Owner duyệt `DATA_ALLOWLIST`) | `2026-12-03`: `test_traceability` & bộ kiến trúc xanh; `check_docs.py --diff --skip-tests` `0` lỗi mới | Pass |

- **Independent review:** Chính nhiệm vụ này là bước rà soát độc lập thiết kế (ngữ cảnh `34a99e30`).

## Notes (written when done)
- **2026-12-03:** Đã hoàn tất kiểm toán độc lập (`34a99e30`) và xử lý toàn bộ `11/11` phát hiện (`B-1..B-2`, `N-1..N-6`, `M-1..M-3`). `EPIC-040C` đã đạt đủ `7/7` DoR, chỉ còn chờ Owner xác nhận `12` lớp `DATA_ALLOWLIST` (`D-072`) để mở `Ready`.
