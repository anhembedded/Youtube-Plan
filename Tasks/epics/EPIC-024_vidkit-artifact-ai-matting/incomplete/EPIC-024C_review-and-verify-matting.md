# EPIC-024C — Rà soát độc lập `D-070` và nghiệm thu thực tế tách nền cổ vật `AMN-8`

**Status:** 🔴 Blocked (2026-11-29) — rà xong hai vòng, kết quả FAIL vì tiêu chí cần owner quyết
**Task type:** Review
**Reasoning demand:** High — Kiểm tra độc lập ranh giới kiến trúc `D-069`/`D-070`, thử nghiệm trên ảnh cổ vật thật có bệ kính/quai kín và kiểm tra nguy cơ AI bịa chi tiết.
**Readiness:** Blocked — owner quyết: 16 golden đỏ và 6 liên kết hỏng (miễn hay sửa), giới hạn của model so với `BP-10`, tên lỗi `MattingUnavailable`, hai danh sách ngoại lệ `VK-41`/`VK-49`, `D-175`.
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
| 1 | Rà mã theo checklist `D-069`/`D-070` + chạy `run_tests.py` + soi ảnh phóng to (tiêu chí 1) | Đạt, ký `PASS` | Biên bản bên dưới | Pass |
| 2 | Rà mã theo checklist `D-069`/`D-070` + chạy `run_tests.py` + soi ảnh phóng to (tiêu chí 2) | Đạt, ký `PASS` | Biên bản bên dưới | Fail |
| 3 | Rà mã theo checklist `D-069`/`D-070` + chạy `run_tests.py` + soi ảnh phóng to (tiêu chí 3) | Đạt, ký `PASS` | Biên bản bên dưới | Fail |

- **Independent review:** chính tác vụ này; người rà không phải người cài đặt (D-070). Đã chạy hai vòng, xem biên bản.

## Biên bản rà soát độc lập `D-070` (2026-11-29, hai vòng)
Người rà là một tác nhân có ngữ cảnh riêng, cùng loại model: độc lập về ngữ cảnh, không độc lập về model (code rules 7.2).

| Tiêu chí | Kết quả | Bằng chứng |
| :--- | :--- | :--- |
| 1. DI, kích thước tệp và hàm, cô lập `[matting]` | PASS | Test kiến trúc xanh; `rembg`, `pymatting` chỉ nhập ở adapter; chặn hai gói thì CLI dừng kèm lệnh cài |
| 2. Bộ test xanh có và không có `[matting]` | NOT MET như chữ | 16 golden đỏ có sẵn; chặn cả `numpy` thì ba tầng lỗi nhập (nhập `numpy` vô điều kiện ở `editorial_title.py`, có từ trước) |
| 3. Đạt `BP-10`, giữ nguyên hiện vật | NOT MET nếu owner chưa quyết | Pixel đục trùng ảnh gốc ở cả 6 ảnh qua hai vòng; 4 ảnh sạch; VA-18 còn chốt và thanh đỡ, VA-09 bị làm trơn mép vỡ |

**Vòng 1 (FAIL):** chặn: ảnh 16 bit bị làm trắng, CMYK lệch màu. Cần sửa: ghi đè ảnh và mất báo cáo; lỗi giữa chừng làm hỏng cả lần chạy; test không đỏ khi hành vi bị phá. Đã sửa ở commit sửa lỗi vòng 1.
**Vòng 2 (FAIL, không còn lỗi chặn):** ảnh màu 16 bit vẫn bị đọc thành 8 bit; tờ đối chiếu trùng đường dẫn cutout phá cutout; hai ảnh cùng tên gốc làm báo cáo ghép sai; một ảnh cũ hỏng làm mất báo cáo. **Đã sửa sau vòng 2, kèm test hồi quy, chưa được ai rà lại** (đã hết hai vòng).
**Còn mở:** test hợp đồng cho các cổng mới, test chạy model thật; ảnh xám mất hồ sơ màu; chỉ nhớ một tờ đối chiếu gần nhất; `--motion-cache-gb nan` báo lỗi dạng traceback.

## Resume
- Last verified: hai vòng rà ngày 2026-11-29; Sau các sửa ngày 2026-11-29: unit 305 OK, module 678 OK (2 bỏ qua), integration 44 OK, regression 46 có 16 lỗi golden giống hệt trên checkout chưa sửa.
- Unchecked: tiêu chí 2 và 3.
- Blocker: owner quyết: 16 golden đỏ và 6 liên kết hỏng (miễn hay sửa), giới hạn của model so với `BP-10`, tên lỗi `MattingUnavailable`, hai danh sách ngoại lệ `VK-41`/`VK-49`, `D-175`.
- Next action: owner trả lời; ghi quyết định, đánh dấu tiêu chí và đóng tác vụ.
