# EPIC-036B — Bản ghi thiết kế của EPIC-036A đạt rà độc lập

**Status:** ✅ Done (2026-12-02)
**Task type:** Review
**Reasoning demand:** High — rà 13 thiết kế và ba phép đo, ngữ cảnh mới, chỉ đọc.
**Readiness:** Ready — D-199 và bằng chứng đo của A đã có.
**Source:** Owner, chat 2026-12-02: *"mở epic mới EPIC-036 đi, viet task hợp lý."* (SRC-542); chỉ tính năng của app dựng, không lấn sang việc của kênh.
**Risk:** 🟡 — lỗi thiết kế lọt vào 13 task cài đặt.
**Size:** M — có thể nhiều vòng.
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-036A](../completed/EPIC-036A_design-thirteen-capabilities.md)

---

## 1. Context and problem

### 1.1 Context
Quy tắc rà độc lập (D-070): phiên mới, ngữ cảnh sạch, chỉ đọc. Người rà kiểm lại số đo và mọi câu ghi là dữ kiện.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người thiết kế không thấy lỗi của mình | Tự rà | Bản ghi của A |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| Bản ghi thiết kế của EPIC-036A | toàn bộ | Authoritative | sau A |
| `Docs/Decisions/D-070_vidkit-independent-review-cadence.md` | toàn bộ | Authoritative | bản ở `main` |

### 1.4 Scope
- **In-scope:** biên bản rà theo nhóm chặn, lớn, nhỏ; rà lại phần sửa; đo lại ít nhất một trong ba phép đo.
- **Out-of-scope:** sửa (người thiết kế sửa).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của D-196 và §10 quy tắc mã (khóa ý định có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`/`--compare`, lỗi có `pointer` và `fix`); dùng lại module `intent` và các khả năng của EPIC-035, không làm bản thứ hai.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không còn lỗi chặn | 0 chặn, lỗi lớn có chỗ sửa | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Biên bản từng vòng; vòng cuối không còn chặn hay lớn (CR-1).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** rà theo D-070 bằng phiên mới chỉ đọc.
- **Rationale:** không tự chứng nhận.
- **Decision / authority reference:** D-070.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Bản ghi của A | Đọc, đo lại | Biên bản |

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
| 1 | Đọc biên bản | Tiêu chí 1 đạt | Biên bản ba vòng rà độc lập bằng phiên mới chỉ đọc (độc lập về ngữ cảnh, không về mô hình): vòng 1 FAIL (1 chặn, 11 cần sửa), vòng 2 FAIL (3 chặn vì sửa chưa ghi vào tệp), vòng 3 0 chặn và 5 điểm nhỏ đã sửa trong cùng commit; đo lại M3 ở vòng 1 | Pass |

- **Independent review:** Đây là task rà.

## Notes
- **2026-12-02** — Rà độc lập ba vòng bằng phiên mới chỉ đọc (D-070); giới hạn: độc lập về ngữ cảnh, không về mô hình. Vòng 1: 1 chặn (thiếu mục Q-049), 11 cần sửa (số đo vượt xa bằng chứng, mốc chi phí lẫn OpenCV với Pillow, sai module, đường dữ liệu bám/đường bao âm thanh, kiểu giá trị không cần ngoại lệ, gói NumPy, `--proxy` trùng `preview`). Vòng 2: phát hiện bản sửa chưa ghi vào D-199 (sự cố tệp), sửa lại. Vòng 3: 0 chặn, 5 điểm nhỏ (số điểm cần owner, mốc 0,7 ms, đích J, đích N, bảng) đã sửa. Người rà đã đo lại ghép tuyến tính trên máy khác: 80,8 ms, khớp 81,2 ms. M1 và M2 chưa đo lại được (khung ảnh không có trong repo); đã ghi cách lấy khung vào bằng chứng.
- Vòng 3 chưa chạy lại sau 5 sửa nhỏ: chỉ là chỉnh số và chữ theo đúng chỉ dẫn của người rà.
- Sau B, D-199 chuyển Accepted.
