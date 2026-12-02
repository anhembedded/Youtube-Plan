# EPIC-035C — bản ghi của A và B đạt rà độc lập

**Status:** ✅ Done (2026-12-02)
**Task type:** Review
**Reasoning demand:** High — rà triết lý chung và 14 thiết kế, ngữ cảnh mới, chỉ đọc.
**Readiness:** Ready — `D-196` và `D-197` đã xong.
**Source:** Owner, chat 2026-12-02: *"OK, tạo epic, minh se giai quyet 14 vấn đề bạn vừa đưa ra đúng k"* (SRC-533); duyệt hướng AI-first cùng ngày.
**Risk:** 🟡 — lỗi thiết kế lọt vào 14 task cài đặt.
**Size:** M — có thể nhiều vòng.
**Epic:** [EPIC-035](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-035B](../completed/EPIC-035B_design-fourteen-capabilities.md) (xong)

---

## 1. Context and problem

### 1.1 Context
Quy tắc rà độc lập của `vidkit` (D-070): một phiên mới, ngữ cảnh sạch, chỉ đọc.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người thiết kế không thấy lỗi của mình | Tự rà | bản ghi của A và B |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| bản ghi quyết định của EPIC-035A và EPIC-035B | toàn bộ | Authoritative | sau B |
| `Docs/Decisions/D-070_vidkit-independent-review-cadence.md` | toàn bộ | Authoritative | bản ở `main` |

### 1.4 Scope
- **In-scope:** biên bản rà theo nhóm chặn, lớn, nhỏ; rà lại phần sửa.
- **Out-of-scope:** sửa (người thiết kế sửa).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của bản ghi triết lý của EPIC-035A (khóa có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`, lỗi có `pointer` và `fix`).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không còn lỗi chặn | 0 chặn, lỗi lớn có chỗ sửa | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Biên bản từng vòng; vòng cuối không còn lỗi chặn hay lớn (CR-1).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** rà theo D-070 bằng phiên mới chỉ đọc.
- **Rationale:** không tự chứng nhận.
- **Decision / authority reference:** D-070.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | bản ghi của A và B | Đọc, thử ví dụ | Biên bản |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None.
- **Stop conditions:** người rà là người viết.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc biên bản | Tiêu chí 1 đạt | Vòng 1 (`FAIL`: 5 Chặn, 8 Lớn, 4 Nhỏ — đã sửa hết ở `D-196`, `D-197`, `SPEC.md`, `SAD.md`, `Docs/README.md`) → Vòng 2 (`PASS`: 0 Chặn, 0 Lớn, 2 Nhỏ; rà bởi subagent ngữ cảnh sạch `5200485a`) | Pass |

- **Independent review:** Đã hoàn thành Vòng 1 & Vòng 2 (độc lập về ngữ cảnh, cùng loại mô hình theo `vidkit-code-rules.md` §7.2).

## Notes
- **2026-12-02 (Vòng 1 — FAIL):** Subagent `83d647e6` phát hiện 5 Chặn (`SPEC.md` `S→B`, `TemplateExpander` I/O, `qa` phụ thuộc `fx`/`render`, thiếu cổng `FootageFilter`, `VidkitError.pointer`), 8 Lớn (hợp đồng/đơn vị, tên test `VK-nnn` & 4 mức test, `MaskedLayer` I/O, `LookDriftRule`, `RemotionPropChecker` ABC, `MotionCurve` dùng chung, khóa `--json`, chốt `MotionBlurRenderer`), 4 Nhỏ. Đã sửa toàn bộ.
- **2026-12-02 (Vòng 2 — PASS):** Subagent `5200485a` xác nhận 0 Chặn, 0 Lớn, 2 Nhỏ (`SAD.md` dòng 80 `FX-01..22` vs `FX-01..29`; cập nhật `CONTRACTS.md` khi làm `D` & `P`). Chuyển tiếp: chờ owner duyệt `Q-046` để mở `EPIC-035D`.
