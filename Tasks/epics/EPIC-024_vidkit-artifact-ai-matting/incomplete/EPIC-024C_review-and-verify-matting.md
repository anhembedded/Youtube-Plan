# EPIC-024C — Rà soát độc lập `D-070` và nghiệm thu thực tế tách nền cổ vật `AMN-8`

**Status:** 🔵 Ready (2026-11-29) — chờ người rà độc lập
**Task type:** Review
**Reasoning demand:** High — Kiểm tra độc lập ranh giới kiến trúc `D-069`/`D-070`, thử nghiệm trên ảnh cổ vật thật có bệ kính/quai kín và kiểm tra nguy cơ AI bịa chi tiết.
**Readiness:** Ready — `B` xong; đầu vào là diff của commit cài đặt, `VK-93..97`, D-175, D-176 và ghi chú đo của `B`.
**Source:** [EPIC-024](../README.md) & [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md).
**Risk:** 🟡 — Rủi ro sót lỗi cắt lẹm chi tiết mảnh cổ vật hoặc rò rỉ phụ thuộc AI vào lõi.
**Size:** S — Rà soát mã độc lập, chạy test khi có và không có `[matting]`, đối chiếu mắt các cutouts xuất ra.
**Epic:** [EPIC-024](../README.md)
**Gate:** De-risk / Toolkit
**Depends on:** [EPIC-024B](../completed/EPIC-024B_implement-artifact-matting-cli.md).

---

## 1. Context and problem

### 1.1 Context
Theo nhịp rà soát độc lập của `vidkit` (`D-070`), công cụ mới chạm vào xử lý ảnh tư liệu bảo tàng phải được rà độc lập về ranh giới SOLID/DI, cô lập gói `[matting]`, và chất lượng hình ảnh thật so với bộ chuẩn `BP-10`.

### 1.2 Core problems
Đảm bảo công cụ mới không phá vỡ kiến trúc nhẹ của `vidkit`, không thêm pixel giả lên cổ vật gốc và hoạt động ổn định trên cả môi trường có/không cài mô hình AI.

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Tasks/epics/EPIC-024_vidkit-artifact-ai-matting/completed/EPIC-024A_design-artifact-ai-matting.md` | Hợp đồng `VK-93` | Authoritative | Khóa ở A |
| `Tasks/epics/EPIC-024_vidkit-artifact-ai-matting/completed/EPIC-024B_implement-artifact-matting-cli.md` | Danh sách tệp & test đã sửa | Reference | Khóa ở B |
| `tools/vidkit/docs/SPEC.md` | `VK-40..50`, `VK-93` | Authoritative | Hiện hành |

### 1.4 Scope
- **In-scope:** Đọc kiểm độc lập mọi tệp tạo/sửa bởi `B`, chạy `run_tests.py` + test mô phỏng thiếu `[matting]`, kiểm tra ảnh đối chiếu trên ít nhất 2 ảnh cổ vật thật (một ảnh có quai kín/bóng kính và một ảnh có bệ trưng bày), ký `PASS`/`FAIL`.
- **Out-of-scope:** Tự viết tính năng mới ngoài khắc phục lỗi phát hiện trong lúc review.
- **Invariants to preserve:** Không tự kiểm tra mã do chính người cài đặt vừa viết nếu có thể phân vai rà độc lập.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kiến trúc & 4 tầng test | `run_tests.py` 0 fail; mọi quy tắc `VK-40..50` PASS | Tính bền vững `vidkit` |
| CR-2 | Chất lượng tách nền `AMN-8` | Viền mượt, sạch bóng/bệ dưới hiện vật, pixel gốc lõi giữ nguyên 100% | `D-174` mục 6, `BP-10` |

## 3. Acceptance criteria
- [ ] 1. Biên bản rà soát `D-070` xác nhận không có lỗi chặn (`blocker`) về DI, kích thước file/hàm, hay cô lập `[matting]` (`AC3`, `D-069`).
- [ ] 2. Bộ test `vidkit` xanh đầy đủ cả trên cấu hình chuẩn lẫn cấu hình test thiếu thư viện `[matting]` (`O2`, `D-070`).
- [ ] 3. Ảnh cutout kiểm chứng đạt tiêu chuẩn thị giác `BP-10` và bảo toàn nguyên bản cổ vật (`R-14`, `D-174`).

## 4. Approach
Chờ `EPIC-024B` xong, khóa lịch và mẫu kiểm chứng từ kết quả đầu ra của `B`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Tasks/epics/EPIC-024_.../completed/EPIC-024C_*.md` | Ghi biên bản rà soát độc lập `D-070` & bằng chứng chạy test |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Rà mã theo checklist `D-069`/`D-070` + chạy `run_tests.py` + soi ảnh phóng to (tiêu chí 1) | Đạt, ký `PASS` | Not done | Not done |
| 2 | Rà mã theo checklist `D-069`/`D-070` + chạy `run_tests.py` + soi ảnh phóng to (tiêu chí 2) | Đạt, ký `PASS` | Not done | Not done |
| 3 | Rà mã theo checklist `D-069`/`D-070` + chạy `run_tests.py` + soi ảnh phóng to (tiêu chí 3) | Đạt, ký `PASS` | Not done | Not done |

- **Independent review:** chính tác vụ này; người rà không phải người cài đặt (D-070). Chưa chạy.

## Notes (written when done)
Chưa thực hiện — chờ hoàn thành `EPIC-024B`.

## Resume
- Last verified: `B` xong ngày 2026-11-29, kết quả và giới hạn ở ghi chú của `B`.
- Unchecked: cả ba tiêu chí.
- Blocker: cần một người rà có ngữ cảnh riêng (D-070); người cài đặt không tự ký.
- Next action: chạy rà độc lập khi owner cho phép mở tác nhân hoặc phiên riêng.
